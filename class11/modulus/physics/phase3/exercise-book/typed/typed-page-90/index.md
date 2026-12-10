---
layout: default
title: "Typed p. 88"
book_page: "88"
scan: 90
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Which forces are impulsive in a collision — weights, springs, normals and friction"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=90 book_page="88" chapter="Centre of Mass · Impulse" prev_scan=89 prev_label="87" next_scan=91 next_label="89" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Impulse</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Important points
{: .notebook-manuscript-heading}

1. Usually, colliding forces are impulsive in nature.

2. Gravitational force and spring force are always non-impulsive.

3. Normal force and frictional force may be impulsive or non-impulsive. It depends on the situation.

4. In case of collision, normal forces at the surface of collision are always impulsive.

<div class="info-card" markdown="1">

**Why gravity and a spring never count**

An impulse is the time-integral of a force, from the theorem on the previous page:

$$\vec{J}=\int\vec{F}\,\mathrm{d}t.$$

A collision lasts a very short time $\Delta t$. If the force stays of some ordinary finite size $F$ throughout that time, the integral collapses to

$$J\approx F\,\Delta t.$$

Gravity is $mg$ and a spring force is $kx$. Neither grows when $\Delta t$ shrinks, so $J$ vanishes beside a blow whose impulse stays finite. That is why point 2 calls both of them non-impulsive, and why the weights in the examples below are non-impulsive too.

A normal or a friction can go either way. If the surface has to stop an overlap in that same instant, $N$ becomes huge and

$$J=\int N\,\mathrm{d}t$$

stays finite even though $\Delta t$ does not. If the normal only has to hold a weight, it stays ordinary and its impulse vanishes with $\Delta t$.

</div>

### Example 1

![Two blocks approaching each other. At the contact, N1 on each block points away from the other block. Under each block the ground normal points up and the weight points down.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p90-blocks.svg){: style="width:min(100%,460px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

If two blocks are colliding as shown in the above figure. $N_{1}$ is the normal reaction at the surface of collision.

Therefore $N_{1}$ is impulsive.

The weights are also non-impulsive.

If the surface between the ground and the blocks is rough, then the friction between the ground and the blocks is non-impulsive.

<div class="info-card" markdown="1">

**What $(W_{f})_{\mathrm{boat}}$ is doing on this line**

On the scan, the word “But” is followed by a formula for the work done by friction on a boat. That formula is the other side of the sheet. It is not a step from $N_{1}$ to the weights.

The other problem is a man of mass $m$ walking a distance $\ell$ along a boat of mass $M$, with acceleration $a$ relative to the boat. Nothing external pushes the system horizontally, so the boat’s acceleration relative to the ground is

$$a_{\mathrm{boat}}=\frac{ma}{m+M},$$

and while the man walks $\ell$ relative to the boat, the boat itself moves $m\ell/(m+M)$. Friction on the boat equals $M$ times that acceleration. Work is that force times the boat’s own displacement:

$$(W_{f})_{\mathrm{boat}}=\left(\frac{Mma}{m+M}\right)\left(\frac{m\ell}{m+M}\right)=\frac{Mm^{2}a\ell}{(m+M)^{2}}.$$

The words of this page under that formula are the two sentences above: the weights are also non-impulsive, and so is friction with the ground.

**Which force is the sudden one**

The faces must not pass through each other. Along the contact normal the closing speed drops by a finite amount $\Delta v$ in the collision time $\Delta t$. For a block of mass $m$ that change of momentum is the impulse of the contact normal:

$$J_{1}=m\,\Delta v.$$

The average contact force over the blow is that impulse divided by the duration:

$$\langle N_{1}\rangle=\frac{J_{1}}{\Delta t}=\frac{m\,\Delta v}{\Delta t}.$$

$m\,\Delta v$ stays finite while $\Delta t$ goes to zero, so $N_{1}$ becomes huge. Point 4: the normal at the surface of collision is impulsive.

The weights are gravity, so point 2 already says they are not impulsive. Vertically the blocks are not jerked, and the ground normal only balances the weight:

$$N=mg.$$

Friction at that surface cannot exceed $\mu$ times this normal,

$$f\le\mu N=\mu mg,$$

so its impulse during the blow is at most

$$J_{f}\le\mu mg\,\Delta t.$$

The right side vanishes with the collision time. Friction between the ground and the blocks is non-impulsive.

</div>

### Example 2

Consider the collision between two spheres as shown.

![A large sphere and a smaller sphere, both on the ground, touching. N1 lies along the common normal. The ground normals are N2 under the large sphere and N3 under the small sphere.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p90-spheres.svg){: style="width:min(100%,420px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

Here $N_{1}$ is impulsive, because it is the normal force at the surface of collision.

From the FBD of the large sphere,

![Free-body diagram of the large sphere: ground normal N2 up, weight down, contact force N1 at an angle theta to the vertical, friction along the ground.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p90-large-fbd.svg){: style="width:min(100%,260px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<div class="formula-box" markdown="1">

$$N_{2}=mg-N_{1}\cos\theta.$$

</div>

<div class="info-card" markdown="1">

**Where $N_{2}=mg-N_{1}\cos\theta$ comes from**

On the free-body diagram, $\theta$ is the angle between the contact force and the upward vertical. Split that force into an upward part and a horizontal part:

$$N_{1}\cos\theta\quad\text{upward},\qquad N_{1}\sin\theta\quad\text{horizontal}.$$

Friction $f_{k}$ is along the ground, so it has no vertical part and does not enter the line below.

While the large sphere stays on the ground, the ground stops any vertical motion and the vertical acceleration is zero. Take upward as positive. The vertical forces are the ground normal up, the upward part of the contact force, and the weight down:

$$N_{2}+N_{1}\cos\theta-mg=0.$$

Solve for the ground normal. That is the result in the box:

$$N_{2}=mg-N_{1}\cos\theta.$$

The contact force is the impulsive one, so its upward part is huge. The ground can only push. If that upward part exceeds the weight, the equation would need a negative ground normal,

$$N_{1}\cos\theta>mg,$$

which the floor cannot supply. $N_{2}$ falls to zero instead, and the sphere leaves the surface. The next page reads that conclusion, and then the friction under each sphere.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">88</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
