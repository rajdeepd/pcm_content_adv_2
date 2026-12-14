---
layout: default
title: "Typed 10.23"
book_page: "10.23"
scan: 95
parent: Typed pages
grand_parent: Phase Book
description: "Gravitation Exercise-2, Q6–Q14 — Q11–Q14 solved; Q6–Q10 still TODO."
mathjax: true
nav_exclude: true
status: partial
---

{% include pcm_phyph3_typed_nav.html scan=95 book_page="10.23" chapter="Gravitation · Exercise-2" %}

<div class="booklet-page booklet-page--modulus">

<div class="booklet-spread">

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

**6.** *TODO — type from the scan.*

<p class="booklet-intext-rule">Gravitational Field</p>

**7.** *TODO — type from the scan.*

**8.** *TODO — type from the scan.*

**9.** *TODO — type from the scan.*

**10.** *TODO — type from the scan.*

</div>

</div>

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

**11.** Gravitational field at the centre of a semicircle formed by a thin wire $AB$ of mass $m$ and length $l$ as shown in the figure is:

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-23-fig11.png" alt="Semicircular wire AB of length l, centre O, x-axis along the diameter and y-axis upward" style="width:min(100%,280px);display:block;margin:0.35rem auto;">

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{Gm}{l^{2}}$ along $+x$ axis</li>
<li><strong>(b)</strong> $\dfrac{Gm}{\pi l^{2}}$ along $+y$ axis</li>
<li><strong>(c)</strong> $\dfrac{2\pi Gm}{l^{2}}$ along $+x$ axis</li>
<li><strong>(d)</strong> $\dfrac{2\pi Gm}{l^{2}}$ along $+y$ axis</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

The wire is a semicircle, so $l=\pi R$ and $R=l/\pi$. Linear density $\lambda=m/l$.

A test mass at $O$ is pulled toward each element. The $x$-components cancel. With $\theta$ measured from the $+x$ axis,

$$dE_y=\frac{G\lambda}{R}\sin\theta\,d\theta$$

$$E_y=\int_0^{\pi}\frac{G\lambda}{R}\sin\theta\,d\theta=\frac{2G\lambda}{R}=\frac{2Gm}{lR}=\frac{2\pi Gm}{l^{2}}$$

toward the wire, along $+y$.

**Answer: (d)**

</details>

**12.** Two concentric shells of uniform density of mass $M_1$ and $M_2$ are situated as shown in the figure. The forces experienced by a particle of mass $m$ when placed at positions $A$, $B$ and $C$ respectively are (given $OA=p$, $OB=q$ and $OC=r$).

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-23-fig12.png" alt="Concentric shells M1 inside M2. C is in the central cavity, B is at the inner shell, A is outside." style="width:min(100%,280px);display:block;margin:0.35rem auto;">

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> zero, $G\dfrac{M_1 m}{q^{2}}$ and $G\dfrac{(M_1+M_2)m}{p^{2}}$</li>
<li><strong>(b)</strong> $G\dfrac{(M_1+M_2)m}{p^{2}}$, $G\dfrac{(M_1+M_2)m}{q^{2}}$ and $G\dfrac{M_1 m}{r^{2}}$</li>
<li><strong>(c)</strong> $G\dfrac{M_1 m}{q^{2}}$, $G\dfrac{M_1 m}{q^{2}}$ and zero</li>
<li><strong>(d)</strong> $G\dfrac{(M_1+M_2)m}{p^{2}}$, $G\dfrac{M_1 m}{q^{2}}$ and zero</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

A spherical shell exerts no force in its cavity, and acts as a point mass at the centre for a particle outside it.

$A$ is outside both shells and $C$ is in the central cavity. The dot $B$ is drawn on the inner shell; the options match $B$ outside $M_1$ and inside $M_2$.

$$F_A=\frac{G(M_1+M_2)m}{p^{2}},\qquad F_B=\frac{GM_1 m}{q^{2}},\qquad F_C=0$$

**Answer: (d)**

</details>

**13.** A uniform ring of mass $M$ is lying at a distance $\sqrt{3}\,R$ from the centre of a uniform sphere of mass $m$ just below the sphere as shown in the figure where $R$ is the radius of the ring as well as that of the sphere. Then gravitational force exerted by the ring on the sphere is:

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-23-fig13.png" alt="Sphere of mass m and radius R above a ring of mass M and radius R. The centres are √3 R apart." style="width:min(100%,200px);display:block;margin:0.35rem auto;">

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{GMm}{8R^{2}}$</li>
<li><strong>(b)</strong> $\dfrac{GMm}{3R^{2}}$</li>
<li><strong>(c)</strong> $\sqrt{3}\,\dfrac{GMm}{R^{2}}$</li>
<li><strong>(d)</strong> $\sqrt{3}\,\dfrac{GMm}{8R^{2}}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

Every point of the ring is at distance $\sqrt{(\sqrt{3}R)^{2}+R^{2}}=2R$ from the centre of the sphere, so the whole ring is outside the sphere. The sphere pulls like a point mass $m$, and the force equals $m$ times the ring's field at the sphere's centre.

On the axis of a ring, at distance $x=\sqrt{3}\,R$,

$$E=\frac{GMx}{(R^{2}+x^{2})^{3/2}}=\frac{GM(\sqrt{3}\,R)}{(4R^{2})^{3/2}}=\frac{\sqrt{3}\,GM}{8R^{2}}$$

$$F=\frac{\sqrt{3}\,GMm}{8R^{2}}$$

**Answer: (d)**

</details>

<p class="booklet-intext-rule">Variation of g</p>

**14.** Let $\omega$ be the angular velocity of the earth's rotation about its axis. Assume that the acceleration due to gravity on the earth's surface has the value $g$ at the poles. An object weighed by a spring balance gives the same reading at the equator as at a height $h$ above the poles ($h \ll R$). The value of $h$ is

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> $\dfrac{Rg}{\omega}$</li>
<li><strong>(b)</strong> $\dfrac{\omega^2R^2}{2g}$</li>
<li><strong>(c)</strong> $\dfrac{\omega^2R^2}{g}$</li>
<li><strong>(d)</strong> $\dfrac{2\omega^2R^2}{g}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

At the equator the centrifugal acceleration $\omega^2R$ acts outward, against gravity:

$$g_{\mathrm{eq}}=g-\omega^2R$$

On the axis above a pole there is no centrifugal term. For $h\ll R$, using $(1+x)^{-2}\approx 1-2x$:

$$g_h=\frac{GM}{(R+h)^2}\approx g\left(1-\frac{2h}{R}\right)$$

Equal readings mean $g_{\mathrm{eq}}=g_h$:

$$\omega^2R=\frac{2gh}{R}\;\Rightarrow\;h=\frac{\omega^2R^2}{2g}$$

**Answer: (b)**

</details>

</div>

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">10.23</span>
</footer>

</div>

{% include pcm_phyph3_typed_foot.html %}
