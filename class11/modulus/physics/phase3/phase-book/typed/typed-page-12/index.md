---
layout: default
title: "Typed 9.6"
book_page: "9.6"
scan: 12
parent: Typed pages
grand_parent: Phase Book
description: "5. Equilibrium of rigid bodies; Illustrations 8–10; problems related to toppling"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=12 book_page="9.6" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb96">

<header class="pb96-head">
  <span class="pb96-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb96-logo">MODULUS</span>
    <span class="pb96-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb96-cols">
<div class="pb96-col" markdown="1">

<span id="pb-eq" style="scroll-margin-top:5rem"></span>
<p class="pb96-sec" style="font-size:1.05rem;letter-spacing:0.02em;">5. &nbsp; EQUILLIBRIUM OF RIGID BODIES</p>

If a rigid body is in rotational equilibrium under the action of several coplanar forces, the resultant torque of all the forces about any axis perpendicular to the plane containing the forces must be zero.

In the figure a body is shown under the action of several external coplanar forces $F\_{1}, F\_{2}, \ldots\ldots, F\_{i},$ and $F\_{n}$.

$$\Sigma\vec{\tau}_{P} = 0$$

<img class="pb96-figc" style="width:min(100%,150px);" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-bodyforces.png" alt="A body acted on by coplanar forces F1, F2, Fi and Fn.">

Here $P$ is a point in the plane of the forces about which we calculate torque of all the external forces acting on the body.

**Necessary conditions for equilibrium of an object:**

1\. &nbsp; The resultant external force must equal zero.

$$\Sigma\vec{F} = 0$$

2\. &nbsp; The resultant external torque about any axis must be zero: $\Sigma\vec{\tau} = 0$

<span id="pb-ill8" style="scroll-margin-top:5rem"></span>
<div class="pb96-ill" markdown="1">

<p class="pb96-ill-h">Illustration 8</p>

**A 10 kg uniform rod $OA$ is pivoted at $O$ on a vertical wall with the help of a cable $AB$. Find the tension in the cable and reaction force applied by the pivot.**

<img class="pb96-figc" style="width:min(100%,210px);" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-ill8.png" alt="Rod OA pivoted at O on a vertical wall, held by cable AB from the wall at B; the cable makes 30 degrees with the rod at A.">

*Solution:*

<img class="pb96-figc" style="width:min(100%,280px);" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-ill8-fbd.png" alt="Free-body diagram of the rod: reaction R at O, weight W at the centre, tension T at A along the cable; C marks the midpoint.">

The rod is in translational and rotational equilibrium under the action of three forces that are weight ($W$) of the rod, the tension ($T$) in the cable, and the reaction ($R$) of the pivot. These forces are shown in the free-body diagram of the rod. Translational equilibrium

$$\begin{aligned}
\Sigma F_{x} = 0 \;&\Rightarrow\; R_{x} = T_{x} = T\cos 30^{\circ} &&\ldots(1) \\
\Sigma F_{y} = 0 \;&\Rightarrow\; R_{y} + T\sin 30^{\circ} = W &&\ldots(2)
\end{aligned}$$

Rotational equilibrium: Let us apply the condition about $O$, because torque of the reaction $R$ will become zero.

$$\begin{aligned}
\Sigma\vec{\tau}_{0} = \vec{0} \;&\Rightarrow\; Wl/2 = (T\sin 30^{\circ})l \\
T = W &= 100\ \text{N}
\end{aligned}$$

Now from equations (1) and (2) we have $R = 100$ N

</div>

</div>
<div class="pb96-col" markdown="1">

<span id="pb-ill9" style="scroll-margin-top:5rem"></span>
<div class="pb96-ill" markdown="1">

<p class="pb96-ill-h">Illustration 9</p>

<img class="pb96-figr" style="width:48%;max-width:190px;" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-ill9.png" alt="Cylinder of radius R with centre C pulled by a horizontal force F against a step of height h.">

**A cylinder of radius $R$ and weight $W$ is to be raised against a step of height $h$ by applying a horizontal force at its center as shown in the figure. Find the required minimum magnitude of this force. Assume sufficient friction between the cylinder and the corner of the step to prevent slipping.**

*Solution:*

<img class="pb96-figr" style="width:50%;max-width:200px;" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-ill9-fbd.png" alt="Free-body diagram of the cylinder: weight W at C, horizontal pull F, reaction R at corner B; D is the foot of the perpendicular from B on the vertical through C. DC = R minus h and DB = square root of 2Rh minus h squared.">

