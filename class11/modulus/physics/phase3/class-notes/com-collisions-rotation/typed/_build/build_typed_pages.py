#!/usr/bin/env python3
"""KaTeX pre-render COM / collisions / rotation class-notes typed pages.

Usage:
    python3 build_typed_pages.py
    python3 build_typed_pages.py 1 2 3
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

BUILD_DIR = Path(__file__).resolve().parent
TYPED_DIR = BUILD_DIR.parent
SRC_DIR = BUILD_DIR / "src"
REPO = next(p for p in BUILD_DIR.parents if (p / "_config.yml").is_file())
KATEX_DIR = REPO / "class11/modulus/chemistry/phase1/class-notes/atomic-structure/md"
PRERENDER_JS = KATEX_DIR / "prerender_math.js"
TOTAL_PAGES = 50

FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
KATEX_MARKER = "pcm-katex"


def flatten_katex_svgs(html: str) -> str:
    def _one_line(m: re.Match[str]) -> str:
        return re.sub(r"\s+", " ", m.group(0))

    return re.sub(r"<svg\b[\s\S]*?</svg>", _one_line, html)


def wrap_katex_nomarkdown(text: str) -> str:
    """Keep Kramdown from parsing KaTeX HTML (underscores, SVG paths)."""
    marker = '<span class="pcm-katex'
    out: list[str] = []
    i = 0
    while True:
        j = text.find(marker, i)
        if j < 0:
            out.append(text[i:])
            break
        out.append(text[i:j])
        k = j
        depth = 0
        while k < len(text):
            if text.startswith("<span", k):
                depth += 1
                k += 5
            elif text.startswith("</span>", k):
                depth -= 1
                k += 7
                if depth == 0:
                    break
            else:
                k += 1
        out.append("{::nomarkdown}" + text[j:k] + "{:/nomarkdown}")
        i = k
    return "".join(out)


def restore_flags(fm: str) -> str:
    lines = fm.split("\n")
    out: list[str] = []
    saw_mathjax = False
    for line in lines:
        if re.match(r"\s*mathjax\s*:", line):
            out.append("mathjax: true")
            saw_mathjax = True
        elif re.match(r"\s*prerendered_math\s*:", line):
            continue
        else:
            out.append(line)
    if not saw_mathjax:
        out.append("mathjax: true")
    return "\n".join(out)


def prerender_text(text: str) -> str:
    if not text or ("$" not in text and "\\(" not in text and "\\[" not in text):
        return text
    proc = subprocess.run(
        ["node", str(PRERENDER_JS), "--stdin"],
        input=text,
        capture_output=True,
        text=True,
        cwd=KATEX_DIR,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"KaTeX pre-render failed:\n{proc.stderr or proc.stdout}")
    return proc.stdout


def split_page(raw: str) -> tuple[str, str]:
    m = FRONTMATTER.match(raw)
    if not m:
        raise ValueError("page has no YAML front matter")
    return m.group(1), raw[m.end() :]


def flip_flags(fm: str) -> str:
    lines = fm.split("\n")
    out: list[str] = []
    saw_mathjax = saw_prerender = False
    for line in lines:
        if re.match(r"\s*mathjax\s*:", line):
            out.append("mathjax: false")
            saw_mathjax = True
        elif re.match(r"\s*prerendered_math\s*:", line):
            out.append("prerendered_math: true")
            saw_prerender = True
        else:
            out.append(line)
    if not saw_mathjax:
        out.append("mathjax: false")
    if not saw_prerender:
        out.append("prerendered_math: true")
    return "\n".join(out)


def build_page(page: int) -> str:
    index = TYPED_DIR / f"typed-page-{page}.md"
    if not index.exists():
        return f"skip p.{page}: no typed-page-{page}.md"

    raw = index.read_text(encoding="utf-8")
    fm, body = split_page(raw)

    src = SRC_DIR / f"page-{page}.md"
    already_baked = KATEX_MARKER in body
    if not src.exists():
        if already_baked:
            return f"skip p.{page}: already baked but no source snapshot"
        src.write_text(body, encoding="utf-8")
    elif not already_baked:
        src.write_text(body, encoding="utf-8")

    source_body = src.read_text(encoding="utf-8")
    baked = wrap_katex_nomarkdown(flatten_katex_svgs(prerender_text(source_body)))
    new_fm = flip_flags(fm)
    index.write_text(f"---\n{new_fm}\n---\n{baked}", encoding="utf-8")
    return f"built p.{page}"


def restore_page(page: int) -> str:
    index = TYPED_DIR / f"typed-page-{page}.md"
    src = SRC_DIR / f"page-{page}.md"
    if not index.exists() or not src.exists():
        return f"skip restore p.{page}"
    fm, _ = split_page(index.read_text(encoding="utf-8"))
    index.write_text(f"---\n{restore_flags(fm)}\n---\n{src.read_text(encoding='utf-8')}", encoding="utf-8")
    return f"restored p.{page}"


def main() -> None:
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    if not PRERENDER_JS.is_file():
        raise SystemExit(f"missing {PRERENDER_JS}")
    args = sys.argv[1:]
    restore = False
    if args and args[0] == "--restore":
        restore = True
        args = args[1:]
    pages = [int(a) for a in args] if args else list(range(1, TOTAL_PAGES + 1))
    fn = restore_page if restore else build_page
    for p in pages:
        print(fn(p))


if __name__ == "__main__":
    main()
