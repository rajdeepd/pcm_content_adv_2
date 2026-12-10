---
layout: default
title: "Typed 9.3"
book_page: "9.3"
scan: 9
parent: Typed pages
grand_parent: Phase Book
description: "Common shapes continued; radius of gyration; parallel axis theorem; Illustration 3"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=9 book_page="9.3" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb93">

<header class="pb93-head">
  <span class="pb93-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb93-logo">MODULUS</span>
    <span class="pb93-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<span id="pb-shapes-2" style="scroll-margin-top:5rem"></span>
<figure class="pb93-wide">
  <img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-3-shapes.png" alt="Moment of inertia catalogue continued: thin rod about an end, rectangular plate about an edge, solid sphere, hollow sphere, annular disc, thick hollow cylinder, and a rectangular plate about axes in its plane and perpendicular to it.">
</figure>

<div class="pb93-cols">
<div class="pb93-col" markdown="1">

<span id="pb-k" style="scroll-margin-top:5rem"></span>
<p class="pb93-sub">Radius of Gyration</p>

If the moment of inertia ($I$) of a body of mass m about an axis be written in the form: $I = mk^{2}$ then, the quantity $k$, so defined, has the dimension of length and is known as the radius of gyration of the body about the given axis. It represents the radial distance from the given axis of rotation where the entire mass of the body can be assumed to be concentrated so that its rotational inertia remains unchanged.

<p class="pb93-sec">3.1 &nbsp; Theorems on moment of inertia</p>

<span id="pb-parallel" style="scroll-margin-top:5rem"></span>
<p class="pb93-sub">The Parallel Axis Theorem</p>

Let the moment of inertia of an object through its center of mass be $I\_{cm}$. The moment of inertia of the object through any other axis parallel to the first is given by

$$I_{parallel} = I_{cm} + Mh^{2}$$

where $M$ is the total mass of the object and h is the perpendicular distance between the two parallel axes.

</div>
<div class="pb93-col" markdown="1">

<span id="pb-ill3" style="scroll-margin-top:5rem"></span>
<div class="pb93-ill" markdown="1">

<p class="pb93-ill-h">Illustration 3</p>

**Using the parallel axis theorem, find the M.I. of a sphere of mass $m$ about an axis that touches it. Given that $I\_{cm} = \dfrac{2}{5}mr^{2}$.**

<img class="pb93-figs" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-3-ill3.png" alt="Sphere of radius r with centre O and mass m, resting on a tangent line touching it at P.">

*Solution:*

$$\begin{aligned}
I_{p} &= I_{cm} + m(OP)^{2} \\
&= \dfrac{2}{5}mr^{2} + mr^{2} \\
&= \dfrac{7}{5}mr^{2}
\end{aligned}$$

</div>

</div>
</div>

<footer class="pb93-foot">
  <div class="pb93-foot-rule"><span class="pb93-brand">Rotational Dynamics</span></div>
  <span class="pb93-num">9.3</span>
</footer>

</div>

<style>
  .pb93 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb93-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb93-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb93-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb93-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb93-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb93-col { min-width: 0; }
  .pb93-col::after { content: ""; display: table; clear: both; }
  .pb93-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0.55rem 0 0.25rem; }
  .pb93-sub { font-weight: 700; font-style: italic; margin: 0.5rem 0 0.2rem; }
  .pb93-wide { margin: 0 0 0.5rem; }
  .pb93-wide img { display: block; width: 100%; height: auto; }
  .pb93 img.pb93-figr { float: right; clear: right; width: 40%; max-width: 150px; height: auto; margin: 0 0 0.2rem 0.4rem; }
  .pb93 img.pb93-figc { display: block; width: min(100%, 240px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb93 img.pb93-figs { display: block; width: min(100%, 170px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb93-ill { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0 0.45rem 0.35rem; overflow: hidden; }
  .pb93-ill::after { content: ""; display: table; clear: both; }
  .pb93-ill-h { background: #e6e6e6; margin: 0 -0.45rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb93-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.55rem; margin: 0 0 0.45rem; }
  .pb93-opts p { margin: 0; }
  .pb93-opts1 { margin: 0 0 0.45rem 0.3rem; }
  .pb93-opts1 p { margin: 0.05rem 0; }
  .pb93-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; }
  .pb93-bar::before, .pb93-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb93-bar::before { left: 0; }
  .pb93-bar::after { right: 0; }
  .pb93-intext { display: flex; align-items: center; margin: 0.5rem 0 0.55rem; }
  .pb93-intext::before, .pb93-intext::after { content: ""; flex: 1 1 0; border-top: 3px solid #333; }
  .pb93-intext span { background: #555; color: #fff; font-family: system-ui, sans-serif; font-style: italic; font-weight: 700; font-size: 0.82rem; letter-spacing: 0.03em; padding: 0.12rem 0.7rem; border-radius: 6px; margin: 0 0.1rem; }
  .pb93-foot { margin-top: 0.8rem; text-align: center; }
  .pb93-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb93-foot-rule::before, .pb93-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb93-foot .pb93-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb93-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb93 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb93 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  .pb93 mjx-container[jax="CHTML"] { max-width: 100%; }
  @media (max-width: 640px) { .pb93-cols, .pb93-opts { grid-template-columns: 1fr; } }
</style>

{% include pcm_phyph3_typed_foot.html %}
