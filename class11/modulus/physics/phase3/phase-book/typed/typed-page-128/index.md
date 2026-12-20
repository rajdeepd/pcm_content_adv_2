---
layout: default
title: "Typed 11.6"
book_page: "11.6"
scan: 128
parent: Typed pages
grand_parent: Phase Book
description: "Intext Exercise 1, questions 3–10 with worked solutions; Archimedes’ principle"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=128 book_page="11.6" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet fm-page-116">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols fm-exercises">
<div class="fm-col" markdown="1">

**3.** A vessel containing water is moving with a constant speed towards right along a straight horizontal path. Which of the following diagrams represents the surface of liquid?

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-6-q3-surfaces.svg" alt="Options (i) horizontal surface, (ii) downward slope to the right, (iii) upward slope to the right, (iv) curved surface; each vessel moves right.">

(a) (i)　　(b) (ii)　　(c) (iii)　　(d) (iv)

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 3</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (a), diagram (i).**

Constant speed along a straight horizontal path means zero acceleration. In the vessel’s inertial frame the liquid is in hydrostatic equilibrium, with no horizontal pressure gradient. Its free surface is horizontal, perpendicular to gravity. A tilted surface would require horizontal acceleration.

</div>
</details>

**4.** Pressure is applied to an enclosed fluid. It is

(a) increased and applied to every part of the fluid

(b) diminished and transmitted to the walls of the container

(c) increased in proportion to the mass of the fluid and then transmitted

(d) transmitted unchanged to very portion of the fluid and the walls of the container

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 4</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (d).**

By Pascal’s law, a pressure change applied to an enclosed fluid is transmitted undiminished to every part of the fluid and the container walls. It is the applied **change** $\Delta p$ that is transmitted equally; the pre-existing hydrostatic pressure can still differ with depth.

</div>
</details>

**5.** When at rest, a liquid stands at the same level in the tubes shown in figure. But as indicated a height difference. It occurs when the system is given an acceleration $a$ towards the right. Here, it is equal to:

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-6-q5-accelerating.svg" alt="U-tube accelerating to the right: base length L and level difference h, with the left surface higher.">

(a) $\dfrac{aL}{2g}$　　(b) $\dfrac{gL}{2a}$

(c) $\dfrac{gL}{a}$　　(d) $\dfrac{aL}{g}$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 5</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (d), $h=\dfrac{aL}{g}$.**

**1. Why does the left surface become higher?**

The tube accelerates to the right. Viewed from the tube, the liquid experiences a fictitious (pseudo) force to the left, in addition to its weight downward. After the initial sloshing settles, the liquid is at rest relative to the accelerating tube. Its effective gravitational acceleration therefore has a leftward component $a$ and a downward component $g$.

Pressure increases downward and towards the left. The liquid settles with a higher surface in the left arm and a lower surface in the right arm. This effect depends on **acceleration**, not on speed: at constant velocity, $a=0$ and the levels are equal.

**2. Compare the pressures at the two ends of the bottom tube.**

Call the left bottom point $A$ and the right bottom point $B$. They are at the same height and are separated horizontally by $L$. Let the liquid heights above these points be $H_L$ and $H_R$. The required difference is

$$h=H_L-H_R.$$

Both arms are open, so the pressure at each free surface is atmospheric pressure $p_0$. Along each vertical arm, ordinary hydrostatic balance still applies because the acceleration has no vertical component:

$$p_A=p_0+\rho gH_L,$$

$$p_B=p_0+\rho gH_R.$$

Subtracting these equations gives

$$p_A-p_B=\rho g(H_L-H_R)=\rho gh.$$

**3. Find the horizontal pressure difference needed for acceleration.**

Consider a short horizontal element of liquid of length $\Delta x$ and cross-sectional area $S$. Its mass is $\rho S\Delta x$. In the ground frame, it must accelerate to the right with acceleration $a$. Pressure on its left face pushes right, and pressure on its right face pushes left. Newton’s second law gives

