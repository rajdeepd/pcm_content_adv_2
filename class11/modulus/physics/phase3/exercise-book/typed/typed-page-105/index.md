---
layout: default
title: "Typed p. 103"
book_page: "103"
scan: 105
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 18 Advanced — a leaking Atwood machine, a chain, and two rockets"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=105 book_page="103" chapter="Centre of Mass · Day 18 · Advanced" prev_scan=104 prev_label="102" next_scan=106 next_label="104" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 18 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q4.** Two masses of $M_{0}$ each hang from a light string, which passes over a massless pulley. Mass of $A$ starts leaking out at a rate of $\mu\,\mathrm{kg/s}$ with velocity $v_{0}$ with respect to mass $A$. Find the speed of block $B$ as a function of time.

![Masses A and B hang from a string over a fixed pulley.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p105-atwood.svg){: style="width:min(100%,240px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\displaystyle v=\left(v_{0}+\frac{2M_{0}g}{\mu}\right)\ln\frac{2M_{0}}{2M_{0}-\mu t}-gt$.</p>

$A$ gets lighter, so $B$ descends and $A$ rises. Take the leak as downward relative to $A$ at speed $v_{0}$. The departing mass then pushes $A$ upward with thrust $\mu v_{0}$.

Let $a$ be the speed-up of $B$ downward, and $T$ the tension. With $m_{A}=M_{0}-\mu t$,

$$T+\mu v_{0}-m_{A}g=m_{A}a,\qquad M_{0}g-T=M_{0}a.$$

Add them:

$$\mu v_{0}+\mu tg=(2M_{0}-\mu t)a,\qquad a=\frac{\mu(v_{0}+gt)}{2M_{0}-\mu t}.$$

Write $v_{0}+gt=\left(v_{0}+\dfrac{2M_{0}g}{\mu}\right)-\dfrac{g}{\mu}(2M_{0}-\mu t)$. Then

$$a=\mu\left(v_{0}+\frac{2M_{0}g}{\mu}\right)\frac{1}{2M_{0}-\mu t}-g.$$

Integrate from $0$ to $t$, starting from rest. The speed of $B$ is the answer above.

</div>
</details>

**Q5.** Determine the force $P$ required to give the open-link chain of total length $L$ a constant velocity $v=\mathrm{d}y/\mathrm{d}t$. The chain has mass $\rho$ per unit length. Neglect the small size and mass of the pulley and any friction in the pulley.

![A chain runs from a heap on the floor, up over a pulley through a height h, and down a length y, where P pulls downward.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p105-chain.svg){: style="width:min(100%,320px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $P=\rho v^{2}+\rho g(h-y)$.</p>

![The chain leaves a heap at rest, rises a length h, passes over the pulley, and descends a length y. P pulls the right end down. Both sides move at speed v.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p105-chain-forces.svg){: style="width:min(100%,480px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

A chain of linear density $\rho$ is draped over a massless, frictionless pulley. A length $h$ hangs on the left, and the rest lies in a heap on the floor, at rest. A length $y$ hangs on the right, and $P$ pulls that end downward at constant speed $v=\mathrm{d}y/\mathrm{d}t$. As the right side goes down, the left side goes up and picks fresh links out of the heap.

**Step 1. What is moving.** The moving length at any instant is the left side $h$ plus the right side $y$. The chain is inextensible, so both sides have the same speed $v$. Momentum along the chain is

$$p=\rho(h+y)\,v.$$

**Step 2. Why the momentum still changes.** The speed $v$ is constant, so $\mathrm{d}v/\mathrm{d}t=0$. The right side is getting longer, so

$$\frac{\mathrm{d}p}{\mathrm{d}t}=\rho v\frac{\mathrm{d}(h+y)}{\mathrm{d}t}.$$

The hanging length $h$ on the left does not change: the heap keeps feeding it. Only $y$ grows, and $\mathrm{d}y/\mathrm{d}t=v$, so

$$\frac{\mathrm{d}p}{\mathrm{d}t}=\rho v\frac{\mathrm{d}y}{\mathrm{d}t}=\rho v^{2}.$$

That extra force is what keeps bringing stationary links from the heap up to speed $v$. It is the same variable-mass term as the thrust of a rocket.

**Step 3. Forces along the motion.** Take down on the right, and up on the left, as positive.

<table>
<thead>
<tr><th>Force</th><th>Direction</th><th>Sign</th></tr>
</thead>
<tbody>
<tr><td markdown="span">$P$</td><td>down on the right</td><td markdown="span">$+P$</td></tr>
<tr><td markdown="span">$\rho yg$</td><td>down on the right, so it helps</td><td markdown="span">$+\rho yg$</td></tr>
<tr><td markdown="span">$\rho hg$</td><td>down on the left, so it opposes</td><td markdown="span">$-\rho hg$</td></tr>
</tbody>
</table>

The net force equals the rate of change of momentum:

$$P+\rho yg-\rho hg=\rho v^{2}.$$

**Step 4. Solve for $P$.**

$$P=\rho v^{2}+\rho hg-\rho yg=\rho v^{2}+\rho g(h-y).$$

**What each term does.**

<table>
<thead>
<tr><th>Term</th><th>Meaning</th></tr>
</thead>
<tbody>
<tr><td markdown="span">$\rho v^{2}$</td><td>Force that keeps accelerating stationary heap-links up to speed $v$.</td></tr>
<tr><td markdown="span">$\rho gh$</td><td>The left side has to be supported. A heavier left side means a larger pull.</td></tr>
<tr><td markdown="span">$-\rho gy$</td><td>The right-hand weight helps. As $y$ grows, $P$ gets smaller.</td></tr>
</tbody>
</table>

</div>
</details>

**Q6.** A rocket of mass $20\,\mathrm{kg}$ has $180\,\mathrm{kg}$ of fuel. The exhaust velocity of the fuel is $1.6\,\mathrm{km/s}$. Calculate the minimum rate of consumption of fuel so that the rocket may rise from the ground. Also calculate the ultimate vertical speed gained by the rocket when the rate of consumption of fuel is $(g=9.8\,\mathrm{m/s}^{2})$

(i) $2\,\mathrm{kg/s}$ &emsp; (ii) $20\,\mathrm{kg/s}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $1.225\,\mathrm{kg/s}$. (i) $1600\ln 10-882\,\mathrm{m/s}$. (ii) $1600\ln 10-88.2\,\mathrm{m/s}$.</p>

Initial mass $200\,\mathrm{kg}$, exhaust speed $v_{r}=1600\,\mathrm{m/s}$. To just lift off, $v_{r}\mu=Mg$:

$$\mu=\frac{200\times 9.8}{1600}=1.225\,\mathrm{kg/s}.$$

With gravity, and final mass $20\,\mathrm{kg}$,

$$v=-gt+v_{r}\ln\frac{200}{20}=-gt+1600\ln 10.$$

(i) The $180\,\mathrm{kg}$ of fuel lasts $t=90\,\mathrm{s}$, so $gt=882$. (ii) $t=9\,\mathrm{s}$, so $gt=88.2$.

</div>
</details>

**Q7.** (a) A rocket set for vertical firing weighs $50\,\mathrm{kg}$ and contains $450\,\mathrm{kg}$ of fuel. It can have a maximum exhaust velocity of $2\,\mathrm{km/s}$. What should be its minimum rate of fuel consumption

(i) to just lift it off the launching pad,

(ii) to give it an acceleration of $20\,\mathrm{m/s}^{2}$?

(b) What will be the speed of the rocket when the rate of consumption of fuel is $10\,\mathrm{kg/s}$, after the whole of the fuel is consumed? Take $g=9.8\,\mathrm{m/s}^{2}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) (i) $2.45\,\mathrm{kg/s}$ &emsp; (ii) $7.45\,\mathrm{kg/s}$. (b) $2000\ln 10-441\,\mathrm{m/s}$.</p>

Initial mass $500\,\mathrm{kg}$, $v_{r}=2000\,\mathrm{m/s}$.

(i) $v_{r}\mu=500\times 9.8$, so $\mu=2.45\,\mathrm{kg/s}$.

(ii) $v_{r}\mu-500\times 9.8=500\times 20$, so $v_{r}\mu=500\times 29.8$ and $\mu=7.45\,\mathrm{kg/s}$.

(b) Fuel $450\,\mathrm{kg}$ at $10\,\mathrm{kg/s}$ lasts $45\,\mathrm{s}$. Final mass $50\,\mathrm{kg}$:

$$v=-9.8\times 45+2000\ln\frac{500}{50}=2000\ln 10-441.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">103</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
