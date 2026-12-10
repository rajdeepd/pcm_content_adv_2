---
layout: default
title: "Typed p. 90"
book_page: "90"
scan: 92
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 17 Mains — impact time, impulse on an incline, a car, and a blow from a stick"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=92 book_page="90" chapter="Centre of Mass · Day 17 · Mains" prev_scan=91 prev_label="89" next_scan=93 next_label="91" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 17 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

The two ends of a taut string have equal velocity components along the string. That is the condition that the string stays taut and does not snap.

### Day 17 (Mains)
{: .notebook-manuscript-heading}

**Q1.** Give a reason for each of the following.

(i) In boxing, moving into a punch instead of away from it is trouble.

(ii) A high-speed cricket ball is easier to catch if the hand moves back with the ball.

(iii) A car that is out of control is in more trouble against a concrete wall than against a haystack.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> a larger impact time means a smaller average force, in all three cases.</p>

The momentum that has to be lost is fixed by the masses and the speeds. Impulse equals that change of momentum, and impulse is average force times time.

Moving into the punch, or hitting concrete, makes the stopping time shorter, so the average force is larger. Moving the hand back, or hitting a haystack, makes the stopping time longer, so the average force is smaller.

</div>
</details>

**Q2.** A block of mass $m=2\,\mathrm{kg}$ starts to slide from rest on a smooth incline of angle $\theta=30^{\circ}$. Find the impulse of the forces acting on the block in the first $t=2\,\mathrm{s}$. Take $g=10\,\mathrm{m/s}^{2}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $20\,\mathrm{N\,s}$ down the plane.</p>

The acceleration down the plane is $g\sin 30^{\circ}=5\,\mathrm{m/s}^{2}$. After $2\,\mathrm{s}$ the speed is $10\,\mathrm{m/s}$, so

$$\Delta p=mv=2\times 10=20\,\mathrm{N\,s}$$

down the plane. That net impulse is the impulse of the weight plus the impulse of the normal. The normal is perpendicular to the velocity and does not change the momentum along the plane. Friction is absent.

</div>
</details>

**Q3.** How much impulse is needed to slow a $1000\,\mathrm{kg}$ car from $20\,\mathrm{m/s}$ to $10\,\mathrm{m/s}$?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $10000\,\mathrm{N\,s}$, opposite the velocity.</p>

$$J=\Delta p=1000\times(10-20)=-10000\,\mathrm{N\,s}.$$

The size is $10000\,\mathrm{N\,s}$.

</div>
</details>

**Q4.** A block of mass $M=10\,\mathrm{kg}$ is kept on a horizontal surface having coefficient of friction $\mu=0.2$. A stick gives a sharp horizontal blow to the block. The block begins to move and stops after travelling a distance $s=1.0\,\mathrm{m}$. Find the impulse that the stick imparted to the block. Take $g=10\,\mathrm{m/s}^{2}$.

![A stick approaching a block of mass M on a rough horizontal surface, about to deliver a sharp horizontal blow.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p92-stick.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $20\,\mathrm{N\,s}$, in the direction of the blow.</p>

The blow lasts a tiny time $\Delta t$. Kinetic friction is finite, $\mu Mg=20\,\mathrm{N}$, so its impulse during the blow is of order $20\,\Delta t$ and vanishes with $\Delta t$. The stick’s impulse $J$ is therefore the only impulse on the block, and it equals the sudden momentum the block acquires:

$$J=Mv.$$

After the blow the block slides, and friction is the only horizontal force. It decelerates at

$$a=\mu g=0.2\times 10=2\,\mathrm{m/s}^{2}.$$

It comes to rest in $s=1.0\,\mathrm{m}$, so

$$0=v^{2}-2as,\qquad v^{2}=2\times 2\times 1=4,\qquad v=2\,\mathrm{m/s}.$$

The impulse of the stick is that launch momentum:

$$J=Mv=10\times 2=20\,\mathrm{N\,s}.$$

The same $v$ follows from work–energy. Friction does work $-\mu Mg\,s=-20\,\mathrm{J}$, which is the kinetic energy the blow put in:

$$\frac12 Mv^{2}=20,\qquad v=2\,\mathrm{m/s}.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">90</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
