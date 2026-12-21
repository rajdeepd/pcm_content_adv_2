---
layout: default
title: "Typed 11.23"
book_page: "11.23"
scan: 145
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-2, questions 4–11 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=145 book_page="11.23" chapter="Fluid Mechanics · Exercise-2" %}

<div class="pcm-phyph3-sheet ex145">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**4.** You are studying for an exam on the eight floor of your luxurious apartment building. You look out from the window and notice that one of your neighbours is giving a party on the ground-floor terrace and has placed a huge punch bowl full of an interesting looking beverage (specific gravity 1) directly below your window. You quickly string together 80 drinking straws to form a giant straw that can reach the punch bowl 80 feet below. You dip the straw into the punch and begin to suck. When you use a single drinking straw to drink something, it takes you 0.1 seconds to raise the liquid to your lips. But when you use this giant drinking straw,

<div class="ex-options ex-options-long" markdown="1">

(a) you find that you can’t raise the liquid to your lips no matter how hard you try.

(b) it takes you 8 seconds to raise the liquid to your lips.

(c) it takes you 800 seconds to raise the liquid to your lips.

(d) it takes you 640 seconds to raise the liquid to your lips.

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 4</summary>
<div class="notebook-explain-body" markdown="1">

Suction reduces the air pressure at the top of the straw. Atmospheric pressure on the bowl pushes the beverage up. For a stationary column of height $H$,

$$P_{\mathrm{atm}}-P_{\mathrm{top}}=\rho gH.$$

Even with an ideal vacuum at the top, $P_{\mathrm{top}}=0$, the maximum height is

$$H_{\max}=\frac{P_{\mathrm{atm}}}{\rho g}\approx\frac{1.01\times10^5}{1000(9.8)}\approx10.3\,\mathrm m\approx34\,\mathrm{ft}.$$

The required rise is $80\,\mathrm{ft}\approx24.4\,\mathrm m$, far above this limit. Actual suction, vapour formation and flow resistance reduce the achievable height further.

**Answer: (a), the beverage cannot reach your lips by suction.** The 0.1 s observation cannot be scaled to overcome the atmospheric-pressure limit.

</div>
</details>

**5.** A U-tube of uniform cross-section is partially filled with a liquid I. Another liquid II which does not mix with liquid I is poured into one side. It is found that the liquid levels of the two sides of the tube are the same, while the level of liquid I has risen by 2 cm. If the specific gravity of liquid I is 1.1, the specific gravity of liquid II must be:

<div class="ex-options" markdown="1">

(a) 1.12

(b) 1.1

(c) 1.05

(d) 1.0

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 5</summary>
<div class="notebook-explain-body" markdown="1">

Let the initial level of liquid I be $z=0$. Uniform cross-section and conservation of its volume mean that a 2 cm rise in one arm is accompanied by a 2 cm fall of its interface in the other arm.

The final free surfaces are stated to be level. Each is therefore 4 cm above the liquid-I/liquid-II interface. Compare pressures at the interface level in the connected liquid I:

$$P_{\mathrm{atm}}+\rho_Ig(4\,\mathrm{cm})
=P_{\mathrm{atm}}+\rho_{II}g(4\,\mathrm{cm}).$$

Hence $\rho_{II}=\rho_I$, so

$$\boxed{\mathrm{SG}_{II}=1.1}.$$

**Answer: (b).** Immiscible liquids can have equal densities. Equal final surface heights, not the numerical 2 cm rise, determines the density equality.

</div>
</details>

**6.** In the figure, the cross-sectional area of the smaller tube is $a$ and that of the larger tube is $2a$. A block of mass $m$ is kept in the smaller tube having the same base area $a$ as that of the tube. The difference between water levels of the two tubes is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-23-q6.svg" alt="Connected water columns: wide left arm area 2a, narrow right arm area a supporting piston mass m; level difference h.">

<div class="ex-options" markdown="1">

(a) $\frac{P_0}{\rho g}+\frac{m}{a\rho}$

(b) $\frac{P_0}{\rho g}+\frac{m}{2a\rho}$

(c) $\frac{m}{a\rho}$

(d) $\frac{m}{2\rho a}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 6</summary>
<div class="notebook-explain-body" markdown="1">

Treat the close-fitting block as a frictionless piston resting on the water in the narrow arm, with negligible leakage. The atmospheric pressure above it is $P_0$. Vertical equilibrium of the block gives

$$P_Aa=P_0a+mg\quad\Rightarrow\quad P_A=P_0+\frac{mg}{a}.$$

The open surface in the wide arm is at pressure $P_0$. At a depth $h$ below that surface, in the same connected water,

