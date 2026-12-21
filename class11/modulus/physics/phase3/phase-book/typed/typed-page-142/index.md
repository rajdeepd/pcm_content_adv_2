---
layout: default
title: "Typed 11.20"
book_page: "11.20"
scan: 142
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-1, questions 36–47 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=142 book_page="11.20" chapter="Fluid Mechanics · Exercise-1" %}

<div class="pcm-phyph3-sheet ex142">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**36.** A wooden block of volume $1000\,\mathrm{cm^3}$ is suspended from a spring balance. Its weight is 12 N in air. It is suspended in water such that half of the block is below the surface of water. The reading of spring balance is:

<div class="ex-options" markdown="1">

(a) 10 N

(b) 9 N

(c) 8 N

(d) 7 N

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 36</summary>
<div class="notebook-explain-body" markdown="1">

The spring balance measures tension, which balances the part of the weight not supported by buoyancy. The submerged volume is

$$V_s=\frac{1000}{2}\,\mathrm{cm^3}=5\times10^{-4}\,\mathrm{m^3}.$$

Taking $g=10\,\mathrm{m\,s^{-2}}$, the buoyant force is $F_b=1000(10)(5\times10^{-4})=5\,\mathrm N$. Thus

$$T+F_b=12,\qquad \boxed{T=7\,\mathrm N}.$$

**Answer: (d).** Only the immersed half contributes to water displacement. Air buoyancy is neglected.

</div>
</details>

**37.** A steel ball is floating in a trough of mercury. If we fill the empty part of the trough with water, what will happen to the steel ball:

<div class="ex-options ex-options-long" markdown="1">

(a) It will continue in its position

(b) It will move up

(c) It will move down

(d) It will execute vertical oscillations

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 37</summary>
<div class="notebook-explain-body" markdown="1">

Initially the mercury alone supports the ball: $\rho_{\mathrm{Hg}}V_{\mathrm{Hg}}g=mg$. Adding water around the previously exposed portion supplies extra upward buoyancy. At the old position, total buoyancy would therefore exceed the ball's weight, so the ball moves upwards until a smaller portion displaces mercury.

If the ball becomes covered by water, the new equilibrium is

$$mg=\rho_{\mathrm{Hg}}V'_{\mathrm{Hg}}g+\rho_w(V-V'_{\mathrm{Hg}})g.$$

Hence $V'_{\mathrm{Hg}}<V_{\mathrm{Hg}}$.

**Answer: (b), it will move up.** Steel is denser than water, so it still needs support from mercury.

</div>
</details>

**38.** A solid uniform ball having volume $V$ and density $\rho$ floats at the interface of two immiscible liquids as shown in figure. The densities of the upper and the lower liquids are $\rho_1$ and $\rho_2$ respectively, such that $\rho_1<\rho<\rho_2$. What fraction of the volume of the ball will be in the lower liquid:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-20-q38.svg" alt="Ball at the interface between upper liquid density rho1 and lower liquid density rho2.">

<div class="ex-options" markdown="1">

(a) $\frac{\rho-\rho_2}{\rho_1-\rho_2}$

(b) $\frac{\rho_1}{\rho_1-\rho_2}$

(c) $\frac{\rho_1-\rho}{\rho_1-\rho_2}$

(d) $\frac{\rho_1-\rho_2}{\rho_2}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 38</summary>
<div class="notebook-explain-body" markdown="1">

Let $f$ be the fraction in the lower liquid. Then the displaced volumes are $fV$ in the lower liquid and $(1-f)V$ in the upper liquid. Weight equals total buoyancy:

$$\rho Vg=\rho_1(1-f)Vg+\rho_2fVg.$$

Cancel $Vg$ and rearrange:

$$\rho-\rho_1=f(\rho_2-\rho_1),\qquad
\boxed{f=\frac{\rho-\rho_1}{\rho_2-\rho_1}=\frac{\rho_1-\rho}{\rho_1-\rho_2}}.$$

**Answer: (c).** The given density ordering guarantees $0<f<1$.

</div>
</details>

