---
layout: default
title: "Typed p. 45"
description: "Hinged rod: reaction and the inelastic case"
notes_page: 45
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=45 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Hinge reaction, elastic case
{: .notebook-manuscript-heading}

The rod is the same one as on the previous page, and the elastic results stand:

$$\omega = \frac{3u}{2\ell}, \qquad v = \frac{u}{2}.$$

Just after impact the centre of mass moves in a circle of radius $\ell/2$, so it needs an inward (here upward) resultant

$$N_{\mathrm{radial}} = m\omega^{2}\frac{\ell}{2} = m\left(\frac{3u}{2\ell}\right)^{2}\frac{\ell}{2} = \frac{9mu^{2}}{8\ell}.$$

With weight included, the upward hinge force is $H = mg + 9mu^{2}/(8\ell)$. If weight is left out of this instant, $H = N_{\mathrm{radial}}$.

![Impulse diagram on the rod: hinge impulse Jh at A and contact impulse J at B](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p45-impulse.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

During the short impact the particle's change of momentum is to the left,

$$J = m(u-v) = m\left(u-\frac{u}{2}\right) = \frac{mu}{2}.$$

The contact impulse on the rod, at $B$, is therefore $mu/2$ to the right. The centre of mass ends at horizontal speed

$$v_{\mathrm{CM}} = \omega\frac{\ell}{2} = \frac{3u}{4}.$$

Horizontal impulse on the rod, with the hinge impulse $J_h$ to the right:

$$J_h + \frac{mu}{2} = m\frac{3u}{4}.$$

<div class="notebook-yellow-box" markdown="1">

$$J_h = \frac{mu}{4} \text{ to the right}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Perfectly inelastic case
{: .notebook-manuscript-heading}

Now $e = 0$: the particle sticks at $B$. Let $v$ be the common horizontal speed of $B$ and the particle, and $\omega$ the angular speed of the rod. Then $v = \ell\omega$, and angular momentum about $A$ still gives the elastic-case relation with this new $v$:

$$u = \frac{\ell\omega}{3} + v = \frac{\ell\omega}{3} + \ell\omega = \frac{4\ell\omega}{3}.$$

<div class="notebook-yellow-box" markdown="1">

$$\omega = \frac{3u}{4\ell}, \qquad v = \frac{3u}{4}.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-44/' | relative_url }}">&larr; p.&nbsp;44</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-46/' | relative_url }}">p.&nbsp;46 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-45/' | relative_url }}">Scan p.&nbsp;45</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