$$P_A=P_0+\rho gh.$$

Equating and cancelling $P_0$,

$$\rho gh=\frac{mg}{a}\quad\Rightarrow\quad\boxed{h=\frac{m}{a\rho}}.$$

**Answer: (c).** The wide arm's area affects the individual level shifts but not their final difference. Atmospheric pressure acts on both sides of the balance and cancels.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

## Variation of Pressure in a Fluid in an Accelerated Container

**7.** A U-tube of base length $l$ filled with same volume of two liquids of densities $\rho$ and $2\rho$ is moving with an acceleration $a$ on the horizontal plane as shown in the figure. If the height difference between the two surfaces (open to atmosphere) becomes zero, then the height $h$ is given by:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-23-q7.svg" alt="U-tube accelerating right with equal surface heights h; denser liquid 2rho on left and lighter rho on right, base length l.">

<div class="ex-options" markdown="1">

(a) $\frac{a}{2g}l$

(b) $\frac{3a}{2g}l$

(c) $\frac agl$

(d) $\frac{2a}{3g}l$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 7</summary>
<div class="notebook-explain-body" markdown="1">

In the accelerating frame, pressure increases downwards and towards the left:

$$dp=-\rho a\,dx-\rho g\,dz.$$

For equal-height free surfaces with acceleration rightwards, the denser liquid must be in the **left** arm and the lighter liquid in the right. Equal volumes in a uniform tube, together with equal arm heights $h$, put the interface at the midpoint of the base.

Starting from the left free surface at pressure $P_0$, descend through height $h$ in liquid $2\rho$, then move right by $l/2$ to the interface:

$$P_I=P_0+2\rho gh-2\rho a\frac l2.$$

Starting from the right free surface, descend through $h$ in liquid $\rho$, then move left by $l/2$:

$$P_I=P_0+\rho gh+\rho a\frac l2.$$

Equating,

$$2\rho gh-\rho al=\rho gh+\frac12\rho al,$$

so

$$\boxed{h=\frac{3al}{2g}}.$$

**Answer: (b).** The scan does not label the two densities on the arms; the stated equal-height equilibrium fixes their required left/right order.

</div>
</details>

**8.** The minimum horizontal acceleration of the container so that the pressure at point $A$ of the container becomes atmospheric is (the tank is of sufficient height)

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-23-q8.svg" alt="Tank with liquid depth 2 m and width 3 m accelerates right; point A at bottom-right corner.">

<div class="ex-options" markdown="1">

(a) $\frac32g$

(b) $\frac43g$

(c) $\frac42g$

(d) $\frac34g$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 8</summary>
<div class="notebook-explain-body" markdown="1">

For a tank accelerating rightwards, its free surface slopes downwards to the right:

$$\frac{dz}{dx}=-\frac ag.$$

Point $A$ is at the bottom-right corner. Its pressure first becomes atmospheric when the tilted free surface just reaches that corner. Until then the bottom stays wetted, so conservation of liquid volume keeps the average height equal to the original 2 m.

At the threshold, the liquid cross-section is triangular: right depth 0, left depth $H_L$. Thus

$$\frac{H_L+0}{2}=2\quad\Rightarrow\quad H_L=4\,\mathrm m.$$

Across the 3 m width, the slope is $4/3$, giving

$$\frac{a_{\min}}g=\frac43\quad\Rightarrow\quad\boxed{a_{\min}=\frac43g}.$$

**Answer: (b).** The sufficient-height condition ensures the 4 m depth at the left does not cause spilling.

</div>
</details>

**9.** An open tank 10 m long and 2 m deep is filled up to 1.5 m height of oil of specific gravity 0.82. The tank is uniformly accelerated along its length from rest to a speed of 20 m/s horizontally. The shortest time in which the speed may be attained without spilling any oil is:

<div class="ex-options" markdown="1">

(a) 20 s

(b) 18 s

(c) 10 s

(d) 5 s

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 9</summary>
<div class="notebook-explain-body" markdown="1">

In the usual settled-surface model, acceleration along the tank's length produces an end-to-end height difference

$$\Delta h=\frac{aL}{g}.$$

The average oil depth remains 1.5 m. Each end changes by $\Delta h/2$. To avoid spilling over the 2 m wall, the higher end may rise at most $2-1.5=0.5\,\mathrm m$. Thus

$$\frac{\Delta h}{2}\le0.5,\qquad \Delta h\le1\,\mathrm m.$$

With $L=10\,\mathrm m$,

$$a_{\max}=\frac{g\Delta h}{L}=\frac g{10}=1\,\mathrm{m\,s^{-2}}$$

