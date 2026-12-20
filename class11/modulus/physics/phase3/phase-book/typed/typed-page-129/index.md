---
layout: default
title: "Typed 11.7"
book_page: "11.7"
scan: 129
parent: Typed pages
grand_parent: Phase Book
description: "Archimedes’ principle; floating and sinking; Illustrations 7–8: iceberg and copper cavity"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=129 book_page="11.7" chapter="Fluid Mechanics · Theory" %}

<div class="pcm-phyph3-sheet fm-sheet fm-page-117">
<header class="fm-brand">MODULUS<small>MAKES EVERYONE POSITIVE</small></header>
<div class="fm-cols">
<div class="fm-col" markdown="1">

Now we somehow remove this parcel of fluid and instantaneously replace it with an object of exactly the same shape and size, as shown in fig (b). Because the buoyant force is exerted by the *surrounding* fluid, and the surrounding fluid hasn’t changed, the buoyant force on this new object is *exactly the same* as the buoyant force on the parcel of fluid that we removed.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-7-replaced-parcel.svg" alt="(b) Real object with the same size and shape as the removed fluid parcel. Its buoyant force is unchanged because the surrounding fluid has not changed.">

Thus we can conclude that the fluid exerts a net upward force on a object submerged in it which is equal to the weight of the liquid displaced by object. This is known as **Archimedes principle.**

Magnitude of buoyant force

= Weight of liquid displaced

= Volume of liquid displaced × density of liquid × $g$

= Volume of solid inside liquid × density of liquid × $g$

<div class="fm-valuable" markdown="1">
### Most Valuable Point

○ The magnitude of buoyant force does not depend on density of solid. It is independent of the shape or depth of position of solid in the liquid and depends only on the volume submerged in the liquid.

Three objects, a solid cube and solid sphere and a hollow sphere have the same outer volume and kept at different depths. But the magnitude of buoyant force would be same.

<img class="fm-fig fm-wide" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-7-equal-buoyancy.svg" alt="Cube, solid sphere, and hollow sphere of equal outer volume at different depths, each with equal upward buoyant force F.">

</div>

### 4.1　Application of Archimedes principle

**(a) Conditions for floating/sinking:** A body completely submerged in a liquid is under the influence of two forces. The buoyant force $F_B$ and weight $mg$.

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-7-submerged-forces.svg" alt="Completely submerged object with upward buoyant force FB and downward weight mg.">

</div>
<div class="fm-col" markdown="1">

if $F_B<mg$ or $V\rho_lg<V\rho_sg\Rightarrow\rho_l<\rho_s$

Then the body will sink

If $F_B=mg$ or $\rho_l=\rho_s$ then body will be in equilibrium at any position in the liquid

if $F_B>mg$ or $\rho_l>\rho_s$ the body will float with a fraction of its volume inside the liquid

<img class="fm-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-7-floating-volume.svg" alt="Partly immersed floating object, with volume Vin inside the liquid.">

Assume $V_{\mathrm{in}}$ is the volume of the object inside liquid. Then

$$F_B=mg$$

$$V_{\mathrm{in}}\rho_lg=V\rho_sg$$

Fraction of volume submerged

$$=\frac{V_{\mathrm{in}}}{V}=\frac{\rho_l}{\rho_s}$$

<div class="fm-box" markdown="1">
### Illustration 7

**An iceberg with a density of $920\ \mathrm{kg\,m^{-3}}$ floats on an ocean of density $1025\ \mathrm{kg\,m^{-3}}$. What fraction of the iceberg is visible.**

***Solution:***

Let $V_0$ be the volume of the iceberg above the water surface, then the volume under water will be $V_0-V$.

Under floating conditions, the weight $V\rho_{\mathrm{ice}}g$ of the iceberg is balanced by the buoyant force $(V_0-V)\rho_{\mathrm{water}}g$

$$(V_0-V)\rho_{\mathrm{water}}g=V_0\rho_{\mathrm{ice}}g$$

Thus,

$$\frac{V_0-V}{V_0}=\frac{\rho_{\mathrm{ice}}}{\rho_{\mathrm{water}}}=\frac{920}{1025}$$

Therefore

$$\frac{V}{V_0}=0.102\approx10\%$$

Hence 10% of the total volume is visible.

</div>

<div class="fm-box" markdown="1">
### Illustration 8

**A pipe of copper having an internal cavity weights 264 gm in air and 221 gm in water. Find the volume of the cavity. Density of copper is 8.8 gm/cc.**

***Solution:***

The buoyant force on the copper piece

