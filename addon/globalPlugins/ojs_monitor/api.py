# globalPlugins/ojs_monitor/api.py
import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass, field
from datetime import datetime
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from typing import Any

import addonHandler
from logHandler import log

try:
    import languageHandler
except ImportError:
    languageHandler = None

try:
    addonHandler.initTranslation()
except addonHandler.AddonError:
    pass


# --- CONSTANTS ---

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) NVDA-OJS-Monitor/1.0",
}

TIMEOUT_API = 15
TIMEOUT_RSS = 8
TIMEOUT_GUESS = 5

_LANG_FULL_LOCALE_MAP = {
    "ar": ["ar_IQ", "ar_SA", "ar_EG"],
    "de": ["de_DE", "de_AT", "de_CH"],
    "en": ["en_US", "en_GB"],
    "es": ["es_ES", "es_MX", "es_AR"],
    "fr": ["fr_FR", "fr_CA"],
    "it": ["it_IT"],
    "ja": ["ja_JP"],
    "ko": ["ko_KR"],
    "nl": ["nl_NL", "nl_BE"],
    "pl": ["pl_PL"],
    "pt": ["pt_PT", "pt_BR"],
    "ru": ["ru_RU"],
    "sv": ["sv_SE"],
    "tr": ["tr_TR"],
    "zh": ["zh_CN", "zh_TW"],
}

_DOT_DATE_LANGS = {"de", "pl", "ru", "tr"}
_ISO_DATE_LANGS = {"en", "ja", "ko", "sv", "zh", "zh_cn", "zh_tw"}
_US_DATE_LANGS = {"en_us"}
_DMY_SLASH_LANGS = {"ar", "en_gb", "es", "fr", "it", "nl", "pt", "pt_br", "pt_pt"}

_BLOCK_TAGS = {
    "p", "br", "div", "li", "tr", "td", "th",
    "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "section", "article",
}
_SKIP_TAGS = {"script", "style"}


# --- EXCEPTIONS ---

# Sentinel returned by OJSClient.get_issues when the public REST endpoint
# responds with 401/403/404 (typical on public OJS 3.x journals without an
# API key). The UI layer must fall back to the public RSS feed instead of
# surfacing an error to the user.
API_UNAVAILABLE = "__ojs_api_unavailable__"


class OJSRequestError(Exception):
    """Represents a network, HTTP, or response parsing error when talking to OJS."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code


# --- URL NORMALIZATION ---

def normalize_journal_url(url: str) -> str:
    """Normalize a user-supplied journal URL before building API/feed URLs.

    - Strips whitespace and the URL fragment (``#...``), which would otherwise
      be appended to API paths.
    - Removes trailing slashes.
    - If the host starts with ``www.`` and the server redirects, returns the
      effective URL after following the redirect (so ``/index.php/revista``
      redirects that land on ``/revista/pt_BR/...`` are honoured).
    """
    if not url:
        return url
    cleaned = url.strip()
    # Drop fragment
    fragment_idx = cleaned.find("#")
    if fragment_idx != -1:
        cleaned = cleaned[:fragment_idx]
    cleaned = cleaned.rstrip("/")
    if not cleaned:
        return cleaned

    # Follow redirect for www. hosts so the effective path is used.
    try:
        parsed = urllib.parse.urlparse(cleaned)
    except Exception:
        return cleaned
    host = (parsed.netloc or "").lower()
    if host.startswith("www."):
        try:
            req = urllib.request.Request(
                cleaned + "/",
                headers=HEADERS,
                method="GET",
            )
            with urllib.request.urlopen(req, timeout=TIMEOUT_GUESS) as resp:
                final_url = resp.geturl() or ""
            if final_url:
                final_clean = final_url.split("#", 1)[0].rstrip("/")
                if final_clean:
                    log.debug(
                        "OJS normalize_journal_url redirect: %s -> %s",
                        cleaned,
                        final_clean,
                    )
                    return final_clean
        except Exception as e:
            log.debug("OJS normalize_journal_url redirect failed: %s", e)
    return cleaned


# --- LOCALE & STAGE HELPERS ---

def get_nvda_language() -> str:
    """Return the active NVDA UI language code (e.g. 'en', 'pt_BR')."""
    if languageHandler is not None:
        try:
            lang = languageHandler.getLanguage()
            if lang:
                return str(lang)
        except Exception:
            pass
    return "en"


def get_stage_name(stage_id: int) -> str:
    """Return the localized OJS workflow stage name."""
    stage_names = {
        1: _("Submission (In Review)"),
        2: _("External Review"),
        3: _("Copyediting"),
        4: _("Production"),
        5: _("Published"),
    }
    return stage_names.get(stage_id, _("Processing"))


# --- DATA STRUCTURES ---

@dataclass
class OJSItem:
    """Represents an article or submission."""
    id: int | str
    title: str
    link: str
    date: str
    authors: str
    summary: str
    abstract: str = ""
    is_private: bool = False
    date_modified: str = ""
    stage_id: int = 0
    stage_label: str = ""
    status_label: str = ""
    date_published: str = ""
    date_iso: str = ""
    doi: str = ""
    pages: str = ""
    keywords: list[str] = field(default_factory=list)
    subjects: list[str] = field(default_factory=list)
    language: str = ""
    license_url: str = ""
    url_published: str = ""
    galleys: list[dict[str, str]] = field(default_factory=list)


@dataclass
class OJSIssue:
    """Represents a journal issue."""
    id: int | str
    title: str
    year: int | str
    volume: str
    number: str
    date_published: str
    description: str

    @property
    def display_name(self) -> str:
        parts = []
        if self.volume:
            parts.append(_("Vol {}").format(self.volume))
        if self.number:
            parts.append(_("No {}").format(self.number))
        if self.year:
            parts.append(_("({})").format(self.year))
        if self.title and self.title != "0":
            parts.append(self.title)

        base = ", ".join(parts)
        return base if base else _("Issue #{}").format(self.id)


# --- HTML TOOLS ---

class HTMLTextExtractor(HTMLParser):
    """Strips HTML tags, comments, scripts, and styles while preserving readable text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.text_parts: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_lower = tag.lower()
        if tag_lower in _SKIP_TAGS:
            self._skip_depth += 1
        elif self._skip_depth == 0 and tag_lower in _BLOCK_TAGS:
            self.text_parts.append(" ")

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower in _SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
        elif self._skip_depth == 0 and tag_lower in _BLOCK_TAGS:
            self.text_parts.append(" ")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self._skip_depth == 0 and tag.lower() in _BLOCK_TAGS:
            self.text_parts.append(" ")

    def handle_comment(self, data: str) -> None:
        pass

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self.text_parts.append(data)

    def handle_entityref(self, name: str) -> None:
        if self._skip_depth == 0:
            self.text_parts.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        if self._skip_depth == 0:
            self.text_parts.append(f"&#{name};")

    def get_text(self) -> str:
        return "".join(self.text_parts).strip()


def clean_html(raw_html: str | None) -> str:
    """Strip HTML tags first, then unescape HTML entities and collapse whitespace."""
    if not raw_html:
        return ""
    try:
        stripper = HTMLTextExtractor()
        stripper.feed(str(raw_html))
        stripper.close()
        plain = html.unescape(stripper.get_text())
        return " ".join(plain.split())
    except Exception:
        return html.unescape(str(raw_html))


# --- DATE & LOCALIZATION TOOLS ---

def _parse_datetime(date_str: str | None) -> datetime | None:
    if not date_str:
        return None
    raw = str(date_str).strip()
    if not raw:
        return None
    try:
        clean_date = raw.replace("Z", "+00:00")
        return datetime.fromisoformat(clean_date)
    except Exception:
        pass
    try:
        return parsedate_to_datetime(raw)
    except Exception:
        pass
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d"):
        try:
            return datetime.strptime(raw[:len(fmt) + 2].strip(), fmt)
        except Exception:
            continue
    return None


def _get_date_format_for_language(lang: str | None = None) -> str:
    code = (lang or get_nvda_language()).replace("-", "_").lower()
    base = code.split("_")[0]
    if code in _US_DATE_LANGS:
        return "%m/%d/%Y"
    if code in _DMY_SLASH_LANGS:
        return "%d/%m/%Y"
    if code in _ISO_DATE_LANGS:
        return "%Y-%m-%d"
    if base in _DOT_DATE_LANGS:
        return "%d.%m.%Y"
    if base in _DMY_SLASH_LANGS:
        return "%d/%m/%Y"
    if base in _ISO_DATE_LANGS:
        return "%Y-%m-%d"
    return "%Y-%m-%d"


def format_date_br(date_str: str | None) -> str:
    """Format a date string according to the active NVDA locale."""
    if not date_str:
        return ""
    dt = _parse_datetime(date_str)
    if dt is None:
        raw = str(date_str).strip()
        return raw[:10] if len(raw) >= 10 else raw
    return dt.strftime(_get_date_format_for_language())


format_date = format_date_br


def format_datetime_now() -> str:
    """Format the current local date and time according to the active NVDA locale."""
    date_fmt = _get_date_format_for_language()
    return datetime.now().strftime(f"{date_fmt} %H:%M")


def parse_date_sort_key(date_str: str | None) -> str:
    """Return an ISO YYYY-MM-DD key for chronological sorting and year filtering."""
    if not date_str:
        return ""
    dt = _parse_datetime(date_str)
    if dt is not None:
        return dt.strftime("%Y-%m-%d")
    match = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(date_str))
    if match:
        return match.group(0)
    year_match = re.search(r"\b(19|20)\d{2}\b", str(date_str))
    if year_match:
        return f"{year_match.group(0)}-00-00"
    return ""


