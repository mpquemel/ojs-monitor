# globalPlugins/ojs_monitor/__init__.py
import concurrent.futures
import json
import threading
from typing import Callable

import addonHandler
import globalPluginHandler
import gui
import scriptHandler
import speech
import ui
import wx
from gui import settingsDialogs
from logHandler import log
from NVDAState import shouldWriteToDisk

from . import api, config

try:
    addonHandler.initTranslation()
except addonHandler.AddonError:
    log.warning("OJS MONITOR: Translation disabled.")

SCRIPT_CATEGORY = _("OJS Monitor")


def _speak_critical(message: str) -> None:
    """Announce critical errors with high speech priority."""
    try:
        ui.message(message, speechPriority=speech.Spri.NOW)
    except TypeError:
        speech.speakText(message, priority=speech.Spri.NOW)


# --- UI DIALOGS ---

class IssueSelectionDialog(wx.Dialog):
    def __init__(self, parent: wx.Window, issues: list[api.OJSIssue]) -> None:
        super().__init__(parent, title=_("Select Issue to Read"))
        self.issues = issues
        mainSizer = wx.BoxSizer(wx.VERTICAL)
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=mainSizer)
        sHelper.addItem(wx.StaticText(self, label=_("&Available Issues:")))

        choices = [i.display_name for i in issues]
        self.issueList = wx.ListBox(self, choices=choices)
        if choices:
            self.issueList.SetSelection(0)
        self.issueList.Bind(wx.EVT_LISTBOX_DCLICK, self.onOk)
        sHelper.addItem(self.issueList, proportion=1, flag=wx.EXPAND)

        btns = self.CreateButtonSizer(wx.OK | wx.CANCEL)
        mainSizer.Add(btns, 0, wx.EXPAND | wx.ALL, 10)
        mainSizer.Fit(self)
        self.Center()
        self.issueList.SetFocus()

    def onOk(self, event: wx.Event) -> None:
        self.EndModal(wx.ID_OK)

    def get_selected_issue_id(self) -> int | str | None:
        sel = self.issueList.GetSelection()
        if sel != -1:
            return self.issues[sel].id
        return None


class JournalSelectorDialog(wx.Dialog):
    def __init__(self, parent: wx.Window, journals: list[config.Journal]) -> None:
        super().__init__(parent, title=_("OJS Monitor - Reader"))
        self.journals = journals
        mainSizer = wx.BoxSizer(wx.VERTICAL)
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=mainSizer)
        sHelper.addItem(wx.StaticText(self, label=_("Select a &journal:")))

        choices = [
            f"{j.name} ({_('Active') if j.enabled else _('Paused')})"
            for j in journals
        ]
        self.listLog = wx.ListBox(self, choices=choices)
        if choices:
            self.listLog.SetSelection(0)
        self.listLog.Bind(wx.EVT_LISTBOX_DCLICK, self.onOk)
        sHelper.addItem(self.listLog, proportion=1, flag=wx.EXPAND)

        btnSizer = wx.BoxSizer(wx.HORIZONTAL)
        self.btnRead = wx.Button(self, wx.ID_OK, label=_("&Read / Browse"))
        self.btnRead.SetDefault()
        btnSizer.Add(self.btnRead, 0, wx.RIGHT, 10)

        self.btnSearch = wx.Button(self, label=_("&Search Global..."))
        self.btnSearch.Bind(wx.EVT_BUTTON, self.onSearch)
        btnSizer.Add(self.btnSearch, 0, wx.RIGHT, 10)

        self.btnCancel = wx.Button(self, wx.ID_CANCEL, label=_("Cancel"))
        btnSizer.Add(self.btnCancel, 0)

        sHelper.addItem(btnSizer, flag=wx.ALIGN_RIGHT | wx.TOP, border=10)
        mainSizer.Fit(self)
        self.Center()
        self.listLog.SetFocus()

    def onOk(self, event: wx.Event) -> None:
        self.EndModal(wx.ID_OK)

    def onSearch(self, event: wx.Event) -> None:
        self.EndModal(wx.ID_FIND)

    def GetSelection(self) -> int:
        return self.listLog.GetSelection()


