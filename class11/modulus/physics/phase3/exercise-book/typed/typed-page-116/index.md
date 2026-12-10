---
layout: default
title: "Typed p. 114"
book_page: "114"
scan: 116
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Day 1 Mains — a flywheel, a plate, a bob, a disc, and a torch spot"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=116 book_page="114" chapter="Rotational Mechanics · Day 1 · Mains" prev_scan=115 prev_label="113" next_scan=117 next_label="115" %}

<div class="booklet-page booklet-page--modulus booklet-page--quiet booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Rotational Mechanics · Day 1 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q9.** A flywheel of radius $R=2\,\mathrm{cm}$ rotates with angular frequency $5\,\mathrm{rad/s}$. Find the speed and the acceleration of a point $P$ at $1\,\mathrm{cm}$ from the centre.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $0.05\,\mathrm{m/s}$, $0.25\,\mathrm{m/s}^{2}$ toward the centre.</p>

The frequency is constant, so $a\_{t}=0$. With $r=0.01\,\mathrm{m}$,

$$v=\omega r=5\times 0.01=0.05\,\mathrm{m/s},\qquad a_{n}=\omega^{2}r=25\times 0.01=0.25\,\mathrm{m/s}^{2}.$$

The given rim radius $2\,\mathrm{cm}$ is not the radius of $P$.

</div>
</details>

**Q10.** A plate rotates about a fixed perpendicular axis so that $\theta=2t^{2}$. Find (i) the angular speed, (ii) the angular acceleration, (iii) the linear acceleration of $P$ at $t=1\,\mathrm{s}$. Take $OP=1\,\mathrm{m}$.

![A plate hinged at O, with the line OP of length 1 m at an angle theta to the fixed line.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p116-plate.svg){: style="width:min(100%,260px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $4t$. (ii) $4$. (iii) $4\sqrt{17}\,\mathrm{m/s}^{2}$.</p>

$$\omega=\frac{\mathrm{d}\theta}{\mathrm{d}t}=4t,\qquad \alpha=4.$$

At $t=1\,\mathrm{s}$, $\omega=4\,\mathrm{rad/s}$ and $r=1\,\mathrm{m}$, so $a\_{t}=4$ and $a\_{n}=\omega^{2}r=16$:

$$a=\sqrt{4^{2}+16^{2}}=\sqrt{272}=4\sqrt{17}\,\mathrm{m/s}^{2}.$$

</div>
</details>

**Q11.** The angular speed and the angular acceleration of a bob are $\omega=1\,\mathrm{rad/s}$ and $\alpha=2\,\mathrm{rad/s}^{2}$. Find the total acceleration of the bob. $\ell=1\,\mathrm{m}$.

![A pendulum bob on a string of length 1 m, with angular velocity omega and angular acceleration alpha marked at the bob.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p116-bob.svg){: style="width:min(100%,240px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $\sqrt{5}\,\mathrm{m/s}^{2}$.</p>

$$a_{t}=\alpha\ell=2,\qquad a_{n}=\omega^{2}\ell=1,\qquad a=\sqrt{4+1}=\sqrt{5}\,\mathrm{m/s}^{2}.$$

</div>
</details>

**Q12.** The angular displacement of a spinning disc varies with its angular speed as $\omega=3-2\theta$. Find (i) $\theta=f(t)$, (ii) $\omega=f(t)$, (iii) $\alpha=f(\omega)$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (i) $\dfrac{3}{2}\left(1-e^{-2t}\right)$. (ii) $3e^{-2t}$. (iii) $\alpha=-2\omega$.</p>

Take $\theta=0$ at $t=0$, so that $\omega(0)=3$. Then $\mathrm{d}\theta/\mathrm{d}t=3-2\theta$:

$$\int_{0}^{\theta}\frac{\mathrm{d}\theta}{3-2\theta}=\int_{0}^{t}\mathrm{d}t,\qquad -\frac{1}{2}\ln\frac{3-2\theta}{3}=t.$$

$$\theta=\frac{3}{2}\left(1-e^{-2t}\right),\qquad \omega=3-2\theta=3e^{-2t}.$$

$$\alpha=\omega\frac{\mathrm{d}\omega}{\mathrm{d}\theta}=(3-2\theta)(-2)=-2\omega.$$

</div>
</details>

**Q13.** A torch rotates with angular speed $\omega$ at a distance $x\_{0}$ from a wall. Find the velocity of the spot $P$ of the torch light on the wall.

![A torch on the floor, a distance x0 from a vertical wall, throwing a beam at angle theta that meets the wall at P.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p116-torch.svg){: style="width:min(100%,340px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $x\_{0}\omega\sec^{2}\theta$.</p>

Measure $\theta$ from the perpendicular to the wall. The spot is then a distance $y=x\_{0}\tan\theta$ up the wall, and

$$v_{P}=\frac{\mathrm{d}y}{\mathrm{d}t}=x_{0}\sec^{2}\theta\cdot\omega.$$

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Rotational Mechanics</span>
  <span class="booklet-page-num">114</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
