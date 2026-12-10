---
layout: default
title: "Typed 9.13"
book_page: "9.13"
scan: 19
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 22 solution, rolling and sliding cases 1–4, Illustration 23"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=19 book_page="9.13" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb913">

<header class="pb913-head">
  <span class="pb913-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb913-logo">MODULUS</span>
    <span class="pb913-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb913-cols">
<div class="pb913-col" markdown="1">

<div class="pb913-ill" markdown="1">

**Solution:**

![Hollow sphere on rough ground with force F at the top, acceleration a, alpha and friction f.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-ill22-sol.png){: .pb913-fig-wide}

For linear motion

$$F+f=ma\qquad\qquad(i)$$

for angular motion

$$(F-f)\,R=\Bigl(\dfrac{2}{3}mR^{2}\Bigr)\alpha\qquad(ii)$$

for pure rolling $\quad a=R\alpha\qquad\qquad(iii)$

From equation $(i)$, $(ii)$ and $(iii)$

$$\dfrac{F+f}{F-f}=\dfrac{3}{2}$$

$$\Rightarrow\quad F=5f$$

$$F_{\max}=5f_{\max}$$

$$F_{\max}=5\mu mg=20\ \mathrm{N}$$

</div>

<span id="pb-rolling-sliding" style="scroll-margin-top:5rem"></span>

<p class="pb913-sec pb913-sec--sub">Rolling and Sliding</p>

**Case 1:** $\qquad V\_{cm}\gt\omega R$

![Rolling body with V_cm; contact point A moves forward, kinetic friction f_k backward, relative velocity V minus omega R.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-case1.png){: .pb913-fig-wide}

The friction will be kinetic in nature and its magnitude can be determined using $f\_{k}=\mu\_{k}N$. Direction will be opposite to $V\_{cm}$ (because pt. of contact $A$ is moving forward w.r.t. ground)

**Case 2:** $\qquad V\_{cm}\lt\omega R$

![Rolling body with omega R greater than V; point of contact A moves backward, kinetic friction f_k forward.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-case2.png){: .pb913-fig-wide}

The friction will be kinetic in nature and its magnitude can be determined using $f\_{K}=\mu\_{k}N$.

Direction will be same as $V\_{cm}$ (because pt of contact $A$ is moving backwards w.r.t. ground).

(This is how a car accelerate because of friction)

**Case 3:** $\qquad V\_{cm}=\omega r$

Known as perfect rolling

1. The friction will be static in nature. Its magnitude can be determined, it will very from $0$ to $\mu\_{s}N$.
2. Even its direction can not be predicted
3. The total work done by static friction is zero. Thus mechanical energy of the system will remain conserved.

</div>
<div class="pb913-col" markdown="1">

**Case 4:** When the rolling body is in contact with moving body.

![Wheel of radius 1 m turning at 2 rad per s with centre speed 2 m per s on a plank moving at 2 m per s.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-case4.png){: .pb913-fig-wide}

In this case the velocity of the lowest point of rolling body must be same as the velocity of surface.

<span id="pb-ill23" style="scroll-margin-top:5rem"></span>

<div class="pb913-ill" markdown="1">

<p class="pb913-ill-h">Illustration 23</p>

**A body of radius $R$ and mass $m$ is placed on horizontal rough surface with linear velocity $v\_{0}$, after some time it comes in the condition of pure rolling then determine:**

($i$) Time $t$ at which body starts pure rolling.

![Body with initial velocity v0 on rough ground, and the same body later with omega and V equal to omega R.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-ill23.png){: .pb913-fig-wide}

($ii$) Linear velocity of body at time $t$.

($iii$) Work done by frictional force in this time $t$.

**Solution:**

For translational motion $v=u+at$

Initial velocity $u=v\_{0}$

Let after time $t$ pure rolling starts and at this time $t$ final velocity $=v$ and acceleration $=a$

From $FBD$:

Normal Reaction $N=mg$

![Free-body diagram: normal reaction N up, weight mg down, friction f equals mu N.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-13-ill23-fbd.png){: .pb913-fig-mid}

Friction force $f=\mu N=\mu\,mg\Rightarrow ma=\mu\,mg\ [\because f=ma]$

Retardation $\quad a=\mu g$

$$v=v_{0}-at\ \text{(}-\text{ve sign for retardation)}$$

$$v=v_{0}-\mu gt\qquad\qquad(i)$$

For rotatory motion $\omega=\omega\_{0}+\alpha\,t$ (Initial angular velocity $\omega\_{0}=0$)

$$\Rightarrow\quad \omega=\alpha t\qquad\qquad(ii)$$

$$\because\quad \tau=I\alpha$$

$$\Rightarrow\ \alpha=\dfrac{\tau}{I}=\dfrac{fR}{mK^{2}}=\dfrac{\mu mgR}{mK^{2}}=\dfrac{\mu gR}{K^{2}}\qquad(iii)$$

From eq$^{\mathrm{n}}$. $(ii)$ and eq$^{\mathrm{n}}$. $(iii)$

$$\omega=\dfrac{\mu gR}{K^{2}}\,t\qquad\qquad(iv)$$

$\because$ For pure rolling $v=\omega R\ \Rightarrow\ \omega=\dfrac{v}{R}\qquad(v)$

From eq. $(iv)$ and $(v)$

$$\dfrac{v}{R}=\dfrac{\mu gR}{K^{2}}\,t$$

or

$$v=\dfrac{\mu gR^{2}t}{K^{2}}\qquad\qquad(vi)$$

</div>

</div>
</div>

<footer class="pb913-foot">
  <div class="pb913-foot-rule"><span class="pb913-brand">Rotational Dynamics</span></div>
  <span class="pb913-num">9.13</span>
</footer>

</div>

<style>
  .pb913 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb913-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb913-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb913-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb913-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb913-top, .pb913-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb913-col { min-width: 0; overflow: hidden; }
  .pb913-col::after { content: ""; display: table; clear: both; }
  .pb913-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; min-height: 0.9rem; }
  .pb913-bar::before, .pb913-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb913-bar::before { left: 0; }
  .pb913-bar::after { right: 0; }
  .pb913-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb913-sec { font-weight: 800; font-size: 0.92rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb913-sec--sub { font-style: italic; }
  .pb913-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb913-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb913-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb913-opts p { margin: 0; }
  .pb913 img.pb913-fig, .pb913 .pb913-fig { float: right; clear: right; width: 40%; max-width: 140px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb913 img.pb913-fig-mid { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb913 img.pb913-fig-wide { display: block; width: min(100%, 340px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb913 img.pb913-fig-half { display: inline-block; width: 48%; max-width: 160px; height: auto; margin: 0.15rem 0.5%; vertical-align: top; }
  .pb913-foot { margin-top: 1rem; text-align: center; }
  .pb913-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb913-foot-rule::before, .pb913-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb913-foot .pb913-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb913-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb913 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb913 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; overflow-x: auto; overflow-y: hidden; max-width: 100%; }
  .pb913 .pb913-case { font-weight: 700; }
</style>

{% include pcm_phyph3_typed_foot.html %}