class GlobalSearchDialog(wx.Dialog):
    def __init__(self, parent: wx.Window) -> None:
        super().__init__(parent, title=_("OJS Search Engine"))
        mainSizer = wx.BoxSizer(wx.VERTICAL)
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=mainSizer)

        self.searchCtrl = sHelper.addLabeledControl(_("&Term to find:"), wx.TextCtrl)
        self.yearCtrl = sHelper.addLabeledControl(_("&Year filter (optional, e.g. 2026):"), wx.TextCtrl)

        self.scopeRadio = wx.RadioBox(
            self,
            label=_("Search &Scope"),
            choices=[_("Only monitored journals"), _("All registered journals")],
        )
        sHelper.addItem(self.scopeRadio)

        fieldsBox = wx.StaticBoxSizer(wx.VERTICAL, self, _("Search in fields"))
        fieldsHelper = gui.guiHelper.BoxSizerHelper(self, sizer=fieldsBox)
        self.chkTitle = fieldsHelper.addItem(wx.CheckBox(self, label=_("Tit&le")))
        self.chkTitle.Value = True
        self.chkAuthors = fieldsHelper.addItem(wx.CheckBox(self, label=_("&Authors")))
        self.chkAuthors.Value = True
        self.chkSummary = fieldsHelper.addItem(wx.CheckBox(self, label=_("S&ummary")))
        self.chkSummary.Value = True
        self.chkAbstract = fieldsHelper.addItem(wx.CheckBox(self, label=_("A&bstract")))
        self.chkAbstract.Value = True
        sHelper.addItem(fieldsBox, flag=wx.EXPAND | wx.TOP, border=5)

        btns = self.CreateButtonSizer(wx.OK | wx.CANCEL)
        mainSizer.Add(btns, 0, wx.EXPAND | wx.ALL, 10)
        mainSizer.Fit(self)
        self.Center()
        self.searchCtrl.SetFocus()

    def get_values(self) -> dict[str, object]:
        return {
            "term": self.searchCtrl.Value.strip(),
            "year": self.yearCtrl.Value.strip(),
            "scope_all": self.scopeRadio.GetSelection() == 1,
            "fields": {
                "title": bool(self.chkTitle.Value),
                "authors": bool(self.chkAuthors.Value),
                "summary": bool(self.chkSummary.Value),
                "abstract": bool(self.chkAbstract.Value),
            },
        }


# --- SETTINGS UI ---

