---
layout: default
title: "Typed p. 285"
book_page: "285"
scan: 287
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation theory — gravitational field of a uniform disc at a point on its axis"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=287 book_page="285" chapter="Gravitation · Day 1" prev_scan=286 prev_label="284" next_scan=288 next_label="286" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 1</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### 3. Field due to a uniform disc at a point on its axis
{: .notebook-manuscript-heading}

The situation is shown in the figure. Let the mass of the disc be $M$ and its radius be $R$. Let $O$ be the centre of the disc and $P$ be a point on its axis at a distance $r$ from the centre. We have to find the gravitational field at $P$ due to the disc.

![A uniform disc of radius R with centre O, seen edge-on at an angle. A thin shaded ring of radius x and width dx is drawn inside it. Point P lies on the axis at distance r from O, and the line from the rim of the disc to P makes angle theta with the axis.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p287-disc-axis.svg){: style="width:min(100%,420px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

Let us draw a circle of radius $x$ with the centre at $O$. We draw another concentric circle of radius $x+dx$. The part of the disc enclosed between these two circles can be treated as a uniform ring of radius $x$. The point $P$ is on its axis at a distance $r$ from the centre. The area of this ring is $2\pi x\,dx$. The area of the whole disc is $\pi R^{2}$. As the disc is uniform, the mass of this ring is

$$dm=\frac{M}{\pi R^{2}}\,2\pi x\,dx=\frac{2Mx\,dx}{R^{2}}.$$

The gravitational field at $P$ due to the ring is (from the ring derivation above)

$$dE=\frac{G\left(\dfrac{2Mx\,dx}{R^{2}}\right)r}{\left(r^{2}+x^{2}\right)^{3/2}}=\frac{2GMr}{R^{2}}\,\frac{x\,dx}{\left(r^{2}+x^{2}\right)^{3/2}}.$$

<details class="booklet-solution-fold booklet-solution-fold--note" markdown="1">
<summary>Highlighted step — $dE$ for a ring element of the disc</summary>

This is **not a new formula**. It is the ring formula applied to one thin ring of the disc. Here is how every piece comes in.

**Step 1 — The disc is sliced into thin rings.** Consider a ring at radius $x$ from centre $O$, with width $dx$.

![A disc seen at an angle with a shaded thin ring of radius x and width dx about centre O. Point P lies on the axis at distance r from O; the slant distance from the ring to P is the square root of r squared plus x squared.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p287-ring-element.svg){: style="width:min(100%,320px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

**Step 2 — Mass of this ring, $dm$.**

$$\text{Area of ring}=2\pi x\,dx,\qquad\text{area of whole disc}=\pi R^{2}.$$

Since the disc is uniform,

$$dm=M\cdot\frac{2\pi x\,dx}{\pi R^{2}}=\frac{2Mx\,dx}{R^{2}}.$$

**Step 3 — The ring formula (derived earlier in this chapter).** For a uniform ring of mass $m$ and radius $x$, the gravitational field at a point $P$ on its axis at distance $r$ from the centre is

$$E_{\text{ring}}=\frac{Gmr}{\left(r^{2}+x^{2}\right)^{3/2}}.$$

Where does this come from?

- Each element of the ring is at slant distance $\sqrt{r^{2}+x^{2}}$ from $P$.
- The field from each element points along the slant.
- By symmetry, all components **perpendicular to the axis cancel**.
- Only the **axial components** survive, each carrying a factor $\cos\theta=\dfrac{r}{\sqrt{r^{2}+x^{2}}}$.

So

$$E_{\text{ring}}=\frac{Gm}{r^{2}+x^{2}}\cdot\frac{r}{\sqrt{r^{2}+x^{2}}}=\frac{Gmr}{\left(r^{2}+x^{2}\right)^{3/2}}.$$

**Step 4 — Apply to the thin ring (replace $m$ with $dm$).** Substitute $dm=\dfrac{2Mx\,dx}{R^{2}}$ into the ring formula:

$$dE=\frac{G\cdot\left(\dfrac{2Mx\,dx}{R^{2}}\right)\cdot r}{\left(r^{2}+x^{2}\right)^{3/2}}.$$

Pull the constants to the front:

$$\boxed{dE=\frac{2GMr}{R^{2}}\cdot\frac{x\,dx}{\left(r^{2}+x^{2}\right)^{3/2}}}$$

**Summary of every symbol**

| Symbol | Meaning |
|---|---|
| $x$ | radius of the thin ring being considered |
| $dx$ | width of that ring |
| $\dfrac{2Mx\,dx}{R^{2}}$ | mass $dm$ of that ring |
| $r$ | distance from centre $O$ to point $P$ along the axis |
| $\left(r^{2}+x^{2}\right)^{3/2}$ | comes from the axial-field formula for a ring |
| Direction | every $dE$ points along $PO$, so they simply add up |

This $dE$ is then **integrated from $x=0$ to $x=R$** to get the total field of the disc. That is the next line in the derivation.

</details>

As $x$ varies from $0$ to $R$, the rings cover up the whole disc. The field due to each of these rings is in the same direction, $PO$. Thus, the net field due to the whole disc is along $PO$ and its magnitude is

$$E=\int_{0}^{R}\frac{2GMr}{R^{2}}\,\frac{x\,dx}{\left(r^{2}+x^{2}\right)^{3/2}}$$

$$=\frac{2GMr}{R^{2}}\int_{0}^{R}\frac{x\,dx}{\left(r^{2}+x^{2}\right)^{3/2}}\qquad\text{…(i)}$$

Let $r^{2}+x^{2}=z^{2}$. Differentiating on both sides, $2x\,dx=2z\,dz$, and

$$\int\frac{x\,dx}{\left(r^{2}+x^{2}\right)^{3/2}}=\int\frac{z\,dz}{z^{3}}$$

$$=\int\frac{1}{z^{2}}\,dz=-\frac{1}{z}=-\frac{1}{\sqrt{r^{2}+x^{2}}}.$$

From (i),

$$E=\frac{2GMr}{R^{2}}\left[-\frac{1}{\sqrt{r^{2}+x^{2}}}\right]_{0}^{R}$$

$$=\frac{2GMr}{R^{2}}\left[\frac{1}{r}-\frac{1}{\sqrt{r^{2}+R^{2}}}\right].$$

<div class="info-card" markdown="1">

The sheet writes the substituted integral as $\displaystyle\int\frac{z\,dx}{z^{3}}$; the variable of integration is $z$, so it should read $\displaystyle\int\frac{z\,dz}{z^{3}}$, as typed above.

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">285</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
