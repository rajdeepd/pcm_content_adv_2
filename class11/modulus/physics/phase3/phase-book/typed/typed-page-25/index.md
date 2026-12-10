---
layout: default
title: "Typed 9.19"
book_page: "9.19"
scan: 25
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 33 solution; Intext Exercise 5 Q41–Q49"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=25 book_page="9.19" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb919">

<header class="pb919-head">
  <span class="pb919-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb919-logo">MODULUS</span>
    <span class="pb919-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb919-sol">
<div class="pb919-solcol" markdown="1">

**Solution:**

*(a)*

![Rod hanging from the hinge with the point object m moving with velocity v towards its lower end (before collision), and the rod with the object after collision.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-19-ill33-sol-a1.png){: .pb919-fig-a}
![Rod of length l and mass m pivoted at the top with the point object m moving with velocity v towards the lower end.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-19-ill33-sol-a2.png){: .pb919-fig-a}

linear momentum is not conserved.

Conservation of angular momentum about the hinge

$$mvl=mv'l+I\omega$$

Equation of coefficient of restitution along the line of impact

$$\omega l-v'=(1)(v-0)$$

Solving the equation we get

$$\omega=\dfrac{3v}{2l}\ \text{ and }\ v'=\dfrac{v}{2}$$

</div>
<div class="pb919-solcol" markdown="1">

*(b)* Conserving angular momentum about the hinge

$$mvl=I\,\omega$$

$$\omega=\dfrac{mvl}{I}=\dfrac{mvl}{\dfrac{ml^{2}}{3}+ml^{2}}=\dfrac{3mvl}{4ml^{2}}$$

$$=\left(\dfrac{3v}{4l}\right)$$

Impulse due to the hinge force $J$

Impulse on the point object/rod during collision $I$

for point object $-I=m\omega l-mv$ (assuming right direction to be positive)

for the rod $J+I=Mv\_{cm}=M\omega\,\dfrac{l}{2}$

Solving we get $J=M\omega\,\dfrac{l}{2}+m\omega l-mv$

</div>
</div>

<div class="pb919-bar" aria-hidden="true"><span class="pb919-bar-label">INTEXT EXERCISE: 5</span></div>

<div class="pb919-cols">
<div class="pb919-col" markdown="1">

**41.** A particle of mass m is moving with constant speed $v$ on the line $y=b$ in positive $x$-direction. Find its angular momentum about origin, when position coordinates of the particle are $(a,\,b)$.

<div class="pb919-opts" markdown="1">

(a) $mvb$

(b) $mvb/2$

(c) $mvb/4$

(d) none

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $mvb$

$\vec{L}=\vec{r}\times\vec{p}=(a\hat{i}+b\hat{j})\times mv\hat{i}=-mvb\,\hat{k}$, so the magnitude is $mvb$ (the perpendicular distance of the line from $O$ is $b$).

</details>

**42.** A particle is moving along a straight line with increasing speed. Its angular momentum about a fixed point on this line:

<div class="pb919-opts-stack" markdown="1">

(a) Goes on increasing

(b) Goes on decreasing

(c) May be increasing or decreasing depending on direction of motion

(d) Remains zero

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (d)** Remains zero

The point lies on the line of motion, so the perpendicular distance from the point to the line is zero. Hence $\vec{r}\times\vec{p}=0$ at all times, however the speed changes.

</details>

**43.** A unit mass at position vector $\vec{r}=(3\hat{i}+4\hat{j})$ is moving with velocity $\vec{v}=(5\hat{i}-6\hat{j})$. What is the angular momentum of the body about the origin?

<div class="pb919-opts" markdown="1">

(a) 2 units along $z$ axis

(b) 38 units along $x$ axis

(c) 38 units along $y$ axis

(d) 38 units along $z$ axis

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (d)** 38 units along the $z$ axis

$\vec{L}=\vec{r}\times\vec{v}=(3)(-6)\hat{k}-(4)(5)\hat{k}=-38\,\hat{k}$. The magnitude is 38 and the direction is along the $z$ axis (here, $-z$).

</details>

**44.** A particle of mass m moves in the $XY$ plane with a velocity $V$ along the straight-line $AB$. If the angular momentum of the particle with respect to origin $O$ is $L\_{A}$ when it is at $A$ and $L\_{B}$ when it is at $B$, then:-

![Axes Y and X with origin O; a straight line AB in the first quadrant, with A lower and B higher along the line.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-19-q44.png){: .pb919-fig-mid}

<div class="pb919-opts" markdown="1">

(a) $L\_{A}>L\_{B}$

(b) $L\_{A}=L\_{B}$

</div>

<div class="pb919-opts-stack" markdown="1">

(c) The relationship between $L\_{A}$ and $L\_{B}$ depends upon the slope of the line $AB$

(d) $L\_{A}<L\_{B}$

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (b)** $L\_{A}=L\_{B}$

$L=mVd$, where $d$ is the perpendicular distance of the line $AB$ from $O$. It is the same for every point of the line, so $L\_{A}=L\_{B}$.

</details>

</div>
<div class="pb919-col" markdown="1">

**45.** The position of a particle is given by: $\vec{r}=\hat{i}+2\hat{j}-\hat{k}$ and its linear momentum is given by: $\vec{p}=3\hat{i}+4\hat{j}-2\hat{k}$ Then its angular momentum, about the origin is perpendicular to

