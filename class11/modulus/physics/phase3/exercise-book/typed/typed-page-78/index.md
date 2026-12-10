---
layout: default
title: "Typed p. 76"
book_page: "76"
scan: 78
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 15 head-on collisions — worked solution for Q19"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=78 book_page="76" chapter="Centre of Mass · Day 15" prev_scan=77 prev_label="75" next_scan=79 next_label="77" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 15</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Head-on collision (additional exercise)
{: .notebook-manuscript-heading}

**Q19.** A mass $m$ moves with velocity $v$ and collides inelastically with another identical mass. After the collision, the first mass moves with velocity $\dfrac{v}{\sqrt{3}}$ in a direction perpendicular to its initial direction of motion. Find the speed of the second mass after the collision.

(A) $\dfrac{2}{\sqrt{3}}v$ &emsp; (B) $\dfrac{v}{\sqrt{3}}$ &emsp; (C) $v$ &emsp; (D) $\sqrt{3}\,v$

The figure shows the first mass moving to the right into the second mass, which is at rest.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A) $\dfrac{2}{\sqrt{3}}v$</p>

Take the initial velocity of the first mass along $x$. After the collision its velocity is along $y$, with magnitude $v/\sqrt{3}$. There is no external force, so both components of momentum are conserved. The second mass was at rest.

$$mv=m\,v_{2x}\implies v_{2x}=v,$$

$$0=m\frac{v}{\sqrt{3}}+m\,v_{2y}\implies v_{2y}=-\frac{v}{\sqrt{3}}.$$

$$v_2=\sqrt{v^{2}+\left(\frac{v}{\sqrt{3}}\right)^{2}}=v\sqrt{1+\frac{1}{3}}=v\sqrt{\frac{4}{3}}=\frac{2v}{\sqrt{3}}.$$

The kinetic energy after the collision is $\tfrac{5}{6}mv^{2}$, and before it was $\tfrac{1}{2}mv^{2}$. The printed velocities would need a source of energy. Momentum alone still fixes the speed of the second mass, and that speed is option (A).

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">76</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
