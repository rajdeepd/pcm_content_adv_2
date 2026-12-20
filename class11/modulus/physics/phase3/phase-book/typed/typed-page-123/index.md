---
layout: default
title: "Typed 11.1"
book_page: "11.1"
scan: 123
parent: Typed pages
grand_parent: Phase Book
description: "Pressure; atmospheric and gauge pressure; variation of pressure with depth"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=123 book_page="11.1" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet">
<header class="fm-title">Fluid Mechanics</header>
<p class="fm-syllabus">There has been NO CHANGE in the latest Syllabus of JEE MAIN provided by NTA in this Chapter</p>
<div class="fm-cols">
<div class="fm-col" markdown="1">

## 1. PRESSURE

Consider an elemental area $dA$ inside a fluid; the fluid on one side of the area presses the fluid on the other side and vice versa. We define the pressure $p$ at that point as the normal force per unit area.

$$p=\frac{dF_\perp}{dA}$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-1-area.svg" alt="An elemental area dA in a fluid, with normal forces on either side.">

If the pressure is the same at all the points of a finite plane surface with area $A$, then

$$p=\frac{F_\perp}{A},$$

where $F_\perp$ is the normal force on one side of the surface.

The SI unit of pressure is the pascal, where

$$1\text{ Pascal}=1\text{ Pa}=1\text{ N/m}^2.$$

<div class="fm-box" markdown="1">
### Most Valuable Point

Fluid force acts perpendicular to any surface in the fluid, no matter how that surface is oriented. Hence pressure has no intrinsic direction of its own; it is a scalar.
</div>

### 1.1 Atmospheric pressure

It is the pressure of the earth’s atmosphere. Normal atmospheric pressure at sea level (an average value) is 1 atmosphere (atm), equal to $1.013\times10^5\,\mathrm{Pa}$.

The excess pressure above atmospheric pressure is called **gauge pressure**, and total pressure is called **absolute pressure**.

## 2. VARIATION OF PRESSURE

### 2.1 Variation with depth

We assume the liquid and container to be in equilibrium and the liquid to be incompressible, which means the density $\rho$ remains the same throughout the volume.

Take a vertical fluid element. Let the pressure at $A$ be $P_1$ and the pressure at $B$ be $P_2$.

</div>
<div class="fm-col" markdown="1">

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-1-vertical.svg" alt="Vertical cylindrical fluid element of area delta S, with pressures P1 and P2 at depths y1 and y2.">

Then, since the fluid is in equilibrium,

$$P_2\Delta S=P_1\Delta S+\rho g\Delta S(y_2-y_1)$$

or

$$P_2=P_1+\rho g(y_2-y_1).$$

The pressure increases with depth $(y)$ as

$$\frac{dP}{dy}=\rho g.$$

Taking a horizontal cylindrical fluid element:

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-1-horizontal.svg" alt="Horizontal cylindrical fluid element with equal opposing pressure forces P1 delta S and P2 delta S.">

As it is in equilibrium,

$$P_1\Delta S=P_2\Delta S$$

or

$$P_1=P_2.$$

Pressure is the same at two points at the same horizontal level.

<div class="fm-box" markdown="1">
### Most Valuable Point

- The hydrostatic pressure in a liquid depends only on the depth and the pressure at the surface.
- The pressure is the same at all points on a horizontal line through a connected liquid in hydrostatic equilibrium.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-1-connected.svg" alt="Connected vessels of different shapes: P1 equals P2 at the same horizontal level.">
</div>

</div>
</div>
<footer class="fm-foot">Fluid Mechanics<strong>11.1</strong></footer>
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
.fm-sheet img[src$="p11-1-area.svg"] { width: 38%; }
.fm-sheet img[src$="p11-1-vertical.svg"] { width: 49%; }
.fm-sheet img[src$="p11-1-horizontal.svg"] { width: 66%; }
.fm-sheet img[src$="p11-1-connected.svg"] { width: 58%; }
.fm-sheet img[src$="p11-2-closed.svg"] { width: 55%; }
.fm-sheet img[src$="p11-2-inclined.svg"] { width: 55%; }
.fm-sheet img[src$="p11-2-curved.svg"] { width: 65%; }
.fm-sheet img[src$="p11-2-utube.svg"] { width: 48%; }
.fm-sheet img[src$="p11-2-vessels.svg"] { width: 42%; }
.fm-sheet img[src$="p11-2-vessels-solution.svg"] { width: 50%; }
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

</style>

{% include pcm_phyph3_typed_foot.html %}
