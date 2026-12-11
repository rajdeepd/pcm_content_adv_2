---
layout: default
title: "Typed p. 296"
book_page: "296"
scan: 298
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 3 (Advanced) Q13–Q14 — field of a thin rod, uniform field inside a spherical cavity — with the Day 3 (Advanced) answer key"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=298 book_page="296" chapter="Gravitation · Day 3" prev_scan=297 prev_label="295" next_scan=299 next_label="297" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 3 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q13.** A thin uniform rod of length $2a$ has mass $\lambda$ per unit length. Calculate the magnitude of the gravitational field strength as a function of distance $r$ from the centre of the rod along the straight line<br>(i) perpendicular to the rod and passing through the centre,<br>(ii) coinciding with the rod's axis (at points lying outside the rod).

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $E=\dfrac{2G\lambda a}{r\sqrt{r^{2}+a^{2}}}$ &nbsp; (ii) $E=\dfrac{2G\lambda a}{r^{2}-a^{2}}$</p>

**(i) On the perpendicular bisector.** Take an element $dx$ at distance $x$ from the centre. Its distance from the point is $\sqrt{r^{2}+x^{2}}$. Components along the rod cancel in pairs. The components towards the rod add, each with a factor $\dfrac{r}{\sqrt{r^{2}+x^{2}}}$:

$$E=\int_{-a}^{a}\frac{G\lambda\,r\,dx}{(r^{2}+x^{2})^{3/2}}$$

$$=G\lambda r\left[\frac{x}{r^{2}\sqrt{r^{2}+x^{2}}}\right]_{-a}^{a}$$

$$=\frac{2G\lambda a}{r\sqrt{r^{2}+a^{2}}}.$$

The field points towards the centre of the rod.

**(ii) On the axis, $r>a$.** All elements pull the same way. An element at $x$ is at distance $r-x$:

$$E=\int_{-a}^{a}\frac{G\lambda\,dx}{(r-x)^{2}}=G\lambda\left[\frac{1}{r-x}\right]_{-a}^{a}$$

$$=G\lambda\left(\frac{1}{r-a}-\frac{1}{r+a}\right)=\frac{2G\lambda a}{r^{2}-a^{2}}.$$

Check: for $r\gg a$ both results tend to $\dfrac{G(2a\lambda)}{r^{2}}$, the field of a point mass $2a\lambda$.

</div>
</details>

**Q14.** A sphere of radius $R$ has its centre at the origin. It has a uniform mass density $\rho_0$ except that there is a spherical hole of radius $r=R/2$ whose centre is at $x=R/2$ as in the figure. Show that the gravitational field inside the hole is uniform, and find its magnitude and direction.

![A solid sphere of radius R and density rho-zero centred at O, with a dashed spherical hole of radius R/2 centred at x = R/2 on the x-axis; the hole passes through O and touches the outer surface.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p298-q14-cavity.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\vec{g}=-\dfrac{2\pi G\rho_0R}{3}\,\hat{i}$, uniform, pointing in the $-x$ direction (from the hole's centre towards $O$).</p>

Inside a uniform solid sphere of density $\rho$, at position $\vec{r}$ from its centre,

$$\vec{g}=-\frac{4}{3}\pi G\rho\,\vec{r}.$$

Treat the body as a full sphere of density $\rho_0$ plus a small sphere of density $-\rho_0$ filling the hole. Let the hole's centre be at $\vec{d}=\tfrac{R}{2}\hat{i}$. For a point inside the hole at $\vec{r}$:

$$\vec{g}=-\frac{4}{3}\pi G\rho_0\vec{r}+\frac{4}{3}\pi G\rho_0(\vec{r}-\vec{d})$$

$$=-\frac{4}{3}\pi G\rho_0\,\vec{d}.$$

The $\vec{r}$ terms cancel, so the field is the same at every point of the hole. With $\vec{d}=\tfrac{R}{2}\hat{i}$:

$$\vec{g}=-\frac{2\pi G\rho_0R}{3}\,\hat{i},\qquad g=\frac{2\pi G\rho_0R}{3}.$$

</div>
</details>

</div>

<p class="booklet-section">Day 3 (Advanced) · Answer &amp; key</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

| Q | Answer |
|---|---|
| 1 | $\dfrac{a}{r^{2}}$ |
| 2 | $\dfrac{2\pi GMm}{L^{2}}$ |
| 3 | (a) $F=\dfrac{GMm}{r^{2}}$ &nbsp; (b) $4F$ |
| 4 | (a) zero &nbsp; (b) $2Gm^{2}$ along $GA$ |
| 5 | $\dfrac{Gm\lambda}{2d^{2}}$ |
| 6 | — (not printed) |
| 7 | Parallel $=$ zero, perpendicular $=\dfrac{GMm}{a\sqrt{L^{2}+a^{2}}}$ |
| 8 | $4.8\times10^{-5}\ \mathrm{N}$ |
| 9 | $31.2\,G\ \mathrm{m/s^{2}}=2.1\times10^{-9}\ \mathrm{m/s^{2}}$ |
| 10 | $\dfrac{1}{11}\ \mathrm{m}$ from the $100\ \mathrm{kg}$ body |
| 11 | $\dfrac{4G}{3}$ |
| 12 | $\dfrac{2G\lambda}{R}\sin\alpha$ |
| 13 | (i) $\dfrac{2G\lambda a}{r\sqrt{r^{2}+a^{2}}}$ &nbsp; (ii) $\dfrac{2G\lambda a}{r^{2}-a^{2}}$ |
| 14 | $\vec{g}=-\dfrac{2\pi G\rho_0R}{3}\,\hat{i}$ |

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">296</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
