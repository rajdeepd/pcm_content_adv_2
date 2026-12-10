---
layout: default
title: "Typed 9.17"
book_page: "9.17"
scan: 23
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 29; 8.1 conservation of angular momentum; torque and angular momentum; Illustration 30"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=23 book_page="9.17" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb917">

<header class="pb917-head">
  <span class="pb917-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb917-logo">MODULUS</span>
    <span class="pb917-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb917-cols">
<div class="pb917-col" markdown="1">

<div class="pb917-ill" markdown="1">

<p class="pb917-ill-h">Illustration 29</p>

![Vertical rod AB of mass m1 and length l with the linear impulse J applied at the lower end B.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-17-ill29.png){: .pb917-fig-q}

A linear impulse $J$ is applied the end $B$ of rod. Find the speed of a point $P$ at a distance $\dfrac{l}{6}$ from center towards $A$ after time $t=\dfrac{\pi ml}{12J}$.

**Solution:**

At time $t$ linear impulse-momentum theorem

$$J=mv_{cm}-0\ \Rightarrow\ v_{cm}=\dfrac{J}{m}$$

angular impulse – angular momentum theorem

![Rod moving with centre-of-mass velocity V_cm and rotating with angular velocity omega.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-17-ill29-sol1.png){: .pb917-fig}

$$J\dfrac{l}{2}=\dfrac{ml^{2}}{12}\omega\ \Rightarrow\ \omega=\dfrac{6J}{ml}$$

After time $t$ the rod will rotate by an angle $=\omega t=\pi/2$

![Horizontal rod after a quarter turn; point P at l/6 from the centre has velocity omega l/6 downward in addition to V_cm.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-17-ill29-sol2.png){: .pb917-fig-mid}

Resultant speed of point $P=\sqrt{v\_{cm}^{2}+\left(\dfrac{\omega l}{6}\right)^{2}}$

$$=\sqrt{\left(\dfrac{J}{m}\right)^{2}+\left(\dfrac{J}{m}\right)^{2}}$$

$$=\dfrac{J}{m}\sqrt{2}$$

</div>

<p class="pb917-sec">8.1 Conservation of angular momentum</p>

<p class="pb917-sec pb917-sec--sub">Relation between Torque And Angular Momentum</p>

$$\vec{L}=\vec{r}\times\vec{p}$$

$$\dfrac{d\vec{L}}{dt}=\dfrac{d}{dt}(\vec{r}\times\vec{p})\qquad\ldots(1)$$

Applying the product rule for differentiation.

$$\Rightarrow\ \dfrac{d}{dt}(\vec{r}\times\vec{p})=\dfrac{d\vec{r}}{dt}\times\vec{p}+\vec{r}\times\dfrac{d\vec{p}}{dt}$$

Now, the velocity of the particle is $\vec{v}=d\vec{r}/dt$ and $\vec{p}=m\vec{v}$

Then $\dfrac{d\vec{r}}{dt}\times\vec{p}=\vec{v}\times m\vec{v}=0,$

(Since the vector product of two parallel vectors vanishes). Further, since $d\vec{p}/dt=\vec{F}$,

$$\Rightarrow\ \vec{r}\times\dfrac{d\vec{p}}{dt}=\vec{r}\times\vec{F}=\vec{\tau}$$

Hence

$$\dfrac{d}{dt}(\vec{r}\times\vec{p})=\vec{\tau}\qquad\ldots(2)$$

From (1) and (2) $\dfrac{d\vec{L}}{dt}=\vec{\tau}$

Thus, the time rate of change of the angular momentum of a particle is equal to the torque acting on it. This is the rotational analogue of the equations $\vec{F}=d\vec{p}/dt$, which expresses Newton's second law for the translational motion of a single particle.

</div>
<div class="pb917-col" markdown="1">

<p class="pb917-sec pb917-sec--sub">Law of Conservation of Angular Momentum</p>

**Statement: If there is no net external torque acting on a system, the angular momentum of the system remains constant both in magnitude and direction.**

**Examples:**

