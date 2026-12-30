# OJS Monitor Reader — Accessible Journal Reader for NVDA

**Version 1.0.0** · Author: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com)

An NVDA add-on that makes scientific journals built on **Open Journal Systems (OJS)** accessible from the keyboard: read issues, follow your own submissions through the editorial workflow, and search across several journals at once.

## What it does

- **OJS Dashboard** — opens in an NVDA browseable HTML window with strict heading hierarchy: your private submissions first (grouped by workflow stage, with status, dates, DOI, pages, keywords, subjects, license, galley/PDF links and expandable abstracts), then the journal's latest articles.
- **Global search** — one lean request per journal, with year and field filters, and an explicit status for every journal (`N found`, `0 found`, or the network error).
- **Private submissions** — via an optional OJS 3.x API key, sent only to that journal's server.
- **Settings panel** — register journals, validate URLs, test the connection and the API key, import/export the journal list as JSON (API keys excluded by default).
- **17 languages** for the interface and the documentation.

## Installation

1. Download `ojs_monitor-1.0.0.nvda-addon` from the [Releases](../../releases) page.
2. Open the file, or use **NVDA menu → Tools → Add-on Store → Install from external source**.
3. Restart NVDA when asked.
4. Press **NVDA+Shift+O** to open the journal selector.

## Requirements

- NVDA 2026.1 or later
- Windows 10 or later
- An internet connection to reach the configured journals

## Documentation

The full user manual is in `doc/en/readme.md` (and `readme.html` at the root), with translations in `doc/<lang>/` for: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.

## License

GPL v2 — same license as NVDA. See [LICENSE](LICENSE).

## Author

Melhym Quemel — mpquemel@gmail.com
