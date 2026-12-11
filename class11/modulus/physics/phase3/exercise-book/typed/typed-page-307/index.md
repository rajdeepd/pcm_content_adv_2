---
layout: default
title: "Typed p. 305"
book_page: "305"
scan: 307
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 6 (Mains) Q1–Q5 — g on the moon and on planets, pendulum on a planet, height versus depth, normal force in a chord tunnel"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=307 book_page="305" chapter="Gravitation · Day 6" prev_scan=306 prev_label="304" next_scan=308 next_label="306" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 6 (Mains)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** Earth's mass is $80$ times that of the moon and their diameters are $12800$ and $3200\ \mathrm{km}$ respectively. What is the value of $g$ at the moon? $g$ on earth $=980\ \mathrm{cm/s^{2}}$.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $g_m=196\ \mathrm{cm/s^{2}}$</p>

Use $g=\dfrac{GM}{R^{2}}$. The ratio of radii equals the ratio of diameters, $R_e/R_m=12800/3200=4$.

$$\frac{g_m}{g_e}=\frac{M_m}{M_e}\left(\frac{R_e}{R_m}\right)^{2}=\frac{1}{80}\times 16=\frac{1}{5}$$

$$g_m=\frac{980}{5}=196\ \mathrm{cm/s^{2}}.$$

</div>
</details>

**Q2.** The diameter of a planet is four times that of the earth. Find the time period of a pendulum on the planet, if it is a second pendulum on the earth. Take the mean density of the planet equal to that of the earth.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $T=1\ \mathrm{s}$</p>

With $M=\tfrac{4}{3}\pi R^{3}\rho$:

$$g=\frac{GM}{R^{2}}=\frac{4}{3}\pi G\rho R.$$

At equal density $g\propto R$, so $g_p=4g$.

A seconds pendulum has period $T_e=2\ \mathrm{s}$. Since $T=2\pi\sqrt{l/g}$, the same pendulum on the planet has

$$T_p=T_e\sqrt{\frac{g}{g_p}}=\frac{2}{\sqrt{4}}=1\ \mathrm{s}.$$

</div>
</details>

**Q3.** Imagine a new planet having the same density as that of Earth but it is $3$ times bigger than the Earth in size. If the acceleration due to gravity on the surface of Earth is $g$ then find acceleration due to gravity on the surface of the new planet.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $3g$</p>

For equal density, $g=\tfrac{4}{3}\pi G\rho R\propto R$. With $R'=3R$:

$$g'=3g.$$

"$3$ times bigger in size" is read as $3$ times the radius, the usual meaning in this problem.

</div>
</details>

**Q4.** Weight of a body of mass $m$ decreases by $1\%$ when it is raised to height $h$ above the Earth's surface. If the body is taken to a depth $h$ in a mine, then by what percentage its weight will increase/decrease?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> Weight decreases by $0.5\%$</p>

For $h\ll R$, at height $h$:

$$g_h\approx g\left(1-\frac{2h}{R}\right).$$

A $1\%$ decrease gives $\dfrac{2h}{R}=0.01$, so $\dfrac{h}{R}=0.005$.

At depth $h$:

$$g_d=g\left(1-\frac{h}{R}\right)=g(1-0.005).$$

So the weight **decreases** by $0.5\%$.

The scan reads "mass in"; this is a misprint for "mass $m$".

</div>
</details>

**Q5.** A tunnel is dug along a chord of the earth at a perpendicular distance $R_e/2$ from the earth's centre. The wall of the tunnel may be assumed to be frictionless. Find the force exerted by the wall on a particle of mass $m$ when it is at a distance $x$ from the centre of the tunnel.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $N=\dfrac{GM_em}{2R_e^{2}}$ (perpendicular to the tunnel, independent of $x$)</p>

Let the particle be at distance $r$ from the earth's centre. Inside a uniform earth, the pull is towards the centre:

$$F=\frac{GM_em}{R_e^{3}}\,r.$$

Split it into two parts. Along the tunnel, the component is $F\cdot\dfrac{x}{r}=\dfrac{GM_em}{R_e^{3}}x$. Perpendicular to the tunnel, it is $F\cdot\dfrac{R_e/2}{r}$:

$$F_{\perp}=\frac{GM_em}{R_e^{3}}\cdot\frac{R_e}{2}=\frac{GM_em}{2R_e^{2}}.$$

The particle moves only along the tunnel, so the wall must balance $F\_{\perp}$. A frictionless wall pushes only normally, so

$$N=\frac{GM_em}{2R_e^{2}}=\frac{mg}{2}.$$

This does not depend on $x$. The scan reads "mass in"; this is a misprint for "mass $m$".

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">305</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
