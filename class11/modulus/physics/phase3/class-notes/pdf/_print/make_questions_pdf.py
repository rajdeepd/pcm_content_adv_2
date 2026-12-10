#!/usr/bin/env python3
"""Questions-only PDF from the Phase 3 physics class notes.

Covers centre of mass, collisions, torque, moment of inertia, and rotational
mechanics. Stems and the figure that belongs to the stem. No solutions, no
site chrome, and no running page header.
"""
from __future__ import annotations

import html
import re
import subprocess
from pathlib import Path


def repo_root(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "_config.yml").exists():
            return p
    raise SystemExit("could not find repo root")


ROOT = repo_root(Path(__file__).resolve())
OUT_DIR = Path(__file__).resolve().parent
OUT_HTML = OUT_DIR / "questions.html"
OUT_PDF = OUT_DIR.parent / "com-mi-torque-collision-rotation-questions.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

OCT = ROOT / "class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images"
NOV = ROOT / "class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images"
FOLDERS = {"oct": OCT, "nov": NOV, "q": OUT_DIR / "figures"}


def fig(folder: str, name: str) -> Path:
    path = FOLDERS[folder] / name
    if path.exists():
        return path
    alt = path.with_suffix(".png" if path.suffix == ".svg" else ".svg")
    if alt.exists():
        return alt
    raise SystemExit(f"missing figure: {path}")