def _build_locale_candidates(nvda_lang: str | None = None) -> list[str]:
    lang = (nvda_lang or get_nvda_language()).strip()
    candidates: list[str] = []

    def add(code: str) -> None:
        if code and code not in candidates:
            candidates.append(code)

    if lang:
        norm = lang.replace("-", "_")
        hyphen = norm.replace("_", "-")
        base = norm.split("_")[0].lower()
        add(norm)
        add(hyphen)
        for full_code in _LANG_FULL_LOCALE_MAP.get(base, []):
            add(full_code)
            add(full_code.replace("_", "-"))
        add(base)

    for fallback in ("en_US", "en-US", "en", "pt_BR", "pt-BR", "es_ES", "es"):
        add(fallback)

    return candidates


def get_localized_data(data_obj: Any, nvda_lang: str | None = None) -> str:
    """Extract the best localized string from an OJS multilingual dict."""
    if data_obj is None:
        return ""
    if isinstance(data_obj, str):
        return data_obj
    if not isinstance(data_obj, dict):
        return str(data_obj)

    candidates = _build_locale_candidates(nvda_lang)
    for lang in candidates:
        val = data_obj.get(lang)
        if val:
            return val if isinstance(val, str) else str(val)

    # Prefix match for the active NVDA base language
    active_base = (nvda_lang or get_nvda_language()).replace("-", "_").split("_")[0].lower()
    if active_base:
        for key, val in data_obj.items():
            if val and str(key).replace("-", "_").lower().startswith(f"{active_base}_"):
                return val if isinstance(val, str) else str(val)

    for val in data_obj.values():
        if val:
            return val if isinstance(val, str) else str(val)
    return ""


def _extract_localized_list(data_obj: Any, nvda_lang: str | None = None) -> list[str]:
    """Extract a list of strings (such as keywords or subjects) from an OJS multilingual object."""
    if not data_obj:
        return []

    raw_items: Any = None
    if isinstance(data_obj, list):
        raw_items = data_obj
    elif isinstance(data_obj, dict):
        for lang in _build_locale_candidates(nvda_lang):
            if data_obj.get(lang):
                raw_items = data_obj[lang]
                break
        if raw_items is None:
            for val in data_obj.values():
                if val:
                    raw_items = val
                    break
    elif isinstance(data_obj, str):
        raw_items = [part.strip() for part in data_obj.split(",") if part.strip()]

    if not isinstance(raw_items, list):
        return []

    cleaned: list[str] = []
    for entry in raw_items:
        if isinstance(entry, dict):
            text = entry.get("name") or entry.get("label") or get_localized_data(entry, nvda_lang)
        else:
            text = str(entry)
        text = clean_html(text)
        if text:
            cleaned.append(text)
    return cleaned


