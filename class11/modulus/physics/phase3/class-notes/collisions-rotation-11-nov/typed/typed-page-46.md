---
layout: default
title: "Typed p. 46"
description: "Inelastic rod collision: hinge reaction"
notes_page: 46
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=46 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Inelastic case: hinge force and hinge impulse
{: .notebook-manuscript-heading}

The particle of mass $m$ sticks to end $B$. The rod has mass $m$ and length $\ell$, so the combined body has mass $2m$. From the previous page,

$$\omega = \frac{3u}{4\ell}, \qquad v_B = \frac{3u}{4}.$$

The centre of mass of rod plus particle lies a distance

$$r_{\mathrm{CM}} = \frac{m(\ell/2) + m\ell}{2m} = \frac{3\ell}{4}$$

below the hinge.

![Hinged rod with a particle stuck at the bottom, and the combined centre of mass at 3l/4](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p46-combined.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

That centre moves in a circle, so the inward resultant is

$$N_{\mathrm{radial}} = (2m)\omega^{2} r_{\mathrm{CM}} = 2m\left(\frac{3u}{4\ell}\right)^{2}\frac{3\ell}{4} = \frac{27mu^{2}}{32\ell}.$$

<div class="notebook-yellow-box" markdown="1">

$$H = 2mg + \frac{27mu^{2}}{32\ell}.$$

</div>

If weight is omitted at this instant, $H = N_{\mathrm{radial}}$.

For the horizontal impulse, take the right as positive. Before impact $p_i = mu$. Afterwards

$$v_{\mathrm{CM}} = \omega r_{\mathrm{CM}} = \frac{3u}{4\ell}\cdot\frac{3\ell}{4} = \frac{9u}{16}, \qquad p_f = (2m)v_{\mathrm{CM}} = \frac{9mu}{8}.$$

$$J_h = p_f - p_i = \frac{9mu}{8} - mu.$$

The same impulse is $J_h = 2m(3\ell\omega/4 - u/2)$.

<div class="notebook-yellow-box" markdown="1">

$$J_h = \frac{mu}{8} \text{ to the right}.$$

</div>

<div class="info-card" markdown="1">

$J_h$ is an impulse, in newton-seconds. $H$ and $N_{\mathrm{radial}}$ are forces, in newtons.

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-45/' | relative_url }}">&larr; p.&nbsp;45</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-46/' | relative_url }}">Scan p.&nbsp;46</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
