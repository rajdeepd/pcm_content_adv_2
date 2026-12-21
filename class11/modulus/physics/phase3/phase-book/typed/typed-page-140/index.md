---
layout: default
title: "Typed 11.18"
book_page: "11.18"
scan: 140
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-1, questions 12–22 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=140 book_page="11.18" chapter="Fluid Mechanics · Exercise-1" %}

<div class="pcm-phyph3-sheet ex140">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**12.** An open water tanker moving on a horizontal straight road has a cubical block of cork floating over its surface. If the tanker has an acceleration of $a$ as shown in the figure, the acceleration of the cork with respect to container is (ignore viscosity)

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-18-q12.svg" alt="Cork floating on a surface tilted down towards the right in a tanker accelerating rightwards.">

<div class="ex-options" markdown="1">

(a) Zero

(b) $a^2/g$

(c) $\frac ag\sqrt{g^2-a^2}$

(d) $a$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 12</summary>
<div class="notebook-explain-body" markdown="1">

Consider the settled state shown, where the liquid surface is tilted and the cork floats on it. In the tanker frame, effective gravity is

$$\vec g_{\mathrm{eff}}=-a\hat i-g\hat j.$$

If $V_d$ is the displaced water volume, the buoyant force is $-\rho_wV_d\vec g_{\mathrm{eff}}$. Floating equilibrium requires $\rho_wV_d=m$, so buoyancy balances the cork's weight and pseudo-force:

$$\vec F_{\mathrm{net,\ tanker}}=m\vec g_{\mathrm{eff}}-\rho_wV_d\vec g_{\mathrm{eff}}=0.$$

Thus the cork stays at rest relative to the tanker, even without viscous drag. Its acceleration in the ground frame is $a$ rightwards.

**Answer: (a), zero acceleration relative to the tanker.** This uses the established tilted-surface equilibrium depicted in the question.

</div>
</details>

**13.** A liquid is kept in a cylindrical vessel which is rotated along its axis. The liquid rises at the side. If the radius of the vessel is 5 cm and the speed of rotation is 4 rev/s, then the difference in the height of the liquid at the centre of the vessel and at its sides is

<div class="ex-options" markdown="1">

(a) 8 cm

(b) 2 cm

(c) 40 cm

(d) 4 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 13</summary>
<div class="notebook-explain-body" markdown="1">

For steady rotation, the free surface obeys $g\,dz=\omega^2r\,dr$, giving

$$\Delta h=\frac{\omega^2R^2}{2g}.$$

Here $R=5\,\mathrm{cm}=0.05\,\mathrm m$ and $\omega=2\pi f=8\pi\,\mathrm{rad\,s^{-1}}$:

$$\Delta h=\frac{(8\pi)^2(0.05)^2}{2(10)}\approx0.08\,\mathrm m=\boxed{8\,\mathrm{cm}}.$$

**Answer: (a).** Doubling the rotation frequency from Question 11 makes the height difference four times as large.

</div>
</details>

**14.** When at rest, a liquid stands at the same level in the tubes as shown in the figure. But as indicated, a height difference $h$ occurs when the system is given an acceleration $a$ towards the right. Then $P_A-P_B$ is equal to

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-18-q14.svg" alt="U-tube accelerating right: left liquid surface is h higher; A and B are level, separated by L.">

<div class="ex-options" markdown="1">

(a) $\rho gh$

(b) $\rho La$

(c) $-\rho La$

(d) Both (a) and (b)

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 14</summary>
<div class="notebook-explain-body" markdown="1">

Both free surfaces are at atmospheric pressure. Points $A$ and $B$ are at the same height, but the liquid column above $A$ is taller by $h$. Vertical hydrostatics therefore gives

$$P_A-P_B=\rho gh.$$

In the frame accelerating rightwards, $\partial P/\partial x=-\rho a$. Across the horizontal separation $L$,

$$P_A-P_B=\rho aL.$$

Consequently $gh=aL$, and

$$\boxed{P_A-P_B=\rho gh=\rho La}.$$

**Answer: (d), both (a) and (b).** The pressure is higher at the left-hand point $A$.

</div>
</details>

**15.** A sealed tank containing a liquid of density $\rho$ moves with horizontal acceleration $a$ as shown in the figure. The difference in pressure between two points $A$ and $B$ will be

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-18-q15.svg" alt="Tank accelerating right; B is h below and l left of A; C is directly above B and level with A.">

<div class="ex-options" markdown="1">

(a) $h\rho g$

(b) $l\rho g$

(c) $h\rho g-l\rho a$

(d) $h\rho g+l\rho a$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 15</summary>
<div class="notebook-explain-body" markdown="1">

