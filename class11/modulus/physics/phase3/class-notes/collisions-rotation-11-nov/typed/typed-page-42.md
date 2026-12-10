---
layout: default
title: "Typed p. 42"
description: "Coaxial disks"
notes_page: 42
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=42 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### What the bearing does, and what it does not
{: .notebook-manuscript-heading}

<div class="key-points" markdown="1">

- The hinge force at the axis can be nonzero. It holds the platform up and stops it translating. For an ideal frictionless bearing its torque about the rotation axis is zero, so $L_z$ is still conserved.
- A vertical reaction can also balance a tilting moment from an off-axis load. That is a different component of the torque. Do not mix it up with the component along the rotation axis.

</div>

The inward-walk result is unchanged:

$$\omega_f = \left(1 + \frac{2m}{M}\right)\omega_0.$$

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Day 28, page 226. Coaxial discs
{: .notebook-manuscript-heading}

Two coaxial discs, moments of inertia $I_1$ and $I_2$, spin in opposite senses and then come into contact. Take the spin of disc 2 as positive, $\omega_2$, and the spin of disc 1 as negative, $-\omega_1$. Friction acts between the discs until they share one angular velocity $\omega$.

![Two coaxial discs spinning in opposite senses, then rotating together](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p42-disks.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

There is no external torque about the axis, and the friction torques are internal, so

$$(I_1+I_2)\omega = I_2\omega_2 - I_1\omega_1.$$

<div class="notebook-yellow-box" markdown="1">

$$\omega = \frac{I_2\omega_2 - I_1\omega_1}{I_1+I_2}.$$

</div>

The sign of $\omega$ is the sense of the final rotation. It is zero when the initial angular momenta cancel.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-41/' | relative_url }}">&larr; p.&nbsp;41</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-43/' | relative_url }}">p.&nbsp;43 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-42/' | relative_url }}">Scan p.&nbsp;42</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
