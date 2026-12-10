#!/usr/bin/env python3
"""Build a print HTML of the Basic Organic Chemistry typed notes and print it to PDF."""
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
SITE_TOPIC = SITE / "class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed"
OUT_DIR = TOPIC / "_print"
OUT_HTML = OUT_DIR / "basic-organic-chemistry.html"
OUT_PDF = TOPIC / "basic-organic-chemistry-typed-notes.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# Body copy stays at 14pt. Figures shrink before the page scale drops below this,
# so a dense page does not turn the notes into tiny type.
MIN_TEXT_SCALE = 0.92

DESCS = {
    1: "Berzelius, vital force, and Wöhler",
    2: "Urea from ammonium cyanate, isomerism, bond-line",
    3: "Bond-line drawings for C3H8, C2H6 and butane",
    4: "Primary, secondary, tertiary and quaternary carbon",
    5: "Types of hydrogen and general formulae",
    6: "Saturated and unsaturated compounds, and DOU",
    7: "DOU from a structure and from a molecular formula",
    8: "Rings as bonds to break, and sigma/pi counts",
    9: "What a functional group is, acids to esters",
    10: "Functional groups from acid halide to thiol",
    11: "Functional groups from amine to oxime",
    12: "Imine, and the types of amine and amide",
    13: "Primary, secondary and tertiary alcohols",
    14: "Multiple bonds and a homologous series",
    15: "Open chain, closed chain, homo- and heterocyclic",
    16: "The five terms of an IUPAC name, and the principal chain",
    17: "Which longest chain, and numbering toward the boss",
    18: "Carbon 1 for the main group, and the least locant rule",
    19: "Alphabetical order, and the secondary prefix",
    20: "Alkoxy and nitro, and di, tri, tetra",
    21: "bis and tris, and the primary prefix",
    22: "Spiro and bicyclic compounds, and the word root",
    23: "ane, ene, yne, and the primary suffix",
    24: "The secondary suffix: carboxylic acid through amide",
    25: "The secondary suffix: cyanide through nitro",
    26: "Solved bond-line names, and alkyl groups",
    27: "Iso: a methyl on carbon 2, and isopropyl",
    28: "Neo: two methyls on carbon 2",
    29: "n-butyl, sec-butyl, tert-butyl, and vinyl",
    30: "The allyl position, vinylic and allylic alcohol",
    31: "Naming a side chain",
    32: "Ylene and ylidene, and principal-chain priority",
    33: "Carboxylic acids, common and IUPAC",
    34: "Maleic, fumaric, cyclic acids, and anhydrides",
    35: "Anhydride examples, opened back to the acids",
    36: "Esters and amides: prefix, suffix, and format",
    37: "When the functional-group carbon stays out of the chain",
}

PREFIX = "/pcm_content_adv_2/"


class PadExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.parts: list[str] = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class", "")
        if self.depth == 0 and tag == "div" and "pcm-classnotes-pad" in cls.split():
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


def extract_pad(html: str) -> str:
    p = PadExtractor()
    p.feed(html)
    if not p.found:
        raise SystemExit("pcm-classnotes-pad not found")
    return "".join(p.parts)


def file_url(path: Path) -> str:
    return path.resolve().as_uri()


def rewrite_urls(html: str) -> str:
    def repl(m: re.Match[str]) -> str:
        rel = m.group(1)
        src = SITE / rel
        if not src.exists():
            src = ROOT / rel
        return f'src="{file_url(src)}"'

    html = re.sub(r'src="' + re.escape(PREFIX) + r'([^"]+)"', repl, html)
    html = re.sub(r"<details([^>]*?)\sopen(=\"[^\"]*\")?", r"<details\1", html)
    html = html.replace("<details open>", "<details>")
    html = re.sub(r'href="#[^"]*"', 'href="#"', html)
    return html