$$F=V\rho g$$

Hence volume of the copper piece

$$\begin{aligned}
V&=\frac{F}{\sigma g}\\
 &=\frac{(264-211)g}{1\times g}=43\ \mathrm{cc}
\end{aligned}$$

The volume of the material of the copper piece

$$V_0=\frac{\text{mass of copper piece}}{\text{density of material}}$$

$$=\frac{264}{8.8}=30\ \mathrm{cc}$$

Hence volume of the cavity $=V-V_0=13\ \mathrm{cc}$

</div>
</div>
</div>
<footer class="fm-foot">Fluid Mechanics<strong>11.7</strong></footer>
</div>

<details class="fm-source-note" markdown="1">
<summary>Source notes: corrected formulas and assumptions</summary>

**Submerged fraction.** The printed density ratio is reversed. From $V_{\mathrm{in}}\rho_lg=V\rho_sg$, the correct relation is $V_{\mathrm{in}}/V=\rho_s/\rho_l$. Here $\rho_l$ is liquid density and $\rho_s$ is the object’s average density. For an object less dense than the liquid, the buoyant force exceeds its weight while it is completely submerged; after it rises and floats, the smaller displaced volume makes $F_B=mg$.

**Most Valuable Point.** Independence from depth assumes a liquid of uniform density and a fixed displaced volume. The hollow sphere must exclude liquid from its cavity, and all three objects must be fully immersed and exposed to surrounding liquid, without a sealed contact with the bottom. The diagram shows them clear of the base to make this assumption explicit.

**Illustration 7.** The scan mixes up its volume symbols in the prose. The displayed calculation consistently uses $V_0$ for total iceberg volume and $V$ for visible volume. Therefore $(V_0-V)$ is submerged, and the visible fraction is $1-920/1025=105/1025\approx0.10244$, about $10.2\%$.

**Illustration 8.** The problem gives 221 gm in water, but the solution prints 211 in the subtraction. Use $264-221=43$, not $264-211=53$. The denominator’s printed $\sigma$ denotes water density $\rho_w=1\ \mathrm{g/cm^3}$. Neglecting air buoyancy, the external displaced volume is $43\ \mathrm{cm^3}$, the copper volume is $264/8.8=30\ \mathrm{cm^3}$, and the cavity volume is $13\ \mathrm{cm^3}$. This intended answer assumes the cavity is sealed so water cannot enter. The quoted weights in grams are balance readings (gram-weight equivalents), rather than SI force units.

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

.fm-page-117 .fm-brand { text-align: right; }
.fm-page-117 .fm-box h3 { width: fit-content; padding-right: 1em; }
.fm-page-117 .fm-fig { width: 66%; }

.pcm-phyph3-sheet.fm-sheet .fm-solution { clear: both; font-size: 1.85cqw; margin: .6em 0 1em; border: 1px solid #b8bec6; border-radius: 4px; background: #f7f9fc; }
.pcm-phyph3-sheet.fm-sheet .fm-solution summary { cursor: pointer; padding: .4em .5em; font-weight: bold; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body { padding: 0 .6em .5em; }
.pcm-phyph3-sheet.fm-sheet .fm-solution-body p { margin: .45em 0; }
.fm-section-rule { border-top: 3px solid #555; margin: 1em 0; }
@media(max-width:600px) { .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 3.6cqw; } }

/* These two pages must retain reading width beside the mobile site controls. */
@media(max-width:600px) {
 .main:has(.fm-page-117) { margin-left: 32px !important; margin-right: 0 !important; width: auto !important; }
 body:has(.fm-page-117) .pcm-ipe-toc { display: none !important; }
 .pcm-phyph3-sheet.fm-sheet p, .pcm-phyph3-sheet.fm-sheet li, .pcm-phyph3-sheet.fm-sheet .fm-solution { font-size: 4.2cqw !important; }
 .pcm-phyph3-sheet.fm-sheet mjx-container[display="true"] { font-size: 4.2cqw !important; }
}

.fm-page-117 .fm-brand { text-align: right; }
.fm-page-117 .fm-valuable { border: 1px solid #666; padding: .5em; margin: .8em 0; }
.pcm-phyph3-sheet.fm-page-117 .fm-valuable h3 { text-align: center; color: white !important; background: #666; padding: .3em; margin: -.5em -.5em .5em; }
.fm-page-117 .fm-fig { width: 83%; }
.fm-page-117 .fm-wide { width: 100%; }
</style>

{% include pcm_phyph3_typed_foot.html %}
