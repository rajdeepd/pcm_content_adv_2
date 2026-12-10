---
layout: default
title: "Typed 9.1"
book_page: "9.1"
scan: 7
parent: Typed pages
grand_parent: Phase Book
description: "1. Rigid body motion; 2. Rotational motion — kinematics; Illustration 1"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=7 book_page="9.1" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb91">

<header class="pb91-banner">
  <p class="pb91-title">Rotational Dynamics</p>
  <p class="pb91-syllabus">There has been NO CHANGE in the latest Syllabus of JEE MAIN provided by NTA in this Chapter</p>
</header>

<div class="pb91-cols">
<div class="pb91-col" markdown="1">

<p class="pb91-sec">1. &nbsp; RIGID BODY MOTION</p>

**RIGID BODY**

A rigid body is a collection of a large number of material particles, which do not change their mutual distances with time. In other words there is no deformation (change in shape or size) of the object with time.

**Types of Motion**

**1. Translational:** If all the particles have same velocity at any given time then it is translational motion. Also

</div>
<div class="pb91-col" markdown="1">

rigid body moves parallel to itself in translational motion.

**2. Pure Rotational:** A rigid body is said to be in pure rotation if every particle of the body moves in a circle and the centres of all the circles lie on a straight line called the axis of rotation.

**3. Combined translation and rotational:** A general plane motion is a combination of translation and rotation.

</div>
</div>

<figure class="pb91-wide">
  <img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-1-motions.png" alt="Translational motion, rotational motion, and combination motion.">
</figure>

<div class="pb91-cols">
<div class="pb91-col" markdown="1">

<p class="pb91-sec">2. &nbsp; ROTATIONAL MOTION-KINEMATICS</p>

<img class="pb91-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-1-ellipse.png" alt="Point P on a rigid body. Velocity v, tangential acceleration a sub t, and normal acceleration a sub n.">

Any point \(P\) moves in a circle about the axis of rotation.

<div class="pb91-eqs" markdown="0">
<div>
<p>\(V = r\omega\)</p>
<p>\(a_t = r\alpha\)</p>
<p>\(a_n = \dfrac{V^{2}}{r} = \omega^{2}\)</p>
</div>
<div>
<p class="pb91-eq-h">Vector form</p>
<p>\(\vec{v} = \vec{\omega} \times \vec{r}\)</p>
<p>\(\vec{a}_{t} = \vec{\alpha} \times \vec{r}\)</p>
</div>
</div>

If \(\alpha\) is constant,

<p class="pb91-eq">\(\omega = \omega_{0} + \alpha t\)</p>
<p class="pb91-eq">\(\Delta\theta = \omega_{0}t + \dfrac{1}{2}\alpha t^{2}\)</p>
<p class="pb91-eq">\(\omega^{2} = \omega_{0}^{2} + 2\alpha\Delta\theta\)</p>

</div>
<div class="pb91-col" markdown="1">

<div class="pb91-ill" markdown="1">

<p class="pb91-ill-h">Illustration 1</p>

A belt moves over two pulleys \(A\) and \(B\) as shown in the figure. The pulleys are mounted on two fixed horizontal axles. Radii of the pulleys \(A\) and \(B\) are 50 cm and 80 cm respectively. Pulley \(A\) is driven at constant angular acceleration 0.8 rad/s\(^{2}\) until the pulley \(B\) acquires an angular velocity of 10 rad/s. The belt does not slide on either of the pulleys.

<img class="pb91-pulley" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-1-pulleys.png" alt="Belt over pulleys A and B, with point C on the upper belt.">

**(a)** Find acceleration of a point \(C\) on the belt and angular acceleration of the pulley \(B\).

**(b)** How long after the pulley \(B\) achieve angular velocity of 10 rad/s.

</div>

</div>
</div>

<footer class="pb91-foot">
  <div class="pb91-foot-rule"><span class="pb91-brand">Rotational Dynamics</span></div>
  <span class="pb91-num">9.1</span>
</footer>

</div>

<style>
  .pb91 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb91-banner { margin: 0 0 0.7rem; }
  .pb91-title { margin: 0; text-align: center; font-family: "Palatino Linotype", Palatino, Georgia, serif; font-style: italic; font-weight: 700; font-size: 1.85rem; letter-spacing: 0.01em; background: #ececec; border-top: 2px solid #222; border-bottom: 2px solid #222; padding: 0.55rem 0.4rem 0.45rem; }
  .pb91-syllabus { margin: 0.35rem 0 0; background: #4a4a4a; color: #fff; text-align: center; font-style: italic; font-size: 0.78rem; padding: 0.28rem 0.5rem; }
  .pb91-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb91-col { min-width: 0; }
  .pb91-sec { font-weight: 800; font-size: 0.98rem; margin: 0 0 0.3rem; letter-spacing: 0.01em; }
  .pb91-wide { margin: 0.35rem 0 0.55rem; }
  .pb91-wide img { display: block; width: min(100%, 640px); height: auto; margin: 0 auto; }
  .pb91-fig { display: block; width: min(100%, 230px); height: auto; margin: 0.15rem auto 0.35rem; }
  .pb91-pulley { display: block; width: min(100%, 280px); height: auto; margin: 0.35rem auto; }
  .pb91-eqs { display: grid; grid-template-columns: 1fr 1fr; gap: 0.2rem 0.6rem; margin: 0.25rem 0 0.35rem; }
  .pb91-eqs p, .pb91-eq { margin: 0.12rem 0; }
  .pb91-eq-h { font-weight: 700; }
  .pb91-ill { border: 1px solid #222; margin: 0; padding: 0 0.45rem 0.4rem; }
  .pb91-ill-h { background: #e6e6e6; margin: 0 -0.45rem 0.35rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb91-foot { margin-top: 1rem; text-align: center; }
  .pb91-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb91-foot-rule::before, .pb91-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb91-foot .pb91-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb91-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb91 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>

{% include pcm_phyph3_typed_foot.html %}
