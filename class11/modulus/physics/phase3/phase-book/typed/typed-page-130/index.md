---
layout: default
title: "Typed 11.8"
book_page: "11.8"
scan: 130
parent: Typed pages
grand_parent: Phase Book
description: "Buoyancy: melting ice, unloaded stone, apparent weight, multiple liquids, and iron floating on mercury — Illustrations 9–12"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=130 book_page="11.8" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet fm-page-118">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">
<div class="fm-box" markdown="1">
### Illustration 9

**A beaker exactly full of water has an ice piece floating in it. As the cube melts what happens to the water level in the beaker.**

***Solution:***

Let $M$ be the mass of the ice, then volume of water displaced by the ice initially is $V_1=\dfrac{M}{\rho_{\mathrm{water}}}$

When ice melts, the volume of water formed is $V_2$

By conservation of mass, $V_{\mathrm{ice}}\rho_{\mathrm{ice}}=M=V_{\mathrm{water}}\rho_{\mathrm{water}}$

Therefore $V_{\mathrm{water}}=V_2=\dfrac{M}{\rho_{\mathrm{water}}}$

Therefore $V_1=V_2$, this implies that the water level would remain the same.
</div>
<div class="fm-box" markdown="1">
### Illustration 10

**A rectangular wooden log carrying a stone is floating in a water tank. What will happen to the level of water in the tank, if the stone is unloaded into water?**

***Solution:***

Let $M_1$ be the mass of the log and $M_2$ the mass of stone, then volume of water displaced by the boat and stones is

$$V_1=\frac{(M_1+M_2)}{\rho_l}=\frac{M_1}{\rho_l}+\frac{M_2}{\rho_l}$$

When stone is unloaded in water, the volume of water displaced is

$$V_2=\frac{M_1}{\rho_l}+V_{\mathrm{stone}}=\frac{M_1}{\rho_l}+\frac{M_2}{\rho_{\mathrm{stone}}}$$

Since $\rho_{\mathrm{stone}}>\rho_l$ therefore $V_2<V_1$. This implies that the level of water in tank falls.
</div>

**(b) Apparent weight:** When an object is completely submerged in a liquid, its apparent weight is equal to

$$mg-F_B=V(\rho_s-\rho_l)g$$

<div class="fm-box" markdown="1">
### Illustration 11

<img class="fm-fig fig-spring-balance" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-spring-balance.svg" alt="Spring balance suspending mass m in liquid of density rho l; vessel rests on a weighing balance.">

**Find the reading of spring balance and weighing machine if the total weight of container and liquid is $W$.**

***Solution:***

<img class="fm-fig fig-object-forces" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-object-forces.svg" alt="Forces on mass m: spring force and buoyancy upward, weight downward.">

Reading of spring balance $F_S$

$$F_S=mg-F_B\ \text{(Apparent weight)}$$

Reading of weighing machine : $N$

<img class="fm-fig fig-vessel-forces" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-vessel-forces.svg" alt="Forces on the vessel and liquid: downward buoyancy reaction and weight W, upward normal force N.">

$$N=F_B+W$$

$F_B$ is the reaction of buoyant force on mass $m$
</div>
</div>
<div class="fm-col" markdown="1">

### (c) Buoyant force for object submerged in multiple layers of liquids

<img class="fm-fig fig-three-liquids" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-three-liquids.svg" alt="Block with volumes V1, V2 and V3 immersed in three liquid layers. The source repeats rho 2 at the bottom; see source note.">

A block floats with its volume $V_1$, $V_2$ and $V_3$ submerged in three liquids having densities $\rho_1$, $\rho_2$ and $\rho_3$ respectively. Buoyant force on block

$=\text{Volume submerged in 1}\times\rho_1\times g$

$\qquad+\text{volume submerged in 2}\times\rho_2g$

$\qquad+\text{volume submerged in 3}\times\rho_3g$

$$=V_1\rho_1g+V_2\rho_2g+V_3\rho_3g$$

This result can be generalized to any number of layers of liquid.

<div class="fm-box" markdown="1">
### Illustration 12

**A cubical block of iron of edge 5 cm is floating on mercury in a vessel;**

**(a) What is the height of the block above mercury level?**

**(b) Water is poured into the vessel so that it just covers the iron block. What is the height of the water column?**

**[Relative density of $Hg=13.6$ and that of $Fe=7.2$]**

