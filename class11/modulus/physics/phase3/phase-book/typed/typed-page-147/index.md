---
layout: default
title: "Typed 11.25"
book_page: "11.25"
scan: 147
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-2, questions 24–33 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=147 book_page="11.25" chapter="Fluid Mechanics · Exercise-2" %}

<div class="pcm-phyph3-sheet ex147">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

## Ideal Fluid Flow, Equation of Continuity

**24.** The cylindrical tube of a spray pump has a radius $R$, one end of which has $n$ fine holes, each of radius $r$. If the speed of flow of the liquid in the tube is $v$, the speed of ejection of the liquid through the hole is:

<div class="ex-options" markdown="1">

(a) $\frac vn\left(\frac Rr\right)$

(b) $\frac vn\left(\frac Rr\right)^{1/2}$

(c) $\frac vn\left(\frac Rr\right)^{3/2}$

(d) $\frac vn\left(\frac Rr\right)^2$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 24</summary>
<div class="notebook-explain-body" markdown="1">

Let the exit speed through each fine hole be $u$. Steady incompressible flow requires the incoming volume per second to equal the total from all $n$ holes:

$$\pi R^2v=n\pi r^2u.$$

Cancel $\pi$ and solve:

$$\boxed{u=\frac vn\left(\frac Rr\right)^2}.$$

**Answer: (d).** The total outlet area is $n\pi r^2$, and area depends on radius squared.

</div>
</details>

**25.** A fire hydrant (as shown in the figure) delivers water of density $\rho$ at a volume rate $L$. The water travels vertically upward through the hydrant and then does a $90^\circ$ turn to emerge horizontally at speed $V$. The pipe and nozzle have uniform cross-section throughout. The force exerted by the water on the corner of the hydrant is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-25-q25.svg" alt="Uniform elbow pipe turns water from upward velocity V to rightward velocity V.">

<div class="ex-options" markdown="1">

(a) $\rho VL$

(b) zero

(c) $2\rho VL$

(d) $\sqrt2\rho VL$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 25</summary>
<div class="notebook-explain-body" markdown="1">

The mass flow rate is $\dot m=\rho L$. Uniform cross-section means the inlet and outlet speed magnitudes are both $V$. Take rightwards as $x$ and upwards as $y$:

$$\vec v_{\mathrm{in}}=V\hat j,\qquad \vec v_{\mathrm{out}}=V\hat i.$$

The force needed to turn the water is its momentum change per second:

$$\vec F_{\mathrm{on\ water}}=\dot m(\vec v_{\mathrm{out}}-\vec v_{\mathrm{in}})
=\rho LV(\hat i-\hat j).$$

The water's reaction on the corner points leftwards and upwards. Its magnitude is

$$\boxed{F=\sqrt{(\rho LV)^2+(\rho LV)^2}=\sqrt2\rho LV}.$$

**Intended answer: (d).** This is the ideal momentum-turning force, neglecting the weight of fluid in the bend and separate pressure-thrust contributions. A complete engineering pipe-support load would require inlet/outlet pressures and the bend geometry.

</div>
</details>

**26.** Water is filled in an empty tank of area $10A$ through a tap of cross-sectional area $A$. The speed of water flowing out of tap is given by $v\,(\mathrm{m/s})=10\left(1-\sin\frac{\pi t}{30}\right)$ where $t$ is in seconds. The height of water level from the bottom of the tank at $t=15$ second will be:

<div class="ex-options" markdown="1">

(a) 10 m

(b) $\left(15+\frac{30}\pi\right)\,\mathrm m$

(c) $\frac54\,\mathrm m$

(d) $\left(15-\frac{30}\pi\right)\,\mathrm m$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 26</summary>
<div class="notebook-explain-body" markdown="1">

Continuity gives the rate of liquid-level rise in the tank:

$$10A\frac{dh}{dt}=Av(t).$$

Thus

$$\frac{dh}{dt}=1-\sin\frac{\pi t}{30}.$$

The tank starts empty. Integrate from $t=0$ to 15 s:

$$h(15)=\int_0^{15}\left(1-\sin\frac{\pi t}{30}\right)dt,$$

$$h(15)=\left[t+\frac{30}{\pi}\cos\frac{\pi t}{30}\right]_0^{15}
=\boxed{15-\frac{30}{\pi}\,\mathrm m}.$$

**Answer: (d).** This is approximately $5.45$ m. The speed is not constant, so the time integral is required.

</div>
</details>

## Bernoulli’s Principle and Applications

**27.** A mercury manometer is connected as shown in the figure. The difference in height $\Delta h$ is: (symbols have usual meaning).

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-25-q27.svg" alt="Inclined constant-area pipe with equal flow speeds v; two vertical manometer limbs joined by mercury U-tube; horizontal separation d and inclination theta.">

<div class="ex-options" markdown="1">

(a) $\frac{\rho d\cot\theta}{\rho_{\mathrm{Hg}}}$

(b) $\frac{\rho d\tan\theta}{\rho_{\mathrm{Hg}}}$

