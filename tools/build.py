#!/usr/bin/env python3
"""Standalone AddonTemplate-compatible build tool for NVDA add-ons.

Performs:
1. Root manifest.ini generation from manifest.ini.tpl + buildVars.py
2. Gettext .pot extraction (into build/nvda.pot, never packaged into the .nvda-addon)
3. .po -> .mo compilation via polib + GNUTranslations verification
4. Accessible HTML5 rendering for all addon/doc/<lang>/readme.md -> readme.html
5. Clean .nvda-addon ZIP packaging into dist/<name>-<version>.nvda-addon + SHA-256 report
"""

from __future__ import annotations

import argparse
import ast
import gettext
import glob
import hashlib
import html
import os
import re
import sys
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import polib
except ImportError as exc:
    raise SystemExit("polib is required to compile .po files: pip install polib") from exc


REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
DIST_DIR = REPO_ROOT / "dist"
BUILD_DIR = REPO_ROOT / "build"

RTL_LANGUAGES = {"ar", "fa", "he", "ur"}

EXCLUDED_DIRS = {"__pycache__", ".pytest_cache", ".git"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".pyd", ".pot", ".tmp"}
EXCLUDED_FILES = {".DS_Store", "Thumbs.db"}


def load_build_vars():
    """Import buildVars.py from the repository root."""
    root_str = str(REPO_ROOT)
    if root_str not in sys.path:
        sys.path.insert(0, root_str)
    import buildVars  # type: ignore

    return buildVars


def generate_manifest(build_vars) -> Path:
    """Render addon/manifest.ini from manifest.ini.tpl and buildVars.addon_info."""
    tpl_path = REPO_ROOT / "manifest.ini.tpl"
    tpl_text = tpl_path.read_text(encoding="utf-8")
    info = dict(build_vars.addon_info)
    if info.get("addon_updateChannel") is None:
        info["addon_updateChannel"] = "None"
    rendered = tpl_text.format(**info)
    out_path = ADDON_DIR / "manifest.ini"
    out_path.write_text(rendered, encoding="utf-8", newline="\n")
    return out_path


def _extract_str_constant(node: ast.AST) -> Optional[str]:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def extract_pot(build_vars) -> Path:
    """Extract translatable messages from i18nSources into build/nvda.pot."""
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    pot_path = BUILD_DIR / "nvda.pot"

    pot = polib.POFile()
    info = build_vars.addon_info
    pot.metadata = {
        "Project-Id-Version": f"{info['addon_name']} {info['addon_version']}",
        "Report-Msgid-Bugs-To": info["addon_author"],
        "MIME-Version": "1.0",
        "Content-Type": "text/plain; charset=UTF-8",
        "Content-Transfer-Encoding": "8bit",
        "Language": "",
    }

    seen: Dict[Tuple[Optional[str], str, Optional[str]], polib.POEntry] = {}

    source_files: List[Path] = []
    for pattern in build_vars.i18nSources:
        for match in sorted(glob.glob(str(REPO_ROOT / pattern))):
            p = Path(match)
            if p.is_file() and p not in source_files:
                source_files.append(p)

    for src in source_files:
        rel = src.relative_to(REPO_ROOT).as_posix()
        source_text = src.read_text(encoding="utf-8")
        tree = ast.parse(source_text, filename=rel)
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func_name = None
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                func_name = node.func.attr

            if func_name == "_" and len(node.args) >= 1:
                if isinstance(node.args[0], ast.JoinedStr):
                    raise ValueError(f"Forbidden f-string inside _() at {rel}:{node.lineno}")
                msgid = _extract_str_constant(node.args[0])
                if msgid:
                    key = (None, msgid, None)
                    entry = seen.get(key)
                    if entry is None:
                        entry = polib.POEntry(msgid=msgid, msgstr="")
                        seen[key] = entry
                        pot.append(entry)
                    entry.occurrences.append((rel, str(node.lineno)))
            elif func_name == "ngettext" and len(node.args) >= 2:
                singular = _extract_str_constant(node.args[0])
                plural = _extract_str_constant(node.args[1])
                if singular and plural:
                    key = (None, singular, plural)
                    entry = seen.get(key)
                    if entry is None:
                        entry = polib.POEntry(
                            msgid=singular,
                            msgid_plural=plural,
                            msgstr_plural={0: "", 1: ""},
                        )
                        seen[key] = entry
                        pot.append(entry)
                    entry.occurrences.append((rel, str(node.lineno)))
            elif func_name == "pgettext" and len(node.args) >= 2:
                ctx = _extract_str_constant(node.args[0])
                msgid = _extract_str_constant(node.args[1])
                if ctx and msgid:
                    key = (ctx, msgid, None)
                    entry = seen.get(key)
                    if entry is None:
                        entry = polib.POEntry(msgctxt=ctx, msgid=msgid, msgstr="")
                        seen[key] = entry
                        pot.append(entry)
                    entry.occurrences.append((rel, str(node.lineno)))
            elif func_name == "npgettext" and len(node.args) >= 3:
                ctx = _extract_str_constant(node.args[0])
                singular = _extract_str_constant(node.args[1])
                plural = _extract_str_constant(node.args[2])
                if ctx and singular and plural:
                    key = (ctx, singular, plural)
                    entry = seen.get(key)
                    if entry is None:
                        entry = polib.POEntry(
                            msgctxt=ctx,
                            msgid=singular,
                            msgid_plural=plural,
                            msgstr_plural={0: "", 1: ""},
                        )
                        seen[key] = entry
                        pot.append(entry)
                    entry.occurrences.append((rel, str(node.lineno)))

    pot.save(str(pot_path))
    return pot_path


