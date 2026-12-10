---
layout: default
title: "Typed p. 78"
book_page: "78"
scan: 80
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 15 — oblique collision, with the line-of-impact formulas worked out in blue boxes"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=80 book_page="78" chapter="Centre of Mass · Day 15" prev_scan=79 prev_label="77" next_scan=81 next_label="79" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 15</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Oblique collision
{: .notebook-manuscript-heading}

During a collision a pair of equal and opposite impulses acts at the moment of impact. If, just before impact, at least one of the objects was moving in a direction different from the line of those impulses, the collision is oblique.

In the figure two balls collide obliquely. The impulses act along the line of impact, which is the line of action of the impulse. If the spheres are smooth, the line of impact is the common normal: the line $XX'$ through the two centres. $YY'$ is the axis perpendicular to $XX'$.

The velocity of each sphere is split into a component along $XX'$ and a component along $YY'$. The symbols $u_{1x}$, $u_{2x}$ are the components along $XX'$ before impact, and $v_{1x}$, $v_{2x}$ are those components after impact.

**Along the line of impact**

(i) Linear momentum of the system is conserved along any direction.

(ii) Every formula of a head-on collision applies to the components along $XX'$.

$$v_{1x}=\left(\frac{m_1-em_2}{m_1+m_2}\right)u_{1x}+\left(\frac{m_2+em_2}{m_1+m_2}\right)u_{2x}$$

$$v_{2x}=\left(\frac{m_2-em_1}{m_1+m_2}\right)u_{2x}+\left(\frac{m_1+em_1}{m_1+m_2}\right)u_{1x}$$

<div class="info-card" markdown="1">

**Where the two formulas come from**

Only two facts are used, and both are written along $XX'$. Take the positive sense from $X$ toward $X'$, and give every component that sign.

Momentum along $XX'$ is conserved, because the two impulses are equal and opposite:

$$m_1 u_{1x}+m_2 u_{2x}=m_1 v_{1x}+m_2 v_{2x}. \tag{1}$$

The coefficient of restitution compares separation with approach along the same line:

$$v_{2x}-v_{1x}=e\,(u_{1x}-u_{2x}). \tag{2}$$

Solve (2) for the second sphere, $v_{2x}=v_{1x}+e(u_{1x}-u_{2x})$, and put that into (1):

$$m_1 u_{1x}+m_2 u_{2x}=(m_1+m_2)v_{1x}+m_2 e\,u_{1x}-m_2 e\,u_{2x}.$$

Collect the terms in $v_{1x}$:

$$v_{1x}=\frac{(m_1-em_2)\,u_{1x}+m_2(1+e)\,u_{2x}}{m_1+m_2}.$$

The sheet writes the second coefficient as $(m_2+em_2)/(m_1+m_2)$. That is the same number, because $m_2+em_2=m_2(1+e)$.

The companion result for the second sphere is

$$v_{2x}=\frac{(m_2-em_1)\,u_{2x}+m_1(1+e)\,u_{1x}}{m_1+m_2},$$

and $m_1+em_1=m_1(1+e)$.

One check: equal masses, $e=1$, and the second sphere at rest along $XX'$ ($u_{2x}=0$). Then $v_{1x}=0$ and $v_{2x}=u_{1x}$. The moving sphere hands its line-of-impact component to the target, which is the familiar head-on result. Any sideways component it had is still there, so it glances off instead of stopping.

</div>

(iii) The law of restitution applies along the line of impact:

$$e=\frac{\text{velocity of separation along the line of impact}}{\text{velocity of approach along the line of impact}}=\frac{v_{2x}-v_{1x}}{u_{1x}-u_{2x}}.$$

<div class="info-card" markdown="1">

**How to read this fraction**

Separation along $XX'$ is $v_{2x}-v_{1x}$: how fast sphere 2 is pulling away from sphere 1 after impact, in the positive sense. Approach is $u_{1x}-u_{2x}$: how fast sphere 1 was closing on sphere 2 before impact.

The two differences use the same order, sphere 2 minus sphere 1 after impact, and sphere 1 minus sphere 2 before impact. With that order the ratio is $e$, and it stays positive when the spheres really do approach and then separate.

