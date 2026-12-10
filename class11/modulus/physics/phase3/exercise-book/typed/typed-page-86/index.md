---
layout: default
title: "Typed p. 84"
book_page: "84"
scan: 86
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 17 Advanced — oblique and head-on collisions of two spheres"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=86 book_page="84" chapter="Centre of Mass · Day 17 · Collisions" prev_scan=85 prev_label="83" next_scan=87 next_label="85" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 17 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q5.** Two smooth spheres $A$ and $B$, of equal radius and equal mass, move on a horizontal table with velocities $\hat{\imath}+2\hat{\jmath}$ and $-3\hat{\imath}+\hat{\jmath}$. They collide when the line of centres is parallel to $\hat{\imath}$. Find the velocities after impact if (a) $e=\dfrac{1}{2}$, (b) $e=1$, (c) the collision is perfectly inelastic.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $-2\hat{\imath}+2\hat{\jmath},\;\hat{\jmath}$ &emsp; (b) $-3\hat{\imath}+2\hat{\jmath},\;\hat{\imath}+\hat{\jmath}$ &emsp; (c) $-\hat{\imath}+2\hat{\jmath},\;-\hat{\imath}+\hat{\jmath}$</p>

The impulse is along $\hat{\imath}$, so the $\hat{\jmath}$ components stay $2$ and $1$. Along the line of centres, $u_{A}=1$ and $u_{B}=-3$.

$$v_{A}+v_{B}=-2,\qquad v_{B}-v_{A}=e\,(1-(-3))=4e.$$

(a) $e=\dfrac{1}{2}$ gives $v_{B}-v_{A}=2$, so $v_{A}=-2$, $v_{B}=0$.

(b) $e=1$ gives $v_{B}-v_{A}=4$, so $v_{A}=-3$, $v_{B}=1$.

(c) Perfectly inelastic means $e=0$, so $v_{A}=v_{B}=-1$.

</div>
</details>

**Q6.** A uniform smooth sphere moving at speed $V$ on a horizontal surface strikes an identical sphere at rest. The direction of motion makes $60^{\circ}$ with the line of centres. The coefficient of restitution is $\dfrac{1}{2}$. Find the speed of the second sphere just after impact.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{3V}{8}$</p>

Only the component along the line of centres is transferred. The approach speed along that line is $V\cos 60^{\circ}=V/2$.

For equal masses the target, which starts at rest, takes

$$v=\frac{1+e}{2}\cdot\frac{V}{2}=\frac{1+\tfrac{1}{2}}{2}\cdot\frac{V}{2}=\frac{3V}{8}.$$

Its velocity is along the line of centres, so this is its speed.

</div>
</details>

**Q7.** A $3\,\mathrm{kg}$ block $A$ moving at $4\,\mathrm{m/s}$ on a smooth table collides head-on with an $8\,\mathrm{kg}$ block $B$ moving at $1.5\,\mathrm{m/s}$ towards $A$. Take $e=\dfrac{1}{2}$.

(a) Find the final velocities.

(b) Find the impulse of reformation and the impulse of deformation.

(c) Find the maximum potential energy of deformation.

(d) Find the loss in kinetic energy.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $2\,\mathrm{m/s}$ and $\dfrac{3}{4}\,\mathrm{m/s}$ &emsp; (b) $6\,\mathrm{N\,s}$, $12\,\mathrm{N\,s}$ &emsp; (c) $33\,\mathrm{J}$ &emsp; (d) $\dfrac{99}{4}\,\mathrm{J}$</p>

Take the initial direction of $A$ as positive. Then $u_{A}=4$ and $u_{B}=-1.5$. Momentum is

$$3(4)+8(-1.5)=0,$$

so the common velocity at maximum compression is $0$, and

$$v_{B}-v_{A}=e\,(4-(-1.5))=\frac{1}{2}\times 5.5=2.75,\qquad 3v_{A}+8v_{B}=0.$$

Hence $v_{A}=-2\,\mathrm{m/s}$ and $v_{B}=+\dfrac{3}{4}\,\mathrm{m/s}$. The key quotes the speeds: $A$ at $2\,\mathrm{m/s}$ (reversed) and $B$ at $\dfrac{3}{4}\,\mathrm{m/s}$.

From $u_{A}=4$ to the common velocity $0$, the impulse on $A$ is $3\times 4=12\,\mathrm{N\,s}$. That is the impulse of deformation. From $0$ to $v_{A}=-2$ the impulse is $6\,\mathrm{N\,s}$, the impulse of reformation. Their ratio is $e$.

The kinetic energy relative to the centre of mass is the energy of deformation:

$$\frac{1}{2}\mu u_{\mathrm{rel}}^{2},\qquad \mu=\frac{3\times 8}{11}=\frac{24}{11},\qquad u_{\mathrm{rel}}=5.5.$$

$$\frac{1}{2}\times\frac{24}{11}\times(5.5)^{2}=33\,\mathrm{J}.$$

Initial kinetic energy is $\tfrac{1}{2}(3)(16)+\tfrac{1}{2}(8)(2.25)=33\,\mathrm{J}$. Final kinetic energy is $\tfrac{1}{2}(3)(4)+\tfrac{1}{2}(8)\left(\tfrac{3}{4}\right)^{2}=8.25\,\mathrm{J}$. The loss is $33-8.25=\dfrac{99}{4}\,\mathrm{J}$.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">84</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
