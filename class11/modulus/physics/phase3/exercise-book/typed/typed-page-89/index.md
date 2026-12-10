---
layout: default
title: "Typed p. 87"
book_page: "87"
scan: 89
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Impulse, the impulse–momentum theorem, and impulsive force"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=89 book_page="87" chapter="Centre of Mass · Impulse" prev_scan=88 prev_label="86" next_scan=90 next_label="88" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Impulse</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Impulse
{: .notebook-manuscript-heading}

Consider a constant force $\vec{F}$ which acts for a time $t$ on a body of mass $m$, thus changing its velocity from $\vec{u}$ to $\vec{v}$. Because the force is constant, the body travels with constant acceleration

$$\vec{a}=\frac{\vec{F}}{m},\qquad \vec{v}=\vec{u}+\vec{a}\,t.$$

The product of the constant force and the time $t$ for which it acts is called the impulse of the force, and this is equal to the change in linear momentum which it produces.

<div class="formula-box" markdown="1">

$$\text{Impulse}=\vec{F}\,t=m\vec{v}-m\vec{u}.$$

</div>

<div class="info-card" markdown="1">

**How the product becomes the change in momentum**

The sheet starts from constant acceleration. Put $\vec{a}=\vec{F}/m$ into $\vec{v}=\vec{u}+\vec{a}\,t$:

$$\vec{v}=\vec{u}+\frac{\vec{F}}{m}\,t.$$

Multiply through by the mass $m$:

$$m\vec{v}=m\vec{u}+\vec{F}\,t.$$

Rearrange. The left side is the impulse, and the right side is the momentum afterwards minus the momentum before:

$$\vec{F}\,t=m\vec{v}-m\vec{u}=\Delta\vec{p}.$$

So the three quantities on the sheet are one statement: impulse equals change of momentum.

</div>

### Instantaneous impulse

There are many occasions when a force acts for such a short time that the effect is instantaneous, for example a bat striking a ball. In such cases, although the magnitude of the force and the time for which it acts may each be unknown, the value of their product (that is, the impulse) can be known by measuring the initial and final momenta. Thus we can write

$$\vec{J}=\int\vec{F}\,\mathrm{d}t=\Delta\vec{p}.$$

The above equation is called the impulse–momentum theorem.

<div class="info-card" markdown="1">

**Why the integral still equals the change in momentum**

Newton’s second law is $\vec{F}=\mathrm{d}\vec{p}/\mathrm{d}t$ whether or not the force stays constant. Multiply by $\mathrm{d}t$ and integrate from the start of the blow to the end:

$$\int\vec{F}\,\mathrm{d}t=\int\mathrm{d}\vec{p}=\vec{p}_{\text{final}}-\vec{p}_{\text{initial}}.$$

The left side is the impulse. The right side is the change in momentum. The separate values of $\vec{F}$ and of the time are not needed. The momenta before and after fix their product.

When the force is constant for a time $t$, the integral collapses to $\vec{F}\,t$, which is the first result on the page.

</div>

### Note

**1.** Impulse applied to an object in a given time interval can also be calculated from the area under the force–time ($F$–$t$) graph in the same time interval.

![Force-time graph. The shaded area under the curve between t1 and t2 equals p2 minus p1.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p89-ft-graph.svg){: style="width:min(100%,420px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<div class="info-card" markdown="1">

**Reading the area**

The area under an $F$–$t$ graph is the integral of force with respect to time, and that integral is the impulse. The shaded area equals the momentum at the end of the interval minus the momentum at the start:

$$\text{area}=p_{2}-p_{1}.$$

A tall, narrow spike and a lower, wider push can enclose the same area. They then deliver the same impulse, and the same change in momentum.

</div>

**2.** Impulse is a vector quantity, whose direction is along the change in momentum.

**3.** The SI unit of impulse is $\mathrm{kg\,m\,s^{-1}}$, and its dimensional formula is $[MLT^{-1}]$.

<div class="info-card" markdown="1">

**Direction and unit**

Because impulse equals $\Delta\vec{p}$, it points the same way as the change in momentum. If a ball’s momentum changes upward, the impulse on the ball was upward.

$\mathrm{kg\,m\,s^{-1}}$ is the unit of momentum. It is also the newton second: $1\,\mathrm{N}=1\,\mathrm{kg\,m\,s^{-2}}$, so $1\,\mathrm{N\,s}=1\,\mathrm{kg\,m\,s^{-1}}$. The dimensions $[MLT^{-1}]$ are the dimensions of momentum.

</div>

### Impulsive force

A force of relatively higher magnitude, acting for a relatively shorter time, is called an impulsive force.

An impulsive force can change the momentum of a body by a finite magnitude in a very short time interval. Impulsive force is a relative term. There is no clear boundary between an impulsive force and a non-impulsive force.

<div class="info-card" markdown="1">

**What “relative” is doing**

Large and short are judged against the other forces and times in the same problem. A bat hitting a ball is impulsive: the contact force is far larger than the ball’s weight, and the contact lasts only a few milliseconds, so the weight’s impulse $mg\,\Delta t$ is negligible beside the bat’s impulse. Push the same ball gently for a second and that push is not impulsive. The name does not switch on at one fixed force or one fixed time.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">87</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
