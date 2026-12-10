---
layout: default
title: "Typed 9.14"
book_page: "9.14"
scan: 20
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 23 solution, rolling on an inclined plane, Intext Exercise 4: Q31–Q32"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=20 book_page="9.14" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb914">

<header class="pb914-head">
  <span class="pb914-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb914-logo">MODULUS</span>
    <span class="pb914-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb914-cols">
<div class="pb914-col" markdown="1">

<div class="pb914-ill" markdown="1">

substitute $v$ from eqn. $(vi)$ into eqn.$(i)$

$$\dfrac{\mu gR^{2}t}{K^{2}}=v_{0}-\mu gt$$

$$\Rightarrow\quad t=\dfrac{v_{0}}{\mu g\left[1+\dfrac{R^{2}}{K^{2}}\right]}$$

Putting the value of $t$ in equation $(i)$

$$v=v_{0}-\mu g\,\dfrac{v_{0}}{\mu g\left[1+\dfrac{R^{2}}{K^{2}}\right]}$$

$$=v_{0}-\dfrac{v_{0}}{1+\dfrac{R^{2}}{K^{2}}}=\dfrac{v_{0}}{1+\dfrac{K^{2}}{R^{2}}}$$

Work done in sliding by frictional force $=$ Initial kinetic energy $-$ Final kinetic energy

Work done by friction

$$W_{f}=\dfrac{1}{2}Mv_{0}^{2}-\dfrac{1}{2}Mv^{2}\Bigl(1+\dfrac{K^{2}}{R^{2}}\Bigr)$$

$$=\dfrac{1}{2}Mv_{0}^{2}-\dfrac{1}{2}\,\dfrac{Mv_{0}^{2}}{\Bigl(1+\dfrac{K^{2}}{R^{2}}\Bigr)}=\dfrac{Mv_{0}^{2}}{2\Bigl(1+\dfrac{R^{2}}{K^{2}}\Bigr)}$$

</div>

<span id="pb-incline" style="scroll-margin-top:5rem"></span>

<p class="pb914-sec pb914-sec--sub">Rolling Motion on an Inclined Plane</p>

Radius of cylinder $=R$, find out the acceleration of the object and minimum friction coefficient to provide pure rolling.

![Cylinder of radius R on an incline of angle theta with f up the slope, mg sin theta, mg cos theta and a = alpha R.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-14-incline.png){: .pb914-fig-wide}

$$Mg\sin\theta-f=Ma$$

$$fR=I\alpha$$

Solving the equations, we get

$$a=\dfrac{g\sin\theta}{\left[\dfrac{R^{2}+K^{2}}{R^{2}}\right]}$$

$$f_{s}=\dfrac{(mg\sin\theta)(K^{2}/R^{2})}{(1+K^{2}/R^{2})}$$

rolling is possible of required friction f is less or equal to limiting static friction

</div>
<div class="pb914-col" markdown="1">

$$f\le\mu N$$

$$\mu\ge\dfrac{\tan\theta}{\left[1+\dfrac{R^{2}}{K^{2}}\right]}$$

Kinetic energy in the initial position.

$$K_{1}=0$$

Kinetic energy in the final position.

$$K_{2}=\dfrac{1}{2}mv_{C}^{2}+\dfrac{1}{2}I_{C}\omega^{2}$$

$\Rightarrow$ Substituting for $I\_{C}=mk^{2}$ and $v\_{C}=\omega R$ form eq. (1), we have

$$K_{2}=\dfrac{1}{2}m(R^{2}+k^{2})\omega^{2}\qquad\qquad(3)$$

The forces acting on the body are its weight $mg$, the normal reaction $N$ from the slope and the force of static friction $f\_{s}$. These forces and displacement are shown in the adjacent figure. The normal reaction and the force of static friction do no work in rolling, it is the weight, which does work. $W\_{1\to 2}=mgx\sin\theta$

![Body rolling a distance x down an incline of angle theta, with mg sin theta, mg cos theta, normal reaction N and static friction f_s.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-14-energy.png){: .pb914-fig-wide}

Using work energy theorem,

$$W_{1\to 2}=K_{2}-K_{1}$$

We get,

$$\omega=\sqrt{\dfrac{2gx\sin\theta}{k^{2}+R^{2}}}$$

