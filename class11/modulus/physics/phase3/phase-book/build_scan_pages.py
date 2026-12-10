#!/usr/bin/env python3
"""Generate Phys Ph-3 phase-book scan wrappers.

Images stay on S3 (s3://pcm-content-adv/class11/physics/phase3/phase-book/).
Filenames are page-001.png … page-050.png.
Scans 7–50 are printed pages 9.1–9.44.
"""
from __future__ import annotations

from pathlib import Path

BOOK = Path(__file__).resolve().parent
SCAN_DIR = BOOK / "scan"
BASE = "/class11/modulus/physics/phase3/phase-book"
TOTAL = 50

# (scan_lo, scan_hi, section, chapter)
SECTIONS = [
    (1, 1, "Cover", "Front matter"),
    (2, 2, "Blank", "Front matter"),
    (3, 3, "Foreword", "Front matter"),
    (4, 4, "Foreword, reverse", "Front matter"),
    (5, 5, "Contents", "Front matter"),
    (6, 6, "Contents, reverse", "Front matter"),
    (7, 26, "Theory", "Rotational Dynamics"),
    (27, 32, "Exercise-1", "Rotational Dynamics"),
    (33, 39, "Exercise-2", "Rotational Dynamics"),
    (40, 40, "Exercise-3", "Rotational Dynamics"),
    (41, 48, "Exercise-4", "Rotational Dynamics"),
    (49, 49, "Previous Year (EAMCET)", "Rotational Dynamics"),
    (50, 50, "Previous Year (JEE Main)", "Rotational Dynamics"),
]


def section_for(scan: int) -> tuple[str, str]:
    for lo, hi, section, chapter in SECTIONS:
        if lo <= scan <= hi:
            return section, chapter
    raise SystemExit(f"unmapped scan {scan}")


def printed(scan: int) -> str:
    if scan < 7:
        return "—"
    return f"9.{scan - 6}"


def write_page(scan: int) -> None:
    section, chapter = section_for(scan)
    page = printed(scan)
    heading = section if scan < 7 else f"{chapter} — {page}"
    prev_link = ""
    next_link = ""
    if scan > 1:
        prev_link = f"[← scan {scan - 1}]({{{{ '{BASE}/scan/scan-page-{scan - 1}/' | relative_url }}}}) · "
    if scan < TOTAL:
        next_link = f" · [scan {scan + 1} →]({{{{ '{BASE}/scan/scan-page-{scan + 1}/' | relative_url }}}})"
    body = f"""---
layout: default
title: "Scan {scan}"
description: "Phys Ph-3 Phase Book — {page if scan >= 7 else section} (scan {scan}/{TOTAL}) — {chapter}"
parent: Book scans
grand_parent: Phase Book
mathjax: false
nav_exclude: true
---

# {heading}

<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">Scan {scan}/{TOTAL}</span> <span class="tag tag-easy">{section}</span>

{{% include pcm_phyph3_scan.html page={scan} total={TOTAL} %}}

---

{prev_link}[Phase-book hub]({{{{ '{BASE}/' | relative_url }}}}) · [All scans]({{{{ '{BASE}/scan/' | relative_url }}}}){next_link}
"""
    page_dir = SCAN_DIR / f"scan-page-{scan}"
    page_dir.mkdir(parents=True, exist_ok=True)
    (page_dir / "index.md").write_text(body, encoding="utf-8")


def write_index() -> None:
    rows = [
        "| Scan | Printed | Section | Open |",
        "| ---- | ------- | ------- | ---- |",
    ]
    for scan in range(1, TOTAL + 1):
        section, chapter = section_for(scan)
        label = section if scan < 7 else f"{chapter} · {section}"
        rows.append(
            f"| {scan} | {printed(scan)} | {label} | "
            f"[Open]({{{{ '{BASE}/scan/scan-page-{scan}/' | relative_url }}}}) |"
        )
    text = f"""---
layout: default
title: Book scans
nav_order: 1
description: "Scanned pages — Phys Ph-3 Phase Book (50 pages, through printed 9.44)"
parent: Phase Book
grand_parent: Phase 3
mathjax: false
has_children: true
---

# Book scans — Phase Book

<span class="badge badge-modulus">Modulus</span> Use **← →** arrow keys on any scan page. Images are served from S3. Scans 7–50 are printed pages 9.1–9.44.

{{% include pcm_phyph3_scan.html page=1 total={TOTAL} %}}

---

{chr(10).join(rows)}
"""
    (SCAN_DIR / "index.md").write_text(text, encoding="utf-8")


def main() -> None:
    for scan in range(1, TOTAL + 1):
        write_page(scan)
    write_index()
    print(f"wrote {TOTAL} scan pages")


if __name__ == "__main__":
    main()
