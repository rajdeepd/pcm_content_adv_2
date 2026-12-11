---
layout: default
title: "Typed p. 293"
book_page: "293"
scan: 295
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 3 (Advanced) Q1–Q4 — inverse-fourth law, semicircular wire, superposition, masses on a triangle"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=295 book_page="293" chapter="Gravitation · Day 3" prev_scan=294 prev_label="292" next_scan=296 next_label="294" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 3 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** The distance between two bodies $A$ and $B$ is $r$. Taking the gravitational force according to the inverse-square law, the acceleration of body $A$ is $a$. If the gravitational force followed an inverse fourth-power law instead, what would the acceleration of body $A$ be?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{a}{r^{2}}$</p>

With the inverse-square law, the acceleration of $A$ due to $B$ (mass $M$) is

$$a=\frac{GM}{r^{2}}.$$

With an inverse fourth-power law of the same strength constant,

$$a'=\frac{GM}{r^{4}}=\frac{GM}{r^{2}}\cdot\frac{1}{r^{2}}=\frac{a}{r^{2}}.$$

</div>
</details>

**Q2.** Find the force of attraction on a particle of mass $m$ placed at the centre of a semicircular wire of length $L$ and mass $M$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{2\pi GMm}{L^{2}}$, along the symmetry axis towards the wire.</p>

The semicircle has $\pi R=L$, so $R=\dfrac{L}{\pi}$ and $\lambda=\dfrac{M}{L}$.

An arc subtending $2\alpha$ gives a field $\dfrac{2G\lambda\sin\alpha}{R}$ at its centre. For a semicircle $\alpha=90^\circ$:

$$E=\frac{2G\lambda}{R}=\frac{2G(M/L)}{L/\pi}=\frac{2\pi GM}{L^{2}}.$$

$$F=mE=\frac{2\pi GMm}{L^{2}}.$$

</div>
</details>

**Q3.** The gravitational force between two point masses $m$ and $M$ separated by a distance $r$ is $F$. Now if a point mass $3m$ is placed next to $m$, what will be (a) the force on $M$ due to $m$, (b) the total force on $M$?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $F$ (b) $4F$</p>

**(a)** Gravitational forces superpose: the force between $m$ and $M$ does not depend on any other mass nearby. It stays $F$.

**(b)** The mass $3m$ is next to $m$, so it is also at distance $r$ from $M$ and pulls in the same direction with $3F$. The total is

$$F+3F=4F.$$

</div>
</details>

**Q4.** Three equal masses of $m\ \mathrm{kg}$ each are fixed at the vertices of an equilateral triangle $ABC$.

![Equilateral triangle ABC with its centroid G joined to each vertex.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p295-q4-triangle.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

(a) What is the force acting on a mass $2m$ placed at the centroid $G$ of the triangle?<br>(b) What is the force if the mass at vertex $A$ is doubled?<br>Take $AG=BG=CG=1\ \mathrm{m}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) zero (b) $2Gm^{2}\ \mathrm{N}$, along $GA$.</p>

**(a)** Each vertex pulls $2m$ with the same magnitude $\dfrac{G(m)(2m)}{1^{2}}=2Gm^{2}$, along $GA$, $GB$ and $GC$. These are three equal vectors at $120^\circ$ to each other, so they add to zero.

**(b)** Doubling the mass at $A$ is the same as adding an extra mass $m$ at $A$ to the balanced arrangement of part (a). Only that extra mass contributes:

$$F=\frac{G(m)(2m)}{1^{2}}=2Gm^{2}\ \mathrm{N},$$

directed from $G$ towards $A$.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">293</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
