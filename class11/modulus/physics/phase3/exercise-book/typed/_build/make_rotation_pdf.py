#!/usr/bin/env python3
"""Print the rotational-mechanics typed sheets (printed pp. 105–114) to one A4 page each."""
from __future__ import annotations

import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path


def repo_root(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "_config.yml").exists():
            return p
    raise SystemExit("could not find repo root")


ROOT = repo_root(Path(__file__).resolve())
TOPIC = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"
SITE_TOPIC = SITE / "class11/modulus/physics/phase3/exercise-book/typed"
OUT_DIR = TOPIC / "_print"
OUT_HTML = OUT_DIR / "rotation.html"
OUT_PDF = TOPIC / "rotation-typed-notes.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PREFIX = "/pcm_content_adv_2/"

# Printed page -> scan folder. Printed page = scan − 2.
PAGES = list(range(105, 115))
DESCS = {
    105: "Rigid body, plane motion, and pure translation",
    106: "Rotation about a fixed axis",
    107: "Angular coordinate",
    108: "Angular velocity and angular acceleration",
    109: "Angular velocity of a body and of a particle",
    110: "Uniform and uniformly accelerated rotation",
    111: "Tangential and normal acceleration",
    112: "Day 1 Mains — rod and discs",
    113: "Day 1 Mains — fan, revolutions, and ω × r",
    114: "Day 1 Mains — flywheel, plate, bob, disc, torch",
}


class BookletExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.parts: list[str] = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class", "")
        if self.depth == 0 and tag == "div" and "booklet-page" in cls.split():
            self.found = True
            self.depth = 1
            self.parts.append(self.get_starttag_text() or "")
            return
        if self.depth:
            self.depth += 1
            self.parts.append(self.get_starttag_text() or "")

    def handle_endtag(self, tag):
        if not self.depth:
            return
        self.parts.append(f"</{tag}>")
        self.depth -= 1

    def handle_startendtag(self, tag, attrs):
        if self.depth:
            self.parts.append(self.get_starttag_text() or "")

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)

    def handle_entityref(self, name):
        if self.depth:
            self.parts.append(f"&{name};")

    def handle_charref(self, name):
        if self.depth:
            self.parts.append(f"&#{name};")

    def handle_comment(self, data):
        if self.depth:
            self.parts.append(f"<!--{data}-->")


def extract_booklet(html: str) -> str:
    parser = BookletExtractor()
    parser.feed(html)
    if not parser.found:
        raise SystemExit("booklet-page not found")
    return "".join(parser.parts)


def file_url(path: Path) -> str:
    return path.resolve().as_uri()


def rewrite_urls(html: str) -> str:
    def repl(m: re.Match[str]) -> str:
        rel = m.group(1)
        src = SITE / rel
        if not src.exists():
            src = ROOT / rel
        if not src.exists():
            raise SystemExit(f"missing asset: {rel}")
        return f'src="{file_url(src)}"'

    html = re.sub(r'src="' + re.escape(PREFIX) + r'([^"]+)"', repl, html)
    html = re.sub(r"<details([^>]*?)\sopen(?:=\"[^\"]*\")?", r"<details\1", html)
    html = html.replace("<details open>", "<details>")
    return html


def page_html(printed: int) -> str:
    scan = printed + 2
    path = SITE_TOPIC / f"typed-page-{scan}" / "index.html"
    if not path.exists():
        raise SystemExit(f"missing built page: {path}")
    booklet = rewrite_urls(extract_booklet(path.read_text()))
    return (
        f'<article class="print-page" id="page-{printed}" data-desc="{DESCS[printed]}">\n'
        f'<div class="print-page-inner">\n'
        f"{booklet}\n"
        f"</div>\n"
        f"</article>\n"
    )


PRINT_CSS = """
@page { size: A4; margin: 0; }
html, body {
  background: #fff; color: #1e293b; margin: 0; padding: 0;
  font-family: "Times New Roman", Times, Georgia, serif;
  width: 210mm;
}
.print-page {
  width: 210mm;
  box-sizing: border-box;
  padding: 10mm 13mm 8mm;
  break-before: page;
  page-break-before: always;
}
.print-page:first-child { break-before: auto; page-break-before: auto; }
.print-page-inner { }
.booklet-page.booklet-page--modulus {
  max-width: none !important;
  width: 100% !important;
  margin: 0 !important;
  box-shadow: none !important;
  border: none !important;
  overflow: visible !important;
  font-size: 10.5pt !important;
  line-height: 1.28 !important;
  color: #1e293b;
}
.booklet-page--modulus .booklet-page-header { margin-bottom: 1mm; }
.booklet-page--modulus .booklet-section {
  font-size: 10.5pt !important;
  letter-spacing: 0.04em;
  margin: 1mm 0 2mm;
}
.booklet-page--modulus h3,
.booklet-page--modulus h3.notebook-manuscript-heading {
  font-size: 13.5pt !important;
  line-height: 1.2 !important;
  margin: 2mm 0 1.2mm !important;
}
.booklet-page--modulus p,
.booklet-page--modulus li {
  font-size: 10.5pt !important;
  line-height: 1.28 !important;
  margin-top: 0.6mm !important;
  margin-bottom: 0.6mm !important;
}
.booklet-page--modulus .info-card,
.booklet-page--modulus .formula-box {
  padding: 2mm 3mm !important;
  margin: 2mm 0 !important;
}
.booklet-page--modulus img {
  max-width: 100% !important;
  height: auto !important;
  break-inside: avoid;
  page-break-inside: avoid;
}
.booklet-page--modulus .formula-box,
.booklet-page--modulus mjx-container[display="true"] {
  break-inside: avoid;
  page-break-inside: avoid;
}
.booklet-page--modulus mjx-container,
.booklet-page--modulus mjx-container[display="true"] {
  overflow: visible !important;
  max-width: 100%;
}
.booklet-page--modulus .booklet-page-foot {
  margin-top: 2mm;
  margin-bottom: 0;
  font-size: 10pt;
  break-before: avoid;
  page-break-before: avoid;
}
details.booklet-solution-fold { display: none !important; }
a.anchor-heading svg { display: none !important; }
a.anchor-heading { color: inherit; text-decoration: none; }
"""

