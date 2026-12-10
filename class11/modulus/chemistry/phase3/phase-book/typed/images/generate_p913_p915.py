#!/usr/bin/env python3
"""Black-and-white structures for Chem Ph-3 booklet pages 9.13–9.15."""

import math
from pathlib import Path
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent
INK = "#1a1a1a"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


class S:
    def __init__(self, w, h, title):
        self.w = w
        self.h = h
        self.title = title
        self.strokes = []
        self.labels = []

    def line(self, x1, y1, x2, y2):
        self.strokes.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
        )

    def poly(self, pts, close=False):
        seq = list(pts)
        if close:
            seq = seq + [seq[0]]
        for a, b in zip(seq, seq[1:]):
            self.line(a[0], a[1], b[0], b[1])

    def circle(self, cx, cy, r):
        self.strokes.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>')

    def text(self, x, y, s, size=12, anchor="middle"):
        """s uses _{sub} for a subscript run."""
        parts = []
        i = 0
        buf = ""
        while i < len(s):
            if s[i] == "_" and i + 1 < len(s) and s[i + 1] == "{":
                if buf:
                    parts.append(esc(buf))
                    buf = ""
                j = s.find("}", i + 2)
                parts.append(
                    f'<tspan baseline-shift="sub" font-size="{max(8, size - 2)}">{esc(s[i + 2:j])}</tspan>'
                )
                i = j + 1
            else:
                buf += s[i]
                i += 1
        if buf:
            parts.append(esc(buf))
        body = "".join(parts)
        self.labels.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}">{body}</text>'
        )

    def save(self, name):
        body = "\n".join(self.strokes)
        labels = "\n".join(self.labels)
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img">
<title>{esc(self.title)}</title>
<g fill="none" stroke="{INK}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
{body}
</g>
<g fill="{INK}" font-family="Times New Roman, Times, serif">
{labels}
</g>
</svg>
'''
        path = OUT / name
        path.write_text(svg)
        ET.parse(path)
        return path


def verts(cx, cy, r, n, rot=-90):
    out = []
    for i in range(n):
        a = math.radians(rot + i * (360 / n))
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def parallel(p, q, toward, gap=3.2, shrink=0.12):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = toward[0] - mx, toward[1] - my
    L = math.hypot(dx, dy) or 1
    ox, oy = dx / L * gap, dy / L * gap
    sx, sy = q[0] - p[0], q[1] - p[1]
    return (
        p[0] + sx * shrink + ox,
        p[1] + sy * shrink + oy,
        q[0] - sx * shrink + ox,
        q[1] - sy * shrink + oy,
    )


def chain(s, x, y, heading, n, step=16, spread=32):
    pts = [(x, y)]
    for i in range(n):
        ang = heading + (spread if i % 2 == 0 else -spread)
        a = math.radians(ang)
        x = x + step * math.cos(a)
        y = y + step * math.sin(a)
        pts.append((x, y))
    s.poly(pts)
    return pts


def dbl(s, p, q, toward):
    s.line(*parallel(p, q, toward))


def cap(s, text, y=None, size=12):
    s.text(s.w / 2, y if y is not None else s.h - 8, text, size)


def locants(s, vs, c, nums, frac=0.62, size=9):
    for v, n in zip(vs, nums):
        x = c[0] + (v[0] - c[0]) * frac
        y = c[1] + (v[1] - c[1]) * frac
        s.text(x, y + 3, str(n), size)


def hexagon(s, cx, cy, r=28):
    vs = verts(cx, cy, r, 6, -90)
    s.poly(vs, close=True)
    return vs


def benzene(s, cx, cy, r=16):
    vs = hexagon(s, cx, cy, r)
    s.circle(cx, cy, r * 0.58)
    return vs


def label_beyond(s, origin, end, text, size=11, pad=11):
    dx, dy = end[0] - origin[0], end[1] - origin[1]
    L = math.hypot(dx, dy) or 1
    s.text(end[0] + dx / L * pad, end[1] + dy / L * 4 + 3, text, size)


# ---------- 9.13 ----------

def eg_propyl_cyclohexanol():
    s = S(210, 168, "2-Propylcyclohexan-1-ol")
    c = (78, 72)
    vs = hexagon(s, *c, 30)
    locants(s, vs, c, range(1, 7))
    # OH on C1 (top)
    s.line(*vs[0], vs[0][0], vs[0][1] - 16)
    s.text(vs[0][0], vs[0][1] - 20, "OH", 12)
    # propyl on C2 (upper right)
    chain(s, *vs[1], -18, 3, 18, 34)
    cap(s, "2-Propylcyclohexan-1-ol")
    s.save("p913-eg1.svg")


def eg_cyclohexyl_propanol():
    s = S(250, 150, "1-Cyclohexylpropan-2-ol")
    c = (48, 62)
    vs = hexagon(s, *c, 26)
    # chain from the right-hand vertex (between 1 and 2, use vertex 1)
    x, y = vs[1]
    # C1 of the chain
    p1 = (x + 22, y)
    p2 = (p1[0] + 28, y)
    p3 = (p2[0] + 28, y)
    s.line(x, y, *p1)
    s.line(*p1, *p2)
    s.line(*p2, *p3)
    s.text(p1[0], p1[1] - 8, "1", 10)
    s.text(p2[0], p2[1] - 8, "2", 10)
    s.text(p3[0], p3[1] - 8, "3", 10)
    s.line(p2[0], p2[1], p2[0], p2[1] + 16)
    s.text(p2[0], p2[1] + 28, "OH", 12)
    cap(s, "1-Cyclohexylpropan-2-ol")
    s.save("p913-eg2.svg")


def eg_propyl_cyclopropanol():
    s = S(200, 160, "2-propyl cyclopropan-1-ol")
    c = (70, 70)
    vs = verts(*c, 26, 3, -90)
    s.poly(vs, close=True)
    locants(s, vs, c, (1, 2, 3), 0.5)
    s.line(*vs[0], vs[0][0], vs[0][1] - 16)
    s.text(vs[0][0], vs[0][1] - 20, "OH", 12)
    chain(s, *vs[1], 18, 3, 16, 34)
    cap(s, "2-propyl cyclopropan-1-ol")
    s.save("p913-eg3.svg")


def eg_cyhex_cn():
    s = S(160, 150, "Cyclohexanecarbonitrile")
    c = (80, 78)
    vs = hexagon(s, *c, 28)
    s.line(*vs[0], vs[0][0], vs[0][1] - 18)
    s.text(vs[0][0], vs[0][1] - 22, "CN", 12)
    cap(s, "Cyclohexanecarbonitrile")
    s.save("p913-cn.svg")


def eg_cyhex_cho():
    s = S(170, 150, "Cyclohexanecarbaldehyde")
    c = (85, 78)
    vs = hexagon(s, *c, 28)
    s.line(*vs[0], vs[0][0], vs[0][1] - 18)
    s.text(vs[0][0], vs[0][1] - 22, "CHO", 12)
    cap(s, "Cyclohexanecarbaldehyde")
    s.save("p913-cho.svg")


def eg_cyhex_ethanoic():
    s = S(230, 150, "2-cyclohexyl ethanoic acid")
    c = (48, 68)
    vs = hexagon(s, *c, 26)
    x, y = vs[1]
    p2 = (x + 26, y)  # CH2, numbered 2
    p1 = (p2[0] + 36, y)  # COOH carbon, numbered 1
    s.line(x, y, *p2)
    s.line(*p2, *p1)
    s.text(p2[0], p2[1] - 8, "2", 10)
    s.text(p1[0], p1[1] - 8, "1", 10)
    s.text(p1[0] + 8, p1[1] + 4, "COOH", 12, "start")
    cap(s, "2-cyclohexyl ethanoic acid")
    s.save("p913-ethanoic.svg")


def eg_oxo_ester():
    s = S(250, 168, "Ethyl 2-oxocyclohexane-1-carboxylate")
    c = (78, 78)
    vs = hexagon(s, *c, 28)
    locants(s, vs, c, range(1, 7))
    # =O on C2
    ox, oy = vs[1]
    x2, y2 = ox + 18, oy - 14
    s.line(ox, oy, x2, y2)
    s.line(ox + 3.2, oy + 1.2, x2 + 3.2, y2 + 1.2)
    s.text(x2 + 8, y2 - 2, "O", 12, "start")
    # CO2Et on C1
    s.line(*vs[0], vs[0][0], vs[0][1] - 16)
    s.text(vs[0][0], vs[0][1] - 22, "COOC_{2}H_{5}", 12)
    cap(s, "Ethyl 2-oxocyclohexane-1-carboxylate", size=11)
    s.save("p913-ester.svg")


def q21():
    s = S(150, 90, "2-Methylbuta-1,3-diene")
    b = (48, 48)
    a = (28, 26)
    m = (48, 74)
    d = (82, 46)
    e = (106, 26)
    s.line(*b, *a)
    dbl(s, b, a, (70, 10))
    s.line(*b, *m)
    s.line(*b, *d)
    s.line(*d, *e)
    dbl(s, d, e, (70, 10))
    s.save("p913-q21.svg")


def q22():
    s = S(168, 108, "2-Methylbut-1-ene")
    s.text(16, 24, "CH_{2}", 13, "start")
    s.text(52, 24, "=", 13)
    s.text(68, 24, "C", 13, "start")
    s.line(78, 20, 112, 20)
    s.text(116, 24, "CH_{3}", 13, "start")
    s.line(72, 28, 72, 52)
    s.text(74, 68, "CH_{2}", 13)
    s.line(74, 72, 74, 86)
    s.text(74, 100, "CH_{3}", 13)
    s.save("p913-q22.svg")


def q26():
    s = S(168, 90, "5-Methylhex-1-yne")
    # terminal triple bond, two methylenes, then C with two Me
    a, b = (18, 46), (36, 46)
    s.line(*a, *b)
    s.line(a[0], a[1] - 3.2, b[0], b[1] - 3.2)
    s.line(a[0], a[1] + 3.2, b[0], b[1] + 3.2)
    c = (58, 34)
    d = (80, 50)
    e = (108, 36)
    s.poly([b, c, d, e])
    up = (124, 16)
    dn = (124, 58)
    s.line(*e, *up)
    s.line(*e, *dn)
    s.text(up[0] + 14, up[1] + 4, "Me", 12, "start")
    s.text(dn[0] + 14, dn[1] + 4, "Me", 12, "start")
    s.save("p913-q26.svg")


def cyclohexene(methyls, title, double=(1, 2)):
    """Pointy hexene. double is the edge. methyls: vertex -> 'up' or a heading."""
    s = S(92, 86, title)
    c = (46, 46)
    vs = hexagon(s, *c, 22)
    i, j = double
    dbl(s, vs[i], vs[j], c)
    for idx, how in methyls:
        v = vs[idx]
        if how == "gem":
            chain(s, *v, -120, 1, 12, 0)
            chain(s, *v, -60, 1, 12, 0)
        else:
            chain(s, *v, how, 1, 13, 0)
    return s


def q27():
    # C1 = upper right (vertex 1), C2 = lower right (vertex 2), double bond on the right.
    # top = C6 = vertex 0, bottom = C4? Wait:
    # vertex 0 top = C6 if C1 is vertex 1 and numbering follows the double bond
    # vertex 3 bottom = C4, vertex 4 lower-left = C5, vertex 5 upper-left = C6? 
    # Recalculate: C1 = v1, C2 = v2, C3 = v3 (bottom), C4 = v4 (lower left),
    # C5 = v5 (upper left), C6 = v0 (top).
    specs = [
        ("p913-q27a.svg", "3,6-Dimethylcyclohexene", [(0, -90), (3, 90)]),
        ("p913-q27b.svg", "1,6-Dimethylcyclohexene", [(1, -30), (0, -90)]),
        ("p913-q27c.svg", "6,6-Dimethylcyclohexene", [(0, "gem")]),
        ("p913-q27d.svg", "1,5-Dimethylcyclohexene", [(1, -20), (5, -150)]),
    ]
    for name, title, methyls in specs:
        s = cyclohexene(methyls, title)
        s.save(name)


def q28():
    s = S(120, 100, "Methylcyclohexene")
    c = (70, 42)
    vs = hexagon(s, *c, 24)
    dbl(s, vs[1], vs[2], c)
    # methyl on the lower-left vertex
    chain(s, *vs[4], 150, 1, 14, 0)
    s.text(vs[4][0] - 8, vs[4][1] + 22, "CH_{3}", 12)
    s.save("p913-q28.svg")


# ---------- 9.14 ----------

def q29():
    s = S(210, 130, "tert-Butyl and isopropyl on cyclopentane")
    c = (130, 62)
    vs = verts(*c, 28, 5, -90)
    s.poly(vs, close=True)
    # tert-butyl on upper-left vertex (index 4), isopropyl on lower-left (index 3)
    s.line(*vs[4], vs[4][0] - 22, vs[4][1] - 8)
    s.text(vs[4][0] - 28, vs[4][1] - 12, "(CH_{3})_{3}C", 12, "end")
    s.line(*vs[3], vs[3][0] - 22, vs[3][1] + 10)
    s.text(vs[3][0] - 28, vs[3][1] + 16, "(CH_{3})_{2}CH", 12, "end")
    s.save("p914-q29.svg")


def octagon(subs, title):
    """subs: list of (vertex, heading, nbonds)."""
    s = S(280, 168, title)
    c = (140, 86)
    vs = verts(*c, 28, 8, -90)
    s.poly(vs, close=True)
    for idx, heading, n in subs:
        chain(s, *vs[idx], heading, n, 14, 32 if n > 1 else 0)
    return s


def q30():
    # vertex 0 top, 1 upper-right, 2 right, 3 lower-right,
    # 4 bottom, 5 lower-left, 6 left, 7 upper-left
    drawings = [
        ("p914-q30a.svg", "Option a", [(7, 200, 2), (7, 155, 2), (1, 0, 3)]),
        ("p914-q30b.svg", "Option b", [(6, 180, 3), (0, -90, 2), (2, -25, 2), (2, 25, 1), (3, 55, 1)]),
        ("p914-q30c.svg", "Option c", [(7, 180, 2), (1, -40, 1), (1, 15, 2), (5, 145, 2)]),
        ("p914-q30d.svg", "Option d", [(7, 175, 3), (1, -15, 2), (5, 155, 2)]),
    ]
    for name, title, subs in drawings:
        octagon(subs, title).save(name)


def eg_ethylbutanol():
    s = S(250, 120, "2-Ethylbutan-1-ol")
    y = 36
    xs = [22, 62, 108, 154, 198]
    labels = ["CH_{3}", "CH_{2}", "CH", "CH_{2}", "CH_{3}"]
    for i, (x, lab) in enumerate(zip(xs, labels)):
        s.text(x, y, lab, 13)
        if i:
            s.line(xs[i - 1] + 16, y - 4, x - 16, y - 4)
    s.text(xs[2], y - 16, "2", 10)
    s.line(xs[2], y + 4, xs[2], y + 22)
    s.text(xs[2], y + 38, "CH_{2}OH", 13)
    s.text(xs[2] - 16, y + 28, "1", 10)
    cap(s, "2-Ethyl butan-1-ol")
    s.save("p914-ethylbutanol.svg")


def eg_methylhexanone():
    s = S(270, 130, "5-Methylhexan-3-one")
    y = 32
    xs = [24, 68, 112, 158, 204, 246]
    labels = ["CH_{3}", "CH", "CH_{2}", "C", "CH_{2}", "CH_{3}"]
    nums = ["6", "5", "4", "3", "2", "1"]
    for i, (x, lab, num) in enumerate(zip(xs, labels, nums)):
        s.text(x, y, lab, 13)
        s.text(x, y - 16, num, 10)
        if i:
            s.line(xs[i - 1] + 16, y - 4, x - 16, y - 4)
    # methyl under C5
    s.line(xs[1], y + 4, xs[1], y + 20)
    s.text(xs[1], y + 36, "CH_{3}", 13)
    # carbonyl oxygen
    s.line(xs[3], y + 4, xs[3] + 10, y + 16)
    s.line(xs[3] + 2, y + 2, xs[3] + 14, y + 14)
    s.text(xs[3] + 22, y + 22, "O", 13)
    cap(s, "5-Methyl hexan-3-one")
    s.save("p914-hexanone.svg")


def eg_triol():
    s = S(150, 110, "Propane-1,2,3-triol")
    y = 28
    xs = [28, 74, 120]
    for i, x in enumerate(xs):
        s.text(x, y, "CH_{2}" if i != 1 else "CH", 13)
        if i:
            s.line(xs[i - 1] + 16, y - 4, x - 16, y - 4)
        s.line(x, y + 4, x, y + 20)
        s.text(x, y + 36, "OH", 13)
    cap(s, "Propane-1,2,3-triol")
    s.save("p914-triol.svg")


def eg_dione():
    s = S(200, 100, "Pentane-2,4-dione")
    y = 36
    xs = [20, 58, 100, 142, 180]
    labels = ["CH_{3}", "C", "CH_{2}", "C", "CH_{3}"]
    for i, (x, lab) in enumerate(zip(xs, labels)):
        s.text(x, y, lab, 13)
        if i:
            s.line(xs[i - 1] + 14, y - 4, x - 14, y - 4)
    for x in (xs[1], xs[3]):
        s.line(x, y - 12, x, y - 24)
        s.line(x + 3, y - 12, x + 3, y - 24)
        s.text(x, y - 30, "O", 12)
    cap(s, "Pentane-2,4-dione")
    s.save("p914-dione.svg")


def eg_methylbutanoic():
    s = S(220, 120, "2-Methylbutan-1-oic acid")
    y = 32
    xs = [28, 78, 128, 178]
    labels = ["CH_{3}", "CH_{2}", "CH", "CH_{3}"]
    nums = ["4", "3", "2", ""]
    for i, (x, lab) in enumerate(zip(xs, labels)):
        s.text(x, y, lab, 13)
        if nums[i]:
            s.text(x, y - 16, nums[i], 10)
        if i:
            s.line(xs[i - 1] + 16, y - 4, x - 16, y - 4)
    s.line(xs[2], y + 6, xs[2], y + 24)
    s.text(xs[2] - 14, y + 22, "1", 10)
    s.text(xs[2], y + 40, "COOH", 13)
    cap(s, "2-Methylbutan-1-oic acid")
    s.save("p914-butanoic.svg")


def eg_pentynal():
    s = S(240, 90, "Pent-3-yn-1-al")
    y = 40
    items = [
        (18, "CH_{3}", "5"),
        (62, "C", "4"),
        (108, "C", "3"),
        (154, "CH_{2}", "2"),
        (200, "C", "1"),
    ]
    xs = [it[0] for it in items]
    for i, (x, lab, num) in enumerate(items):
        s.text(x, y, lab, 13)
        s.text(x, y + 16, num, 10)
        if i:
            s.line(xs[i - 1] + 14, y - 4, x - 14, y - 4)
    # triple bond between C4 and C3 (index 1 and 2)
    s.line(xs[1] + 12, y - 8, xs[2] - 12, y - 8)
    s.line(xs[1] + 12, y - 1, xs[2] - 12, y - 1)
    # carbonyl
    s.line(xs[4], y - 14, xs[4], y - 26)
    s.line(xs[4] + 3, y - 14, xs[4] + 3, y - 26)
    s.text(xs[4], y - 32, "O", 12)
    s.text(xs[4] + 22, y, "H", 13, "start")
    cap(s, "Pent-3-yn-1-al")
    s.save("p914-pentynal.svg")


def eg_nitrile():
    s = S(280, 130, "3-Ethyl-5-methylheptanenitrile")
    y = 36
    # horizontal: CH3-CH2-CH-CH2-CH-CH3
    xs = [24, 68, 112, 156, 200, 244]
    labels = ["CH_{3}", "CH_{2}", "CH", "CH_{2}", "CH", "CH_{3}"]
    above = ["", "", "3", "4", "5", ""]
    for i, (x, lab) in enumerate(zip(xs, labels)):
        s.text(x, y, lab, 13)
        if above[i]:
            s.text(x, y - 16, above[i], 10)
        if i:
            s.line(xs[i - 1] + 14, y - 4, x - 14, y - 4)
    # CN-CH2 under C3 (the CH at xs[2])
    s.line(xs[2], y + 6, xs[2], y + 28)
    s.text(xs[2], y + 44, "CH_{2}", 13)
    s.text(xs[2] + 22, y + 44, "2", 10, "start")
    s.line(xs[2] - 16, y + 40, xs[2] - 36, y + 40)
    s.text(xs[2] - 40, y + 44, "CN", 13, "end")
    s.text(xs[2] - 58, y + 30, "1", 10)
    # ethyl under C5
    s.line(xs[4], y + 6, xs[4], y + 28)
    s.text(xs[4], y + 44, "CH_{2}", 13)
    s.text(xs[4] - 20, y + 44, "6", 10, "end")
    s.line(xs[4] + 16, y + 40, xs[4] + 40, y + 40)
    s.text(xs[4] + 56, y + 44, "CH_{3}", 13)
    s.text(xs[4] + 56, y + 28, "7", 10)
    s.save("p914-nitrile.svg")


def eg_trichloro():
    s = S(240, 150, "1,1,1-Trichloro-2,2-diphenylethane")
    # two benzenes on a CH, attached to CCl3
    b1 = benzene(s, 40, 32, 16)
    b2 = benzene(s, 40, 88, 16)
    # both rings and CCl3 meet at one carbon
    mx, my = 96, 60
    s.line(b1[2][0], b1[2][1], mx, my)
    s.line(b2[1][0], b2[1][1], mx, my)
    s.line(mx, my, 132, my)
    s.text(148, my + 4, "CCl_{3}", 13)
    cap(s, "1,1,1-Trichloro-2,2-diphenylethane", size=11)
    s.save("p914-trichloro.svg")


def eg_nitrophenyl():
    s = S(250, 160, "Ethyl 2-methyl-2-(3-nitrophenyl)propanoate")
    vs = benzene(s, 70, 96, 22)
    # numbering: attachment at top (vertex 0) is C1, C2 upper right, C3 lower right has NO2
    s.text(vs[0][0] - 12, vs[0][1] + 4, "1", 9)
    s.text(vs[1][0] + 8, vs[1][1] - 2, "2", 9, "start")
    s.text(vs[2][0] + 6, vs[2][1] + 2, "3", 9, "start")
    s.line(*vs[2], vs[2][0] + 22, vs[2][1] + 14)
    s.text(vs[2][0] + 22, vs[2][1] + 18, "NO_{2}", 12, "start")
    # chain above: the ring's top vertex attaches upward to C
    top = vs[0]
    cx, cy = top[0], top[1] - 28
    s.line(*top, cx, cy)
    # methyls and ester
    s.line(cx, cy, cx - 22, cy - 16)
    s.text(cx - 26, cy - 20, "CH_{3}", 12, "end")
    s.text(cx - 8, cy + 12, "2", 9)
    s.line(cx, cy, cx + 8, cy - 20)
    s.text(cx + 14, cy - 22, "CH_{3}", 12, "start")
    s.line(cx, cy, cx + 28, cy)
    s.text(cx + 36, cy + 4, "C", 13, "start")
    s.line(cx + 42, cy - 12, cx + 42, cy - 22)
    s.line(cx + 45, cy - 12, cx + 45, cy - 22)
    s.text(cx + 42, cy - 28, "O", 12)
    s.line(cx + 48, cy, cx + 78, cy)
    s.text(cx + 82, cy + 4, "OC_{2}H_{5}", 12, "start")
    cap(s, "Ethyl-2-methyl-2-(3-nitrophenyl) propanoate", size=11)
    s.save("p914-nitrophenyl.svg")


# ---------- 9.15 ----------

def fused(s, cx, cy, r=24):
    gap = r * math.sqrt(3)
    left = verts(cx, cy, r, 6, -90)
    right = verts(cx + gap, cy, r, 6, -90)
    s.poly(left, close=True)
    s.poly(right, close=True)
    return left, right, (cx, cy), (cx + gap, cy)


def q32():
    s = S(280, 190, "Fused rings with four functional groups")
    left, right, cl, cr = fused(s, 110, 72, 26)
    # HO2C on the left edge (vertex 5, upper left) 
    s.line(*left[4], left[4][0] - 18, left[4][1] + 6)
    s.text(left[4][0] - 22, left[4][1] + 10, "HO_{2}C", 12, "end")
    # OH on top of the right ring
    s.line(*right[0], right[0][0], right[0][1] - 16)
    s.text(right[0][0], right[0][1] - 20, "OH", 12)
    # CHO on the right
    s.line(*right[1], right[1][0] + 16, right[1][1] - 6)
    s.text(right[1][0] + 20, right[1][1] - 6, "CHO", 12, "start")
    # acetyl below the left ring
    ax, ay = left[3][0] - 6, left[3][1] + 28
    s.line(*left[3], ax, ay)
    s.line(ax, ay, ax + 16, ay + 12)
    s.line(ax + 2.4, ay - 1.6, ax + 18.4, ay + 10.4)
    s.text(ax + 24, ay + 16, "O", 12, "start")
    s.line(ax, ay, ax, ay + 18)
    s.text(ax, ay + 32, "CH_{3}", 12)
    s.save("p915-q32.svg")


def q33():
    s = S(280, 160, "Fused rings with OH, CO2H and CH2NH2")
    left, right, cl, cr = fused(s, 110, 64, 26)
    s.line(*right[0], right[0][0], right[0][1] - 16)
    s.text(right[0][0], right[0][1] - 20, "OH", 12)
    s.line(*left[3], left[3][0] - 16, left[3][1] + 12)
    s.text(left[3][0] - 20, left[3][1] + 16, "HO_{2}C", 12, "end")
    s.line(*right[2], right[2][0] + 16, right[2][1] + 4)
    s.text(right[2][0] + 20, right[2][1] + 8, "CH_{2}NH_{2}", 12, "start")
    s.save("p915-q33.svg")


def eg_hydroxy_ester():
    s = S(400, 120, "Ethyl 3-(3-hydroxypropyl)pent-4-enoate")
    y = 58
    # HO-CH2-CH2-CH2 attached to CH, then the ester chain to the right, vinyl down
    # Draw the main chain of the ester horizontally and the hydroxypropyl to the left, vinyl down.
    # C1 ester on the right, C2, C3 (branch point), C4, C5 vinyl
    # Simpler layout matching the scan: hydroxypropyl on the left, methine, vinyl down, CH2-CO2Et to the right.
    xs = [36, 78, 122, 168]
    labels = ["CH_{2}", "CH_{2}", "CH_{2}", "CH"]
    for i, (x, lab) in enumerate(zip(xs, labels)):
        s.text(x, y, lab, 13)
        if i:
            s.line(xs[i - 1] + 16, y - 4, x - 14, y - 4)
    s.line(xs[0] - 8, y + 8, xs[0] - 8, y + 24)
    s.text(xs[0] - 8, y + 38, "OH", 12)
    # vinyl under the CH
    s.line(xs[3], y + 6, xs[3], y + 24)
    s.text(xs[3], y + 40, "CH", 12)
    s.text(xs[3] - 14, y + 28, "4", 9)
    s.line(xs[3] + 12, y + 36, xs[3] + 36, y + 36)
    s.line(xs[3] + 12, y + 40, xs[3] + 36, y + 40)
    s.text(xs[3] + 48, y + 40, "CH_{2}", 12, "start")
    s.text(xs[3] + 48, y + 26, "5", 9)
    # ester to the right of CH: CH2-C(=O)-O-C2H5
    s.line(xs[3] + 14, y - 4, xs[3] + 40, y - 4)
    s.text(xs[3] + 52, y, "CH_{2}", 12, "start")
    s.text(xs[3] + 40, y - 16, "2", 9)
    s.line(xs[3] + 74, y - 4, xs[3] + 96, y - 4)
    s.text(xs[3] + 104, y, "C", 12, "start")
    s.text(xs[3] + 96, y - 16, "1", 9)
    s.line(xs[3] + 108, y - 14, xs[3] + 108, y - 26)
    s.line(xs[3] + 111, y - 14, xs[3] + 111, y - 26)
    s.text(xs[3] + 108, y - 32, "O", 11)
    s.line(xs[3] + 116, y - 4, xs[3] + 136, y - 4)
    s.text(xs[3] + 140, y, "O", 12, "start")
    s.line(xs[3] + 150, y - 4, xs[3] + 168, y - 4)
    s.text(xs[3] + 172, y, "C_{2}H_{5}", 12, "start")
    s.text(xs[3], y - 16, "3", 9)
    s.save("p915-hydroxyester.svg")


def main():
    eg_propyl_cyclohexanol()
    eg_cyclohexyl_propanol()
    eg_propyl_cyclopropanol()
    eg_cyhex_cn()
    eg_cyhex_cho()
    eg_cyhex_ethanoic()
    eg_oxo_ester()
    q21()
    q22()
    q26()
    q27()
    q28()
    q29()
    q30()
    eg_ethylbutanol()
    eg_methylhexanone()
    eg_triol()
    eg_dione()
    eg_methylbutanoic()
    eg_pentynal()
    eg_nitrile()
    eg_trichloro()
    eg_nitrophenyl()
    q32()
    q33()
    eg_hydroxy_ester()
    print("wrote", len(list(OUT.glob("p91[345]-*.svg"))), "svgs")


if __name__ == "__main__":
    main()