The forces acting on the sphere are its weight $W$, the horizontal pull $F$, reaction $R$ from the corner and the normal reaction from the ground. The reaction from the corner includes the normal reaction and friction. We need not to worry about this force because its torque about the corner vanishes. The moment it starts rising the normal reaction from the ground also vanishes. The requirement that the force $F$ should be of minimum magnitude will cause the cylinder to rotate about $B$ at very small angular vacuity and with negligible angular acceleration. Therefore the cylinder can be assumed in the state of rotational equilibrium as well as translational equilibrium.

The weight $W$, the pull $F$ and the reaction $R$ from the corner are shown in the free body diagram of the cylinder.

**Rotational equilibrium:** The cylinder is in rotational equilibrium under the action of three coplanar forces therefore these forces must be concurrent.

Torques equation of all the forces about the corner $B$ to zero, we have

$$\Sigma\vec{\tau}_{B} = 0 \;\Rightarrow\; F(CD) = W(DB)$$

By solving above equation we have $F = W\dfrac{\sqrt{2Rh - h^{2}}}{R - h}$

</div>

<p class="pb96-sub">Problems related to Toppling</p>

For shown situation ($A$) and ($B$), more chances of toppling in ($A$). In case of toppling, normal reaction must pass through end points.

<img class="pb96-figc" style="width:min(100%,240px);" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-topple.png" alt="Two blocks on a floor pushed by a horizontal force F at the top: tall block A and wide block B.">

<span id="pb-ill10" style="scroll-margin-top:5rem"></span>
<div class="pb96-ill" markdown="1">

<p class="pb96-ill-h">Illustration 10</p>

<img class="pb96-figr" style="width:50%;max-width:180px;" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-6-ill10.png" alt="Block of mass M, width a and height b pushed by F at the top; below, the same block at the point of toppling about edge O with normal reaction N at the edge, weight mg at the centre a/2 from O, and F at height b.">

**Find the minimum value of F to topple about an edge.**

*Solution:*

In case of toppling

Taking torque about $O$

$$F(b) = Mg\left(\dfrac{a}{2}\right)$$

$$\Rightarrow F_{\min} = \dfrac{Mga}{2b}$$

</div>

</div>
</div>

<footer class="pb96-foot">
  <div class="pb96-foot-rule"><span class="pb96-brand">Physics</span></div>
  <span class="pb96-num">9.6</span>
</footer>

</div>

<style>
  .pb96 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb96-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb96-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb96-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb96-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb96-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb96-col { min-width: 0; }
  .pb96-col::after { content: ""; display: table; clear: both; }
  .pb96-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0.55rem 0 0.25rem; }
  .pb96-sub { font-weight: 700; font-style: italic; margin: 0.5rem 0 0.2rem; }
  .pb96-wide { margin: 0 0 0.5rem; }
  .pb96-wide img { display: block; width: 100%; height: auto; }
  .pb96 img.pb96-figr { float: right; clear: right; width: 40%; max-width: 150px; height: auto; margin: 0 0 0.2rem 0.4rem; }
  .pb96 img.pb96-figc { display: block; width: min(100%, 240px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb96 img.pb96-figs { display: block; width: min(100%, 170px); height: auto; margin: 0.3rem auto; clear: both; }
  .pb96-ill { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0 0.45rem 0.35rem; overflow: hidden; }
  .pb96-ill::after { content: ""; display: table; clear: both; }
  .pb96-ill-h { background: #e6e6e6; margin: 0 -0.45rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb96-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.55rem; margin: 0 0 0.45rem; }
  .pb96-opts p { margin: 0; }
  .pb96-opts1 { margin: 0 0 0.45rem 0.3rem; }
  .pb96-opts1 p { margin: 0.05rem 0; }
  .pb96-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; }
  .pb96-bar::before, .pb96-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb96-bar::before { left: 0; }
  .pb96-bar::after { right: 0; }
  .pb96-intext { display: flex; align-items: center; margin: 0.5rem 0 0.55rem; }
  .pb96-intext::before, .pb96-intext::after { content: ""; flex: 1 1 0; border-top: 3px solid #333; }
  .pb96-intext span { background: #555; color: #fff; font-family: system-ui, sans-serif; font-style: italic; font-weight: 700; font-size: 0.82rem; letter-spacing: 0.03em; padding: 0.12rem 0.7rem; border-radius: 6px; margin: 0 0.1rem; }
  .pb96-foot { margin-top: 0.8rem; text-align: center; }
  .pb96-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb96-foot-rule::before, .pb96-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb96-foot .pb96-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb96-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb96 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb96 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  .pb96 mjx-container[jax="CHTML"] { max-width: 100%; }
  @media (max-width: 640px) { .pb96-cols, .pb96-opts { grid-template-columns: 1fr; } }
</style>

{% include pcm_phyph3_typed_foot.html %}
