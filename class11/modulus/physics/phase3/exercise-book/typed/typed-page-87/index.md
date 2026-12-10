---
layout: default
title: "Typed p. 85"
book_page: "85"
scan: 87
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 17 Advanced — bullet embedding in a pendulum, and an oblique impact"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=87 book_page="85" chapter="Centre of Mass · Day 17 · Collisions" prev_scan=86 prev_label="84" next_scan=88 next_label="86" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Day 17 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q8.** A bullet of mass $M$ is fired at $50\,\mathrm{m/s}$ at an angle with the horizontal. At the highest point of its path it collides head-on with a bob of mass $3M$ hanging on a massless rod of length $\dfrac{10}{3}\,\mathrm{m}$, and stays embedded in the bob. The rod then swings through $120^{\circ}$. Take $g=10\,\mathrm{m/s}^{2}$. Find

(a) the angle of projection,

(b) the horizontal and vertical coordinates of the bob’s initial position relative to the point of firing.

<div class="booklet-figure-slot booklet-figure-slot--large" markdown="1">

![Bullet fired from O at 50 metres per second. At the highest point A it embeds in a hanging bob, and the rod swings through 120 degrees to B. The distance from O to the bob is x.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p87-q8-pendulum.svg){: style="width:100%;height:auto;display:block;margin:0.4rem auto;" loading="lazy"}

</div>

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $37^{\circ}$ &emsp; (b) $x=120\,\mathrm{m}$, $y=45\,\mathrm{m}$</p>

At the highest point the bullet’s velocity is horizontal, $50\cos\theta$. It embeds in the bob, so momentum along that line gives

$$M(50\cos\theta)=4Mv,\qquad v=\frac{50}{4}\cos\theta.$$

The rod starts vertical and swings up through $120^{\circ}$. With $\cos 120^{\circ}=-\dfrac{1}{2}$, the bob rises

$$h=L\left(1-\cos 120^{\circ}\right)=L\cdot\frac{3}{2}.$$

Energy after the impact, taking the bob’s first position as zero:

$$\frac{1}{2}(4M)v^{2}=4Mg\cdot\frac{3}{2}L.$$

$$v^{2}=3gL=3\times 10\times\frac{10}{3}=100.$$

$$v=10\,\mathrm{m/s}.$$

$$\frac{50}{4}\cos\theta=10.$$

$$\cos\theta=\frac{4}{5},\qquad \theta=37^{\circ}.$$

Then $\sin\theta=\dfrac{3}{5}$. The bob is at the top of the trajectory, so its height and its horizontal distance from the firing point are

$$y=\frac{(50\sin\theta)^{2}}{2g}=\frac{30^{2}}{20}=45\,\mathrm{m},$$

$$t=\frac{50\sin\theta}{g}=3\,\mathrm{s}.$$

$$x=(50\cos\theta)\,t=40\times 3=120\,\mathrm{m}.$$

</div>
</details>

**Q9.** Two smooth spheres of the same material, masses $m$ and $2m$, meet in an oblique impact as in the figure. The impact force is along the line of centres, and $e=\dfrac{5}{9}$. Find the velocities after impact and the approximate percentage loss in kinetic energy.

<div class="booklet-figure-slot booklet-figure-slot--large" markdown="1">

![Sphere 2m moves at 5 metres per second up and to the right. Sphere m moves at 10 metres per second down and to the left. Each path makes an angle phi with the line of centres, with sin phi equal to 4/5.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p87-q9-spheres.svg){: style="width:100%;height:auto;display:block;margin:0.4rem auto;" loading="lazy"}

</div>

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>

<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $2m$ moves at $-\dfrac{5}{3}\hat{\imath}+4\hat{\jmath}$, and $m$ moves at $\dfrac{10}{3}\hat{\imath}-8\hat{\jmath}$. About $25\%$ of the kinetic energy is lost.</p>

The line of centres is the $x$-axis, positive from $2m$ toward $m$. Upward is positive $y$. The figure gives $\sin\phi=\dfrac{4}{5}$, so $\cos\phi=\dfrac{3}{5}$.

The $2m$ sphere is moving up and to the right at $5\,\mathrm{m/s}$:

$$\vec{u}_{1}=5\cos\phi\,\hat{\imath}+5\sin\phi\,\hat{\jmath}=3\hat{\imath}+4\hat{\jmath}.$$

The $m$ sphere is moving down and to the left at $10\,\mathrm{m/s}$:

$$\vec{u}_{2}=-10\cos\phi\,\hat{\imath}-10\sin\phi\,\hat{\jmath}=-6\hat{\imath}-8\hat{\jmath}.$$

The spheres are smooth, so the impulse is only along $x$ and the $y$ components stay $4$ and $-8$.

Along $x$ the total momentum is $2m\cdot 3+m\cdot(-6)=0$, and it stays zero:

$$2v_{1x}+v_{2x}=0.$$

Separation along the line of centres is $e$ times the approach:

$$v_{2x}-v_{1x}=\frac{5}{9}\bigl(3-(-6)\bigr)=5.$$

With $v_{2x}=-2v_{1x}$ this is $-3v_{1x}=5$, so

$$v_{1x}=-\frac{5}{3},\qquad v_{2x}=\frac{10}{3}.$$

$$\vec{v}_{1}=-\frac{5}{3}\hat{\imath}+4\hat{\jmath}.$$

$$\vec{v}_{2}=\frac{10}{3}\hat{\imath}-8\hat{\jmath}.$$

Initial kinetic energy:

$$\frac{1}{2}(2m)(5)^{2}+\frac{1}{2}m(10)^{2}=75m.$$

Final kinetic energy:

$$\frac{1}{2}(2m)\left(\frac{25}{9}+16\right)+\frac{1}{2}m\left(\frac{100}{9}+64\right)$$

$$=\frac{507m}{9}.$$

The loss is $75m-\dfrac{507m}{9}=\dfrac{168m}{9}$. The fraction lost is

$$\frac{168/9}{75}=\frac{168}{675}\approx 0.25,$$

so about $25\%$.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">85</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
