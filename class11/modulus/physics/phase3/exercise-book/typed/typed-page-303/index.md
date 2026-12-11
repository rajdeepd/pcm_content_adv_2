---
layout: default
title: "Typed p. 301"
book_page: "301"
scan: 303
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation theory — g′ versus r inside and outside the Earth; effect of the Earth's rotation, g′ = g − Rω² cos² φ"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=303 book_page="301" chapter="Gravitation · Day 4" prev_scan=302 prev_label="300" next_scan=304 next_label="302" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 4</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Note:** We can see from this equation that $g'=0$ at $h=R$, i.e., the acceleration due to gravity is zero at the centre of the earth. Thus, the variation in the value of $g$ with $r$ (the distance from the centre of the earth) is as follows.

For $r\le R$,

$$g'=g\left(1-\frac{h}{R}\right)=\frac{gr}{R}$$

as $R-h=r$, or $g'\propto r$.

For $r>R$,

$$g'=\frac{g}{\left(1+\dfrac{h}{R}\right)^{2}}=\frac{gR^{2}}{r^{2}}$$

or $g'\propto\dfrac{1}{r^{2}}$.

![Graph of g-prime against r. g-prime rises linearly from zero at the centre to a maximum at r equal to R, marked by a dotted vertical line, and then falls off as one over r squared for r greater than R.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p303-g-vs-r.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

### 3. Rotation of the Earth
{: .notebook-manuscript-heading}

Let us consider a particle $P$ at rest on the surface of the earth, at latitude $\phi$. Then the pseudo force acting on the particle is $mr\omega^{2}$ in the outward direction. The true acceleration $g$ acts towards the centre $O$ of the earth. Thus, the effective acceleration $g'$ is the resultant of $g$ and $r\omega^{2}$, or

![The earth with centre O, y-axis along the rotation axis and x-axis in the equatorial plane. Point P on the surface is joined to O by a radius R making latitude angle phi with the x-axis. P is at distance r from the y-axis, and the centrifugal acceleration r omega squared acts horizontally outward at P.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p303-rotation.svg){: style="width:min(100%,360px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

$$g'=\sqrt{g^{2}+(r\omega^{2})^{2}+2g(r\omega^{2})\cos(180^\circ-\phi)}\quad\text{(i)}$$

or

$$g'=\sqrt{g^{2}+r^{2}\omega^{4}-2gr\omega^{2}\cos\phi}$$

Here, the term $r^{2}\omega^{4}$ comes out to be too small, as $\omega=\dfrac{2\pi}{T}=\dfrac{2\pi}{24\times3600}\ \mathrm{rad/s}$ is small. Hence, this term can be ignored. Also $r=R\cos\phi$. Therefore, Eq. (i) can be written as

$$g'=\left(g^{2}-2gR\omega^{2}\cos^{2}\phi\right)^{1/2}$$

$$=g\left(1-\frac{2R\omega^{2}\cos^{2}\phi}{g}\right)^{1/2}$$

$$\approx g\left(1-\frac{R\omega^{2}\cos^{2}\phi}{g}\right)$$

Thus,

$$\boxed{g'=g-R\omega^{2}\cos^{2}\phi}$$

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">301</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