def _extract_doi(pub: dict[str, Any]) -> str:
    doi_obj = pub.get("doiObject")
    if isinstance(doi_obj, dict) and doi_obj.get("doi"):
        return str(doi_obj["doi"]).strip()
    for key in ("pub-id::doi", "doi"):
        val = pub.get(key)
        if val:
            return str(val).strip()
    return ""


def _extract_galleys(pub: dict[str, Any], base_url: str, item_id: int | str) -> list[dict[str, str]]:
    galleys_out: list[dict[str, str]] = []
    raw_galleys = pub.get("galleys")
    if not isinstance(raw_galleys, list):
        return galleys_out

    for galley in raw_galleys:
        if not isinstance(galley, dict):
            continue
        label = clean_html(
            get_localized_data(galley.get("label")) or str(galley.get("label") or _("File"))
        )
        galley_url = (
            galley.get("urlPublished")
            or galley.get("urlRemote")
            or galley.get("file", {}).get("url")
            if isinstance(galley.get("file"), dict)
            else (galley.get("urlPublished") or galley.get("urlRemote"))
        )
        if not galley_url and galley.get("id") and item_id:
            galley_url = f"{base_url.rstrip('/')}/article/view/{item_id}/{galley['id']}"
        if galley_url:
            galleys_out.append({"label": label or _("File"), "url": str(galley_url)})
    return galleys_out


def _extract_authors(authors_raw: Any, fallback: str) -> str:
    authors_list: list[str] = []
    for author in (authors_raw or []):
        if not isinstance(author, dict):
            continue
        full_name = get_localized_data(author.get("fullName"))
        if full_name:
            authors_list.append(clean_html(full_name))
            continue
        family = clean_html(get_localized_data(author.get("familyName")))
        given = clean_html(get_localized_data(author.get("givenName")))
        if family and given:
            authors_list.append(f"{family}, {given}")
        elif family or given:
            authors_list.append(family or given)
    return "; ".join(authors_list) if authors_list else fallback


# --- API CLIENT ---