def page_html(n: int) -> str:
    path = SITE_TOPIC / f"typed-page-{n}" / "index.html"
    if not path.exists():
        raise SystemExit(f"missing built page: {path}")
    pad = rewrite_urls(extract_pad(path.read_text()))
    return (
        f'<article class="print-page" id="page-{n}">\n'
        f'<div class="print-page-inner">\n'
        f'<header class="print-page-head">Typed p.&nbsp;{n} · {DESCS[n]}</header>\n'
        f"{pad}\n"
        f"</div>\n"
        "</article>\n"
    )


PRINT_CSS = """
@page { size: A4; margin: 0; }
html, body {
  background: #fff; color: #1e3a8a; margin: 0; padding: 0;
  font-family: Georgia, "Times New Roman", serif;
  width: 210mm;
}
.print-page {
  width: 210mm;
  height: 297mm;
  box-sizing: border-box;
  padding: 8mm 9mm 9mm;
  overflow: hidden;
  page-break-after: always;
  page-break-inside: avoid;
  break-after: page;
  break-inside: avoid;
}
.print-page:last-child { page-break-after: auto; break-after: auto; }
.print-page-inner { transform-origin: top left; }
.print-page-head {
  font-size: 9pt; color: #64748b; margin: 0 0 2mm;
  border-bottom: 1px solid #cbd5e1; padding-bottom: 1mm;
}
.pcm-classnotes-pad {
  max-width: none !important;
  margin: 0 !important;
  padding: 3mm 4mm 3mm 6mm !important;
  box-shadow: none !important;
  border-radius: 0 !important;
  height: auto !important;
  min-height: 0 !important;
  font-size: 14pt !important;
  line-height: 1.38 !important;
}
.pcm-classnotes-pad p,
.pcm-classnotes-pad li {
  margin-top: 0.6mm !important;
  margin-bottom: 0.6mm !important;
}
.pcm-classnotes-pad h2,
.pcm-classnotes-pad h3,
.pcm-classnotes-pad h3.notebook-manuscript-heading,
.pcm-classnotes-pad h4 {
  font-size: 16pt !important;
  line-height: 1.25 !important;
  margin-top: 1.2mm !important;
  margin-bottom: 0.8mm !important;
}
.pcm-classnotes-pad .manuscript-strip {
  font-size: 14pt !important;
  padding: 1.4mm 2.2mm !important;
  margin: 1.2mm 0 !important;
}
.pcm-classnotes-pad img { max-width: 100%; height: auto; }
body.hide-yellow .notebook-yellow-box { display: none !important; }
body.hide-yellow .pcm-fg-aside { display: none !important; }
body.hide-yellow .pcm-fg-row {
  grid-template-columns: minmax(0, 1fr) !important;
}
.table-wrapper { display: block !important; box-shadow: none !important; overflow: visible !important; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #cbd5e1; padding: 2px 5px; vertical-align: top; }
.anchor-heading { text-decoration: none; color: inherit; }
a.anchor-heading svg { display: none !important; }
details.notebook-explain { display: none !important; }
.pcm-fg-row {
  display: grid !important;
  grid-template-columns: minmax(0, 1fr) 58mm;
  column-gap: 3.5mm;
  align-items: start;
  margin: 1.5mm 0;
}
.pcm-fg-aside {
  width: 58mm;
  max-width: 58mm;
}
.pcm-fg-aside .notebook-yellow-box,
.pcm-classnotes-pad .notebook-yellow-box {
  width: 100%;
  box-sizing: border-box;
  min-height: 0 !important;
  font-size: 12.5pt !important;
  line-height: 1.3 !important;
  padding: 1.2mm 2mm !important;
}
"""

