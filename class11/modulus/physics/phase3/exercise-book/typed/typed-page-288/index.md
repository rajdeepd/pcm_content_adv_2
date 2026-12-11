---
layout: default
title: "Typed p. 286"
book_page: "286"
scan: 288
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation theory — disc field in terms of θ; field of a uniform thin spherical shell outside and inside"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=288 book_page="286" chapter="Gravitation · Day 1" prev_scan=287 prev_label="285" next_scan=289 next_label="287" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 1</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

The equation may be expressed in terms of the angle $\theta$ subtended by a radius of the disc at $P$ as

$$\boxed{E=\frac{2GM}{R^{2}}\left(1-\cos\theta\right)}$$

### 4. Field due to a uniform thin spherical shell
{: .notebook-manuscript-heading}

Consider a thin spherical shell of mass $M$ and radius $R$, as shown in the figure. $r$ is the distance of point $P$ from the centre $O$.

The shaded ring has mass $dm=\dfrac{M}{2}\sin\theta\,d\theta$. The field at $P$ due to this ring is

$$dE=\frac{G\,dm}{z^{2}}\cos\alpha$$

$$=\frac{GM}{2}\,\frac{\sin\theta\,d\theta\cos\alpha}{z^{2}}\qquad\text{…(i)}$$

![A thin spherical shell of radius R and centre O. A thin ring is shaded on the shell, cut at angle theta from the axis OP with angular width d-theta; its radius is R sin theta and its arc width is R d-theta. A is a point on the ring, z is the distance AP, alpha is the angle between AP and the axis at P, and r is the distance OP.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p288-shell-ring.svg){: style="width:min(100%,440px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

From the triangle $OAP$,

$$z^{2}=R^{2}+r^{2}-2Rr\cos\theta.$$

Differentiating on both sides, $2z\,dz=2Rr\sin\theta\,d\theta$, or

$$\sin\theta\,d\theta=\frac{z\,dz}{Rr}.\qquad\text{…(ii)}$$

Also from the triangle $OAP$,

$$R^{2}=z^{2}+r^{2}-2zr\cos\alpha,$$

or

$$\cos\alpha=\frac{z^{2}+r^{2}-R^{2}}{2zr}.\qquad\text{…(iii)}$$

Putting (ii) and (iii) in (i),

$$dE=\frac{GM}{4Rr^{2}}\left(1-\frac{R^{2}-r^{2}}{z^{2}}\right)dz,$$

or

$$\int dE=\frac{GM}{4Rr^{2}}\left(z+\frac{R^{2}-r^{2}}{z}\right).$$

**Case I: $P$ is outside the shell ($r>R$).**

In this case $z$ varies from $r-R$ to $r+R$. The field due to the whole shell is

$$E=\frac{GM}{4Rr^{2}}\left[z+\frac{R^{2}-r^{2}}{z}\right]_{r-R}^{r+R}$$

$$\Rightarrow\quad\boxed{E=\frac{GM}{r^{2}}\quad(r>R)}$$

The shell may be treated as a point particle of the same mass placed at its centre to calculate the gravitational field at an external point.

**Case II: $P$ is inside the shell ($r<R$).**

In this case $z$ varies from $R-r$ to $R+r$. The field at $P$ due to the whole shell is

$$E=\frac{GM}{4Rr^{2}}\left[z+\frac{R^{2}-r^{2}}{z}\right]_{R-r}^{R+r}$$

$$\Rightarrow\quad\boxed{E=0\quad(r<R)}$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">286</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