(c) $\frac{\rho d\sin\theta}{\rho_{\mathrm{Hg}}}$

(d) None of these

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 27</summary>
<div class="notebook-explain-body" markdown="1">

The pipe has uniform cross-section and the two arrows indicate the same speed $v$. For ideal steady flow, Bernoulli's equation therefore gives equal piezometric heads:

$$P_1+\rho gz_1=P_2+\rho gz_2,$$

$$P_1-P_2=\rho g(z_2-z_1).$$

For a differential mercury manometer with the same flowing fluid above the mercury in both limbs, hydrostatic pressure balance gives

$$P_1-P_2=\rho g(z_2-z_1)+(\rho_{\mathrm{Hg}}-\rho)g\Delta h,$$

where $\Delta h$ is signed according to the chosen limb order. Comparing the two equations,

$$(\rho_{\mathrm{Hg}}-\rho)g\Delta h=0,$$

so

$$\boxed{\Delta h=0}.$$

**Answer: (d), none of these.** The elevation difference creates a static-pressure difference, but it is exactly cancelled by the fluid-column head in the connecting limbs. The unequal mercury levels sketched in the question do not represent the ideal equal-speed equilibrium.

</div>
</details>

**28.** A large cylindrical tank has a hole of area $A$ at its bottom and water is poured into the tank through a tube of cross-sectional area $A$ ejecting water at the speed $v$. Which of the following is true?

<div class="ex-options ex-options-long" markdown="1">

(a) Water level in tank keeps on rising.

(b) No water can be stored in the tank.

(c) Water level will rise to a height $v^2/(2g)$ and then stop.

(d) The water level will be oscillating.

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 28</summary>
<div class="notebook-explain-body" markdown="1">

The inlet flow rate is $Q_{\mathrm{in}}=Av$. At liquid depth $h$, ideal efflux through the bottom hole gives

$$Q_{\mathrm{out}}=A\sqrt{2gh}.$$

The water level stops changing when inflow and outflow balance:

$$Av=A\sqrt{2gh}\quad\Rightarrow\quad\boxed{h_{\mathrm{eq}}=\frac{v^2}{2g}}.$$

**Answer: (c).** Below this height, inflow exceeds outflow and the level rises; above it, outflow exceeds inflow. In the quasi-steady draining model, an initially empty tank approaches this stable height asymptotically, rather than reaching it at an exact finite time. The tank must be tall enough to contain that level.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

## Velocity of Efflux

**29.** A rectangular vessel when full of water takes 10 minutes to be emptied through an orifice in its bottom. How much time will it take to be emptied when half filled with water?

<div class="ex-options" markdown="1">

(a) 9 minute

(b) 7 minute

(c) 5 minute

(d) 3 minute

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 29</summary>
<div class="notebook-explain-body" markdown="1">

Let the tank's uniform cross-sectional area be $S$ and the small bottom-hole area be $a$. Torricelli's law and volume conservation give

$$-S\frac{dh}{dt}=a\sqrt{2gh}.$$

Integrating from an initial depth $h_0$ to zero,

$$T(h_0)=\frac Sa\int_0^{h_0}\frac{dh}{\sqrt{2gh}}
=\frac Sa\sqrt{\frac{2h_0}{g}}.$$

Thus emptying time is proportional to the square root of initial depth. Half filled means $h_0=H/2$, so

$$T_{\mathrm{half}}=\frac{T_{\mathrm{full}}}{\sqrt2}
=\frac{10}{\sqrt2}\approx\boxed{7.07\,\mathrm{min}}.$$

**Answer: (b), approximately 7 minutes.** It is not 5 minutes because the average exit speed is lower for the half-filled tank.

</div>
</details>

**30.** A cylinder containing water stands on a table of height $H$. A small hole is punched in the side of cylinder at its base. The stream of water strikes the ground at a horizontal distance $R$ from the table. Then the depth of water in the cylinder is:

<div class="ex-options" markdown="1">

(a) $H$

(b) $R$

(c) $\sqrt{RH}$

(d) $R^2/(4H)$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 30</summary>
<div class="notebook-explain-body" markdown="1">

Let the water depth above the hole be $h$. Its horizontal exit speed is $u=\sqrt{2gh}$. The hole is at table height $H$, so the fall time to the ground is $t=\sqrt{2H/g}$.

Therefore

$$R=ut=\sqrt{2gh}\sqrt{\frac{2H}{g}}=2\sqrt{hH}.$$

Square and rearrange:

$$\boxed{h=\frac{R^2}{4H}}.$$

**Answer: (d).** The cylinder base and outlet are assumed effectively at the same height, and air resistance is neglected.

</div>
</details>

**31.** A fixed cylindrical vessel is filled with water up to height $H$. A hole is bored in the wall at a depth $h$ from the free surface of water. For maximum horizontal range $h$ is equal to:

<div class="ex-options" markdown="1">

(a) $H$

(b) $3H/4$

(c) $H/2$

