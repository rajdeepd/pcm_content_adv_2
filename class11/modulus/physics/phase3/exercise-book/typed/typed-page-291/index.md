---
layout: default
title: "Typed p. 289"
book_page: "289"
scan: 291
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 2 (Mains) Q1–Q10 — gravitational field intensity and neutral points, with worked solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=291 book_page="289" chapter="Gravitation · Day 2" prev_scan=290 prev_label="288" next_scan=292 next_label="290" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 2 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** Which of the following is true?<br>(A) Gravitational field intensity is a vector quantity.<br>(B) Range of gravitational field is infinite.<br>(C) Unit of gravitational intensity is $\mathrm{N/kg}$.<br>(D) All of the above

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (D)</p>

Field intensity is force per unit mass, $\vec{I}=\vec{F}/m$, so it has a direction and is a vector, with unit $\mathrm{N/kg}$. It falls as $1/r^{2}$ but never becomes exactly zero, so its range is infinite. All three statements are true.

</div>
</details>

**Q2.** Which of the following is true?<br>(A) Gravitational field due to a body extends till a finite distance.<br>(B) Strength of gravitational intensity increases moving away from a body.<br>(C) Strength of gravitational intensity decreases moving away from a body.<br>(D) At infinity, strength is not zero.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

Outside a body, $I=\dfrac{GM}{r^{2}}$. It decreases as $r$ grows, reaches zero only as $r\to\infty$, and never cuts off at a finite distance. That rules out (A), (B) and (D).

</div>
</details>

**Q3.** The gravitational field intensity due to a particle of mass $m$ at $5\ \mathrm{m}$ is $40\ \mathrm{N/kg}$. Find its value at $10\ \mathrm{m}$.<br>(A) $160\ \mathrm{N/kg}$<br>(B) $220\ \mathrm{N/kg}$<br>(C) $10\ \mathrm{N/kg}$<br>(D) $80\ \mathrm{N/kg}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C) $10\ \mathrm{N/kg}$</p>

$I\propto 1/r^{2}$, so doubling the distance divides the intensity by $4$:

$$I_{10}=40\times\left(\frac{5}{10}\right)^{2}=10\ \mathrm{N/kg}.$$

</div>
</details>

**Q4.** Calculate the intensity of the gravitational field due to mass $2m$ at $A$ and $B$ respectively. The mass $2m$ is at the origin, $A$ is on the $x$-axis at distance $a$, and $B$ is on the $y$-axis at distance $3a$.

![Mass 2m at the origin. Point A is on the x-axis at distance a; point B is on the y-axis at distance 3a.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p291-q4-axes.svg){: style="width:min(100%,240px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

(A) $\dfrac{2Gm}{a^{2}}(+\hat{i}),\ \dfrac{2Gm}{9a^{2}}(-\hat{j})$<br>(B) $\dfrac{2Gm}{a^{2}}(-\hat{i}),\ \dfrac{2Gm}{9a^{2}}(+\hat{j})$<br>(C) $\dfrac{2Gm}{a^{2}}(-\hat{i}),\ \dfrac{2Gm}{9a^{2}}(-\hat{j})$<br>(D) $\dfrac{2Gm}{a^{2}}(+\hat{i}),\ \dfrac{2Gm}{9a^{2}}(+\hat{j})$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

The field always points **towards** the mass.

At $A$, the mass is at distance $a$ in the $-x$ direction:

$$\vec{I}_A=\frac{G(2m)}{a^{2}}(-\hat{i})=\frac{2Gm}{a^{2}}(-\hat{i}).$$

At $B$, the mass is at distance $3a$ in the $-y$ direction:

$$\vec{I}_B=\frac{G(2m)}{(3a)^{2}}(-\hat{j})=\frac{2Gm}{9a^{2}}(-\hat{j}).$$

</div>
</details>

**Q5.** The gravitational field intensity due to a particle of mass $M$ at a position $\vec{r}$ with respect to itself can be written as<br>(A) $\vec{I}=\dfrac{Gm}{r^{2}}$<br>(B) $\vec{I}=\dfrac{Gm}{r^{2}}(\hat{r})$<br>(C) $\vec{I}=\dfrac{Gm}{r^{2}}(-\hat{r})$<br>(D) $\vec{I}=\dfrac{GMm}{r^{2}}(-\hat{r})$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

$\hat{r}$ points from the mass to the field point, and the field points back towards the mass, so

$$\vec{I}=\frac{GM}{r^{2}}(-\hat{r}).$$

(A) is not a vector, (B) points the wrong way, and (D) is a force, not a field. The options print the mass as $m$; read it as the source mass $M$.

</div>
</details>

**Q6.** A neutral point is a point where<br>(A) $I_{\text{net}}=0$<br>(B) $I_{\text{net}}\neq 0$<br>(C) At infinity<br>(D) None of these

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A)</p>

A neutral (null) point is where the fields of the masses cancel, so the net intensity is zero. A particle placed there feels no gravitational force.

</div>
</details>

**Q7.** The neutral point is closer to the<br>(A) Heavier particle<br>(B) Lighter particle<br>(C) Midpoint of the two particles<br>(D) All of the above

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B)</p>

At the neutral point $\dfrac{Gm_1}{x_1^{2}}=\dfrac{Gm_2}{x_2^{2}}$, so $\dfrac{x_1}{x_2}=\sqrt{\dfrac{m_1}{m_2}}$. The smaller mass needs the smaller distance to produce an equal field, so the point lies nearer the lighter particle.

</div>
</details>

**Q8.** For the net intensity to be zero at a neutral point due to two particles, the field intensities due to the two particles will be<br>(A) Opposite to each other<br>(B) Equal in magnitude<br>(C) Both (A) and (B)<br>(D) None of these

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

Two vectors add to zero only when they are equal in magnitude **and** opposite in direction.

</div>
</details>

**Q9.** The distance between the centre of a planet and its satellite is $D$, and the mass of the planet is $49$ times that of the satellite. At what distance from the centre of the planet will the gravitational field be zero?<br>(A) $\dfrac{7D}{8}$<br>(B) $\dfrac{D}{2}$<br>(C) $\dfrac{D}{7}$<br>(D) $\dfrac{9D}{10}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A) $\dfrac{7D}{8}$</p>

Let the satellite have mass $m$ and the null point be at distance $x$ from the planet, between the two:

$$\frac{G(49m)}{x^{2}}=\frac{Gm}{(D-x)^{2}}.$$

Taking square roots, $7(D-x)=x$, so

$$x=\frac{7D}{8}.$$

As Q7 predicts, this is nearer the lighter satellite.

</div>
</details>

**Q10.** A point mass $m$ is kept at each of the eight vertices of a cube. The gravitational field intensity is zero at<br>(A) Each face centre<br>(B) Each edge centre<br>(C) The body centre<br>(D) It cannot be zero anywhere

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

The vertices form four pairs, each pair at opposite ends of a body diagonal. The body centre is the midpoint of every diagonal, so each pair gives equal and opposite fields there, and the total is zero.

At a face centre the four vertices of that face cancel each other, but the four vertices of the opposite face all pull away from the face, so the field is not zero. An edge centre is similarly unbalanced.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">289</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