In the frame of the tank, pressure increases leftwards and downwards. Let $C$ lie directly above $B$ and level with $A$, as in the diagram.

Moving left from $A$ to $C$ through distance $l$ gives $P_C-P_A=\rho al$. Moving down from $C$ to $B$ through height $h$ gives $P_B-P_C=\rho gh$. Adding,

$$\boxed{P_B-P_A=\rho al+\rho gh}.$$

**Answer: (d).** This is the positive pressure difference; if written in the reverse order, $P_A-P_B=-(\rho al+\rho gh)$.

</div>
</details>

**16.** A U-tube of length $L$ (see figure) contains liquid and is vertical. It is mounted on a horizontal turn table rotating with an angular speed $\omega$ about one of its arms as shown in the figure. The difference in heights $(h)$ between the liquid columns in two vertical arms is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-18-q16.svg" alt="U-tube rotating about its left arm; arm separation L; outer surface h higher.">

<div class="ex-options" markdown="1">

(a) $\omega^2L^2/(2g)$

(b) $\omega^2L^2/g$

(c) $2\omega^2L^2/g$

(d) $\omega^2L^2/(4g)$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 16</summary>
<div class="notebook-explain-body" markdown="1">

The left arm is on the rotation axis, $r=0$, and the right arm is at $r=L$. In steady rotation,

$$dP=\rho\omega^2r\,dr-\rho g\,dz.$$

Both free surfaces are at atmospheric pressure. Integrating between them, with the outer surface higher by $h$,

$$0=\int_0^L\rho\omega^2r\,dr-\rho gh
=\frac12\rho\omega^2L^2-\rho gh.$$

Therefore

$$\boxed{h=\frac{\omega^2L^2}{2g}}.$$

**Answer: (a).** Here $L$ is the radial separation of the two arms, as labelled in the figure.

</div>
</details>


</div>
<div class="ex-col" markdown="1">

## Archimedes’ Principle

**17.** The density of ice is $x$ gm/cc and that of water is $y$ gm/cc. What is the change in volume in cc, when $m$ gm of ice melts?

<div class="ex-options" markdown="1">

(a) $M(y-x)$

(b) $(y-x)/m$

(c) $mxy(x-y)$

(d) $m(1/y-1/x)$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 17</summary>
<div class="notebook-explain-body" markdown="1">

Mass is conserved during melting. Using volume $=$ mass/density,

$$V_{\mathrm{ice}}=\frac{m}{x},\qquad V_{\mathrm{water}}=\frac{m}{y}.$$

The signed change, final minus initial, is

$$\boxed{\Delta V=m\left(\frac1y-\frac1x\right)\,\mathrm{cm^3}}.$$

**Answer: (d).** For ordinary ice and water, $y>x$, so the volume decreases. The magnitude of the decrease is $m(1/x-1/y)$.

</div>
</details>

**18.** The reading of a spring balance when a block is suspended from it in air is 60 newton. This reading is changed to 40 newton when the block is fully submerged in water. The specific gravity of the block must be therefore:

<div class="ex-options" markdown="1">

(a) 3

(b) 2

(c) 6

(d) $3/2$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 18</summary>
<div class="notebook-explain-body" markdown="1">

The actual weight is approximately $W=60\,\mathrm N$, neglecting air buoyancy. The loss of apparent weight in water equals the buoyant force:

$$F_b=60-40=20\,\mathrm N.$$

For the fully submerged block, $W=\rho_bVg$ and $F_b=\rho_wVg$. Thus its specific gravity is

$$\frac{\rho_b}{\rho_w}=\frac{W}{F_b}=\frac{60}{20}=\boxed{3}.$$

**Answer: (a).** Use the loss of weight, not the submerged reading, in the denominator.

</div>
</details>

**19.** A block of volume $V$ and of density $\sigma_b$ is placed in liquid of density $\sigma_l$ $(\sigma_l>\sigma_b)$, then block is moved upward upto a height $h$ and it is still in liquid. The increase in gravitational potential energy of the block is:

<div class="ex-options" markdown="1">

(a) $\sigma_bVgh$

(b) $(\sigma_b+\sigma_l)Vgh$

(c) $(\sigma_b-\sigma_l)Vgh$

(d) none of these

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 19</summary>
<div class="notebook-explain-body" markdown="1">

The question asks for the gravitational potential energy of the **block**. Its mass is $m=\sigma_bV$, so raising its centre of mass by $h$ gives

$$\boxed{\Delta U_{\mathrm{block}}=mgh=\sigma_bVgh}.$$

**Answer: (a).** Buoyancy does not change the block's gravitational potential-energy formula. For comparison, if it is moved quasistatically while fully submerged, the external work is $(\sigma_b-\sigma_l)Vgh$; that includes the effect of work done by the liquid and is a different quantity.