**39.** A homogeneous solid cylinder of length $L$ $(L<H/2)$, cross-sectional area $A/5$ is immersed such that it floats with its axis vertical at the liquid–liquid interface with length $L/4$ in the denser liquid as shown in the figure. The lower density liquid is open to atmosphere having pressure $P_0$. Then, density $D$ of solid is given by:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-20-q39.svg" alt="Vertical cylinder at the interface: upper liquid d, lower liquid 2d; one quarter of cylinder length in lower liquid.">

<div class="ex-options" markdown="1">

(a) $\frac54d$

(b) $\frac45d$

(c) $4d$

(d) $d/5$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 39</summary>
<div class="notebook-explain-body" markdown="1">

The figure labels the upper liquid density $d$ and the lower density $2d$. Let the cylinder's cross-sectional area be $S=A/5$. Its volume is $SL$; $3L/4$ lies in the upper liquid and $L/4$ in the lower.

Floating equilibrium gives

$$DSLg=dS\frac{3L}{4}g+2dS\frac L4g.$$

Cancel $SLg$:

$$\boxed{D=\frac34d+\frac14(2d)=\frac54d}.$$

**Answer: (a).** Uniform atmospheric pressure does not contribute a net force on the closed solid, and the common area cancels. The condition involving $H$ does not enter this force balance.

</div>
</details>

**40.** Three identical vessels $A$, $B$ and $C$ contain same quantity of liquid. In each vessel balls of different densities but same masses are placed. In vessel $A$, the ball is partly submerged; in vessel $B$, the ball is completely submerged, floating and in vessel $C$, the ball has sunk to the base. If $F_A$, $F_B$ and $F_C$ are the total forces acting on the base of vessels $A$, $B$ and $C$ respectively, then

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-20-q40.svg" alt="Three vertical-sided vessels: A partly floating ball, B fully submerged floating ball, C ball resting on base; all ball masses m.">

<div class="ex-options" markdown="1">

(a) $F_A=F_B=F_C$

(b) $F_A<F_B<F_C$

(c) $F_A=F_B<F_C$

(d) $F_A>F_B>F_C$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 40</summary>
<div class="notebook-explain-body" markdown="1">

Interpret “total forces acting on the base” as including both liquid pressure and any direct contact force from the ball. The drawn vessels have vertical walls, so those walls exert no vertical pressure force.

In $A$ and $B$, buoyancy equals $mg$, and the ball transfers its whole weight to the liquid. If the original liquid weight is $W_l$, the base load is $W_l+mg$ in both cases.

In $C$, let buoyancy be $F_b$ and the ball's normal reaction from the base be $N$. The ball's equilibrium gives $N+F_b=mg$. The liquid contributes $W_l+F_b$ to the base, while the ball directly contributes $N$. Thus

$$F_C=W_l+F_b+N=W_l+mg.$$

Therefore

$$\boxed{F_A=F_B=F_C}.$$

**Answer: (a).** Considering only liquid pressure and omitting the sunk ball's contact force would give a different comparison. The fourth option is mislabelled “(b)” in the scan; it is listed as (d) here.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**41.** A sphere of solid material of specific gravity 8 has a concentric spherical cavity and just sinks in water. The ratio of radius of cavity to that of outer radius of the sphere must be:

<div class="ex-options" markdown="1">

(a) $\frac{7^{1/3}}2$

(b) $\frac{5^{1/3}}2$

(c) $\frac{9^{1/3}}2$

(d) $\frac{3^{1/3}}2$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 41</summary>
<div class="notebook-explain-body" markdown="1">

Let the outer and cavity radii be $R$ and $r$. Neglect the mass of air in the sealed cavity. “Just sinks” is interpreted as the limiting condition of neutral buoyancy when fully submerged.

The material density is $8\rho_w$. Weight equals maximum buoyancy:

$$8\rho_w\frac{4\pi}{3}(R^3-r^3)g=\rho_w\frac{4\pi}{3}R^3g.$$

Cancel common factors:

$$8(R^3-r^3)=R^3,\quad r^3=\frac78R^3.$$

Hence

$$\boxed{\frac rR=\left(\frac78\right)^{1/3}=\frac{7^{1/3}}2}.$$

**Answer: (a).** For definite sinking rather than the limiting case, the average density would have to be slightly greater than water's.

</div>
</details>

## Ideal Fluid Flow

