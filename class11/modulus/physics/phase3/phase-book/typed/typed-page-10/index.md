---
layout: default
title: "Typed 9.4"
book_page: "9.4"
scan: 10
parent: Typed pages
grand_parent: Phase Book
description: "Illustrations 4–6; perpendicular axis theorem; Intext Exercise 1, Q1–Q4"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=10 book_page="9.4" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb94">

<header class="pb94-head">
  <span class="pb94-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb94-logo">MODULUS</span>
    <span class="pb94-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb94-cols">
<div class="pb94-col" markdown="1">

<span id="pb-ill4" style="scroll-margin-top:5rem"></span>
<div class="pb94-ill" markdown="1">

<p class="pb94-ill-h">Illustration 4</p>

**If a circular disc of radius $\left(\dfrac{R}{2}\right)$ is removed from a complete disc having mass $m$ and radius $R$, then find the M.I. of the remaining system, about $z$-axis through (O).**

<img class="pb94-figs" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-4-ill4.png" alt="Disc of radius R with a circular cavity of radius R/2 removed; x and y axes through O and the z-axis out of the page.">

*Solution:*

Since mass is proportional to area, therefore, mass of cavity $= \left(\dfrac{m}{4}\right)$

Moment of inertia of the remaining disc

= (M.I. of complete disc) &minus; (M.I. of cavity) &nbsp;&nbsp;&nbsp;&nbsp; $\ldots(1)$

Using parallel-axes theorem moment of inertia of cavity about O is given by

<img class="pb94-figr" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-4-cavity.png" alt="Cavity of mass m/4 and radius R/2 with axis through its centre of mass and a parallel axis through O.">

$$\begin{aligned}
I_{cavity} &= \dfrac{1}{2}m^{\prime}r^{\prime 2} + m^{\prime}r^{\prime 2} = \dfrac{3}{2}m^{\prime}r^{\prime 2} \\
&= \dfrac{3}{2}\times\left(\dfrac{m}{4}\right)\left(\dfrac{R}{2}\right)^{2} \\
&= \dfrac{3mR^{2}}{32}
\end{aligned}$$

$\therefore$ M.I. of remaining disc

$$= \dfrac{1}{2}mR^{2} - \dfrac{3}{32}mR^{2} = \dfrac{13}{32}mR^{2}$$

</div>

<p class="pb94-sub">Perpendicular Axis Theorem</p>

By a *laminar* body we mean an object that can be treated as two-dimensional, such as a large figure cut from a thin sheet of plywood. Let the $z$-axis be perpendicular to a laminar body and run through any point $O$ in the plane of the body.

<img class="pb94-figc" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-4-perp.png" alt="Laminar body with axes x and y in its plane meeting at O, and the z-axis perpendicular to the plane.">

</div>
<div class="pb94-col" markdown="1">

Let the moment of inertia of the body about that axis be $I\_{z}$. Let the $x$ and $y$ be two mutually perpendicular axes lying in the plane of the body with the origin at the point $O$ as shown in figure. Let the moment of inertia about the $x$ and $y$ axes to be $I\_{x}$ and $I\_{y}$. The perpendicular axis theorem states that

$$I_{z} = I_{x} + I_{y}$$

<span id="pb-ill5" style="scroll-margin-top:5rem"></span>
<div class="pb94-ill" markdown="1">

<p class="pb94-ill-h">Illustration 5</p>

**Using perpendicular axes theorem, find the M.I. of a disc about an axis passing through its diameter.**

*Solution:*

According to perpendicular axis theorem, $I\_{Z} = I\_{X} + I\_{Y}$

We know that $I\_{X} = I\_{Y}$ due to the geometrical symmetry of the disc.

$$\Rightarrow\quad I_{Z} = I_{X} + I_{Y} \;\Rightarrow\; I_{X} = I_{Y} = \dfrac{I_{Z}}{2},$$

where $I\_{Z}$ = moment of inertia of the disc about $Z$ axis passing through its center and perpendicular to its plane $= \dfrac{1}{2}mr^{2}$

</div>

<span id="pb-ill6" style="scroll-margin-top:5rem"></span>
<div class="pb94-ill" markdown="1">

<p class="pb94-ill-h">Illustration 6</p>

<img class="pb94-figr" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-4-ill6.png" alt="Thin square plate with centre O and four in-plane axes numbered 1, 2, 3 and 4.">

**The moment of inertia of a thin square plate, fig., of uniform thickness about an axis passing through the centre $O$ and perpendicular to the plane of the plate. Let $I\_{1}$, $I\_{2}$, $I\_{3}$ and $I\_{4}$ are respectively the moments of inertia about axes 1, 2, 3 and 4 which are in the plane of the plate. Find the relation among them.**

*Solution:*

$A^{\prime}B^{\prime} \perp AB$ and $CD^{\prime} \perp CD$

From symmetry &nbsp; $I\_{AB} = I\_{A^{\prime}B^{\prime}}$ and $I\_{CD} = I\_{C^{\prime}D^{\prime}}$

