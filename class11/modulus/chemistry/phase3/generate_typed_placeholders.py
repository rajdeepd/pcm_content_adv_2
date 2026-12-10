#!/usr/bin/env python3
"""Write Chem Ph-3 phase-book typed placeholders (TODO) + typed/index.md."""
from __future__ import annotations

from pathlib import Path

PHASE3 = Path(__file__).resolve().parent
BOOK = PHASE3 / "phase-book"
TYPED = BOOK / "typed"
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
BACK = {281: "blank", 282: "back"}
CHAPTERS = [
    (7, 52, 9, 6),
    (53, 102, 10, 52),
    (103, 162, 11, 102),
    (163, 234, 12, 162),
    (235, 280, 13, 234),
]
GROUPS = [
    (1, 6, "Front matter"),
    (7, 52, "Chapter 9: IUPAC Nomenclature"),
    (53, 102, "Chapter 10: Isomerism"),
    (103, 162, "Chapter 11: General Organic Chemistry"),
    (163, 234, "Chapter 12: Hydrocarbons"),
    (235, 280, "Chapter 13: Aromatic Compounds"),
    (281, 282, "Back matter"),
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


def nav_chapter(book: str) -> str:
    if book.startswith("9."):
        return "Ch 9: IUPAC Nomenclature"
    if book.startswith("10."):
        return "Ch 10: Isomerism"
    if book.startswith("11."):
        return "Ch 11: General Organic Chemistry"
    if book.startswith("12."):
        return "Ch 12: Hydrocarbons"
    if book.startswith("13."):
        return "Ch 13: Aromatic Compounds"
    return chapter_label(book)


def typed_url(n: int) -> str:
    return f"{{{{ '{BASE}/typed/typed-page-{n}/' | relative_url }}}}"


def scan_url(n: int) -> str:
    return f"{{{{ '{BASE}/scan/scan-page-{n}/' | relative_url }}}}"


def write_page(scan: int) -> None:
    page_dir = TYPED / f"typed-page-{scan}"
    dest = page_dir / "index.md"
    if dest.exists() and "status: todo" not in dest.read_text(encoding="utf-8"):
        return
    book = book_page(scan)
    chap = chapter_label(book)
    nav = nav_chapter(book)
    title = f"Typed p. {book}"
    prev_attr = f" prev_scan={scan - 1}" if scan > 1 else ""
    next_attr = f" next_scan={scan + 1}" if scan < TOTAL else ""
    md = f"""---
layout: default
title: "{title}"
book_page: "{book}"
scan: {scan}
parent: Typed pages
grand_parent: {HUB_TITLE}
description: "TODO — type Chem Ph-3 Phase Book p. {book} (scan {scan}) — {chap}"
mathjax: true
nav_exclude: true
status: todo
---

{{% include pcm_chemph3_typed_nav.html scan={scan} book_page="{book}" chapter="{nav}"{prev_attr}{next_attr} %}}

<div class="warning" markdown="1">

**TODO.** Type this page from the scan (booklet **{book}**, scan **{scan}** — {chap}). Keep the printed layout. Do not invent extra commentary here.

</div>

---

[Scan p. {book}]({scan_url(scan)}) · [All typed]({{{{ '{BASE}/typed/' | relative_url }}}}) · [Phase-book hub]({{{{ '{BASE}/' | relative_url }}}})
"""
    page_dir.mkdir(parents=True, exist_ok=True)
    dest.write_text(md, encoding="utf-8")


def write_index() -> None:
    lines = [
        "---",
        "layout: default",
        "title: Typed pages",
        "nav_order: 3",
        f'description: "Typed placeholders — Chem Ph-3 Phase Book ({TOTAL} pages, all TODO)"',
        f"parent: {HUB_TITLE}",
        "grand_parent: Chem Ph-3 Complete",
        "mathjax: false",
        "has_children: true",
        "---",
        "",
        "# Typed pages — Chem Ph-3 Phase Book",
        "",
        '<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">TODO</span> Placeholder pages for every scan. Type from the original booklet; status stays **TODO** until the page is transcribed.',
        "",
        f"Range: **scans 1–{TOTAL}**. Images stay on S3.",
        "",
    ]
    for lo, hi, heading in GROUPS:
        lines += [
            f"## {heading}",
            "",
            "| Scan | Book | Typed | Scan | Status |",
            "| ---- | ---- | ----- | ---- | ------ |",
        ]
        for n in range(lo, hi + 1):
            book = book_page(n)
            lines.append(
                f"| {n} | {book} | [Typed]({typed_url(n)}) | [Scan]({scan_url(n)}) | TODO |"
            )
        lines.append("")
    lines += [
        "---",
        "",
        f"[← Phase-book hub]({{{{ '{BASE}/' | relative_url }}}}) · [Book scans]({{{{ '{BASE}/scan/' | relative_url }}}}) · [Topic map]({{{{ '{BASE}/topic-map/' | relative_url }}}})",
        "",
    ]
    TYPED.mkdir(parents=True, exist_ok=True)
    (TYPED / "index.md").write_text("\n".join(lines), encoding="utf-8")
    print("✓ typed/index.md")


def main() -> None:
    TYPED.mkdir(parents=True, exist_ok=True)
    write_index()
    for scan in range(1, TOTAL + 1):
        write_page(scan)
    print(f"✓ {TOTAL} typed placeholders → {TYPED}")


if __name__ == "__main__":
    main()
