---
layout: default
title: "Typed p. 102"
book_page: "102"
scan: 104
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 18 Mains Q10 and key, then the chain, rain, and conveyor problems"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=104 book_page="102" chapter="Centre of Mass · Day 18" prev_scan=103 prev_label="101" next_scan=105 next_label="103" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 18</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q10.** Two trains $A$ and $B$ are running in the same direction on parallel rails such that $A$ is faster than $B$. Packets of equal weight are transferred between them. What will happen due to this?

(A) $A$ will be accelerated but $B$ will be retarded

(B) $B$ will be accelerated but $A$ will be retarded

(C) there will be no change in $A$ but $B$ will be accelerated

(D) there will be no change in $B$ but $A$ will be accelerated

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B).</p>

A packet leaving $A$ carries $A$’s larger forward speed, so $A$ loses forward momentum. The same packet, caught by $B$, is faster than $B$ and speeds $B$ up. A packet coming back the other way is slower than $A$, so it slows $A$ further, and leaving $B$ takes away less forward speed than $B$ has. Both transfers speed $B$ up and slow $A$ down.

</div>
</details>

### Day 18 (Mains) — answer and key
{: .notebook-manuscript-heading}

1. D &emsp; 2. B &emsp; 3. D &emsp; 4. C &emsp; 5. B &emsp; 6. C &emsp; 7. B

8. A &emsp; 9. D &emsp; 10. B

### Day 18 (Advanced)
{: .notebook-manuscript-heading}

**Q1.** A uniform chain of mass $m$ and length $l$ hangs on a thread and touches the surface of a table by its lower end. Find the force exerted by the table on the chain when half of its length has fallen on the table. The fallen part does not form a heap.

![A vertical chain of links, its lower end just touching a table.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p104-chain.svg){: style="width:min(100%,220px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{3}{2}mg$.</p>

Let $\lambda=m/l$. When a length $x$ has reached the table, the link that is just arriving has fallen a distance $x$, so its speed is $v=\sqrt{2gx}$. The chain arrives at the rate $\lambda v$ and is brought to rest, which takes a force

$$v(\lambda v)=\lambda v^{2}=2\lambda gx.$$

The weight of the part already on the table is $\lambda xg$. The table pushes up with both:

$$N=\lambda xg+2\lambda gx=3\lambda gx.$$

At $x=l/2$, $N=3(m/l)g(l/2)=\dfrac{3}{2}mg$.

</div>
</details>

**Q2.** A freight car is moving on a smooth horizontal track without any external force. Rain is falling with velocity $u\,\mathrm{m/s}$ at an angle $\theta$ with the vertical. Rain drops are collected in the car at the rate of $m\,\mathrm{kg/s}$. If the initial mass of the car is $m_{0}$ and the velocity is $v_{0}$, find its velocity after time $t$.

![A car moving to the right at v. Rain falls at u, at an angle theta to the vertical, with a leftward component u sin theta and a downward component u cos theta.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p104-rain.svg){: style="width:min(100%,480px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\displaystyle v=\frac{m_{0}v_{0}-m u\sin\theta\, t}{m_{0}+m t}$.</p>

The track is smooth, so the only horizontal momentum brought in is that of the rain. On the figure the horizontal part of $\vec{u}$ points opposite the car. Take the car’s direction as positive. Here $m$ is the collection rate in $\mathrm{kg/s}$, not a mass. In time $\mathrm{d}t$ the car gains mass $m\,\mathrm{d}t$ whose horizontal velocity is $-u\sin\theta$, so

$$\frac{\mathrm{d}}{\mathrm{d}t}\big[(m_{0}+m t)v\big]=-m u\sin\theta.$$

Integrate from $0$ to $t$:

$$(m_{0}+m t)v-m_{0}v_{0}=-m u\sin\theta\, t.$$

</div>
</details>

**Q3.** Sand drops from a stationary hopper at the rate of $5\,\mathrm{kg/s}$ onto a conveyor belt moving at a constant speed of $2\,\mathrm{m/s}$. What force is required to keep the belt moving, and what power does the motor deliver?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $10\,\mathrm{N}$, $20\,\mathrm{W}$.</p>

The sand arrives with no horizontal speed.

$$F=v\frac{\mathrm{d}m}{\mathrm{d}t}=2\times 5=10\,\mathrm{N},\qquad P=Fv=20\,\mathrm{W}.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">102</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
