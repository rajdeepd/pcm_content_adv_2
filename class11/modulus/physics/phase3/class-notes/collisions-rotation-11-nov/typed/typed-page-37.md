---
layout: default
title: "Typed p. 37"
description: "Angular momentum of particle systems"
notes_page: 37
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=37 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true prev_href="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-29/" prev_label="← p. 29" %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Angular momentum of a system of particles
{: .notebook-manuscript-heading}

#### Example 1. Total angular momentum about $O$

Three particles move in the $xy$-plane. Find the total angular momentum about the fixed origin $O$. Take $\hat{k}$ out of the page.

![Three particles about O: m moving down at 3v a distance 4d to the left, 3m moving right at 2v a distance 2d above O, and 2m moving along a line through O](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p37-particles.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

Particle 1 has mass $m$, is a distance $4d$ to the left of $O$, and moves downward at $3v$. The perpendicular distance from $O$ to its line of motion is $4d$, so

$$\vec{L}_1 = m(3v)(4d)\,\hat{k} = 12mvd\,\hat{k}.$$

Particle 2 has mass $2m$ and speed $v$, and its line of motion passes through $O$. Then $\vec{r}$ is parallel to $\vec{v}$, and

$$\vec{L}_2 = \vec{0}.$$

Particle 3 has mass $3m$, is a distance $2d$ above $O$, and moves to the right at $2v$:

$$\vec{L}_3 = -(3m)(2v)(2d)\,\hat{k} = -12mvd\,\hat{k}.$$

<div class="notebook-yellow-box" markdown="1">

$$\vec{L}_O = \vec{L}_1 + \vec{L}_2 + \vec{L}_3 = \vec{0}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Two masses about their centre of mass
{: .notebook-manuscript-heading}

Masses $m_1$ and $m_2$ are joined by a massless rod of length $\ell$ and rotate about their centre of mass with angular velocity $\vec{\omega}$ along the $y$-axis. Show that $\vec{L} = \mu \ell^{2}\vec{\omega}$, where $\mu = m_1 m_2/(m_1+m_2)$.

![Two masses on a rod, rotating about the centre of mass](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p37-dumbbell.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

About the centre of mass, $\vec{L} = I_{\mathrm{CM}}\vec{\omega}$ with

$$I_{\mathrm{CM}} = m_1 r_1^{2} + m_2 r_2^{2}, \qquad m_1 r_1 = m_2 r_2, \qquad \ell = r_1 + r_2.$$

The substitution is on the next page. It gives

<div class="notebook-yellow-box" markdown="1">

$$\vec{L} = \mu \ell^{2}\vec{\omega}, \qquad \mu = \frac{m_1 m_2}{m_1+m_2}.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-29/' | relative_url }}">&larr; p.&nbsp;29</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-38/' | relative_url }}">p.&nbsp;38 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-37/' | relative_url }}">Scan p.&nbsp;37</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