<img class="pb94-figs" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-4-ill6-sol.png" alt="Square plate with diagonals AB-prime and CD-prime and axes AB and CD through O.">

From theorem of perpendicular axis,

$$\begin{aligned}
I_{ZZ} &= I_{AB} + I_{A^{\prime}B^{\prime}} = I_{CD} + I_{C^{\prime}D^{\prime}} \\
\Rightarrow\; 2I_{AB} &= 2I_{CD} \;\Rightarrow\; I_{AB} = I_{CD}
\end{aligned}$$

</div>

</div>
</div>

<div class="pb94-intext"><span>INTEXT EXERCISE: 1</span></div>

<div class="pb94-cols">
<div class="pb94-col" markdown="1">

**1.** An electric fan has blades of length 30 cm as measured from the axis of rotation. If the fan is rotating at 1200 rpm, the acceleration of a point on the tip of a blade is about

<div class="pb94-opts" markdown="1">

(a) 4740 m/sec$^{2}$

(b) 5055 m/sec$^{2}$

(c) 1600 m/sec$^{2}$

(d) 2370 m/sec$^{2}$

</div>

**2.** The moment of inertia of a circular ring of radius $R$ and mass $M$ about a tangent in its plane is

<div class="pb94-opts" markdown="1">

(a) $MR^{2}$

(b) $\dfrac{1}{2}MR^{2}$

(c) $\dfrac{3}{2}MR^{2}$

(d) $2MR^{2}$

</div>

</div>
<div class="pb94-col" markdown="1">

**3.** Three point masses, each of mass $m$, are placed at the corners of an equilateral triangle of side $l$. Then the moment of inertia of this system about an axis along one side of the triangle is

<div class="pb94-opts" markdown="1">

(a) $3ml^{2}$

(b) $ml^{2}$

(c) $\dfrac{3}{4}ml^{2}$

(d) $\dfrac{3}{2}ml^{2}$

</div>

**4.** A uniform solid sphere has a moment of inertia $I$ about an axis tangent to its surface. What is the moment of inertia of this sphere about an axis through its center?

<div class="pb94-opts" markdown="1">

(a) $\dfrac{1}{7}I$

(b) $\dfrac{2}{7}I$

(c) $\dfrac{2}{5}I$

(d) $\dfrac{3}{5}I$

</div>

</div>
</div>

<footer class="pb94-foot">
  <div class="pb94-foot-rule"><span class="pb94-brand">Physics</span></div>
  <span class="pb94-num">9.4</span>
</footer>

</div>

<style>
  .pb94 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb94-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb94-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb94-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb94-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb94-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb94-col { min-width: 0; }
  .pb94-col::after { content: ""; display: table; clear: both; }
  .pb94-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0.55rem 0 0.25rem; }
  .pb94-sub { font-weight: 700; font-style: italic; margin: 0.5rem 0 0.2rem; }
  .pb94-wide { margin: 0 0 0.5rem; }
  .pb94-wide img { display: block; width: 100%; height: auto; }
  .pb94 img.pb94-figr { float: right; clear: right; width: 40%; max-width: 150px; height: auto; margin: 0 0 0.2rem 0.4rem; }
  .pb94 img.pb94-figc { display: block; width: min(100%, 240px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb94 img.pb94-figs { display: block; width: min(100%, 170px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb94-ill { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0 0.45rem 0.35rem; overflow: hidden; }
  .pb94-ill::after { content: ""; display: table; clear: both; }
  .pb94-ill-h { background: #e6e6e6; margin: 0 -0.45rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb94-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.55rem; margin: 0 0 0.45rem; }
  .pb94-opts p { margin: 0; }
  .pb94-opts1 { margin: 0 0 0.45rem 0.3rem; }
  .pb94-opts1 p { margin: 0.05rem 0; }
  .pb94-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; }
  .pb94-bar::before, .pb94-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb94-bar::before { left: 0; }
  .pb94-bar::after { right: 0; }
  .pb94-intext { display: flex; align-items: center; margin: 0.5rem 0 0.55rem; }
  .pb94-intext::before, .pb94-intext::after { content: ""; flex: 1 1 0; border-top: 3px solid #333; }
  .pb94-intext span { background: #555; color: #fff; font-family: system-ui, sans-serif; font-style: italic; font-weight: 700; font-size: 0.82rem; letter-spacing: 0.03em; padding: 0.12rem 0.7rem; border-radius: 6px; margin: 0 0.1rem; }
  .pb94-foot { margin-top: 0.8rem; text-align: center; }
  .pb94-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb94-foot-rule::before, .pb94-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb94-foot .pb94-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb94-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb94 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb94 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  .pb94 mjx-container[jax="CHTML"] { max-width: 100%; }
  @media (max-width: 640px) { .pb94-cols, .pb94-opts { grid-template-columns: 1fr; } }
</style>

{% include pcm_phyph3_typed_foot.html %}