class OJSClient:
    def __init__(self, base_url: str, api_key: str = "") -> None:
        self.base_url = normalize_journal_url(base_url)
        self.api_key = api_key
        self.api_base = f"{self.base_url}/api/v1"

    def _req(self, endpoint: str, params: dict[str, Any] | None = None) -> Any:
        url = f"{self.api_base}/{endpoint.lstrip('/')}"
        if params:
            url += f"?{urllib.parse.urlencode(params)}"

        log.debug("OJS REQ: %s", url)
        req = urllib.request.Request(url, headers=HEADERS)
        if self.api_key:
            req.add_header("Authorization", f"Bearer {self.api_key}")

        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_API) as response:
                status = getattr(response, "status", 200)
                if 200 <= status < 300:
                    raw = response.read()
                    if not raw:
                        return None
                    return json.loads(raw)
                raise OJSRequestError(
                    _("Unexpected HTTP status {}.").format(status),
                    status_code=status,
                )
        except urllib.error.HTTPError as e:
            log.debug("OJS HTTP Error %s: %s", e.code, e.reason)
            raise OJSRequestError(
                _("HTTP error {}: {}").format(e.code, e.reason),
                status_code=e.code,
            ) from e
        except urllib.error.URLError as e:
            log.warning("OJS URL Error: %s", e.reason)
            raise OJSRequestError(_("Connection error: {}").format(e.reason)) from e
        except json.JSONDecodeError as e:
            log.warning("OJS JSON decode error: %s", e)
            raise OJSRequestError(_("Invalid response format from server.")) from e
        except OJSRequestError:
            raise
        except Exception as e:
            log.warning("OJS Conn Error: %s", e)
            raise OJSRequestError(_("Connection error: {}").format(e)) from e

    def test_connection(self) -> tuple[bool, str]:
        """Validate journal connectivity and, when provided, the API key."""
        if self.api_key:
            try:
                data = self._req("submissions", {"count": 1})
                if isinstance(data, dict):
                    total = data.get("itemsMax")
                    if isinstance(total, int):
                        return True, _(
                            "Connection successful. API key is valid ({} submissions accessible)."
                        ).format(total)
                return True, _("Connection successful. API key is valid.")
            except OJSRequestError as e:
                if e.status_code == 401:
                    return False, _("Authentication failed (HTTP 401). Check your API key.")
                if e.status_code == 403:
                    return False, _("Access denied (HTTP 403). Your API key lacks permission.")
                return False, _("Connection failed: {}").format(e.message)

        try:
            data = self._req("issues", {"count": 1})
            if isinstance(data, dict):
                return True, _("Connection successful (OJS API reachable).")
        except OJSRequestError:
            pass

        try:
            _content, _final_url = fetch_url_content(self.base_url, timeout=TIMEOUT_RSS)
            return True, _("Connection successful (journal website reachable).")
        except Exception as e:
            return False, _("Connection failed: {}").format(e)

    def get_issues(self) -> tuple[list[OJSIssue], str | None]:
        """Fetch recent issues, distinguishing empty archives from network errors."""
        try:
            data = self._req(
                "issues",
                {"count": 20, "orderBy": "datePublished", "orderDirection": "DESC"},
            )
            if not isinstance(data, dict) or not data.get("items"):
                return [], None

            issues: list[OJSIssue] = []
            for item in data["items"]:
                if not isinstance(item, dict):
                    continue
                issues.append(
                    OJSIssue(
                        id=item.get("id", 0),
                        title=clean_html(get_localized_data(item.get("title"))),
                        year=item.get("year", 0) or 0,
                        volume=str(item.get("volume") or ""),
                        number=str(item.get("number") or ""),
                        date_published=format_date_br(item.get("datePublished")),
                        description=clean_html(get_localized_data(item.get("description"))),
                    )
                )
            return issues, None
        except OJSRequestError as e:
            log.debug("OJS get_issues error: %s", e)
            if e.status_code in (401, 403, 404):
                # Public OJS 3.x commonly rejects unauthenticated /api/v1/issues.
                # Signal the UI to fall back to the public RSS feed instead of
                # surfacing an error to the user.
                return [], API_UNAVAILABLE
            return [], e.message
        except (KeyError, TypeError, ValueError) as e:
            log.debug("OJS get_issues parse error: %s", e)
            return [], _("Invalid issue data received from server.")

    def get_articles_by_issue(self, issue_id: int | str) -> list[OJSItem]:
        """Fetch articles for a specific issue, propagating network/API errors."""
        data = self._req(f"issues/{issue_id}")
        if not isinstance(data, dict):
            return []

        raw_articles = list(data.get("articles") or [])
        if not raw_articles and "sections" in data:
            for section in (data.get("sections") or []):
                if isinstance(section, dict):
                    raw_articles.extend(section.get("articles") or [])

        items: list[OJSItem] = []
        for art in raw_articles:
            if not isinstance(art, dict):
                continue
            pubs = art.get("publications") or []
            current_pub = pubs[-1] if pubs and isinstance(pubs[-1], dict) else art
            art_id = art.get("id", 0)
            title = clean_html(
                get_localized_data(current_pub.get("fullTitle") or art.get("title"))
            ) or _("Untitled")
            abstract = clean_html(
                get_localized_data(current_pub.get("abstract") or art.get("abstract"))
            )
            authors_str = _extract_authors(
                current_pub.get("authors") or art.get("authors"),
                _("Author not specified"),
            )
            raw_date = current_pub.get("datePublished") or art.get("datePublished")
            url_pub = (
                current_pub.get("urlPublished")
                or art.get("urlPublished")
                or f"{self.base_url}/article/view/{art_id}"
            )

            items.append(
                OJSItem(
                    id=art_id,
                    title=title,
                    link=str(url_pub),
                    date=format_date_br(raw_date),
                    authors=authors_str,
                    summary=title,
                    abstract=abstract,
                    is_private=False,
                    date_published=format_date_br(raw_date),
                    date_iso=parse_date_sort_key(raw_date),
                    doi=_extract_doi(current_pub),
                    pages=str(current_pub.get("pages") or ""),
                    keywords=_extract_localized_list(current_pub.get("keywords")),
                    subjects=_extract_localized_list(current_pub.get("subjects")),
                    language=str(current_pub.get("locale") or current_pub.get("language") or ""),
                    license_url=str(current_pub.get("licenseUrl") or ""),
                    url_published=str(current_pub.get("urlPublished") or ""),
                    galleys=_extract_galleys(current_pub, self.base_url, art_id),
                )
            )
        return items

    def get_submissions_private(self, params: dict[str, Any] | None = None) -> list[OJSItem]:
        """Fetch submissions from the OJS 3.x private API, extracting rich metadata."""
        data = self._req("submissions", params=params)
        if not isinstance(data, dict):
            return []

        parsed: list[OJSItem] = []
        for item in (data.get("items") or []):
            if not isinstance(item, dict):
                continue
            pubs = item.get("publications") or []
            current_pub = pubs[-1] if pubs and isinstance(pubs[-1], dict) else {}
            item_id = item.get("id", 0)
            title = clean_html(
                get_localized_data(current_pub.get("fullTitle") or current_pub.get("title") or item.get("title"))
            ) or f"#{item_id}"
            abstract = clean_html(get_localized_data(current_pub.get("abstract")))

            stage_id = int(item.get("stageId") or 0)
            stage_label = get_stage_name(stage_id)
            status_label = clean_html(str(item.get("statusLabel") or ""))
            full_status = f"{stage_label} ({status_label})" if status_label else stage_label

            authors_str = _extract_authors(current_pub.get("authors"), _("Author (Me)"))
            raw_submitted = item.get("dateSubmitted")
            raw_modified = item.get("lastModified")
            raw_published = current_pub.get("datePublished") or item.get("datePublished")
            sort_date = raw_published or raw_modified or raw_submitted

            parsed.append(
                OJSItem(
                    id=item_id,
                    title=title,
                    link=str(item.get("urlWorkflow") or f"{self.base_url}/workflow/access/{item_id}"),
                    date=format_date_br(raw_submitted),
                    authors=authors_str,
                    summary=full_status,
                    abstract=abstract,
                    is_private=True,
                    date_modified=format_date_br(raw_modified),
                    stage_id=stage_id,
                    stage_label=stage_label,
                    status_label=status_label,
                    date_published=format_date_br(raw_published),
                    date_iso=parse_date_sort_key(sort_date),
                    doi=_extract_doi(current_pub),
                    pages=str(current_pub.get("pages") or ""),
                    keywords=_extract_localized_list(current_pub.get("keywords")),
                    subjects=_extract_localized_list(current_pub.get("subjects")),
                    language=str(
                        current_pub.get("locale")
                        or current_pub.get("language")
                        or item.get("locale")
                        or ""
                    ),
                    license_url=str(current_pub.get("licenseUrl") or ""),
                    url_published=str(current_pub.get("urlPublished") or ""),
                    galleys=_extract_galleys(current_pub, self.base_url, item_id),
                )
            )
        return parsed


# --- RSS / ATOM SUPPORT ---

def fetch_url_content(url: str, timeout: int = TIMEOUT_RSS) -> tuple[bytes, str]:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read(), response.geturl()


def find_rss_link(html_content: bytes, base_url: str) -> str | None:
    patterns = [
        r'<link[^>]+type=["\']application/rss\+xml["\'][^>]*href=["\']([^"\']+)["\']',
        r'<link[^>]+href=["\']([^"\']+)["\'][^>]*type=["\']application/rss\+xml["\']',
        r'<link[^>]+type=["\']application/atom\+xml["\'][^>]*href=["\']([^"\']+)["\']',
        r'<link[^>]+href=["\']([^"\']+)["\'][^>]*type=["\']application/atom\+xml["\']',
    ]
    try:
        html_str = html_content.decode("utf-8", errors="ignore")
        for pat in patterns:
            match = re.search(pat, html_str, re.IGNORECASE)
            if match:
                return urllib.parse.urljoin(base_url, match.group(1))
    except (re.error, UnicodeDecodeError):
        pass
    return None