(d) $H/4$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 31</summary>
<div class="notebook-explain-body" markdown="1">

For a hole at depth $h$ below the surface, the exit speed is $\sqrt{2gh}$. Its height above the floor is $H-h$, giving fall time $\sqrt{2(H-h)/g}$. Hence

$$x=2\sqrt{h(H-h)}.$$

Maximising $x$ is equivalent to maximising $x^2=4h(H-h)$. Differentiate:

$$\frac{d(x^2)}{dh}=4(H-2h)=0\quad\Rightarrow\quad\boxed{h=\frac H2}.$$

**Answer: (c).** The second derivative is negative, so this is a maximum. The hole is halfway between the surface and the floor.

</div>
</details>

**32.** A cylindrical vessel of 90 cm height is kept filled up to the brim as shown in the figure. It has four holes 1, 2, 3, 4 which are respectively at heights of 20 cm, 30 cm, 40 cm and 60 cm from the horizontal floor $PQ$. The water falling at the maximum horizontal distance from the vessel comes from

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-25-q32.svg" alt="Vessel filled to height 90 cm with holes numbered 1 to 4 at 20, 30, 40 and 60 cm above floor PQ.">

<div class="ex-options" markdown="1">

(a) hole number 4

(b) hole number 3

(c) hole number 2

(d) hole number 1

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 32</summary>
<div class="notebook-explain-body" markdown="1">

For a hole at height $y$ above the floor, the water head is $90-y$ cm. Its horizontal range is

$$x=2\sqrt{y(90-y)}.$$

Compare the product $y(90-y)$, in $\mathrm{cm^2}$, for the four holes:

| Hole | $y$ (cm) | Product |
|:--:|:--:|:--:|
| 1 | 20 | 1400 |
| 2 | 30 | 1800 |
| 3 | 40 | 2000 |
| 4 | 60 | 1800 |

The largest value is for hole 3, which is also nearest the ideal maximum at $y=45$ cm.

**Answer: (b), hole number 3.** Its range is $2\sqrt{2000}\approx89.4$ cm.

</div>
</details>

**33.** A cylindrical vessel contains a liquid of density $\rho$ up to height $h$. The liquid is closed by a piston of mass $m$ and area of cross-section $A$. There is a small hole at the bottom of the vessel. The speed $v$ with which the liquid comes out of the hole is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-25-q33.svg" alt="Piston of mass m and area A above liquid depth h, small side outlet at bottom.">

<div class="ex-options" markdown="1">

(a) $\sqrt{2gh}$

(b) $\sqrt{2\left(gh+\frac{mg}{\rho A}\right)}$

(c) $\sqrt{2\left(gh+\frac{mg}{A}\right)}$

(d) $\sqrt{2gh+\frac{mg}{A}}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 33</summary>
<div class="notebook-explain-body" markdown="1">

Assume the piston is frictionless, its upper face and the outlet are exposed to atmospheric pressure, and the hole is small compared with vessel area $A$. The piston's downward speed is then negligible compared with efflux speed.

Piston force balance gives the pressure just under it:

$$P_sA=P_{\mathrm{atm}}A+mg
\quad\Rightarrow\quad P_s=P_{\mathrm{atm}}+\frac{mg}{A}.$$

Apply Bernoulli from the liquid surface under the piston to the outlet, a height $h$ lower:

$$\frac{P_s}{\rho}+gh=\frac{P_{\mathrm{atm}}}{\rho}+\frac{v^2}{2}.$$

Atmospheric pressure cancels, giving

$$\boxed{v=\sqrt{2\left(gh+\frac{mg}{\rho A}\right)}}.$$

**Answer: (b).** The piston adds an extra pressure head $m/(\rho A)$; ignoring it would give ordinary Torricelli efflux.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.25</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex147 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex147 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex147 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex147 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex147 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex147 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex147 p,.pcm-phyph3-sheet.ex147 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex147 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex147 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex147 .ex-options p { margin:.12em 0!important; }
.ex147 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex147 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex147 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex147 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex147 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex147 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex147 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex147 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex147 mjx-container { font-size:100%!important; }
.ex147 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex147 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex147 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex147 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex147 { font-size:3.7cqw; }
 .ex147 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex147 p,.pcm-phyph3-sheet.ex147 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex147 h2 { font-size:4.2cqw!important; }
 .ex147 .notebook-explain { font-size:3.7cqw; }
 .ex147 .ex-title { font-size:6cqw; }
 .ex147 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex147 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex147 .ex-title { text-align:right; }
.ex147 .ex-banner { margin-top:1.5em; }
.ex147 .notebook-explain-body table { width:100%; min-width:0; table-layout:fixed; font-size:.75rem; }
.ex147 .notebook-explain-body th,.ex147 .notebook-explain-body td { padding:.25rem; min-width:0; font-size:.75rem!important; overflow-wrap:anywhere; }
</style>

{% include pcm_phyph3_typed_foot.html %}
