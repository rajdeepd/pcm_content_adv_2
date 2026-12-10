---
layout: default
title: "Typed p. 66"
book_page: "66"
scan: 68
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 13 Mains — head-on elastic collisions, with a worked blue box for each question"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=68 book_page="66" chapter="Centre of Mass · Day 13" prev_scan=67 prev_label="65" next_scan=69 next_label="67" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 13 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Head-on collision
{: .notebook-manuscript-heading}

**Q1.** A particle moving with kinetic energy $K$ makes a head-on elastic collision with an identical particle at rest. Find the maximum elastic potential energy of the system during the collision.

<div class="info-card" markdown="1">

**Answer:** $\dfrac{K}{2}$

Call the incoming speed $u$ and each mass $m$. Then $K=\tfrac{1}{2}mu^{2}$.

The centre of mass moves at $u/2$ throughout, because the target is at rest and the masses are equal. In that frame the two particles approach each other at $u/2$ each.

The spring-like deformation between them is greatest at the instant their relative velocity is zero. In the centre-of-mass frame both are then at rest, so in the lab both move at $u/2$. The kinetic energy left at that instant is

$$2\times\frac{1}{2}m\left(\frac{u}{2}\right)^{2}=\frac{1}{4}mu^{2}=\frac{K}{2}.$$

The collision is elastic, so the missing half has gone into elastic potential energy. That is the maximum:

$$U_{\max}=K-\frac{K}{2}=\frac{K}{2}.$$

After the particles separate, this potential energy returns to kinetic energy. For equal masses the first particle stops and the second leaves with kinetic energy $K$.

</div>

**Q2.** What is the fractional decrease in the kinetic energy of a particle of mass $m_1$ when it makes a head-on elastic collision with a particle of mass $m_2$ kept at rest?

<div class="info-card" markdown="1">

**Answer:** $\dfrac{4 m_1 m_2}{(m_1+m_2)^{2}}$

Let the first particle arrive at speed $u$. After a head-on elastic collision with a target at rest,

$$v_1=\frac{m_1-m_2}{m_1+m_2}\,u.$$

Kinetic energy scales with the square of the speed, so the fraction that $m_1$ still has is