# (paragraphs, optional parts, optional options, figures)
# figures: (folder, filename, alt, max-width percent)
Q = [
    (
        "Centre of mass",
        [
            (
                ["Find the centre of mass of a thin hemispherical shell of radius $R$, measured from the centre of the base along the axis of symmetry."],
                [],
                [],
                [("q", "shell-question.svg", "Thin hemispherical shell of radius R, centre of the base at O", 42)],
            ),
            (
                ["Find the centre of mass of a uniform solid hemisphere of radius $R$, measured from the centre of the base along the axis."],
                [],
                [],
                [],
            ),
            (
                ["A thin hollow cone has height $H$ and base radius $R$. Find $y_{\\mathrm{cm}}$ from the apex along the axis. The shell has uniform areal density."],
                [],
                [],
                [("oct", "p02_fig01_hollow_cone.svg", "Hollow cone of height H and base radius R", 48)],
            ),
            (
                ["A uniform solid cone has height $H$ and base radius $R$. Find $y_{\\mathrm{cm}}$ from the apex along the axis."],
                [],
                [],
                [("oct", "p03_fig01_solid_cone.svg", "Solid cone with a disc slice", 46)],
            ),
            (
                ["A uniform square of side $a$ is joined to a disc of diameter $a$ as shown. The areal density $\\sigma$ is the same for both. The origin is at the join. Find $x_{\\mathrm{cm}}$."],
                [],
                [],
                [("oct", "p04_fig02_square_disc.svg", "Square of side a joined to a disc of diameter a", 52)],
            ),
            (
                ["Four slabs, each of length $\\ell$, are stacked with successive left-edge overhangs $\\ell/10$. Masses from bottom to top are $2m$, $2m$, $2m$, $m$. The origin is at the left of the bottom slab. Find $x_{\\mathrm{cm}}$."],
                [],
                [],
                [("oct", "p05_fig01_stack.svg", "Four slabs stacked with successive overhangs of l over 10", 56)],
            ),
            (
                ["A semicircular plate of outer radius $R_2$ has a concentric semicircular hole of radius $R_1$. The areal density $\\sigma$ is uniform. The centre of mass of a uniform semicircular disc of radius $R$ is $4R/(3\\pi)$ from the centre. Find $y_{\\mathrm{cm}}$."],
                [],
                [],
                [("oct", "p06_fig01_annulus.svg", "Semicircular plate with a concentric hole", 50)],
            ),
            (
                ["A monkey of mass $m$ hangs from a rope of length $\\ell$ attached to a balloon of mass $M$. The system is initially at rest. The monkey starts climbing. How far must it climb so that it reaches the balloon?"],
                [],
                [],
                [("oct", "p07_fig01_balloon.svg", "Balloon of mass M, rope of length l, monkey of mass m", 36)],
            ),
            (
                ["A neutron at rest decays, $\\mathrm{n} \\rightarrow e + \\mathrm{p} + \\nu$. Given $p_e = 1.4 \\times 10^{-26}\\,\\mathrm{kg\\,m/s}$ and $p_\\nu = 6.4 \\times 10^{-27}\\,\\mathrm{kg\\,m/s}$. The electron and the neutrino leave at right angles. Find the recoil speed $v_p$ of the proton."],
                [],
                [],
                [("oct", "p08_fig02_decay_2d.svg", "Neutron decay with the electron and neutrino at right angles", 58)],
            ),
            (
                ["A person of mass $M$ stands on a building of height $H$ and throws a suitcase of mass $m$ horizontally. A pool begins a horizontal distance $d$ from the base. Heights on the figure include $h$. Find the minimum throw speed so that the person lands in the pool."],
                [],
                [],
                [("oct", "p09_fig01_building.svg", "Person on a building throws a suitcase toward a pool", 48)],
            ),
        ],
    ),
    (
        "Collisions",
        [
            (
                ["A ball of mass $m$ is projected from a height $h$ with speed $u$ onto a floor of coefficient of restitution $e$. It reaches the ground with speed $v$ and just returns to height $h$. Treat the ground as a massive object. Find $u$."],
                [],
                [],
                [("oct", "p15_fig01_bounce.svg", "Ball falling from height h onto a floor", 32)],
            ),
            (
                ["Two masses $m$ and $M$ approach each other, each with speed $v_0$, and collide elastically as shown. After the collision, $M$ leaves at $45^\\circ$ with speed $V$, and $m$ goes at speed $v_0/2$. Find $M/m$."],
                [],
                [],
                [("oct", "p16_fig02_elastic.svg", "Elastic collision of m and M", 62)],
            ),
            (
                ["A particle follows the bounce path shown. The horizontal span is $L$ and the maximum height is $h$, with a $30^\\circ$ marking at the top. Find the relation marked on the figure."],
                [],
                [],
                [("oct", "p17_fig01_traj.svg", "Bounce path of range L and height h, 30 degrees at the top", 68)],
            ),
            (
                ["A ball bounces inside a rectangular room as shown: $30^\\circ$ at the ceiling, then $60^\\circ$ at the floor. Components on the sketch include $v/2$, $v/10$, and $v\\sin 60^\\circ$. Find the horizontal reach and the rebound height $h'$."],
                [],
                [],
                [("oct", "p17_fig02_room.svg", "Rectangular room bounce with 30 and 60 degree angles", 64)],
            ),
            (
                ["A particle with momentum $\\vec{p}$ undergoes a collision. After the collision the scattered momentum is $\\vec{p}_1$ at angle $\\theta$ to $\\vec{p}$, and the recoil is $\\vec{p}_2$. Given $\\lvert\\vec{p}_2\\rvert = 2p/\\sqrt{3}$ and $p_1^2 = p^2/3$, find $\\theta$."],
                [],
                [],
                [("oct", "p32_fig01_momenta.svg", "Incoming momentum p, scattered p1, recoil p2", 48)],
            ),
            (
                ["Elastic collision. $m_1 = 2m$ hits $m_2 = m$ at rest. Working in the ground frame, find the maximum scattering angle $\\theta_{\\max}$ of $m_1$."],
                [],
                [],
                [("oct", "p33_fig01_elastic.svg", "m1 equals 2m hits m2 equals m at rest", 54)],
            ),
            (
                ["A $1\\,\\mathrm{kg}$ block moving at $10\\,\\mathrm{m\\,s^{-1}}$ strikes a $4\\,\\mathrm{kg}$ wedge of angle $37^\\circ$. After the impact the wedge moves to the right at $2\\,\\mathrm{m\\,s^{-1}}$. Find $e$."],
                [],
                [],
                [("nov", "p01_fig03.svg", "1 kg block at 10 m/s striking a 4 kg wedge of angle 37 degrees", 42)],
            ),
            (
                ["A ball of mass $m = 1\\,\\mathrm{kg}$ falls with $u = 2\\,\\mathrm{m/s}$ onto a wedge of mass $M = 2\\,\\mathrm{kg}$ and angle $30^\\circ$, with $e = 1/2$. The wedge is initially at rest. Find the velocities of the wedge and of the ball after the collision."],
                [],
                [],
                [("oct", "p42_fig01_wedge_ball.svg", "1 kg ball falling at 2 m/s onto a 2 kg wedge", 52)],
            ),
        ],
    ),
    (
        "Torque",
        [
            (
                ["A rod of mass $m$ leans against a smooth wall, so there is no friction at the wall. The floor is rough, with coefficient $\\mu$. The rod is at rest, and the friction satisfies $f < \\mu N$. The friction along the rod is"],
                [],
                [
                    "$\\mu mg$",
                    "$\\mu mg\\sin\\theta$",
                    "$\\dfrac{mg}{2}\\cot\\theta$",
                    "$mg\\tan\\theta$",
                ],
                [("oct", "p36_fig01_leaning_rod.svg", "Rod of mass m leaning at angle theta on a rough floor", 40)],
            ),
            (
                ["The rod is at rest. Find the friction and the tension acting on the rod."],
                [],
                [],
                [("oct", "p39_fig01_rod_rope.svg", "Horizontal rod hinged at a rough wall and held by a rope", 58)],
            ),
            (
                ["Masses $12\\,\\mathrm{kg}$, $m$ and $3\\,\\mathrm{kg}$ sit on a massless plank. Find $m$ so that the plank is in equilibrium."],
                [],
                [],
                [("oct", "p40_fig01_plank.svg", "Massless plank with 12 kg, m and 3 kg", 70)],
            ),
            (
                ["A rod of mass $m$ hangs from two strings. Find $T_1/T_2$."],
                [],
                [],
                [("oct", "p40_fig02_two_tensions.svg", "Rod of mass m hung from T1 at L/4 and T2 at the right end", 60)],
            ),
            (
                ["A wheel has mass $M$ and radius $R$. Find the minimum force applied at the axis so that the wheel overcomes an obstacle of height $h$."],
                [],
                [],
                [("oct", "p41_fig01_wheel_obstacle.svg", "Wheel of radius R meeting an obstacle of height h", 52)],
            ),
            (
                ["The door of an almirah is $6\\,\\mathrm{ft}$ tall and $1.5\\,\\mathrm{ft}$ wide. It has two hinges, each $1\\,\\mathrm{ft}$ from the edge. The magnitudes of the hinge forces are equal. The door has mass $m = 8\\,\\mathrm{kg}$. Find the hinge force."],
                [],
                [],
                [("oct", "p43_fig01_door.svg", "Door 6 ft by 1.5 ft with two hinges", 40)],
            ),
            (
                ["Find the torque produced by the normal force about the centre. Given $mg$, $a$ and $\\theta$."],
                [],
                [],
                [("oct", "p45_fig02_block_incline.svg", "Block of side a and mass m on an incline of angle theta", 48)],
            ),
            (
                ["A uniform rod of mass $m$ hangs horizontally from two vertical strings at its ends $A$ and $B$."],
                [
                    "Tension in each string, before either is cut.",
                    "At the instant string $B$ is cut, find the acceleration of the rod and the tension in string $A$.",
                ],
                [],
                [
                    ("nov", "p12_fig01_strings.svg", "Uniform rod hanging from vertical strings at A and B", 62),
                    ("nov", "p12_fig02_cut.svg", "Rod just after string B is cut", 52),
                ],
            ),
        ],
    ),
    (
        "Moment of inertia",
        [
            (
                ["The plate is the region between $y = x^2$ and $y = -x^2$, from $x = 0$ to $x = a$, with areal density $\\rho$. Find $I$ about the $x$-axis."],
                [],
                [],
                [("nov", "p03_fig05.svg", "Parabolic plate between y = x squared and y = minus x squared", 58)],
            ),
            (
                ["A uniform solid hemisphere has mass $M$ and radius $R$. Its centre of mass is $3R/8$ from the centre of the base, and the moment of inertia about a diameter of the base is $\\dfrac{2}{5}MR^2$. Find the moment of inertia about a parallel axis through the centre of mass."],
                [],
                [],
                [("nov", "p05_fig01.svg", "Solid hemisphere of radius R with the centre of mass marked", 48)],
            ),
            (
                ["Each piece has mass $m$. The axis is perpendicular to the drawing, through the marked centre. Find $I$ for each body."],
                [
                    "A rod, a plate and a ring, with $\\ell = 2R$.",
                    "Two rods of length $\\ell$ stand at $60^\\circ$ to a horizontal rod. The horizontal rod lies on the axis.",
                    "A disc of radius $R$ has a circular hole of radius $r = R/2$. The rim of the hole passes through the centre of the disc.",
                ],
                [],
                [
                    ("oct", "p51_fig01_combined.svg", "Rod, plate and ring", 40),
                    ("oct", "p51_fig02_rods60.svg", "Two rods at 60 degrees to a horizontal rod", 46),
                    ("oct", "p51_fig03_hole.svg", "Disc of radius R with a hole of radius R/2", 40),
                ],
            ),
            (
                ["A thin rod has mass $M$ and length $\\ell$. The axis is through end $A$, perpendicular to the rod. The centre of mass is the midpoint. Find $I$ about $A$."],
                [],
                [],
                [("oct", "p52_fig02_rod.svg", "Thin rod with the axis at end A", 58)],
            ),
            (
                ["A uniform isosceles triangular plate has mass $M$ and height $H$. Find the moment of inertia about the base."],
                [],
                [],
                [("oct", "p55_fig01_triangle.svg", "Isosceles triangular plate of height H", 46)],
            ),
            (
                ["A solid cone has mass $M$, base radius $R$ and height $H$. Find the moment of inertia about its axis."],
                [],
                [],
                [("oct", "p56_fig01_cone.svg", "Solid cone of base radius R", 34)],
            ),
        ],
    ),
    (
        "Rotational mechanics",
        [
            (
                ["Two marbles, one hollow and one solid, have the same mass and the same radius and slide down the incline. Which marble reaches the ground faster?"],
                [],
                [],
                [("oct", "p34_fig01_incline_marbles.svg", "Incline with a solid marble and a hollow shell", 56)],
            ),
            (
                ["In helicopter motion, why is the rotor at the tail?"],
                [],
                [],
                [],
            ),
            (
                ["A uniform rod $AB$ of mass $m$ and length $\\ell$ is held horizontal and hinged at $A$. At the instant it is released, find"],
                [
                    "the acceleration of the centre of the rod,",
                    "the acceleration of end $B$,",
                    "the hinge force.",
                ],
                [],
                [("nov", "p10_fig01.png", "Horizontal rod AB hinged at A", 42)],
            ),
            (
                ["A chord passes over a solid cylinder with $R = 20\\,\\mathrm{cm}$ and $I = 6\\,\\mathrm{kg\\,m^2}$. A block of mass $4\\,\\mathrm{kg}$ hangs from the chord. Find $\\alpha$ of the cylinder."],
                [],
                [],
                [("nov", "p13_fig01.png", "Solid cylinder with a chord and a hanging block", 62)],
            ),
            (
                ["A pulley of mass $m$ and radius $R$ carries masses $m_1$ and $m_2$, with $m_2 > m_1$. Find"],
                [
                    "$\\alpha$ of the pulley,",
                    "the ratio $T_1/T_2$.",
                ],
                [],
                [("nov", "p14_fig01.png", "Pulley with masses m1 and m2", 40)],
            ),
            (
                ["A rod of mass $m$ and length $\\ell$ lies on a smooth horizontal floor. End $A$ is fixed. A force $F$ at $B$ is perpendicular to the rod. Find"],
                [
                    "the work done by $F$ as a function of time,",
                    "the instantaneous power of $F$ as a function of time.",
                ],
                [],
                [("nov", "p20_fig01.png", "Rod pivoted at A with force F at the free end B", 42)],
            ),
            (
                ["The rod stands upright and falls, rotating about its lower end, until it lies on the floor. Find the work done by"],
                [
                    "gravity,",
                    "the normal force,",
                    "friction.",
                ],
                [],
                [("nov", "p21_fig01.png", "Upright rod falling about its lower end", 36)],
            ),
            (
                ["The same rod falls from the vertical onto the floor, rotating about its lower end. Find $\\omega$ when the rod reaches the floor."],
                [],
                [],
                [],
            ),
            (
                ["A triangular frame is held with $AB$ horizontal and then released so that it rotates about the axis $AB$. Each labelled mass is $3m$. Given $I = m\\ell^2/2$ about $AB$, find $\\omega$ at the lowest position. The height is the centroid height of the equilateral triangle."],
                [],
                [],
                [("nov", "p22_fig02.png", "Triangular frame rotating about the horizontal axis AB", 52)],
            ),
            (
                ["A rod of mass $m$ and length $\\ell$ is rotated about end $A$. Find the least $\\omega$ at the bottom so that the rod completes a vertical circle."],
                [],
                [],
                [("nov", "p24_fig01.png", "Rod hanging from pivot A, swung in a vertical circle", 36)],
            ),
            (
                ["A rod of length $\\ell = 4a$ is released from the horizontal, resting on an edge. The moment about the edge is $I = \\dfrac{7}{3}ma^2$. Find"],
                [
                    "$\\omega$ as a function of $\\theta$,",
                    "the angle at which the rod starts to slip.",
                ],
                [],
                [("nov", "p28_fig01.png", "Rod of length 4a resting on a table edge", 58)],
            ),
            (
                ["Three particles move in the $xy$-plane. Find the total angular momentum about the fixed origin $O$. Take $\\hat{k}$ out of the page."],
                [
                    "Particle 1 has mass $m$, is a distance $4d$ to the left of $O$, and moves downward at $3v$.",
                    "Particle 2 has mass $2m$ and speed $v$. Its line of motion passes through $O$.",
                    "Particle 3 has mass $3m$, is a distance $2d$ above $O$, and moves to the right at $2v$.",
                ],
                [],
                [("nov", "p37-particles.svg", "Three particles moving about the origin O", 70)],
            ),
            (
                ["Masses $m_1$ and $m_2$ are joined by a massless rod of length $\\ell$ and rotate about their centre of mass with angular velocity $\\vec{\\omega}$ along the $y$-axis. Show that $\\vec{L} = \\mu\\ell^2\\vec{\\omega}$, where $\\mu = m_1 m_2/(m_1+m_2)$."],
                [],
                [],
                [("nov", "p37-dumbbell.svg", "Two masses on a rod, rotating about the centre of mass", 62)],
            ),
            (
                ["Two equal masses $m = 0.5\\,\\mathrm{kg}$ are at the ends of a massless rod of length $\\ell = 0.5\\,\\mathrm{m}$. The rod rotates about its centre of mass at $\\omega_i = 10\\,\\mathrm{rad/s}$. A tangential force $F = 5\\,\\mathrm{N}$ acts at end $B$ for $\\Delta t = 0.1\\,\\mathrm{s}$, perpendicular to the rod and in the sense of the initial rotation. Find $\\omega_f$."],
                [],
                [],
                [("nov", "p39-rod-force.svg", "Massless rod with equal masses and a tangential force at B", 62)],
            ),
            (
                ["A block of mass $m$ slides over a cylinder of mass $m$ and radius $R$. It arrives at speed $u$ and leaves at speed $v$, with $u$ greater than $v$. Friction spins the cylinder up to angular speed $\\omega$. The axis of the cylinder is fixed, the supports exert no torque about that axis, and the block stays in contact. The cylinder is solid. Find $\\omega$."],
                [],
                [],
                [("nov", "p40-cylinder.svg", "Block sliding over a cylinder whose axis is fixed", 64)],
            ),
            (
                ["A uniform disc of mass $M$ and radius $R$ rotates at $\\omega_0$ about a frictionless vertical axis. A boy of mass $m$ stands on the rim and rotates with the disc. He walks slowly in to the centre and stops relative to the platform. Find $\\omega_f$."],
                [],
                [],
                [("nov", "p41-platform.svg", "Boy on the rim of a rotating disc, walking toward the centre", 52)],
            ),
            (
                ["Two coaxial discs, moments of inertia $I_1$ and $I_2$, spin in opposite senses and then come into contact. Take the spin of disc 2 as positive, $\\omega_2$, and the spin of disc 1 as negative, $-\\omega_1$. Friction acts until they share one angular velocity $\\omega$. Find $\\omega$."],
                [],
                [],
                [("nov", "p42-disks.svg", "Two coaxial discs spinning in opposite senses", 62)],
            ),
            (
                ["The platform is a uniform disc of mass $M$ and radius $R$, with $I = MR^2/2$, and a boy of mass $m$ on the rim. Everything starts at rest. The boy runs clockwise. Counterclockwise is positive. Find the platform's angular velocity $\\omega$ when the speed named in the question is $v$,"],
                [
                    "measured relative to the Earth, and",
                    "measured relative to the platform.",
                ],
                [],
                [("nov", "p43-running.svg", "Boy running clockwise on the rim of a disc", 52)],
            ),
            (
                ["A uniform rod of mass $m$ and length $\\ell$ hangs vertically from a fixed hinge $A$. A particle of mass $m$ and speed $u$ hits the free end $B$ horizontally. The collision is elastic ($e = 1$). Find the particle's velocity $v$ just after impact, the rod's angular speed $\\omega$, and the hinge reaction."],
                [],
                [],
                [("nov", "p44-hinged-rod.svg", "Particle striking the lower end of a rod hinged at the top", 40)],
            ),
            (
                ["Two $1\\,\\mathrm{kg}$ masses are on a light rod. $F = 5\\,\\mathrm{N}$ acts perpendicular to the rod at one mass. Find $\\alpha$."],
                [
                    "Each mass is $0.5\\,\\mathrm{m}$ from the midpoint.",
                    "Each mass is now $1\\,\\mathrm{m}$ from the midpoint. The force is the same.",
                ],
                [],
                [
                    ("oct", "p46_fig01_dumbbells.svg", "Two 1 kg masses, each 0.5 m from the midpoint", 70),
                    ("oct", "p46_fig02_dumbbells_wide.svg", "Two 1 kg masses, each 1 m from the midpoint", 70),
                ],
            ),
            (
                ["$F = 10\\,\\mathrm{N}$, $m = 1\\,\\mathrm{kg}$, $\\ell = 1\\,\\mathrm{m}$. The rod is hinged at $A$ and the force acts at the free end $B$. Find"],
                [
                    "$\\alpha$ at any time,",
                    "$\\lvert a_t\\rvert$ of the centre of mass at $t = 1\\,\\mathrm{s}$,",
                    "$\\lvert a_t\\rvert$ of point $B$ at $t = 1\\,\\mathrm{s}$,",
                    "$\\lvert a_{\\mathrm{net}}\\rvert$ of the centre of mass at $t = 1\\,\\mathrm{s}$,",
                    "$\\lvert v_{\\mathrm{cm}}\\rvert$ at $t = 1\\,\\mathrm{s}$,",
                    "the centripetal force at $t = 1\\,\\mathrm{s}$.",
                ],
                [],
                [("oct", "p59_fig01_rod.svg", "Rod hinged at A with F = 10 N at the free end B", 36)],
            ),
            (
                ["An L-shaped body, as drawn. $F = 1\\,\\mathrm{N}$, $m = 1\\,\\mathrm{kg}$, $\\ell = 1\\,\\mathrm{m}$. Find"],
                [
                    "$\\lvert\\alpha\\rvert$ at any time,",
                    "$\\lvert a_t\\rvert$ at point $C$,",
                    "$\\lvert v_{\\mathrm{cm}}\\rvert$ at $t = 1\\,\\mathrm{s}$.",
                ],
                [],
                [("oct", "p60_fig01_lshape.svg", "L-shaped pair of rods hinged at B", 52)],
            ),
        ],
    ),
]


