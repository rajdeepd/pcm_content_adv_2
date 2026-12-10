#!/usr/bin/env python3
"""Generate Chem Ph-3 phase-book scan wrappers and the scans YAML.

Images stay on S3 (s3://pcm-content-adv/class11/chem/phase3/phase-book/).
Filenames are page-001.png … page-282.png. Booklet pages are 9.1–13.46.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PHASE3 = Path(__file__).resolve().parent
BOOK = PHASE3 / "phase-book"
OUTPUT_DIR = BOOK / "scan"
DATA = ROOT / "_data" / "chemph3_phasebook_scans.yml"
BASE = "/class11/modulus/chemistry/phase3/phase-book"
HUB_TITLE = "Chem Ph-3 Phase Book"
TOTAL = 282

FRONT = {
    1: "cover",
    2: "blank",
    3: "intro",
    4: "blank",
    5: "toc",
    6: "blank",
}
BACK = {
    281: "blank",
    282: "back",
}

# (scan_lo, scan_hi, chapter, offset) → book_page = f"{chapter}.{scan - offset}"
CHAPTERS = [
    (7, 52, 9, 6),
    (53, 102, 10, 52),
    (103, 162, 11, 102),
    (163, 234, 12, 162),
    (235, 280, 13, 234),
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
    if book.startswith("9."):
        return "IUPAC Nomenclature"
    if book.startswith("10."):
        return "Isomerism"
    if book.startswith("11."):
        return "General Organic Chemistry"
    if book.startswith("12."):
        return "Hydrocarbons"
    if book.startswith("13."):
        return "Aromatic Compounds"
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
    lines = ["# Chem Ph-3 phase-book — S3 keys under class11/chem/phase3/phase-book/"]
    for r in items:
        lines.append(f"- scan: {r['scan']}")
        lines.append(f'  book_page: "{r["book_page"]}"')
        lines.append(f'  file: "{r["file"]}"')
    DATA.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"✓ {DATA.relative_to(ROOT)} ({len(items)} pages)")


def scan_url(n: int) -> str:
    return f"{{{{ '{BASE}/scan/scan-page-{n}/' | relative_url }}}}"


def write_scan_index(items: list[dict]) -> None:
    lines = [
        "---",
        "layout: default",
        "title: Book scans",
        "nav_order: 1",
        f'description: "Scanned pages — Chem Ph-3 Phase Book ({TOTAL} pages, S3)"',
        f"parent: {HUB_TITLE}",
        "grand_parent: Chem Ph-3 Complete",
        "mathjax: false",
        "has_children: true",
        "---",
        "",
        "# Book scans — Chem Ph-3 Phase Book",
        "",
        '<span class="badge badge-modulus">Modulus</span> Use **← →** arrow keys on any scan page. Images are served from S3.',
        "",
        "{% include pcm_chemph3_scan.html page=1 %}",
        "",
        "---",
        "",
        "## Chapters",
        "",
        "- **Front matter** — cover, intro, TOC (scans 1–6)",
        "- **Chapter 9: IUPAC Nomenclature** — 9.1–9.46 (scans 7–52)",
        "- **Chapter 10: Isomerism** — 10.1–10.50 (scans 53–102)",
        "- **Chapter 11: General Organic Chemistry** — 11.1–11.60 (scans 103–162)",
        "- **Chapter 12: Hydrocarbons** — 12.1–12.72 (scans 163–234)",
        "- **Chapter 13: Aromatic Compounds** — 13.1–13.46 (scans 235–280)",
        "- **Back matter** — scans 281–282",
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
description: "Chem Ph-3 Phase Book — {book} (scan {n}/{TOTAL}) — {chap}"
parent: Book scans
grand_parent: {HUB_TITLE}
mathjax: false
nav_exclude: true
---

# {heading}

<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">Scan {n}/{TOTAL}</span>

{{% include pcm_chemph3_scan.html page={n} %}}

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
    write_scan_index(items)
    write_scan_pages(items)


if __name__ == "__main__":
    main()
