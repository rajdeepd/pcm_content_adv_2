#!/usr/bin/env python3
"""Generate Chem Phase 3 & 4 exercise-book scan wrappers.

Images stay in Dropbox (and on S3 as page-NNN.png). This only writes markdown.
"""
from __future__ import annotations

from pathlib import Path

BOOK = Path(__file__).resolve().parent
SCAN = BOOK / "scan"
BASE = "/class11/modulus/chemistry/phase3-4/exercise-book"
HUB = "Chem Ph-3 & 4 Exercise Book"
TOTAL = 150

CHAPTERS = [
    (1, 1, "Cover"),
    (2, 2, "Introduction"),
    (3, 3, "Index"),
    (4, 33, "EAS"),
    (34, 55, "13th group elements"),
    (56, 74, "14th group elements"),
    (75, 101, "Hydrogen and its compounds"),
    (102, 149, "Gaseous state"),
    (150, 150, "Back cover"),
]


def chapter(n: int) -> str:
    for lo, hi, name in CHAPTERS:
        if lo <= n <= hi:
            return name
    raise SystemExit(f"unmapped scan {n}")


def page(n: int) -> str:
    label = chapter(n)
    return f"""---
layout: default
title: "Scan {n}"
description: "Chem Ph-3 & 4 exercise book — {label}, scan {n} of {TOTAL}"
parent: Chem exercise scans
grand_parent: {HUB}
mathjax: false
nav_exclude: true
---

# {label} — scan {n}

<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">Phase 3 & 4 · Exercise Book</span>

{{% include pcm_chemph34ex_scan.html page={n} total={TOTAL} title="{HUB}" %}}
"""


def index() -> str:
    rows = "\n".join(
        f"| {n} | {chapter(n)} | [Open]({{{{ '{BASE}/scan/scan-page-{n}/' | relative_url }}}}) |"
        for n in range(1, TOTAL + 1)
    )
    return f"""---
layout: default
title: Chem exercise scans
nav_order: 1
description: "Scanned pages — Chemistry Phase 3 & 4 exercise book (150 pages)"
parent: {HUB}
grand_parent: Chemistry
mathjax: false
nav_exclude: true
---

# Book scans — Chemistry Phase 3 & 4 Exercise Book

<span class="badge badge-modulus">Modulus</span> Use **← →** arrow keys on any scan page.

{{% include pcm_chemph34ex_scan.html page=1 total={TOTAL} title="{HUB}" %}}

---

| Scan | Chapter | Link |
| ---- | ------- | ---- |
{rows}
"""


def main() -> None:
    SCAN.mkdir(parents=True, exist_ok=True)
    (SCAN / "index.md").write_text(index(), encoding="utf-8")
    for n in range(1, TOTAL + 1):
        dest = SCAN / f"scan-page-{n}"
        dest.mkdir(exist_ok=True)
        (dest / "index.md").write_text(page(n), encoding="utf-8")
    print(f"wrote {TOTAL} scan pages under {SCAN}")


if __name__ == "__main__":
    main()
