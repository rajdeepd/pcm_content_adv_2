---
layout: default
title: "Typed p. 291"
book_page: "291"
scan: 293
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 2 (Advanced) Q6–Q8 — arc, long cylinder, perpendicular rods — and the Day 2 Advanced key"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=293 book_page="291" chapter="Gravitation · Day 2" prev_scan=292 prev_label="290" next_scan=294 next_label="292" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 2 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q6.** A small point mass $m$ is placed at the centre of curvature of a circular arc of radius $R$ and mass $3m$, as shown in the figure. Find the net gravitational force acting on the point mass.

![A circular arc of mass 3m and radius R subtending 60 degrees at its centre of curvature, where the point mass m sits.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p293-q6-arc.svg){: style="width:min(100%,260px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{9Gm^{2}}{\pi R^{2}}$, along the bisector towards the arc.</p>

The arc subtends $60^\circ=\dfrac{\pi}{3}$, so its length is $\dfrac{\pi R}{3}$ and its linear density is

$$\lambda=\frac{3m}{\pi R/3}=\frac{9m}{\pi R}.$$

For an arc subtending $2\alpha$ at its centre, the components across the bisector cancel and the field at the centre is $E=\dfrac{2G\lambda\sin\alpha}{R}$. Here $\alpha=30^\circ$:

$$E=\frac{2G}{R}\cdot\frac{9m}{\pi R}\cdot\frac{1}{2}=\frac{9Gm}{\pi R^{2}}.$$

$$F=mE=\frac{9Gm^{2}}{\pi R^{2}}.$$

</div>
</details>

**Q7.** A small point mass $m$ is to be thrown at a distance $x$ from the axis of a long cylinder of radius $R$ and density $\rho$, with such a speed that it starts revolving around the cylinder in a circular orbit of radius $x$, centred on the axis of the cylinder. Find the speed with which the point mass is thrown.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $v=R\sqrt{2G\pi\rho}$, independent of $x$.</p>

The cylinder's mass per unit length is $\mu=\rho\pi R^{2}$. Outside a long cylinder the field is that of a line mass:

$$E=\frac{2G\mu}{x}.$$

Gravity supplies the centripetal force:

$$\frac{mv^{2}}{x}=m\cdot\frac{2G\mu}{x}\quad\Rightarrow\quad v^{2}=2G\mu=2G\pi\rho R^{2}.$$

$$v=R\sqrt{2G\pi\rho}.$$

$x$ cancels, so the same speed works for a circular orbit at any distance.

</div>
</details>

**Q8.** The figure shows two uniform rods, each of mass $M$ and length $l$, placed on two perpendicular lines. A small point mass $m$ is placed at the point of intersection of the two lines. Find the net gravitational force experienced by $m$.

![Two perpendicular lines meet at m. One rod of mass M and length l lies on the horizontal line with its near end l/2 from m; the other lies on the vertical line, also with its near end l/2 from m.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p293-q8-rods.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{4\sqrt{2}\,GMm}{3l^{2}}$, at $45^\circ$ between the two rods.</p>

For a rod of mass $M$ and length $l$ on its own axis, with its near end at distance $a$ from a point mass $m$,

$$F=\int_{a}^{a+l}\frac{Gm(M/l)\,dx}{x^{2}}=\frac{GMm}{a(a+l)}.$$

Here $a=\dfrac{l}{2}$, so each rod pulls with

$$F=\frac{GMm}{(l/2)(3l/2)}=\frac{4GMm}{3l^{2}}.$$

The two pulls are equal and perpendicular, so

$$F_{\text{net}}=\sqrt{2}\,F=\frac{4\sqrt{2}\,GMm}{3l^{2}}.$$

</div>
</details>

</div>

<p class="booklet-section">Day 2 (Advanced) · Answer key</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

| Q | Answer |
|---|---|
| 1 | $\dfrac{4GM_1m}{(R_1+R_2)^{2}}$ |
| 2 | $9D/10$ |
| 3 | (a) $\dfrac{Gmm'(x-r)}{r^{3}}$ (b) $\dfrac{Gmm'}{(x-r)^{2}}$ (c) $\dfrac{GMm'}{(x-R)^{2}}+\dfrac{Gmm'}{(x-r)^{2}}$ |
| 4 | $-180\ \mathrm{J}$ |
| 5 | $-\dfrac{4\pi}{3}G\rho\vec{l}$ |
| 6 | $\dfrac{9Gm^{2}}{\pi R^{2}}$ |
| 7 | $R\sqrt{2G\rho\pi}$ |
| 8 | $\dfrac{4\sqrt{2}\,GMm}{3l^{2}}$ |

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">291</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
