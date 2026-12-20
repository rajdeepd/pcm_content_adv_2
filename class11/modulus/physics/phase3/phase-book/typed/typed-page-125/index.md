---
layout: default
title: "Typed 11.3"
book_page: "11.3"
scan: 125
parent: Typed pages
grand_parent: Phase Book
description: "Manometer, barometer, pressure in accelerating containers and free-surface tilt"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=125 book_page="11.3" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">

### Pressure measuring devices

**(a) Manometer:** Open-tube manometer is used to measure the gauge pressure. When equilibrium is reached, the pressure at the bottom of the left limb is equal to the pressure at the bottom of the right limb.

$$p+y_1\rho g=p_a+y_2\rho g$$

$$p-p_a=\rho g(y_2-y_1)=\rho gy$$

$$p=\text{absolute pressure},\qquad p-p_a=\text{gauge pressure}.$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-manometer.svg" alt="Open-tube manometer with height difference y equal to y2 minus y1">

Thus, knowing $y$ and $\rho$ (density of liquid), we can measure the gauge pressure.

**(b) Barometer:** It is a straight glass tube (*closed at one end*) completely filled with mercury and inserted into a dish which is also filled with mercury, as shown in the figure. Atmospheric pressure supports the column of mercury in the tube to a height $h$. The pressure between the closed end of the tube and the column of mercury is zero, $p=0$.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-barometer.svg" alt="Mercury barometer with vacuum at top and column height h">

Therefore, pressures at points $A$ and $B$ are equal, and thus

$$p_0=0+\rho_m gh.$$

At sea level, $p_0$ can support a column of mercury about 76 cm in height.

$$\begin{aligned}
p_0&=(13.6\times10^3)(9.81)(0.76)\\
&=1.01\times10^5\,\mathrm{N\,m^{-2}}\text{ (or Pa)}.
\end{aligned}$$

### 2.2 Variation in fluid kept in an accelerated container

**Container accelerating along vertical:** Consider a beaker filled with some liquid of density $\rho$ accelerating upwards with an acceleration $a_y$ along the positive $y$-direction. Let us draw the free-body diagram of a small element of fluid of area $A$ and length $dy$, as shown in the figure.

Equation of motion for this fluid element is

$$PA-W-(P+dP)A=(\text{mass})a_y.$$

</div>
<div class="fm-col" markdown="1">

$$-W-(dP)A=(A\rho\,dy)a_y$$

$$-(A\rho g\,dy)-(dP)A=(A\rho\,dy)a_y$$

$$\frac{dP}{dy}=-\rho(g+a_y).$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-vertical-acceleration.svg" alt="Vertical liquid element and free-body diagram under upward acceleration">

This means pressure at a depth $y$ from the surface can be written as

$$P=P_a+\rho(g+a_y)y.$$

Also, if the container is accelerating downwards with acceleration $a_y$, the pressure at depth $y$ from the surface can be written as

$$P=P_a+\rho(g-a_y)y.$$

**Container accelerating along horizontal:** If the beaker moves along the positive $x$-direction with acceleration $a_x$, the equation of motion for the fluid element shown in the figure is

$$PA-(P+dP)A=(\text{mass})a_x$$

$$-(dP)A=(A\rho\,dx)a_x$$

$$\frac{dP}{dx}=-\rho a_x.$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-horizontal-acceleration.svg" alt="Horizontal liquid element and free-body diagram in accelerating beaker">

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-horizontal-pressure.svg" alt="Equal-level pressures P2 and P1 in a horizontally accelerating container">

This means the pressure difference between two points on the same horizontal line separated by a distance $x$ would be

$$P_2=P_1+\rho a_xx.$$

**Free surface of liquid in horizontal acceleration**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-3-free-surface.svg" alt="Tilted free surface with depths h1 and h2, point separation ell and horizontal acceleration a0">

$$p_1-p_2=\ell\rho a_0,$$

where $p_1$ and $p_2$ are pressures at points 1 and 2.

Then,

$$\rho gh_1-\rho gh_2=\rho\ell a_0$$

$$\tan\theta=\frac{h_1-h_2}{\ell}=\frac{a_0}{g}.$$

</div>
</div>
<footer class="fm-foot">Fluid Mechanics<strong>11.3</strong></footer>
</div>

<details class="fm-source-note" markdown="1">
<summary>Transcription notes: printed heading and equation corrections</summary>

The scan repeats “Container accelerating along vertical” before the horizontal-acceleration discussion; the heading here reads **horizontal** to match the positive $x$-direction and equations. The final intermediate equation in the scan omits the density factor on the right; dimensionally it must read $\rho g(h_1-h_2)=\rho\ell a_0$.

In the vertical derivation, $y$ is an upward coordinate, so $dP/dy$ is negative. In the subsequent depth formulas, $y$ means depth measured downward from the surface. The barometer treatment uses the textbook approximation of negligible mercury vapour pressure.

</details>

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
.fm-sheet img[src$="p11-1-area.svg"] { width: 38%; }
.fm-sheet img[src$="p11-1-vertical.svg"] { width: 49%; }
.fm-sheet img[src$="p11-1-horizontal.svg"] { width: 66%; }
.fm-sheet img[src$="p11-1-connected.svg"] { width: 58%; }
.fm-sheet img[src$="p11-2-closed.svg"] { width: 85%; }
.fm-sheet img[src$="p11-2-inclined.svg"] { width: 85%; }
.fm-sheet img[src$="p11-2-curved.svg"] { width: 85%; }
.fm-sheet img[src$="p11-2-utube.svg"] { width: 85%; }
.fm-sheet img[src$="p11-2-vessels.svg"] { width: 85%; }
.fm-sheet img[src$="p11-2-vessels-solution.svg"] { width: 85%; }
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


.fm-sheet .fm-fig { width: 72%; }
.fm-sheet img[src$="p11-3-manometer.svg"] { width: 85%; }
.fm-sheet img[src$="p11-3-barometer.svg"] { width: 65%; }
.fm-sheet img[src$="p11-3-vertical-acceleration.svg"], .fm-sheet img[src$="p11-3-horizontal-acceleration.svg"] { width: 95%; }
.fm-sheet img[src$="p11-3-horizontal-pressure.svg"], .fm-sheet img[src$="p11-3-free-surface.svg"] { width: 72%; }
.fm-sheet .fm-brand { text-align: right; }
.fm-source-note { margin-top: .8rem; font-size: .85rem; }
</style>

{% include pcm_phyph3_typed_foot.html %}