PRINT_CSS = r"""
@page { size: A4; margin: 12mm 14mm 14mm; }
html, body { margin: 0; padding: 0; background: #fff; color: #161616; }
body {
  font: 11.5pt/1.45 "Iowan Old Style", Palatino, Georgia, serif;
}
h2 {
  font: 600 11pt/1.2 -apple-system, "Segoe UI", sans-serif;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin: 0 0 4mm;
  padding-top: 1mm;
  break-after: avoid;
  page-break-after: avoid;
}
section { margin: 0 0 2mm; }
section + section h2 { margin-top: 6mm; }
.q { margin: 0 0 6mm; }
.q p { margin: 0 0 1.4mm; }
.num { font-weight: 700; }
ol.parts, ol.opts { margin: 1mm 0 0 1.25em; padding: 0; }
ol.opts { list-style: none; margin-left: 1.6em; }
ol.parts li, ol.opts li { margin: 0.4mm 0; }
figure { margin: 2mm auto 1mm; text-align: center; }
img {
  display: inline-block;
  height: auto;
  max-height: 52mm;
}
"""

FIT_JS = r"""
<script>
window.MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']],
    displayMath: [['$$', '$$'], ['\\[', '\\]']],
    processEscapes: true
  },
  options: { skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code'] }
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js" id="MathJax-script" async></script>
<script>
(function () {
  function fit() {
    var math = document.querySelectorAll("mjx-container").length;
    var errors = document.querySelectorAll("mjx-merror").length;
    var qs = document.querySelectorAll(".q").length;
    var broken = Array.prototype.filter.call(document.images, function (img) {
      return img.complete && img.naturalWidth === 0;
    }).length;
    var report = document.getElementById("scale-report");
    if (report) report.textContent = ["math " + math, "errors " + errors, "questions " + qs, "broken " + broken].join("\n");
    document.documentElement.dataset.fitted = "1";
  }
  function go() {
    var pending = Array.prototype.filter.call(document.images, function (img) { return !img.complete; });
    function afterImages() {
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
      else fit();
    }
    if (!pending.length) { afterImages(); return; }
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
    if (s) s.addEventListener("load", function () {
      if (window.MathJax && MathJax.startup && MathJax.startup.promise) MathJax.startup.promise.then(go);
      else setTimeout(go, 400);
    });
    else setTimeout(whenMath, 100);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", whenMath);
  else whenMath();
})();
</script>
"""


