---
layout: default
title: "Typed p. 74"
book_page: "74"
scan: 76
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 15 head-on collisions — worked solutions for Q4, Q6, Q7, Q8 and Q10"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=76 book_page="74" chapter="Centre of Mass · Day 15" prev_scan=75 prev_label="73" next_scan=77 next_label="75" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 15</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Head-on collision (additional exercise)
{: .notebook-manuscript-heading}

**Q4.** A body of mass $m$ moving with velocity $v$ collides head on with another body of mass $2m$ which is initially at rest. The ratio of the kinetic energy of the colliding body before and after the collision will be

(A) $1:1$ &emsp; (B) $2:1$ &emsp; (C) $4:1$ &emsp; (D) $9:1$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (D) $9:1$</p>

The sheet does not name $e$. The ratio $9:1$ is the elastic result, so take the collision as elastic. For a head-on elastic collision with the target at rest,

$$v_1=\frac{m_1-m_2}{m_1+m_2}\,u_1=\frac{m-2m}{3m}\,v=-\frac{v}{3},\qquad v_2=\frac{2m_1}{m_1+m_2}\,u_1=\frac{2v}{3}.$$

The first body rebounds at speed $v/3$. Its kinetic energy was $\tfrac{1}{2}mv^{2}$ and is now

$$\frac{1}{2}m\left(\frac{v}{3}\right)^{2}=\frac{1}{9}\cdot\frac{1}{2}mv^{2}.$$

The ratio of kinetic energy before to kinetic energy after, for that body, is $9:1$.

</div>
</details>

**Q6.** A steel ball strikes a steel plate at an angle $\theta$ with the vertical. If the coefficient of restitution is $e$, the angle with the vertical at which the rebound takes place is

(A) $\theta$ &emsp; (B) $\tan^{-1}\!\left[\dfrac{\tan\theta}{e}\right]$ &emsp; (C) $e\tan\theta$ &emsp; (D) $\tan^{-1}\!\left[\dfrac{e}{\tan\theta}\right]$

<div class="booklet-figure-slot" markdown="1">

![Steel ball hitting a horizontal plate. The incoming velocity u makes an angle theta with the vertical, and the rebound velocity v makes a larger angle phi with the same vertical](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p76-q6-plate.svg){: style="--fig-w:360px;width:100%;height:auto;display:block;margin:0.4rem auto;" loading="lazy"}

</div>

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B) $\tan^{-1}\!\left[\dfrac{\tan\theta}{e}\right]$</p>

The plate is horizontal, so the vertical is the normal. Just before impact the velocity makes an angle $\theta$ with that normal. Split it into a normal part $u\cos\theta$, straight into the plate, and a part $u\sin\theta$ along the plate.

The plate does not pull along itself, so the part along the plate is unchanged. Along the normal the plate is at rest, and the ball leaves at $e$ times its approach speed:

$$v_{\parallel}=u\sin\theta,\qquad v_{\perp}=eu\cos\theta.$$

The rebound also makes an angle $\phi$ with the vertical, and

$$\tan\phi=\frac{v_{\parallel}}{v_{\perp}}=\frac{u\sin\theta}{eu\cos\theta}=\frac{\tan\theta}{e}.$$

$$\phi=\tan^{-1}\!\left[\frac{\tan\theta}{e}\right].$$

When $e$ is less than $1$, the ball comes off flatter than it arrived, so $\phi$ is greater than $\theta$.

</div>
</details>

**Q7.** Two ice skaters A and B approach each other at right angles. Skater A has mass $30\,\mathrm{kg}$ and velocity $1\,\mathrm{m/s}$. Skater B has mass $20\,\mathrm{kg}$ and velocity $2\,\mathrm{m/s}$. They meet and cling together. Their final velocity is

(A) $2\,\mathrm{m/s}$ &emsp; (B) $1.5\,\mathrm{m/s}$ &emsp; (C) $1\,\mathrm{m/s}$ &emsp; (D) $2.5\,\mathrm{m/s}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C) $1\,\mathrm{m/s}$</p>

They cling, so this is one perfectly inelastic collision, and the two velocities are perpendicular. Take A's direction as $x$ and B's as $y$.

$$p_x=30\times 1=30\,\mathrm{kg\,m/s},\qquad p_y=20\times 2=40\,\mathrm{kg\,m/s}.$$

$$p=\sqrt{30^{2}+40^{2}}=50\,\mathrm{kg\,m/s}.$$

The combined mass is $50\,\mathrm{kg}$, so

$$V=\frac{50}{50}=1\,\mathrm{m/s}.$$

</div>
</details>

**Q8.** The collision of two balls of equal mass takes place at the origin. Before the collision the velocity components are $(v_x=50\,\mathrm{cm/s},\; v_y=0)$ and $(v_x=-40\,\mathrm{cm/s},\; v_y=30\,\mathrm{cm/s})$. The first ball comes to rest after the collision. The velocity components ($v_x$ and $v_y$, respectively) of the second ball are

(A) $10$ and $30\,\mathrm{cm/s}$ &emsp; (B) $30$ and $10\,\mathrm{cm/s}$ &emsp; (C) $5$ and $15\,\mathrm{cm/s}$ &emsp; (D) $15$ and $5\,\mathrm{cm/s}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A) $10$ and $30\,\mathrm{cm/s}$</p>

No external force acts during the impact, so each component of momentum is conserved on its own. The masses are equal, and the first ball stops, so the second ball carries the whole of the original momentum.

$$m(50)+m(-40)=m\,v_{2x}\implies v_{2x}=10\,\mathrm{cm/s},$$

$$m(0)+m(30)=m\,v_{2y}\implies v_{2y}=30\,\mathrm{cm/s}.$$

</div>
</details>

**Q10.** Two balls of equal mass have a head-on collision with speed $4\,\mathrm{m/s}$ each, travelling in opposite directions. If the coefficient of restitution is $\tfrac{1}{2}$, the speed of each ball after impact will be

(A) $1\,\mathrm{m/s}$ &emsp; (B) $2\,\mathrm{m/s}$ &emsp; (C) $3\,\mathrm{m/s}$ &emsp; (D) data insufficient

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B) $2\,\mathrm{m/s}$</p>

Take the velocities before impact as $+4\,\mathrm{m/s}$ and $-4\,\mathrm{m/s}$. Equal masses and a head-on collision give

$$v_1=\frac{u_1(1-e)+u_2(1+e)}{2}=\frac{4\left(1-\tfrac{1}{2}\right)+(-4)\left(1+\tfrac{1}{2}\right)}{2}=\frac{2-6}{2}=-2\,\mathrm{m/s},$$

$$v_2=\frac{u_2(1-e)+u_1(1+e)}{2}=\frac{-2+6}{2}=+2\,\mathrm{m/s}.$$

Each ball reverses, and each speed is $2\,\mathrm{m/s}$. The same number comes from the definition of $e$: the relative speed of approach is $8\,\mathrm{m/s}$, so the relative speed of separation is $e\times 8=4\,\mathrm{m/s}$. By symmetry that $4\,\mathrm{m/s}$ is shared as $2\,\mathrm{m/s}$ each.

</div>
</details>

Q12 of this exercise is on [typed p. 75]({{ '/class11/modulus/physics/phase3/exercise-book/typed/typed-page-77/' | relative_url }}), and Q19 is on [typed p. 76]({{ '/class11/modulus/physics/phase3/exercise-book/typed/typed-page-78/' | relative_url }}).

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">74</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
