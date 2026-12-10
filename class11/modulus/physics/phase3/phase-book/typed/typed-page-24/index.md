---
layout: default
title: "Typed 9.18"
book_page: "9.18"
scan: 24
parent: Typed pages
grand_parent: Phase Book
description: "8.2 Problems involving collisions; bodies free to move and hinged bodies; Illustrations 31–33"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=24 book_page="9.18" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb918">

<header class="pb918-head">
  <span class="pb918-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb918-logo">MODULUS</span>
    <span class="pb918-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb918-cols">
<div class="pb918-col" markdown="1">

<p class="pb918-sec">8.2 Problems involving collisions</p>

<p class="pb918-sec pb918-sec--sub">Impact of Bodies Free to Move</p>

Since no external force acts on the two body system, we can use principle of conservation of linear momentum, principle of conservation of angular momentum about any point and concept of coefficient of restitution.

<p class="pb918-ind" markdown="1">The coefficient of restitution is defined for components of velocities of points of contacts of the bodies along the line of impact.</p>

<p class="pb918-ind" markdown="1">While applying principle of conservation of angular momentum care must be taken in selecting the point about which we write the equation. The point about which we write angular momentum must be at rest relative to the selected inertial reference frame and as far as possible its location should be selected on line of velocity of the mass center in order to make zero the first term involving angular momentum of center of mass, zero.</p>

<div class="pb918-ill" markdown="1">

<p class="pb918-ill-h">Illustration 31</p>

![Stick of mass m and length l standing vertically; a ball of mass m moves with velocity u towards it along a line a distance x from the centre.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill31.png){: .pb918-fig-q}

**Find $x$ so that the ball and stick move with same velocity after elastic collision.**

**Solution:**

![Initial: ball m with velocity u at distance x below the centre of the stick. After: ball with V_cm and stick with V_cm and angular velocity omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill31-sol.png){: .pb918-fig-wide}

Conservation of angular momentum about a point below COM of rod (on the plane)

$$mv=2mv_{cm}\ \Rightarrow\ v_{cm}=\dfrac{v}{2}$$

Conservation of angular momentum about a point below COM of rod (on the plane)

$$mvx=I\omega+mv_{cm}x$$

equation of coefficient of restitution

$$(v_{cm}+\omega x)-v_{cm}=v$$

Solving the equations we get, $x=\dfrac{l}{\sqrt{12}}$

<p class="pb918-note">Note: the printed result is $l/\sqrt{12}$. Substituting $I=ml^{2}/12$ and $v\_{cm}=v/2$ into the printed equations gives $x=l/\sqrt{6}$.</p>

</div>

<div class="pb918-ill" markdown="1">

<p class="pb918-ill-h">Illustration 32</p>

**A particle of mass $m$ moving with a velocity $v\_{0}$ as shown in the figure collides and sticks to the rod of mass $m$, length $l$.**

![Particle m with velocity v0 approaching a vertical rod; the line of motion is a distance x below the centre cm; the system centre of mass is x/2 below the rod centre.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill32.png){: .pb918-fig-mid}

*(a)* Find the final angular velocity of rod.

*(b)* Find $x$ so that the far end of the rod does not move just after collision.

**Solution:**

The center of mass of point mass and rod system after collision is at a distance $\dfrac{x}{2}$ from center.

</div>

</div>
<div class="pb918-col" markdown="1">

<div class="pb918-ill pb918-ill--cont" markdown="1">

Before collision

![Before collision: particle m with velocity v0 at distance x below the rod centre cm; system centre of mass at x/2.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill32-before.png){: .pb918-fig-mid}

After collision

![After collision: rod with the particle stuck to it moves with V_cm and rotates with angular velocity omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill32-after.png){: .pb918-fig-small}

Conservation of linear momentum

$$mv_{0}=2mv_{cm}\ \Rightarrow\ v_{cm}=\dfrac{v_{0}}{2}$$

Conservation of angular momentum about a point at the table below COM

![Rod with the particle attached: V_cm at the top, omega and V_cm about the system centre of mass.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill32-b.png){: .pb918-fig}

$$mv_{0}\dfrac{x}{2}=\left(\dfrac{ml^{2}}{12}+\dfrac{mx^{2}}{4}\times 2\right)\omega$$

$$\omega=\dfrac{v_{0}x}{\dfrac{l^{2}}{6}+x^{2}}$$

For velocity of far end of rod to be zero

$$v_{cm}=\omega\left(\dfrac{l}{2}+x\right),\ \text{Solving }x=\dfrac{l}{6}$$

<p class="pb918-note">Note: the printed result is $x=l/6$; it follows when the distance from the system centre of mass to the far end, $\dfrac{l}{2}+\dfrac{x}{2}$, is used in $v\_{cm}=\omega(\cdot)$.</p>

</div>

<p class="pb918-sec pb918-sec--sub">Impact on Hinged Bodies</p>

When either or both of the bodies are hinged the reaction of the hinge during the impact act as external force on the two body system, therefore linear momentum no longer remain conserved and we cannot apply principle of conservation of linear momentum.

<p class="pb918-ind" markdown="1">When one of the bodies is hinged and other one is free to move, we can apply conservation of angular momentum about the hinge.</p>

<p class="pb918-ind" markdown="1">When both the bodies are hinged we cannot also apply conservation of angular momentum, and we have to use impulse momentum principle on both the bodies separately in addition to making use of coefficient of restitution.</p>

<div class="pb918-ill" markdown="1">

<p class="pb918-ill-h">Illustration 33</p>

![Point object m moving with velocity v towards the lower end of a vertical rod of mass m and length l; the rod is pivoted at its upper end.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-18-ill33.png){: .pb918-fig-q}

**A point object of mass $m$ moving horizontally hits the lower end of the uniform thin rod of length $l$ and mass $m$. The rod is resting on a horizontal, frictionless surface and pivoted at the other end as shown in figure.**

**Find out angular velocity of the system just after collision if**

*(a)* Collision is elastic

*(b)* the mass $m$ sticks to the rod after collision. In this case find the impulse on the hinge during collision.

</div>

</div>
</div>

<footer class="pb918-foot">
  <div class="pb918-foot-rule"><span class="pb918-brand">Physics</span></div>
  <span class="pb918-num">9.18</span>
</footer>

</div>

<style>
  .pb918 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb918-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb918-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb918-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb918-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb918-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb918-col { min-width: 0; overflow: hidden; }
  .pb918-col::after { content: ""; display: table; clear: both; }
  .pb918-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb918-sec--sub { font-size: 0.95rem; }
  .pb918-ind { text-indent: 1.4rem; text-align: justify; }
  .pb918-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb918-ill--cont { padding-top: 0.3rem; }
  .pb918-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb918 img.pb918-fig-q { float: right; clear: right; width: 28%; max-width: 100px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb918 img.pb918-fig { float: right; clear: right; width: 40%; max-width: 130px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb918 img.pb918-fig-small { display: block; width: min(60%, 120px); height: auto; margin: 0.2rem auto; }
  .pb918 img.pb918-fig-mid { display: block; width: min(60%, 140px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb918 img.pb918-fig-wide { display: block; width: min(100%, 280px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb918-note { font-size: 0.8rem !important; font-style: italic; color: #475569; }
  .pb918-foot { margin-top: 1rem; text-align: center; }
  .pb918-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb918-foot-rule::before, .pb918-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb918-foot .pb918-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb918-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb918 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb918 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
