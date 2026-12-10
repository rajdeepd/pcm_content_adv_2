---
layout: default
title: "Typed 9.12"
book_page: "9.12"
scan: 18
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 20, rolling motion on a horizontal surface, Illustrations 21–22"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=18 book_page="9.12" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb912">

<header class="pb912-head">
  <span class="pb912-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb912-logo">MODULUS</span>
    <span class="pb912-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb912-cols">
<div class="pb912-col" markdown="1">

<span id="pb-ill20" style="scroll-margin-top:5rem"></span>

<div class="pb912-ill" markdown="1">

<p class="pb912-ill-h">Illustration 20</p>

![Disc hanging from a thread fixed to the ceiling.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-ill20.png){: .pb912-fig}

**A thread is wrapped around a uniform disk of radius $r$ and mass $m$. One end of the thread is attached to a fixed support on the ceiling and the disk is held stationary in vertical plane below the fixed support as shown in the figure. When the disk is set free, it rolls down due to gravity. Find the acceleration of the center of the disk and tension in the thread.**

**Solution:**

![Disc with point P where the thread leaves it, alpha and a_C marked.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-ill20-pt.png){: .pb912-fig}

The point $P$, where the thread leaves the disk is always at instantaneous rest;

$$a_{C}=\alpha r\qquad\qquad(1)$$

Forces acting on the disk are tension $T$ applied by the thread at point $P$ and weight of the disk. These forces are shown in the adjacent figure. Applying Newton’s second law for translation of mass center, we have

![Free-body diagram with T and mg equal to effective force m a_C and effective torque I_C alpha.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-ill20-fbd.png){: .pb912-fig-wide}

and the effective force $ma\_{C}$ and effective torque $I\_{C}\alpha$

$$\sum \vec{F}_{i}=M\vec{a}_{C}\;\Rightarrow\; mg-T=ma_{C}\qquad(2)$$

Applying torque equation for centroidal rotation, we have

$$\sum \vec{\tau}_{C}=I_{C}\vec{\alpha}\;\Rightarrow\; Tr=I_{C}\alpha$$

Substituting $\tfrac{1}{2}mr^{2}$ for $I\_{C}$ and $\alpha$ form eq. (1), we have

$$T=\dfrac{1}{2}ma_{C}\qquad\qquad(3)$$

From eq. (2) and (3), we have

Acceleration of the mass center, $a\_{C}=\dfrac{2}{3}g$

Tension in the string, $T=\dfrac{1}{3}mg$

</div>
<span id="pb-ill21" style="scroll-margin-top:5rem"></span>

<div class="pb912-ill" markdown="1">

<p class="pb912-ill-h">Illustration 21</p>

![Horizontal rod AB hung from two vertical strings.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-ill21.png){: .pb912-fig-mid}

**A uniform rod $AB$ of mass $m$ and length $l$ is suspended in horizontal position with the help of two strings as shown in the figure. The string supporting the end $B$ is cut. Find acceleration of the center of mass and end $A$ immediately after the string is cut.**

**Solution:**

After the string is cut forces acting on the rod are tension in the string $A$ and weight of the rod. Both of these forces are in vertical direction so acceleration of the mass center $C$ must be vertically downwards.

The string is inextensible so the point $A$ can have acceleration only in horizontal direction. Let acceleration of the mass center $C$ is denoted by $a\_{C}$ downwards.

</div>

</div>
<div class="pb912-col" markdown="1">

![Rod AB with alpha, a_C and axes, and its free-body diagram equal to the effective force m a_C and torque I_C alpha.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-ill21-sol.png){: .pb912-fig-wide}

$A$ has no acc in vertical direction

$$a_{C}=\dfrac{1}{2}\alpha l\qquad\qquad(1)$$

Applying Newton’s second law for translation of mass center, we have

$$\sum \vec{F}_{i}=M\vec{a}_{C}\;\Rightarrow\; mg-T=ma_{C}\qquad(2)$$

Applying torque equation for centroidal rotation, we have

$$\sum \vec{\tau}_{C}=I_{C}\vec{\alpha}\;\Rightarrow\; T\Bigl(\dfrac{1}{2}l\Bigr)=I_{C}\alpha$$

Substituting $\tfrac{1}{12}ml^{2}$ for $I\_{C}$ and $\alpha$ form eq. (1), we have

$$T=\dfrac{1}{3}ma_{C}\qquad\qquad(3)$$

From eq. (2) and (3), we have

Acceleration of the mass center, $a\_{C}=\dfrac{3}{4}g$

<p class="pb912-sec pb912-sec--sub">Rolling Motion on a Horizontal Surface</p>

<span id="pb-roll-horizontal" style="scroll-margin-top:5rem"></span>

![Body of radius R on a horizontal surface with force F at height r above the centre, a_cm, alpha and friction f_s.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-12-roll.png){: .pb912-fig-mid}

$$\tau=I\alpha\qquad\qquad F\,r-f_{s}R=mk^{2}\alpha$$

$$F=ma_{cm}\qquad\qquad F+f_{s}=ma$$

$$a=R\alpha$$

Solving we get

$$f_{s}=F\left(\dfrac{Rr-k^{2}}{R^{2}+k^{2}}\right)$$

if

$$r=\dfrac{k^{2}}{R}\qquad f_{s}=0$$

$$r\gt\dfrac{k^{2}}{R}\qquad f_{s}\text{ is }+\text{ve forward}$$

$$r\lt\dfrac{k^{2}}{R}\qquad f_{s}\text{ is }-\text{ve backward}$$
<span id="pb-ill22" style="scroll-margin-top:5rem"></span>

<div class="pb912-ill" markdown="1">

<p class="pb912-ill-h">Illustration 22</p>

**A uniform hollow sphere of mass $m=1$ kg is placed on a rough horizontal surface for which the coefficient of static friction between the surfaces in contact is $\mu=2/5$. Find the maximum constant force which can be applied at the highest point in the horizontal direction so that the sphere can roll without slipping. (Take $g=10\ \mathrm{m/s}^{2}$)**

</div>

</div>
</div>

<footer class="pb912-foot">
  <div class="pb912-foot-rule"><span class="pb912-brand">Physics</span></div>
  <span class="pb912-num">9.12</span>
</footer>

</div>

<style>
  .pb912 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb912-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb912-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb912-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb912-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb912-top, .pb912-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb912-col { min-width: 0; overflow: hidden; }
  .pb912-col::after { content: ""; display: table; clear: both; }
  .pb912-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; min-height: 0.9rem; }
  .pb912-bar::before, .pb912-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb912-bar::before { left: 0; }
  .pb912-bar::after { right: 0; }
  .pb912-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb912-sec { font-weight: 800; font-size: 0.92rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb912-sec--sub { font-style: italic; }
  .pb912-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb912-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb912-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb912-opts p { margin: 0; }
  .pb912 img.pb912-fig, .pb912 .pb912-fig { float: right; clear: right; width: 40%; max-width: 140px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb912 img.pb912-fig-mid { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb912 img.pb912-fig-wide { display: block; width: min(100%, 340px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb912 img.pb912-fig-half { display: inline-block; width: 48%; max-width: 160px; height: auto; margin: 0.15rem 0.5%; vertical-align: top; }
  .pb912-foot { margin-top: 1rem; text-align: center; }
  .pb912-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb912-foot-rule::before, .pb912-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb912-foot .pb912-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb912-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb912 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb912 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; overflow-x: auto; overflow-y: hidden; max-width: 100%; }
  .pb912 .pb912-case { font-weight: 700; }
</style>

{% include pcm_phyph3_typed_foot.html %}