**42.** Blood flows through a main artery of area of cross section $2\,\mathrm{cm^2}$ with a speed of $0.25\,\mathrm{m\,s^{-1}}$. If it branches into several capillaries of total area of cross section $0.4\,\mathrm{m^2}$, the average speed of blood through each capillary is

<div class="ex-options" markdown="1">

(a) $0.25\,\mathrm{m\,s^{-1}}$

(b) $1.25\times10^{-4}\,\mathrm{m\,s^{-1}}$

(c) $12.5\times10^{-2}\,\mathrm{m\,s^{-1}}$

(d) $0.5\times10^{-4}\,\mathrm{m\,s^{-1}}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 42</summary>
<div class="notebook-explain-body" markdown="1">

Conservation of volume flow for incompressible blood gives $A_1v_1=A_{\mathrm{total}}\bar v$. Convert the artery area:

$$A_1=2\times10^{-4}\,\mathrm{m^2}.$$

Therefore

$$\bar v=\frac{(2\times10^{-4})(0.25)}{0.4}
=\boxed{1.25\times10^{-4}\,\mathrm{m\,s^{-1}}}.$$

**Answer: (b).** This is the area-weighted mean speed over all capillaries; it is the speed in each if the capillary flows are equivalent.

</div>
</details>

**43.** The gauge pressure of $3\times10^5\,\mathrm{N/m^2}$ must be maintained in the main water pipes of a city. How much work must be done to pump $50{,}000\,\mathrm{m^3}$ of water at a pressure of $1.0\times10^5\,\mathrm{N/m^2}$:

<div class="ex-options" markdown="1">

(a) $10^{11}\,\mathrm J$

(b) $10^{10}\,\mathrm J$

(c) $10^9\,\mathrm J$

(d) $10^8\,\mathrm J$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 43</summary>
<div class="notebook-explain-body" markdown="1">

For incompressible water pumped through a constant pressure increase, the ideal pressure work is $W=\Delta p\,V$. Taking the two quoted pressures on the same reference basis,

$$\Delta p=(3-1)\times10^5=2\times10^5\,\mathrm{Pa}.$$

Thus

$$W=(2\times10^5)(50{,}000)=\boxed{10^{10}\,\mathrm J}.$$

**Intended answer: (b).** Pump inefficiency, elevation changes and changes in kinetic energy are neglected.

**Source wording note:** The first pressure is called “gauge” but the reference for the second is not specified. The options imply that the two stated readings are subtracted. If $10^5\,\mathrm{Pa}$ is instead atmospheric absolute inlet pressure while the outlet is genuinely $3\times10^5\,\mathrm{Pa}$ gauge, then $\Delta p=3\times10^5\,\mathrm{Pa}$ and $W=1.5\times10^{10}\,\mathrm J$, which is not listed.

</div>
</details>

**44.** Water from a tap emerges vertically down with an initial speed of $1.0\,\mathrm{m\,s^{-1}}$. The cross sectional area of tap is $10\times10^{-5}\,\mathrm{m^2}$. Assume that the pressure is constant throughout the stream of water, and that the flow is steady, the cross sectional area of the stream 0.15 m below the tap is

<div class="ex-options" markdown="1">

(a) $5.0\times10^{-4}\,\mathrm{m^2}$

(b) $1.0\times10^{-5}\,\mathrm{m^2}$

(c) $5.0\times10^{-5}\,\mathrm{m^2}$

(d) $2.0\times10^{-5}\,\mathrm{m^2}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 44</summary>
<div class="notebook-explain-body" markdown="1">

The free jet is at approximately atmospheric pressure throughout. After falling $h=0.15\,\mathrm m$, energy conservation gives

$$v^2=u^2+2gh=1^2+2(10)(0.15)=4,$$

so $v=2\,\mathrm{m\,s^{-1}}$. Continuity then gives $A_0u=Av$. With $A_0=10\times10^{-5}=10^{-4}\,\mathrm{m^2}$,

$$A=\frac{10^{-4}(1)}2=\boxed{5.0\times10^{-5}\,\mathrm{m^2}}.$$

**Answer: (c).** The stream narrows as gravity increases its speed.

</div>
</details>

**45.** Water flows at the rate of $2\,\mathrm{m\,s^{-1}}$ through a pipe of radius 2 cm and emerges from a nozzle of radius 1 cm. If the nozzle is directed vertically upwards, water rises to a maximum height of $(g=10\,\mathrm{m\,s^{-2}})$

