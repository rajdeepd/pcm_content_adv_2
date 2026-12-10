---
layout: default
title: "Typed 9.10"
book_page: "9.10"
scan: 16
parent: Typed pages
grand_parent: Phase Book
description: "Q28–Q30, combined rotation and translation, Illustration 16, instantaneous centre"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=16 book_page="9.10" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb910">

<header class="pb910-head">
  <span class="pb910-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb910-logo">MODULUS</span>
    <span class="pb910-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb910-top">
<div class="pb910-col" markdown="1">

**28.** In the adjoining figure, a weight $W$ is attached to a string wrapped round a solid cylinder of mass $M$ mounted on a frictionless horizontal axle at $O$. If the weight starts from rest and falls a distance $h$, then its speed at that instant is

![Solid cylinder of mass M and radius R about O, with hanging weight W on a wrapped string.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-q28.svg){: .pb910-fig}

<div class="pb910-opts" markdown="1">

(a) proportional to $R$

(b) proportional to $1/R$

(c) proportional to $1/R^{2}$

(d) independent of $R$

</div>

**29.** A light, flexible, inextensible string is wrapped several times around a drum (a solid cylinder) of mass $50\,\mathrm{kg}$ and diameter $0.12\,\mathrm{m}$, which rotates about a stationary horizontal axis held by frictionless bearings as shown in figure.

![Drum on a stand with horizontal force F pulling the free end of the string.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-q29.svg){: .pb910-fig}

</div>
<div class="pb910-col" markdown="1">

The free end of the string is pulled with a constant $9\,\mathrm{N}$ force for a distance of $2\,\mathrm{m}$, as the string unwinds without slipping and turns the cylinder. If the cylinder is initially at rest, its final angular speed is,

<div class="pb910-opts" markdown="1">

(a) $10\sqrt{2}\,\mathrm{rad/s}$

(b) $10\,\mathrm{rad/s}$

(c) $20\sqrt{2}\,\mathrm{rad/s}$

(d) $20\,\mathrm{rad/s}$

</div>

**30.** The moment of inertia of a solid flywheel about its axis is $0.1\,\mathrm{kg\,m}^{2}$. A tangential force of $2\,\mathrm{kg\,wt.}$ is applied round the circumference of the flywheel with the help of a string and mass arrangement as shown in the figure. If the radius of the wheel is $0.1\,\mathrm{m}$, find the acceleration of the mass

![Flywheel of radius 0.1 m with hanging 2 kg mass and tension F on the string.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-q30.svg){: .pb910-fig}

<div class="pb910-opts" markdown="1">

(a) $163.3\,\mathrm{rad/s}^{2}$

(b) $16.3\,\mathrm{rad/s}^{2}$

(c) $81.66\,\mathrm{rad/s}^{2}$

(d) $8.16\,\mathrm{rad/s}^{2}$

</div>

</div>
</div>

<div class="pb910-bar" aria-hidden="true"></div>

<div class="pb910-cols">
<div class="pb910-col" markdown="1">

<p class="pb910-sec">7. &nbsp; COMBINED ROTATION AND TRANSLATION MOTION OF A RIGID BODY</p>

If the axis of rotation is moving with respect to ground then the motion is combined translational and rotational motion.

***Kinematics***

The most general motion of a rigid body can be thought of as a sum of two independent motions. A translation of some point of the body plus a rotation about this point. This is called **Chasle’s Theorem**. A convenient choice of the point is the centre of mass of the body. One good example of the type of motion is rolling of a wheel.

The general motion of the body can be thought of as the result of a translation of the point $Q$ and the motion of the body about $Q$. Let us choose another point $P$ in the body with position vector $\vec{r}\_{P}$. Let $\vec{r}\_{P/Q}$ denote the position vector of $P$ with respect to $Q$, then $\vec{r}\_{P}=\vec{r}\_{Q}+\vec{r}\_{P/Q}$.

By differentiating we get, $\vec{v}\_{P}=\vec{v}\_{Q}+\vec{v}\_{P/Q}$.

For a rigid body, the distance between the particles remain unchanged during its motion *i.e.*, $r\_{P/Q}=\text{constant}$.

![Rigid body: velocity of P relative to Q, and relative to ground with V_Q and omega r.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-vel.svg){: .pb910-fig-wide}

For velocities

$$V_{P}=\sqrt{V_{Q}^{2}+(\omega r)^{2}+2V_{Q}\omega r\cos\theta}$$

For acceleration:

![Rigid body: acceleration of P relative to Q, and relative to ground with a_Q, omega^2 r and alpha r.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-acc.svg){: .pb910-fig-wide}

$\theta$, $\omega$, $\alpha$ are same about every point of the body (or any other point outside which is rigidly attached to the body).

</div>
<div class="pb910-col" markdown="1">

<div class="pb910-ill" markdown="1">

<p class="pb910-ill-h">Illustration 16</p>

The centre of mass of a uniform rod of length $10\,\mathrm{m}$ is moving with a translational velocity of $50\,\mathrm{m/s}$ on a frictionless horizontal surface as shown in the figure and the rod rotates about its centre of mass with an angular velocity of $5\,\mathrm{rad/s}$. Find out $V\_{A}$ and $V\_{B}$.

![Vertical rod AB of length 10 m with V_cm to the right and counterclockwise omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-ill16.svg){: .pb910-fig-mid}

**Solution:**

![Rod AB with velocity components at A and B from V_cm and omega(l/2).](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-ill16-sol.svg){: .pb910-fig}

$$V_{A}=\bigl(V_{cm}-\omega\cdot l/2\bigr)=50-5\times 5=25\,\mathrm{m/s}$$

$$V_{B}=\bigl(V_{cm}+\omega\tfrac{l}{2}\bigr)=50+25=75\,\mathrm{m/s}$$

</div>

<p class="pb910-sec pb910-sec--sub">Method of Instantaneous Center of Rotation</p>

**Methods to locate instantaneous centre of rotation**

**(a)** If $v$ and $\omega$ are given mark a distance

$$r=\dfrac{v}{\omega}$$

on a line perpendicular to $\vec{v}$

![Irregular body with velocity v, omega, and instantaneous centre P at distance r = v/omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-10-iar-a.svg){: .pb910-fig}

</div>
</div>

<footer class="pb910-foot">
  <div class="pb910-foot-rule"><span class="pb910-brand">Physics</span></div>
  <span class="pb910-num">9.10</span>
</footer>

</div>

<style>
  .pb910 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb910-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb910-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb910-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb910-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb910-top, .pb910-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb910-col { min-width: 0; overflow: hidden; }
  .pb910-col::after { content: ""; display: table; clear: both; }
  .pb910-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; }
  .pb910-bar::before, .pb910-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb910-bar::before { left: 0; }
  .pb910-bar::after { right: 0; }
  .pb910-sec { font-weight: 800; font-size: 0.92rem; margin: 0 0 0.25rem; letter-spacing: 0.01em; }
  .pb910-sec--sub { font-style: italic; margin-top: 0.55rem; }
  .pb910-ill { border: 1px solid #222; margin: 0.15rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb910-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb910-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb910-opts p { margin: 0; }
  .pb910 img.pb910-fig, .pb910 .pb910-fig { float: right; clear: right; width: 42%; max-width: 148px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb910 img.pb910-fig-mid { display: block; width: min(100%, 200px); height: auto; margin: 0.2rem auto; }
  .pb910 img.pb910-fig-wide { display: block; width: min(100%, 320px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb910-foot { margin-top: 1rem; text-align: center; }
  .pb910-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb910-foot-rule::before, .pb910-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb910-foot .pb910-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb910-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb910 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb910 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
