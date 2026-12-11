---
layout: default
title: "Typed p. 292"
book_page: "292"
scan: 294
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation Day 3 (Mains) Q1–Q6 — hemispherical shell, null point, three spheres, hollowed lead sphere, orbital speed graph — with key"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=294 book_page="292" chapter="Gravitation · Day 3" prev_scan=293 prev_label="291" next_scan=295 next_label="293" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 3 (Mains) · Objective</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

**Q1.** The gravitational intensity at the centre of a hemispherical shell of uniform mass density has the direction indicated by the arrow (see figure)<br>(A) a<br>(B) b<br>(C) c<br>(D) 0

![A hemispherical bowl, open at the top. On the flat rim plane, C is the centre with arrows b up, a to the right and c down. P is another point on the rim plane with arrows g up-right, f to the right, e down and d down-left.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p294-hemi.svg){: style="width:min(100%,320px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C) c</p>

Every element of the shell lies below the rim plane, and by symmetry the sideways pulls from opposite sides cancel. What remains is the downward pull towards the shell, which is arrow c.

</div>
</details>

**Q2.** For the above problem, the direction of the gravitational intensity at an arbitrary point $P$ is indicated by the arrow<br>(A) d<br>(B) e<br>(C) f<br>(D) g

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B) e</p>

Complete the sphere by adding an identical upper hemisphere. Inside a full shell the field is zero, so at $P$

$$\vec{E}_{\text{lower}}+\vec{E}_{\text{upper}}=0.$$

$P$ lies on the plane between them, and the upper hemisphere is the mirror image of the lower one in that plane. So $\vec{E}\_{\text{upper}}$ has the same component **along** the plane as $\vec{E}\_{\text{lower}}$, and the opposite component **perpendicular** to it.

For the sum to vanish, the along-plane components must each be zero. So $\vec{E}\_{\text{lower}}$ is perpendicular to the plane, pointing down into the bowl: arrow e.

</div>
</details>

**Q3.** At what distance from the centre of the moon is the point at which the strength of the resultant gravitational field of the earth and the moon is zero? The earth's mass is $81$ times that of the moon, and the distance between their centres is $60R$, where $R$ is the radius of the earth.<br>(A) $6R$<br>(B) $4R$<br>(C) $3R$<br>(D) $5R$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (A) $6R$</p>

Let the null point be at distance $y$ from the moon:

$$\frac{G(81m)}{(60R-y)^{2}}=\frac{Gm}{y^{2}}\quad\Rightarrow\quad 60R-y=9y\quad\Rightarrow\quad y=6R.$$

</div>
</details>

**Q4.** Three $5.00\ \mathrm{kg}$ spheres of negligible size are located at $A$, $B$ and $C$ as shown in the figure. The magnitude of the net gravitational field is zero at<br>(A) the centre of mass of the system<br>(B) the midpoint of the line joining $A$ to $C$<br>(C) some point for $x>0$ and $y>0$<br>(D) None of the above

![Three equal spheres: B at the origin, A on the y-axis at distance d1, and C on the x-axis at distance d2.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p294-q4-spheres.svg){: style="width:min(100%,250px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

At the midpoint of $AC$ the pulls of $A$ and $C$ cancel, but $B$ still pulls, so (B) fails. The centre of mass $\left(\tfrac{d_2}{3},\tfrac{d_1}{3}\right)$ is not a balance point in general, because the fields go as $1/r^{2}$, not as $r$. So (A) fails.

Inside the triangle, $A$ pulls up, $C$ pulls right and $B$ pulls down and left. Near each sphere its own pull dominates, so moving across the triangle the net field turns through every direction, and somewhere in between it must vanish. That point has $x>0$ and $y>0$.

</div>
</details>

**Q5.** A spherical hollow is made in a lead sphere of radius $R$ such that its surface touches the outside surface of the lead sphere and passes through the centre. The mass of the lead sphere before hollowing was $M$. The force of attraction that this sphere would exert on a particle of mass $m$, which lies at a distance $d$ from the centre of the lead sphere on the straight line joining the centres of the sphere and the hollow, is

(A) $\dfrac{GMm}{d^{2}}$<br>(B) $\dfrac{GMm}{d^{2}}\left[1-\dfrac{1}{8\left(1-\dfrac{R}{2d}\right)^{2}}\right]$<br>(C) $\dfrac{GMm}{d^{2}}\left[1+\dfrac{1}{8\left(1+\dfrac{R}{2d}\right)^{2}}\right]$<br>(D) $\dfrac{GMm}{8d^{2}}$

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (B)</p>

The hollow has radius $R/2$ and its centre is $R/2$ from the sphere's centre. Its volume is $\tfrac{1}{8}$ of the sphere's, so the removed mass is $M/8$.

Treat the result as the full sphere minus a small sphere of mass $M/8$. The particle is on the hollow's side, at distance $d-\tfrac{R}{2}$ from the hollow's centre:

$$F=\frac{GMm}{d^{2}}-\frac{G(M/8)m}{\left(d-\tfrac{R}{2}\right)^{2}}$$

$$=\frac{GMm}{d^{2}}\left[1-\frac{1}{8\left(1-\dfrac{R}{2d}\right)^{2}}\right].$$

</div>
</details>

**Q6.** A spherically symmetric gravitational system of particles has a mass density

$$\rho=\begin{cases}\rho_0 & r\le R\\ 0 & r>R\end{cases}$$

where $\rho_0$ is a constant. A test mass can undergo circular motion under the influence of the gravitational field of the particles. Its speed $V$ as a function of distance $r$ ($0<r<\infty$) from the centre of the system is represented by

![Four sketches of v against r, with R marked. (A) rises linearly to R, then stays constant. (B) falls steeply from a large value near r = 0 and levels off. (C) rises linearly to R, then falls off. (D) is constant up to R, then falls off.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p294-q6-graphs.svg){: style="width:min(100%,600px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<details class="booklet-solution-fold" markdown="1">
<summary>Solution</summary>
<div class="booklet-illustration-solution" markdown="1">

<p class="booklet-fold-answer"><strong>Answer:</strong> (C)</p>

For a circular orbit $\dfrac{V^{2}}{r}=E$, so $V=\sqrt{Er}$.

Inside ($r\le R$), only the mass within $r$ pulls: $E=\tfrac{4}{3}\pi G\rho_0 r$, so

$$V=r\sqrt{\tfrac{4}{3}\pi G\rho_0}\ \propto\ r.$$

Outside ($r>R$), $E=\dfrac{GM}{r^{2}}$, so

$$V=\sqrt{\frac{GM}{r}}\ \propto\ \frac{1}{\sqrt{r}}.$$

$V$ rises linearly to a peak at $r=R$, then falls off: graph (C).

</div>
</details>

</div>

<p class="booklet-section">Day 3 (Mains) · Answer key</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

| Q | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Key | C | B | A | C | B | C |

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">292</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