***Solution:***

(a) Let $h$ be the height of the iron block above mercury.

<img class="fm-fig fig-iron-mercury" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-iron-mercury.svg" alt="Iron cube of edge x floating in mercury with height h exposed and x minus h submerged.">

Weight of the block = Buoyant force

$$x^3\rho g=[(x-h)\sigma g]x^2$$

$$\Rightarrow h=x\left(1-\frac{\rho}{\sigma}\right)=5\left(1-\frac{7.2}{13.6}\right)=2.35\ \mathrm{cm}.$$

(b) Let $y$ be the height of the water level For equilibrium of the block

$$x^3\rho g=[\sigma_wgy+\sigma_{Hg}g(x-y)]x^2$$

$$x\rho=(x-y)\sigma_{Hg}+y\sigma_w$$

<img class="fm-fig fig-iron-water" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-8-iron-water.svg" alt="Iron cube of edge x crossing water and mercury layers; water just covers its top and has depth y.">

$$\Rightarrow y=x\left(\frac{\sigma_{Hg}-\rho}{\sigma_{Hg}-\sigma_w}\right)$$

$$=5\left(\frac{13.6-7.2}{13.6-1}\right)\quad 2.54\ \mathrm{cm}$$
</div>
</div>
</div>
<footer class="fm-foot">Physics<strong>11.8</strong></footer>
</div>

<details class="fm-source-note" markdown="1">
<summary>Source note: printed labels</summary>

The three-layer diagram repeats $\rho_2$ beside the lowest layer; the accompanying text and formula identify that density as $\rho_3$. In Illustration 12(a), the diagram prints the submerged depth as $h-x$; it should be $x-h$, as used in the printed calculation and the redrawn figure. In the final line of 12(b), an equals sign is omitted before $2.54\ \mathrm{cm}$ in the scan. All given densities and numerical answers are retained.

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

.fm-page-118 .fm-brand { text-align: right; }
.fm-page-118 .fm-box h3 { width: fit-content; padding-right: 1em; }
.fm-page-118 .fm-fig { width: 66%; }

.pcm-phyph3-sheet.fm-sheet .fm-solution { clear: both; font-size: 1.85cqw; margin: .6em 0 1em; border: 1px solid #b8bec6; border-radius: 4px; background: #f7f9fc; }
.pcm-phyph3-sheet.fm-sheet .fm-solution summary { cursor: pointer; padding: .4em .5em; font-weight: bold; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body { padding: 0 .6em .5em; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body p { margin: .45em 0; }
.fm-section-rule { border-top: 3px solid #555; margin: 1em 0; }
@media(max-width:600px) { .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 3.6cqw; } }

/* These two pages must retain reading width beside the mobile site controls. */
@media(max-width:600px) {
 .main:has(.fm-page-118) { margin-left: 32px !important; margin-right: 0 !important; width: auto !important; }
 body:has(.fm-page-118) .pcm-ipe-toc { display: none !important; }
 .pcm-phyph3-sheet.fm-sheet p, .pcm-phyph3-sheet.fm-sheet li, .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 4.2cqw !important; }
 .pcm-phyph3-sheet.fm-sheet mjx-container[display="true"] { font-size: 4.2cqw !important; }
}

.fm-page-118 .fm-brand { text-align: right; }
.fm-page-118 .fm-valuable { border: 1px solid #666; padding: .5em; margin: .8em 0; }
.pcm-phyph3-sheet.fm-page-118 .fm-valuable h3 { text-align: center; color: white !important; background: #666; padding: .3em; margin: -.5em -.5em .5em; }
.fm-page-118 .fm-fig { width: 83%; }
.fm-page-118 .fm-wide { width: 100%; }
</style>
<style>
.fm-page-118 .fm-brand {text-align:left;}
.fm-page-118 .fm-fig {width:72%;}
.fm-page-118 .fig-object-forces {float:right;width:25%;margin:.2em 0 .3em .4em;}
.fm-page-118 .fig-vessel-forces {width:65%;clear:both;}
.fm-page-118 .fm-box {margin-top:0;margin-bottom:.7em;}
.fm-page-118 .fm-box h3 {border-radius:0 0 .45em 0;}
@media(max-width:600px){.fm-page-118 .fm-cols {row-gap:1em;}}
</style>

{% include pcm_phyph3_typed_foot.html %}