class JournalEditDialog(wx.Dialog):
    def __init__(self, parent: wx.Window, journal_obj: config.Journal | None = None) -> None:
        title = _("Edit Journal") if journal_obj else _("Add New Journal")
        super().__init__(parent, title=title)
        mainSizer = wx.BoxSizer(wx.VERTICAL)
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=mainSizer)

        self.nameCtrl = sHelper.addLabeledControl(_("&Journal Name:"), wx.TextCtrl)
        self.urlCtrl = sHelper.addLabeledControl(_("&URL:"), wx.TextCtrl)
        self.keyCtrl = sHelper.addLabeledControl(
            _("&API Key (Optional):"),
            wx.TextCtrl,
            style=wx.TE_PASSWORD,
        )

        self.monitorCheck = wx.CheckBox(self, label=_("&Monitor updates"))
        sHelper.addItem(self.monitorCheck)

        self.btnTest = wx.Button(self, label=_("&Test Connection / Validate API Key"))
        self.btnTest.Bind(wx.EVT_BUTTON, self.onTestConnection)
        sHelper.addItem(self.btnTest, flag=wx.TOP, border=5)

        if journal_obj:
            self.nameCtrl.Value = journal_obj.name
            self.urlCtrl.Value = journal_obj.url
            self.keyCtrl.Value = journal_obj.api_key
            self.monitorCheck.Value = journal_obj.enabled
        else:
            self.monitorCheck.Value = True

        btns = self.CreateButtonSizer(wx.OK | wx.CANCEL)
        mainSizer.Add(btns, 0, wx.EXPAND | wx.ALL, 10)
        mainSizer.Fit(self)
        self.Center()
        self.nameCtrl.SetFocus()

    def onTestConnection(self, event: wx.Event) -> None:
        url = self.urlCtrl.Value.strip()
        api_key = self.keyCtrl.Value.strip()
        is_valid, err_msg = config.validate_url(url)
        if not is_valid:
            _speak_critical(err_msg)
            self.urlCtrl.SetFocus()
            return

        self.btnTest.Disable()
        ui.message(_("Testing connection..."))

        def _worker() -> None:
            try:
                client = api.OJSClient(url, api_key)
                ok, msg = client.test_connection()
            except Exception as error:
                log.error(f"OJS MONITOR: connection test failed: {error}")
                ok = False
                msg = _("Connection test failed: {}").format(error)
            wx.CallAfter(self._onTestFinished, ok, msg)

        t = threading.Thread(target=_worker, daemon=True)
        t.start()

    def _onTestFinished(self, ok: bool, msg: str) -> None:
        if not self or self.IsBeingDeleted():
            return
        self.btnTest.Enable()
        icon = wx.ICON_INFORMATION if ok else wx.ICON_ERROR
        title = _("Connection Test")
        if ok:
            ui.message(msg)
        else:
            _speak_critical(msg)
        gui.messageBox(msg, title, wx.OK | icon, self)

    def get_values(self) -> dict[str, object]:
        return {
            "name": self.nameCtrl.Value.strip(),
            "url": self.urlCtrl.Value.strip(),
            "api_key": self.keyCtrl.Value.strip(),
            "enabled": bool(self.monitorCheck.Value),
        }


