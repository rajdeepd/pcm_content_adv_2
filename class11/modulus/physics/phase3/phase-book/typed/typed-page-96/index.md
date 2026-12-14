---
layout: default
title: "Typed 10.24"
book_page: "10.24"
scan: 96
parent: Typed pages
grand_parent: Phase Book
description: "Gravitation Exercise-2, Q15–Q26 with JEE Main solutions for Q15–Q25 — potential, potential energy, escape velocity."
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=96 book_page="10.24" chapter="Gravitation · Exercise-2" %}

<div class="booklet-page booklet-page--modulus">

<div class="booklet-spread">

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

**15.** The rotation of the Earth having radius $R$ about its axis speeds upto a value such that a man at latitude angle $60^\circ$ feels weightless. The duration of the day in such case will be

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $8\pi\sqrt{\dfrac{R}{g}}$</li>
<li><strong>(b)</strong> $8\pi\sqrt{\dfrac{g}{R}}$</li>
<li><strong>(c)</strong> $\pi\sqrt{\dfrac{R}{g}}$</li>
<li><strong>(d)</strong> $4\pi\sqrt{\dfrac{g}{R}}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

At latitude $\lambda$ the distance from the axis is $R\cos\lambda$, so the centrifugal acceleration is $\omega^2R\cos\lambda$. Its component along the local outward radius is $\omega^2R\cos^2\lambda$. Using the usual exam formula for apparent weight,

$$N=m\left(g-\omega^2R\cos^2\lambda\right)$$

For $N=0$ at $\lambda=60^\circ$ ($\cos 60^\circ=\tfrac12$):

$$g=\frac{\omega^2R}{4}\;\Rightarrow\;\omega=2\sqrt{\frac{g}{R}}$$

$$T=\frac{2\pi}{\omega}=\pi\sqrt{\frac{R}{g}}$$

**Answer: (c)**

The question uses "weightless" loosely. At $60^\circ$ the centrifugal acceleration also has a component along the surface. This result makes the radial normal reaction zero; it does not make the total effective gravity zero.

</details>

<p class="booklet-intext-rule">Gravitational Potential</p>

**16.** In a certain region of space, the gravitational field is given by $-\dfrac{k}{r}$, where $r$ is the distance and $k$ is a constant. If the gravitational potential at $r=r_0$ be $V_0$, then what is the expression for the gravitational potential $(V)$

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $k\log\left(\dfrac{r}{r_0}\right)$</li>
<li><strong>(b)</strong> $k\log\left(\dfrac{r_0}{r}\right)$</li>
<li><strong>(c)</strong> $V_0+k\log\left(\dfrac{r}{r_0}\right)$</li>
<li><strong>(d)</strong> $V_0+k\log\left(\dfrac{r_0}{r}\right)$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Field and potential are related by $g_r=-\dfrac{dV}{dr}$. With $g_r=-\dfrac{k}{r}$,

$$dV=\frac{k}{r}\,dr$$

$$\int_{V_0}^{V}dV=k\int_{r_0}^{r}\frac{dr'}{r'}\;\Rightarrow\;V=V_0+k\ln\left(\frac{r}{r_0}\right)$$

**Answer: (c)** Here "log" is the natural logarithm.

Sign check: an inward field means the potential rises as you move outward, and $+k\ln(r/r_0)$ does exactly that.

</details>

**17.** A particle of mass $m$ is transferred from the centre of the base of a uniform solid hemisphere of mass $M$ and radius $R$ to infinity. The work performed in the process by the gravitational force exerted on the particle by the hemisphere is

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{GMm}{R}$</li>
<li><strong>(b)</strong> $-\dfrac{1}{2}\dfrac{GMm}{R}$</li>
<li><strong>(c)</strong> $-\dfrac{3}{2}\dfrac{GMm}{R}$</li>
<li><strong>(d)</strong> $-\dfrac{3}{4}\dfrac{GMm}{R}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Add an identical hemisphere below the base to make a solid sphere of mass $2M$. The potential at its centre is

$$V_{\mathrm{sphere}}=-\frac{3G(2M)}{2R}=-\frac{3GM}{R}$$

The two halves contribute equally at the centre $O$, so

$$V_O=\tfrac12V_{\mathrm{sphere}}=-\frac{3GM}{2R}$$

$U_i=mV_O=-\dfrac{3GMm}{2R}$ and $U_f=0$ at infinity.

$$W_{\mathrm{gravity}}=-\Delta U=U_i-U_f=-\frac{3GMm}{2R}$$

**Answer: (c)**

Gravity opposes the removal, so its work is negative. The minimum external work needed is $+\dfrac{3GMm}{2R}$.

</details>

**18.** The gravitational potential of two homogeneous spherical shells $A$ and $B$ (separated by large distance) of same surface mass density at their respective centres are in the ratio $3:4$. If the two shells coalesce into single one such that surface mass density remains same, then the ratio of potential at an internal point of the new shell to shell $A$ is equal to :

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $3:2$</li>
<li><strong>(b)</strong> $4:3$</li>
<li><strong>(c)</strong> $5:3$</li>
<li><strong>(d)</strong> $3:5$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

