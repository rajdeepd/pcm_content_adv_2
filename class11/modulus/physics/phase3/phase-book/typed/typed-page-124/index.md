---
layout: default
title: "Typed 11.2"
book_page: "11.2"
scan: 124
parent: Typed pages
grand_parent: Phase Book
description: "Illustrations 1–3; pressure in inclined and curved liquid columns"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=124 book_page="11.2" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">

<div class="fm-box" markdown="1">
### Illustration 1

**Water fills the tube shown in the figure. What is the pressure at the top of the closed tube?**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-closed.svg" alt="Water-filled tube: open surface 100 cm above the bottom and closed top 40 cm above the bottom.">

**Solution:**

The pressure is still the same at all points on a horizontal line. The pressure at the top of the closed tube equals the pressure in the open tube at the height of the dashed line. Assume $p_0=1.00\,\mathrm{atm}$.

A point 40 cm above the bottom of the open tube is at a depth of 60 cm. The pressure at this depth is

$$\begin{aligned}
p&=p_0+\rho gd\\
&=1.013\times10^5\,\mathrm{Pa}\\
&\quad +(1000\,\mathrm{kg/m^3})(9.80\,\mathrm{m/s^2})(0.60\,\mathrm m)\\
&=1.072\times10^5\,\mathrm{Pa}=1.06\,\mathrm{atm}.
\end{aligned}$$

This is the pressure at the top of the closed tube.
</div>

### Variation in pressure when liquid column is not vertical

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-inclined.svg" alt="Inclined cylindrical liquid element: theta measured from vertical and height h equals x cos theta.">

Take a cylindrical element of mass $dm$ as shown, having length $x$ and area $A$.

For liquid in equilibrium,

$$PA=P_aA+dm\,g\cos\theta$$

$$PA=P_aA+\rho xAg\cos\theta$$

$$P=P_a+\rho g(x\cos\theta)$$

$$P=P_a+\rho gh.$$

We can see that the pressure $P$ only depends on the vertical separation of two points in the fluid.

We can generalise this result for a liquid column of any shape.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-curved.svg" alt="Curved liquid column with points P1 and P2 separated by vertical depth h.">

$$P_2=P_1+\rho gh.$$

</div>
<div class="fm-col" markdown="1">

<div class="fm-box" markdown="1">
### Illustration 2

**A vertical U-tube of uniform cross-section contains mercury in both arms. A glycerin (relative density 1.3) column of length 10 cm is introduced into one of the arms. Oil of density $800\,\mathrm{kg\,m^{-3}}$ is poured into the other arm until the upper surfaces of the oil and glycerine are at the same horizontal level. Find the length of the oil column. Density of mercury is $13.6\times10^3\,\mathrm{kg\,m^{-3}}$.**

**Solution:**

Pressure at $A$ and $B$ must be the same. Pressure at $A$:

$$P_A=p_0+0.1\times(1.3\times1000)\times g,$$

where $p_0$ is atmospheric pressure.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-utube.svg" alt="U-tube containing mercury, a 10 cm glycerin column and oil column of height h; points A and B share a horizontal level.">

Pressure at $B$:

$$P_B=p_0+h\times800\times g+(0.1-h)\times13.6\times1000g.$$

$$P_A=P_B$$

$$\begin{aligned}
p_0+0.1\times1300\times g
&=p_0+800gh\\
&\quad+1360g-13600gh.
\end{aligned}$$

$$h=9.6\,\mathrm{cm}.$$
</div>

<div class="fm-box" markdown="1">
### Illustration 3

**For the arrangement shown in the figure, determine $h$ if the pressure difference between vessels $A$ and $B$ is $3\,\mathrm{kN/m^2}$.**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-vessels.svg" alt="Inverted manometer with kerosene of specific gravity 0.8 and water vessels A and B separated vertically by 20 cm.">

**Solution:**

Let the pressure in the horizontal tube be $P$. So, in the left vertical tube:

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-2-vessels-solution.svg" alt="Solution diagram marking kerosene heights h1 and h2, water height h0, interface difference h, and vessel separation 20 cm.">

$$P+\rho_kgh_1+\rho_wgh_0=P_B$$

$$P+\rho_kgh_2+\rho_wg(h_0-h-0.2)=P_A.$$

Here,

$$P_B-P_A=3\times10^3\,\mathrm{N/m^2},$$

$$\rho_w=10^3\,\mathrm{kg/m^3}.$$

Thus,

$$h=0.5\,\mathrm m=50\,\mathrm{cm}.$$
</div>

</div>
</div>
<footer class="fm-foot">Fluid Mechanics<strong>11.2</strong></footer>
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

</style>

{% include pcm_phyph3_typed_foot.html %}