$$\begin{aligned}
(p_{\rm left}-p_{\rm right})S
&=(\rho S\Delta x)a,\\
p_{\rm left}-p_{\rm right}
&=\rho a\Delta x.
\end{aligned}$$

Thus pressure falls as we move right. Adding the pressure drops along the horizontal length $L$ gives

$$p_A-p_B=\rho aL.$$

**Why can’t we set $p_A=p_B$ just because they are at the same height?** That equal-pressure rule assumes a liquid in ordinary hydrostatic equilibrium with no horizontal acceleration. Here a horizontal pressure difference is exactly what accelerates the liquid to the right.

**4. Equate the two expressions.**

The vertical columns and the horizontal acceleration describe the same pair of pressures:

$$\rho gh=\rho aL.$$

Cancelling the density gives

$$\boxed{h=\frac{aL}{g}}.$$

A denser liquid needs a larger pressure difference to accelerate, but its pressure also increases faster with depth. Those two density factors cancel.

**5. Where does the factor of 2 come in?**

If the two arms have equal cross-sectional areas, conservation of liquid volume means the left level rises by $x$ and the right level falls by the same $x$. The total separation is therefore $h=2x$, so

$$x=\frac{h}{2}=\frac{aL}{2g}.$$

Choice (a) is the movement of **one** surface from its original level. The question asks for the **difference between the two final levels**, so choice (d) is correct. The relation $h=aL/g$ itself does not require equal arm areas.

**Quick check:** If $a=g$, the difference is $h=L$. If $a$ doubles, $h$ doubles. For example, with $a=2\ \mathrm{m/s^2}$, $L=0.50\ \mathrm m$ and $g=10\ \mathrm{m/s^2}$, the difference is $0.10\ \mathrm m=10\ \mathrm{cm}$; equal-area arms each move by $5\ \mathrm{cm}$.

**Another way to see it:** A free surface is perpendicular to the effective gravity. Its downward slope to the right is $\tan\theta=a/g$, so the two surface levels separated horizontally by $L$ satisfy $h/L=a/g$. This is an imagined line connecting the free surfaces, not a liquid surface spanning the air gap between the arms.

</div>
</details>

</div>
<div class="fm-col" markdown="1">

<img class="fm-fig fm-q6" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-6-q6-pressure.svg" alt="Open vessel filled to height H; point P is h above its base, with a wall tangent at angle theta to the horizontal.">

**6.** Figure here shows the vertical cross-section of a vessel filled with a liquid of density $\rho$. The normal thrust per unit area on the walls of the vessel at point $P$, as shown, will be

(a) $h\rho g$　　(b) $H\rho g$

(c) $(H-h)\rho g$　　(d) $(H-h)\rho g\cos\theta$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 6</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (c), $(H-h)\rho g$.**

The free surface is $H$ above the base and $P$ is $h$ above it, so $P$ lies at depth $H-h$ below the surface. The liquid’s gauge pressure is

$$p_P=\rho g(H-h).$$

Pressure is normal force per unit actual wall area. Wall inclination changes the force direction, not this pressure; no $\cos\theta$ is needed. Absolute pressure would also include atmospheric pressure.

</div>
</details>

**7.** A tank with length 10 m, breadth 8 m and depth 6 m is filled with water to the top. If $g=10\ \mathrm{m\,s^{-2}}$ and density of water is $1000\ \mathrm{kg\,m^{-3}}$, then the thrust on the bottom is

(a) $6\times1000\times10\times80\ \mathrm N$

(b) $3\times1000\times10\times48\ \mathrm N$

(c) $3\times1000\times10\times60\ \mathrm N$

(d) $3\times1000\times10\times80\ \mathrm N$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 7</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (a), $4.8\times10^6\ \mathrm N$.**

The bottom is horizontal, so every point on it is at depth $6\ \mathrm m$. Its area is $A=10\times8=80\ \mathrm{m^2}$.

$$p=\rho gh=1000\times10\times6=60000\ \mathrm{Pa}.$$

$$F=pA=6\times1000\times10\times80=4.8\times10^6\ \mathrm N.$$