class OJSSettingsPanel(settingsDialogs.SettingsPanel):
    title = _("OJS Monitor - Manager")
    _on_save_callbacks: list[Callable[[], None]] = []

    @classmethod
    def register_save_callback(cls, callback: Callable[[], None]) -> None:
        if callback not in cls._on_save_callbacks:
            cls._on_save_callbacks.append(callback)

    @classmethod
    def unregister_save_callback(cls, callback: Callable[[], None]) -> None:
        try:
            cls._on_save_callbacks.remove(callback)
        except ValueError:
            pass

    def makeSettings(self, settingsSizer: wx.Sizer) -> None:
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
        group = wx.StaticBoxSizer(wx.VERTICAL, self, _("Global Settings"))
        s_global = gui.guiHelper.BoxSizerHelper(self, sizer=group)

        self.autoCheck = s_global.addItem(
            wx.CheckBox(self, label=_("Enable a&utomatic monitoring"))
        )
        self.autoCheck.Value = config.conf.auto_check
        self.timeCtrl = s_global.addLabeledControl(
            _("Check i&nterval (minutes):"),
            wx.SpinCtrl,
        )
        self.timeCtrl.SetRange(1, 1440)
        self.timeCtrl.Value = config.conf.check_interval_minutes
        sHelper.addItem(group, flag=wx.EXPAND | wx.ALL, border=5)

        sHelper.addItem(wx.StaticText(self, label=_("Re&gistered Journals:")))
        self.listCtrl = wx.ListCtrl(
            self,
            style=wx.LC_REPORT | wx.LC_SINGLE_SEL | wx.BORDER_SUNKEN,
        )
        self.listCtrl.InsertColumn(0, _("Status"), width=80)
        self.listCtrl.InsertColumn(1, _("Name"), width=240)
        self.listCtrl.InsertColumn(2, _("URL"), width=280)
        self.listCtrl.Bind(wx.EVT_LIST_ITEM_SELECTED, self.onSelectionChanged)
        self.listCtrl.Bind(wx.EVT_LIST_ITEM_DESELECTED, self.onSelectionChanged)
        sHelper.addItem(self.listCtrl, proportion=1, flag=wx.EXPAND)

        btnSizer = wx.BoxSizer(wx.HORIZONTAL)
        self.btnAdd = wx.Button(self, label=_("&Add"))
        self.btnAdd.Bind(wx.EVT_BUTTON, self.onAdd)
        btnSizer.Add(self.btnAdd, 0, wx.RIGHT, 10)

        self.btnEdit = wx.Button(self, label=_("&Edit"))
        self.btnEdit.Bind(wx.EVT_BUTTON, self.onEdit)
        self.btnEdit.Disable()
        btnSizer.Add(self.btnEdit, 0, wx.RIGHT, 10)

        self.btnRemove = wx.Button(self, label=_("&Remove"))
        self.btnRemove.Bind(wx.EVT_BUTTON, self.onRemove)
        self.btnRemove.Disable()
        btnSizer.Add(self.btnRemove, 0, wx.RIGHT, 10)

        self.btnTestSelected = wx.Button(self, label=_("&Test Selected"))
        self.btnTestSelected.Bind(wx.EVT_BUTTON, self.onTestSelected)
        self.btnTestSelected.Disable()
        btnSizer.Add(self.btnTestSelected, 0)
        sHelper.addItem(btnSizer)

        sHelper.addItem(
            wx.StaticLine(self, wx.LI_HORIZONTAL),
            flag=wx.EXPAND | wx.TOP | wx.BOTTOM,
            border=10,
        )

        self.includeApiKeyCheck = sHelper.addItem(
            wx.CheckBox(self, label=_("Include API keys &when exporting"))
        )
        self.includeApiKeyCheck.Value = False

        ioSizer = wx.BoxSizer(wx.HORIZONTAL)
        self.btnExport = wx.Button(self, label=_("E&xport List..."))
        self.btnExport.Bind(wx.EVT_BUTTON, self.onExport)
        ioSizer.Add(self.btnExport, 0, wx.RIGHT, 10)

        self.btnImport = wx.Button(self, label=_("&Import List..."))
        self.btnImport.Bind(wx.EVT_BUTTON, self.onImport)
        ioSizer.Add(self.btnImport, 0)
        sHelper.addItem(ioSizer)

        self.refreshList()

    def postInit(self) -> None:
        self.autoCheck.SetFocus()

    def refreshList(self) -> None:
        self.listCtrl.DeleteAllItems()
        for journal in config.conf.get_journals_snapshot():
            idx = self.listCtrl.InsertItem(self.listCtrl.GetItemCount(), "")
            self.listCtrl.SetItem(idx, 0, _("Active") if journal.enabled else _("Paused"))
            self.listCtrl.SetItem(idx, 1, journal.name)
            self.listCtrl.SetItem(idx, 2, journal.url)
        self.onSelectionChanged(None)

    def getSelectedJournalId(self) -> str | None:
        sel = self.listCtrl.GetFirstSelected()
        if sel == -1:
            return None
        journals = config.conf.get_journals_snapshot()
        if 0 <= sel < len(journals):
            return journals[sel].id
        return None

    def onSelectionChanged(self, event: wx.Event | None) -> None:
        has_sel = self.listCtrl.GetFirstSelected() != -1
        self.btnEdit.Enable(has_sel)
        self.btnRemove.Enable(has_sel)
        self.btnTestSelected.Enable(has_sel)

    def onAdd(self, event: wx.Event) -> None:
        dlg = JournalEditDialog(self)
        try:
            if dlg.ShowModal() == wx.ID_OK:
                vals = dlg.get_values()
                name = str(vals["name"])
                url = str(vals["url"])
                if not name:
                    _speak_critical(_("Journal name is required."))
                    return
                is_valid, err_msg = config.validate_url(url)
                if not is_valid:
                    _speak_critical(err_msg)
                    return
                config.conf.add_journal(
                    name,
                    url,
                    str(vals["api_key"]),
                    bool(vals["enabled"]),
                )
                self.refreshList()
                self.listCtrl.SetFocus()
                ui.message(_("Journal '{}' added.").format(name))
        finally:
            dlg.Destroy()

    def onEdit(self, event: wx.Event) -> None:
        j_id = self.getSelectedJournalId()
        if not j_id:
            return
        journal = config.conf.get_journal(j_id)
        if not journal:
            return
        dlg = JournalEditDialog(self, journal)
        try:
            if dlg.ShowModal() == wx.ID_OK:
                vals = dlg.get_values()
                name = str(vals["name"])
                url = str(vals["url"])
                if not name:
                    _speak_critical(_("Journal name is required."))
                    return
                is_valid, err_msg = config.validate_url(url)
                if not is_valid:
                    _speak_critical(err_msg)
                    return
                config.conf.update_journal(
                    j_id,
                    name,
                    url,
                    str(vals["api_key"]),
                    bool(vals["enabled"]),
                )
                self.refreshList()
                self.listCtrl.SetFocus()
                ui.message(_("Journal '{}' updated.").format(name))
        finally:
            dlg.Destroy()

    def onRemove(self, event: wx.Event) -> None:
        j_id = self.getSelectedJournalId()
        if not j_id:
            return
        journal = config.conf.get_journal(j_id)
        if not journal:
            return
        confirm_msg = _("Are you sure you want to remove the journal '{}'?").format(journal.name)
        if gui.messageBox(confirm_msg, _("Confirm"), wx.YES_NO | wx.ICON_WARNING, self) == wx.YES:
            config.conf.remove_journal(j_id)
            self.refreshList()
            self.listCtrl.SetFocus()
            ui.message(_("Journal '{}' removed.").format(journal.name))

    def onTestSelected(self, event: wx.Event) -> None:
        j_id = self.getSelectedJournalId()
        if not j_id:
            return
        journal = config.conf.get_journal(j_id)
        if not journal:
            return

        self.btnTestSelected.Disable()
        ui.message(_("Testing connection to {}...").format(journal.name))

        def _worker() -> None:
            try:
                client = api.OJSClient(journal.url, journal.api_key)
                ok, msg = client.test_connection()
            except Exception as error:
                log.error(f"OJS MONITOR: connection test failed: {error}")
                ok = False
                msg = _("Connection test failed: {}").format(error)
            wx.CallAfter(self._onTestSelectedFinished, journal.name, ok, msg)

        t = threading.Thread(target=_worker, daemon=True)
        t.start()

    def _onTestSelectedFinished(self, journal_name: str, ok: bool, msg: str) -> None:
        if not self or self.IsBeingDeleted():
            return
        self.btnTestSelected.Enable(self.listCtrl.GetFirstSelected() != -1)
        full_msg = f"{journal_name}: {msg}"
        icon = wx.ICON_INFORMATION if ok else wx.ICON_ERROR
        if ok:
            ui.message(full_msg)
        else:
            _speak_critical(full_msg)
        gui.messageBox(full_msg, _("Connection Test"), wx.OK | icon, self)

    def onExport(self, event: wx.Event) -> None:
        if not shouldWriteToDisk():
            gui.messageBox(
                _("Cannot write to disk in this mode."),
                _("Error"),
                wx.OK | wx.ICON_WARNING,
                self,
            )
            return
        with wx.FileDialog(
            self,
            _("Export"),
            wildcard="JSON|*.json",
            style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT,
        ) as dlg:
            if dlg.ShowModal() == wx.ID_CANCEL:
                return
            try:
                include_key = bool(self.includeApiKeyCheck.Value)
                data = config.conf.export_journals_to_list(include_api_key=include_key)
                with open(dlg.GetPath(), "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=4, ensure_ascii=False)
                msg = _("Exported {} journals.").format(len(data))
                gui.messageBox(msg, _("Export"), wx.OK | wx.ICON_INFORMATION, self)
            except Exception as e:
                gui.messageBox(
                    _("Error: {}").format(e),
                    _("Error"),
                    wx.OK | wx.ICON_ERROR,
                    self,
                )

    def onImport(self, event: wx.Event) -> None:
        if not shouldWriteToDisk():
            gui.messageBox(
                _("Cannot write to disk in this mode."),
                _("Error"),
                wx.OK | wx.ICON_WARNING,
                self,
            )
            return
        with wx.FileDialog(
            self,
            _("Import"),
            wildcard="JSON|*.json",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST,
        ) as dlg:
            if dlg.ShowModal() == wx.ID_CANCEL:
                return
            try:
                with open(dlg.GetPath(), "r", encoding="utf-8") as f:
                    count = config.conf.import_journals_from_json(json.load(f))
                if count > 0:
                    msg = _("Imported {} journals.").format(count)
                    self.refreshList()
                else:
                    msg = _("No new journals were imported.")
                gui.messageBox(msg, _("Import"), wx.OK | wx.ICON_INFORMATION, self)
            except Exception as e:
                gui.messageBox(
                    _("Error: {}").format(e),
                    _("Error"),
                    wx.OK | wx.ICON_ERROR,
                    self,
                )

    def onSave(self) -> None:
        config.conf.auto_check = bool(self.autoCheck.Value)
        config.conf.check_interval_minutes = int(self.timeCtrl.Value)
        config.conf.save()
        for callback in list(self._on_save_callbacks):
            wx.CallAfter(callback)


# --- MAIN CONTROLLER ---

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self) -> None:
        super().__init__()
        try:
            settingsDialogs.NVDASettingsDialog.categoryClasses.append(OJSSettingsPanel)
            log.info("OJS MONITOR: Settings panel registered.")
        except Exception as e:
            log.error("OJS MONITOR: Failed to register settings panel: %s", e)

        OJSSettingsPanel.register_save_callback(self.reload_timer)

        self.timer = None
        self._stop_event = threading.Event()
        self._threads_lock = threading.Lock()
        self._active_threads: set[threading.Thread] = set()
        self._reload_call: wx.CallLater | None = wx.CallLater(5000, self.reload_timer)
        log.info("OJS MONITOR: GlobalPlugin initialized.")

    def _start_worker(self, target: Callable[..., None], *args: object) -> threading.Thread:
        """Start a daemon worker thread and automatically remove it once finished."""
        def _runner() -> None:
            try:
                target(*args)
            except Exception:
                log.exception("OJS MONITOR: Unhandled error in background worker.")
            finally:
                with self._threads_lock:
                    self._active_threads.discard(threading.current_thread())

        worker = threading.Thread(target=_runner, daemon=True)
        with self._threads_lock:
            self._active_threads.add(worker)
        worker.start()
        return worker

    def terminate(self) -> None:
        self._stop_event.set()
        OJSSettingsPanel.unregister_save_callback(self.reload_timer)

        if self._reload_call is not None:
            try:
                if self._reload_call.IsRunning():
                    self._reload_call.Stop()
            except Exception:
                pass
            self._reload_call = None

        if self.timer is not None:
            try:
                self.timer.Stop()
            except Exception:
                pass
            self.timer = None

        with self._threads_lock:
            live_threads = [t for t in self._active_threads if t.is_alive()]
        for worker in live_threads:
            worker.join(timeout=2)
        with self._threads_lock:
            self._active_threads.clear()

        try:
            settingsDialogs.NVDASettingsDialog.categoryClasses.remove(OJSSettingsPanel)
        except Exception:
            pass
        super().terminate()

    def reload_timer(self) -> None:
        if self._stop_event.is_set():
            return
        if self.timer is not None:
            self.timer.Stop()
            self.timer = None

    def on_timer_tick(self) -> None:
        self._start_worker(self.bg_check_updates)

    def bg_check_updates(self) -> None:
        pass

    @scriptHandler.script(
        description=_("OJS Monitor: Read journals or Search"),
        category=SCRIPT_CATEGORY,
        gesture="kb:NVDA+shift+o",
        speakOnDemand=True,
    )
    def script_checkStatus(self, gesture) -> None:
        journals = config.conf.get_journals_snapshot()
        if not journals:
            ui.message(_("No journals configured."))
            return
        wx.CallAfter(self.show_unified_dialog, list(journals))

    def show_unified_dialog(self, journals: list[config.Journal]) -> None:
        dlg = JournalSelectorDialog(gui.mainFrame, journals)
        target_journal: config.Journal | None = None
        action = "cancel"
        gui.mainFrame.prePopup()
        try:
            result = dlg.ShowModal()
            if result == wx.ID_OK:
                idx = dlg.GetSelection()
                if 0 <= idx < len(journals):
                    target_journal = journals[idx]
                    action = "read"
            elif result == wx.ID_FIND:
                action = "search"
        finally:
            dlg.Destroy()
            gui.mainFrame.postPopup()

        if action == "read" and target_journal is not None:
            if target_journal.api_key:
                self.start_fetch_thread(target_journal, issue_id=None)
            else:
                self.start_issue_list_thread(target_journal)
        elif action == "search":
            wx.CallAfter(self.show_search_input_dialog)

    def start_issue_list_thread(self, journal: config.Journal) -> None:
        ui.message(_("Checking archives for {}...").format(journal.name))
        self._start_worker(self.do_fetch_issues, journal)

    def do_fetch_issues(self, journal: config.Journal) -> None:
        if self._stop_event.is_set():
            return
        client = api.OJSClient(journal.url)
        issues, error = client.get_issues()
        if self._stop_event.is_set():
            return
        if error == api.API_UNAVAILABLE:
            # Public OJS 3.x without an API key: the REST endpoint is closed.
            # Fall back to the public RSS feed instead of showing an error.
            wx.CallAfter(
                self.start_fetch_thread,
                journal,
                None,
                _("API REST indisponível; mostrando artigos recentes via RSS."),
            )
            return
        if error is not None:
            wx.CallAfter(
                _speak_critical,
                _("Error loading issues for {}: {}").format(journal.name, error),
            )
            return
        if not issues:
            wx.CallAfter(self.start_fetch_thread, journal, None, _("Archives restricted. Loading latest articles..."))
            return
        wx.CallAfter(self.show_issue_dialog, journal, issues)

    def show_issue_dialog(
        self,
        journal: config.Journal,
        issues: list[api.OJSIssue],
    ) -> None:
        dlg = IssueSelectionDialog(gui.mainFrame, issues)
        issue_id: int | str | None = None
        gui.mainFrame.prePopup()
        try:
            if dlg.ShowModal() == wx.ID_OK:
                issue_id = dlg.get_selected_issue_id()
        finally:
            dlg.Destroy()
            gui.mainFrame.postPopup()

        if issue_id is not None:
            self.start_fetch_thread(journal, issue_id)

    def start_fetch_thread(
        self,
        journal: config.Journal,
        issue_id: int | str | None = None,
        announcement: str | None = None,
    ) -> None:
        if announcement:
            ui.message(announcement)
        elif journal.api_key:
            mode = _("Private Dashboard")
        elif issue_id is not None:
            mode = _("Issue Content")
        else:
            mode = _("Latest Articles")
        if not announcement:
            ui.message(_("Loading {}...").format(mode))
        self._start_worker(self.do_fetch_content, journal, issue_id)

    def do_fetch_content(
        self,
        journal: config.Journal,
        issue_id: int | str | None,
    ) -> None:
        if self._stop_event.is_set():
            return
        data = api.fetch_journal_data(
            journal.url,
            journal.api_key,
            issue_id,
            journal_name=journal.name,
        )
        if self._stop_event.is_set():
            return
        if data.get("error"):
            wx.CallAfter(
                _speak_critical,
                _("Error loading {}: {}").format(journal.name, data.get("msg")),
            )
        html_doc = api.generate_report_html(data)
        window_title = _("{} — OJS Dashboard").format(journal.name)
        wx.CallAfter(self.show_results, window_title, html_doc)

    def show_search_input_dialog(self) -> None:
        dlg = GlobalSearchDialog(gui.mainFrame)
        vals: dict[str, object] | None = None
        gui.mainFrame.prePopup()
        try:
            if dlg.ShowModal() == wx.ID_OK:
                vals = dlg.get_values()
        finally:
            dlg.Destroy()
            gui.mainFrame.postPopup()

        if vals and vals.get("term"):
            self.start_search_thread(
                str(vals["term"]),
                bool(vals["scope_all"]),
                vals["fields"],
                str(vals.get("year") or ""),
            )

    def start_search_thread(
        self,
        term: str,
        scope_all: bool,
        search_fields: dict[str, bool] | None = None,
        year_filter: str = "",
    ) -> None:
        targets = config.conf.get_journals_snapshot() if scope_all else config.conf.get_active_journals()
        if not targets:
            ui.message(_("No journals to search."))
            return
        ui.message(_("Searching '{}' across {} journals...").format(term, len(targets)))
        self._start_worker(
            self.do_global_search,
            term,
            list(targets),
            search_fields,
            year_filter,
        )

    def do_global_search(
        self,
        term: str,
        targets: list[config.Journal],
        search_fields: dict[str, bool] | None = None,
        year_filter: str = "",
    ) -> None:
        if self._stop_event.is_set():
            return

        executor = concurrent.futures.ThreadPoolExecutor(max_workers=5)
        journal_results: list[dict[str, object]] = []
        try:
            future_map = {
                executor.submit(
                    api.search_journal,
                    journal,
                    term,
                    search_fields,
                    year_filter,
                ): idx
                for idx, journal in enumerate(targets)
            }
            ordered: dict[int, dict[str, object]] = {}
            for future in concurrent.futures.as_completed(future_map):
                if self._stop_event.is_set():
                    break
                idx = future_map[future]
                journal = targets[idx]
                try:
                    ordered[idx] = future.result()
                except Exception as e:
                    ordered[idx] = {
                        "journal": journal,
                        "matches": [],
                        "count": 0,
                        "error": str(e),
                    }
            journal_results = [ordered[i] for i in sorted(ordered.keys())]
        finally:
            executor.shutdown(wait=False, cancel_futures=True)

        if self._stop_event.is_set():
            return

        active_field_labels = []
        fields_dict = search_fields or {}
        field_label_map = [
            ("title", _("Title")),
            ("authors", _("Authors")),
            ("summary", _("Summary")),
            ("abstract", _("Abstract")),
        ]
        for key, label in field_label_map:
            if fields_dict.get(key, True):
                active_field_labels.append(label)

        html_output = api.generate_search_report_html(
            term=term,
            journal_results=journal_results,
            year_filter=year_filter,
            active_fields=active_field_labels,
        )

        total_matches = sum(int(r.get("count") or 0) for r in journal_results)
        error_count = sum(1 for r in journal_results if r.get("error"))
        if error_count > 0:
            end_msg = _(
                "Search complete: {} matches found in {} journals ({} errors)."
            ).format(total_matches, len(journal_results), error_count)
        else:
            end_msg = _("Search complete: {} matches found in {} journals.").format(
                total_matches, len(journal_results)
            )
        wx.CallAfter(
            self.show_results,
            _("Search: {} — OJS Dashboard").format(term),
            html_output,
            end_msg,
        )

    def show_results(self, title: str, content: str, announcement: str | None = None) -> None:
        ui.browseableMessage(content, title, True)
        if announcement:
            ui.message(announcement)