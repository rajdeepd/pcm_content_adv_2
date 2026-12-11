---
layout: default
title: "Typed p. 290"
book_page: "290"
scan: 292
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 2 — Mains key and Advanced Q1–Q5: concentric shells, null point, sphere inside a shell, work in a uniform field, field in a cavity"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=292 book_page="290" chapter="Gravitation · Day 2" prev_scan=291 prev_label="289" next_scan=293 next_label="291" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 2 (Mains) · Key</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Key | D | C | C | C | C | A | B | C | A | C |

</div>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 2 (Advanced)</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** Two concentric spherical shells have masses $M_1, M_2$ and radii $R_1, R_2$ ($R_1<R_2$). What is the force exerted by this system on a particle of mass $m_1$ if it is placed at a distance $(R_1+R_2)/2$ from the centre?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $F=\dfrac{4GM_1m_1}{(R_1+R_2)^{2}}$, towards the centre.</p>

The distance $d=\dfrac{R_1+R_2}{2}$ lies between the two radii, so the particle is **outside** the inner shell and **inside** the outer shell.

- Inside the outer shell its field is zero, so $M_2$ exerts no force.
- Outside the inner shell, $M_1$ acts as a point mass at the centre.

$$F=\frac{GM_1m_1}{d^{2}}=\frac{GM_1m_1}{\left(\dfrac{R_1+R_2}{2}\right)^{2}}=\frac{4GM_1m_1}{(R_1+R_2)^{2}}.$$

</div>
</details>

**Q2.** The distance between the centres of the Earth and the Moon is $D$, and the mass of the Earth is $81$ times that of the Moon. At what distance from the centre of the Earth will the gravitational field be zero?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $x=\dfrac{9D}{10}$</p>

Let the Moon have mass $m$ and the null point be at distance $x$ from the Earth's centre, on the line between them:

$$\frac{G(81m)}{x^{2}}=\frac{Gm}{(D-x)^{2}}.$$

Taking square roots, $9(D-x)=x$, so

$$x=\frac{9D}{10}.$$

The point is one-tenth of the way from the Moon, nearer the lighter body.

</div>
</details>

**Q3.** A solid sphere of mass $m$ and radius $r$ is placed inside a hollow thin spherical shell of mass $M$ and radius $R$, as shown in the figure. A particle of mass $m'$ is placed on the line joining the two centres, at a distance $x$ from the point of contact of the sphere and the shell. Find the magnitude of the resultant gravitational force on this particle due to the sphere and the shell if (a) $r<x<2r$, (b) $2r<x<2R$, (c) $x>2R$.

![A thin shell of mass M and radius R, with centre O. A solid sphere of mass m and radius r sits inside it, touching the shell at the point of contact C. The particle m-prime is on the line through C and both centres, at distance x from C.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p292-sphere-in-shell.svg){: style="width:min(100%,340px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (a) $\dfrac{Gmm'(x-r)}{r^{3}}$ (b) $\dfrac{Gmm'}{(x-r)^{2}}$ (c) $\dfrac{Gmm'}{(x-r)^{2}}+\dfrac{GMm'}{(x-R)^{2}}$</p>

Measure from the point of contact $C$. The sphere's centre is at distance $r$ from $C$ and the shell's centre is at distance $R$. So the particle is at distance $x-r$ from the sphere's centre and $\lvert x-R\rvert$ from the shell's centre.

**(a) $r<x<2r$.** Then $x-r<r$: the particle is **inside the solid sphere**. It is also inside the shell, which contributes nothing. Only the mass of the sphere within radius $x-r$ pulls, giving the internal-point result:

$$F=\frac{Gmm'}{r^{3}}(x-r).$$

**(b) $2r<x<2R$.** The particle is outside the sphere but still inside the shell. The shell contributes nothing, and the sphere acts as a point mass at its centre:

$$F=\frac{Gmm'}{(x-r)^{2}}.$$

**(c) $x>2R$.** The particle is outside both. Each acts as a point mass at its own centre, and both centres lie on the same side of the particle, so the two pulls add:

$$F=\frac{Gmm'}{(x-r)^{2}}+\frac{GMm'}{(x-R)^{2}}.$$

</div>
</details>

**Q4.** The gravitational field in a region is given by $(2\hat{i}+2\hat{j})\ \mathrm{N/kg}$. What is the work done by an external agent in slowly shifting a particle of mass $10\ \mathrm{kg}$ from the origin to the point $(5, 4)$?

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $-180\ \mathrm{J}$</p>

The gravitational force on the particle is

$$\vec{F}=m\vec{E}=10(2\hat{i}+2\hat{j})=20\hat{i}+20\hat{j}\ \mathrm{N}.$$

The field is uniform, so the work done by gravity over the displacement $\vec{d}=5\hat{i}+4\hat{j}$ is

$$W_{\text{grav}}=\vec{F}\cdot\vec{d}=20(5)+20(4)=180\ \mathrm{J}.$$

Shifting the particle *slowly* means no change in kinetic energy, so the external agent does equal and opposite work:

$$W_{\text{ext}}=-W_{\text{grav}}=-180\ \mathrm{J}.$$

The displacement has a component along the field, so gravity does the work and the agent only holds the particle back.

</div>
</details>

**Q5.** Inside a uniform sphere of density $\rho$ there is a spherical cavity whose centre is at a distance $l$ from the centre of the sphere. Find the strength of the gravitational field inside the cavity.

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> $E=\dfrac{4}{3}\pi G\rho\, l$, uniform throughout the cavity, directed from the cavity's centre towards the sphere's centre.</p>

Treat the sphere with a cavity as a **full sphere** of density $\rho$ plus a **small sphere of density $-\rho$** filling the cavity.

Inside a uniform solid sphere, at position $\vec{r}$ from its centre, the field is

$$\vec{E}=-\frac{4}{3}\pi G\rho\,\vec{r}.$$

Let $O$ be the centre of the sphere and $O'$ the centre of the cavity, with $\overrightarrow{OO'}=\vec{l}$. For a point $P$ in the cavity, let $\vec{r}=\overrightarrow{OP}$ and $\vec{r}\,'=\overrightarrow{O'P}$, so $\vec{r}-\vec{r}\,'=\vec{l}$. Adding the two fields:

$$\vec{E}=-\frac{4}{3}\pi G\rho\,\vec{r}+\frac{4}{3}\pi G\rho\,\vec{r}\,'=-\frac{4}{3}\pi G\rho\,(\vec{r}-\vec{r}\,')$$

$$=-\frac{4}{3}\pi G\rho\,\vec{l}.$$

The result does not depend on where $P$ is, so the field is the same at every point inside the cavity, with magnitude $\dfrac{4}{3}\pi G\rho\, l$ along $O'O$.

The scan prints the density as "p" and the distance as "1"; they are read here as $\rho$ and $l$.

</div>
</details>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">290</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
