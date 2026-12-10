---
layout: default
title: "Typed p. 113"
book_page: "113"
scan: 115
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 1 Mains — a slowing fan, fifty revolutions, and ω × r"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=115 book_page="113" chapter="Rotational Mechanics · Day 1 · Mains" prev_scan=114 prev_label="112" next_scan=116 next_label="114" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics · Day 1 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q5.** A ceiling fan of radius $R$, rotating at angular velocity $\omega\_{0}$, is switched off and retards uniformly to rest with angular deceleration $K$. Find (i) the total time of rotation, (ii) the angular displacement over that time, (iii) the time after which any point of the fan has equal magnitudes of tangential and radial acceleration, given $\omega\_{0}=2\sqrt{K}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $\omega\_{0}/K$. (ii) $\omega\_{0}^{2}/(2K)$. (iii) $1/\sqrt{K}$.</p>

$\alpha=-K$, so the fan stops at

$$t=\frac{\omega_{0}}{K}.$$

$$\theta=\omega_{0}t-\frac{1}{2}Kt^{2}=\frac{\omega_{0}^{2}}{2K}.$$

Equal sizes of the two accelerations means $\alpha r=\omega^{2}r$, so $\omega^{2}=K$ and $\omega=\sqrt{K}$ while the fan is still turning the original way. Then

$$\omega_{0}-Kt=\sqrt{K},\qquad 2\sqrt{K}-Kt=\sqrt{K},\qquad t=\frac{1}{\sqrt{K}}.$$

The radius cancels, so the instant is the same for every point.

</div>
</details>

**Q6.** In the question above, find (i) the number of rotations before the fan stops, (ii) the average angular speed over the whole time of rotation.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $1/\pi$. (ii) $\sqrt{K}$.</p>

With $\omega\_{0}=2\sqrt{K}$,

$$n=\frac{\theta}{2\pi}=\frac{\omega_{0}^{2}}{4\pi K}=\frac{1}{\pi}.$$

$$\omega_{\mathrm{av}}=\frac{\theta}{t}=\frac{\omega_{0}}{2}=\sqrt{K}.$$

</div>
</details>

**Q7.** A uniform disk rotating with constant angular acceleration covers $50$ revolutions in the first five seconds after the start. Calculate the angular acceleration and the angular velocity at the end of five seconds.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $8\pi\,\mathrm{rad/s}^{2}$, $40\pi\,\mathrm{rad/s}$.</p>

From rest, $\theta=50\times 2\pi=100\pi\,\mathrm{rad}$ and $t=5\,\mathrm{s}$:

$$100\pi=\frac{1}{2}\alpha(5)^{2},\qquad \alpha=8\pi\,\mathrm{rad/s}^{2}.$$

$$\omega=\alpha t=40\pi\,\mathrm{rad/s}.$$

</div>
</details>

**Q8.** Find the linear velocity, perpendicular to the radius vector, of a particle moving with angular velocity $\vec{\omega}=2\hat{k}$ at the position $\vec{r}=2\hat{\imath}+2\hat{\jmath}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $-4\hat{\imath}+4\hat{\jmath}$.</p>

$$\vec{v}=\vec{\omega}\times\vec{r}=2\hat{k}\times(2\hat{\imath}+2\hat{\jmath})=-4\hat{\imath}+4\hat{\jmath}.$$

This velocity is already perpendicular to $\vec{r}$. Its magnitude is $4\sqrt{2}$.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">113</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
