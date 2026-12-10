#!/usr/bin/env python3
"""Newman, sawhorse, energy and cyclohexane figures for the 5 Nov notes."""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#1e3a8a"
SLATE = "#334155"
AMBER = "#b45309"
TEAL = "#0f766e"
FONT = "Georgia, 'Times New Roman', serif"

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))

def sub_text(text, x, y, anchor, size=15, fill=INK, extra=""):
    """Render CH3 / C2H5 / OH style labels. Digits after a letter become subscripts."""
    parts = []
    buf = ""
    mode = "base"
    for ch in text:
        if ch.isdigit():
            if mode != "sub":
                if buf:
                    parts.append((mode, buf))
                buf = ch
                mode = "sub"
            else:
                buf += ch
        else:
            if mode != "base":
                if buf:
                    parts.append((mode, buf))
                buf = ch
                mode = "base"
            else:
                buf += ch
    if buf:
        parts.append((mode, buf))
    if len(parts) == 1 and parts[0][0] == "base":
        return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
                f'font-size="{size}" fill="{fill}" font-family="{FONT}" {extra}>{esc(text)}</text>')
    chunks = []
    first = True
    for kind, val in parts:
        if kind == "base":
            chunks.append(esc(val))
        else:
            chunks.append(f'<tspan dy="4" font-size="{int(size*0.72)}">{esc(val)}</tspan>'
                          f'<tspan dy="-4" font-size="{size}"> </tspan>')
            # the trailing space tspan resets baseline without adding a visible gap problem;
            # drop the space by using an empty baseline reset
    # rebuild without the space hack
    chunks = []
    for kind, val in parts:
        if kind == "base":
            chunks.append(esc(val))
        else:
            drop = 3.6 if size <= 16 else round(size * 0.26, 1)
            chunks.append(
                f'<tspan dy="{drop}" font-size="{max(10, int(size*0.72))}">{esc(val)}</tspan>'
                f'<tspan dy="-{drop}">&#8203;</tspan>'
            )
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'font-size="{size}" fill="{fill}" font-family="{FONT}" {extra}>{"".join(chunks)}</text>')

def pt(cx, cy, ang_deg, r):
    a = math.radians(ang_deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)

def anchor_for(ang):
    c = math.cos(math.radians(ang))
    if c > 0.35:
        return "start"
    if c < -0.35:
        return "end"
    return "middle"

def label_offset(ang):
    """Extra nudge so the glyph box sits off the bond end."""
    s = math.sin(math.radians(ang))
    c = math.cos(math.radians(ang))
    dx = 2 if c > 0.35 else (-2 if c < -0.35 else 0)
    dy = -8 if s > 0.45 else (10 if s < -0.45 else 4)
    return dx, dy

