---
layout: default
title: "Typed 11.22"
book_page: "11.22"
scan: 144
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics: Exercise-1 questions 56–60 and Exercise-2 questions 1–3, with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=144 book_page="11.22" chapter="Fluid Mechanics · Exercise-1 / Exercise-2" %}

<div class="pcm-phyph3-sheet ex144">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**56.** An ideal fluid flows in the pipe as shown in the figure. The pressure in the fluid at the bottom $P_2$ is the same as it is at the top $P_1$. If the velocity at the top $v_1=2\,\mathrm{m/s}$. Then the ratio of areas $A_1:A_2$ is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-22-q56.svg" alt="Pipe descends 3 m from upper section A1 to lower section A2; pressures equal, top speed 2 m/s.">

<div class="ex-options" markdown="1">

(a) $2:1$

(b) $4:1$

(c) $8:1$

(d) $4:3$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 56</summary>
<div class="notebook-explain-body" markdown="1">

Apply Bernoulli's equation between the top and bottom sections. The pressures are equal, and the upper section is 3 m higher:

$$\frac12v_1^2+gz_1=\frac12v_2^2+gz_2.$$

Taking $g=10\,\mathrm{m\,s^{-2}}$,

$$v_2^2=v_1^2+2g(z_1-z_2)=2^2+2(10)(3)=64,$$

so $v_2=8\,\mathrm{m\,s^{-1}}$. Continuity gives $A_1v_1=A_2v_2$, hence

$$\boxed{\frac{A_1}{A_2}=\frac{v_2}{v_1}=4},\qquad\boxed{A_1:A_2=4:1}.$$

**Answer: (b).** The lower section must be narrower because the fluid there moves faster.

</div>
</details>

## Velocity of Efflux

**57.** A square box of water has a small hole located in one of the bottom corners. When the box is full and sitting on a level surface, complete opening of the hole results in a flow of water with a speed $v_0$, as shown in figure (1). When the box is tilted by $45^\circ$ and half filled so that the hole is at the lowest point, now the water will flow out with a speed of:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-22-q57.svg" alt="Initially full upright square box; later rotated 45 degrees and half filled, with outlet at lowest corner.">

<div class="ex-options" markdown="1">

(a) $v_0$

(b) $v_0/2$

(c) $v_0/\sqrt2$

(d) $v_0/\sqrt[4]2$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 57</summary>
<div class="notebook-explain-body" markdown="1">

Let the square's side be $a$, with uniform breadth perpendicular to the figure. In the full upright box, the hole is a depth $a$ below the surface, so Torricelli's law gives

$$v_0=\sqrt{2ga}.$$

After a $45^\circ$ tilt, the square appears as a diamond. Half the volume occupies the lower triangular half, so the free surface passes through the side corners. The vertical distance from this surface to the lowest corner is half the diagonal:

$$h=\frac{a\sqrt2}{2}=\frac a{\sqrt2}.$$

Therefore

$$\frac v{v_0}=\sqrt{\frac ha}=\sqrt{\frac1{\sqrt2}}=\frac1{\sqrt[4]2},$$

and

$$\boxed{v=\frac{v_0}{\sqrt[4]2}}.$$

**Answer: (d).** Efflux speed depends on the vertical head, rather than the remaining water volume directly. The hole is assumed small compared with the tank cross-section.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**58.** A tank is filled with water up to height $H$. Water is allowed to come out of a hole $P$ in one of the walls at a depth $D$ below the surface of water as shown in the figure. Express the horizontal distance $x$ in terms of $H$ and $D$:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-22-q58.svg" alt="Water depth H, side hole P at depth D, horizontal jet landing distance x from tank.">

<div class="ex-options ex-options-long" markdown="1">

(a) $x=\sqrt{D(H-D)}$

(b) $x=\sqrt{D(H-D)/2}$

(c) $x=2\sqrt{D(H-D)}$

(d) $x=4\sqrt{D(H-D)}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 58</summary>
<div class="notebook-explain-body" markdown="1">

The hole is at depth $D$ below the surface, so its horizontal exit speed is

$$v=\sqrt{2gD}.$$

Its height above the ground is $H-D$. Since the initial vertical velocity is zero, the fall time satisfies

$$H-D=\frac12gt^2,\qquad t=\sqrt{\frac{2(H-D)}g}.$$

The horizontal range is therefore

$$x=vt=\sqrt{2gD}\sqrt{\frac{2(H-D)}g}=\boxed{2\sqrt{D(H-D)}}.$$