For a thin shell, $V=-\dfrac{GM}{R}$ with $M=4\pi R^2\sigma$, so

$$V=-4\pi G\sigma R$$

At fixed $\sigma$ the potential is proportional to the radius, so $R_A:R_B=3:4$. Take $R_A=3a$, $R_B=4a$.

Mass is conserved and $\sigma$ is unchanged, so the areas add:

$$R_N^2=R_A^2+R_B^2=9a^2+16a^2=25a^2\;\Rightarrow\;R_N=5a$$

The potential is the same everywhere inside a shell:

$$\frac{V_{\mathrm{new}}}{V_A}=\frac{R_N}{R_A}=\frac{5}{3}$$

**Answer: (c)**

</details>

**19.** A very large number of particles of same mass $m$ are kept at horizontal distances of 1 m, 2 m, 4 m, 8 m and so on from $(0,0)$ point. The total gravitational potential at this point $(0,0)$ is:

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $-8Gm$</li>
<li><strong>(b)</strong> $-3Gm$</li>
<li><strong>(c)</strong> $-4Gm$</li>
<li><strong>(d)</strong> $-2Gm$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Potential is a scalar, so add $-\dfrac{Gm}{r}$ for each particle:

$$V=-Gm\left(1+\frac12+\frac14+\frac18+\cdots\right)=-Gm\cdot\frac{1}{1-\frac12}=-2Gm$$

(distances in metres).

**Answer: (d)**

Compare with the force version of this problem: force goes as $1/r^2$, so there the ratio of the series is $1/4$, not $1/2$.

</details>

**20.** Mass $M$ is uniformly distributed only on curved surface of a thin hemispherical shell. $A$, $B$ and $C$ are three points on the circular base of hemisphere, such that $A$ is the centre. Let the gravitational potential at points $A$, $B$ and $C$ be $V_A$, $V_B$, $V_C$ respectively. Then

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-24-fig1.png" alt="Thin hemispherical shell with points A (centre), B and C on its circular base" style="width:min(100%,240px);display:block;margin:0.4rem auto;">

</div>

</div>

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $V_A\gt V_B\gt V_C$</li>
<li><strong>(b)</strong> $V_C\gt V_B\gt V_A$</li>
<li><strong>(c)</strong> $V_B\gt V_A$ and $V_B\gt V_C$</li>
<li><strong>(d)</strong> $V_A=V_B=V_C$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution (Q20)</summary>

Add an identical lower hemisphere to make a full shell of mass $2M$. Inside a full shell the potential is constant:

$$V_{\mathrm{full}}=-\frac{G(2M)}{R}=-\frac{2GM}{R}$$

For any point in the base plane, each element of the upper half has a mirror element in the lower half at the same distance. So the two halves give equal potentials, and

$$V_{\mathrm{upper}}=\tfrac12V_{\mathrm{full}}=-\frac{GM}{R}$$

at every point of the base, including $A$, $B$ and $C$.

**Answer: (d)** $V_A=V_B=V_C$

Equal potential across the base means no field component along the base plane. A field perpendicular to the base can still exist.

</details>

<p class="booklet-intext-rule">Gravitational Potential Energy</p>

**21.** The potential energy of a body of mass $m$ is $U=ax+by$. The magnitude of acceleration of the body will be :

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{ab}{m}$</li>
<li><strong>(b)</strong> $\left(\dfrac{a+b}{m}\right)$</li>
<li><strong>(c)</strong> $\dfrac{\sqrt{a^2+b^2}}{m}$</li>
<li><strong>(d)</strong> $\dfrac{a^2+b^2}{m}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Force is the negative gradient of potential energy:

$$F_x=-\frac{\partial U}{\partial x}=-a,\qquad F_y=-\frac{\partial U}{\partial y}=-b$$

$$\lvert\vec F\rvert=\sqrt{a^2+b^2}\;\Rightarrow\;\lvert\vec a\rvert=\frac{\sqrt{a^2+b^2}}{m}$$

**Answer: (c)**

$U$ is potential energy, so its gradient gives force; divide by $m$ to get acceleration.

</details>

**22.** A projectile is fired from the surface of earth of radius $R$ with a speed $kv_e$ in radially outward direction (where $v_e$ is the escape velocity and $k\lt 1$). Neglecting air resistance, the maximum hight from centre of earth is

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{R}{k^2+1}$</li>
<li><strong>(b)</strong> $k^2R$</li>
<li><strong>(c)</strong> $\dfrac{R}{1-k^2}$</li>
<li><strong>(d)</strong> $kR$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

With $v_e^2=\dfrac{2GM}{R}$, the initial energy is

$$E_i=\frac12m k^2v_e^2-\frac{GMm}{R}=-\frac{GMm}{R}\left(1-k^2\right)$$

At the highest point the projectile stops, so $E_f=-\dfrac{GMm}{r_{\max}}$. Equating,