using $g=10\,\mathrm{m\,s^{-2}}$. Uniform acceleration from rest gives

$$t_{\min}=\frac{20}{a_{\max}}=\boxed{20\,\mathrm s}.$$

**Answer: (a).** The oil density cancels. This textbook calculation neglects transient sloshing when acceleration starts or stops.

</div>
</details>

## Archimedes’ Principle

**10.** A thin uniform rod of length $2l$ and specific gravity $3/4$ is hinged at one end to a point height $l/2$ above the surface of water, with the other end immersed. Find the inclination of the rod in equilibrium.

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-23-q10.svg" alt="Rod A–B slopes upwards right; hinge B is l/2 above water, rod intersects surface at C, inclination alpha.">

<div class="ex-options" markdown="1">

(a) $45^\circ$

(b) $30^\circ$

(c) $60^\circ$

(d) $37^\circ$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 10</summary>
<div class="notebook-explain-body" markdown="1">

Let $BC=b$ be the dry length from hinge $B$ to the water surface at $C$, and let the rod make angle $\alpha$ with the horizontal. The hinge is $l/2$ above water, so

$$b\sin\alpha=\frac l2.$$

Let the rod cross-sectional area be $S$ and water density be $\rho_w$. The rod's density is $3\rho_w/4$, so its weight is

$$W=\frac34\rho_wS(2l)g=\frac32\rho_wSlg.$$

Weight acts at the rod's midpoint, a distance $l$ from the hinge. The immersed length is $2l-b$, so buoyancy is $F_b=\rho_wS(2l-b)g$. It acts at the midpoint of the immersed segment, a distance $(2l+b)/2$ from the hinge.

Taking moments about the hinge eliminates the hinge reaction:

$$F_b\frac{2l+b}{2}\cos\alpha=Wl\cos\alpha.$$

For the inclined equilibrium, cancel common factors to obtain

$$\frac{(2l-b)(2l+b)}2=\frac32l^2,$$

$$4l^2-b^2=3l^2\quad\Rightarrow\quad b=l.$$

Then $l\sin\alpha=l/2$, giving

$$\boxed{\alpha=30^\circ}.$$

**Answer: (b).** The centre of buoyancy is the midpoint of the submerged length, not the midpoint of the whole rod.

</div>
</details>

**11.** A small solid ball is dropped from a height above the free surface of a liquid. It strikes the surface of the liquid at $t=0$. The density of the material of the ball is $500\,\mathrm{kg/m^3}$ and that of liquid is $1000\,\mathrm{kg/m^3}$. If the ball comes momentarily at rest at $t=2$ sec then initial height of the ball from surface of liquid was (neglect viscosity):

<div class="ex-options" markdown="1">

(a) 20 m

(b) 10 m

(c) 15 m

(d) 25 m

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 11</summary>
<div class="notebook-explain-body" markdown="1">

Treat the ball as small enough that the partial-entry interval is negligible. When fully submerged, buoyancy is $\rho_lVg$ upwards and weight is $\rho_bVg$ downwards. Its net upward acceleration is

$$a=\frac{(\rho_l-\rho_b)Vg}{\rho_bV}
=\left(\frac{1000}{500}-1\right)g=g.$$

Let its speed on entering the liquid be $u$ downwards. Taking downwards positive, $v=u-gt$. It first stops after 2 s, hence

$$0=u-g(2)\quad\Rightarrow\quad u=2g=20\,\mathrm{m/s}.$$

It was dropped from rest in air, so $u^2=2gH$:

$$H=\frac{20^2}{2(10)}=\boxed{20\,\mathrm m}.$$

**Answer: (a).** Viscous resistance, entry losses and the finite ball size are neglected, as intended by the small-ball idealisation.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.23</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex145 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex145 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex145 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex145 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex145 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex145 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex145 p,.pcm-phyph3-sheet.ex145 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex145 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex145 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex145 .ex-options p { margin:.12em 0!important; }
.ex145 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex145 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex145 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex145 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex145 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex145 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex145 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex145 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex145 mjx-container { font-size:100%!important; }
.ex145 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex145 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex145 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex145 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex145 { font-size:3.7cqw; }
 .ex145 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex145 p,.pcm-phyph3-sheet.ex145 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex145 h2 { font-size:4.2cqw!important; }
 .ex145 .notebook-explain { font-size:3.7cqw; }
 .ex145 .ex-title { font-size:6cqw; }
 .ex145 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex145 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex145 .ex-title { text-align:right; }
.ex145 .ex-banner { margin-top:1.5em; }
</style>

{% include pcm_phyph3_typed_foot.html %}
