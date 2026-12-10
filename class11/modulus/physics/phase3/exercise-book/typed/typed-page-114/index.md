---
layout: default
title: "Typed p. 112"
book_page: "112"
scan: 114
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 1 Mains — a rod, and two discs with a given ω(t) or α(ω)"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=114 book_page="112" chapter="Rotational Mechanics · Day 1 · Mains" prev_scan=113 prev_label="111" next_scan=115 next_label="113" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics · Day 1 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Day 1 (Mains)
{: .notebook-manuscript-heading}

**Q1.** The velocities at the ends of a rod of length $\ell$ are $\vec{v}$ and $\vec{v}'$, making angles $30^{\circ}$ and $60^{\circ}$ with the rod. Find (a) the relation between $v$ and $v'$, (b) the angular velocity of the rod.

![Rod AB of length ell. At A the velocity v is vertical and makes 30 degrees with the rod. At B the velocity v-prime is horizontal and makes 60 degrees with the rod.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p114-rod.svg){: style="width:min(100%,420px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $v'=\sqrt{3}\,v$. (b) $\omega=2v/\ell$.</p>

The rod is rigid, so the components of velocity along the rod are equal. On the figure $v$ is vertical and $v'$ is horizontal, which puts the rod at $60^{\circ}$ to the horizontal:

$$v\cos 30^{\circ}=v'\cos 60^{\circ},\qquad v\frac{\sqrt{3}}{2}=v'\frac{1}{2},\qquad v'=\sqrt{3}\,v.$$

The components perpendicular to the rod add. They are the relative speed of the two ends:

$$\omega\ell=v\sin 30^{\circ}+v'\sin 60^{\circ}=\frac{v}{2}+\sqrt{3}\,v\cdot\frac{\sqrt{3}}{2}=2v.$$

</div>
</details>

**Q2.** A disc rotates so that its angular velocity varies with time as $\omega=2t-3t^{2}$. Find the total angular displacement of any point on the disc relative to its centre when the disc stops momentarily.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{4}{27}\,\mathrm{rad}$.</p>

$\omega=0$ when $t(2-3t)=0$, so the later stop is at $t=2/3\,\mathrm{s}$. From rest at $t=0$,

$$\theta=\int_{0}^{2/3}(2t-3t^{2})\,\mathrm{d}t=\left[t^{2}-t^{3}\right]_{0}^{2/3}=\frac{4}{9}-\frac{8}{27}=\frac{4}{27}\,\mathrm{rad}.$$

</div>
</details>

**Q3.** A disc rotates so that the angular acceleration $\alpha$ varies with the angular velocity $\omega$ as $\alpha=-K\sqrt{\omega}$, where $K$ is a positive constant. Find the total time of motion of the disc. The initial angular velocity is $\omega\_{0}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\dfrac{2\sqrt{\omega\_{0}}}{K}$.</p>

$$\frac{\mathrm{d}\omega}{\mathrm{d}t}=-K\omega^{1/2},\qquad \mathrm{d}t=-\frac{\mathrm{d}\omega}{K\omega^{1/2}}.$$

The disc stops when $\omega=0$:

$$t=\int_{\omega_{0}}^{0}-\frac{\mathrm{d}\omega}{K\omega^{1/2}}=\frac{2}{K}\left[\omega^{1/2}\right]_{0}^{\omega_{0}}=\frac{2\sqrt{\omega_{0}}}{K}.$$

</div>
</details>

**Q4.** In the question above, find (i) the total angular displacement, (ii) the average angular velocity over the time of motion of the disc.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $\dfrac{2\omega\_{0}^{3/2}}{3K}$. (ii) $\dfrac{\omega\_{0}}{3}$.</p>

Use $\alpha=\omega\,\mathrm{d}\omega/\mathrm{d}\theta$:

$$\omega\,\mathrm{d}\omega=-K\omega^{1/2}\,\mathrm{d}\theta,\qquad \omega^{1/2}\,\mathrm{d}\omega=-K\,\mathrm{d}\theta.$$

$$\int_{\omega_{0}}^{0}\omega^{1/2}\,\mathrm{d}\omega=-K\,\Delta\theta,\qquad \Delta\theta=\frac{2\omega_{0}^{3/2}}{3K}.$$

The time of motion is $2\sqrt{\omega\_{0}}/K$, so

$$\omega_{\mathrm{av}}=\frac{\Delta\theta}{t}=\frac{\omega_{0}}{3}.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">112</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
