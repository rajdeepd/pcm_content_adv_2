---
layout: default
title: "Typed p. 297"
book_page: "297"
scan: 299
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 4 (Advanced) — comprehension on two equal masses, and more-than-one-correct on null points, concentric shells and equilibrium"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=299 book_page="297" chapter="Gravitation · Day 4" prev_scan=298 prev_label="296" next_scan=300 next_label="298" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 4 (Advanced) · Comprehension</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

Two small objects of equal mass $M$ are separated by a distance $2a$ as shown in the figure. $P$ is a point on the perpendicular bisector of the line joining the two objects at a distance $r$ from the midpoint.

![Two equal masses M on a vertical line, each a distance a from the midpoint. A horizontal line from the midpoint runs a distance r to the point P.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p299-two-masses.svg){: style="width:min(100%,280px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

**Q1.** Choose the incorrect statement from the following:<br>(A) The magnitude of the gravitational field at $P$ increases nonlinearly and is equal to zero for $r=0$<br>(B) The magnitude of the gravitational field is a maximum for some value of $r$<br>(C) The direction of the gravitational field is towards the right<br>(D) The direction of the gravitational field is towards the left

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

Each mass is at distance $\sqrt{r^{2}+a^{2}}$ from $P$. The vertical components cancel. The horizontal components both point from $P$ back towards the midpoint, i.e. to the left. So (D) is correct and (C) is incorrect.

From Q2, $E=\dfrac{2GMr}{(r^{2}+a^{2})^{3/2}}$. It is zero at $r=0$ and rises nonlinearly at first, as (A) says. Setting $\dfrac{dE}{dr}=0$:

$$(r^{2}+a^{2})-3r^{2}=0\quad\Rightarrow\quad r=\frac{a}{\sqrt{2}},$$

so $E$ has a maximum, and (B) is correct. (A) describes the rise from $r=0$; strictly the field falls again beyond $r=a/\sqrt{2}$, but the clearly false statement is (C).

</div>
</details>

**Q2.** The net acceleration due to gravity at $P$ is<br>(A) $\dfrac{GMr}{r^{2}+a^{2}}$<br>(B) $\dfrac{2GMr}{r^{2}+a^{2}}$<br>(C) $\dfrac{GMr}{(r^{2}+a^{2})^{-3/2}}$<br>(D) $\dfrac{2GMr}{(r^{2}+a^{2})^{3/2}}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (D)</p>

Each mass gives $\dfrac{GM}{r^{2}+a^{2}}$ along the line to it. Only the components along the bisector survive, each scaled by $\cos\theta=\dfrac{r}{\sqrt{r^{2}+a^{2}}}$:

$$g=2\cdot\frac{GM}{r^{2}+a^{2}}\cdot\frac{r}{\sqrt{r^{2}+a^{2}}}$$

$$=\frac{2GMr}{(r^{2}+a^{2})^{3/2}}.$$

</div>
</details>

</div>

<p class="booklet-section">Day 4 (Advanced) · More than one correct</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** Two small objects of unequal masses $m_1$ and $m_2$ ($m_1>m_2$) are separated by a distance $r$.<br>(A) The magnitude of the gravitational field at the centre of mass of the system is zero<br>(B) The direction of the gravitational field at the geometric centre of the system is towards the object of mass $m_1$<br>(C) The direction of the gravitational field at the geometric centre of the system is towards the object of mass $m_2$<br>(D) The magnitude of the gravitational field is zero at a point on the line joining the two objects closer to the object of mass $m_2$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B), (D)</p>

**(A)** The centre of mass is at $x_1=\dfrac{m_2r}{m_1+m_2}$ from $m_1$ and $x_2=\dfrac{m_1r}{m_1+m_2}$ from $m_2$. The two fields there are in the ratio

$$\frac{Gm_1/x_1^{2}}{Gm_2/x_2^{2}}=\frac{m_1^{3}}{m_2^{3}}\neq1,$$

so the field is not zero. (A) is false.

**(B), (C)** At the midpoint both masses are $r/2$ away, so the larger mass $m_1$ wins. The field points towards $m_1$: (B) true, (C) false.

**(D)** At the null point $\dfrac{m_1}{x^{2}}=\dfrac{m_2}{(r-x)^{2}}$, so $\dfrac{r-x}{x}=\sqrt{\dfrac{m_2}{m_1}}<1$. The point is nearer $m_2$. (D) true.

</div>
</details>

**Q2.** The figure shows two concentric shells $M_1$ and $M_2$ of radius $R_1$ and $R_2$. Identify the correct statements.<br>(A) If a particle of mass $m$ is released at $A$ then it does not move<br>(B) If a particle of mass $m$ is released at $B$ then it does not move<br>(C) If a particle of mass $m$ is released at $B$ it will have greater acceleration than if it were released at $C$<br>(D) Work done by an external agent to move the particle of mass $m$ from $O$ to $A$ is zero

![Two concentric shells about O: inner shell M2 of radius R2 and outer shell M1 of radius R1. On a line through O, A lies inside the inner shell, B between the shells, and C outside the outer shell.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p299-shells.svg){: style="width:min(100%,300px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A), (D)</p>

A shell exerts no field at points inside it.

**(A)** $A$ is inside both shells, so the field there is zero and the particle stays at rest. True.

**(B)** $B$ is inside $M_1$ but outside $M_2$. The field is $\dfrac{GM_2}{OB^{2}}\neq0$, towards $O$. The particle moves. False.

**(C)** At $C$, outside both shells, the field is $\dfrac{G(M_1+M_2)}{OC^{2}}$. Whether this is smaller than $\dfrac{GM_2}{OB^{2}}$ depends on the masses and distances (a heavy outer shell makes the field at $C$ larger). It is not true in general. False.

**(D)** The field is zero everywhere inside the inner shell, so the potential is constant from $O$ to $A$. Moving the particle slowly needs no work. True.

</div>
</details>

**Q3.** Choose the correct options for particles under their mutual gravitational force:<br>(A) two particles can be in equilibrium<br>(B) two particles can not be in equilibrium<br>(C) three particles can be in equilibrium<br>(D) one of the three particles can be in equilibrium

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B), (D)</p>

Gravity is always attractive. Two particles pull each other together, and nothing else acts, so neither can be in equilibrium: (B) true, (A) false.

With three particles, an outer particle is pulled inward by both the others, and nothing pulls it outward. If they are not collinear, each particle is pulled into the triangle. So all three can never be at rest together: (C) false.

The middle particle of three collinear ones can sit at the null point of the outer two, where their pulls cancel. So one of them can be in equilibrium: (D) true.

The scan prints "two particle scan bein equilibrium", "particle scan" and "mutual gravitational form"; these are read as "particles can be in equilibrium" and "mutual gravitational force".

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">297</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
