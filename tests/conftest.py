"""Headless NVDA runtime stubs and fixtures for SatTracker pytest suite."""

from __future__ import annotations

import logging
import os
import sys
import tempfile
import types
from pathlib import Path
from typing import Any, Callable, Dict, List

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
if str(ADDON_DIR) not in sys.path:
    sys.path.insert(0, str(ADDON_DIR))


def _install_nvda_stubs() -> None:
    """Install lightweight NVDA module stubs so the add-on runs headlessly in pytest."""
    # 1. logHandler
    log_mod = types.ModuleType("logHandler")
    log_mod.log = logging.getLogger("test_addon.test")  # type: ignore[attr-defined]
    sys.modules.setdefault("logHandler", log_mod)

    # 2. globalVars
    gv_mod = types.ModuleType("globalVars")
    default_cfg_dir = tempfile.mkdtemp(prefix="test_addon_test_cfg_")
    gv_mod.appArgs = types.SimpleNamespace(configPath=default_cfg_dir, secure=False)  # type: ignore[attr-defined]
    sys.modules.setdefault("globalVars", gv_mod)

    # 3. NVDAState
    state_mod = types.ModuleType("NVDAState")
    state_mod._allow_disk = True  # type: ignore[attr-defined]
    state_mod.shouldWriteToDisk = lambda: state_mod._allow_disk  # type: ignore[attr-defined]
    sys.modules.setdefault("NVDAState", state_mod)

    # 4. utils.security
    utils_mod = types.ModuleType("utils")
    sec_mod = types.ModuleType("utils.security")
    sec_mod._secure_desktop = False  # type: ignore[attr-defined]
    sec_mod.isRunningOnSecureDesktop = lambda: sec_mod._secure_desktop  # type: ignore[attr-defined]
    utils_mod.security = sec_mod  # type: ignore[attr-defined]
    sys.modules.setdefault("utils", utils_mod)
    sys.modules.setdefault("utils.security", sec_mod)

    # 5. config (with dict-like conf, spec, post_configProfileSwitch, and configSections)
    class _ConfDict(dict):
        def __init__(self) -> None:
            super().__init__()
            self.spec: Dict[str, Any] = {}

        def save(self) -> None:
            pass

    class _Action:
        def __init__(self) -> None:
            self.handlers: List[Callable] = []

        def register(self, cb: Callable) -> None:
            if cb not in self.handlers:
                self.handlers.append(cb)

        def unregister(self, cb: Callable) -> None:
            if cb in self.handlers:
                self.handlers.remove(cb)

        def notify(self) -> None:
            for cb in list(self.handlers):
                cb()

    class _ConfigSections:
        def __init__(self) -> None:
            self.registered: Dict[str, Dict[str, Any]] = {}

        def registerSection(self, name: str, spec: Dict[str, Any], isBaseOnly: bool = False) -> None:
            self.registered[name] = {"spec": dict(spec), "isBaseOnly": isBaseOnly}

        def unregisterSection(self, name: str) -> None:
            self.registered.pop(name, None)

    cfg_mod = types.ModuleType("config")
    cfg_mod.conf = _ConfDict()  # type: ignore[attr-defined]
    cfg_mod.post_configProfileSwitch = _Action()  # type: ignore[attr-defined]
    cfg_mod.configSections = _ConfigSections()  # type: ignore[attr-defined]
    sys.modules.setdefault("config", cfg_mod)

    # 6. addonHandler
    ah_mod = types.ModuleType("addonHandler")
    def _init_translation() -> None:
        import builtins

        builtins._ = lambda s: s  # type: ignore[attr-defined]
        builtins.ngettext = lambda s, p, n: s if n == 1 else p  # type: ignore[attr-defined]

    ah_mod.initTranslation = _init_translation  # type: ignore[attr-defined]
    sys.modules.setdefault("addonHandler", ah_mod)

    # 7. globalPluginHandler
    gph_mod = types.ModuleType("globalPluginHandler")

    class _GlobalPlugin:
        def __init__(self) -> None:
            pass

        def terminate(self) -> None:
            pass

    gph_mod.GlobalPlugin = _GlobalPlugin  # type: ignore[attr-defined]
    sys.modules.setdefault("globalPluginHandler", gph_mod)

    # 8. scriptHandler
    sh_mod = types.ModuleType("scriptHandler")
    sh_mod._last_repeat_count = 0  # type: ignore[attr-defined]

    def _script(
        description: str = "",
        category: str | None = None,
        gesture: str | None = None,
        gestures: list[str] | None = None,
        canPropagate: bool = False,
        bypassInputHelp: bool = False,
        allowInSleepMode: bool = False,
        resumeSayAllMode: int | None = None,
        speakOnDemand: bool = False,
    ):
        def _decorator(func):
            func.__doc__ = description
            func.category = category
            func.speakOnDemand = speakOnDemand
            all_gestures: List[str] = []
            if gesture:
                all_gestures.append(gesture)
            if gestures:
                all_gestures.extend(gestures)
            func.gestures = all_gestures
            return func

        return _decorator

    sh_mod.script = _script  # type: ignore[attr-defined]
    sh_mod.getLastScriptRepeatCount = lambda: sh_mod._last_repeat_count  # type: ignore[attr-defined]
    sys.modules.setdefault("scriptHandler", sh_mod)

    # 9. ui & tones & queueHandler
    ui_mod = types.ModuleType("ui")
    ui_mod.messages = []  # type: ignore[attr-defined]
    ui_mod.browseable_messages = []  # type: ignore[attr-defined]

    def _message(text: str) -> None:
        ui_mod.messages.append(text)  # type: ignore[attr-defined]

    def _browseable(
        message: str,
        title: str | None = None,
        isHtml: bool = False,
        closeButton: bool = False,
        copyButton: bool = False,
    ) -> None:
        ui_mod.browseable_messages.append(  # type: ignore[attr-defined]
            {
                "message": message,
                "title": title,
                "isHtml": isHtml,
                "closeButton": closeButton,
                "copyButton": copyButton,
            }
        )

    ui_mod.message = _message  # type: ignore[attr-defined]
    ui_mod.browseableMessage = _browseable  # type: ignore[attr-defined]
    sys.modules.setdefault("ui", ui_mod)

    tones_mod = types.ModuleType("tones")
    tones_mod.beeps = []  # type: ignore[attr-defined]
    tones_mod.beep = lambda hz, length: tones_mod.beeps.append((hz, length))  # type: ignore[attr-defined]
    sys.modules.setdefault("tones", tones_mod)

    qh_mod = types.ModuleType("queueHandler")
    qh_mod.eventQueue = object()  # type: ignore[attr-defined]
    qh_mod.queueFunction = lambda _q, fn, *a, **kw: fn(*a, **kw)  # type: ignore[attr-defined]
    sys.modules.setdefault("queueHandler", qh_mod)

    # 10. wx stub
    wx_mod = types.ModuleType("wx")

    class _EvtHandler:
        def __init__(self) -> None:
            self._bindings: List[Any] = []

        def Bind(self, event, handler, source=None, id=None) -> None:
            self._bindings.append((event, handler, source, id))

        def Unbind(self, event, source=None, id=None, handler=None) -> bool:
            self._bindings = [b for b in self._bindings if b[0] != event]
            return True

    class _Timer:
        def __init__(self, owner=None) -> None:
            self.owner = owner
            self.running = False
            self.interval_ms = 0

        def Start(self, ms: int) -> bool:
            self.running = True
            self.interval_ms = ms
            return True

        def Stop(self) -> None:
            self.running = False

        def IsRunning(self) -> bool:
            return self.running

    class _MenuItem:
        _counter = 100

        def __init__(self, item_id: int, label: str) -> None:
            self._id = item_id if item_id > 0 else self._next_id()
            self.label = label

        @classmethod
        def _next_id(cls) -> int:
            cls._counter += 1
            return cls._counter

        def GetId(self) -> int:
            return self._id

    class _Menu:
        def __init__(self) -> None:
            self.items: List[_MenuItem] = []

        def Append(self, item_id: int, label: str) -> _MenuItem:
            mi = _MenuItem(item_id, label)
            self.items.append(mi)
            return mi

        def Remove(self, item: _MenuItem) -> None:
            if item in self.items:
                self.items.remove(item)

    class _Window(_EvtHandler):
        def __init__(self, *args, **kwargs) -> None:
            super().__init__()

    class _Dialog(_Window):
        def ShowModal(self) -> int:
            return wx_mod.ID_OK

        def EndModal(self, code: int) -> None:
            pass

        def Destroy(self) -> None:
            pass

        def SetEscapeId(self, _id: int) -> None:
            pass

        def CenterOnScreen(self) -> None:
            pass

        def SetSizer(self, _sizer) -> None:
            pass

        def SetSizerAndFit(self, _sizer) -> None:
            pass

        def CreateButtonSizer(self, _flags: int):
            return object()

    wx_mod.EvtHandler = _EvtHandler  # type: ignore[attr-defined]
    wx_mod.Timer = _Timer  # type: ignore[attr-defined]
    wx_mod.TimerEvent = object  # type: ignore[attr-defined]
    wx_mod.CommandEvent = object  # type: ignore[attr-defined]
    wx_mod.Window = _Window  # type: ignore[attr-defined]
    wx_mod.Dialog = _Dialog  # type: ignore[attr-defined]
    wx_mod.Sizer = object  # type: ignore[attr-defined]
    wx_mod.BoxSizer = lambda *a, **kw: types.SimpleNamespace(Add=lambda *x, **k: None)  # type: ignore[attr-defined]
    wx_mod.StaticBox = lambda *a, **kw: object()  # type: ignore[attr-defined]
    wx_mod.StaticBoxSizer = lambda *a, **kw: object()  # type: ignore[attr-defined]
    wx_mod.StaticText = lambda *a, **kw: types.SimpleNamespace(SetLabel=lambda *x: None)  # type: ignore[attr-defined]
    wx_mod.TextCtrl = object  # type: ignore[attr-defined]
    wx_mod.Choice = object  # type: ignore[attr-defined]
    wx_mod.ComboBox = object  # type: ignore[attr-defined]
    wx_mod.SpinCtrl = object  # type: ignore[attr-defined]
    wx_mod.CheckBox = object  # type: ignore[attr-defined]
    wx_mod.CheckListBox = object  # type: ignore[attr-defined]
    wx_mod.ListCtrl = object  # type: ignore[attr-defined]
    wx_mod.Button = object  # type: ignore[attr-defined]
    wx_mod.MenuItem = _MenuItem  # type: ignore[attr-defined]
    wx_mod.Menu = _Menu  # type: ignore[attr-defined]
    wx_mod.EVT_TIMER = "EVT_TIMER"  # type: ignore[attr-defined]
    wx_mod.EVT_MENU = "EVT_MENU"  # type: ignore[attr-defined]
    wx_mod.EVT_BUTTON = "EVT_BUTTON"  # type: ignore[attr-defined]
    wx_mod.EVT_CHOICE = "EVT_CHOICE"  # type: ignore[attr-defined]
    wx_mod.EVT_TEXT = "EVT_TEXT"  # type: ignore[attr-defined]
    wx_mod.ID_ANY = -1  # type: ignore[attr-defined]
    wx_mod.ID_OK = 5100  # type: ignore[attr-defined]
    wx_mod.ID_CANCEL = 5101  # type: ignore[attr-defined]
    wx_mod.ID_CLOSE = 5102  # type: ignore[attr-defined]
    wx_mod.OK = 4  # type: ignore[attr-defined]
    wx_mod.CANCEL = 16  # type: ignore[attr-defined]
    wx_mod.VERTICAL = 8  # type: ignore[attr-defined]
    wx_mod.HORIZONTAL = 4  # type: ignore[attr-defined]
    wx_mod.EXPAND = 8192  # type: ignore[attr-defined]
    wx_mod.ALL = 240  # type: ignore[attr-defined]
    wx_mod.DEFAULT_DIALOG_STYLE = 1  # type: ignore[attr-defined]
    wx_mod.RESIZE_BORDER = 2  # type: ignore[attr-defined]
    wx_mod.TE_MULTILINE = 32  # type: ignore[attr-defined]
    wx_mod.TE_READONLY = 16  # type: ignore[attr-defined]
    wx_mod.HSCROLL = 64  # type: ignore[attr-defined]
    wx_mod.CB_DROPDOWN = 32  # type: ignore[attr-defined]
    wx_mod.LC_REPORT = 32  # type: ignore[attr-defined]
    wx_mod.LC_SINGLE_SEL = 8192  # type: ignore[attr-defined]
    wx_mod.BORDER_SUNKEN = 32768  # type: ignore[attr-defined]
    wx_mod.CallAfter = lambda fn, *a, **kw: fn(*a, **kw)  # type: ignore[attr-defined]
    sys.modules.setdefault("wx", wx_mod)

    # 11. gui, gui.guiHelper, gui.settingsDialogs, gui.message
    gui_mod = types.ModuleType("gui")
    gui_helper_mod = types.ModuleType("gui.guiHelper")
    gui_helper_mod.BORDER_FOR_DIALOGS = 10  # type: ignore[attr-defined]
    gui_helper_mod.BoxSizerHelper = object  # type: ignore[attr-defined]
    gui_helper_mod.ButtonHelper = object  # type: ignore[attr-defined]

    sd_mod = types.ModuleType("gui.settingsDialogs")

    class _SettingsPanel(_Window):
        title = ""

        def makeSettings(self, settingsSizer) -> None:
            pass

        def onSave(self) -> None:
            pass

    class _NVDASettingsDialog:
        categoryClasses: List[type] = []

    sd_mod.SettingsPanel = _SettingsPanel  # type: ignore[attr-defined]
    sd_mod.NVDASettingsDialog = _NVDASettingsDialog  # type: ignore[attr-defined]

    msg_mod = types.ModuleType("gui.message")
    msg_mod.DialogType = types.SimpleNamespace(STANDARD=0, WARNING=1, ERROR=2)  # type: ignore[attr-defined]
    msg_mod.DefaultButtonSet = types.SimpleNamespace(YES_NO=1, OK_CANCEL=2)  # type: ignore[attr-defined]
    msg_mod.ReturnCode = types.SimpleNamespace(OK=1, CANCEL=2, YES=3, NO=4)  # type: ignore[attr-defined]

    class _MessageDialog:
        def __init__(self, *args, **kwargs) -> None:
            pass

        def ShowModal(self) -> int:
            return msg_mod.ReturnCode.YES

        def Destroy(self) -> None:
            pass

    msg_mod.MessageDialog = _MessageDialog  # type: ignore[attr-defined]

    class _SysTrayIcon(_EvtHandler):
        def __init__(self) -> None:
            super().__init__()
            self.toolsMenu = _Menu()

    class _MainFrame:
        def __init__(self) -> None:
            self.sysTrayIcon = _SysTrayIcon()
            self.pre_popup_calls = 0
            self.post_popup_calls = 0

        def prePopup(self) -> None:
            self.pre_popup_calls += 1

        def postPopup(self) -> None:
            self.post_popup_calls += 1

        def popupSettingsDialog(self, _dlg_cls, _panel_cls=None) -> None:
            pass

    gui_mod.mainFrame = _MainFrame()  # type: ignore[attr-defined]
    gui_mod.guiHelper = gui_helper_mod  # type: ignore[attr-defined]
    gui_mod.settingsDialogs = sd_mod  # type: ignore[attr-defined]
    gui_mod.message = msg_mod  # type: ignore[attr-defined]

    sys.modules.setdefault("gui", gui_mod)
    sys.modules.setdefault("gui.guiHelper", gui_helper_mod)
    sys.modules.setdefault("gui.settingsDialogs", sd_mod)
    sys.modules.setdefault("gui.message", msg_mod)

    # 11. api stub (clipboard / focus helpers)
    api_mod = types.ModuleType("api")
    api_mod._clip = "1234-5678"
    api_mod.getClipData = lambda: api_mod._clip  # type: ignore[attr-defined]
    api_mod.getFocus = lambda: None  # type: ignore[attr-defined]
    sys.modules.setdefault("api", api_mod)

    # 12. speech stub
    speech_mod = types.ModuleType("speech")
    speech_mod.Spri = types.SimpleNamespace(NOW=100, NEXT=50, BACKGROUND=10)  # type: ignore[attr-defined]
    speech_mod.speakText = lambda *a, **k: None  # type: ignore[attr-defined]
    speech_mod.speak = lambda *a, **k: None  # type: ignore[attr-defined]
    sys.modules.setdefault("speech", speech_mod)



_install_nvda_stubs()


@pytest.fixture
def isolated_nvda_env(tmp_path: Path):
    """Provide an isolated temporary NVDA configPath and reset stub states per test."""
    import NVDAState
    import config
    import globalVars
    import ui
    import utils.security

    old_path = globalVars.appArgs.configPath
    old_disk = NVDAState._allow_disk
    old_sec = utils.security._secure_desktop

    globalVars.appArgs.configPath = str(tmp_path)
    NVDAState._allow_disk = True
    utils.security._secure_desktop = False
    config.conf.clear()
    config.conf.spec.clear()
    ui.messages.clear()
    ui.browseable_messages.clear()

    yield tmp_path

    globalVars.appArgs.configPath = old_path
    NVDAState._allow_disk = old_disk
    utils.security._secure_desktop = old_sec
