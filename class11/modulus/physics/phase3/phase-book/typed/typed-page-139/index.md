---
layout: default
title: "Typed 11.17"
book_page: "11.17"
scan: 139
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-1, questions 1–11; detailed solutions to questions 1–11"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=139 book_page="11.17" chapter="Fluid Mechanics · Exercise-1" %}

<div class="pcm-phyph3-sheet ex139">
<header class="ex-title">Unsolved Exercises</header>
<div class="ex-banner">EXERCISE – 1</div>
<div class="ex-cols">
<div class="ex-col" markdown="1">

## Variation of Pressure in a Static Fluid

**1.** A piston of cross-sectional area $100\,\mathrm{cm^2}$ is used in a hydraulic press to exert a force of $10^7$ dynes on the water. The cross-sectional area of the other piston which supports an object having a mass 2000 kg is

<div class="ex-options" markdown="1">

(a) $100\,\mathrm{cm^2}$

(b) $10^9\,\mathrm{cm^2}$

(c) $2\times10^4\,\mathrm{cm^2}$

(d) $2\times10^{10}\,\mathrm{cm^2}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 1</summary>
<div class="notebook-explain-body" markdown="1">

**Principle: Pascal’s law.** The applied pressure is transmitted through the confined water. For pistons at the same level, the supporting pressures are equal:

$$\frac{F_1}{A_1}=\frac{F_2}{A_2},\qquad F_2=mg.$$

Convert the input force and area to SI units:

$$F_1=10^7\times10^{-5}=100\,\mathrm N,\qquad A_1=100\times10^{-4}=0.01\,\mathrm{m^2}.$$

Thus the applied pressure is $P=100/0.01=10^4\,\mathrm{Pa}$. Taking $g=10\,\mathrm{m\,s^{-2}}$ (as implied by the options), the load needs an upward force $F_2=2000\times10=2\times10^4\,\mathrm N$.

$$A_2=\frac{F_2}{P}=\frac{2\times10^4}{10^4}=2\,\mathrm{m^2}=\boxed{2\times10^4\,\mathrm{cm^2}}.$$

**Answer: (c).** The load force is 200 times the input force, so the supporting piston must have 200 times the input area.

</div>
</details>

**2.** A uniformly tapering vessel is filled with a liquid of density $900\,\mathrm{kg\,m^{-3}}$. The force that acts on the base of the vessel due to the liquid is $(g=10\,\mathrm{m/s^2})$. Neglect atmospheric pressure.

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q2.svg' | relative_url }}" alt="Tapered vessel: height 0.4 m, top area 10⁻³ m², base area 2 × 10⁻³ m².">

<div class="ex-options" markdown="1">

(a) 3.6 N

(b) 7.2 N

(c) 9.0 N

(d) 12.6 N

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 2</summary>
<div class="notebook-explain-body" markdown="1">

**Principle: hydrostatic pressure.** At depth $h$ below a free surface, the gauge pressure is $p=\rho gh$. The horizontal base is all at the same depth, so its pressure is uniform.

$$p=900\times10\times0.4=3600\,\mathrm{Pa}.$$

Multiply by the **base area**, $A_b=2\times10^{-3}\,\mathrm{m^2}$:

$$F=pA_b=3600\times2\times10^{-3}=\boxed{7.2\,\mathrm N}.$$

**Answer: (b).** The top area is unnecessary. The base force need not equal the liquid’s weight: the inclined walls also exert vertical forces on the liquid. Here their resultant vertical force on the liquid is downward, so the base supports more than the liquid’s weight.

</div>
</details>

**3.** The three vessels shown in figure have same base area. Equal volumes of a liquid are poured in the three vessels. The force on the base will be

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q3.svg' | relative_url }}" alt="Equal base areas: A widens upward, B has vertical walls, C narrows upward.">

<div class="ex-options" markdown="1">

(a) maximum in vessel $A$

(b) maximum in vessel $B$

(c) maximum in vessel $C$

(d) equal in all the vessels

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 3</summary>
<div class="notebook-explain-body" markdown="1">