**Answer: (c).** This assumes negligible losses and a water surface moving slowly compared with the exit speed. The formula is symmetric in $D$ and $H-D$ and is largest at $D=H/2$, where $x=H$.

</div>
</details>

**59.** Water contained in a tank flows through an orifice of a diameter 2 cm, under a constant pressure difference of 10 cm of water column. The rate of flow of water through the orifice is:

<div class="ex-options" markdown="1">

(a) 44 cc/s

(b) 4.4 cc/s

(c) 444 cc/s

(d) 4400 cc/s

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 59</summary>
<div class="notebook-explain-body" markdown="1">

A pressure difference equivalent to a water head $h=10\,\mathrm{cm}=0.10\,\mathrm m$ gives ideal exit speed

$$v=\sqrt{\frac{2\Delta p}{\rho}}=\sqrt{2gh}.$$

Using $g=9.8\,\mathrm{m\,s^{-2}}$, $v=\sqrt{1.96}=1.4\,\mathrm{m\,s^{-1}}$. The orifice radius is $r=1\,\mathrm{cm}=0.01\,\mathrm m$, so

$$Q=\pi r^2v=\pi(0.01)^2(1.4)\approx4.40\times10^{-4}\,\mathrm{m^3/s}.$$

Since $1\,\mathrm{m^3}=10^6\,\mathrm{cm^3}$,

$$\boxed{Q\approx440\,\mathrm{cm^3/s}}.$$

Using the common approximation $g=10\,\mathrm{m\,s^{-2}}$ gives $Q\approx444\,\mathrm{cm^3/s}$.

**Answer: (c), approximately 444 cc/s.** The calculation assumes ideal discharge, with discharge coefficient equal to 1; a real orifice generally has a smaller flow rate.

</div>
</details>

**60.** A hole is made at the bottom of a tank filled with water (density $=10^3\,\mathrm{kg/m^3}$). If the total pressure at the bottom of the tank is 3 atm $(1\,\mathrm{atm}=10^5\,\mathrm{N/m^2})$, then the velocity of efflux is:

<div class="ex-options" markdown="1">

(a) $\sqrt{400}\,\mathrm{m/s}$

(b) $\sqrt{200}\,\mathrm{m/s}$

(c) $\sqrt{600}\,\mathrm{m/s}$

(d) $\sqrt{500}\,\mathrm{m/s}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 60</summary>
<div class="notebook-explain-body" markdown="1">

The quoted total pressure is absolute pressure. Water exits into the atmosphere at 1 atm, so the pressure difference driving the flow is

$$\Delta p=(3-1)\,\mathrm{atm}=2\times10^5\,\mathrm{Pa}.$$

For a small hole in a large tank, Bernoulli's equation gives

$$\frac12\rho v^2=\Delta p.$$

Thus

$$v=\sqrt{\frac{2(2\times10^5)}{10^3}}=\boxed{\sqrt{400}=20\,\mathrm{m/s}}.$$

**Answer: (a).** Using all 3 atm would incorrectly include the atmospheric pressure acting at the outlet.

</div>
</details>

</div>
</div>

<div class="ex-banner">EXERCISE – 2</div>
<div class="ex-cols">
<div class="ex-col" markdown="1">

## Variation of Pressure in a Static Fluid

**1.** To what height $(h)$ should a cylindrical vessel of radius $(R)$ be filled with a homogeneous liquid to make the force with which the liquid presses on the curved side wall of the vessel equal to the force exerted by the liquid on the bottom of the vessel?

<div class="ex-options" markdown="1">

(a) $h=R$

(b) $h=\sqrt2R$

(c) $h=R/2$

(d) $h=2R$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 1 — Exercise 2</summary>
<div class="notebook-explain-body" markdown="1">

Use gauge pressure, ignoring the atmospheric pressure common to the surroundings. At depth $y$ below the free surface, $p=\rho gy$. A horizontal strip of curved wall of height $dy$ has area $dA=2\pi R\,dy$. The sum of the magnitudes of pressure forces on the curved wall is

$$F_{\mathrm{wall}}=\int_0^h p\,dA
=\int_0^h\rho gy(2\pi R)\,dy
=\pi R\rho gh^2.$$

The bottom is at uniform depth $h$, so

$$F_{\mathrm{bottom}}=(\rho gh)(\pi R^2).$$

Equating these for a nonzero fill height,

$$\pi R\rho gh^2=\pi R^2\rho gh\quad\Rightarrow\quad\boxed{h=R}.$$

**Answer: (a).** The intended “force on the curved wall” is the scalar sum of local force magnitudes. The **net vector force** on the full cylindrical side wall is zero by symmetry; opposite horizontal pressure forces cancel, so it cannot equal the nonzero bottom force in that sense.

