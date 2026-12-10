---
layout: default
title: "Typed p. 111"
book_page: "111"
scan: 113
parent: Typed pages
grand_parent: Phase and Ex Book
description: "v = ω × r, and the tangential and normal accelerations"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=113 book_page="111" chapter="Rotational Mechanics · Theory" prev_scan=112 prev_label="110" next_scan=114 next_label="112" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

Both the size and the direction of $\vec{v}$ are contained in the cross product. $\vec{r}$ may be drawn from any point on the axis to $P$:

$$\vec{v}=\vec{\omega}\times\vec{r}.$$

The magnitude is $v=\omega r\sin\phi$. For a point of a body spinning about a fixed axis, $\vec{r}$ can be taken in the plane of the motion, perpendicular to the axis, so $\sin\phi=1$ and $v=\omega r$, which is equation (i) of the previous page.

![Point P moves on a circle about O. v is tangent, a-sub-n points at O, and a-sub-t is along the tangent.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p113-accel.svg){: style="width:min(100%,320px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

**Acceleration.** Differentiate $\vec{v}=\vec{\omega}\times\vec{r}$:

$$\vec{a}=\frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t}\times\vec{r}+\vec{\omega}\times\frac{\mathrm{d}\vec{r}}{\mathrm{d}t}=\vec{\alpha}\times\vec{r}+\vec{\omega}\times\vec{v}.$$

Since $\vec{v}=\vec{\omega}\times\vec{r}$,

$$\vec{a}=\vec{\alpha}\times\vec{r}+\vec{\omega}\times(\vec{\omega}\times\vec{r}). \qquad (iii)$$

The first term has magnitude $a\_{t}=\alpha r\sin\phi=\alpha r$ when $\vec{r}$ is perpendicular to the axis. It is the **tangential** acceleration, the rate of change of the speed, and it can also be written

$$a_{t}=\frac{\mathrm{d}v}{\mathrm{d}t}. \qquad (iv)$$

If the speed of $P$ is increasing, $\vec{a}\_{t}$ is along $\vec{v}$. If the speed is decreasing, $\vec{a}\_{t}$ is opposite $\vec{v}$. If the speed is constant, $\vec{a}\_{t}=\vec{0}$.

The second term has magnitude $a\_{n}=\omega^{2}r$. It is the **normal** acceleration, the rate of change of the direction of the velocity, and it always points toward the centre $O$. So

$$\vec{a}=\vec{a}_{t}+\vec{a}_{n}=\vec{\alpha}\times\vec{r}-\omega^{2}\vec{r}.$$

The two components are perpendicular, and

$$a=\sqrt{a_{t}^{2}+a_{n}^{2}}.$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">111</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
