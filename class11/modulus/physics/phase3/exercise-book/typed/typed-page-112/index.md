---
layout: default
title: "Typed p. 110"
book_page: "110"
scan: 112
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Uniform and uniformly accelerated rotation, and v = ωr"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=112 book_page="110" chapter="Rotational Mechanics · Theory" prev_scan=111 prev_label="109" next_scan=113 next_label="111" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### 5. One angular velocity inside the body
{: .notebook-manuscript-heading}

The angular velocity of one particle of the rigid body relative to any other particle of the same body is the same number, and it equals the angular velocity of the body. The angular velocity of different points of the body about some **outside** fixed point need not be the same.

Two cases come up again and again for rotation about a fixed axis.

**Uniform rotation.** The angular acceleration is zero, so $\omega$ is constant and

$$\theta=\theta_{0}+\omega t.$$

**Uniformly accelerated rotation.** $\alpha$ is constant. With $\theta\_{0}$ and $\omega\_{0}$ the values at $t=0$,

$$\omega=\omega_{0}+\alpha t,$$

$$\theta=\theta_{0}+\omega_{0}t+\frac{1}{2}\alpha t^{2},$$

$$\omega^{2}=\omega_{0}^{2}+2\alpha(\theta-\theta_{0}).$$

<div class="info-card" markdown="1">

**When $\alpha$ is not constant,** go back to the definitions:

$$\omega=\frac{\mathrm{d}\theta}{\mathrm{d}t},\qquad \alpha=\frac{\mathrm{d}\omega}{\mathrm{d}t}=\frac{\mathrm{d}^{2}\theta}{\mathrm{d}t^{2}}=\omega\frac{\mathrm{d}\omega}{\mathrm{d}\theta}.$$

</div>

### Linear and angular variables
{: .notebook-manuscript-heading}

Consider a point $P$ of the body. It travels on a circle of radius $r$ and centre $O$, the foot of the perpendicular from $P$ to the axis.

**Position.** $\vec{r}$ runs from $O$ to $P$.

**Velocity.** The speed is

$$v=\omega r. \qquad (i)$$

The direction of $\vec{v}$ is tangent to the circle. The next page writes the same fact as a cross product.

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">110</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
