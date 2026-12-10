---
layout: default
title: "Typed p. 100"
book_page: "100"
scan: 102
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Rocket propulsion — thrust, weight, and the speed formula"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=102 book_page="100" chapter="Centre of Mass · Variable mass" prev_scan=101 prev_label="99" next_scan=103 next_label="101" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Variable mass</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Rocket propulsion
{: .notebook-manuscript-heading}

Let $m_{0}$ be the mass of the rocket at time $t=0$, $m$ its mass at any time $t$, and $v$ its velocity at that moment. Initially, let us suppose that the velocity of the rocket is $u$.

![Left: at t = 0 the rocket has mass m0 and velocity u upward. Right: at time t the mass is m0 minus mu t, thrust Ft is upward, weight W is downward, and the exhaust velocity vr is downward.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p102-rocket.svg){: style="width:min(100%,640px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

Further, let $\mu$ be the mass of the gas ejected per unit time and $v_{r}$ the exhaust velocity of the gases with respect to the rocket. Usually $\mu$ and $v_{r}$ are kept constant throughout the journey of the rocket.

Now, let us write a few equations which can be used in the problems of rocket propulsion. At time $t=t$,

1. Thrust force on the rocket: $F_{t}=v_{r}\mu$ (upwards).

2. Weight of the rocket: $W=mg$ (downwards).

3. Net force on the rocket: $F_{\text{net}}=F_{t}-W$ (upwards),

$$F_{\text{net}}=v_{r}\mu-mg.$$

4. Net acceleration of the rocket:

$$a=\frac{F_{\text{net}}}{m}=\frac{v_{r}\mu}{m}-g.$$

Thus

$$v=u-gt+v_{r}\ln\frac{m_{0}}{m}. \qquad \text{(i)}$$

<div class="info-card" markdown="1">

**Where equation (i) comes from**

The mass at time $t$ is $m=m_{0}-\mu t$, so $\mathrm{d}m=-\mu\,\mathrm{d}t$. Upward positive,

$$m\frac{\mathrm{d}v}{\mathrm{d}t}=v_{r}\mu-mg,\qquad \frac{\mathrm{d}v}{\mathrm{d}t}=\frac{v_{r}\mu}{m}-g.$$

Then $\mu\,\mathrm{d}t/m=-\mathrm{d}m/m$, and

$$\int_{u}^{v}\mathrm{d}v=-g\int_{0}^{t}\mathrm{d}t+v_{r}\int_{m_{0}}^{m}\left(-\frac{\mathrm{d}m}{m}\right),$$

$$v-u=-gt+v_{r}\ln\frac{m_{0}}{m}.$$

The thrust points up because the exhaust velocity $v_{r}$ points down: the gas carries downward momentum away, so the rocket is pushed the other way.

</div>

### Note
{: .notebook-manuscript-heading}

1. $F_{t}=v_{r}\mu$ is upwards, as $v_{r}$ is downwards.

2. If gravity is ignored and the initial velocity of the rocket is $u=0$, equation (i) reduces to

$$v=v_{r}\ln\frac{m_{0}}{m}.$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">100</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