FIT_JS = r"""
<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true,
    packages: {'[+]': ['ams', 'newcommand', 'textmacros']}
  },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] },
  loader: { load: ['[tex]/ams', '[tex]/newcommand', '[tex]/textmacros'] }
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js" id="MathJax-script" async></script>
<script>
(function () {
  function fit() {
    var lines = [];
    document.querySelectorAll(".print-page").forEach(function (page) {
      var inner = page.querySelector(".print-page-inner");
      if (!inner) return;
      lines.push(page.id + " " + Math.round(inner.scrollHeight));
    });
    var math = document.querySelectorAll("mjx-container").length;
    var errors = document.querySelectorAll("mjx-merror").length;
    var report = document.getElementById("scale-report");
    if (report) report.textContent = lines.join(String.fromCharCode(10)) + String.fromCharCode(10) + "math " + math + String.fromCharCode(10) + "errors " + errors;
    document.documentElement.dataset.fitted = "1";
  }
  function go() {
    var pending = Array.prototype.filter.call(document.images, function (img) {
      return !img.complete;
    });
    function afterImages() {
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
      else fit();
    }
    if (!pending.length) {
      afterImages();
      return;
    }
    var left = pending.length;
    function done() { if (--left === 0) afterImages(); }
    pending.forEach(function (img) {
      img.addEventListener("load", done);
      img.addEventListener("error", done);
    });
  }
  function whenMath() {
    if (window.MathJax && MathJax.startup && MathJax.startup.promise) {
      MathJax.startup.promise.then(go);
      return;
    }
    var s = document.getElementById("MathJax-script");
    if (s) {
      s.addEventListener("load", function () {
        if (window.MathJax && MathJax.startup && MathJax.startup.promise)
          MathJax.startup.promise.then(go);
        else setTimeout(go, 400);
      });
    } else {
      setTimeout(whenMath, 100);
    }
  }
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", whenMath);
  else whenMath();
})();
</script>
"""


def build_html() -> Path:
    css = file_url(SITE / "assets/css/pcm-custom.css")
    if not Path(css.replace("file://", "")).exists():
        raise SystemExit(f"missing css: {css}")
    body = "\n".join(page_html(n) for n in PAGES)
    html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Rotational Mechanics — typed notes, pp. 105–114</title>\n"
        f'  <link rel="stylesheet" href="{css}">\n'
        f"<style>{PRINT_CSS}</style>\n"
        "</head>\n<body>\n"
        f"{body}"
        '<pre id="scale-report" hidden></pre>\n'
        f"{FIT_JS}"
        "</body>\n</html>\n"
    )
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html)
    return OUT_HTML


def chrome(html_path: Path, pdf_path: Path | None) -> str:
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=45000",
        "--run-all-compositor-stages-before-draw",
        "--allow-file-access-from-files",
    ]
    if pdf_path is not None:
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        if pdf_path.exists():
            pdf_path.unlink()
        cmd.append(f"--print-to-pdf={pdf_path}")
    else:
        cmd.append("--dump-dom")
    cmd.append(html_path.resolve().as_uri())
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return result.stdout


def read_report(html_path: Path) -> tuple[list[tuple[str, int]], int, int]:
    dom = chrome(html_path, None)
    match = re.search(r'<pre id="scale-report"[^>]*>(.*?)</pre>', dom, re.S)
    if not match or not match.group(1).strip():
        raise SystemExit(f"scale report missing for {html_path.name}")
    rows = []
    math = 0
    errors = 0
    for line in match.group(1).strip().splitlines():
        label, value = line.split()
        if label == "math":
            math = int(value)
        elif label == "errors":
            errors = int(value)
        else:
            rows.append((label, int(value)))
    if math < 1:
        raise SystemExit("MathJax did not render")
    if errors:
        raise SystemExit(f"MathJax errors: {errors}")
    return rows, math, errors


def print_pdf(html_path: Path) -> Path:
    chrome(html_path, OUT_PDF)
    if not OUT_PDF.exists() or OUT_PDF.stat().st_size < 10000:
        raise SystemExit(f"PDF not written: {OUT_PDF}")
    return OUT_PDF


def main() -> None:
    html = build_html()
    rows, math, errors = read_report(html)
    print(f"math nodes {math}, errors {errors}")
    for label, height in rows:
        print(f"  {label} height {height}px")
    pdf = print_pdf(html)
    print(f"HTML {html} ({html.stat().st_size} bytes)")
    print(f"PDF  {pdf} ({pdf.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