FIT_JS = """
<script>
(function () {
  var MIN_SCALE = 0.92;
  function fit() {
    var lines = [];
    document.querySelectorAll(".print-page").forEach(function (page) {
      var inner = page.querySelector(".print-page-inner");
      if (!inner) return;
      inner.style.transform = "none";
      inner.style.width = "100%";
      var imgs = inner.querySelectorAll("img");
      imgs.forEach(function (img) {
        img.style.maxHeight = "";
        img.style.width = "";
      });
      var avail = page.clientHeight - 4;
      var cap = 72;
      var guard = 0;
      while (inner.scrollHeight > avail / MIN_SCALE && imgs.length && cap >= 14 && guard < 24) {
        imgs.forEach(function (img) {
          img.style.maxHeight = cap + "mm";
          img.style.width = "auto";
          img.style.maxWidth = "100%";
        });
        cap -= 3;
        guard++;
      }
      var need = inner.scrollHeight;
      var s = 1;
      if (need > avail) {
        s = avail / need;
        inner.style.transformOrigin = "top left";
        inner.style.transform = "scale(" + s + ")";
        inner.style.width = (100 / s) + "%";
      }
      var shown = s.toFixed(3);
      page.dataset.scale = shown;
      lines.push(page.id + " " + shown);
    });
    var report = document.getElementById("scale-report");
    if (report) report.textContent = lines.join("\\n");
    document.documentElement.dataset.fitted = "1";
  }
  function go() {
    var pending = Array.prototype.filter.call(document.images, function (img) {
      return !img.complete;
    });
    if (!pending.length) {
      fit();
      return;
    }
    var left = pending.length;
    function done() {
      if (--left === 0) fit();
    }
    pending.forEach(function (img) {
      img.addEventListener("load", done);
      img.addEventListener("error", done);
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  else window.addEventListener("load", go);
})();
</script>
"""


def build_html() -> Path:
    css = [
        file_url(SITE / "assets/css/pcm-custom.css"),
        file_url(SITE / "assets/katex/katex.min.css"),
    ]
    missing = [u for u in css if not Path(u.replace("file://", "")).exists()]
    if missing:
        raise SystemExit(f"missing css: {missing}")
    links = "\n".join(f'  <link rel="stylesheet" href="{u}">' for u in css)
    font = (
        '  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=Kalam:wght@400;700&display=swap">'
    )
    body = "\n".join(page_html(n) for n in range(1, 38))
    html_path = OUT_HTML
    html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Basic Organic Chemistry — typed class notes</title>\n"
        f"{font}\n"
        f"{links}\n"
        f"<style>{PRINT_CSS}</style>\n"
        "</head>\n"
        '<body class="hide-yellow">\n'
        f"{body}"
        '<pre id="scale-report" hidden></pre>\n'
        f"{FIT_JS}"
        "</body>\n</html>\n"
    )
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(html)
    return html_path


def chrome(html_path: Path, pdf_path: Path | None) -> str:
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=20000",
        "--run-all-compositor-stages-before-draw",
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


def read_scales(html_path: Path) -> list[tuple[str, float]]:
    dom = chrome(html_path, None)
    match = re.search(r'<pre id="scale-report"[^>]*>(.*?)</pre>', dom, re.S)
    if not match or not match.group(1).strip():
        raise SystemExit(f"scale report missing for {html_path.name}")
    rows = []
    for line in match.group(1).strip().splitlines():
        page, scale = line.split()
        rows.append((page, float(scale)))
    return rows


def print_pdf(html_path: Path) -> Path:
    chrome(html_path, OUT_PDF)
    if not OUT_PDF.exists() or OUT_PDF.stat().st_size < 10000:
        raise SystemExit(f"PDF not written: {OUT_PDF}")
    return OUT_PDF


def main() -> None:
    html = build_html()
    scales = read_scales(html)
    small = [(page, scale) for page, scale in scales if scale < MIN_TEXT_SCALE - 0.001]
    low = min(scales, key=lambda row: row[1])
    print(f"{len(scales)} pages, smallest scale {low[0]}={low[1]:.3f}")
    if small:
        print("  below 0.92: " + ", ".join(f"{page}={scale:.3f}" for page, scale in small))
    pdf = print_pdf(html)
    stale = OUT_PDF.with_name("basic-organic-chemistry-no-yellow-typed-notes.pdf")
    if stale.exists():
        stale.unlink()
    print(f"HTML {html} ({html.stat().st_size} bytes)")
    print(f"PDF  {pdf} ({pdf.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