<p class="pb917-li" markdown="1">1.&nbsp; Suppose a man sits on table on a turn table with dumb-bells in his stretched hands. The turn table is set into rotation at a constant angular velocity $\omega$. If the man now starts to bring his hands closer to his body we will observe that the angular velocity increases gradually. The angular velocity becomes maximum when the man folds his hands. This can be explained using the principle of conservation of angular momentum. According to this principle, if there is no resultant external torque, $L$ = constant *i.e.*, $I\omega$ = constant. Angular velocity is inversely proportional to the moment of inertia. As the man brings his hands closer to his body $I$ decreases. So, $\omega$ increases.</p>

![A man seated on a rotating stool with dumb-bells: arms stretched with angular velocity omega_i and moment of inertia I_i, then arms folded with omega_f and I_f. The angular momentum L points up along the rotation axis in both cases.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-17-turntable.png){: .pb917-fig-turn}

<p class="pb917-cap">Torque and Angular Momentum</p>

<p class="pb917-li" markdown="1">2.&nbsp; A ballet dancer decreases or increases his angular speed of rotation by stretching the hands or bringing the hands closer to the</p>

<p class="pb917-li" markdown="1">3.&nbsp; If the polar ice cap melts and moves towards equator then the duration of the day increases.</p>

<div class="pb917-ill" markdown="1">

<p class="pb917-ill-h">Illustration 30</p>

**A disc of mass $M$ and radius $r$ is rotating about its axis with angular velocity $\omega$. Now if a mass $m$ falls vertically on its rim and sticks to it. Then find final angular velocity of the combined system.**

**Solution:**

![Left: disc of mass M rotating with omega about axis xx' with a mass falling vertically towards the rim. Right: the disc with mass m stuck on the rim.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-17-ill30.png){: .pb917-fig-wide}

Applying angular momentum conservation

$$I_{1}\omega_{1}=I_{2}\omega_{2}$$

$$M\dfrac{R^{2}}{2}\omega=\left(\dfrac{MR^{2}}{2}+mR^{2}\right)\omega'$$

$$\omega'=\left(\dfrac{M}{M+2m}\right)\omega$$

<p class="pb917-note">Note: the scan prints the rim mass as $MR^{2}$ and omits the factor $\omega$ in the last line; typed here in the corrected form.</p>

</div>

</div>
</div>

<footer class="pb917-foot">
  <div class="pb917-foot-rule"><span class="pb917-brand">Rotational Dynamics</span></div>
  <span class="pb917-num">9.17</span>
</footer>

</div>

<style>
  .pb917 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb917-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb917-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb917-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb917-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb917-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb917-col { min-width: 0; overflow: hidden; }
  .pb917-col::after { content: ""; display: table; clear: both; }
  .pb917-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0.45rem 0 0.25rem; letter-spacing: 0.01em; }
  .pb917-sec--sub { font-size: 0.95rem; }
  .pb917-ill { border: 1px solid #222; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb917-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb917 img.pb917-fig-q { float: right; clear: right; width: 22%; max-width: 70px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb917 img.pb917-fig { float: right; clear: right; width: 36%; max-width: 120px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb917 img.pb917-fig-mid { display: block; width: min(100%, 210px); height: auto; margin: 0.2rem auto; clear: both; }
  .pb917 img.pb917-fig-turn { display: block; width: min(100%, 260px); height: auto; margin: 0.3rem auto 0; }
  .pb917 img.pb917-fig-wide { display: block; width: min(100%, 300px); height: auto; margin: 0.2rem auto; }
  .pb917-cap { text-align: center; font-weight: 700; margin: 0.1rem 0 0.35rem; }
  .pb917-li { text-align: justify; padding-left: 1.3rem; text-indent: -1.3rem; }
  .pb917-note { font-size: 0.8rem !important; font-style: italic; color: #475569; }
  .pb917-foot { margin-top: 1rem; text-align: center; }
  .pb917-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb917-foot-rule::before, .pb917-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb917-foot .pb917-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb917-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb917 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb917 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
