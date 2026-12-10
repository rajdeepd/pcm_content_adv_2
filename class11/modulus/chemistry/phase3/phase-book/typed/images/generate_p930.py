#!/usr/bin/env python3
"""Structures for Chem Ph-3 booklet p. 9.30 (Exercise 2, Q3-Q14).

Each question figure is drawn plain; the *-num variants carry the IUPAC
locants used in the worked solutions (blue numbers, red parent chain).
"""

import math
from pathlib import Path
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
INK = "#1a1a1a"
NUM = "#1d4ed8"
CHAIN = "#b91c1c"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class S:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.strokes, self.hi, self.labels = [], [], []

    def line(self, a, b, hi=False):
        el = f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
        (self.hi if hi else self.strokes).append(el)

    def path(self, pts, hi=False):
        for a, b in zip(pts, pts[1:]):
            self.line(a, b, hi)

    def double(self, a, b, toward, hi=False):
        """Second line of a double bond, offset toward point `toward`."""
        self.line(a, b, hi)
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L, dx / L
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if (toward[0] - mx) * nx + (toward[1] - my) * ny < 0:
            nx, ny = -nx, -ny
        off, trim = 4.2, 0.16
        p = (a[0] + dx * trim + nx * off, a[1] + dy * trim + ny * off)
        q = (b[0] - dx * trim + nx * off, b[1] - dy * trim + ny * off)
        self.line(p, q, hi)

    def text(self, x, y, s, size=12, anchor="middle", color=None, bold=False):
        parts, buf, i = [], "", 0
        while i < len(s):
            if s[i] == "_" and i + 1 < len(s) and s[i + 1] == "{":
                if buf:
                    parts.append(esc(buf))
                    buf = ""
                j = s.find("}", i + 2)
                parts.append(f'<tspan baseline-shift="sub" font-size="{max(8, size - 2)}">{esc(s[i + 2:j])}</tspan>')
                i = j + 1
            else:
                buf += s[i]
                i += 1
        if buf:
            parts.append(esc(buf))
        fill = f' fill="{color}"' if color else ""
        weight = ' font-weight="700"' if bold else ""
        self.labels.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{fill}{weight}>{"".join(parts)}</text>'
        )

    def num(self, x, y, n):
        self.text(x, y + 4, str(n), size=10.5, color=NUM, bold=True)

    def save(self, name):
        hi = ""
        if self.hi:
            hi = f'<g fill="none" stroke="{CHAIN}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">\n' + "\n".join(self.hi) + "\n</g>\n"
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">\n'
            f"<title>{esc(self.title)}</title>\n"
            f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n'
            f'<g fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">\n'
            + "\n".join(self.strokes)
            + "\n</g>\n"
            + hi
            + f'<g fill="{INK}" font-family="Times New Roman, Times, serif">\n'
            + "\n".join(self.labels)
            + "\n</g>\n</svg>\n"
        )
        path = OUT / name
        path.write_text(svg)
        ET.parse(path)
        return path