Let the common base area be $A_0$, and let the common liquid volume be $V$. For each open vessel, the force due to the liquid on its horizontal base is

$$F=\rho ghA_0.$$

Only the liquid height differs. In vessel $B$, the cross-sectional area is constant, giving $h_B=V/A_0$.

Vessel $A$ widens upward, so its average filled cross-sectional area exceeds $A_0$. The same volume therefore occupies a smaller height: $h_A<h_B$. Vessel $C$ narrows upward, so its average filled area is less than $A_0$ and $h_C>h_B$. Hence

$$h_A<h_B<h_C\quad\Longrightarrow\quad F_A<F_B<F_C.$$

**Answer: (c), maximum in vessel $C$.** Equal liquid volumes mean equal weights, but do not imply equal base forces because the inclined walls contribute vertical forces.

</div>
</details>

**4.** A tube in vertical plane is shown in figure. It is filled with a liquid of density $\rho$ and its end $B$ is closed. Then the force exerted by the fluid on the tube at end $B$ will be: [Neglect atmospheric pressure and assume the radius of the tube to be negligible in comparison to $l$]

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q4.svg' | relative_url }}" alt="Open end A at height 2l; closed end B at height l above the bottom; end cross-sectional area A₀.">

<div class="ex-options" markdown="1">

(a) $0$

(b) $\rho glA_0$

(c) $2\rho glA_0$

(d) Cannot be determined

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 4</summary>
<div class="notebook-explain-body" markdown="1">

The open end $A$ is the free surface. Neglecting atmospheric pressure, $p_A=0$. Taking the bottom of the tube as the height origin,

$$z_A=2l,\qquad z_B=l,\qquad z_A-z_B=l.$$

For a connected liquid at rest, $p+\rho gz$ is constant. Thus

$$p_B-p_A=\rho g(z_A-z_B)=\rho gl.$$

The pressure at the small end face is effectively uniform because the tube radius is negligible compared with $l$. The force on the closed end is therefore

$$F_B=p_BA_0=\boxed{\rho glA_0}.$$

**Answer: (b).** The force is normal to the end face, towards the right in the diagram. Pressure depends on the vertical drop from $A$ to $B$, not on the length or bends of the tube.

</div>
</details>

**5.** In a hydraulic lift, used at a service station the radius of the large and small piston are in the ratio of $20:1$. What weight placed on the small piston will be sufficient to lift a car of mass 1500 kg?

<div class="ex-options" markdown="1">

(a) 3.75 kg

(b) 37.5 kg

(c) 7.5 kg

(d) 75 kg

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 5</summary>
<div class="notebook-explain-body" markdown="1">

**Principle: Pascal’s law.** The area of a circular piston is proportional to the square of its radius:

$$\frac{A_L}{A_s}=\left(\frac{r_L}{r_s}\right)^2=20^2=400.$$

Let $m$ be the mass placed on the small piston. At the threshold of lifting, neglecting piston weights, friction and any height difference,

$$\frac{mg}{A_s}=\frac{1500g}{A_L}.$$

Cancel $g$ and solve:

$$m=1500\frac{A_s}{A_L}=\frac{1500}{400}=\boxed{3.75\,\mathrm{kg}}.$$

**Answer: (a).** The corresponding force is $mg=37.5\,\mathrm N$ if $g=10\,\mathrm{m\,s^{-2}}$. A slightly greater force starts upward acceleration.

**Wording note:** The question calls the load a “weight” but lists kilograms. The options refer to the **mass** placed on the piston; weight as a force is measured in newtons. Also, the force ratio is 400, not 20, because the given ratio is of radii.

</div>
</details>

**6.** Two vessels $A$ and $B$ of different shapes have the same base area and are filled with water up to the same height $h$ (see figure). The force exerted by water on the base is $F_A$ for vessel $A$ and $F_B$ for vessel $B$. The respective weights of the water filled in vessels are $W_A$ and $W_B$. Then

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q6.svg' | relative_url }}" alt="Vessel A widens upward; B has vertical walls. Equal base areas and water height h.">

