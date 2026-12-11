---
layout: default
title: "Typed p. 294"
book_page: "294"
scan: 296
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 3 (Advanced) Q5–Q7 — rod of varying density, two collinear rods, line mass on its perpendicular bisector"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=296 book_page="294" chapter="Gravitation · Day 3" prev_scan=295 prev_label="293" next_scan=297 next_label="295" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 3 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q5.** Find the gravitational force of interaction between the mass $m$ and an infinite rod of varying mass density $\lambda$ such that $\lambda(x)=\lambda/x$, where $x$ is the distance from mass $m$. Given that $m$ is placed at a distance $d$ from the end of the rod on its axis, as shown in the figure.

![Point mass m at O, on the axis of a semi-infinite rod whose near end is at distance d. The density lambda of x equals lambda over x, where x is measured from O.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p296-q5-rod.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{Gm\lambda}{2d^{2}}$, towards the rod.</p>

An element $dx$ at distance $x$ has mass $dM=\dfrac{\lambda}{x}\,dx$ and pulls $m$ with

$$dF=\frac{Gm\,dM}{x^{2}}=\frac{Gm\lambda\,dx}{x^{3}}.$$

Every element pulls the same way, so

$$F=Gm\lambda\int_{d}^{\infty}\frac{dx}{x^{3}}=Gm\lambda\left[-\frac{1}{2x^{2}}\right]_{d}^{\infty}=\frac{Gm\lambda}{2d^{2}}.$$

</div>
</details>

**Q6.** Two identical uniform rods of length $\ell$ and mass $m$ are placed along the same line so that their closer ends are a distance $d$ apart, as shown in the figure.

![Two equal rods of length ell on one line, with a gap d between their nearer ends.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p296-q6-rods.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

(a) Show that the gravitational attraction between the rods has magnitude

$$F=\frac{Gm^{2}}{\ell^{2}}\ln\frac{(d+\ell)^{2}}{d(d+2\ell)}.$$

(b) Show that $\displaystyle\lim_{d\to\infty}F=\frac{Gm^{2}}{d^{2}}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

**(a)** A point mass $dm$ on the axis of a rod (mass $m$, length $\ell$), at distance $a$ from its near end, feels

$$\frac{Gm\,dm}{a(a+\ell)}.$$

Put the first rod on $0\le x\le\ell$. An element $dm=\dfrac{m}{\ell}dx$ at $x$ is at distance $a=\ell+d-x$ from the near end of the second rod. So

$$F=\frac{Gm^{2}}{\ell}\int_{0}^{\ell}\frac{dx}{(\ell+d-x)(2\ell+d-x)}.$$

Substitute $u=\ell+d-x$, which runs from $\ell+d$ down to $d$:

$$F=\frac{Gm^{2}}{\ell}\int_{d}^{d+\ell}\frac{du}{u(u+\ell)}=\frac{Gm^{2}}{\ell}\cdot\frac{1}{\ell}\left[\ln\frac{u}{u+\ell}\right]_{d}^{d+\ell}.$$

$$=\frac{Gm^{2}}{\ell^{2}}\left[\ln\frac{d+\ell}{d+2\ell}-\ln\frac{d}{d+\ell}\right]=\frac{Gm^{2}}{\ell^{2}}\ln\frac{(d+\ell)^{2}}{d(d+2\ell)}.$$

**(b)** Write the argument of the logarithm as

$$\frac{(d+\ell)^{2}}{d(d+2\ell)}=\frac{d^{2}+2d\ell+\ell^{2}}{d^{2}+2d\ell}=1+\frac{\ell^{2}}{d^{2}+2d\ell}.$$

For large $d$ this is $1+\epsilon$ with $\epsilon\approx\dfrac{\ell^{2}}{d^{2}}$, and $\ln(1+\epsilon)\approx\epsilon$:

$$F\approx\frac{Gm^{2}}{\ell^{2}}\cdot\frac{\ell^{2}}{d^{2}}=\frac{Gm^{2}}{d^{2}}.$$

Far apart, the rods attract like two point masses.

</div>
</details>

**Q7.** Mass $M$ is distributed uniformly along a line of length $2L$. A particle of mass $m$ is at a point a distance $a$ above the centre of the line, on its perpendicular bisector (point $P$ in the figure). For the gravitational force that the line exerts on the particle, calculate the components perpendicular and parallel to the line.

![A uniform line of mass M and length 2L, with P at height a above its midpoint.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p296-q7-line.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> Perpendicular: $\dfrac{GMm}{a\sqrt{a^{2}+L^{2}}}$, towards the line. Parallel: zero.</p>

Take $x$ along the line from its centre. An element $dx$ has mass $\dfrac{M}{2L}dx$ at distance $\sqrt{a^{2}+x^{2}}$ from $P$.

**Parallel component.** Elements at $+x$ and $-x$ give equal and opposite parallel pulls, so the parallel component is zero.

**Perpendicular component.** Each element contributes its pull times $\cos\phi=\dfrac{a}{\sqrt{a^{2}+x^{2}}}$:

$$F_\perp=\int_{-L}^{L}\frac{Gm(M/2L)\,dx}{a^{2}+x^{2}}\cdot\frac{a}{\sqrt{a^{2}+x^{2}}}=\frac{GMma}{2L}\int_{-L}^{L}\frac{dx}{(a^{2}+x^{2})^{3/2}}.$$

Using $\displaystyle\int\frac{dx}{(a^{2}+x^{2})^{3/2}}=\frac{x}{a^{2}\sqrt{a^{2}+x^{2}}}$,

$$F_\perp=\frac{GMma}{2L}\cdot\frac{2L}{a^{2}\sqrt{a^{2}+L^{2}}}=\frac{GMm}{a\sqrt{a^{2}+L^{2}}}.$$

Check: for $a\gg L$ this becomes $\dfrac{GMm}{a^{2}}$, the point-mass result.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">294</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
