"""AddonTemplate-compatible typing definitions for buildVars.py."""

from typing import Dict, Optional, TypedDict


class AddonInfo(dict):
    """Addon metadata container compatible with NV Access AddonTemplate."""

    def __init__(
        self,
        *,
        addon_name: str,
        addon_summary: str,
        addon_description: str,
        addon_version: str,
        addon_changelog: str,
        addon_author: str,
        addon_url: Optional[str],
        addon_sourceURL: Optional[str] = None,
        addon_docFileName: str = "readme.html",
        addon_minimumNVDAVersion: str = "2026.1",
        addon_lastTestedNVDAVersion: str = "2026.3.3",
        addon_updateChannel: Optional[str] = None,
        addon_license: Optional[str] = None,
        addon_licenseURL: Optional[str] = None,
    ):
        super().__init__(
            addon_name=addon_name,
            addon_summary=addon_summary,
            addon_description=addon_description,
            addon_version=addon_version,
            addon_changelog=addon_changelog,
            addon_author=addon_author,
            addon_url=addon_url,
            addon_sourceURL=addon_sourceURL or addon_url,
            addon_docFileName=addon_docFileName,
            addon_minimumNVDAVersion=addon_minimumNVDAVersion,
            addon_lastTestedNVDAVersion=addon_lastTestedNVDAVersion,
            addon_updateChannel=addon_updateChannel,
            addon_license=addon_license,
            addon_licenseURL=addon_licenseURL,
        )


BrailleTables = Dict[str, Dict[str, object]]
SymbolDictionaries = Dict[str, Dict[str, object]]
SpeechDictionaries = Dict[str, Dict[str, object]]