def parse_rss_atom(xml_content: bytes) -> dict[str, Any]:
    try:
        root = ET.fromstring(xml_content)
    except ET.ParseError as e:
        raise ValueError("Invalid XML") from e

    data: dict[str, Any] = {
        "journal_title": _("OJS Journal"),
        "journal_desc": "",
        "items": [],
        "error": False,
    }
    ns_dc = {"dc": "http://purl.org/dc/elements/1.1/"}
    ns_atom = {"atom": "http://www.w3.org/2005/Atom"}

    channel = root.find("channel")
    if channel is not None:
        data["journal_title"] = clean_html(channel.findtext("title")) or _("Untitled")
        data["journal_desc"] = clean_html(channel.findtext("description"))

        for item in channel.findall("item"):
            author = (
                item.findtext("author")
                or item.findtext("dc:creator", namespaces=ns_dc)
                or _("Institutional")
            )
            raw_date = (
                item.findtext("pubDate")
                or item.findtext("dc:date", namespaces=ns_dc)
                or ""
            )
            desc_text = clean_html(item.findtext("description"))
            entry = OJSItem(
                id=0,
                title=clean_html(item.findtext("title")) or _("Untitled"),
                link=(item.findtext("link") or "").strip(),
                date=format_date_br(raw_date),
                summary=desc_text,
                abstract=desc_text,
                authors=clean_html(author),
                is_private=False,
                date_iso=parse_date_sort_key(raw_date),
            )
            data["items"].append(asdict(entry))

    elif root.tag.endswith("feed"):
        data["journal_title"] = (
            clean_html(root.findtext("atom:title", namespaces=ns_atom)) or _("OJS Journal")
        )
        data["journal_desc"] = clean_html(root.findtext("atom:subtitle", namespaces=ns_atom))

        for entry in root.findall("atom:entry", namespaces=ns_atom):
            link_elem = entry.find("atom:link", namespaces=ns_atom)
            href = (link_elem.get("href") or "").strip() if link_elem is not None else ""
            raw_summary = (
                entry.findtext("atom:summary", namespaces=ns_atom)
                or entry.findtext("atom:content", namespaces=ns_atom)
            )
            author_node = entry.find("atom:author", namespaces=ns_atom)
            author_name = (
                author_node.findtext("atom:name", namespaces=ns_atom)
                if author_node is not None
                else _("Institutional")
            )
            raw_date = (
                entry.findtext("atom:published", namespaces=ns_atom)
                or entry.findtext("atom:updated", namespaces=ns_atom)
                or ""
            )
            summary_text = clean_html(raw_summary)
            post = OJSItem(
                id=0,
                title=clean_html(entry.findtext("atom:title", namespaces=ns_atom)) or _("Untitled"),
                link=href,
                date=format_date_br(raw_date),
                authors=clean_html(author_name),
                summary=summary_text,
                abstract=summary_text,
                is_private=False,
                date_iso=parse_date_sort_key(raw_date),
            )
            data["items"].append(asdict(post))
    else:
        raise ValueError("Unsupported XML feed format")

    return data


def fetch_rss_fallback(url: str) -> dict[str, Any]:
    log.info("OJS RSS Fallback: %s", url)
    try:
        content, final_url = fetch_url_content(url, timeout=TIMEOUT_RSS)
        try:
            return parse_rss_atom(content)
        except ValueError:
            pass

        rss_url = find_rss_link(content, final_url)
        if rss_url:
            rss_content, _resolved = fetch_url_content(rss_url, timeout=TIMEOUT_RSS)
            return parse_rss_atom(rss_content)

        suffixes = ["/gateway/plugin/WebFeedGatewayPlugin/rss2", "/feed/rss", "/feed/atom"]
        for suffix in suffixes:
            if suffix not in url:
                try:
                    rss_content, _resolved = fetch_url_content(
                        url.rstrip("/") + suffix,
                        timeout=TIMEOUT_GUESS,
                    )
                    return parse_rss_atom(rss_content)
                except Exception:
                    continue
        return {"error": True, "msg": _("RSS Feed not found.")}
    except Exception as e:
        log.warning("RSS Failed for %s: %s", url, e)
        return {"error": True, "msg": _("Connection error: {}").format(e)}


# --- LEAN GLOBAL SEARCH ---

def _build_lean_feed_url(base_url: str) -> str:
    clean_url = base_url.strip()
    lower = clean_url.lower()
    if any(token in lower for token in ("webfeedgatewayplugin", "/rss", "/atom", "/feed", ".xml")):
        return clean_url
    return clean_url.rstrip("/") + "/gateway/plugin/WebFeedGatewayPlugin/rss2"


def search_journal(
    journal: Any,
    term: str,
    search_fields: dict[str, bool] | None = None,
    year_filter: str = "",
) -> dict[str, Any]:
    """Perform a single lean request per journal and filter matching items."""
    fields = search_fields or {
        "title": True,
        "authors": True,
        "summary": True,
        "abstract": True,
    }
    term_lower = (term or "").strip().lower()
    clean_year = (year_filter or "").strip()

    try:
        if getattr(journal, "api_key", ""):
            client = OJSClient(journal.url, journal.api_key)
            raw_items = [asdict(item) for item in client.get_submissions_private({"count": 50})]
        else:
            feed_url = _build_lean_feed_url(journal.url)
            content, _final_url = fetch_url_content(feed_url, timeout=TIMEOUT_RSS)
            parsed = parse_rss_atom(content)
            raw_items = parsed.get("items", [])
    except OJSRequestError as e:
        return {"journal": journal, "matches": [], "count": 0, "error": e.message}
    except urllib.error.HTTPError as e:
        return {
            "journal": journal,
            "matches": [],
            "count": 0,
            "error": _("HTTP error {}: {}").format(e.code, e.reason),
        }
    except urllib.error.URLError as e:
        return {
            "journal": journal,
            "matches": [],
            "count": 0,
            "error": _("Connection error: {}").format(e.reason),
        }
    except ValueError:
        return {
            "journal": journal,
            "matches": [],
            "count": 0,
            "error": _("RSS Feed not found."),
        }
    except Exception as e:
        return {"journal": journal, "matches": [], "count": 0, "error": str(e)}

    matches: list[dict[str, Any]] = []
    for item in raw_items:
        if clean_year:
            date_iso = str(item.get("date_iso") or "")
            date_disp = str(item.get("date") or "")
            if not (date_iso.startswith(clean_year) or clean_year in date_disp):
                continue

        haystack_parts: list[str] = []
        if fields.get("title", True):
            haystack_parts.append(str(item.get("title") or ""))
        if fields.get("authors", True):
            haystack_parts.append(str(item.get("authors") or ""))
        if fields.get("summary", True):
            haystack_parts.append(str(item.get("summary") or ""))
        if fields.get("abstract", True):
            haystack_parts.append(str(item.get("abstract") or ""))

        blob = " ".join(haystack_parts).lower()
        if not term_lower or term_lower in blob:
            matches.append(item)

    matches.sort(key=lambda it: str(it.get("date_iso") or ""), reverse=True)
    return {
        "journal": journal,
        "matches": matches,
        "count": len(matches),
        "error": None,
    }