</div>
</details>

**20.** A block of steel of size $5\,\mathrm{cm}\times5\,\mathrm{cm}\times5\,\mathrm{cm}$ is weighed in water. If the relative density of steel is 7. Its apparent weight is:

<div class="ex-options" markdown="1">

(a) $6\times5\times5\times5\,\mathrm{gf}$

(b) $4\times4\times4\times7\,\mathrm{gf}$

(c) $5\times5\times5\times7\,\mathrm{gf}$

(d) $4\times4\times4\times6\,\mathrm{gf}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 20</summary>
<div class="notebook-explain-body" markdown="1">

The cube's volume is

$$V=5\times5\times5=125\,\mathrm{cm^3}.$$

Steel has density $7\,\mathrm{g\,cm^{-3}}$, so its actual weight is $7\times125\,\mathrm{gf}$. It displaces $125\,\mathrm{cm^3}$ of water, giving buoyancy $125\,\mathrm{gf}$. Therefore

$$W_{\mathrm{app}}=(7-1)125=\boxed{750\,\mathrm{gf}}.$$

**Answer: (a), $6\times5\times5\times5\,\mathrm{gf}$.** The unit gf means gram-force.

</div>
</details>

**21.** A metallic sphere floats in an immersible mixture of water $(\rho_w=10^3\,\mathrm{kg/m^3})$ and a liquid $(\rho_L=13.5\times10^3\,\mathrm{kg/m^3})$ with $(1/5)$th portion by volume in the liquid and remaining in water. The density of the metal is:

<div class="ex-options" markdown="1">

(a) $4.5\times10^3\,\mathrm{kg/m^3}$

(b) $4.0\times10^3\,\mathrm{kg/m^3}$

(c) $3.5\times10^3\,\mathrm{kg/m^3}$

(d) $1.9\times10^3\,\mathrm{kg/m^3}$

</div>

*Source wording note: “immersible mixture” is printed in the scan; the arrangement describes two immiscible liquid layers.*

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 21</summary>
<div class="notebook-explain-body" markdown="1">

Let the sphere's total volume be $V$ and density be $\rho_m$. One fifth of its volume displaces the denser liquid and four fifths displaces water. Floating equilibrium gives

$$\rho_mVg=\rho_L\frac V5g+\rho_w\frac{4V}{5}g.$$

Cancel $Vg$:

$$\rho_m=\frac{13.5\times10^3}{5}+\frac{4\times10^3}{5}
=\boxed{3.5\times10^3\,\mathrm{kg\,m^{-3}}}.$$

**Answer: (c).** The density is a displaced-volume-weighted average of the two liquid densities.

</div>
</details>

**22.** A block of silver of mass 4 kg hanging from a string is immersed in a liquid of relative density 0.72. If relative density of silver is 10, then tension in the string will be: [Take $g=10\,\mathrm{m/s^2}$.]

<div class="ex-options" markdown="1">

(a) 37.12 N

(b) 42 N

(c) 73 N

(d) 21 N

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 22</summary>
<div class="notebook-explain-body" markdown="1">

For the fully immersed silver block, tension plus buoyancy balances weight:

$$T+\rho_LVg=mg,\qquad V=\frac{m}{\rho_s}.$$

Hence

$$T=mg\left(1-\frac{\rho_L}{\rho_s}\right).$$

The density ratio equals the ratio of relative densities, $\rho_L/\rho_s=0.72/10$. Thus

$$T=4(10)\left(1-\frac{0.72}{10}\right)=40(0.928)=\boxed{37.12\,\mathrm N}.$$

**Answer: (a).** The tension is less than the actual weight $40\,\mathrm N$ because the liquid provides an upward buoyant force.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.18</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex140 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex140 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex140 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex140 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex140 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex140 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex140 p,.pcm-phyph3-sheet.ex140 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex140 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex140 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex140 .ex-options p { margin:.12em 0!important; }
.ex140 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex140 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex140 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex140 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex140 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex140 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex140 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex140 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex140 mjx-container { font-size:100%!important; }
.ex140 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex140 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex140 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex140 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex140 { font-size:3.7cqw; }
 .ex140 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex140 p,.pcm-phyph3-sheet.ex140 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex140 h2 { font-size:4.2cqw!important; }
 .ex140 .notebook-explain { font-size:3.7cqw; }
 .ex140 .ex-title { font-size:6cqw; }
 .ex140 .ex-banner { width:45%; font-size:3.8cqw; }
}
</style>

{% include pcm_phyph3_typed_foot.html %}
