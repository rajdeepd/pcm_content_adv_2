---
layout: default
title: "Typed 9.16"
book_page: "9.16"
scan: 22
parent: Typed pages
grand_parent: Phase Book
description: "Angular momentum of a conical pendulum and rigid body, angular impulse, Illustrations 26–28"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=22 book_page="9.16" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb916">

<header class="pb916-head">
  <span class="pb916-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb916-logo">MODULUS</span>
    <span class="pb916-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb916-cols">
<div class="pb916-col" markdown="1">

<span id="pb-conical" style="scroll-margin-top:5rem"></span>

<p class="pb916-sec pb916-sec--sub">Angular Momentum of an Inverted Conical Pendulum</p>

Angular momentum about $O$, $\ \vec{r}=l\sin\theta\,\hat{i}+l\cos\theta\,\hat{k}$

$$\vec{u}=(l\sin\theta)\omega\hat{j}$$

$$\vec{L}=\vec{r}\times m\vec{v}=ml^{2}\sin^{2}\theta\,\omega\hat{k}-ml\omega^{2}\sin\theta\cos\theta\,\hat{j}$$

![Inverted conical pendulum with massless rod, particle, omega, and the vectors r and L at two positions about O.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-16-conical.png){: .pb916-fig-wide}

Angular momentum vector $\vec{L}$ is perpendicular to position vector $\vec{r}$ as well as momentum vector $\vec{p}$. The magnitude of $\vec{L}$ is constant but its direction is continuously varying. As the particle swings, $\vec{L}$ vector sweeps out a cone. The $z$-component of $\vec{L}$ is constant but the horizontal component travels around the circle with the particle.

<span id="pb-fixed-axis" style="scroll-margin-top:5rem"></span>

<p class="pb916-sec pb916-sec--sub">Angular Momentum of a Rigid Body Rotating about Fixed Axis</p>

$$\vec{L_{H}}=\overrightarrow{I_{H}\omega}$$

$L\_{H}=$ angular momentum of object about axis $H$.

$I\_{H}=$ Moment of Inertia of rigid , object about axis $H$.

$\omega=$ angular velocity of the object.

<div class="pb916-ill" markdown="1">

<p class="pb916-ill-h">Most Valuable Point</p>

$\circ$ If $\vec{L}$ stands for the total angular momentum, then eq. $\vec{L}=I\vec{\omega}$ applies only to bodies that have symmetry about the rotational axis.

If $\vec{L}$ stands for the vector component of angular momentum along the rotational axis (that is, for $\vec{L}\_{Z}$), then Eq. $\vec{L}=I\vec{\omega}$ holds for any rigid body, symmetrical

</div>

<span id="pb-ill26" style="scroll-margin-top:5rem"></span>

<div class="pb916-ill" markdown="1">

<p class="pb916-ill-h">Illustration 26</p>

**A uniform circular disc of mass $200$ g and radius $4.0$ cm is rotated about one of its diameter at an angular speed of $10$ rad/s. Find the angular momentum about the axis of rotation.**

**Solution:**

The moment of inertia of the circular disc about its diameter is $I=\dfrac{1}{4}Mr^{2}=\dfrac{1}{4}\,(0.200\ \mathrm{kg})(0.04\ \mathrm{m})^{2}$

$=8.0\times 10^{-5}\ \mathrm{kg\text{-}m}^{2}$.

the angular momentum about the axis of rotation is

$L=I\omega=(8.0\times 10^{-5}\ \mathrm{kg\text{-}m}^{2})\,(10\ \mathrm{rad/s})$

$=8.0\times 10^{-4}\ \mathrm{kg\text{-}m}^{2}\mathrm{/s}=8.0\times 10^{-4}\ \mathrm{J\text{-}s}$.

</div>

<p class="pb916-sec pb916-sec--sub">Angular Momentum of a Body with Combined Rotational And Translational Motion</p>

Angular momentum of a body with velocity of center of mass $\vec{v}\_{C.M.}$ and angular speed $\omega$

$$\vec{L}=\vec{L}_{\mathrm{translation}}+\vec{L}_{\mathrm{rotation}}=m\bigl(\vec{R}\times\vec{v}_{C.M.}\bigr)+I_{C.M.}\vec{\omega}$$

</div>
<div class="pb916-col" markdown="1">

<span id="pb-ill27" style="scroll-margin-top:5rem"></span>

<div class="pb916-ill" markdown="1">

<p class="pb916-ill-h">Illustration 27</p>

**A solid sphere rolls without slipping on a rough surface and the centre of mass has constant speed $v\_{0}$. If mass of the sphere is m and its radius is $R$, then find the angular momentum of the sphere about the point of contact.**

**Solution:**

$\because\ \vec{L}\_{P}=\vec{L}\_{cm}+\vec{r}\times\vec{p}\_{cm}=I\_{cm}\vec{\omega}+\vec{R}\times m\vec{v}\_{cm}$

