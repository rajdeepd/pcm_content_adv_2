---
layout: default
title: "Typed 11.5"
book_page: "11.5"
scan: 127
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 6: rotating U-tube; Pascal’s law and hydraulic lever; Intext Exercise 1, questions 1–2"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=127 book_page="11.5" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet fm-page-115">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">
<div class="fm-box" markdown="1">
### Illustration 6

<img class="fm-fig fm-problem-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-5-utube.svg" alt="Uniform U-tube rotating about the left limb; A and B are separated by base length L.">

**A U-tube of uniform cross-sectional area is rotated about one of its limbs as shown in the figure. If the base length of the tube is $L$, then determine the difference in the height of the liquid in the two limbs of the tube.**

<p class="fm-clear"><strong><em>Solution:</em></strong></p>

**Method 1**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-5-method1.svg" alt="Method 1: heights y1 and y2 above base points with pressures P1 and P2, separated by l.">

$$P_2-P_1=\frac12\rho\omega^2(l^2)$$

$$\rho g(y_2-y_1)=\frac12\rho\omega^2l^2$$

$$y_2-y_1=\frac{\rho\omega^2l^2}{2g}$$

**Method 2.**

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-5-method2.svg" alt="Method 2: origin O at the left liquid surface, parabolic construction to height y in the other arm, distance L away.">

Taking the level of liquid in the left arm as origin the liquid surface in other arm will pass through the parabolic curve

$$y=\frac{\omega^2x^2}{2g}$$

hence at $x=l$

$$y=\frac{\omega^2l^2}{2g}$$

</div>
</div>
<div class="fm-col" markdown="1">
## 3.　PASCALS LAW

A change in the pressure applied to an enclosed incompressible fluid is transmitted undiminished to every portion of the fluid and to the walls of its container.

### 3.1　Pascal’s Principle and the Hydraulic Lever

Let an external force of magnitude $F_i$ be directed downward on the left-hand (or input) piston, whose surface area is $A_i$. The force $\vec F_i$ produces a change $\Delta p$ in the pressure of the liquid that is transmitted as it is to the liquid below piston on right side. This increased pressure causes given an upward force of magnitude $F_0$ on the right-hand (or output) piston, whose surface area is $A_0$.

$$\Delta P=\frac{F_i}{A_i}=\frac{F_0}{A_0}$$

$$F_0=F_1\frac{A_0}{A_i}$$

<img class="fm-fig fm-hydraulic" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-5-hydraulic.svg" alt="Hydraulic lever filled with oil: downward input force Fi, upward output force Fo, piston areas Ai and Ao, and displacements di and do.">

Equation shows that the output force $F_0$ on the load must be greater than the input force $F_i$ if $A_0>A_i$ as is the case in figure.

If we move the input piston downward a distance $d_i$ the output piston moves upward a distance $d_0$, such that the same volume $V$ of the incompressible liquid is displaced at both pistons. Then $V=A_id_i=A_0d_0$. From Eqs. we can write the output work as

$$W=F_0d_0=\left(F_i\frac{A_i}{A_0}\right)\left(d_i\frac{A_i}{A_0}\right)=F_id_i$$

With a hydraulic lever, a given force applied over a given distance can be transformed to a greater force applied over a smaller distance. The product of force and distance remains unchanged so that the same work is done. However, there is often tremendous advantage in being able to exert the larger force. Most of us, for example, cannot lift an automobile directly but can with a hydraulic jack, even though we have to pump the handle farther than the automobile rises and in a series of small strokes.

</div>
</div>
<div class="fm-exercise-title">INTEXT EXERCISE: 1</div>
<div class="fm-cols fm-exercises">
<div class="fm-col" markdown="1">

**1.** Two stretched membranes of area $2\ \mathrm{cm^2}$ and $3\ \mathrm{cm^2}$ are placed in a liquid at the same depth.

The ratio of pressures on them is

(a) $1:1$

(b) $2:3$

(c) $3:2$

(d) $22:32$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 1</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (a), $1:1$.**

For a stationary liquid, pressure at depth $h$ is $p=p_0+\rho gh$. Both membranes are in the same liquid at the same depth, so their pressures are equal:

$$\frac{p_1}{p_2}=1.$$

Area changes the force $F=pA$, not the pressure. The force ratio would be $2:3$.

</div>
</details>

</div>
<div class="fm-col" markdown="1">

**2.** A tank 5 m high is half filled with water and then is filled to the top with oil of density $0.85\ \mathrm{g/cm^3}$.

The pressure at the bottom of the tank, due to these liquids is (here g is acceleration due to gravity)

(a) $1.85\times\mathrm{g/cm^2}$

(b) $89.25\times\mathrm{g/cm^2}$

(c) $462.5\times\mathrm{g/cm^2}$

(d) $9250\times\mathrm{g/cm^2}$

<details class="fm-solution" markdown="1">
<summary>Show solution — Question 2</summary>
<div class="fm-solution-body" markdown="1">

**Answer: (c), the printed $462.5\times\mathrm{g/cm^2}$ option.**

The water and oil each occupy $2.5\ \mathrm m$. Oil density is $0.85\ \mathrm{g/cm^3}=850\ \mathrm{kg/m^3}$. The pressure due to the liquids, excluding atmospheric pressure, is

$$\begin{aligned}
p&=\rho_wgh_w+\rho_ogh_o\\
 &=1000g(2.5)+850g(2.5)\\
 &=4625g\ \mathrm{Pa}.
\end{aligned}$$

Thus $p=4.625\times10^4\ \mathrm{Pa}$ if $g=10\ \mathrm{m/s^2}$, or $4.5325\times10^4\ \mathrm{Pa}$ if $g=9.8\ \mathrm{m/s^2}$.

**Printed-unit note:** Using centimetres and grams, $p=[1(250)+0.85(250)]g=462.5g\ \mathrm{dyn/cm^2}$ when $g$ is inserted in $\mathrm{cm/s^2}$. This identifies choice (c), but the scan’s “$\times\mathrm{g/cm^2}$” notation omits a clear pressure unit. Here the multiplier $g$ represents acceleration, not grams.

</div>
</details>

</div>
</div>
<footer class="fm-foot">Fluid Mechanics<strong>11.5</strong></footer>
</div>

<details class="fm-source-note" markdown="1">
<summary>Source notes: printed algebra and notation</summary>

The equations above preserve the scan. In Illustration 6, cancellation of density gives $y_2-y_1=\omega^2l^2/(2g)$; the final line of Method 1 has an extra $\rho$. In the hydraulic-lever force relation, the printed $F_1$ denotes the input force $F_i$. In the work equation, the first area ratio should be $A_0/A_i$, so $W=(F_iA_0/A_i)(d_iA_i/A_0)=F_id_i$. The output subscript is printed as 0 in the equations and as o in the diagram. Question 2’s answer choices and units are retained as printed; the factor “g” is typographically ambiguous between acceleration and the gram unit.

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
