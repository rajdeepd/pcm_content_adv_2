#!/usr/bin/env python3
"""Print Exercise 4 typed solutions to one A4 PDF, with folds open."""

import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[9]
SITE = ROOT / "_site"
BASE = (
    SITE
    / "class11/modulus/chemistry/phase3/worksheets/electronic-effects/exercise-4"
)
TYPED = Path(__file__).resolve().parents[1]
OUT_DIR = TYPED / "_print"
PDF = TYPED / "exercise-4-solutions.pdf"
HTML = OUT_DIR / "exercise-4-solutions.html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PAGES = [
    ("typed/typed-page-1/index.html", "Single correct"),
    ("typed/typed-page-2/index.html", "One or more correct"),
    ("typed/typed-page-3/index.html", "Integer, paragraph, matching"),
]


class Slice(HTMLParser):
    """Keep the inner HTML of the first element whose class contains `marker`."""

    def __init__(self, marker):
        super().__init__(convert_charrefs=False)
        self.marker = marker
        self.depth = 0
        self.parts = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        hit = self.marker in attr.get("class", "").split()
        if self.depth or hit:
            if hit and not self.depth:
                self.found = True
            self.depth += 1
            rendered = "".join(
                f' {name}' if value is None else f' {name}="{value}"'
                for name, value in attrs
            )
            self.parts.append(f"<{tag}{rendered}>")

    def handle_endtag(self, tag):
        if self.depth:
            self.parts.append(f"</{tag}>")
            self.depth -= 1

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)

    def handle_entityref(self, name):
        if self.depth:
            self.parts.append(f"&{name};")

    def handle_charref(self, name):
        if self.depth:
            self.parts.append(f"&#{name};")


def extract_class(html, marker):
    parser = Slice(marker)
    parser.feed(html)
    if not parser.found:
        raise SystemExit(f"class {marker} not found")
    return "".join(parser.parts)


def extract_key(html):
    start = html.find('id="answer-key"')
    if start < 0:
        raise SystemExit("answer key not found")
    start = html.rfind("<h2", 0, start)
    end = html.find("<hr>", start)
    chunk = html[start:end]
    chunk = re.sub(r"<a class=\"anchor-heading\".*?</a>", "", chunk, flags=re.S)
    chunk = re.sub(r"<p><a href=.*</p>\s*$", "", chunk, flags=re.S)
    return chunk


def prepare(html):
    html = html.replace(
        '<details class="booklet-solution-fold">',
        '<details class="booklet-solution-fold" open>',
    )
    html = html.replace(
        "<strong>Agreed.</strong>",
        '<strong class="mark-yes">Agreed.</strong>',
    )
    html = html.replace(
        "<strong>Disagreed.</strong>",
        '<strong class="mark-no">Disagreed.</strong>',
    )
    html = html.replace(
        "<strong>Disagreed on (d).</strong>",
        '<strong class="mark-no">Disagreed on (d).</strong>',
    )
    return html


def build_html():
    hub = (BASE / "index.html").read_text()
    key = prepare(extract_key(hub))
    sections = [
        "<h1>Exercise 4 — electronic effects</h1>",
        "<p class=\"lede\">Phase Book Chapter 11, booklet 11.38–11.46. "
        "Worked solutions for inductive effect, resonance, mesomeric effect, "
        "hyperconjugation, and aliphatic applications. "
        "Each fold shows the booklet 11.58 key, then whether that key is agreed.</p>",
        f'<section class="sheet">{key}</section>',
    ]
    for rel, _title in PAGES:
        page = (BASE / rel).read_text()
        body = prepare(extract_class(page, "pcm-cpp-worksheet"))
        heading = re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S)
        title = re.sub(r"<[^>]+>", "", heading.group(1) if heading else "").strip()
        sections.append(
            f'<section class="sheet"><h2>{title}</h2>\n{body}\n</section>'
        )
    body = "\n".join(sections)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Exercise 4 solutions</title>
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
    displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
    processEscapes: true,
    packages: {{'[+]': ['ams', 'newcommand', 'textmacros']}}
  }},
  loader: {{ load: ['[tex]/ams', '[tex]/newcommand', '[tex]/textmacros'] }},
  svg: {{ fontCache: 'local' }},
  startup: {{
    pageReady: function () {{
      return MathJax.startup.defaultPageReady().then(function () {{
        document.documentElement.setAttribute('data-math-ready', '1');
      }});
    }}
  }}
}};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js" async></script>
<style>
  @page {{ size: A4; margin: 14mm 14mm 16mm; }}
  html, body {{ margin: 0; padding: 0; background: #fff; }}
  body {{
    font-family: "Iowan Old Style", Palatino, "Palatino Linotype", Georgia, serif;
    font-size: 12.5pt;
    line-height: 1.38;
    color: #1c1917;
  }}
  h1 {{ font-size: 18pt; line-height: 1.2; margin: 0 0 3mm; }}
  h2 {{
    font-size: 14pt;
    margin: 0 0 4mm;
    padding-top: 1mm;
    border-bottom: 0.4pt solid #a8a29e;
    break-before: page;
  }}
  .lede {{ margin: 0 0 5mm; }}
  p {{ margin: 0 0 2.4mm; }}
  ul, ol {{ margin: 0 0 2.4mm; padding-left: 5mm; }}
  li {{ margin: 0 0 1.2mm; }}
  ul.pcm-opts, ul.pcm-opts-stack {{ list-style: none; padding-left: 0; }}
  ul.pcm-opts li {{ margin-bottom: 1.2mm; }}
  table {{ border-collapse: collapse; width: 100%; margin: 0 0 4mm; font-size: 11.5pt; }}
  td, th {{ border: 0.4pt solid #d6d3d1; padding: 1mm 1.6mm; text-align: left; vertical-align: top; }}
  a {{ color: inherit; text-decoration: none; }}
  .pcm-ws-pbref {{ color: #57534e; font-size: 10.5pt; margin: 3mm 0 1mm; }}
  .pcm-ee-pbref {{ color: #57534e; font-size: 10.5pt; margin: 0 0 2mm; }}
  details {{ margin: 0 0 5mm; }}
  summary {{ font-weight: 700; }}
  .booklet-fold-answer {{ margin: 1mm 0 2mm; }}
  .mark-yes {{ color: #166534; }}
  .mark-no {{ color: #9a3412; }}
  mjx-container {{ break-inside: avoid; }}
  mjx-container svg {{ overflow: visible; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML.write_text(build_html())
    if "Disagreed" not in HTML.read_text():
        raise SystemExit("print HTML is missing the key marks; rebuild Jekyll first")
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--no-sandbox",
            "--virtual-time-budget=60000",
            "--run-all-compositor-stages-before-draw",
            f"--print-to-pdf={PDF}",
            HTML.as_uri(),
        ],
        check=True,
    )
    print(PDF)


if __name__ == "__main__":
    main()