<div class="ex-options" markdown="1">

(a) 3.2 m

(b) 6.4 m

(c) 1.6 m

(d) 0.8 m

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 45</summary>
<div class="notebook-explain-body" markdown="1">

The quoted $2\,\mathrm{m\,s^{-1}}$ is the speed in the pipe. Continuity gives the nozzle exit speed:

$$\pi(2)^2(2)=\pi(1)^2v,\qquad v=8\,\mathrm{m\,s^{-1}}.$$

After exiting upwards, the jet converts kinetic energy into gravitational potential energy. Neglect air resistance:

$$H=\frac{v^2}{2g}=\frac{64}{20}=\boxed{3.2\,\mathrm m}.$$

**Answer: (a).** The height is measured above the nozzle, and the area ratio is the square of the radius ratio.

</div>
</details>

**46.** Two water pipes $P$ and $Q$ having diameters $2\times10^{-2}\,\mathrm m$ and $4\times10^{-2}\,\mathrm m$, respectively, are joined in series with the main supply line of water. The velocity of water flowing in pipe $P$ is

<div class="ex-options" markdown="1">

(a) 4 times that of $Q$

(b) 2 times that of $Q$

(c) $1/2$ times that of $Q$

(d) $1/4$ times that of $Q$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 46</summary>
<div class="notebook-explain-body" markdown="1">

The pipes are in series, so the same volume of incompressible water passes through each per second:

$$A_Pv_P=A_Qv_Q.$$

Since area is proportional to diameter squared,

$$\frac{v_P}{v_Q}=\frac{A_Q}{A_P}=\left(\frac{4\times10^{-2}}{2\times10^{-2}}\right)^2=\boxed{4}.$$

**Answer: (a), four times that of $Q$.** The narrower pipe has the greater speed.

</div>
</details>

## Bernoulli’s Principle and Applications

**47.** A portion of a tube is shown in the figure. Fluid is flowing from cross-section area $A_1$ to $A_2$. The two cross-sections are at distance $l$ from each other. The velocity of the fluid at section $A_2$ is $\sqrt{gl/2}$. If the pressures at $A_1$ and $A_2$ are same, then the angle made by the tube with the horizontal will be:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-20-q47.svg" alt="Inclined widening tube with lower area A1=A, upper area A2=2A, centreline length l and angle theta to horizontal.">

<div class="ex-options" markdown="1">

(a) $37^\circ$

(b) $\sin^{-1}(3/4)$

(c) $53^\circ$

(d) none of these

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 47</summary>
<div class="notebook-explain-body" markdown="1">

The figure gives $A_1=A$ and $A_2=2A$. By continuity,

$$A_1v_1=A_2v_2\quad\Rightarrow\quad v_1=2v_2.$$

The centreline rises by $z_2-z_1=l\sin\theta$. With equal pressures, Bernoulli's equation becomes

$$\frac12(v_1^2-v_2^2)=gl\sin\theta.$$

Substitute $v_1=2v_2$ and $v_2^2=gl/2$:

$$gl\sin\theta=\frac12(4-1)\frac{gl}{2}=\frac34gl.$$

Thus

$$\boxed{\theta=\sin^{-1}\left(\frac34\right)\approx48.6^\circ}.$$

**Answer: (b).** The slower flow at the wider upper end supplies the increase in gravitational potential energy.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.20</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex142 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex142 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex142 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex142 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex142 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex142 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex142 p,.pcm-phyph3-sheet.ex142 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex142 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex142 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex142 .ex-options p { margin:.12em 0!important; }
.ex142 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex142 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex142 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex142 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex142 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex142 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex142 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex142 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex142 mjx-container { font-size:100%!important; }
.ex142 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex142 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex142 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex142 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex142 { font-size:3.7cqw; }
 .ex142 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex142 p,.pcm-phyph3-sheet.ex142 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex142 h2 { font-size:4.2cqw!important; }
 .ex142 .notebook-explain { font-size:3.7cqw; }
 .ex142 .ex-title { font-size:6cqw; }
 .ex142 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex142 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex142 .ex-title { text-align:left; }
</style>

{% include pcm_phyph3_typed_foot.html %}