The note on the sheet matters here. A component pointing toward $X'$ is positive and a component pointing toward $X$ is negative. Swapping a sign turns approach into separation and makes $e$ come out negative, which is the signal that a sign was entered the wrong way.

</div>

(iv) The components along $YY'$ do not change, because no force acts along that line:

$$u_{1y}=v_{1y},\qquad u_{2y}=v_{2y}.$$

<div class="info-card" markdown="1">

**Where the impulse comes from**

Newton's second law says the force on a body is the rate of change of its momentum:

$$\vec{F}=\frac{\mathrm{d}\vec{p}}{\mathrm{d}t}.$$

Integrate both sides over the short time the force acts:

$$\int_{t_1}^{t_2}\vec{F}\,\mathrm{d}t=\Delta\vec{p}.$$

That change of momentum is the momentum afterwards minus the momentum before:

$$\Delta\vec{p}=\vec{p}_{\text{after}}-\vec{p}_{\text{before}}.$$

The integral is the impulse $\vec{J}$. When the force is roughly constant for a short time $\Delta t$,

$$\vec{J}=\vec{F}\,\Delta t=\Delta\vec{p}.$$

Impulse is force multiplied by the time it acts, and it equals the change in momentum. A newton-second is the same unit as $\mathrm{kg\,m/s}$.

**On this collision.** Two smooth spheres touch at one point. The contact force is perpendicular to both surfaces there, so it lies along the common normal $XX'$. Along $YY'$ no force acts between them. The impulse on each sphere therefore points only along $XX'$, and the momentum of each sphere changes only along that line. Each sphere keeps the sideways momentum it arrived with, which is why

$$u_{1y}=v_{1y},\qquad u_{2y}=v_{2y}.$$

**The same step on a folded chain.** A falling arm reaches the bend at speed $v$ and stops. In a time $\mathrm{d}t$ a small piece $\mathrm{d}m$ loses momentum $(\mathrm{d}m)\,v$. The tension at the bend supplies that impulse:

$$T\,\mathrm{d}t=(\mathrm{d}m)\,v.$$

The notes take $\mathrm{d}m=\mu\,\mathrm{d}y/2$. Divide by $\mathrm{d}t$ and use $\mathrm{d}y/\mathrm{d}t=v$:

$$T=\frac{\mu v^{2}}{2}.$$

The falling arm is in free fall, so $v^{2}=2gy$ and the tension that stops the links is $T=\mu gy$. The full working is on the [folded chain]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-22/' | relative_url }}).

Impulse is Newton's second law integrated over the short time the force acts. The collision uses it along $XX'$, and the chain uses it at the bend.

</div>

<div class="info-card" markdown="1">

**Why the sideways component is a passenger**

For smooth spheres the impulse is only along the common normal, $XX'$. Along $YY'$ the impulse on each sphere is zero, so each sphere keeps its own sideways momentum. This is stronger than conservation for the pair: each velocity component along $YY'$ is separately unchanged.

That is why an oblique collision is a head-on collision plus a slide. Do the head-on arithmetic with $u_{1x}$, $u_{2x}$ and $e$, write down $v_{1x}$ and $v_{2x}$, then copy $u_{1y}$ and $u_{2y}$ across as $v_{1y}$ and $v_{2y}$. The velocity of each sphere after impact is the pair $(v_x,\, v_y)$.

If the spheres were rough, friction would add an impulse along $YY'$ and those components would change. The sheet's rule $u_y=v_y$ is the smooth case.

</div>

**Note.** Every component is substituted with its proper sign.

**Important**

(i) The line of impact is along the change in momentum of either body.

(ii) If one body is at rest before the collision, the line of impact is along the direction of motion of that body after the collision.

<div class="info-card" markdown="1">

**Why those two facts follow**

The impulse on a body is its change of momentum, and for a smooth sphere that impulse has only an $XX'$ component. So the change in momentum of either sphere points along the line of impact. On a diagram, that direction is

$$\vec{p}_{\text{after}}-\vec{p}_{\text{before}}$$

for either ball.

Now let sphere 2 be at rest, so its initial velocity is zero and both of its components are zero. After impact its sideways component is still zero, and the only velocity it can have lies along $XX'$. Its direction of motion after the collision is the line of impact. The sphere that was already moving can leave at an angle, because it keeps the component it already had along $YY'$.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">78</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