def compile_locales() -> List[str]:
    """Compile all addon/locale/<lang>/LC_MESSAGES/nvda.po into nvda.mo and verify."""
    locale_root = ADDON_DIR / "locale"
    compiled: List[str] = []
    if not locale_root.is_dir():
        return compiled

    for lang_dir in sorted(locale_root.iterdir()):
        if not lang_dir.is_dir():
            continue
        po_path = lang_dir / "LC_MESSAGES" / "nvda.po"
        if not po_path.is_file():
            continue
        mo_path = lang_dir / "LC_MESSAGES" / "nvda.mo"
        po = polib.pofile(str(po_path))
        po.save_as_mofile(str(mo_path))
        # Verify binary .mo loads cleanly with Python stdlib gettext
        with open(mo_path, "rb") as fh:
            gettext.GNUTranslations(fh)
        compiled.append(lang_dir.name)
    return compiled


def _slugify(text: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    slug = re.sub(r"[\s_-]+", "-", slug).strip("-")
    return slug or "section"


def _render_inline(text: str) -> str:
    """Render inline markdown: code spans, links, bold, italic."""
    code_tokens: List[str] = []

    def _stash_code(match: re.Match) -> str:
        idx = len(code_tokens)
        code_tokens.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"\x00CODE{idx}\x00"

    text = re.sub(r"`([^`]+)`", _stash_code, text)
    escaped = html.escape(text)
    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>',
        escaped,
    )
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
    for idx, token in enumerate(code_tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", token)
    return escaped


def markdown_to_html(md_text: str, lang: str) -> str:
    """Convert Markdown manual to accessible, valid semantic HTML5."""
    lines = md_text.replace("\r\n", "\n").split("\n")
    body_parts: List[str] = []
    toc_items: List[Tuple[str, str]] = []
    title = ""
    subtitle = ""
    used_slugs: Dict[str, int] = {}

    def unique_slug(raw: str) -> str:
        base = _slugify(raw)
        count = used_slugs.get(base, 0)
        used_slugs[base] = count + 1
        return base if count == 0 else f"{base}-{count}"

    i = 0
    n = len(lines)
    in_code = False
    code_lines: List[str] = []

    def flush_paragraph(buf: List[str]) -> None:
        if not buf:
            return
        joined = " ".join(s.strip() for s in buf if s.strip())
        if joined:
            body_parts.append(f"<p>{_render_inline(joined)}</p>")
        buf.clear()

    para_buf: List[str] = []

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_paragraph(para_buf)
            if in_code:
                body_parts.append(
                    "<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>"
                )
                code_lines.clear()
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if not stripped:
            flush_paragraph(para_buf)
            i += 1
            continue

        if re.match(r"^-{3,}$", stripped) or re.match(r"^\*{3,}$", stripped):
            flush_paragraph(para_buf)
            body_parts.append("<hr>")
            i += 1
            continue

        heading_match = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if heading_match:
            flush_paragraph(para_buf)
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            slug = unique_slug(heading_text)
            if level == 1 and not title:
                title = heading_text
                body_parts.append(f'<h1 id="{slug}">{_render_inline(heading_text)}</h1>')
            else:
                if level == 2:
                    toc_items.append((slug, heading_text))
                body_parts.append(
                    f'<h{level} id="{slug}">{_render_inline(heading_text)}</h{level}>'
                )
            i += 1
            continue

        # Markdown pipe table
        if (
            "|" in stripped
            and i + 1 < n
            and re.match(r"^\|?[\s:-]+\|[\s|:-]*$", lines[i + 1].strip())
        ):
            flush_paragraph(para_buf)
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows: List[List[str]] = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            table_html = ["<table>", "<thead><tr>"]
            for h in headers:
                table_html.append(f'<th scope="col">{_render_inline(h)}</th>')
            table_html.append("</tr></thead><tbody>")
            for row in rows:
                table_html.append("<tr>")
                for col_idx in range(len(headers)):
                    cell = row[col_idx] if col_idx < len(row) else ""
                    table_html.append(f"<td>{_render_inline(cell)}</td>")
                table_html.append("</tr>")
            table_html.append("</tbody></table>")
            body_parts.append("".join(table_html))
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            flush_paragraph(para_buf)
            items: List[str] = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                item_text = re.sub(r"^[-*]\s+", "", lines[i].strip())
                items.append(f"<li>{_render_inline(item_text)}</li>")
                i += 1
            body_parts.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            flush_paragraph(para_buf)
            first_num = int(re.match(r"^(\d+)\.", stripped).group(1))
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_text = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{_render_inline(item_text)}</li>")
                i += 1
            start_attr = f' start="{first_num}"' if first_num != 1 else ""
            body_parts.append(f"<ol{start_attr}>" + "".join(items) + "</ol>")
            continue

        para_buf.append(stripped)
        i += 1

    flush_paragraph(para_buf)
    if in_code and code_lines:
        body_parts.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")

    html_lang = lang.replace("_", "-")
    direction = ' dir="rtl"' if lang.split("_")[0] in RTL_LANGUAGES else ""
    nav_html = ""
    if toc_items:
        links = "".join(
            f'<li><a href="#{slug}">{html.escape(label)}</a></li>'
            for slug, label in toc_items
        )
        nav_html = f'<nav aria-label="Contents"><ul>{links}</ul></nav>'

    subtitle_html = f"<p>{html.escape(subtitle)}</p>" if subtitle else ""

    return f"""<!DOCTYPE html>
<html lang="{html.escape(html_lang)}"{direction}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
:root {{ --bg:#ffffff; --fg:#000000; --link:#0a3570; --focus:#b30000; --card:#f2f2f2; --border:#000000; }}
* {{ box-sizing:border-box; }}
html {{ font-size:106%; }}
body {{ margin:0; background:var(--bg); color:var(--fg); font-family:Segoe UI, Tahoma, Verdana, Arial, sans-serif; line-height:1.7; }}
.skip-link {{ position:absolute; left:-9999px; top:auto; }}
.skip-link:focus {{ left:0; top:0; background:#000; color:#fff; padding:0.6rem 1rem; z-index:100; }}
nav {{ background:var(--card); border-bottom:2px solid var(--border); padding:0.75rem 1rem; }}
nav ul {{ list-style:none; margin:0; padding:0; display:flex; flex-wrap:wrap; gap:0.75rem; justify-content:center; }}
main {{ max-width:54rem; margin:0 auto; padding:1.5rem 1rem 3rem; }}
h1 {{ font-size:2rem; border-bottom:3px solid #000; padding-bottom:0.4rem; }}
h2 {{ font-size:1.55rem; border-bottom:2px solid #000; padding-bottom:0.25rem; margin-top:2rem; }}
h3 {{ font-size:1.25rem; margin-top:1.5rem; }}
a {{ color:var(--link); text-decoration:underline; }}
:focus {{ outline:3px solid var(--focus); outline-offset:2px; }}
table {{ border-collapse:collapse; width:100%; margin:1rem 0; }}
th, td {{ border:1px solid #000; padding:0.5rem 0.7rem; text-align:start; vertical-align:top; }}
th {{ background:#000; color:#fff; }}
tr:nth-child(even) td {{ background:var(--card); }}
code, kbd {{ font-family:Consolas, "Courier New", monospace; background:var(--card); padding:0.1rem 0.3rem; }}
pre {{ background:var(--card); border:1px solid #000; padding:0.8rem; overflow-x:auto; }}
pre code {{ background:transparent; padding:0; }}
ul, ol {{ padding-inline-start:1.5rem; }}
li {{ margin:0.3rem 0; }}
@media (prefers-reduced-motion: reduce) {{ * {{ transition:none !important; animation:none !important; }} }}
@media (forced-colors: active) {{ body {{ background:Canvas; color:CanvasText; }} a {{ color:LinkText; }} }}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{nav_html}
{subtitle_html}
<main id="main">
{"".join(body_parts)}
</main>
</body>
</html>
"""


def compile_docs() -> List[str]:
    """Render every addon/doc/<lang>/readme.md into addon/doc/<lang>/readme.html."""
    doc_root = ADDON_DIR / "doc"
    rendered: List[str] = []
    if not doc_root.is_dir():
        return rendered

    for lang_dir in sorted(doc_root.iterdir()):
        if not lang_dir.is_dir():
            continue
        md_path = lang_dir / "readme.md"
        if not md_path.is_file():
            continue
        html_path = lang_dir / "readme.html"
        html_doc = markdown_to_html(md_path.read_text(encoding="utf-8"), lang_dir.name)
        html_path.write_text(html_doc, encoding="utf-8", newline="\n")
        rendered.append(lang_dir.name)
    return rendered


def _should_exclude(path: Path) -> bool:
    for part in path.parts:
        if part in EXCLUDED_DIRS:
            return True
    if path.name in EXCLUDED_FILES:
        return True
    if path.suffix.lower() in EXCLUDED_SUFFIXES:
        return True
    return False


def package_addon(build_vars, output_path: Optional[Path] = None) -> Tuple[Path, str, int]:
    """Package addon/ + LICENSE into a clean .nvda-addon ZIP archive."""
    info = build_vars.addon_info
    if output_path is None:
        DIST_DIR.mkdir(parents=True, exist_ok=True)
        output_path = DIST_DIR / f"{info['addon_name']}-{info['addon_version']}.nvda-addon"
    else:
        output_path.parent.mkdir(parents=True, exist_ok=True)

    count = 0
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for root, dirs, files in os.walk(ADDON_DIR):
            dirs[:] = sorted(d for d in dirs if d not in EXCLUDED_DIRS)
            for fname in sorted(files):
                full_path = Path(root) / fname
                rel_path = full_path.relative_to(ADDON_DIR)
                if _should_exclude(rel_path):
                    continue
                zf.write(full_path, arcname=rel_path.as_posix())
                count += 1

        license_path = REPO_ROOT / "LICENSE"
        if license_path.is_file():
            zf.write(license_path, arcname="LICENSE")
            count += 1

    sha256 = hashlib.sha256(output_path.read_bytes()).hexdigest()
    return output_path, sha256, count


def main() -> int:
    parser = argparse.ArgumentParser(description="Build NVDA add-on package.")
    parser.add_argument("--pot-only", action="store_true", help="Only extract build/nvda.pot.")
    parser.add_argument("--output", type=Path, default=None, help="Optional custom output path.")
    args = parser.parse_args()

    build_vars = load_build_vars()
    manifest_path = generate_manifest(build_vars)
    print(f"Manifest generated: {manifest_path.relative_to(REPO_ROOT)}")

    pot_path = extract_pot(build_vars)
    pot_entries = len(polib.pofile(str(pot_path)))
    print(f"POT extracted: {pot_path.relative_to(REPO_ROOT)} ({pot_entries} messages)")
    if args.pot_only:
        return 0

    locales = compile_locales()
    print(f"Compiled locales ({len(locales)}): {', '.join(locales)}")

    docs = compile_docs()
    print(f"Rendered docs ({len(docs)}): {', '.join(docs)}")

    pkg_path, sha256, file_count = package_addon(build_vars, output_path=args.output)
    print(f"Package built: {pkg_path.relative_to(REPO_ROOT)} ({file_count} files, {pkg_path.stat().st_size} bytes)")
    print(f"SHA256: {sha256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