This is the thrust due to the water. A factor $h/2$ applies to average pressure on a vertical wall extending from the surface, not to the horizontal bottom.

</div>
</details>

**8.** Two vessels $A$ and $B$ have the same base area and contain water to the same height, but the mass of water in $A$ is four times that in $B$. The ratio of the liquid thrust at the base of $A$ to that at the base of $B$ is:

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-6-q8-vessels.svg" alt="Differently shaped vessels A and B with equal base areas and water height H; schematic, not to scale.">

(a) $4:1$　　(b) $2:1$　　(c) $1:1$　　(d) $16:1$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 8</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (c), $1:1$.**

Both bases have the same depth $H$, liquid density $\rho$, and area $A_b$. Consequently,

$$F_A=\rho gHA_b=F_B.$$

The total liquid masses do not determine base pressure. Differently shaped walls can exert vertical force components on the liquid, so the base thrust need not equal the liquid’s weight. This is the hydrostatic paradox.

</div>
</details>

**9.** The barometric pressure and height on the earth are $10^5\ \mathrm{Pa}$ and 760 mm respectively. If it is taken to moon, then barometric height will be:

(a) 76 mm　　(b) 126.6 mm

(c) Zero　　(d) 760 mm

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 9</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (c), essentially zero.**

A mercury barometer exposed to its surroundings obeys

$$p_{\mathrm{external}}=\rho_{\mathrm{Hg}}g_{\mathrm{local}}h$$

when the pressure above the mercury column is negligible. The Moon has essentially no atmosphere, so $p_{\mathrm{external}}\approx0$ and $h\approx0$.

The Earth’s $10^5\ \mathrm{Pa}$ does not remain applied after transport to the lunar surface. If that same pressure were maintained artificially, the smaller lunar gravity would instead require a taller column; that is a different setup.

</div>
</details>

**10.** When a large bubble rises from the bottom of a lake to the surface, its radius doubles. If atmospheric pressure is equal to that of column of water height $H$, then the depth of lake is:

(a) $H$　　(b) $2H$　　(c) $7H$　　(d) $8H$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 10</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (c), $7H$.**

For the large bubble, neglect surface-tension pressure and assume constant temperature while it rises. Doubling the radius increases volume eightfold:

$$V_s=8V_b.$$

By Boyle’s law,

$$p_bV_b=p_sV_s\quad\Rightarrow\quad p_b=8p_s.$$

At the surface $p_s=p_{\mathrm{atm}}=\rho gH$. At lake depth $D$,

$$p_b=p_{\mathrm{atm}}+\rho gD.$$

Thus $\rho gH+\rho gD=8\rho gH$, giving $D=7H$. Use absolute pressures in Boyle’s law. The isothermal assumption is needed for the book’s intended answer.

</div>
</details>

</div>
</div>
<div class="fm-section-rule"></div>
<div class="fm-cols">
<div class="fm-col" markdown="1">

## 4.　ARCHIMEDES PRINCIPLE

Think of a cylinder submerged in a liquid. The pressure in the liquid increases with depth, so the pressure at the bottom of the cylinder is larger than that at the top. The liquid exerts a *net upward force* on the cylinder of magnitude $F_{\mathrm{net}}=F_{\mathrm{up}}-F_{\mathrm{down}}$. This is the buoyant force.

Liquid exerts a net upward force even if the shape of the object is irregular. We could understand it by doing the following thought experiment.

We isolate an element of fluid of arbitrary shape and volume as shown fig (a). This volume is in static equilibrium. Consequently, the gravitational force pulling down on the

</div>
<div class="fm-col" markdown="1">

volume must be balanced by an upward force. The upward force is exerted on this volume by the surrounding fluid, is the buoyant force $F_B$. The buoyant force equals the weight of the fluid: $F_B=mg$.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-6-buoyancy.svg" alt="(a) Imaginary boundary around a parcel of fluid. Upward buoyant force FB and downward gravitational force FG are equal because the parcel is in static equilibrium.">

</div>
</div>
<footer class="fm-foot">Physics<strong>11.6</strong></footer>
</div>

