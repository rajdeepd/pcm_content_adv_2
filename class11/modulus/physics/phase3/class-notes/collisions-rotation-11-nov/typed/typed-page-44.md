---
layout: default
title: "Typed p. 44"
description: "Elastic collision with a hinged rod"
notes_page: 44
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---

{% include pcm_phys_classnotes_typed_nav.html page=44 total=46 first=37 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Elastic hit on a hinged rod
{: .notebook-manuscript-heading}

A uniform rod of mass $m$ and length $\ell$ hangs vertically from a fixed hinge $A$. A particle of mass $m$ and speed $u$ hits the free end $B$ horizontally. The collision is elastic ($e = 1$). Find the particle's velocity $v$ just after impact, the rod's angular speed $\omega$, and, on the next page, the hinge reaction.

![Particle striking the lower end of a rod hinged at the top](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images/p44-hinged-rod.svg){: style="width:100%;max-width:640px;display:block;margin:0.75rem auto;"}

Linear momentum of the rod plus particle is not conserved: the hinge delivers an impulse. Angular momentum about $A$ is conserved. With the positive sense to the right,

$$I_A = \frac{m\ell^{2}}{3}, \qquad mu\ell = I_A\omega + mv\ell.$$

$$u = \frac{\ell\omega}{3} + v. \tag{1}$$

The separation speed at $B$ is $\ell\omega - v$, so

$$e = \frac{\ell\omega - v}{u} = 1 \quad\Rightarrow\quad \ell\omega - v = u. \tag{2}$$

From (2), $v = \ell\omega - u$. Put that into (1):

$$u = \frac{\ell\omega}{3} + \ell\omega - u = \frac{4\ell\omega}{3} - u, \qquad \ell\omega = \frac{3u}{2}.$$

<div class="notebook-yellow-box" markdown="1">

$$v = \frac{u}{2} \text{ to the right}, \qquad \omega = \frac{3u}{2\ell} \text{ counterclockwise}.$$

</div>

The hinge reaction is on the next page.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-43/' | relative_url }}">&larr; p.&nbsp;43</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-45/' | relative_url }}">p.&nbsp;45 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-44/' | relative_url }}">Scan p.&nbsp;44</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