$$v_{C}=\sqrt{\dfrac{2gx\sin\theta}{k^{2}/R^{2}+1}}$$

Using $v=u+at$ for c.m., we get $v\_{\mathrm{C.M.}}=0+(a\_{\mathrm{C.M.}})t$

$$t=\dfrac{v_{\mathrm{C.M.}}}{a_{\mathrm{C.M.}}}$$

$$=\sqrt{\dfrac{2gx\sin\theta}{1+(K^{2}/R^{2})}}\times\dfrac{(1+K^{2}/R^{2})}{g\sin\theta}$$

$$\Rightarrow\quad t=\sqrt{\dfrac{2x(1+K^{2}/R^{2})}{g\sin\theta}}$$

</div>
</div>

<div class="pb914-bar" aria-hidden="true"><span class="pb914-bar-label">INTEXT EXERCISE: 4</span></div>

<div class="pb914-cols">
<div class="pb914-col" markdown="1">

<span id="pb-q31" style="scroll-margin-top:5rem"></span>

**31.** ![Ball rolling on a smooth horizontal surface with omega_0 and v_0.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-14-q31.png){: .pb914-fig} A ball (solid sphere) of mass $m$ is rolling on a smooth horizontal surface as shown in the figure. At an instant the magnitude of the velocity of the centre of mass is $v\_{0}$ and its angular velocity is $\omega\_{0}=\dfrac{v\_{0}}{2R}$, where $R$ is the radius of the ball. The total kinetic energy of the rolling ball at this instant is

<div class="pb914-opts" markdown="1">

(a) $\dfrac{7}{5}mR^{2}\omega\_{0}^{2}$

(b) $\dfrac{11}{5}mR^{2}\omega\_{0}^{2}$

(c) $\dfrac{11}{5}mv\_{0}^{2}$

(d) $\dfrac{7}{20}mv\_{0}^{2}$

</div>

</div>
<div class="pb914-col" markdown="1">

<span id="pb-q32" style="scroll-margin-top:5rem"></span>

**32.** A disc of mass $m$ and radius $R$ rolls on a plank as shown in the figure. The magnitude of velocity of the centre of mass of the disc is $v\_{0}$ and the angular velocity of the disc is $\omega$. If the plank moves with a velocity $u\_{0}$ and there is no slipping, then

![Disc rolling on a plank with omega, v_0 at the centre and plank velocity u_0.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-14-q32.png){: .pb914-fig-mid}

<div class="pb914-opts" markdown="1">

(a) $u\_{0}=v\_{0}-R\omega$

(b) $u\_{0}=v\_{0}+R\omega$

(c) $u\_{0}=R\omega-v\_{0}$

(d) $u\_{0}=-v\_{0}-R\omega$

</div>

</div>
</div>

<footer class="pb914-foot">
  <div class="pb914-foot-rule"><span class="pb914-brand">Physics</span></div>
  <span class="pb914-num">9.14</span>
</footer>

</div>

<style>
  .pb914 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb914-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb914-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb914-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb914-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb914-top, .pb914-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb914-col { min-width: 0; overflow: hidden; }
  .pb914-col::after { content: ""; display: table; clear: both; }
  .pb914-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; min-height: 0.9rem; }
  .pb914-bar::before, .pb914-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb914-bar::before { left: 0; }
  .pb914-bar::after { right: 0; }
  .pb914-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb914-sec { font-weight: 800; font-size: 0.92rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb914-sec--sub { font-style: italic; }
  .pb914-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb914-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb914-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb914-opts p { margin: 0; }
  .pb914 img.pb914-fig, .pb914 .pb914-fig { float: right; clear: right; width: 40%; max-width: 140px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb914 img.pb914-fig-mid { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb914 img.pb914-fig-wide { display: block; width: min(100%, 340px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb914 img.pb914-fig-half { display: inline-block; width: 48%; max-width: 160px; height: auto; margin: 0.15rem 0.5%; vertical-align: top; }
  .pb914-foot { margin-top: 1rem; text-align: center; }
  .pb914-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb914-foot-rule::before, .pb914-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb914-foot .pb914-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb914-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb914 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb914 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; overflow-x: auto; overflow-y: hidden; max-width: 100%; }
  .pb914 .pb914-case { font-weight: 700; }
</style>

{% include pcm_phyph3_typed_foot.html %}
