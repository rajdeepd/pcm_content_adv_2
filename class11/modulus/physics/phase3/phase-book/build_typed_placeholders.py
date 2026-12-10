#!/usr/bin/env python3
"""Write Phys Ph-3 phase-book typed placeholders (TODO) for Rotational Dynamics.

Scans 7–50 = printed 9.1–9.44. Leaves existing non-todo typed pages alone
(currently typed-page-14 and typed-page-15). Rewrites typed/index.md.
"""
from __future__ import annotations

from pathlib import Path

BOOK = Path(__file__).resolve().parent
TYPED = BOOK / "typed"
BASE = "/class11/modulus/physics/phase3/phase-book"
TYPED_LO, TYPED_HI = 7, 50

SECTIONS = [
    (7, 26, "Theory"),
    (27, 32, "Exercise-1"),
    (33, 39, "Exercise-2"),
    (40, 40, "Exercise-3"),
    (41, 48, "Exercise-4"),
    (49, 49, "Previous Year (EAMCET)"),
    (50, 50, "Previous Year (JEE Main)"),
]


def section_for(scan: int) -> str:
    for lo, hi, name in SECTIONS:
        if lo <= scan <= hi:
            return name
    raise SystemExit(f"unmapped scan {scan}")


def printed(scan: int) -> str:
    return f"9.{scan - 6}"


def chapter_nav(scan: int) -> str:
    return f"Rotational Dynamics · {section_for(scan)}"


def footer_brand(scan: int) -> str:
    # Match printed footers: even printed minor → Physics, odd → chapter title.
    minor = scan - 6
    return "Physics" if minor % 2 == 0 else "Rotational Dynamics"


def typed_url(n: int) -> str:
    return f"{{{{ '{BASE}/typed/typed-page-{n}/' | relative_url }}}}"


def scan_url(n: int) -> str:
    return f"{{{{ '{BASE}/scan/scan-page-{n}/' | relative_url }}}}"


def is_done(path: Path) -> bool:
    if not path.exists():
        return False
    text = path.read_text(encoding="utf-8")
    if "status: todo" in text:
        return False
    return "status: typed" in text or "pcm-phyph3-sheet" in text


def write_stub(scan: int) -> str:
    """Return status label for the index table."""
    page_dir = TYPED / f"typed-page-{scan}"
    dest = page_dir / "index.md"
    if is_done(dest):
        return "Typed"

    book = printed(scan)
    section = section_for(scan)
    chapter = chapter_nav(scan)
    brand = footer_brand(scan)
    page_dir.mkdir(parents=True, exist_ok=True)
    body = f"""---
layout: default
title: "Typed {book}"
book_page: "{book}"
scan: {scan}
parent: Typed pages
grand_parent: Phase Book
description: "TODO — type Phys Ph-3 Phase Book {book} (scan {scan}) — Rotational Dynamics · {section}"
mathjax: true
nav_exclude: true
status: todo
---

{{% include pcm_phyph3_typed_nav.html scan={scan} book_page="{book}" chapter="{chapter}" %}}

<div class="pcm-phyph3-sheet pb-todo">

<header class="pb-todo-head">
  <span class="pb-todo-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb-todo-logo">MODULUS</span>
    <span class="pb-todo-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="warning" markdown="1">

**TODO.** Type this page from the scan (printed {book}, scan {scan} — Rotational Dynamics · {section}). Match the printed two-column layout; do not invent content past the scan.

</div>

<p class="pb-todo-hint">Open the embedded scan above, then replace this placeholder with the typed sheet.</p>

<footer class="pb-todo-foot">
  <div class="pb-todo-foot-rule"><span class="pb-todo-brand">{brand}</span></div>
  <span class="pb-todo-num">{book}</span>
</footer>

</div>

<style>
  .pb-todo {{ font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }}
  .pb-todo-head {{ display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.75rem; }}
  .pb-todo-mark {{ font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }}
  .pb-todo-logo {{ display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }}
  .pb-todo-tag {{ display: block; font-size: 0.62rem; letter-spacing: 0.12em; }}
  .pb-todo-hint {{ font-size: 0.9rem; color: #475569; margin: 0.75rem 0 1.25rem; }}
  .pb-todo-foot {{ margin-top: 1.5rem; text-align: center; }}
  .pb-todo-foot-rule {{ display: flex; align-items: center; gap: 0.55rem; width: 100%; }}
  .pb-todo-foot-rule::before, .pb-todo-foot-rule::after {{ content: ""; flex: 1 1 0; border-top: 3px double #111; }}
  .pb-todo-foot .pb-todo-brand {{ font-style: italic; font-size: 0.95rem; white-space: nowrap; }}
  .pb-todo-num {{ display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }}
</style>

{{% include pcm_phyph3_typed_foot.html %}}
"""
    dest.write_text(body, encoding="utf-8")
    return "TODO"


def write_index(statuses: dict[int, str]) -> None:
    lines = [
        "---",
        "layout: default",
        "title: Typed pages",
        "nav_order: 2",
        'description: "Typed Phys Ph-3 Phase Book — Rotational Dynamics 9.1–9.44 (scans 7–50); typed pages plus TODO stubs"',
        "parent: Phase Book",
        "grand_parent: Phase 3",
        "mathjax: true",
        "has_children: true",
        "---",
        "",
        "# Typed pages — Phase Book",
        "",
        '<span class="badge badge-modulus">Modulus</span> <span class="tag tag-medium">Rotational Dynamics</span>',
        "",
        "Printed pages **9.1–9.44** (scans **7–50**). Typed pages keep the printed two-column layout; the rest are TODO stubs linked to their scans.",
        "",
        "Printed page = scan − 6.",
        "",
    ]
    done = sorted(n for n, s in statuses.items() if s == "Typed")
    todo = sorted(n for n, s in statuses.items() if s == "TODO")
    lines.append(
        f"**Typed:** {len(done)} · **TODO:** {len(todo)} · **Total:** {len(statuses)}"
    )
    lines.append("")

    for lo, hi, name in SECTIONS:
        lines.append(f"## {name}")
        lines.append("")
        lines.append("| Scan | Printed | Typed | Scan | Status |")
        lines.append("| ---- | ------- | ----- | ---- | ------ |")
        for scan in range(lo, hi + 1):
            book = printed(scan)
            status = statuses[scan]
            lines.append(
                f"| {scan} | {book} | [Typed]({typed_url(scan)}) | "
                f"[Scan]({scan_url(scan)}) | {status} |"
            )
        lines.append("")

    (TYPED / "index.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    TYPED.mkdir(parents=True, exist_ok=True)
    statuses: dict[int, str] = {}
    for scan in range(TYPED_LO, TYPED_HI + 1):
        statuses[scan] = write_stub(scan)
    write_index(statuses)
    typed_n = sum(1 for s in statuses.values() if s == "Typed")
    todo_n = sum(1 for s in statuses.values() if s == "TODO")
    print(f"Rotational Dynamics typed stubs: Typed={typed_n} TODO={todo_n} total={len(statuses)}")
    for scan, status in statuses.items():
        if status == "Typed":
            print(f"  kept typed-page-{scan}")


if __name__ == "__main__":
    main()