<div class="pb919-opts" markdown="1">

(a) $YZ$-plane

(b) $z$-axis

(c) $y$-axis

(d) $x$-axis

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $x$-axis

$\vec{L}=\vec{r}\times\vec{p}=\hat{i}(-4+4)-\hat{j}(-2+3)+\hat{k}(4-6)=-\hat{j}-2\hat{k}$. It has no $\hat{i}$ component, so it lies in the $YZ$-plane and is perpendicular to the $x$-axis.

</details>

**46.** A constant torque acting on a uniform circular wheel changes its angular momentum from $A\_{0}$ to $4A\_{0}$ in 4 sec. the magnitude of this torque is

<div class="pb919-opts" markdown="1">

(a) $4A\_{0}$

(b) $A\_{0}$

(c) $3A\_{0}/4$

(d) $12A\_{0}$

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $3A\_{0}/4$

$\tau=\dfrac{\Delta L}{\Delta t}=\dfrac{4A\_{0}-A\_{0}}{4}=\dfrac{3A\_{0}}{4}$.

</details>

**47.** A boy sitting firmly over a rotating stool has his arms folded. If he stretches his arms, his angular momentum about the axis of rotation

<div class="pb919-opts" markdown="1">

(a) increases

(b) decreases

(c) remains unchanged

(d) doubles

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (c)** remains unchanged

No external torque acts about the axis, so $L$ is conserved. The moment of inertia $I$ increases and the angular speed $\omega$ decreases, so that $I\omega$ stays the same.

</details>

**48.** A stone ($m$ = 1 kg) is projected in a vertical place at angle $\theta=60^{\circ}$ with the horizontal, with an initial speed $u=20$ m/s. The angular momentum of the stone about the point of projection when it is at the maximum height is ($g=10$ m/s$^{2}$).

<div class="pb919-opts" markdown="1">

(a) 7.5 kg m$^{2}$/s

(b) 15 kg m$^{2}$/s

(c) 150 kg m$^{2}$/s

(d) 75 kg m$^{2}$/s

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $150\ \mathrm{kg\,m^{2}/s}$

At the top the velocity is horizontal: $v=u\cos 60^{\circ}=10$ m/s. Height $H=\dfrac{u^{2}\sin^{2}60^{\circ}}{2g}=15$ m. Then $L=mvH=1\times 10\times 15=150$.

</details>

**49.** A thin circular ring of mass $M$ and radius $R$ is rotating about its axis with a constant angular velocity $\omega$. Two objects, each of mass $m$, are attached gently to the opposite ends of a diameter of the ring. The ring rotates now with an angular velocity:

<div class="pb919-opts" markdown="1">

(a) $\dfrac{\omega M}{M+m}$

(b) $\dfrac{\omega(M-2m)}{M+2m}$

(c) $\dfrac{\omega M}{M+2m}$

(d) $\dfrac{\omega(M+m)}{M}$

</div>

<details class="pb919-sol-d" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $\dfrac{\omega M}{M+2m}$

$MR^{2}\omega=(MR^{2}+2mR^{2})\omega'\implies\omega'=\dfrac{M\omega}{M+2m}$.

</details>

</div>
</div>

<footer class="pb919-foot">
  <div class="pb919-foot-rule"><span class="pb919-brand">Rotational Dynamics</span></div>
  <span class="pb919-num">9.19</span>
</footer>

</div>

<style>
  .pb919 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb919-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb919-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb919-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb919-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb919-sol, .pb919-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb919-solcol { min-width: 0; overflow: hidden; border: 1px solid #222; padding: 0.15rem 0.45rem 0.35rem; }
  .pb919-solcol::after { content: ""; display: table; clear: both; }
  .pb919-col { min-width: 0; overflow: hidden; }
  .pb919-col::after { content: ""; display: table; clear: both; }
  .pb919-bar { position: relative; border-top: 2px solid #222; margin: 0.9rem 0 0.7rem; min-height: 0.9rem; }
  .pb919-bar::before, .pb919-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb919-bar::before { left: 0; }
  .pb919-bar::after { right: 0; }
  .pb919-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb919-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem 1.4rem; }
  .pb919-opts-stack { display: grid; grid-template-columns: 1fr; gap: 0.05rem; margin: 0 0 0.45rem 1.4rem; }
  .pb919-opts p, .pb919-opts-stack p { margin: 0; }
  .pb919 img.pb919-fig-a { display: inline-block; width: 46%; max-width: 100px; height: auto; margin: 0.15rem 1.5%; vertical-align: top; }
  .pb919 img.pb919-fig-mid { display: block; width: min(70%, 190px); height: auto; margin: 0.2rem auto; }
  .pb919-sol-d { margin: 0.15rem 0 0.55rem; border: 1px solid #d1d5db; background: #fafafa; padding: 0.15rem 0.45rem 0.25rem; clear: both; }
  .pb919-sol-d > summary { cursor: pointer; font-weight: 700; font-size: 0.88rem; }
  .pb919-sol-d[open] > summary { margin-bottom: 0.25rem; }
  .pb919-foot { margin-top: 1rem; text-align: center; }
  .pb919-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb919-foot-rule::before, .pb919-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb919-foot .pb919-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb919-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb919 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb919 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
