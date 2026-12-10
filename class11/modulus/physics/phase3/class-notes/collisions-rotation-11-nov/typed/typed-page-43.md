---
layout: default
title: "Typed p. 43"
description: "Boy running on a rotating platform"
notes_page: 43
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=43 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Boy running on a platform
{: .notebook-manuscript-heading}

The platform is a uniform disc of mass $M$ and radius $R$, with a boy of mass $m$ on the rim. Everything starts at rest. The boy runs clockwise. Counterclockwise is positive, and $I = MR^{2}/2$. Find the platform's angular velocity $\omega$ when the speed named in the question is $v$,

1. measured relative to the Earth, and
2. measured relative to the platform.

![Boy running clockwise on the rim of a disc that is free to rotate](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p43-running.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

No external torque acts about the axis, and the initial angular momentum is zero, so $L_z$ stays zero.

**Relative to the Earth.** The boy's tangential velocity is clockwise, so its signed value is $-v$.

$$L_z = I\omega + mR(-v) = 0 \quad\Rightarrow\quad I\omega = mvR.$$

<div class="notebook-yellow-box" markdown="1">

$$\omega = \frac{2mv}{MR} \quad (\text{counterclockwise}).$$

</div>

**Relative to the platform.** He runs clockwise at speed $v$ relative to the disc, so relative to the Earth his tangential velocity is $R\omega - v$.

$$L_z = I\omega + mR(R\omega - v) = 0 \quad\Rightarrow\quad (I + mR^{2})\omega = mvR.$$

<div class="notebook-yellow-box" markdown="1">

$$\omega = \frac{2mv}{(M+2m)R} \quad (\text{counterclockwise}).$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-42/' | relative_url }}">&larr; p.&nbsp;42</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-44/' | relative_url }}">p.&nbsp;44 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-43/' | relative_url }}">Scan p.&nbsp;43</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