def render_body() -> str:
    chunks = []
    n = 0
    for title, items in Q:
        blocks = [f"<section>\n<h2>{html.escape(title)}</h2>"]
        for paras, parts, options, figures in items:
            n += 1
            bits = [f'<article class="q" id="q{n}">']
            for i, para in enumerate(paras):
                if i == 0:
                    bits.append(f'<p><span class="num">{n}.</span> {para}</p>')
                else:
                    bits.append(f"<p>{para}</p>")
            if parts:
                bits.append("<ol class=\"parts\">" + "".join(f"<li>{p}</li>" for p in parts) + "</ol>")
            if options:
                labels = "ABCD"
                items_html = "".join(
                    f"<li>{labels[i]}. {opt}</li>" for i, opt in enumerate(options)
                )
                bits.append(f"<ol class=\"opts\">" + items_html + "</ol>")
            for folder, name, alt, width in figures:
                src = fig(folder, name).resolve().as_uri()
                bits.append(
                    f'<figure><img src="{src}" alt="{html.escape(alt)}" style="max-width:{width}%;"></figure>'
                )
            bits.append("</article>")
            blocks.append("\n".join(bits))
        blocks.append("</section>")
        chunks.append("\n".join(blocks))
    return "\n".join(chunks), n


def build_html() -> tuple[Path, int]:
    body, count = render_body()
    doc = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Questions</title>\n"
        f"<style>{PRINT_CSS}</style>\n"
        "</head>\n<body>\n"
        f"{body}\n"
        '<pre id="scale-report" hidden></pre>\n'
        f"{FIT_JS}"
        "</body>\n</html>\n"
    )
    OUT_HTML.write_text(doc)
    return OUT_HTML, count