<div class="ex-options" markdown="1">

(a) $F_A>F_B;\ W_A>W_B$

(b) $F_A=F_B;\ W_A>W_B$

(c) $F_A=F_B;\ W_A<W_B$

(d) $F_A>F_B;\ W_A=W_B$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 6</summary>
<div class="notebook-explain-body" markdown="1">

At the base of either vessel, the gauge pressure is $p=\rho gh$. Both vessels contain the same liquid, have the same liquid height and have the same base area $A_0$. Therefore

$$F_A=F_B=\rho ghA_0.$$

Vessel $A$ widens upwards, so its water volume exceeds that in vessel $B$. Since $W=\rho Vg$, $W_A>W_B$.

**Answer: (b), $F_A=F_B$ and $W_A>W_B$.** The inclined walls support part of the water's weight in vessel $A$, so equal base forces do not require equal water weights.

</div>
</details>


</div>
<div class="ex-col" markdown="1">

**7.** The liquids shown in the U-tube of uniform cross-section are water and mercury. If the difference of the heights of the mercury columns is 2 cm, then the height $h$ of the water column is

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q7.svg' | relative_url }}" alt="U-tube with water column h in the left arm; mercury level on right is 2 cm above the interface on left.">

<div class="ex-options" markdown="1">

(a) 6.8 cm

(b) 13.6 cm

(c) 27.2 cm

(d) 54 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 7</summary>
<div class="notebook-explain-body" markdown="1">

Both free surfaces are exposed to atmospheric pressure. At the water–mercury interface in the left arm,

$$p=p_{\mathrm{atm}}+\rho_wgh.$$

At the same horizontal level in the connected mercury on the right, the depth below its free surface is $2\,\mathrm{cm}$:

$$p=p_{\mathrm{atm}}+\rho_{\mathrm{Hg}}g(2\,\mathrm{cm}).$$

Equating pressures and using $\rho_{\mathrm{Hg}}/\rho_w=13.6$,

$$h=13.6\times2=\boxed{27.2\,\mathrm{cm}}.$$

**Answer: (c).** Equal-level pressures are equated within the connected mercury, not between arbitrary points in different liquids.

</div>
</details>


## Variation of Pressure in a Fluid in an Accelerated Container

**8.** A closed rectangular tank is completely filled with water and is accelerated horizontally with an acceleration horizontally with an acceleration $a$ towards right. Pressure is maximum at (i) and minimum at (ii)

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q8.svg' | relative_url }}" alt="Rectangular tank: A top left, B bottom left, C bottom right, D top right; acceleration a to the right.">

<div class="ex-options" markdown="1">

(a) (i) $B$ (ii) $D$

(b) (i) $C$ (ii) $D$

(c) (i) $B$ (ii) $C$

(d) (i) $B$ (ii) $A$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 8</summary>
<div class="notebook-explain-body" markdown="1">

In the frame accelerating with the tank, the water is at rest and experiences a pseudo-force opposite the tank's acceleration. With $x$ measured rightwards and $y$ upwards,

$$\frac{\partial p}{\partial x}=-\rho a,\qquad \frac{\partial p}{\partial y}=-\rho g.$$

Pressure increases towards the **left** and **downwards**. Thus the bottom-left corner $B$ has the maximum pressure, and the top-right corner $D$ has the minimum pressure.

**Answer: (a), maximum at $B$, minimum at $D$.** The higher pressure on the left supplies the rightward force needed to accelerate the water.

</div>
</details>


**9.** The cubical container $ABCDEFGH$ which is completely filled with an ideal (non-viscous and incompressible) fluid moves in a gravity free space with an acceleration of $\vec a=a_0(\hat i-\hat j+\hat k)$ where $a_0$ is a positive constant. Then the only point in the container shown in the figure where pressure is maximum, is

<img class="ex-fig" src="{{ '/class11/modulus/physics/phase3/phase-book/typed/images/p11-17-q9.svg' | relative_url }}" alt="Cube labelled A to H, with positive X rightward, Y upward and Z diagonally down-left.">

