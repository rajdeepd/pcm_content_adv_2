---
layout: default
title: "Typed p. 109"
book_page: "109"
scan: 111
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Angular velocity of a rigid body and of a single particle"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=111 book_page="109" chapter="Rotational Mechanics · Theory" prev_scan=110 prev_label="108" next_scan=112 next_label="110" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Angular velocity of the body, and of a particle
{: .notebook-manuscript-heading}

To define the angular velocity of a rigid body about a fixed point $O$, join $O$ to any one point of the body in the plane of the motion. The angular velocity of that line is the angular velocity of the body.

The angular velocity of a **particle** about a fixed point is a different statement. Let the particle $P$ have velocity $\vec{v}$, and let its position from a fixed point $O$ be $\vec{r}$ at time $t$. In $\mathrm{d}t$ the radius turns through $\mathrm{d}\theta$. The angular speed of $P$ about $O$ is

$$\omega=\frac{\mathrm{d}\theta}{\mathrm{d}t}.$$

That equals the component of velocity perpendicular to $\vec{r}$, divided by the distance from $O$:

$$\omega=\frac{v_{\perp}}{r}.$$

### No velocity of separation
{: .notebook-manuscript-heading}

For every pair of particles of a plane rigid body, the velocity of separation or approach is zero. The velocity of a point $B$ relative to a point $A$ of the same body is perpendicular to the line $AB$. Relative to $A$, the motion of $B$ is circular.

Let the ground velocities be $\vec{v}\_{A}$ and $\vec{v}\_{B}$, and let $\theta\_{A}$ and $\theta\_{B}$ be the angles those velocities make with the line $AB$. Rigidity says the components along $AB$ match:

$$v_{A}\cos\theta_{A}=v_{B}\cos\theta_{B}.$$

The relative speed, perpendicular to $AB$, is

$$v_{BA}=v_{A}\sin\theta_{A}+v_{B}\sin\theta_{B}.$$

To an observer fixed at $A$, the point $B$ moves on a circle. With respect to any one point of the rigid body, the angular velocity of every other point is the same. That common value is the angular velocity of the body:

$$\omega_{BA}=\frac{v_{BA}}{AB}=\frac{v_{A}\sin\theta_{A}+v_{B}\sin\theta_{B}}{AB}.$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">109</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
