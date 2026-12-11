---
layout: default
title: "Typed p. 300"
book_page: "300"
scan: 302
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Gravitation theory — gravity as a special case of gravitation; variation of g with height and with depth below the Earth's surface"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=302 book_page="300" chapter="Gravitation · Day 4" prev_scan=301 prev_label="299" next_scan=303 next_label="301" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Gravitation · Day 4</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Gravity
{: .notebook-manuscript-heading}

In Newton's law of gravitation, gravitation is the force of attraction between any two bodies. If one of the bodies is the earth, then the gravitation is called 'gravity'. Hence, gravity is the force by which the earth attracts a body towards its centre. It is a special case of gravitation.

### Variation in the value of $g$
{: .notebook-manuscript-heading}

The acceleration due to gravity is given by

$$g=\frac{F}{m}$$

where $F$ is the force exerted by the earth on an object of mass $m$. This force is affected by a number of factors, and hence $g$ also depends on these factors.

### 1. Height from the surface of Earth
{: .notebook-manuscript-heading}

If the object is placed at a distance $h$ above the surface of the earth, the gravitational force on it due to the earth is

$$F=\frac{GMm}{(R+h)^{2}}$$

where $M$ is the mass of the earth and $R$ is its radius.

Thus,

$$g'=\frac{F}{m}=\frac{GM}{(R+h)^{2}}$$

We see that the value of $g$ decreases as one goes up. We can write

$$g'=\frac{GM}{R^{2}\left(1+\dfrac{h}{R}\right)^{2}}$$

$$\Rightarrow\quad\boxed{g'=\frac{g}{\left(1+\dfrac{h}{R}\right)^{2}}}$$

where $g=\dfrac{GM}{R^{2}}$ is the value of $g$ at the surface of the earth.

If $h\ll R$,

$$g'=g\left(1+\frac{h}{R}\right)^{-2}$$

$$\Rightarrow\quad\boxed{g'\approx g\left(1-\frac{2h}{R}\right)\quad(h\ll R)}$$

### 2. Depth below the surface of Earth
{: .notebook-manuscript-heading}

Let an object of mass $m$ be situated at a depth $h$ below the earth's surface. Its distance from the centre of the earth is $(R-h)$. This mass is situated at the surface of the inner solid sphere and lies inside the outer spherical shell. The gravitational force of attraction on a mass inside a spherical shell is always zero. Therefore, the object experiences gravitational attraction only due to the inner solid sphere.

![The earth of radius R and centre O, drawn as two concentric spheres. A mass m sits on the surface of the inner sphere of radius R minus h; the outer shell has thickness h above it.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p302-depth-earth.svg){: style="width:min(100%,220px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

The mass of this sphere is

$$M'=\left(\frac{M}{\frac{4}{3}\pi R^{3}}\right)\frac{4}{3}\pi(R-h)^{3}$$

or

$$M'=\frac{(R-h)^{3}}{R^{3}}\,M$$

$$F=\frac{GM'm}{(R-h)^{2}}=\frac{GMm(R-h)}{R^{3}}$$

and

$$g'=\frac{F}{m}$$

Substituting the values, we get

$$\boxed{g'=g\left(1-\frac{h}{R}\right)}$$

i.e., $g'<g$.

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Gravitation</span>
  <span class="booklet-page-num">300</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
