---
layout: default
title: "Typed p. 105"
book_page: "105"
scan: 107
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Rigid body, plane motion, and pure translation"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=107 book_page="105" chapter="Rotational Mechanics · Theory" prev_scan=106 prev_label="104" next_scan=108 next_label="106" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Rigid body
{: .notebook-manuscript-heading}

A rigid body is a system of particles in which the distance between each pair of particles stays constant in time. It is a mathematical idea: a real system is treated as rigid only while it satisfies that condition.

This chapter is limited to **plane motion**. Every particle stays at a constant distance from a fixed reference plane, so the particles move in parallel planes. The motion of the body is the motion of one representative slab in that plane.

Plane motion falls into three kinds:

1. Pure translation.
2. Pure rotation (rotation about a fixed axis).
3. General plane motion, a combination of translation and rotation.

### 1. Pure translation
{: .notebook-manuscript-heading}

A motion is a translation if any straight line drawn on the body keeps the same direction. Every particle then moves on a path parallel to the path of every other particle.

- If those paths are straight, the translation is **rectilinear**.
- If those paths are curved, the translation is **curvilinear**.

Consider a rigid slab in translation, and let $A$ and $B$ be two of its particles at time $t$. At time $t+\Delta t$ they are at $A'$ and $B'$. The line $A'B'$ is parallel to $AB$, and $A'B'=AB$ because the slab is rigid, so $ABB'A'$ is a parallelogram. The displacements $\Delta\vec{r}\_{A}$ and $\Delta\vec{r}\_{B}$ during $\Delta t$ have the same magnitude and the same direction:

$$\frac{\Delta\vec{r}_{B}}{\Delta t}=\frac{\Delta\vec{r}_{A}}{\Delta t}.$$

The limit $\Delta t\to 0$ is

$$\vec{v}_{B}=\vec{v}_{A}. \qquad (1)$$

The same argument applied to the velocity changes gives $\Delta\vec{v}\_{B}/\Delta t=\Delta\vec{v}\_{A}/\Delta t$, and

$$\vec{a}_{B}=\vec{a}_{A}.$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">105</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
