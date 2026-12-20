---
layout: default
title: "Typed 11.4"
book_page: "11.4"
scan: 126
parent: Typed pages
grand_parent: Phase Book
description: "Illustrations 4–5: accelerating containers, spilling water, and rotating-cylinder pressure"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=126 book_page="11.4" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">

<div class="fm-box" markdown="1">
### Illustration 4

**A closed container completely filled with liquid of density $\rho$ is accelerated along the horizontal with a constant acceleration $a$. Find the pressures at points $A$, $B$, $C$ and $D$.**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-closed.svg" alt="Closed liquid-filled container accelerating horizontally">

***Solution:***

Taking $P_A=0$ as the pressure reference,

$$P_A=0$$

$$P_B=P_A+\rho a\ell=\rho a\ell$$

$$P_D=P_B+\rho g\ell=\rho(a+g)\ell.$$

To find pressure at $C$, first find the pressure at point $C'$ on the same horizontal line.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-point-c.svg" alt="Coordinates of point C relative to right-wall point C prime">

$$P_{C'}=P_A+\rho gy=\rho gy$$

$$P_C=P_{C'}+\rho ax=\rho(ax+gy).$$
</div>

<div class="fm-box" markdown="1">
### Illustration 5

**An open rectangular tank $5\,\mathrm m\times4\,\mathrm m\times3\,\mathrm m$ high containing water up to a height of $2\,\mathrm m$ is accelerated horizontally along the longer side.**

**(a) Determine the maximum acceleration that can be given without spilling the water.**

**(b) Calculate the percentage of water spilt over if this acceleration is increased by 20%.**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-tank-initial.svg" alt="Initial water level in the open rectangular tank">

***Solution:***

**(a)** Volume of water inside the tank remains constant:

$$\left(\frac{3+y_0}{2}\right)5\times4=5\times2\times4$$

or $y_0=1\,\mathrm m$.

$$\therefore\quad\tan\theta_0=\frac{3-1}{5}=0.4.$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-tank-limit.svg" alt="Limiting water surface before spilling begins">

Since $\tan\theta_0=a_0/g$,

$$a_0=0.4g=4\,\mathrm{m/s^2}.$$
</div>

</div>
<div class="fm-col" markdown="1">

<div class="fm-box" markdown="1">
**(b)** When acceleration is increased by 20%,

$$a=1.2a_0=0.48g$$

$$\tan\theta'=\frac{a}{g}=0.48.$$

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-tank-spill.svg" alt="Water surface after a twenty percent increase in acceleration">

Now the front water depth is

$$y=3-5\tan\theta'=3-5(0.48)=0.6\,\mathrm m.$$

Fraction of water spilt over:

$$\frac{4\times2\times5-\dfrac{3+0.6}{2}\times5\times4}{2\times5\times4}=0.1.$$

Percentage of water spilt over $=10\%$.
</div>

### 2.3 Variation of pressure in a rotating cylinder

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-rotating.svg" alt="Rotating liquid surface and initial, minimum and maximum heights">

Free diagram of cylindrical fluid element:

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-4-rotating-element.svg" alt="Radial fluid element beneath the parabolic surface">

$$[(P+dP)-P]A=dm\,\omega^2x$$

$$dP\,A=(\rho A\,dx)\omega^2x$$

$$\rho g\,dy\,A=(\rho A\,dx)\omega^2x$$

$$dy=\frac{\omega^2x\,dx}{g}$$

$$y=\frac{\omega^2x^2}{2g}.$$

This implies the free surface of the liquid is parabolic in shape.

Also,

$$y_{\max}-y_{\min}=\frac{\omega^2R^2}{2g}$$

$$y_{\max}+y_{\min}=2H,$$

where $H$ is the initial height of liquid in the container.

In general, the pressure difference between any two points **at the same height**, at distances $r_1$ and $r_2$ from the axis, is

$$P_2-P_1=\frac12\rho\omega^2(r_2^2-r_1^2).$$

<details class="notebook-explain" markdown="1">
<summary>Additional explanation: why pressure varies in a rotating cylinder</summary>
<div class="notebook-explain-body" markdown="1">

**What is rotating?** After the liquid settles into steady rotation with the cylinder, every fluid element moves in a circle with angular speed $\omega$. An element at radius $r$ needs an inward centripetal acceleration $\omega^2r$.

**Why does pressure increase outward?** For a small radial element of cross-sectional area $A$ and length $dr$, the liquid farther from the axis must push inward more strongly than the liquid nearer the axis pushes outward. Hence its outer-face pressure is higher:

$$[P(r+dr)-P(r)]A=dm\,\omega^2r.$$

Using $dm=\rho A\,dr$ gives

$$\frac{\partial P}{\partial r}=\rho\omega^2r.$$

Integrating between radii $r_1$ and $r_2$ **at the same vertical height**,

$$P_2-P_1=\int_{r_1}^{r_2}\rho\omega^2r\,dr
=\frac12\rho\omega^2(r_2^2-r_1^2).$$

Thus, at equal height, pressure is greater farther from the axis. The difference depends on the **squares of the radii**, rather than just their separation.

**Gravity still matters vertically.** Let $z$ be height measured upward from the cylinder bottom. Then

$$\frac{\partial P}{\partial z}=-\rho g.$$

Combining the radial and vertical effects gives the more general relation

$$P_2-P_1=\frac12\rho\omega^2(r_2^2-r_1^2)-\rho g(z_2-z_1).$$

The page's final pressure formula is the special case $z_2=z_1$.

**Why is the free surface curved?** Every point on the open free surface has atmospheric pressure. Along that surface the pressure change is zero, so

$$0=\rho\omega^2r\,dr-\rho g\,dz,
\qquad \frac{dz}{dr}=\frac{\omega^2r}{g}.$$

Taking the surface at the axis as the reference,

$$z(r)-z(0)=\frac{\omega^2r^2}{2g}.$$

The page writes this rise as $y=\omega^2x^2/(2g)$: **$x$ is radial distance from the axis, and $y$ is surface height above its lowest point**. A vertical cross-section is a parabola; the full three-dimensional surface is a paraboloid.

**How do the heights fit together?** $y_{\min}$ and $y_{\max}$ are measured from the cylinder bottom, whereas the local $y$ above is measured from the surface's lowest point. At the wall, $r=R$, so

$$y_{\max}-y_{\min}=\frac{\omega^2R^2}{2g}.$$

If the initial uniform liquid depth was $H$, conservation of volume makes the area-averaged final depth equal to $H$. Over a circular base, the average of $r^2$ is $R^2/2$, giving

$$H=y_{\min}+\frac{\omega^2R^2}{4g}
=\frac{y_{\min}+y_{\max}}2.$$

Therefore,

$$y_{\min}=H-\frac{\omega^2R^2}{4g},
\qquad y_{\max}=H+\frac{\omega^2R^2}{4g}.$$

These height relations assume no liquid spills out and the bottom stays covered. **The rim rises and the centre falls by equal amounts relative to $H$.**

</div>
</details>


</div>
</div>
<footer class="fm-foot">Physics<strong>11.4</strong></footer>
</div>

<details class="fm-source-note" markdown="1">
<summary>Transcription notes: pressure reference and source corrections</summary>

In Illustration 4, the sealed container does not determine the absolute pressure at $A$. The printed $P_A=0$ is used here as a reference; add the actual $P_A$ to each result for absolute pressures. The scan's intermediate minus signs for $P_{C'}$ and $P_C$ conflict with its final answer: pressure increases downward and opposite the acceleration, so both increments are positive.

In Illustration 5(b), $y=0.6$ m denotes the remaining water depth at the front. The printed diagram places $y$ beside the air gap; the SVG distinguishes water depth $y$ from air depth $3-y$. The numerical acceleration uses $g=10$ m/s², as in the book.

The rotating-element derivation uses density $\rho$ in $dm=\rho A\,dx$; the scan appears to print $P$ there. The radial pressure-difference formula assumes equal heights. The height-sum relation assumes no spilling and that the liquid still covers the cylinder bottom.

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


.fm-sheet .fm-fig { width: 85%; }
.fm-sheet img[src$="p11-4-point-c.svg"] { width: 60%; }
.fm-sheet img[src$="p11-4-rotating.svg"], .fm-sheet img[src$="p11-4-rotating-element.svg"] { width: 100%; }
.fm-source-note { margin-top: .8rem; font-size: .85rem; }
</style>

{% include pcm_phyph3_typed_foot.html %}
