# globalPlugins/ojs_monitor/config.py
import json
import os
import threading
import uuid
from dataclasses import asdict, dataclass
from typing import Any, Self
from urllib.parse import urlparse

import addonHandler
import globalVars
from logHandler import log
from NVDAState import shouldWriteToDisk

try:
    addonHandler.initTranslation()
except addonHandler.AddonError:
    pass


# --- URL VALIDATION ---

def validate_url(url: str) -> tuple[bool, str]:
    """Validate an HTTP/HTTPS URL and return (is_valid, error_message)."""
    cleaned = (url or "").strip()
    if not cleaned:
        return False, _("URL is required.")
    try:
        parsed = urlparse(cleaned)
    except Exception:
        return False, _("Invalid URL.")
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return False, _("Invalid URL. Use http:// or https://")
    return True, ""


# --- DATA MODELS ---

@dataclass
class Journal:
    """Represents an OJS journal configuration entry."""
    id: str
    name: str
    url: str
    api_key: str = ""
    last_latest_title: str = ""
    enabled: bool = True

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        """Safe factory method to build a Journal from a dictionary."""
        return cls(
            id=str(data.get("id") or uuid.uuid4()),
            name=str(data.get("name") or _("Unknown Journal")),
            url=str(data.get("url") or ""),
            api_key=str(data.get("api_key") or ""),
            last_latest_title=str(data.get("last_latest_title") or ""),
            enabled=bool(data.get("enabled", True)),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_export_dict(self, include_api_key: bool = False) -> dict[str, Any]:
        """Serialize journal for export, excluding api_key by default."""
        entry: dict[str, Any] = {
            "name": self.name,
            "url": self.url,
            "enabled": self.enabled,
        }
        if include_api_key:
            entry["api_key"] = self.api_key
        return entry


# --- CONFIG MANAGER ---

class OJSConfig:
    def __init__(self) -> None:
        user_config_dir = globalVars.appArgs.configPath
        self.path = os.path.join(user_config_dir, "ojs_monitor_storage.json")

        self.version = 7
        self.auto_check: bool = False
        self.check_interval_minutes: int = 60
        self.journals: list[Journal] = []
        self._lock = threading.Lock()

        self.load()

    def load(self) -> None:
        with self._lock:
            try:
                if os.path.exists(self.path):
                    with open(self.path, "r", encoding="utf-8") as f:
                        saved_data = json.load(f)

                    saved_version = saved_data.get("version", 0)
                    if saved_version < self.version:
                        log.warning(
                            "OJS MONITOR: Config version (%s) is older than current (%s).",
                            saved_version,
                            self.version,
                        )

                    self.auto_check = bool(saved_data.get("auto_check", False))
                    self.check_interval_minutes = int(
                        saved_data.get("check_interval_minutes", 60)
                    )

                    raw_journals = saved_data.get("journals", [])
                    self.journals = [
                        Journal.from_dict(j)
                        for j in raw_journals
                        if isinstance(j, dict)
                    ]

                    log.info(
                        "OJS MONITOR: Config loaded. %d journals registered.",
                        len(self.journals),
                    )
            except Exception as e:
                log.error("OJS MONITOR: Error reading config: %s", e)
                self.journals = []

    def save(self) -> None:
        if not shouldWriteToDisk():
            log.debug("OJS MONITOR: shouldWriteToDisk() returned False — skipping save().")
            return
        with self._lock:
            try:
                data = {
                    "version": self.version,
                    "auto_check": self.auto_check,
                    "check_interval_minutes": self.check_interval_minutes,
                    "journals": [j.to_dict() for j in self.journals],
                }
                with open(self.path, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
            except Exception as e:
                log.error("OJS MONITOR: Error saving config: %s", e)

    def add_journal(
        self,
        name: str,
        url: str,
        api_key: str = "",
        enabled: bool = True,
    ) -> Journal:
        new_journal = Journal(
            id=str(uuid.uuid4()),
            name=name.strip(),
            url=url.strip(),
            api_key=api_key.strip(),
            enabled=bool(enabled),
        )
        with self._lock:
            self.journals.append(new_journal)
        self.save()
        return new_journal

    def update_journal(
        self,
        journal_id: str,
        name: str,
        url: str,
        api_key: str,
        enabled: bool,
    ) -> bool:
        updated = False
        with self._lock:
            for journal in self.journals:
                if journal.id == str(journal_id):
                    journal.name = name.strip()
                    journal.url = url.strip()
                    journal.api_key = api_key.strip()
                    journal.enabled = bool(enabled)
                    updated = True
                    break
        if updated:
            self.save()
        return updated

    def remove_journal(self, journal_id: str) -> bool:
        with self._lock:
            original_count = len(self.journals)
            self.journals = [j for j in self.journals if j.id != str(journal_id)]
            removed = len(self.journals) < original_count
        if removed:
            self.save()
        return removed

    def get_journal(self, journal_id: str) -> Journal | None:
        with self._lock:
            for journal in self.journals:
                if journal.id == str(journal_id):
                    return journal
        return None

    def get_journals_snapshot(self) -> list[Journal]:
        """Thread-safe snapshot of the journal list for UI use."""
        with self._lock:
            return list(self.journals)

    def get_active_journals(self) -> list[Journal]:
        with self._lock:
            return [j for j in self.journals if j.enabled]

    def export_journals_to_list(self, include_api_key: bool = False) -> list[dict[str, Any]]:
        """Return a serializable list of journals; api_key is excluded by default."""
        with self._lock:
            return [
                j.to_export_dict(include_api_key=include_api_key)
                for j in self.journals
            ]

    def import_journals_from_json(self, external_data: Any) -> int:
        if not isinstance(external_data, list):
            return 0

        count = 0
        with self._lock:
            current_urls = {j.url.rstrip("/").lower() for j in self.journals}

            for item in external_data:
                if not isinstance(item, dict):
                    continue
                raw_name = str(item.get("name") or "").strip()
                raw_url = str(item.get("url") or "").strip()
                if not raw_name or not raw_url:
                    continue
                is_valid, _err = validate_url(raw_url)
                if not is_valid:
                    continue
                norm_url = raw_url.rstrip("/").lower()
                if norm_url in current_urls:
                    continue
                new_journal = Journal(
                    id=str(uuid.uuid4()),
                    name=raw_name,
                    url=raw_url,
                    api_key=str(item.get("api_key") or "").strip(),
                    enabled=bool(item.get("enabled", True)),
                )
                self.journals.append(new_journal)
                current_urls.add(norm_url)
                count += 1

        if count > 0:
            self.save()
        return count


conf = OJSConfig()
