---
layout: default
title: "Typed p. 89"
book_page: "89"
scan: 91
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Impulsive tension in a string — one end fixed, or both ends free"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=91 book_page="89" chapter="Centre of Mass · Impulse" prev_scan=90 prev_label="88" next_scan=92 next_label="90" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Impulse</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

Here $N_{2}$ is less than $mg$, or the sphere may leave the surface also. Therefore the ground normal is non-impulsive.

The frictional force between the ball and the ground is non-impulsive.

<div class="info-card" markdown="1">

**Why the ground under the large sphere stays ordinary**

The previous page resolved the contact force. While the large sphere is still on the ground, upward positive,

$$N_{2}+N_{1}\cos\theta-mg=0,$$

so

$$N_{2}=mg-N_{1}\cos\theta.$$

$N_{1}\cos\theta$ is positive, so this says

$$N_{2}<mg.$$

That is the opening line of this page. The contact force is the impulsive one, so its upward part is huge. The ground can only push, and the ground normal cannot become negative. When the upward part exceeds the weight the sphere leaves, and during the blow

$$J_{2}=\int N_{2}\,\mathrm{d}t$$

never has to cancel the contact impulse. A normal that is allowed to fall, rather than forced to become huge, is non-impulsive.

Friction on that ball is horizontal and at most $\mu$ times this normal. With $N_{2}$ of order $mg$ at most,

$$J_{f}\le\mu mg\,\Delta t,$$

which vanishes with the collision time. The frictional force between the ball and the ground is non-impulsive.

</div>

<div class="info-card" markdown="1">

**The energy formulas showing through**

Between those sentences the scan shows the rest of the boat problem from the previous page. Each body starts from rest, so $v^{2}=2ax$. With $a$ the man’s acceleration relative to the boat, his acceleration and displacement relative to the ground are $Ma/(m+M)$ and $M\ell/(m+M)$. The boat’s are the same with $m$ and $M$ swapped:

$$v_{m}^{2}=\left(\frac{M}{m+M}\right)^{2}2a\ell,\qquad v_{M}^{2}=\left(\frac{m}{m+M}\right)^{2}2a\ell.$$

The kinetic energy gained by the two of them is the work the man supplies:

$$W_{\mathrm{man}}=\frac12 m v_{m}^{2}+\frac12 M v_{M}^{2}=\frac{Mma\ell}{m+M}.$$

The boat’s own share of that is the work of friction on the boat, the formula on the previous page:

$$(W_{f})_{\mathrm{boat}}=\frac12 M v_{M}^{2}=\frac{Mm^{2}a\ell}{(m+M)^{2}}.$$

The words “is non-impulsive” wrapped around these lines belong to this page, not to the boat.

</div>

From the FBD of the small sphere,

![Free-body diagram of the small sphere: ground normal N3 up, weight down, contact force N1 angled down, friction along the ground.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p91-small-fbd.svg){: style="width:min(100%,260px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<div class="formula-box" markdown="1">

$$N_{3}=mg+N_{1}\cos\theta.$$

</div>

<div class="info-card" markdown="1">

**Why the ground under the small sphere is different**

On the small sphere the contact force is the reaction, so it points partly downward. $\theta$ is again the angle with the vertical. Upward positive, and the sphere still on the ground, so the vertical acceleration is zero:

$$N_{3}-mg-N_{1}\cos\theta=0.$$

The ground normal has to carry the weight and the downward part of the blow. That is the result in the box.

Integrate across the collision. The weight contributes only $mg\,\Delta t$, which vanishes. The contact impulse $J_{1}$ does not:

$$J_{3}=\int N_{3}\,\mathrm{d}t=J_{1}\cos\theta.$$

So $N_{3}$ is impulsive. The weight itself is still only $mg$, and point 2 on the previous page keeps every gravitational force non-impulsive.

Friction under the small sphere is at most $\mu$ times the ground normal. The impulse of that normal is finite, so the friction impulse can be finite too. That friction can be impulsive.

On the scan, the line under the box also shows $W=Mmgh/(M-m)$. That expression is the other side of the sheet. It does not enter $N_{3}$.

</div>

### Impulsive tensions
{: .notebook-manuscript-heading}

When a string jerks, equal and opposite tensions act suddenly at each end. Consequently, equal and opposite impulses act on the objects to which the two ends of the string are attached. There are two cases to be considered.

**(a) One end of the string is fixed.**

The impulse which acts at the fixed end of the string cannot change the momentum of the fixed object there. The object attached to the free end, however, will undergo a change in momentum in the direction of the string. The momentum remains unchanged in a direction perpendicular to the string, where no impulsive forces act.

<div class="info-card" markdown="1">

**Where the fixed-end impulse goes**

The support does not move, so its momentum stays zero. The impulse at that end is taken by the support, outside the moving system. On the free mass the tension is along the string, so only that component of momentum changes:

$$\Delta p_{\parallel}=J,\qquad \Delta p_{\perp}=0.$$

The perpendicular component is the same before and after the jerk.

</div>

**(b) Both ends of the string are attached to movable objects.**

In this case equal and opposite impulses act on the two objects, producing equal and opposite changes in momentum. The total momentum of the system therefore remains constant, although the momentum of each individual object is changed in the direction of the string. Perpendicular to the string, however, no impulse acts, and the momentum of each particle in this direction is unchanged.

<div class="info-card" markdown="1">

**Why the total momentum is safe**

The two impulses are a Newton’s-third-law pair. Along the string they are $J$ and $-J$, so the total momentum does not change:

$$\Delta p_{1\parallel}=J,\qquad \Delta p_{2\parallel}=-J,\qquad \Delta P_{\parallel}=0.$$

Each momentum along the string does change. Perpendicular to the string the impulse on each particle is zero, so those components are untouched.

</div>

The velocities of two objects moving at the ends of a taut string are not independent. The relationship between them is illustrated below.

![A taut string AB. At A the velocity v1 is above the string at angle theta-1. At B the velocity v2 is below the string at angle theta-2. Beside that, the components: at A, v1 cos theta-1 along the string and v1 sin theta-1 perpendicular; at B, v2 cos theta-2 along the string and v2 sin theta-2 perpendicular.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p91-string.svg){: style="width:min(100%,520px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

$AB$ is a taut string. Particles $A$ and $B$ are moving with velocities as shown in the diagram. The important components of velocity are those along $AB$ since:

<div class="info-card" markdown="1">

**Why only the components along $AB$ matter**

The string’s length can change only through the velocity components along it. Take the direction from $A$ toward $B$ as positive. The component at $A$ shortens $AB$, and the component at $B$ lengthens it. The rate of change of the length is

$$\frac{\mathrm{d}}{\mathrm{d}t}(AB)=v_{2}\cos\theta_{2}-v_{1}\cos\theta_{1}.$$

The string stays the same length when that rate is zero:

$$v_{1}\cos\theta_{1}=v_{2}\cos\theta_{2}.$$

That is the line the next page writes. If the component at $B$ is the larger one, the ends separate and the string goes slack. If the component at $A$ is the larger one, the ends approach. A taut string cannot stretch, so that approach is stopped by a jerk, and a jerk bigger than the string can carry snaps it. The perpendicular pieces, $v\sin\theta$ on the figure, do not change the length. That is why the page says the important components are the ones along $AB$.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">89</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