# --- HYBRID FETCH INTERFACE ---

def fetch_journal_data(
    url: str,
    api_key: str = "",
    issue_id: int | str | None = None,
    journal_name: str = "",
) -> dict[str, Any]:
    client = OJSClient(url, api_key)
    result: dict[str, Any] = {
        "private_items": [],
        "public_items": [],
        "journal_title": journal_name or _("OJS Journal"),
        "journal_url": url,
        "journal_desc": "",
        "has_api_key": bool(api_key),
        "issue_mode": issue_id is not None,
        "consulted_at": format_datetime_now(),
        "private_error": "",
        "public_error": "",
        "error": False,
        "msg": "",
    }

    if api_key:
        try:
            private_list = client.get_submissions_private()
            result["private_items"] = [asdict(x) for x in private_list]
        except OJSRequestError as e:
            log.warning("OJS: Private fetch error: %s", e)
            result["private_error"] = e.message
        except Exception as e:
            log.warning("OJS: Private fetch error: %s", e)
            result["private_error"] = str(e)

    try:
        if issue_id is not None:
            items = client.get_articles_by_issue(issue_id)
            result["public_items"] = [asdict(x) for x in items]
            if not journal_name:
                result["journal_title"] = _("Issue Reader")
        else:
            rss_data = fetch_rss_fallback(url)
            if not rss_data.get("error"):
                result["public_items"] = rss_data.get("items", [])
                if not journal_name and rss_data.get("journal_title"):
                    result["journal_title"] = rss_data["journal_title"]
                result["journal_desc"] = rss_data.get("journal_desc", "")
            else:
                result["public_error"] = str(rss_data.get("msg") or "")
                result["msg"] = result["public_error"]
    except OJSRequestError as e:
        log.warning("OJS: Public fetch error: %s", e)
        result["public_error"] = e.message
        if not result["private_items"]:
            result["error"] = True
            result["msg"] = e.message
    except Exception as e:
        log.warning("OJS: Public fetch error: %s", e)
        result["public_error"] = str(e)
        if not result["private_items"]:
            result["error"] = True
            result["msg"] = str(e)

    if (
        not result["error"]
        and not result["private_items"]
        and not result["public_items"]
        and (result["private_error"] or result["public_error"])
    ):
        result["error"] = True
        errors = [e for e in (result["private_error"], result["public_error"]) if e]
        result["msg"] = " | ".join(errors)

    return result


# --- ACCESSIBLE HTML REPORT GENERATORS ---

def _esc(value: Any) -> str:
    return html.escape(str(value or ""), quote=True)


def _safe_url(value: Any) -> str:
    """Escape a URL and only allow http(s)/mailto schemes (blocks javascript:/file:)."""
    raw = str(value or "").strip()
    if not raw:
        return ""
    lower = raw.lower()
    if not lower.startswith(("http://", "https://", "mailto:")):
        return ""
    return html.escape(raw, quote=True)


def _render_link(url: Any, label_html: str) -> str:
    """Return an anchor only for safe http(s)/mailto URLs; plain text otherwise."""
    safe = _safe_url(url)
    if not safe:
        return label_html
    return f"<a href=\"{safe}\">{label_html}</a>"


def _format_submission_stage_summary(private_items: list[dict[str, Any]]) -> str:
    total = len(private_items)
    stage_counts: dict[str, int] = {}
    stage_order: dict[str, int] = {}

    for item in private_items:
        label = str(item.get("stage_label") or item.get("summary") or _("Processing"))
        stage_id = int(item.get("stage_id") or 99)
        stage_counts[label] = stage_counts.get(label, 0) + 1
        if label not in stage_order or stage_id < stage_order[label]:
            stage_order[label] = stage_id

    ordered_stages = sorted(stage_counts.keys(), key=lambda lbl: (stage_order[lbl], lbl))
    breakdown = ", ".join(
        _("{} in {}").format(stage_counts[lbl], lbl) for lbl in ordered_stages
    )
    if total == 1:
        return _("1 submission: {}").format(breakdown)
    return _("{} submissions: {}").format(total, breakdown)