<div class="ex-options" markdown="1">

(a) $B$

(b) $C$

(c) $E$

(d) $F$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 9</summary>
<div class="notebook-explain-body" markdown="1">

There is no gravity. In the container's accelerating frame, equilibrium gives

$$\nabla p=-\rho\vec a=-\rho a_0(\hat i-\hat j+\hat k).$$

Hence

$$p=C-\rho a_0x+\rho a_0y-\rho a_0z.$$

Pressure is greatest where $x$ is smallest, $y$ is largest and $z$ is smallest. Taking $F$ as the origin, the cube edges $FG$, $FB$ and $FE$ point along positive $x$, $y$ and $z$, respectively. The required corner is therefore $B$.

**Answer: (a), $B$.** Pressure increases opposite the container's acceleration.

</div>
</details>


**10.** In previous question pressure will be minimum at point

<div class="ex-options" markdown="1">

(a) $A$

(b) $B$

(c) $H$

(d) $F$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 10</summary>
<div class="notebook-explain-body" markdown="1">

From Question 9,

$$p=C-\rho a_0x+\rho a_0y-\rho a_0z.$$

Minimum pressure requires the largest $x$, smallest $y$ and largest $z$. With $F$ as the origin and cube side $s$, this is the corner $H=(s,0,s)$, opposite the maximum-pressure corner $B=(0,s,0)$.

**Answer: (c), $H$.** Moving in the acceleration direction $\hat i-\hat j+\hat k$ lowers the pressure.

</div>
</details>


**11.** A liquid is kept in a cylindrical vessel which is rotated about its axis. The liquid rises at the sides. If the radius of the vessel is 0.05 m and the speed of rotation is 2 rev/s, The difference in the height of the liquid at the centre of the vessel and its sides will be $(\pi^2=10)$:

<div class="ex-options" markdown="1">

(a) 3 cm

(b) 2 cm

(c) $3/2$ cm

(d) $2/3$ cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 11</summary>
<div class="notebook-explain-body" markdown="1">

For liquid in steady rotation, radial and vertical pressure gradients are

$$\frac{\partial p}{\partial r}=\rho\omega^2r,\qquad \frac{\partial p}{\partial z}=-\rho g.$$

Along the free surface, pressure is constant, so $g\,dz=\omega^2r\,dr$. Integrating from the centre to radius $R$,

$$\Delta h=\frac{\omega^2R^2}{2g}.$$

Here $\omega=2\pi f=4\pi\,\mathrm{rad\,s^{-1}}$ and $R=0.05\,\mathrm m$. Using $g=10\,\mathrm{m\,s^{-2}}$ and the given $\pi^2=10$,

$$\Delta h=\frac{(4\pi)^2(0.05)^2}{2(10)}=0.02\,\mathrm m=\boxed{2\,\mathrm{cm}}.$$

**Answer: (b).** This is the difference between the side and centre heights, not the rise of the side above the original level.

</div>
</details>


</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.17</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex139 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex139 .ex-title { border:2px solid #555; text-align:center; padding:1.7% 0; font:bold italic 4.2cqw Arial,sans-serif; margin-bottom:1.7%; }
.ex139 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex139 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex139 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex139 p,.pcm-phyph3-sheet.ex139 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex139 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex139 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex139 .ex-options p { margin:.12em 0!important; }
.ex139 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex139 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex139 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex139 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex139 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex139 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex139 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex139 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex139 mjx-container { font-size:100%!important; }
.ex139 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex139 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex139 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex139 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex139 { font-size:3.7cqw; }
 .ex139 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex139 p,.pcm-phyph3-sheet.ex139 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex139 h2 { font-size:4.2cqw!important; }
 .ex139 .notebook-explain { font-size:3.7cqw; }
 .ex139 .ex-title { font-size:6cqw; }
 .ex139 .ex-banner { width:45%; font-size:3.8cqw; }
}
</style>

{% include pcm_phyph3_typed_foot.html %}
