---
layout: default
title: "Typed 9.11"
book_page: "9.11"
scan: 17
parent: Typed pages
grand_parent: Phase Book
description: "Instantaneous centre methods, Illustrations 17–19, KE and dynamics of combined motion"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=17 book_page="9.11" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb911">

<header class="pb911-head">
  <span class="pb911-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb911-logo">MODULUS</span>
    <span class="pb911-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb911-cols">
<div class="pb911-col" markdown="1">

**(b)** If velocities of two points are given, draw lines $\perp$ to the velocity vectors and locate the point of intersection.

![Rigid body with velocities V_A and V_B; perpendiculars meet at instantaneous centre P.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-iar-b.svg){: .pb911-fig-mid}

**(c)** If the given velocities are parallel

![Same-direction parallel velocities V_A and V_B; P lies beyond the slower point.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-iar-c1.svg){: .pb911-fig-half}
![Opposite parallel velocities; P lies between A and B.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-iar-c2.svg){: .pb911-fig-half}

$$\omega=\dfrac{V_{A}}{d+x}=\dfrac{V_{B}}{x}$$

$$\omega=\dfrac{V_{A}}{x}=\dfrac{V_{B}}{d-x}$$

<div class="pb911-ill" markdown="1">

<p class="pb911-ill-h">Illustration 17</p>

![Cylinder of radius R between plates moving with 2u (top, right) and u (bottom, left).](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-ill17.svg){: .pb911-fig-mid}

Assuming no slipping at any contacts. Find

(a) Position of instantaneous center of rotation

(b) Angular velocity of cylinder

(c) Linear velocity of center of cylinder

**Solution:**

(a)

$$\dfrac{v}{x}=\dfrac{2v}{2R-x}\implies x=\dfrac{2R}{3}$$

![Cylinder with instantaneous centre P below C and velocity rays through contacts.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-ill17-sol.svg){: .pb911-fig}

(b) $\omega=\dfrac{v}{x}=\dfrac{3v}{2R}$

(c) $V\_{\mathrm{center}}=\omega(PC)=\omega\left(R-\dfrac{2R}{3}\right)=\dfrac{\omega R}{3}$

</div>

<div class="pb911-ill" markdown="1">

<p class="pb911-ill-h">Illustration 18</p>

A rod is gently disturbed from a vertical position as shown. Find the angular speed of the rod and speed of the bottom end when the rod makes an angle $60^{\circ}$ with vertical.

![Vertical rod of mass m and length l standing on a hatched floor.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-ill18.svg){: .pb911-fig-mid}

</div>

</div>
<div class="pb911-col" markdown="1">

<div class="pb911-ill" markdown="1">

**Solution:**

![Rod at 60 degrees to the vertical; IAR at P, CM at C with distances l/4 and root-3 l/4.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-ill18-sol.svg){: .pb911-fig-mid}

Using conservation of energy

$$mg\dfrac{l}{4}=\Delta KE=\dfrac{1}{2}I_{P}\omega^{2}$$

$$I_{P}=\dfrac{ml^{2}}{12}+m\left(\dfrac{\sqrt{3}\,l}{4}\right)^{2}=\dfrac{13}{48}ml^{2}$$

$$\omega=\sqrt{\dfrac{24g}{13l}}$$

</div>

<p class="pb911-sec pb911-sec--sub">Kinetic Energy for Combined Rotational and Translatory Motion</p>

$$KE=\dfrac{1}{2}Mv_{cm}^{2}+\dfrac{1}{2}I_{cm}\omega^{2}$$

<div class="pb911-ill" markdown="1">

<p class="pb911-ill-h">Illustration 19</p>

A uniform sphere of mass $200\,\mathrm{g}$ rolls without slipping on a plane surface so that its centre moves at a speed of $2.00\,\mathrm{cm/s}$. Find its kinetic energy.

**Solution:** As the sphere rolls without slipping on the plane surface, its angular speed about the centre is $\omega=v\_{cm}/r$. The kinetic energy is

$$K=\dfrac{1}{2}I_{cm}\omega^{2}+\dfrac{1}{2}Mv_{cm}^{2}=\dfrac{1}{2}\cdot\dfrac{2}{5}Mr^{2}\omega^{2}+\dfrac{1}{2}Mv_{cm}^{2}$$

$$=\dfrac{1}{5}Mv_{cm}^{2}+\dfrac{1}{2}Mv_{cm}^{2}=\dfrac{7}{10}Mv_{cm}^{2}$$

$$=\dfrac{7}{10}(0.200\,\mathrm{kg})(0.02\,\mathrm{m/s})^{2}=5.6\times 10^{-5}\,\mathrm{J}.$$

</div>

<p class="pb911-sec pb911-sec--sub">Dynamics of combined rotational and translational motion</p>

Rotation of bodies about an axis in translation motion can be dealt with either as superposition of translation of mass center and centroidal rotation or assuming pure rotation about the instantaneous axis of rotation. In the figure is shown the free body diagram and kinetic diagram of a body in general plane motion.

![Free-body diagram of forces equal to kinetic diagram with Ma_C and I_C alpha.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-11-fbd.svg){: .pb911-fig-wide}

Translation of mass center $\displaystyle\sum_{i=0}^{n}\vec{F}_{i}=M\vec{a}_{C}$

Centroidal Rotation $\displaystyle\sum_{i=1}^{n}\vec{\tau}_{C}=I_{C}\vec{\alpha}$

This kind of situation can also be dealt with considering it rotation about $IAR$. It gives sometimes quick solutions, especially when $IAR$ is known and forces acting at the $IAR$ are not required to be found.

</div>
</div>

<footer class="pb911-foot">
  <div class="pb911-foot-rule"><span class="pb911-brand">Rotational Dynamics</span></div>
  <span class="pb911-num">9.11</span>
</footer>

</div>

<style>
  .pb911 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb911-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb911-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb911-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb911-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb911-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb911-col { min-width: 0; overflow: hidden; }
  .pb911-col::after { content: ""; display: table; clear: both; }
  .pb911-sec { font-weight: 800; font-size: 0.95rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb911-sec--sub { font-style: italic; }
  .pb911-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb911-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb911 img.pb911-fig, .pb911 .pb911-fig { float: right; clear: right; width: 42%; max-width: 148px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb911 img.pb911-fig-mid { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; }
  .pb911 img.pb911-fig-half { display: inline-block; width: 48%; max-width: 150px; height: auto; margin: 0.15rem 0.5%; vertical-align: top; }
  .pb911 img.pb911-fig-wide { display: block; width: min(100%, 320px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb911-foot { margin-top: 1rem; text-align: center; }
  .pb911-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb911-foot-rule::before, .pb911-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb911-foot .pb911-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb911-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb911 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb911 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