<style>
/* Dimensions follow the printed page: equal columns and a 4% centre gutter. */
.fm-sheet { container-type: inline-size; box-sizing: border-box; font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; width: 100%; max-width: 100%; padding: 1.5% 2% 1%; }
.fm-title { box-sizing: border-box; display: flex; align-items: center; text-align: left; aspect-ratio: 3.78; font-style: italic; font-size: 5.5cqw; font-weight: 700; background: #ececec; border: 1px solid #555; padding: 0 5.5%; margin: 0 0 4%; }
.fm-brand { font-family: sans-serif; font-weight: 800; font-size: 3.5cqw; line-height: 1; border-bottom: 4px double #222; padding: 0 0 1%; margin-bottom: 1%; }
.fm-brand small { display: block; font-size: 1.05cqw; line-height: 1.4; letter-spacing: .02em; }
.fm-cols { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); column-gap: 4%; align-items: start; }
.fm-col { min-width: 0; }
.fm-sheet p, .fm-sheet li { font-size: 1.85cqw; line-height: 1.43; }
.fm-sheet p { margin: .35em 0; }
.fm-sheet h2 { font-family: Arial, sans-serif; font-size: 2.15cqw; line-height: 1.25; font-style: italic; font-weight: 800; margin: .65em 0 .45em; color: #111; }
.fm-sheet h3 { font-family: Arial, sans-serif; font-size: 1.95cqw; line-height: 1.3; font-style: italic; font-weight: 700; margin: .6em 0 .4em; color: #111; }
.fm-sheet h2 a, .fm-sheet h3 a { color: inherit; }
.fm-sheet .fm-fig { display: block; width: 60%; max-width: 100%; height: auto; margin: .45em auto; }
.fm-box { border: 1px solid #555; padding: .45em .5em; margin: .65em 0; font-size: 1.85cqw; }
.fm-box h3 { font-family: Georgia, serif; background: #888; color: #fff; padding: .15em .45em; margin: -.45em -.5em .4em; font-size: 2cqw; }
.fm-box p { font-size: inherit; }
.fm-sheet .fm-syllabus { font-style: italic; font-size: 1.65cqw; margin: 0 1.7% 4.8%; }
.fm-foot { display: flex; flex-wrap: wrap; align-items: center; gap: .6em; text-align: center; margin-top: 2%; font-style: italic; font-size: 1.85cqw; }
.fm-foot::before, .fm-foot::after { content: ""; flex: 1; border-top: 4px double #444; }
.fm-foot strong { display: block; flex-basis: 100%; order: 1; font-style: normal; font-size: 1.85cqw; }
.fm-sheet mjx-container { font-size: 100% !important; }
.fm-sheet mjx-container[display="true"] { max-width: 100%; overflow-x: auto; overflow-y: hidden; margin: .6em 0 !important; padding-block: .15em; font-size: 1.85cqw !important; }
@media(max-width:600px) {
 .fm-cols { grid-template-columns: minmax(0,1fr); }
 .fm-sheet p, .fm-sheet li, .fm-box { font-size: 3.6cqw; }
 .fm-sheet h2 { font-size: 4.1cqw; }
 .fm-sheet h3, .fm-box h3 { font-size: 3.9cqw; }
 .fm-sheet .fm-syllabus { font-size: 3cqw; }
 .fm-sheet mjx-container[display="true"] { font-size: 3.6cqw !important; }
}

/* Keep the book's type scale independent of the learning-hub heading theme. */
.pcm-phyph3-sheet.fm-sheet { font-family: "Times New Roman", Times, serif; font-size: 1.85cqw; }
.pcm-phyph3-sheet.fm-sheet p, .pcm-phyph3-sheet.fm-sheet li { font-family: "Times New Roman", Times, serif; font-size: 1.85cqw !important; }
.pcm-phyph3-sheet.fm-sheet h2 { font-family: Arial, Helvetica, sans-serif !important; font-size: 2.15cqw !important; line-height: 1.2 !important; color: #111 !important; }
.pcm-phyph3-sheet.fm-sheet h3 { font-family: Arial, Helvetica, sans-serif !important; font-size: 1.95cqw !important; line-height: 1.25 !important; color: #111 !important; }
.pcm-phyph3-sheet.fm-sheet .fm-box h3 { font-family: "Times New Roman", Times, serif !important; font-size: 1.95cqw !important; color: #fff !important; }
.pcm-phyph3-sheet.fm-sheet h2 a, .pcm-phyph3-sheet.fm-sheet h3 a { font-size: inherit !important; color: inherit !important; }
.pcm-phyph3-sheet.fm-sheet .fm-title { font-family: "Times New Roman", Times, serif !important; font-size: 5.3cqw !important; }
.pcm-phyph3-sheet.fm-sheet .fm-syllabus { font-size: 1.65cqw !important; }
.pcm-phyph3-sheet.fm-sheet .fm-foot, .pcm-phyph3-sheet.fm-sheet .fm-foot strong { font-size: 1.85cqw !important; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.fm-sheet p, .pcm-phyph3-sheet.fm-sheet li { font-size: 3.6cqw !important; }
 .pcm-phyph3-sheet.fm-sheet h2 { font-size: 4.1cqw !important; }
 .pcm-phyph3-sheet.fm-sheet h3, .pcm-phyph3-sheet.fm-sheet .fm-box h3 { font-size: 3.8cqw !important; }
 .pcm-phyph3-sheet.fm-sheet .fm-syllabus { font-size: 3cqw !important; }
}


.fm-sheet .fm-fig { width: 85%; }
.fm-source-note { margin-top: .8rem; font-size: .85rem; }

.fm-page-115 .fm-brand { text-align: right; }
.fm-page-115 .fm-problem-fig { float: right; width: 36%; margin: .3em 0 .3em .5em; }
.fm-page-115 .fm-clear { clear: both; }
.fm-page-115 .fm-box h3 { width: fit-content; padding-right: 1em; }
.fm-page-115 .fm-fig { width: 66%; }
.fm-page-115 .fm-problem-fig { width: 36%; }
.fm-page-115 .fm-hydraulic { width: 76%; }
.fm-page-115 .fm-exercise-title { display: flex; align-items: center; gap: .8em; font: bold italic 2.1cqw Arial,sans-serif; margin: 1em 0 .7em; }
.fm-page-115 .fm-exercise-title::before, .fm-page-115 .fm-exercise-title::after { content: ""; flex: 1; border-top: 3px solid #555; }
@media(max-width:600px) { .fm-page-115 .fm-exercise-title { font-size: 3.8cqw; } }

.pcm-phyph3-sheet.fm-sheet .fm-solution { clear: both; font-size: 1.85cqw; margin: .6em 0 1em; border: 1px solid #b8bec6; border-radius: 4px; background: #f7f9fc; }
.pcm-phyph3-sheet.fm-sheet .fm-solution summary { cursor: pointer; padding: .4em .5em; font-weight: bold; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body { padding: 0 .6em .5em; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body p { margin: .45em 0; }
.fm-section-rule { border-top: 3px solid #555; margin: 1em 0; }
.fm-page-116 .fm-q6 { float: right; width: 48%; margin: 0 0 .4em .5em; }
@media(max-width:600px) { .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 3.6cqw; } }

/* These two pages must retain reading width beside the mobile site controls. */
@media(max-width:600px) {
 .main:has(.fm-page-115), .main:has(.fm-page-116) { margin-left: 32px !important; margin-right: 0 !important; width: auto !important; }
 body:has(.fm-page-115) .pcm-ipe-toc, body:has(.fm-page-116) .pcm-ipe-toc { display: none !important; }
 .pcm-phyph3-sheet.fm-sheet p, .pcm-phyph3-sheet.fm-sheet li, .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 4.2cqw !important; }
 .pcm-phyph3-sheet.fm-sheet mjx-container[display="true"] { font-size: 4.2cqw !important; }
}
</style>

{% include pcm_phyph3_typed_foot.html %}