class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.parts = []

    def add(self, s):
        self.parts.append(s)

    def line(self, x1, y1, x2, y2, stroke=INK, sw=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{d}/>')

    def circle(self, cx, cy, r, fill="#fff", stroke=INK, sw=2):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=15, fill=INK, anchor="middle", extra=""):
        self.add(sub_text(s, x, y, anchor, size, fill, extra))

    def raw_text(self, x, y, s, size=14, fill=SLATE, anchor="middle", weight=""):
        fw = f' font-weight="{weight}"' if weight else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" '
                 f'fill="{fill}" font-family="{FONT}"{fw}>{s}</text>')

    def poly(self, pts, fill="none", stroke=INK, sw=2):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
                 f'stroke-linejoin="round" stroke-linecap="round"/>')

    def polygon(self, pts, fill="#fff", stroke=INK, sw=2):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        self.add(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')

    def save(self, name):
        body = "\n  ".join(self.parts)
        tid = name.replace(".", "")
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" aria-labelledby="{tid}">
  <title id="{tid}">{esc(self.title)}</title>
  <rect width="{self.w}" height="{self.h}" fill="#fff"/>
  {body}
</svg>
'''
        (OUT / name).write_text(svg)

def newman(svg, cx, cy, front, back, stagger=0, r=24, front_len=50, back_len=16,
           front_angles=(90, 210, 330), caption=None, badge=None,
           front_size=15, back_size=14, caption_size=13, caption_dy=44):
    """front/back: three labels. stagger is degrees added to the back set.
    Eclipsed (stagger 0) draws the back substituent aside, and its label sits
    closer to the circle than the front label, so the two never share a spot.
    """
    svg.circle(cx, cy, r)
    back_shift = stagger if stagger else 22
    for i, lab in enumerate(back):
        ang = (front_angles[i] + back_shift) % 360
        x1, y1 = pt(cx, cy, ang, r - 1)
        x2, y2 = pt(cx, cy, ang, r + back_len)
        svg.line(x1, y1, x2, y2, sw=1.7)
        reach = r + back_len + 18 + (8 if len(lab) > 1 else 0)
        lx, ly = pt(cx, cy, ang, reach)
        # slide a back label off the neighbouring front bond
        nearest = min(abs((ang - fa + 180) % 360 - 180) for fa in front_angles)
        if nearest < 36:
            gap = 28 if len(lab) > 1 else 18
            if back_size >= 20:
                gap += 8 + back_size // 2
            px, py = pt(0, 0, ang + 90, gap)
            lx += px
            ly += py
        dx, dy = label_offset(ang)
        svg.text(lx + dx, ly + dy, lab, size=back_size, anchor=anchor_for(ang))
    for i, lab in enumerate(front):
        ang = front_angles[i]
        x2, y2 = pt(cx, cy, ang, front_len)
        svg.line(cx, cy, x2, y2, sw=2.4)
        reach = front_len + 26 + (12 if len(lab) > 2 else 6 if len(lab) > 1 else 0)
        lx, ly = pt(cx, cy, ang, reach)
        dx, dy = label_offset(ang)
        svg.text(lx + dx, ly + dy, lab, size=front_size, anchor=anchor_for(ang))
    if caption:
        svg.raw_text(cx, cy + front_len + caption_dy, caption, size=caption_size, fill=SLATE)

def arrow(svg, x1, y1, x2, y2, label=None, label_size=13):
    svg.line(x1, y1, x2, y2, sw=1.6)
    ang = math.atan2(y1 - y2, x2 - x1)
    for s in (1, -1):
        ax = x2 - 9 * math.cos(ang) + s * 4 * math.sin(ang)
        ay = y2 + 9 * math.sin(ang) + s * 4 * math.cos(ang)
        svg.line(x2, y2, ax, ay, sw=1.6)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 8
        svg.raw_text(mx, my, label, size=label_size, fill=TEAL)

def energy(svg, title, xs, ys, ticks, names, de_text, y_label="P.E.",
           tick_size=12, name_size=12, axis_size=13):
    """xs, ys in data units. ticks: list of (x, label). names: list of (x, y, label) markers optional."""
    L, R, T, B = 78, svg.w - 24, 42, svg.h - 62
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = 0, max(ys) * 1.18
    def X(x):
        return L + (x - xmin) / (xmax - xmin) * (R - L)
    def Y(y):
        return B - (y - ymin) / (ymax - ymin) * (B - T)
    svg.line(L, T - 8, L, B, stroke=SLATE, sw=1.6)
    svg.line(L, B, R + 8, B, stroke=SLATE, sw=1.6)
    # axis arrows
    svg.line(L, T - 8, L - 4, T + 2, stroke=SLATE, sw=1.6)
    svg.line(L, T - 8, L + 4, T + 2, stroke=SLATE, sw=1.6)
    svg.line(R + 8, B, R - 2, B - 4, stroke=SLATE, sw=1.6)
    svg.line(R + 8, B, R - 2, B + 4, stroke=SLATE, sw=1.6)
    svg.raw_text(L - 8, T + 4, y_label, size=axis_size, fill=SLATE, anchor="end")
    pts = [(X(x), Y(y)) for x, y in zip(xs, ys)]
    svg.poly(pts, stroke=INK, sw=2.2)
    for x, y in zip(xs, ys):
        svg.circle(X(x), Y(y), 3.2, fill=INK, stroke=INK, sw=0)
    for x, lab in ticks:
        svg.raw_text(X(x), B + 18, lab, size=tick_size, fill=SLATE)
    if names:
        lift = 14 if name_size <= 12 else int(name_size * 0.95)
        drop = 18 if name_size <= 12 else int(name_size * 1.2)
        for x, y, lab, above in names:
            px = X(x)
            yy = Y(y) - lift if above else Y(y) + drop
            anchor = "middle"
            if px < L + 46:
                anchor = "start"
                if name_size <= 12 or not above:
                    px = L + 8
                    yy = Y(y) + (16 if name_size <= 12 else drop)
                else:
                    px = L + 14
            svg.raw_text(px, yy, lab, size=name_size, fill=AMBER, anchor=anchor)
    svg.raw_text((L + R) / 2, svg.h - 16, "angle of rotation (&#945;)", size=axis_size, fill=SLATE)
    if de_text:
        svg.raw_text(svg.w - 16, 22, de_text, size=axis_size, fill=TEAL, anchor="end")

# ---------- page 1 ----------
s = Svg(720, 250, "Eclipsed Newman projection of ethane")
newman(s, 170, 110, ["H", "H", "H"], ["H", "H", "H"], stagger=0)
s.raw_text(170, 232, "Eclipsed conformation", size=14, fill=SLATE)
newman(s, 520, 110, ["H", "H", "H"], ["H", "H", "H"], stagger=60)
# 60 degree arc between a front bond (down-right, 330°) and the neighbouring back bond (30°)
# draw a small arc near the lower right of the staggered figure
s.add('<path d="M 552,148 A 28,28 0 0,1 544,132" fill="none" stroke="#b45309" stroke-width="1.5"/>')
s.raw_text(572, 132, "60&#176;", size=13, fill=AMBER, anchor="start")
s.raw_text(520, 232, "Staggered conformation", size=14, fill=SLATE)
s.save("p1-ethane-newmans.svg")

# eclipsed sawhorse: the two rear bonds angle outward so their H labels
# stay clear of the C–C bond and of each other
s = Svg(460, 230, "Eclipsed sawhorse of ethane")
s.line(110, 108, 330, 108, sw=2.6)
s.circle(110, 108, 3.4, fill=INK, stroke=INK)
s.circle(330, 108, 3.4, fill=INK, stroke=INK)
def saw_arm(svg, cx, cy, x, y, lab, anchor, lx, ly):
    svg.line(cx, cy, x, y, sw=2)
    svg.text(lx, ly, lab, anchor=anchor)
saw_arm(s, 110, 108, 110, 48, "H", "middle", 110, 36)
saw_arm(s, 110, 108, 48, 168, "H", "end", 36, 184)
saw_arm(s, 110, 108, 168, 162, "H", "middle", 168, 182)
saw_arm(s, 330, 108, 330, 48, "H", "middle", 330, 36)
saw_arm(s, 330, 108, 272, 162, "H", "middle", 272, 182)
saw_arm(s, 330, 108, 400, 168, "H", "start", 412, 184)
s.raw_text(220, 214, "Eclipsed sawhorse", size=14, fill=SLATE)
s.save("p1-ethane-sawhorse.svg")

# ---------- page 2 energy ----------
s = Svg(640, 250, "Potential energy against angle of rotation for ethane")
xs = [0, 60, 120, 180, 240, 300, 360]
ys = [3, 1, 3, 1, 3, 1, 3]
energy(s, "", xs, ys,
       [(v, f"{v}&#176;") for v in xs],
       [(0, 3, "eclipsed", True), (60, 1, "staggered", False),
        (120, 3, "eclipsed", True), (180, 1, "staggered", False)],
       "&#916;E = 12.1 kJ/mol = 2.9 kcal/mol")
s.save("p2-ethane-energy.svg")

# ---------- page 3 propane ----------
s = Svg(760, 280, "Eclipsed and staggered Newman projections of propane")
newman(s, 160, 120, ["CH3", "H", "H"], ["H", "H", "H"], stagger=0, badge="I")
s.raw_text(160, 250, "Eclipsed &#160; &#952; = 0&#176;, &#945; = 0&#176;", size=13, fill=SLATE)
arrow(s, 300, 120, 400, 120, "rotate 60&#176;")
newman(s, 560, 120, ["CH3", "H", "H"], ["H", "H", "H"], stagger=60, badge="II")
s.raw_text(560, 250, "Staggered &#160; &#952; = 60&#176;, &#945; = 60&#176;", size=13, fill=SLATE)
s.save("p3-propane-newmans.svg")

s = Svg(640, 250, "Potential energy against angle of rotation for propane")
energy(s, "", xs, ys,
       [(v, f"{v}&#176;") for v in xs],
       [(0, 3, "eclipsed", True), (60, 1, "staggered", False)],
       "&#916;E = 3.4 kcal/mol = 14.2 kJ/mol")
s.save("p3-propane-energy.svg")

# ---------- page 4 butane, six Newmans ----------
# I 0 eclipsed Me/Me, II 60 gauche, III 120 Me/H eclipsed,
# IV 180 anti, V 240 Me/H eclipsed, VI 300 gauche
butane = [
    (0, "I", ["CH3", "H", "H"], ["CH3", "H", "H"], 0),
    (60, "II", ["CH3", "H", "H"], ["H", "CH3", "H"], 60),
    (120, "III", ["CH3", "H", "H"], ["H", "H", "CH3"], 0),
    (180, "IV", ["CH3", "H", "H"], ["H", "CH3", "H"], 60),
    (240, "V", ["CH3", "H", "H"], ["CH3", "H", "H"], 0),
    (300, "VI", ["CH3", "H", "H"], ["H", "H", "CH3"], 60),
]
# The back-group order depends on which back angle lands where.
# Front angles 90 (up), 210 (down-left), 330 (down-right).
# Back angles = front + stagger_visual.
# For a real dihedral, back methyl sits at 90+dihedral.
# Easier: pass explicit back labels matched to angles 90, 210, 330 PLUS stagger.
# I'll place the back methyl by choosing stagger and permuting labels so the
# methyl is on the intended ray. Verify by angle:
# back label i is drawn at front_angles[i] + (stagger or 14).

def butane_pair(dihedral):
    """Return (stagger_flag, back_labels aligned to front angles 90,210,330).
    Front methyl is at 90°. Back methyl should be at 90+dihedral.
    Drawn back angles are front_angle + shift, shift = dihedral if dihedral else 14.
    """
    shift = dihedral if dihedral % 360 else 14
    back_angs = [(a + shift) % 360 for a in (90, 210, 330)]
    target = (90 + dihedral) % 360
    labels = ["H", "H", "H"]
    # nearest drawn ray to the target
    best = min(range(3), key=lambda i: min((back_angs[i] - target) % 360, (target - back_angs[i]) % 360))
    labels[best] = "CH3"
    return (dihedral if dihedral % 360 else 0), labels

captions = {
    0: "fully eclipsed · synperiplanar",
    60: "gauche · synclinal",
    120: "partially eclipsed · anticlinal",
    180: "anti · antiperiplanar",
    240: "partially eclipsed · anticlinal",
    300: "gauche · synclinal",
}
s = Svg(980, 520, "Six Newman projections of butane, 60 degrees apart")
positions = [(150, 130), (490, 130), (830, 130), (150, 380), (490, 380), (830, 380)]
order = [0, 60, 120, 300, 240, 180]  # sheet order: I II III on top; VI V IV along the bottom
badges = {0: "I", 60: "II", 120: "III", 180: "IV", 240: "V", 300: "VI"}
for (cx, cy), dih in zip(positions, order):
    stag, backs = butane_pair(dih)
    newman(s, cx, cy, ["CH3", "H", "H"], backs, stagger=stag,
           caption=f"{badges[dih]}  {captions[dih]}")
# rotation arrows between the top three, and back along the bottom
arrow(s, 280, 110, 360, 110, "60&#176;")
arrow(s, 620, 110, 700, 110, "60&#176;")
arrow(s, 700, 360, 620, 360, "60&#176;")
arrow(s, 360, 360, 280, 360, "60&#176;")
s.save("p4-butane-newmans.svg")

# ---------- page 5 butane energy ----------
s = Svg(680, 280, "Potential energy of butane against angle of rotation")
bxs = [0, 60, 120, 180, 240, 300, 360]
bys = [5, 2.2, 3.6, 1, 3.6, 2.2, 5]
energy(s, "", bxs, bys,
       list(zip(bxs, ["0&#176;", "60&#176;", "120&#176;", "180&#176;", "240&#176;", "300&#176;", "360&#176;"])),
       [(0, 5, "I", True), (60, 2.2, "II", False), (120, 3.6, "III", True),
        (180, 1, "IV", False), (240, 3.6, "V", True), (300, 2.2, "VI", False)],
       "")
s.raw_text(340, 268, "I eclipsed &#183; II gauche &#183; III eclipsed &#183; IV anti &#183; V eclipsed &#183; VI gauche", size=12, fill=SLATE)
s.save("p5-butane-energy.svg")

# ---------- page 6 exercise Newmans ----------
def lone_pair_mark(svg, cx, cy, ang):
    """Two lobes just outside the atom, along ang."""
    x, y = pt(cx, cy, ang, 18)
    px, py = pt(cx, cy, ang + 90, 7)
    svg.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="11" ry="6" '
            f'transform="rotate({-ang:.1f} {x:.1f} {y:.1f})" fill="#e0f2fe" stroke="{TEAL}" stroke-width="1.3"/>')

def atom_newman(svg, cx, cy, atom, front, back, stagger, lobes=(), front_size=15, back_size=14, atom_size=14):
    newman(svg, cx, cy, front, back, stagger=stagger, front_size=front_size, back_size=back_size)
    svg.circle(cx, cy, 11 if atom_size <= 16 else 15, fill="#fff", stroke="none", sw=0)
    svg.raw_text(cx, cy + 5, atom, size=atom_size, fill=AMBER, weight="700")
    for ang in lobes:
        x, y = pt(cx, cy, ang, 30)
        svg.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="5.5" '
                f'transform="rotate({-ang:.1f} {x:.1f} {y:.1f})" fill="#e0f2fe" stroke="{TEAL}" stroke-width="1.2"/>')

s = Svg(920, 660, "Most stable Newman conformations")
# (i) CH3CH2OCH3 : O in front, front CH3 up, two H; back CH3 down, lone pairs gauche to back methyl
P6 = dict(front_size=22, back_size=21, atom_size=20)
atom_newman(s, 180, 150, "O", ["CH3", "H", "H"], ["H", "CH3", "H"], 60, lobes=(150, 30), **P6)
s.raw_text(180, 292, "(i) CH3–CH2–O–CH3", size=18, fill=SLATE)
atom_newman(s, 620, 150, "N", ["CH3", "H", "H"], ["H", "CH3", "H"], 60, lobes=(20,), **P6)
s.raw_text(620, 292, "(ii) CH3–CH2–NH–CH3", size=18, fill=SLATE)
atom_newman(s, 180, 470, "N", ["CH3", "C2H5", "H"], ["H", "C2H5", "H"], 60, lobes=(15,), **P6)
s.raw_text(180, 620, "(iii) CH3–CH2–N(C2H5)2", size=18, fill=SLATE)
atom_newman(s, 620, 470, "N", ["CH3", "H", "C2H5"], ["CH3", "C2H5", "H"], 60, lobes=(160,), **P6)
s.raw_text(620, 620, "(iv) CH3–CH(CH3)–N(C2H5)2", size=18, fill=SLATE)
s.save("p6-stable-a.svg")

s = Svg(460, 320, "Most stable conformation of CH3CH(CH3)NHC2H5")
atom_newman(s, 230, 150, "N", ["CH3", "H", "H"], ["H", "C2H5", "CH3"], 60, lobes=(150,), **P6)
s.raw_text(230, 292, "(v) CH3–CH(CH3)–NH–C2H5", size=18, fill=SLATE)
s.save("p6-stable-b.svg")

# ---------- page 7 ethylene glycol ----------
# front OH up. Dihedrals 0,60,120,180,240,300
def glycol_back(dih):
    shift = dih if dih % 360 else 14
    back_angs = [(a + shift) % 360 for a in (90, 210, 330)]
    target = (90 + dih) % 360
    labels = ["H", "H", "H"]
    best = min(range(3), key=lambda i: min((back_angs[i] - target) % 360, (target - back_angs[i]) % 360))
    labels[best] = "OH"
    return (dih if dih % 360 else 0), labels

gcap = {
    0: "I · fully eclipsed",
    60: "II · gauche",
    120: "III · partially eclipsed",
    180: "IV · anti",
    240: "V · partially eclipsed",
    300: "VI · gauche",
}
s = Svg(1080, 620, "Newman projections of ethylene glycol")
gpos = [(190, 155), (540, 155), (890, 155), (190, 430), (540, 430), (890, 430)]
order = [0, 60, 120, 300, 240, 180]
for (cx, cy), dih in zip(gpos, order):
    stag, backs = glycol_back(dih)
    newman(s, cx, cy, ["OH", "H", "H"], backs, stagger=stag, caption=gcap[dih],
           front_size=26, back_size=24, caption_size=20, caption_dy=66)
arrow(s, 330, 118, 410, 118, "60&#176;", label_size=16)
arrow(s, 680, 118, 760, 118, "60&#176;", label_size=16)
arrow(s, 760, 400, 680, 400, "60&#176;", label_size=16)
arrow(s, 410, 400, 330, 400, "60&#176;", label_size=16)
s.save("p7-glycol-newmans.svg")

s = Svg(720, 300, "Potential energy of ethylene glycol. The gauche well is the deepest.")
# gauche (60 and 300) lowest because of H-bonding; anti higher; eclipsed highest
gys = [5, 1, 3.2, 2.4, 3.2, 1, 5]
energy(s, "", bxs, gys,
       list(zip(bxs, ["0&#176;", "60&#176;", "120&#176;", "180&#176;", "240&#176;", "300&#176;", "360&#176;"])),
       [(0, 5, "I", True), (60, 1, "II", False), (120, 3.2, "III", True),
        (180, 2.4, "IV", False), (240, 3.2, "V", True), (300, 1, "VI", False)],
       "", tick_size=17, name_size=17, axis_size=17)
s.save("p7-glycol-energy.svg")

# ---------- page 9 chair ----------
s = Svg(900, 340, "Chair conformation of cyclohexane and its staggered Newman projection")
# Each hydrogen is given its own end point, outside the ring.
C = [(110, 175), (185, 118), (305, 118), (380, 175), (305, 228), (185, 228)]
for i in range(6):
    s.line(*C[i], *C[(i + 1) % 6], sw=2.4)
# (bond end, label x, label y, anchor) for axial then equatorial
axial = [
    ((110, 230), 110, 248, "middle"),  # down
    ((185, 70), 185, 58, "middle"),    # up
    ((305, 168), 322, 162, "start"),   # down into the open middle, label to the right of the bond
    ((380, 118), 380, 104, "middle"),  # up
    ((305, 286), 305, 302, "middle"),  # down
    ((185, 178), 168, 170, "end"),     # up into the open middle, label to the left
]
equatorial = [
    ((62, 160), 46, 156, "end"),
    ((150, 78), 136, 66, "end"),
    ((345, 78), 360, 66, "start"),
    ((428, 160), 444, 156, "start"),
    ((345, 268), 360, 282, "start"),
    ((145, 268), 128, 282, "end"),
]
for (end, lx, ly, anc), origin in zip(axial, C):
    s.line(*origin, *end, sw=1.5)
    s.text(lx, ly, "H", size=14, anchor=anc)
for (end, lx, ly, anc), origin in zip(equatorial, C):
    s.line(*origin, *end, sw=1.5)
    s.text(lx, ly, "H", size=14, anchor=anc)
s.raw_text(245, 326, "chair", size=14, fill=SLATE)
arrow(s, 490, 175, 555, 175, None)
newman(s, 720, 160, ["H", "H", "H"], ["H", "H", "H"], stagger=60, r=20, front_len=40, back_len=14,
       caption="Newman · staggered, 60&#176;")
s.save("p9-chair.svg")

# ---------- page 10 boat ----------
s = Svg(860, 300, "Boat conformation of cyclohexane")
boat = {
    "C1": (90, 150), "C2": (180, 108), "C3": (300, 108),
    "C4": (390, 150), "C5": (300, 196), "C6": (180, 196),
}
for a, b in (("C1", "C2"), ("C2", "C3"), ("C3", "C4"), ("C4", "C5"), ("C5", "C6"), ("C6", "C1")):
    s.line(*boat[a], *boat[b], sw=2.4)
# flagpole hydrogens, bowed toward each other, labels outside the bow
s.line(90, 150, 48, 96, sw=1.7, stroke=AMBER)
s.line(390, 150, 432, 96, sw=1.7, stroke=AMBER)
s.text(36, 86, "H", size=14, fill=AMBER, anchor="end")
s.text(444, 86, "H", size=14, fill=AMBER, anchor="start")
s.add('<path d="M 78,100 A 120,26 0 0,1 402,100" fill="none" stroke="#b45309" stroke-width="1.2" stroke-dasharray="3 2"/>')
s.raw_text(240, 36, "flagpole H", size=13, fill=AMBER)
for key, x, y, anc, lx, ly in (
    ("C2", 180, 70, "middle", 180, 58),
    ("C3", 300, 70, "middle", 300, 58),
    ("C5", 300, 236, "middle", 300, 252),
    ("C6", 180, 236, "middle", 180, 252),
    ("C1", 52, 176, "end", 40, 180),
    ("C4", 428, 176, "start", 440, 180),
):
    s.line(*boat[key], x, y, sw=1.4)
    s.text(lx, ly, "H", size=13, anchor=anc)
s.raw_text(240, 284, "boat", size=14, fill=SLATE)
arrow(s, 490, 155, 545, 155, None)
newman(s, 700, 145, ["H", "H", "H"], ["H", "H", "H"], stagger=0, r=22, front_len=48, back_len=16)
s.raw_text(690, 284, "eclipsed Newman", size=13, fill=SLATE)
s.save("p10-boat.svg")

# ---------- page 11 twist boat and half chair ----------
s = Svg(720, 250, "Twist-boat conformation of cyclohexane")
# a twisted boat: bow carbons offset
tb = [(80, 150), (170, 90), (300, 120), (390, 70), (330, 180), (180, 190)]
tb_bonds = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)]
for i, j in tb_bonds:
    s.line(*tb[i], *tb[j], sw=2.4)
s.line(*tb[0], 40, 110, sw=1.5, stroke=AMBER)
s.line(*tb[3], 440, 40, sw=1.5, stroke=AMBER)
s.text(28, 104, "H", size=14, fill=AMBER, anchor="end")
s.text(454, 36, "H", size=14, fill=AMBER, anchor="start")
s.raw_text(230, 230, "twist boat", size=14, fill=SLATE)
s.save("p11-twist.svg")

s = Svg(520, 220, "Half-chair conformation of cyclohexane")
hc = [(60, 150), (140, 70), (250, 120), (340, 90), (400, 150), (250, 180)]
for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)):
    s.line(*hc[i], *hc[j], sw=2.4)
# the flattened end
s.line(hc[2][0], hc[2][1], hc[4][0], hc[4][1], sw=1.2, dash="4 3")
s.raw_text(250, 208, "half chair", size=14, fill=SLATE)
s.save("p11-halfchair.svg")

print("wrote", len(list(OUT.glob('p*.svg'))), "svgs")