def ring(cx, cy, r, n, start=-90):
    return [(cx + r * math.cos(math.radians(start + 360 * k / n)),
             cy + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]


def out(c, v, d):
    """Point d beyond ring vertex v, radially away from centre c."""
    dx, dy = v[0] - c[0], v[1] - c[1]
    L = math.hypot(dx, dy)
    return (v[0] + dx / L * d, v[1] + dy / L * d)


def inside(c, v, f=0.6):
    return (c[0] + (v[0] - c[0]) * f, c[1] + (v[1] - c[1]) * f)


def polar(p, deg, d):
    return (p[0] + d * math.cos(math.radians(deg)), p[1] + d * math.sin(math.radians(deg)))


# ---------------------------------------------------------------- Q3
def q3(numbered):
    s = S(170, 112, "3-Ethyl-4,4-dimethylheptane" if numbered else "Q3 structure")
    A, B, C, D, E, F, G = (12, 62), (35, 48), (58, 62), (81, 48), (104, 62), (127, 48), (150, 62)
    s.line(D, (68, 28)); s.line(D, (94, 28))
    s.line(E, (104, 86)); s.line((104, 86), (84, 98))
    s.path([A, B, C, D, E, F, G], hi=numbered)
    if numbered:
        pos = {7: (A[0], A[1] + 12), 6: (B[0], B[1] - 12), 5: (C[0], C[1] + 12),
               4: (D[0], D[1] + 13), 3: (E[0] + 11, E[1] + 9), 2: (F[0], F[1] - 12), 1: (G[0], G[1] + 12)}
        for n, p in pos.items():
            s.num(p[0], p[1], n)
    return s.save("p930-q3-num.svg" if numbered else "p930-q3.svg")


# ---------------------------------------------------------------- Q6
def q6(numbered):
    s = S(214, 118, "5,6-Diethyl-3-methyldec-4-ene" if numbered else "Q6 structure")
    Ca, Ct, Cb, Cd, Ce = (84, 54), (60, 40), (110, 40), (136, 54), (160, 40)
    Cc, Cf, Cg, Ch, Ci = (84, 84), (60, 98), (110, 98), (136, 84), (160, 98)
    s.line(Ca, Ct); s.line(Ct, (40, 52)); s.text(37, 57, "Me", anchor="end")
    s.line(Cd, (136, 26)); s.text(136, 20, "Me")
    s.line(Cc, Cf); s.line(Cf, (40, 86)); s.text(37, 90, "Me", anchor="end")
    s.text(185, 57, "Me", anchor="start"); s.text(185, 90, "Me", anchor="start")
    chain = [(182, 52), Ce, Cd, Cb, Ca, Cc, Cg, Ch, Ci, (182, 86)]
    s.path(chain[:4], hi=numbered)
    s.double(Cb, Ca, (110, 70), hi=numbered)
    s.path(chain[4:], hi=numbered)
    if numbered:
        pos = {1: (195, 42), 2: (160, 28), 3: (146, 66), 4: (110, 28), 5: (73, 64),
               6: (73, 78), 7: (110, 111), 8: (136, 72), 9: (160, 111), 10: (197, 104)}
        for n, p in pos.items():
            s.num(p[0], p[1], n)
    return s.save("p930-q6-num.svg" if numbered else "p930-q6.svg")


# ---------------------------------------------------------- Q9 / Q13
def five_ring(name, halo, numbered):
    title = f"1-{'Chloro' if halo == 'Cl' else 'Bromo'}-3-ethyl-2-methylcyclopentane"
    s = S(150, 124, title if numbered else f"Q{9 if halo == 'Cl' else 13} structure")
    c = (62, 66)
    v = ring(c[0], c[1], 26, 5, start=-126)   # v0 top-left, v1 top-right, v2 right, v3 bottom, v4 left
    s.path(v + [v[0]])
    t = out(c, v[0], 14); s.line(v[0], t); s.text(t[0] + 2, t[1] - 4, halo)
    m = polar(v[1], -35, 18); s.line(v[1], m); s.text(m[0] + 1, m[1] + 2, "CH_{3}", anchor="start")
    e = polar(v[2], 40, 18); s.line(v[2], e); s.text(e[0] + 1, e[1] + 10, "C_{2}H_{5}", anchor="start")
    if numbered:
        for n, k in ((1, 0), (2, 1), (3, 2), (4, 3), (5, 4)):
            p = inside(c, v[k], 0.55); s.num(p[0], p[1], n)
    return s.save(name)


# ---------------------------------------------------------------- Q10
def q10(numbered):
    s = S(190, 150, "1,4-Diethyl-2-methyl-5-propylcyclohexane" if numbered else "Q10 structure")
    c = (92, 66)
    v = ring(c[0], c[1], 26, 6)   # 0 top, 1 UR, 2 LR, 3 bottom, 4 LL, 5 UL
    s.path(v + [v[0]])
    s.line(v[0], (v[0][0], v[0][1] - 22))                       # methyl
    a = polar(v[1], -30, 22); s.path([v[1], a, polar(a, 30, 22)])  # ethyl
    b = polar(v[3], 90, 20); b2 = polar(b, 30, 22); s.path([v[3], b, b2, polar(b2, 90, 20)])  # propyl
    l = polar(v[4], 150, 22); s.path([v[4], l, polar(l, 210, 22)])  # ethyl
    if numbered:
        for n, k in ((1, 1), (2, 0), (3, 5), (4, 4), (5, 3), (6, 2)):
            p = inside(c, v[k], 0.58); s.num(p[0], p[1], n)
    return s.save("p930-q10-num.svg" if numbered else "p930-q10.svg")


# ---------------------------------------------------------------- Q11
def methylcyclohexene(s, cx, cy, r, labels=None):
    c = (cx, cy)
    v = ring(cx, cy, r, 6)
    for k in range(6):
        if k == 1:
            s.double(v[1], v[2], c)
        else:
            s.line(v[k], v[(k + 1) % 6])
    a = polar(v[0], -90, r * 0.75); s.path([v[0], a, polar(a, -30, r * 0.8)])  # ethyl
    s.line(v[1], polar(v[1], -30, r * 0.8))                                   # methyl
    if labels:
        for k, n in labels.items():
            p = inside(c, v[k], 0.6); s.num(p[0], p[1], n)


def q11():
    s = S(110, 104, "Q11 structure")
    methylcyclohexene(s, 50, 62, 26)
    s.save("p930-q11.svg")
    opts = S(280, 230, "Q11 numbering options (a) to (d)")
    sets = {
        "(a)": (70, 70, {0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6}),
        "(b)": (210, 70, {0: 2, 5: 3, 4: 4, 3: 5, 2: 6, 1: 1}),
        "(c)": (70, 180, {0: 3, 1: 2, 2: 1, 3: 6, 4: 5, 5: 4}),
        "(d)": (210, 180, {0: 6, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5}),
    }
    for lab, (x, y, labels) in sets.items():
        methylcyclohexene(opts, x, y, 24, labels)
        opts.text(x - 50, y + 4, lab, size=12)
    opts.save("p930-q11-options.svg")


# ---------------------------------------------------------------- Q12
def q12(numbered):
    s = S(120, 124, "3-Ethylidenecyclohex-1-ene" if numbered else "Q12 structure")
    c = (52, 78)
    v = ring(c[0], c[1], 26, 6)
    for k in range(6):
        if k == 1:
            s.double(v[1], v[2], c)
        else:
            s.line(v[k], v[(k + 1) % 6])
    a = (v[0][0], v[0][1] - 22)
    s.double(v[0], a, (v[0][0] + 10, v[0][1] - 11))
    s.line(a, polar(a, -30, 20))
    if numbered:
        for n, k in ((1, 2), (2, 1), (3, 0), (4, 5), (5, 4), (6, 3)):
            p = inside(c, v[k], 0.58); s.num(p[0], p[1], n)
    return s.save("p930-q12-num.svg" if numbered else "p930-q12.svg")


# ---------------------------------------------------------------- Q14
def q14(numbered):
    s = S(160, 120, "5-Ethyl-3-methylcyclohex-1-ene" if numbered else "Q14 structure")
    c = (54, 66)
    v = ring(c[0], c[1], 26, 6)
    for k in range(6):
        if k == 4:
            s.double(v[4], v[5], c)
        else:
            s.line(v[k], v[(k + 1) % 6])
    s.line(v[0], (v[0][0], v[0][1] - 14)); s.text(v[0][0], v[0][1] - 18, "CH_{3}")
    e = polar(v[2], -25, 14); s.line(v[2], e); s.text(e[0] + 1, e[1] + 5, "CH_{2}CH_{3}", anchor="start")
    if numbered:
        for n, k in ((1, 4), (2, 5), (3, 0), (4, 1), (5, 2), (6, 3)):
            p = inside(c, v[k], 0.58); s.num(p[0], p[1], n)
    return s.save("p930-q14-num.svg" if numbered else "p930-q14.svg")


if __name__ == "__main__":
    for f in (q3, q6, q10, q12, q14):
        f(False); f(True)
    five_ring("p930-q9.svg", "Cl", False); five_ring("p930-q9-num.svg", "Cl", True)
    five_ring("p930-q13.svg", "Br", False); five_ring("p930-q13-num.svg", "Br", True)
    q11()
    print("ok")