$$\frac{K_1'}{K_1}=\left(\frac{m_1-m_2}{m_1+m_2}\right)^{2}.$$

The fractional decrease is what it has lost:

$$\frac{K_1-K_1'}{K_1}=1-\left(\frac{m_1-m_2}{m_1+m_2}\right)^{2}=\frac{(m_1+m_2)^{2}-(m_1-m_2)^{2}}{(m_1+m_2)^{2}}=\frac{4 m_1 m_2}{(m_1+m_2)^{2}}.$$

That lost energy is exactly the kinetic energy given to $m_2$. Two checks: if $m_1=m_2$ the fraction is $1$, and the first particle stops; if one mass is much larger than the other the fraction is small, and the first particle keeps nearly all of its kinetic energy.

</div>

**Q3.** Two balls are moving towards each other on a vertical line and collide as shown. Find their velocities just after the collision. The sheet writes

$$x_{\mathrm{cm}}=\frac{m_1 x_1+m_2 x_2}{m_1 m_2}.$$

The upper ball has mass $2\,\mathrm{kg}$ and moves downward at $3\,\mathrm{m/s}$. The lower ball has mass $4\,\mathrm{kg}$ and moves upward at $4\,\mathrm{m/s}$.

<div class="info-card" markdown="1">

**Answer:** the $2\,\mathrm{kg}$ ball moves upward at $\dfrac{19}{3}\,\mathrm{m/s}$; the $4\,\mathrm{kg}$ ball moves downward at $\dfrac{2}{3}\,\mathrm{m/s}$.

The centre of mass is

$$x_{\mathrm{cm}}=\frac{m_1 x_1+m_2 x_2}{m_1+m_2}.$$

The denominator on the sheet is printed as the product $m_1 m_2$. The velocities after impact also need the coefficient of restitution. The sheet does not print $e$. The working below takes the collision as elastic, as in the other questions on this page.

Take upward as positive. Then $u_1=-3\,\mathrm{m/s}$ for the $2\,\mathrm{kg}$ ball and $u_2=+4\,\mathrm{m/s}$ for the $4\,\mathrm{kg}$ ball. Momentum before the collision is

$$2(-3)+4(4)=10\,\mathrm{kg\,m/s},$$

so the centre of mass rises at $10/6=5/3\,\mathrm{m/s}$.

For a head-on elastic collision,

$$v_1=\frac{u_1(m_1-m_2)+2 m_2 u_2}{m_1+m_2}=\frac{(-3)(2-4)+2\cdot 4\cdot 4}{6}=\frac{19}{3}\,\mathrm{m/s},$$

$$v_2=\frac{u_2(m_2-m_1)+2 m_1 u_1}{m_1+m_2}=\frac{4(4-2)+2\cdot 2\cdot(-3)}{6}=-\frac{2}{3}\,\mathrm{m/s}.$$

The $2\,\mathrm{kg}$ ball rebounds upward at $19/3\,\mathrm{m/s}$. The $4\,\mathrm{kg}$ ball is turned around and moves downward at $2/3\,\mathrm{m/s}$.

Momentum afterwards is $2(19/3)+4(-2/3)=10$, the same as before. The closing speed was $7\,\mathrm{m/s}$ and the separating speed is $19/3-(-2/3)=7\,\mathrm{m/s}$, so $e=1$.

</div>

**Q4.** Four identical balls A, B, C and D are placed in a line on a frictionless horizontal surface. A and D are moved with the same speed $u$ towards the middle, as shown. Assuming elastic collisions, find the final velocities.

A moves to the right. D moves to the left. B and C are at rest between them.

<div class="info-card" markdown="1">

**Answer:** A moves left at $u$, D moves right at $u$, and B and C are at rest.

Identical masses on a line exchange their velocities in a head-on elastic collision. Take right as positive, so A starts at $+u$ and D starts at $-u$.

1. A hits B. A stops and B moves right at $u$.
2. D hits C. D stops and C moves left at $u$.
3. B and C meet head-on, each at speed $u$. They exchange velocities: B moves left at $u$, and C moves right at $u$.
4. B hits A, which is at rest. They exchange: A moves left at $u$, and B stops.
5. C hits D, which is at rest. They exchange: D moves right at $u$, and C stops.

Nothing is left to collide with. The final velocities are

$$v_A=-u,\qquad v_B=0,\qquad v_C=0,\qquad v_D=+u.$$

The two outer balls have turned around and left at speed $u$. The two inner balls are at rest.

</div>

**Q5.** A ball is moving with velocity $2\,\mathrm{m/s}$ towards a heavy wall. The wall is moving towards the ball at $1\,\mathrm{m/s}$, as shown. The collision is elastic. Find the velocity of the ball immediately after the collision.

The ball moves to the right. The wall moves to the left.

<div class="info-card" markdown="1">

**Answer:** $4\,\mathrm{m/s}$ to the left.

The wall is heavy, so its velocity stays $-1\,\mathrm{m/s}$ if right is positive. For an elastic collision with a very heavy object, the ball's velocity relative to the wall reverses.

Before impact the ball's velocity relative to the wall is $2-(-1)=3\,\mathrm{m/s}$. After impact it is $-3\,\mathrm{m/s}$:

$$v-(-1)=-3,\qquad v=-4\,\mathrm{m/s}.$$

The same result is the heavy-wall formula $v=2V-u=2(-1)-2=-4\,\mathrm{m/s}$.

The ball rebounds at $4\,\mathrm{m/s}$, away from the wall. The closing speed was $3\,\mathrm{m/s}$ and the separating speed is $-4-(-1)=3\,\mathrm{m/s}$ in magnitude, so the collision is elastic.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">66</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
