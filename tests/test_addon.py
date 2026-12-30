"""Headless tests for the ojs_monitor NVDA add-on."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
sys.path.insert(0, str(ADDON_DIR / "globalPlugins"))


def test_import_addon():
    import ojs_monitor  # noqa: F401

    assert hasattr(ojs_monitor, "GlobalPlugin")


def test_url_validation():
    from ojs_monitor.config import validate_url

    ok, _ = validate_url("https://ojs.example.org/index.php/rev")
    assert ok
    bad, _msg = validate_url("not a url")
    assert not bad
    bad2, _msg2 = validate_url("")
    assert not bad2


def test_journal_from_dict_roundtrip():
    from ojs_monitor.config import Journal

    j = Journal.from_dict({"id": "abc", "name": "Revista", "url": "https://x.org", "enabled": True})
    assert j.id == "abc"
    assert j.enabled is True
    data = j.to_export_dict()
    assert "api_key" not in data


def test_url_normalization_strips_fragment():
    from ojs_monitor import api

    normalized = api.normalize_journal_url("https://www.example.org/rev#homepageIssue")
    assert "#" not in normalized


def test_api_unavailable_sentinel_exists():
    from ojs_monitor import api

    assert hasattr(api, "API_UNAVAILABLE")
    assert isinstance(api.API_UNAVAILABLE, str)


def test_docs_exist_for_all_locales():
    doc_dir = ADDON_DIR / "doc"
    langs = [d.name for d in doc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        assert (doc_dir / lang / "readme.md").is_file(), lang
        assert (doc_dir / lang / "readme.html").is_file(), lang


def test_locales_have_po_mo_and_manifest():
    loc_dir = ADDON_DIR / "locale"
    langs = [d.name for d in loc_dir.iterdir() if d.is_dir()]
    assert len(langs) == 17, langs
    for lang in langs:
        base = loc_dir / lang
        assert (base / "LC_MESSAGES" / "nvda.po").is_file(), lang
        assert (base / "LC_MESSAGES" / "nvda.mo").is_file(), lang
        assert (base / "manifest.ini").is_file(), lang
