---
layout: default
title: "Typed p. 108"
book_page: "108"
scan: 110
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Angular velocity, angular acceleration, and why the reference point does not matter"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=110 book_page="108" chapter="Rotational Mechanics · Theory" prev_scan=109 prev_label="107" next_scan=111 next_label="109" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### 3. Angular velocity
{: .notebook-manuscript-heading}

The time rate of change of the angular position is the angular velocity $\omega$,

$$\omega=\frac{\mathrm{d}\theta}{\mathrm{d}t}.$$

Angular velocity is a vector along the axis of rotation. It points out of the plane of the paper when the rotation is counterclockwise, and into the plane when the rotation is clockwise.

### 4. Angular acceleration
{: .notebook-manuscript-heading}

The time rate of change of the angular velocity is the angular acceleration $\alpha$,

$$\alpha=\frac{\mathrm{d}\omega}{\mathrm{d}t}=\frac{\mathrm{d}^{2}\theta}{\mathrm{d}t^{2}}.$$

$\vec{\alpha}$ points the same way as $\vec{\omega}$ when $\omega$ is increasing, and the opposite way when $\omega$ is decreasing.

<div class="info-card" markdown="1">

**Notes**

1. In this chapter the axis is perpendicular to the figure, so a signed scalar is enough. A positive $\omega$ or $\alpha$ means counterclockwise, and a negative value means clockwise.

2. The values of $\omega$ and $\alpha$ do not depend on which point of the slab is used. If $P'$ is used instead of $P$, the new coordinate $\theta'$ differs from $\theta$ by the constant angle $\angle P'OP$. Let that constant angle be $\theta\_{0}$. Then

$$\theta'=\theta_{0}+\theta,\qquad \frac{\mathrm{d}\theta'}{\mathrm{d}t}=\frac{\mathrm{d}\theta}{\mathrm{d}t},$$

so $\omega'=\omega$ and $\alpha'=\alpha$.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">108</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
