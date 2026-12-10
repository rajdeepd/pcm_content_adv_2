---
layout: default
title: "Typed p. 83"
book_page: "83"
scan: 85
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 17 Advanced — collisions of spheres and a ball bouncing on the ground"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=85 book_page="83" chapter="Centre of Mass · Day 17 · Collisions" prev_scan=84 prev_label="82" next_scan=86 next_label="84" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 17 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Collisions
{: .notebook-manuscript-heading}

Smooth spheres. The impulse at impact is along the common normal. The velocity component along the tangent does not change. Along the normal,

$$e=\frac{\text{relative speed of separation}}{\text{relative speed of approach}}.$$

**Q1.** Two billiard balls of the same size and mass are in contact on a billiard table. A third ball of the same mass and size strikes them symmetrically and remains at rest after the impact. Find the coefficient of restitution between the balls.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $e=\dfrac{2}{3}$</p>

At the impact the three centres form an equilateral triangle, so each line of centres from the incoming ball makes $30^{\circ}$ with its velocity.

Let the incoming speed be $u$. By symmetry the two targets leave along their lines of centres, each with speed $v$, and the incoming ball stops.

Momentum along the symmetry line:

$$mu=2\,mv\cos 30^{\circ}=mv\sqrt{3},\qquad v=\frac{u}{\sqrt{3}}.$$

Along one line of centres the approach speed is $u\cos 30^{\circ}=u\sqrt{3}/2$, and the separation speed is $v$.

$$e=\frac{v}{u\sqrt{3}/2}=\frac{u/\sqrt{3}}{u\sqrt{3}/2}=\frac{2}{3}.$$

</div>
</details>

**Q2.** A smooth sphere moving on a horizontal surface hits a vertical wall. The velocity just before impact, the direction of the wall, and the coefficient of restitution are printed on the scan. Find the velocity after impact.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $-\hat{\imath}+2\hat{\jmath}$</p>

The wall is vertical, so the impulse is horizontal. The component parallel to the wall is unchanged, and the normal component reverses and is multiplied by $e$. With the vectors printed on the scan, that leaves $-\hat{\imath}+2\hat{\jmath}$.

</div>
</details>

**Q3.** A ball is projected from the ground at some angle with the horizontal. The coefficient of restitution between the ball and the ground is $e$. Let $a$, $b$ and $c$ be the ratio of the times of flight, the horizontal ranges and the maximum heights in two successive paths. Find $a$, $b$ and $c$ in terms of $e$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{1}{e},\;\dfrac{1}{e},\;\dfrac{1}{e^{2}}$</p>

The ground reverses the vertical velocity and multiplies it by $e$. The horizontal velocity is unchanged.

Time of flight and horizontal range are both proportional to the vertical speed at the start of that path, so each is $e$ times the previous one. The ratio of an earlier path to the next is $1/e$.

Maximum height is proportional to the square of the vertical speed, so that ratio is $1/e^{2}$.

$$a=\frac{1}{e},\qquad b=\frac{1}{e},\qquad c=\frac{1}{e^{2}}.$$

</div>
</details>

**Q4.** A smooth sphere of mass $m$ moving on a horizontal plane collides with a vertical wall. The velocity, the direction of the wall and the coefficient of restitution are printed on the scan. Find

(a) the velocity of the sphere after impact,

(b) the loss in kinetic energy,

(c) the impulse on the sphere.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $-\dfrac{3}{2}\hat{\imath}+\hat{\jmath}$ &emsp; (b) $\dfrac{27}{8}m$ &emsp; (c) $-\dfrac{9}{2}m\,\hat{\imath}$</p>

Same rule as Q2: the component parallel to the wall is kept, and the normal component is multiplied by $-e$. The printed key on p.&nbsp;86 gives the three results above. The impulse is the change in momentum, which is only in the normal direction.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">83</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
