---
layout: default
title: "Typed p. 295"
book_page: "295"
scan: 297
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 3 (Advanced) Q8–Q12 — moon on a brain, two spheres, null point, infinite geometric masses, field of an arc"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=297 book_page="295" chapter="Gravitation · Day 3" prev_scan=296 prev_label="294" next_scan=298 next_label="296" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 3 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q8.** The typical adult human brain has a mass of about $1.4\ \mathrm{kg}$. What force does a full moon exert on such a brain when it is directly above, with its centre $378\,000\ \mathrm{km}$ away? (Mass of the moon $=7.34\times10^{22}\ \mathrm{kg}$.)

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> about $4.8\times10^{-5}\ \mathrm{N}$</p>

$$F=\frac{GMm}{r^{2}}=\frac{(6.67\times10^{-11})(7.34\times10^{22})(1.4)}{(3.78\times10^{8})^{2}}$$

$$=\frac{6.86\times10^{12}}{1.43\times10^{17}}\approx4.8\times10^{-5}\ \mathrm{N}.$$

That is roughly the weight of a few grains of sand.

</div>
</details>

**Q9.** Two uniform spheres, each of mass $0.260\ \mathrm{kg}$, are fixed at points $A$ and $B$ as shown in the figure. Find the magnitude and direction of the initial acceleration of a sphere of mass $0.010\ \mathrm{kg}$ if it is released from rest at point $P$ and acted on only by the gravitational attraction of the spheres at $A$ and $B$. (Give your answer in terms of $G$.)

![Spheres of 0.260 kg at A and B, 16 cm apart. P, with a 0.010 kg sphere, is 6 cm above the midpoint of AB.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p297-q9-spheres.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $31.2\,G\ \mathrm{m/s^{2}}$ (about $2.1\times10^{-9}\ \mathrm{m/s^{2}}$), straight down towards the midpoint of $AB$.</p>

$AP=BP=\sqrt{8^{2}+6^{2}}=10\ \mathrm{cm}=0.10\ \mathrm{m}$.

The acceleration is the field at $P$, independent of the $0.010\ \mathrm{kg}$ mass. Each sphere contributes

$$\frac{G(0.260)}{(0.10)^{2}}=26G\ \mathrm{m/s^{2}}$$

along the line to it. The horizontal parts cancel. The vertical parts add, each scaled by $\cos\theta=\dfrac{6}{10}$:

$$a=2\times26G\times0.6=31.2\,G\ \mathrm{m/s^{2}}.$$

</div>
</details>

**Q10.** Two bodies of masses $100\ \mathrm{kg}$ and $10\,000\ \mathrm{kg}$ are at a distance of $1\ \mathrm{m}$ apart. At which point on the line joining them will the resultant gravitational field intensity be zero?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{1}{11}\ \mathrm{m}\approx0.091\ \mathrm{m}$ from the $100\ \mathrm{kg}$ body.</p>

Let the point be at distance $x$ from the $100\ \mathrm{kg}$ body:

$$\frac{G(100)}{x^{2}}=\frac{G(10\,000)}{(1-x)^{2}}\quad\Rightarrow\quad 1-x=10x\quad\Rightarrow\quad x=\frac{1}{11}\ \mathrm{m}.$$

</div>
</details>

**Q11.** An infinite number of masses, each of $1\ \mathrm{kg}$, are placed on the positive $x$-axis at $1\ \mathrm{m}, 2\ \mathrm{m}, 4\ \mathrm{m}, \ldots$ from the origin. Find the magnitude of the gravitational field at the origin due to this distribution of masses.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{4G}{3}\ \mathrm{N/kg}$, along $+x$.</p>

All the masses pull the same way, so the fields add:

$$E=G\left(\frac{1}{1^{2}}+\frac{1}{2^{2}}+\frac{1}{4^{2}}+\cdots\right)=G\left(1+\frac{1}{4}+\frac{1}{16}+\cdots\right).$$

This is a geometric series with ratio $\tfrac{1}{4}$:

$$E=G\cdot\frac{1}{1-\tfrac{1}{4}}=\frac{4G}{3}.$$

</div>
</details>

**Q12.** Find the gravitational field strength at the centre of an arc of linear mass density $\lambda$ subtending an angle $2\alpha$ at the centre.

![An arc of radius R and linear density lambda subtending 2 alpha at its centre O.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p297-q12-arc.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $E=\dfrac{2G\lambda\sin\alpha}{R}$, along the bisector towards the arc.</p>

Measure the angle $\theta$ from the bisector. An element $R\,d\theta$ has mass $\lambda R\,d\theta$ and gives a field $\dfrac{G\lambda R\,d\theta}{R^{2}}$ at the centre.

Components across the bisector cancel in pairs. Along the bisector each contributes a factor $\cos\theta$:

$$E=\int_{-\alpha}^{\alpha}\frac{G\lambda}{R}\cos\theta\,d\theta=\frac{G\lambda}{R}\Big[\sin\theta\Big]_{-\alpha}^{\alpha}=\frac{2G\lambda\sin\alpha}{R}.$$

For a semicircle ($\alpha=90^\circ$) this gives $\dfrac{2G\lambda}{R}$, as used in Q2.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">295</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
