---
layout: default
title: "Typed p. 287"
book_page: "287"
scan: 289
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation theory — E against r for a spherical shell; field of a uniform solid sphere at external and internal points"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=289 book_page="287" chapter="Gravitation · Day 1" prev_scan=288 prev_label="286" next_scan=290 next_label="288" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 1</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

Hence the field inside a uniform spherical shell is zero. The graph of $E$ against $r$ is as shown in the figure.

![Graph of E against r for a thin spherical shell. E is zero from r = 0 up to r = R, jumps to GM over R squared at r = R, and then falls off as 1 over r squared.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p289-shell-graph.svg){: style="width:min(100%,420px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

### 5. Gravitational field due to a uniform solid sphere
{: .notebook-manuscript-heading}

**Case I: Field at an external point.**

Let the mass of the sphere be $M$ and its radius be $R$. We have to calculate the gravitational field due to the sphere at a point outside the sphere at a distance $r$ from the centre. The figure shows the situation. The centre of the sphere is at $O$ and the field is to be calculated at $P$.

![A solid sphere of radius R and centre O with one thin concentric shell drawn dark inside it. Point P is outside the sphere at distance r from O.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p289-sphere-external.svg){: style="width:min(100%,400px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

Let us divide the sphere into thin spherical shells, each centred at $O$. Let the mass of one such shell be $dm$. To calculate the gravitational field at $P$, we can replace the shell by a single particle of mass $dm$ placed at the centre of the shell, that is, at $O$. The field at $P$ due to this shell is then

$$dE=\frac{G\,dm}{r^{2}}$$

towards $PO$. The field due to the whole sphere may be obtained by summing the fields of all the shells making the solid sphere. Thus,

$$E=\int dE=\int\frac{G\,dm}{r^{2}}=\frac{G}{r^{2}}\int dm$$

$$\Rightarrow\quad\boxed{E=\frac{GM}{r^{2}}\quad(r>R)}$$

Thus, a uniform sphere may be treated as a single particle of equal mass placed at its centre for calculating the gravitational field at an external point.

This allows us to treat the earth as a point particle placed at its centre while calculating the force between the earth and an apple.

**Case II: Field at an internal point.**

![A solid sphere of radius R and centre O. Point P is inside at distance r from O. A thin concentric shell of radius less than r is drawn dark.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p289-sphere-internal.svg){: style="width:min(100%,260px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

Suppose the point $P$ is inside the solid sphere. In this case $r<R$. The sphere may be divided into thin spherical shells, all centred at $O$. Suppose the mass of such a shell is …

*(continued on the next page)*

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">287</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