def _render_extra_metadata(item: dict[str, Any]) -> str:
    parts: list[str] = []

    date_published = item.get("date_published")
    if date_published and item.get("is_private"):
        parts.append(
            f"<p><strong>{_esc(_('Published on:'))}</strong> {_esc(date_published)}</p>"
        )

    doi = item.get("doi")
    if doi:
        parts.append(f"<p><strong>{_esc(_('DOI:'))}</strong> {_esc(doi)}</p>")

    pages = item.get("pages")
    if pages:
        parts.append(f"<p><strong>{_esc(_('Pages:'))}</strong> {_esc(pages)}</p>")

    language = item.get("language")
    if language:
        parts.append(f"<p><strong>{_esc(_('Language:'))}</strong> {_esc(language)}</p>")

    keywords = item.get("keywords") or []
    if keywords:
        kw_text = ", ".join(str(k) for k in keywords if k)
        if kw_text:
            parts.append(
                f"<p><strong>{_esc(_('Keywords:'))}</strong> {_esc(kw_text)}</p>"
            )

    subjects = item.get("subjects") or []
    if subjects:
        subj_text = ", ".join(str(s) for s in subjects if s)
        if subj_text:
            parts.append(
                f"<p><strong>{_esc(_('Subjects:'))}</strong> {_esc(subj_text)}</p>"
            )

    url_published = item.get("url_published")
    if url_published and url_published != item.get("link"):
        safe_url = _safe_url(url_published)
        if safe_url:
            parts.append(
                f"<p><strong>{_esc(_('Published URL:'))}</strong> "
                f"<a href=\"{safe_url}\">{safe_url}</a></p>"
            )

    license_url = item.get("license_url")
    if license_url:
        safe_lic = _safe_url(license_url)
        if safe_lic:
            parts.append(
                f"<p><strong>{_esc(_('License:'))}</strong> "
                f"<a href=\"{safe_lic}\">{safe_lic}</a></p>"
            )

    galleys = item.get("galleys") or []
    if galleys:
        links = []
        for g in galleys:
            if isinstance(g, dict) and g.get("url"):
                g_label = _esc(g.get("label") or _("File"))
                g_url = _safe_url(g["url"])
                if g_url:
                    links.append(f"<a href=\"{g_url}\">{g_label}</a>")
                else:
                    links.append(g_label)
        if links:
            parts.append(
                f"<p><strong>{_esc(_('Files:'))}</strong> {' | '.join(links)}</p>"
            )

    return "".join(parts)


def generate_report_html(data: dict[str, Any]) -> str:
    """Generate an accessible HTML dashboard for NVDA browseableMessage."""
    if data.get("error"):
        err_title = _esc(_("Error"))
        err_msg = _esc(data.get("msg") or _("An unknown error occurred."))
        return f"<main role=\"main\"><h1>{err_title}</h1><p>{err_msg}</p></main>"

    title = data.get("journal_title") or _("Journal")
    journal_url = data.get("journal_url") or ""
    desc = data.get("journal_desc") or ""
    has_api_key = bool(data.get("has_api_key"))
    consulted_at = data.get("consulted_at") or format_datetime_now()
    private_error = data.get("private_error") or ""
    public_error = data.get("public_error") or ""

    private_items = list(data.get("private_items") or [])
    public_items = list(data.get("public_items") or [])
    if not public_items and "items" in data:
        public_items = list(data.get("items") or [])

    parts: list[str] = [
        "<main role=\"main\" style=\"font-family: sans-serif; line-height: 1.5;\">",
        "<header style=\"border-bottom: 2px solid #1a5276; padding-bottom: 10px; margin-bottom: 16px;\">",
        f"<h1 id=\"journal-title\" style=\"color: #1a252f; margin-bottom: 6px;\">{_esc(title)}</h1>",
    ]

    if journal_url:
        safe_jurl = _safe_url(journal_url)
        if safe_jurl:
            parts.append(
                f"<p><strong>{_esc(_('URL:'))}</strong> <a href=\"{safe_jurl}\">{safe_jurl}</a></p>"
            )

    if has_api_key:
        parts.append(
            f"<p><strong>{_esc(_('Mode:'))}</strong> {_esc(_('Private Dashboard'))}</p>"
        )

    parts.append(
        f"<p><strong>{_esc(_('Consulted at:'))}</strong> {_esc(consulted_at)}</p>"
    )

    if desc:
        parts.append(
            "<div role=\"note\" style=\"margin-top: 8px; border-left: 3px solid #999; padding-left: 10px;\">"
            f"{_esc(desc)}</div>"
        )
    parts.append("</header>")

    # Section 1: My Submissions (always first when available or when private API failed)
    if private_items or (has_api_key and private_error) or has_api_key:
        parts.append(
            "<section aria-labelledby=\"sec-private\" style=\"margin-bottom: 24px;\">"
            f"<h2 id=\"sec-private\" style=\"color: #1a5276;\">{_esc(_('My Submissions'))}</h2>"
        )

        if private_error:
            parts.append(
                f"<p><strong>{_esc(_('Error:'))}</strong> {_esc(private_error)}</p>"
            )
        elif not private_items:
            parts.append(f"<p>{_esc(_('No submissions found.'))}</p>")

        if private_items:
            stage_summary = _format_submission_stage_summary(private_items)
            parts.append(f"<p>{_esc(stage_summary)}</p>")

            sorted_private = sorted(
                private_items,
                key=lambda it: (int(it.get("stage_id") or 99), str(it.get("id") or "")),
            )

            for item in sorted_private:
                sub_id = _esc(item.get("id"))
                sub_title = _esc(item.get("title") or _("Untitled"))
                sub_authors = _esc(item.get("authors") or _("Author (Me)"))
                sub_status = _esc(item.get("summary") or item.get("stage_label") or _("Processing"))
                sub_date = _esc(item.get("date"))
                sub_modified = _esc(item.get("date_modified"))
                sub_abstract = item.get("abstract") or ""

                parts.append(
                    "<article style=\"background-color: #f4f6f7; padding: 12px; margin-bottom: 14px; "
                    "border-left: 5px solid #1a5276;\">"
                    f"<h3 style=\"margin-top: 0;\">{_render_link(item.get('link'), f'#{sub_id} — {sub_title}')}</h3>"
                    f"<p><strong>{_esc(_('Authors:'))}</strong> {sub_authors}</p>"
                    f"<p><strong>{_esc(_('Status:'))}</strong> {sub_status}</p>"
                )
                if sub_date:
                    parts.append(
                        f"<p><strong>{_esc(_('Submitted on:'))}</strong> {sub_date}</p>"
                    )
                if sub_modified:
                    parts.append(
                        f"<p><strong>{_esc(_('Last Activity:'))}</strong> {sub_modified}</p>"
                    )
                parts.append(_render_extra_metadata(item))
                if sub_abstract:
                    parts.append(
                        "<details style=\"margin-top: 6px;\">"
                        f"<summary>{_esc(_('Read Full Abstract'))}</summary>"
                        f"<p>{_esc(sub_abstract)}</p>"
                        "</details>"
                    )
                parts.append("</article>")
        parts.append("</section>")

    # Section 2: Latest Articles from the Journal
    if public_items or public_error:
        if data.get("issue_mode"):
            section_title = _("Issue Articles")
        else:
            section_title = _("Latest Articles from the Journal")

        parts.append(
            "<section aria-labelledby=\"sec-public\">"
            f"<h2 id=\"sec-public\" style=\"color: #7b241c;\">{_esc(section_title)}</h2>"
        )

        if public_error:
            parts.append(
                f"<p><strong>{_esc(_('Notice:'))}</strong> {_esc(public_error)}</p>"
            )

        if public_items:
            count_pub = len(public_items)
            count_text = (
                _("1 article") if count_pub == 1 else _("{} articles").format(count_pub)
            )
            parts.append(f"<p>{_esc(count_text)}</p>")

            for item in public_items:
                art_title = _esc(item.get("title") or _("Untitled"))
                art_authors = _esc(item.get("authors") or _("Author not specified"))
                art_date = _esc(item.get("date"))
                art_summary = str(item.get("summary") or "")
                art_abstract = str(item.get("abstract") or "")

                parts.append(
                    "<article style=\"margin-bottom: 24px; border-left: 4px solid #ccc; padding-left: 10px;\">"
                    f"<h3>{_render_link(item.get('link'), art_title)}</h3>"
                    f"<p><strong>{_esc(_('Authors:'))}</strong> {art_authors}</p>"
                )
                if art_date:
                    parts.append(
                        f"<p><strong>{_esc(_('Published on:'))}</strong> {art_date}</p>"
                    )
                parts.append(_render_extra_metadata(item))
                if art_summary and art_summary != (item.get("title") or ""):
                    parts.append(f"<div>{_esc(art_summary)}</div>")
                if art_abstract and art_abstract != art_summary:
                    parts.append(
                        "<details style=\"margin-top: 6px;\">"
                        f"<summary>{_esc(_('Read Full Abstract'))}</summary>"
                        f"<p>{_esc(art_abstract)}</p>"
                        "</details>"
                    )
                parts.append("</article>")
        parts.append("</section>")

    if not private_items and not public_items and not private_error and not public_error:
        parts.append(f"<p>{_esc(_('No articles found.'))}</p>")

    parts.append("</main>")
    return "".join(parts)