</div>
</details>

**2.** A vessel contains non-homogeneous liquid whose density $\rho$ increases linearly with depth $h$. Which of the following graphs best depicts the variation of liquid pressure $p$ with depth $h$?

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-22-qe2-2.svg" alt="Four pressure versus depth graphs: a straight line, b convex increasing curve, c concave increasing curve, d S-shaped curve.">

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 2 — Exercise 2</summary>
<div class="notebook-explain-body" markdown="1">

Let the density at depth $h$ be

$$\rho(h)=\rho_0+kh,\qquad k>0.$$

Hydrostatic equilibrium requires $dp/dh=\rho(h)g$. Integrating from the surface,

$$p(h)-p(0)=\int_0^h(\rho_0+ky)g\,dy
=\rho_0gh+\frac12kgh^2.$$

Thus pressure increases with depth and the slope itself increases:

$$\frac{d^2p}{dh^2}=kg>0.$$

**Answer: (b), the upward-curving (convex) graph.** The plotted pressure is understood as gauge pressure. A nonzero surface density gives a nonzero initial slope; the essential feature of the option is its increasing slope, not the exact tangent drawn at the origin.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**3.** A small uniform tube is bent into a circular tube of radius $R$ and kept in the vertical plane. Equal volumes of two liquids of densities $\rho$ and $\sigma$ $(\rho>\sigma)$ fill half of the tube as shown. $\theta$ is the angle which the radius passing through the interface makes with the vertical. The value of $\theta$ is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-22-qe2-3.svg" alt="Circular tube: denser liquid rho on lower left and lighter sigma on right; interface radius tilted theta from downward vertical.">

<div class="ex-options ex-options-long" markdown="1">

(a) $\theta=\tan^{-1}\left(\frac{\rho-\sigma}{\rho+\sigma}\right)$

(b) $\theta=\tan^{-1}\left(\frac{\sigma-\rho}{\sigma+\rho}\right)$

(c) $\theta=\tan^{-1}\left(\frac{\rho}{\rho+\sigma}\right)$

(d) $\theta=\tan^{-1}\left(\frac{\rho}{\rho-\sigma}\right)$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 3 — Exercise 2</summary>
<div class="notebook-explain-body" markdown="1">

The uniform tube has constant cross-section. Half the circumference is occupied by liquid, and each liquid has the same volume, so each occupies one quarter of the circle: an arc of $90^\circ$.

Let the common interface be $I$. Take the centre as $z=0$ and height positive upwards. The interface radius makes angle $\theta$ to the downward vertical, as shown, so

$$z_I=-R\cos\theta.$$

The free ends of the denser and lighter columns are each $90^\circ$ away from $I$. Their heights are respectively

$$z_\rho=-R\sin\theta,\qquad z_\sigma=R\sin\theta.$$

Both free ends are exposed to the same air pressure $p_0$. Calculating the interface pressure from each side gives

$$p_I=p_0+\rho gR(\cos\theta-\sin\theta),$$

$$p_I=p_0+\sigma gR(\cos\theta+\sin\theta).$$

Equate and collect terms:

$$(\rho-\sigma)\cos\theta=(\rho+\sigma)\sin\theta.$$

Therefore

$$\boxed{\theta=\tan^{-1}\left(\frac{\rho-\sigma}{\rho+\sigma}\right)}.$$

**Answer: (a).** Since $\rho>\sigma$, $0<\theta<45^\circ$. Equal densities would give $\theta=0$, consistent with symmetry. The liquids are assumed immiscible and capillary pressure differences negligible.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.22</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex144 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex144 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex144 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex144 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex144 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex144 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex144 p,.pcm-phyph3-sheet.ex144 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex144 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex144 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex144 .ex-options p { margin:.12em 0!important; }
.ex144 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex144 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex144 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex144 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex144 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex144 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex144 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex144 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex144 mjx-container { font-size:100%!important; }
.ex144 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex144 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex144 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex144 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex144 { font-size:3.7cqw; }
 .ex144 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex144 p,.pcm-phyph3-sheet.ex144 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex144 h2 { font-size:4.2cqw!important; }
 .ex144 .notebook-explain { font-size:3.7cqw; }
 .ex144 .ex-title { font-size:6cqw; }
 .ex144 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex144 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex144 .ex-title { text-align:left; }
.ex144 .ex-banner { margin-top:1.5em; }
</style>

{% include pcm_phyph3_typed_foot.html %}