![Sphere rolling on a rough surface with angular velocity omega and centre speed v0.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-16-ill27.png){: .pb916-fig-mid}

Since sphere is in pure rolling motion hence

$$\omega=v_{0}R\;\Rightarrow\; L_{p}=\Bigl(\dfrac{2}{5}MR^{2}\,\dfrac{v_{0}}{R}\Bigr)(-\hat{k})+Mv_{0}R(-\hat{k})$$

$$=\dfrac{7}{5}\,Mv_{0}R\;(-\hat{k})$$

</div>

<span id="pb-impulse" style="scroll-margin-top:5rem"></span>

<p class="pb916-sec pb916-sec--sub">Angular Impulse-Angular Momentum Theorem</p>

The angular impulse is defined as the product of the torque produced and the time interval of the action of the torque.

$$\vec{j}=\vec{\tau}\Delta t\qquad\qquad(1)$$

The equation (1) is valid only when the torque produced remains constant during the time interval of operation.

Again,

$$\vec{j}=I\vec{\alpha}\Delta t=I\dfrac{\Delta\vec{\omega}}{\Delta t}\times\Delta t=I\Delta\vec{\omega}$$

$$\Rightarrow\quad \vec{j}=I(\vec{\omega}_{f}-\vec{\omega}_{i})=I\vec{\omega}_{f}-I\vec{\omega}_{i}=\vec{L}_{f}-\vec{L}_{i}$$

But if the torque produced is not constant then the angular impulse is defined as

$$\vec{j}=\int_{t=t}^{t+\Delta t}\vec{\tau}\,dt=\int I\vec{\alpha}\,dt=I\int\Bigl(\dfrac{d\vec{\omega}}{dt}\Bigr)dt=I\int_{\omega_{i}}^{\omega_{f}}d\vec{\omega}$$

$$=I(\vec{\omega}_{f}-\vec{\omega}_{i})=I\vec{\omega}_{f}-I\vec{\omega}_{i}=\vec{L}_{f}-\vec{L}_{i}$$

($\Delta t=$ operating time interval of torque produced.)

*i.e.* the angular impulse of a rotating body is the change in angular momentum of the body.

<span id="pb-ill28" style="scroll-margin-top:5rem"></span>

<div class="pb916-ill" markdown="1">

<p class="pb916-ill-h">Illustration 28</p>

![Solid sphere on a smooth horizontal surface with impulse I applied at height h above the centre line; points A and B marked.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-16-ill28.png){: .pb916-fig}

**A uniform solid sphere is placed on a smooth horizontal surface. An impulse $I$ is given horizontally to the sphere at a height $h=4R/5$ above the centre line. m and $R$ are mass and radius of sphere respectively. Find angular velocity of sphere and linear velocity of centre of mass of the sphere after impulse.**

**Solution:**

![Sphere after the impulse: I applied at 4R/5 above the centre, with V and omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-16-ill28-sol.png){: .pb916-fig}

$V$ and $\omega$ are linear and angular velocity after giving impulse $I$. Applying impulse momentum equation $I=mV$

Applying angular momentum equation wrt centre

$$I\times\dfrac{4}{5}R=\dfrac{2}{5}MR^{2}\omega.\quad \omega=\dfrac{2I}{MR}$$

</div>

</div>
</div>

<footer class="pb916-foot">
  <div class="pb916-foot-rule"><span class="pb916-brand">Physics</span></div>
  <span class="pb916-num">9.16</span>
</footer>

</div>

<style>
  .pb916 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb916-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb916-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb916-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb916-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb916-top, .pb916-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb916-col { min-width: 0; overflow: hidden; }
  .pb916-col::after { content: ""; display: table; clear: both; }
  .pb916-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; min-height: 0.9rem; }
  .pb916-bar::before, .pb916-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb916-bar::before { left: 0; }
  .pb916-bar::after { right: 0; }
  .pb916-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb916-sec { font-weight: 800; font-size: 0.92rem; margin: 0.35rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb916-sec--sub { font-style: italic; }
  .pb916-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb916-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb916-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb916-opts p { margin: 0; }
  .pb916 img.pb916-fig, .pb916 .pb916-fig { float: right; clear: right; width: 40%; max-width: 140px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb916 img.pb916-fig-mid { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb916 img.pb916-fig-wide { display: block; width: min(100%, 340px); height: auto; margin: 0.25rem auto; clear: both; }
  .pb916 img.pb916-fig-half { display: inline-block; width: 48%; max-width: 160px; height: auto; margin: 0.15rem 0.5%; vertical-align: top; }
  .pb916-foot { margin-top: 1rem; text-align: center; }
  .pb916-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb916-foot-rule::before, .pb916-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb916-foot .pb916-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb916-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb916 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb916 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; overflow-x: auto; overflow-y: hidden; max-width: 100%; }
  .pb916 .pb916-case { font-weight: 700; }
</style>

{% include pcm_phyph3_typed_foot.html %}