$$\frac{1-k^2}{R}=\frac{1}{r_{\max}}\;\Rightarrow\;r_{\max}=\frac{R}{1-k^2}$$

**Answer: (c)**

This is distance from the centre. Height above the surface is $h=r_{\max}-R=\dfrac{k^2R}{1-k^2}$.

</details>

**23.** A diametrical tunnel is dug across the earth. A ball is dropped into the tunnel from the one side. The velocity of the ball when it reaches from the centre of the earth is

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\sqrt{R}$</li>
<li><strong>(b)</strong> $\sqrt{gR}$</li>
<li><strong>(c)</strong> $\sqrt{2.5gR}$</li>
<li><strong>(d)</strong> $\sqrt{7.1gR}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Inside a uniform Earth, $g(r)=g\dfrac{r}{R}$, directed towards the centre. Work done by gravity from the surface to the centre:

$$W=\int_R^0\left(-\frac{mg}{R}r\right)dr=\frac12mgR$$

Starting from rest, $\tfrac12mv^2=\tfrac12mgR$, so

$$v=\sqrt{gR}$$

**Answer: (b)**

Do not use constant $g$: inside the Earth gravity falls linearly from $g$ at the surface to zero at the centre.

</details>

**24.** A projectile is fired straight up from the surface of the earth with a speed $v_i$. Neglecting air resistance, the ratio of radius of the earth to the distance from the centre to which the projectile rises is ($R=$ Earth's radius)

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $1-\dfrac{v_i^2}{2gR}$</li>
<li><strong>(b)</strong> $\dfrac{v_i^2}{2gR}$</li>
<li><strong>(c)</strong> $\dfrac{v_i^2}{2mgR}$</li>
<li><strong>(d)</strong> $\dfrac{v_i^2}{mgR}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Energy conservation from the surface to the turning point:

$$\frac12mv_i^2-\frac{GMm}{R}=-\frac{GMm}{r_{\max}}$$

Divide by $GMm/R$ and use $GM=gR^2$:

$$\frac{R}{r_{\max}}=1-\frac{v_i^2}{2gR}$$

**Answer: (a)**

Link with Q22: if $v_i=kv_e$ then $\dfrac{v_i^2}{2gR}=k^2$ and $\dfrac{R}{r_{\max}}=1-k^2$.

</details>

**25.** Two bodies of masses $m_1$ and $m_2$ are initially at rest placed infinite distance apart. They are then allowed to move towards each other under mutual gravitational attraction. Their relative velocity when they are $r$ distance apart is

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\sqrt{\dfrac{2G(m_1+m_2)}{r}}$</li>
<li><strong>(b)</strong> $\sqrt{\dfrac{2Gm_1m_2}{(m_1+m_2)r}}$</li>
<li><strong>(c)</strong> $\sqrt{\dfrac{G(m_1+m_2)}{r}}$</li>
<li><strong>(d)</strong> $\sqrt{\dfrac{Gm_1m_2}{(m_1+m_2)r}}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Total momentum stays zero: $m_1v_1=m_2v_2$. With $v_{\mathrm{rel}}=v_1+v_2$,

$$v_1=\frac{m_2}{m_1+m_2}v_{\mathrm{rel}},\qquad v_2=\frac{m_1}{m_1+m_2}v_{\mathrm{rel}}$$

Energy is zero at infinity, so at separation $r$

$$\frac12m_1v_1^2+\frac12m_2v_2^2=\frac{Gm_1m_2}{r}$$

The left side simplifies to $\dfrac12\mu v_{\mathrm{rel}}^2$ with $\mu=\dfrac{m_1m_2}{m_1+m_2}$:

$$\frac12\frac{m_1m_2}{m_1+m_2}v_{\mathrm{rel}}^2=\frac{Gm_1m_2}{r}\;\Rightarrow\;v_{\mathrm{rel}}=\sqrt{\frac{2G(m_1+m_2)}{r}}$$

**Answer: (a)**

</details>

<p class="booklet-intext-rule">Escape Velocity</p>

**26.** Masses and radii of Earth and Moon are $M_1$, $M_2$ and $R_1$, $R_2$ respectively. The distance between their centre is '$d$'. The minimum velocity given to mass '$M$' from the mid point of line joining their centre so that it will escape :

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\sqrt{\dfrac{4G(M_1+M_2)}{d}}$</li>
<li><strong>(b)</strong> $\sqrt{\dfrac{4G}{d}\dfrac{M_1M_2}{M_1+M_2}}$</li>
<li><strong>(c)</strong> $\sqrt{\dfrac{2G}{d}\left(\dfrac{M_1+M_2}{M_1M_2}\right)}$</li>
<li><strong>(d)</strong> $\sqrt{\dfrac{2G}{d}(M_1+M_2)}$</li>
</ul>

</div>

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Physics</span>
  <span class="booklet-page-num">10.24</span>
</footer>

</div>

{% include pcm_phyph3_typed_foot.html %}
