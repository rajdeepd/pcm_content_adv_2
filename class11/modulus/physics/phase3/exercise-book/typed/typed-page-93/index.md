---
layout: default
title: "Typed p. 91"
book_page: "91"
scan: 93
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 17 Mains — impulse of a falling chain, a jerk in a slack string, and work from an F–t graph"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=93 book_page="91" chapter="Centre of Mass · Day 17 · Mains" prev_scan=92 prev_label="90" next_scan=94 next_label="92" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 17 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q5.** Consider the situation described in example 4. What is the impulse applied by the chain on the table during the interval the complete chain falls on the table?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $M\sqrt{2gL}$, upward on the table.</p>

Example 4 is the chain of length $L$ and mass $M=\mu L$, held vertical with its lower end at the table and released from rest. A length $y$ on the table pushes down with

$$N=3\mu gy.$$

The chain is at rest before it is released, and the whole chain is at rest again once it has landed. The net impulse on the chain is therefore zero. Gravity’s impulse over the fall must be cancelled by the impulse of the table.

The top of the chain falls a distance $L$, so the fall lasts

$$T=\sqrt{\frac{2L}{g}}.$$

The weight $Mg$ acts for that whole time:

$$J=MgT=M\sqrt{2gL}.$$

The same result comes from integrating the push. Free fall gives $v=\sqrt{2gy}$, so $\mathrm{d}t=\mathrm{d}y/v$:

$$J=\int_{0}^{L}3\mu gy\,\frac{\mathrm{d}y}{\sqrt{2gy}}=\mu L\sqrt{2gL}.$$

</div>
</details>

**Q6.** Two balls of masses $m$ and $2m$ are placed on a smooth surface, connected with a loose massless string. The ball of mass $m$ is imparted a sudden velocity $u$ in a direction that is parallel to the line joining the initial positions of the balls. Find the impulse imparted by the string to set the ball of mass $2m$ into motion.

![Two balls, 2m and m, on a smooth surface, joined by a slack string. The ball m is given a velocity u along the line joining them.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p93-balls.svg){: style="width:min(100%,340px);height:auto;display:block;margin:0.6rem auto;"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{2mu}{3}$, in the direction of $u$.</p>

The surface is smooth, so the only impulse along the string is the jerk when the string goes taut. After the jerk the string stays taut, so the two balls have the same velocity $v$ along it. Momentum along that line is conserved:

$$mu=(m+2m)v,\qquad v=\frac{u}{3}.$$

The ball of mass $2m$ was at rest. The impulse that sets it moving is its gain of momentum:

$$J=(2m)v=\frac{2mu}{3}.$$

</div>
</details>

**Q7.** A particle of mass $1\,\mathrm{kg}$ is moving in free space. Its velocity is $\vec{u}=(2\hat{\imath}+3\hat{\jmath})\,\mathrm{m\,s^{-1}}$ when a force $\vec{F}=2t\,\hat{\jmath}$ newton starts acting on it. Find the velocity of the particle at $t=2\,\mathrm{s}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $(2\hat{\imath}+7\hat{\jmath})\,\mathrm{m\,s^{-1}}$.</p>

The impulse is the integral of the force. The mass is $1\,\mathrm{kg}$, so the impulse equals the change of velocity:

$$\vec{J}=\int_{0}^{2}2t\,\hat{\jmath}\,\mathrm{d}t=\big[t^{2}\big]_{0}^{2}\hat{\jmath}=4\hat{\jmath}.$$

Nothing pushes along $\hat{\imath}$, so that component stays $2$. Along $\hat{\jmath}$ the velocity was $3$ and the impulse adds $4$:

$$\vec{v}=2\hat{\imath}+(3+4)\hat{\jmath}=(2\hat{\imath}+7\hat{\jmath})\,\mathrm{m\,s^{-1}}.$$

</div>
</details>

**Q8.** A projectile of mass $m$ is fired from the ground with velocity $\vec{u}$. Find its momentum after time $t$, with $t$ less than the time of flight.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $m(\vec{u}+\vec{g}\,t)$, with $\vec{g}$ downward.</p>

While the projectile is in the air the only force is its weight $m\vec{g}$. The impulse of that force in time $t$ is $m\vec{g}\,t$, and impulse equals the change of momentum:

$$\vec{p}-m\vec{u}=m\vec{g}\,t,\qquad \vec{p}=m(\vec{u}+\vec{g}\,t).$$

</div>
</details>

**Q9.** A projectile of mass $m=1\,\mathrm{kg}$ is moving along a straight line with speed $u=4\,\mathrm{m\,s^{-1}}$. A force $F$ starts acting on it in the direction of its motion. The force acts on the particle for $8\,\mathrm{s}$ and changes with time as shown in the figure. Find the work done by the force in $8\,\mathrm{s}$.

![Force against time: F rises linearly from 0 at t = 0 to 20 N at t = 6 s, then falls linearly to 0 at t = 8 s.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p93-ft.svg){: style="width:min(100%,320px);height:auto;display:block;margin:0.6rem auto;"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $3520\,\mathrm{J}$.</p>

The impulse is the area under the graph. The triangle rises from $0$ to $20\,\mathrm{N}$ in $6\,\mathrm{s}$ and falls back to $0$ in the next $2\,\mathrm{s}$:

$$J=\frac12(6)(20)+\frac12(2)(20)=60+20=80\,\mathrm{N\,s}.$$

The mass is $1\,\mathrm{kg}$ and the force is along the velocity, so the speed rises from $4\,\mathrm{m\,s^{-1}}$ by $80\,\mathrm{m\,s^{-1}}$:

$$v=4+80=84\,\mathrm{m\,s^{-1}}.$$

Work done by the force is the gain of kinetic energy:

$$W=\frac12 m(v^{2}-u^{2})=\frac12(84^{2}-4^{2})=\frac12(7056-16)=3520\,\mathrm{J}.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">91</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}

