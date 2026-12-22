# OJS Monitor Reader — User Manual

**Version 1.0.0** · Author: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Project page](https://github.com/mpquemel/ojs-monitor)

## 1. Description

**OJS Monitor Reader** (`ojs_monitor`) is an NVDA add-on that enables accessible, keyboard-first reading and searching of scientific journals built on the **Open Journal Systems (OJS)** platform.

With a single shortcut, you can:

- Open a structured, screen-reader-friendly **OJS Dashboard** for any configured journal.
- Track your **private manuscript submissions** (via OJS 3.x API key), grouped by editorial workflow stage, complete with editorial status, dates, DOI, pages, keywords, subjects, license, PDF/galley links, and expandable abstracts.
- Browse **published journal issues** and read recent articles from OJS REST APIs or RSS/Atom feeds.
- Run a **parallel global search** across monitored or all registered journals, with optional year and field filters.
- Validate journal URLs and API keys directly from NVDA Settings, and import or export your journal list in JSON format without leaking API keys by default.

## 2. Requirements

- **NVDA 2026.1 or later** (Python 3.13, 64-bit).
- **Windows 10 or later**.
- **Active Internet connection** to reach the configured OJS journals.
- An **OJS 3.x API key** (optional — only required for viewing private submissions).

## 3. Installation

1. Download the `ojs_monitor-1.0.0.nvda-addon` package.
2. Open the file directly, or go to **NVDA menu → Tools → Add-on Store → Install from external source** and select the downloaded file.
3. Confirm the installation prompt and restart NVDA when asked.

## 4. Commands and Keyboard Shortcuts

| Shortcut | Category | Action |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Opens the OJS Monitor journal selector and global search entry dialog. |

You can customize this gesture at any time in **NVDA menu → Preferences → Input Gestures → OJS Monitor**.

## 5. Step-by-Step Configuration

1. Open NVDA Settings by pressing **NVDA+N**, then **P**, then **S** (or **NVDA+Control+G**).
2. In the categories list, select **OJS Monitor - Manager**.
3. Under **Global Settings**, adjust the check interval (in minutes, from 1 to 1440). The automatic monitoring option is reserved for a future release and currently does not trigger background checks.
4. Under **Registered Journals**, click **Add** (or press **Alt+A**) to register your first journal.
5. Fill in the dialog fields:
   - **Journal Name**: A friendly name for the journal, for example: `Brazilian Journal of Information Science`.
   - **URL**: The base address of the OJS journal, starting with `http://` or `https://`, for example: `https://revistas.example.edu/index.php/bjis`.
   - **API Key (Optional)**: Paste your personal OJS API key if you want to monitor your own submissions. Leave empty for public reading only.
   - **Monitor updates**: Keep checked to include this journal when searching "Only monitored journals".
6. Click **Test Connection / Validate API Key** to verify immediately that the journal is reachable and that the API key is accepted.
7. Press **OK** to add the journal, then press **OK** in NVDA Settings to save.

You can select any registered journal in the list and use **Edit**, **Remove** (asks confirmation with the journal's name), or **Test Selected** at any time.

## 6. How to Obtain an OJS API Key

An API key is **optional** for reading public issues and latest articles, and **required** to display the **My Submissions** section in the Private Dashboard.

To generate an API key in an OJS 3.x journal:

1. Sign in to the journal website in your web browser with your author, reviewer, or editor account.
2. Open your user profile (usually in the top-right menu → **Edit Profile**).
3. Go to the **API Key** tab.
4. Check the option to enable API access and click **Generate new API key** (or copy the existing secret).
5. Save your profile on the journal website.
6. Paste the key into the **API Key (Optional)** field in **NVDA Settings → OJS Monitor - Manager**.
7. Click **Test Connection / Validate API Key** to confirm that the server returns a valid response (no HTTP 401 or 403 error).

## 7. Using the OJS Dashboard

Press **NVDA+Shift+O** to open the **OJS Monitor - Reader** dialog, pick a journal, and press **Enter** (or click **Read / Browse**).

### 7.1 Reading a Journal with an API Key (Private Dashboard)

When the selected journal has an API key configured, OJS Monitor opens the **Private Dashboard** directly in an accessible NVDA browseable HTML window titled `<Journal Name> — OJS Dashboard`.

The dashboard is organized with strict heading hierarchy (`h1` for the journal, `h2` for each section, `h3` for each item) and no decorative emojis:

- **Header**: Journal name, clickable URL, mode indicator (`Private Dashboard`), consultation date and time formatted in your NVDA language, and journal description when available.
- **Section 1 — My Submissions** (shown first):
  - Displays a stage summary count (for example: `3 submissions: 1 in External Review, 2 in Production`).
  - Lists submissions grouped by workflow stage. Each entry includes submission `#id` and workflow link, authors, workflow stage and status label, submission date, last activity date, expandable abstract (`Read Full Abstract`), and — whenever provided by OJS 3.x — publication date, DOI, pages, language, keywords, subjects, published URL, license link, and direct galley/PDF links.
- **Section 2 — Latest Articles from the Journal** (shown after submissions):
  - Displays the article count and each recent publication with clickable title, authors, publication date, summary, and — when the data comes from the OJS issues API — an expandable full abstract (RSS/Atom feeds usually provide only the summary).

### 7.2 Reading a Journal Without an API Key (Issue Browser & Feed Fallback)

1. The add-on queries the journal's published issues via the OJS REST API.
2. If issues are listed, the **Select Issue to Read** dialog opens. Choose an issue and press **Enter** to load its articles in the dashboard.
3. If the journal restricts its issues archive API (returning an empty list without network error), NVDA announces *"Archives restricted. Loading latest articles..."* and automatically loads the latest articles from the journal's RSS/Atom feed.
4. If a real network or server error occurs (timeout, DNS failure, HTTP 500), NVDA announces the exact error instead of claiming archives are restricted.

### 7.3 Navigating the Dashboard with NVDA Browse Mode

Inside the dashboard window, use standard NVDA Browse Mode keys:

- **H** / **Shift+H**: Move between headings.
- **2**: Jump between main sections (*My Submissions*, *Latest Articles from the Journal*).
- **3**: Jump from one submission or article to the next.
- **K**: Jump to links (article pages, workflow pages, PDF galleys, licenses).
- **Enter** or **Space** on **Read Full Abstract**: Expand or collapse the abstract.
- **Escape**: Close the dashboard window.

## 8. Global Search and Filters

Global search lets you query multiple journals in parallel using a single lean network request per journal.

### Step-by-Step Example

1. Press **NVDA+Shift+O**.
2. Click **Search Global...** (or press **Alt+S**).
3. In **OJS Search Engine**:
   - **Term to find**: Type a keyword or phrase, for example `accessibility`.
   - **Year filter (optional, e.g. 2026)**: Leave blank for all years, or enter a four-digit year such as `2026`.
   - **Search Scope**: Choose **Only monitored journals** or **All registered journals**.
   - **Search in fields**: Check or uncheck **Title**, **Authors**, **Summary**, and **Abstract** (all four are checked by default).
4. Press **Enter**. NVDA announces the start of the search and remains quiet until the search completes, then announces the total matches and any journal errors.
5. The results open in an accessible HTML window:
   - Header shows the searched term, active filters, total matches, and consultation time.
   - Each journal gets an `h2` section reporting its exact status: `N found`, `0 found`, or `network error: <reason>` — failed journals are never silently hidden.
   - Matching articles are sorted chronologically (newest first) with `h3` links, authors, dates, summaries, and expandable abstracts.

## 9. Importing and Exporting Journal Lists

In **NVDA Settings → OJS Monitor - Manager**:

- **Export List...**: Saves your registered journals to a `.json` file and reports how many journals were exported.
  - **Security default**: API keys are **excluded** from exported files by default so you can safely share your journal list. Only check **Include API keys when exporting** when creating a personal encrypted or private backup.
- **Import List...**: Loads journals from a `.json` file, validates URLs, skips duplicates, and reports how many new journals were imported.

Example JSON structure:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Privacy and Network Usage

- The add-on only connects to the OJS journal URLs that you explicitly configure.
- When an API key is configured for a journal, it is sent exclusively to that journal's server via the `Authorization: Bearer <key>` HTTP header.
- No telemetry, analytics, or external third-party tracking is performed.
- Local settings are stored in your NVDA user configuration directory (`ojs_monitor_storage.json`). In NVDA secure mode or when disk writes are disallowed (`shouldWriteToDisk()` returns `False`), the add-on refrains from writing to disk.

## 11. Limitations

- **Private Dashboard** and **Issue Browser** rely on the OJS 3.x REST API (`/api/v1/submissions` and `/api/v1/issues`). Older OJS 2.x installations or journals with disabled REST APIs will fall back to RSS/Atom feeds for public articles.
- **Global Search** performs one lean request per journal (RSS2 feed for public journals, or `/api/v1/submissions` when an API key is set), so search coverage depends on the items exposed by each journal's feed or API.
- **Automatic background update notifications** are reserved in global settings for a future release and do not yet send background pop-up alerts.

## 12. Troubleshooting

- **Authentication failed (HTTP 401)**: Your API key is invalid or expired. Generate a new API key in your OJS profile and update it in NVDA Settings.
- **Access denied (HTTP 403)**: Your OJS account or API key does not have permission to access the requested endpoint.
- **Invalid URL. Use http:// or https://**: Make sure the journal address starts with `https://` (or `http://`) and includes a valid domain name.
- **RSS Feed not found**: Some journals disable the WebFeedGatewayPlugin. Try pointing the journal URL directly to its RSS or Atom feed URL if you only need public reading, or configure an API key if you have an account.
- **Connection error / Timeout**: Check your internet connection or verify in a browser that the journal server is currently online.

## 13. License and Author

- **Version**: 1.0.0
- **Author**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repository**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **License**: GNU General Public License v2.0 (GPL-2.0)

## 14. Changelog

### 1.0.0 (2026-12-22)

First release on the NVDA Add-on Store.

- Accessible **OJS Dashboard** with private submissions first, grouped by workflow stage, followed by the latest articles from the journal.
- **Global search** across monitored or all registered journals, with year and field filters, one request per journal and explicit per-journal status.
- **Settings panel** with Test Connection / Validate API Key, Test Selected, URL validation and JSON import/export (API keys excluded by default).
- **17 interface languages**: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.
- Interface and documentation translated into 17 languages.