def chrome(html_path: Path, pdf_path: Path | None) -> str:
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=60000",
        "--run-all-compositor-stages-before-draw",
        "--allow-file-access-from-files",
    ]
    if pdf_path is not None:
        if pdf_path.exists():
            pdf_path.unlink()
        cmd.append(f"--print-to-pdf={pdf_path}")
    else:
        cmd.append("--dump-dom")
    cmd.append(html_path.resolve().as_uri())
    result = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return result.stdout


def read_report(html_path: Path) -> dict[str, int]:
    dom = chrome(html_path, None)
    match = re.search(r'<pre id="scale-report"[^>]*>(.*?)</pre>', dom, re.S)
    if not match or not match.group(1).strip():
        raise SystemExit("scale report missing — MathJax did not finish")
    out = {}
    for line in match.group(1).strip().splitlines():
        label, value = line.split()
        out[label] = int(value)
    if out.get("math", 0) < 1:
        raise SystemExit("MathJax did not render")
    if out.get("errors"):
        raise SystemExit(f"MathJax errors: {out['errors']}")
    if out.get("broken"):
        raise SystemExit(f"broken images: {out['broken']}")
    return out


def main() -> None:
    html_path, count = build_html()
    report = read_report(html_path)
    print(f"questions {count}")
    print(" ".join(f"{k}={v}" for k, v in report.items()))
    chrome(html_path, OUT_PDF)
    if not OUT_PDF.exists() or OUT_PDF.stat().st_size < 20000:
        raise SystemExit(f"PDF not written: {OUT_PDF}")
    print(f"PDF {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
