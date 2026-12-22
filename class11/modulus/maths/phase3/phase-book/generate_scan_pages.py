#!/usr/bin/env python3
"""Generate Maths Ph-3 phase-book scan wrappers, YAML, and the page-jump map.

Images stay on S3 (s3://pcm-content-adv-2/class11/maths/phase3/phase-book/).
Filenames are page-001.png … page-222.png. Booklet pages are 10.1–13.70.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BOOK = Path(__file__).resolve().parent
OUTPUT_DIR = BOOK / "scan"
DATA = ROOT / "_data" / "mathph3_phasebook_scans.yml"
TOPICS = ROOT / "_data" / "mathph3_phasebook_topics.yml"
JS = ROOT / "assets" / "js" / "pcm-mathph3-pages.js"
BASE = "/class11/modulus/maths/phase3/phase-book"
HUB_TITLE = "Maths Ph-3 Phase Book"
TOTAL = 222

FRONT = {
    1: "cover",
    2: "blank",
    3: "intro",
    4: "blank",
    5: "toc",
    6: "blank",
}
BACK = {
    221: "blank",
    222: "back",
}

# (scan_lo, scan_hi, chapter, offset) → book_page = f"{chapter}.{scan - offset}"
CHAPTERS = [
    (7, 50, 10, 6),
    (51, 86, 11, 50),
    (87, 150, 12, 86),
    (151, 220, 13, 150),
]

TOPIC_ROWS = [
    (1, 6, "Front matter", None),
    (7, 20, "Matrices · theory", "Theory"),
    (21, 23, "Matrices · Exercise-1", "Exercise"),
    (24, 27, "Matrices · Exercise-2", "Exercise"),
    (28, 28, "Matrices · Exercise-3", "Exercise"),
    (29, 33, "Matrices · Exercise-4", "Exercise"),
    (34, 34, "Matrices · EAMCET", "PYQ"),
    (35, 44, "Matrices · JEE Main", "PYQ"),
    (45, 48, "Matrices · JEE Advanced", "PYQ"),
    (49, 50, "Matrices · answer key", "Answer key"),
    (51, 63, "Determinants · theory", "Theory"),
    (64, 66, "Determinants · Exercise-1", "Exercise"),
    (67, 70, "Determinants · Exercise-2", "Exercise"),
    (71, 75, "Determinants · Exercise-3 & 4", "Exercise"),
    (76, 76, "Determinants · EAMCET", "PYQ"),
    (77, 83, "Determinants · JEE Main", "PYQ"),
    (84, 84, "Determinants · JEE Advanced", "PYQ"),
    (85, 86, "Determinants · answer key", "Answer key"),
    (87, 111, "Vectors · theory", "Theory"),
    (112, 117, "Vectors · Exercise-1", "Exercise"),
    (118, 121, "Vectors · Exercise-2", "Exercise"),
    (122, 122, "Vectors · Exercise-3", "Exercise"),
    (123, 126, "Vectors · Exercise-4", "Exercise"),
    (127, 130, "Vectors · EAMCET", "PYQ"),
    (131, 144, "Vectors · JEE Main", "PYQ"),
    (145, 147, "Vectors · JEE Advanced", "PYQ"),
    (148, 150, "Vectors · answer key", "Answer key"),
    (151, 176, "3D Geometry · theory", "Theory"),
    (177, 180, "3D Geometry · Exercise-1", "Exercise"),
    (181, 184, "3D Geometry · Exercise-2", "Exercise"),
    (185, 185, "3D Geometry · Exercise-3", "Exercise"),
    (186, 191, "3D Geometry · Exercise-4", "Exercise"),
    (192, 196, "3D Geometry · EAMCET", "PYQ"),
    (197, 213, "3D Geometry · JEE Main", "PYQ"),
    (214, 218, "3D Geometry · JEE Advanced", "PYQ"),
    (219, 220, "3D Geometry · answer key", "Answer key"),
    (221, 222, "Back matter", None),
]


def book_page(scan: int) -> str:
    if scan in FRONT:
        return FRONT[scan]
    if scan in BACK:
        return BACK[scan]
    for lo, hi, chap, off in CHAPTERS:
        if lo <= scan <= hi:
            return f"{chap}.{scan - off}"
    raise SystemExit(f"unmapped scan {scan}")


def chapter_label(book: str) -> str:
    if book.startswith("10."):
        return "Matrices"
    if book.startswith("11."):
        return "Determinants"
    if book.startswith("12."):
        return "Vectors"
    if book.startswith("13."):
        return "3 Dimensional Geometry"
    return {
        "cover": "Cover",
        "intro": "Introduction",
        "toc": "Table of contents",
        "blank": "Blank",
        "back": "Back cover",
    }.get(book, "Front / back matter")


def rows() -> list[dict]:
    out = []
    for scan in range(1, TOTAL + 1):
        bp = book_page(scan)
        out.append({"scan": scan, "book_page": bp, "file": f"page-{scan:03d}.png"})
    return out


def write_yaml(items: list[dict]) -> None:
    lines = ["# Maths Ph-3 phase-book — S3 keys under class11/maths/phase3/phase-book/"]
    for r in items:
        lines.append(f"- scan: {r['scan']}")
        lines.append(f'  book_page: "{r["book_page"]}"')
        lines.append(f'  file: "{r["file"]}"')
    DATA.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✓ {DATA.relative_to(ROOT)} ({len(items)} pages)")


def write_topics() -> None:
    lines = ["# Maths Ph-3 phase-book topic dock — scan ranges"]
    for start, end, name, kind in TOPIC_ROWS:
        lines.append(f"- start: {start}")
        lines.append(f"  end: {end}")
        lines.append(f'  name: "{name}"')
        if kind:
            lines.append(f'  kind: "{kind}"')
    TOPICS.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✓ {TOPICS.relative_to(ROOT)}")


def write_js(items: list[dict]) -> None:
    book_to_scan = {}
    scan_to_book = {}
    for r in items:
        scan_to_book[str(r["scan"])] = r["book_page"]
        if "." in r["book_page"]:
            book_to_scan[r["book_page"]] = r["scan"]
    JS.parent.mkdir(parents=True, exist_ok=True)
    JS.write_text(
        "/* Maths Ph-3 phase-book page map. Generated from _data/mathph3_phasebook_scans.yml */\n"
        "(function (w) {\n"
        f"  var bookToScan = {json.dumps(book_to_scan, separators=(',', ':'))};\n"
        f"  var scanToBook = {json.dumps(scan_to_book, separators=(',', ':'))};\n"
        "  function resolve(raw) {\n"
        "    var s = String(raw || '').trim().replace(/^p\\.?\\s*/i, '');\n"
        "    var m = s.match(/^(\\d+)\\s*[.\\-]\\s*(\\d+)$/);\n"
        "    if (m) {\n"
        "      var key = parseInt(m[1], 10) + '.' + parseInt(m[2], 10);\n"
        "      return bookToScan.hasOwnProperty(key) ? bookToScan[key] : null;\n"
        "    }\n"
        "    if (/^\\d+$/.test(s)) return parseInt(s, 10);\n"
        "    var low = s.toLowerCase();\n"
        "    for (var n in scanToBook) {\n"
        "      if (String(scanToBook[n]).toLowerCase() === low) return parseInt(n, 10);\n"
        "    }\n"
        "    return null;\n"
        "  }\n"
        "  w.pcmMathPh3Pages = { bookToScan: bookToScan, scanToBook: scanToBook, resolve: resolve };\n"
        "  w.pcmMathPh3ResolvePage = w.pcmMathPh3ResolvePage || resolve;\n"
        "})(window);\n",
        encoding="utf-8",
    )
    print(f"✓ {JS.relative_to(ROOT)}")


def scan_url(n: int) -> str:
    return f"{{{{ '{BASE}/scan/scan-page-{n}/' | relative_url }}}}"


def write_scan_index(items: list[dict]) -> None:
    lines = [
        "---",
        "layout: default",
        "title: Book scans",
        "nav_order: 1",
        f'description: "Scanned pages — Maths Ph-3 Phase Book ({TOTAL} pages, S3)"',
        f"parent: {HUB_TITLE}",
        'grand_parent: "Maths — Phase 3"',
        "mathjax: false",
        "has_children: true",
        "---",
        "",
        "# Book scans — Maths Ph-3 Phase Book",
        "",
        '<span class="badge badge-modulus">Modulus</span> Use **← →** arrow keys on any scan page, or type a booklet page such as **10.1** / **12.26** in **Go to**. Images are served from S3.',
        "",
        "{% include pcm_mathph3_scan.html page=1 %}",
        "",
        "---",
        "",
        "## Chapters",
        "",
        "- **Front matter** — cover, intro, TOC (scans 1–6)",
        "- **Chapter 10: Matrices** — 10.1–10.44 (scans 7–50)",
        "- **Chapter 11: Determinants** — 11.1–11.36 (scans 51–86)",
        "- **Chapter 12: Vectors** — 12.1–12.64 (scans 87–150)",
        "- **Chapter 13: 3 Dimensional Geometry** — 13.1–13.70 (scans 151–220)",
        "- **Back matter** — scans 221–222",
        "",
        "---",
        "",
        "## All pages",
        "",
        '<div class="pcm-qa-sheet" markdown="1">',
        "",
        "| Scan | Page | Scan | Page | Scan | Page | Scan | Page |",
        "| ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |",
    ]
    for i in range(0, len(items), 4):
        cells = []
        for r in items[i : i + 4]:
            n = r["scan"]
            cells.append(f"[{n}]({scan_url(n)})")
            cells.append(r["book_page"])
        while len(cells) < 8:
            cells.append("")
        lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "",
        "</div>",
        "",
        "---",
        "",
        f"[← Phase-book hub]({{{{ '{BASE}/' | relative_url }}}})",
        "",
    ]
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "index.md").write_text("\n".join(lines), encoding="utf-8")
    print("✓ scan/index.md")


def write_scan_pages(items: list[dict]) -> None:
    for r in items:
        n = r["scan"]
        book = r["book_page"]
        chap = chapter_label(book)
        heading = chap if book in {"cover", "intro", "toc", "blank", "back"} else f"{chap} — {book}"
        md = f"""---
layout: default
title: "Scan {n}"
description: "Maths Ph-3 Phase Book — {book} (scan {n}/{TOTAL}) — {chap}"
parent: Book scans
grand_parent: {HUB_TITLE}
mathjax: false
nav_exclude: true
---

# {heading}

<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">Scan {n}/{TOTAL}</span>

{{% include pcm_mathph3_scan.html page={n} %}}

---

[Phase-book hub]({{{{ '{BASE}/' | relative_url }}}}) · [All scans]({{{{ '{BASE}/scan/' | relative_url }}}})"""
        if n > 1:
            md += f" · [← scan {n - 1}]({scan_url(n - 1)})"
        if n < TOTAL:
            md += f" · [scan {n + 1} →]({scan_url(n + 1)})"
        md += "\n"
        page_dir = OUTPUT_DIR / f"scan-page-{n}"
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.md").write_text(md, encoding="utf-8")
    print(f"✓ {TOTAL} scan pages → {OUTPUT_DIR}")


def main() -> None:
    items = rows()
    write_yaml(items)
    write_topics()
    write_js(items)
    write_scan_index(items)
    write_scan_pages(items)


if __name__ == "__main__":
    main()
