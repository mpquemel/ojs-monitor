# -*- coding: UTF-8 -*-
"""Build customizations for the ojs_monitor NVDA add-on (AddonTemplate layout)."""

from site_scons.site_tools.NVDATool.typings import AddonInfo, BrailleTables, SymbolDictionaries, SpeechDictionaries
from site_scons.site_tools.NVDATool.utils import _

addon_info = AddonInfo(
    addon_name="ojs_monitor",
    addon_summary=_('OJS Monitor Reader'),
    addon_description=_('Allows accessible reading and monitoring of publications in scientific journals based on the OJS (Open Journal Systems) platform. Includes a private submissions dashboard, global search with filters, and connection validation.'),
    addon_version="1.0.0",
    addon_changelog=_('Initial public release.\nAccessible OJS dashboard with private submissions grouped by workflow stage (status, dates, DOI, pages, keywords, subjects, license, galley/PDF links, expandable abstracts) and the journal\'s latest articles.\nGlobal search across registered journals with year and field filters and explicit per-journal status.\nOptional OJS 3.x API key for the private submissions dashboard (sent only to the journal\'s own server).\nSettings panel: register journals, validate URLs, test connection and API key, import/export the journal list as JSON (API keys excluded by default).\n17 languages for interface and documentation.\nBugfix: when a public OJS 3.x journal rejects /api/v1/issues (401/403/404 — typical without an API key), the "Read issues" flow now falls back to the public RSS feed instead of surfacing an error. Journal URLs are normalized (whitespace, trailing slash, fragment stripped; www. redirects resolved).'),
    addon_author="Melhym Quemel <mpquemel@gmail.com>",
    addon_url="https://github.com/mpquemel/ojs-monitor",
    addon_sourceURL="https://github.com/mpquemel/ojs-monitor",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2026.1",
    addon_lastTestedNVDAVersion="2026.3.3",
    addon_updateChannel=None,
    addon_license="GPL 2",
    addon_licenseURL="https://www.gnu.org/licenses/gpl-2.0.html",
)

pythonSources: list[str] = [
    "addon/globalPlugins/ojs_monitor/*.py",
]

i18nSources: list[str] = pythonSources + ["buildVars.py"]

excludedFiles: list[str] = [
    "**/__pycache__/*",
    "**/*.pyc",
    "**/*.pyo",
    "**/*.pot",
    "**/*.tmp",
    "**/.DS_Store",
]

baseLanguage: str = "en"

markdownExtensions: list[str] = [
    "markdown.extensions.tables",
    "markdown.extensions.toc",
    "markdown.extensions.nl2br",
    "markdown.extensions.extra",
]

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}
speechDictionaries: SpeechDictionaries = {}