def generate_search_report_html(
    term: str,
    journal_results: list[dict[str, Any]],
    year_filter: str = "",
    active_fields: list[str] | None = None,
) -> str:
    """Generate an accessible HTML report for global search results."""
    total_matches = sum(int(r.get("count") or 0) for r in journal_results)
    error_count = sum(1 for r in journal_results if r.get("error"))
    total_journals = len(journal_results)

    parts: list[str] = [
        "<main role=\"main\" style=\"font-family: sans-serif; line-height: 1.5;\">",
        "<header style=\"border-bottom: 2px solid #1a5276; padding-bottom: 10px; margin-bottom: 16px;\">",
        f"<h1>{_esc(_('Search Results'))}</h1>",
        f"<p><strong>{_esc(_('Term:'))}</strong> {_esc(term)}</p>",
    ]

    if year_filter:
        parts.append(
            f"<p><strong>{_esc(_('Year filter:'))}</strong> {_esc(year_filter)}</p>"
        )

    if active_fields:
        parts.append(
            f"<p><strong>{_esc(_('Searched fields:'))}</strong> {_esc(', '.join(active_fields))}</p>"
        )

    summary_line = _("{} matches found across {} journals.").format(
        total_matches, total_journals
    )
    if error_count > 0:
        summary_line += " " + _("{} journals reported errors.").format(error_count)
    parts.append(f"<p><strong>{_esc(_('Summary:'))}</strong> {_esc(summary_line)}</p>")
    parts.append(
        f"<p><strong>{_esc(_('Consulted at:'))}</strong> {_esc(format_datetime_now())}</p>"
    )
    parts.append("</header>")

    for idx, res in enumerate(journal_results, start=1):
        journal = res["journal"]
        j_name = journal.name
        error_msg = res.get("error")
        matches = res.get("matches") or []
        sec_id = f"journal-result-{idx}"

        if error_msg:
            status_suffix = _("network error: {}").format(error_msg)
        elif not matches:
            status_suffix = _("0 found")
        elif len(matches) == 1:
            status_suffix = _("1 found")
        else:
            status_suffix = _("{} found").format(len(matches))

        parts.append(
            f"<section aria-labelledby=\"{sec_id}\" style=\"margin-bottom: 20px;\">"
            f"<h2 id=\"{sec_id}\">{_esc(j_name)} — {_esc(status_suffix)}</h2>"
        )

        if error_msg:
            parts.append(
                f"<p><strong>{_esc(_('Error:'))}</strong> {_esc(error_msg)}</p>"
            )
        elif not matches:
            parts.append(f"<p>{_esc(_('No matches in this journal.'))}</p>")
        else:
            for item in matches:
                art_title = _esc(item.get("title") or _("Untitled"))
                art_authors = _esc(item.get("authors") or _("Author not specified"))
                art_date = _esc(item.get("date"))
                art_summary = str(item.get("summary") or "")
                art_abstract = str(item.get("abstract") or "")

                parts.append(
                    "<article style=\"margin-bottom: 18px; border-left: 3px solid #ccc; padding-left: 10px;\">"
                    f"<h3>{_render_link(item.get('link'), art_title)}</h3>"
                    f"<p><strong>{_esc(_('Authors:'))}</strong> {art_authors}</p>"
                )
                if art_date:
                    date_label = _('Submitted on:') if item.get("is_private") else _('Published on:')
                    parts.append(
                        f"<p><strong>{_esc(date_label)}</strong> {art_date}</p>"
                    )
                if art_summary and art_summary != (item.get("title") or ""):
                    parts.append(f"<div>{_esc(art_summary)}</div>")
                if art_abstract and art_abstract != art_summary:
                    parts.append(
                        "<details style=\"margin-top: 6px;\">"
                        f"<summary>{_esc(_('Read Full Abstract'))}</summary>"
                        f"<p>{_esc(art_abstract)}</p>"
                        "</details>"
                    )
                parts.append("</article>")
        parts.append("</section>")

    if total_matches == 0 and error_count == 0:
        parts.append(f"<p>{_esc(_('No matches found.'))}</p>")

    parts.append("</main>")
    return "".join(parts)
