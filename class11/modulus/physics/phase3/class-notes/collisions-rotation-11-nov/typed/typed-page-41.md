---
layout: default
title: "Typed p. 41"
description: "Boy walking to the centre of a platform"
notes_page: 41
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=41 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Cylinder, continued
{: .notebook-manuscript-heading}

From the last line of the previous page,

<div class="notebook-yellow-box" markdown="1">

$$\omega = \frac{2(u-v)}{R},$$

clockwise for the sense drawn on the sheet.

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Boy walking to the centre of a platform
{: .notebook-manuscript-heading}

A uniform disc of mass $M$ and radius $R$ rotates at $\omega_0$ about a frictionless vertical axis. A boy of mass $m$ stands on the rim and rotates with the disc. He walks slowly in to the centre and stops relative to the platform. Find $\omega_f$.

![Boy on the rim of a rotating disc, walking toward the centre](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p41-platform.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

The bearing can push up, but its torque about the rotation axis is zero, so $L_z$ is conserved.

$$I_i = \frac{MR^{2}}{2} + mR^{2}, \qquad I_f = \frac{MR^{2}}{2}.$$

$$\left(\frac{MR^{2}}{2} + mR^{2}\right)\omega_0 = \frac{MR^{2}}{2}\,\omega_f.$$

<div class="notebook-yellow-box" markdown="1">

$$\omega_f = \left(1 + \frac{2m}{M}\right)\omega_0,$$

in the same sense as $\omega_0$.

</div>

Angular momentum about the axis is conserved. The kinetic energy need not be: the boy does work as he walks in.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-40/' | relative_url }}">&larr; p.&nbsp;40</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-42/' | relative_url }}">p.&nbsp;42 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-41/' | relative_url }}">Scan p.&nbsp;41</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
