---
layout: default
title: "Typed p. 21"
notes_page: 21
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=21 total=29 first=1 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Power of the force at $B$
{: .notebook-manuscript-heading}

$$P = \tau\omega = (F\ell)(\alpha t) = F\ell\left(\frac{3F}{m\ell}\right)t.$$

<div class="notebook-yellow-box" markdown="1">

$$P = \frac{3F^{2}t}{m}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Rod toppling onto the floor
{: .notebook-manuscript-heading}

The rod stands upright and falls, rotating about its lower end. Find the work done, until it is on the floor, by

{% include pcm_phyph2_figure.html scan="p21_fig01.png" alt="Upright rod of mass m and length l falling through an angle d theta, weight mg at the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images" width=48 %}

1. gravity,
2. the normal force,
3. friction.

$$W_g = \int_{0}^{\pi/2} mg\left(\frac{\ell}{2}\sin\theta\right)\mathrm{d}\theta = \frac{mg\ell}{2}\int_{0}^{\pi/2}\sin\theta\,\mathrm{d}\theta$$

$$= \frac{mg\ell}{2}\left[-\cos\theta\right]_{0}^{\pi/2} = \frac{mg\ell}{2}.$$

(b) and (c) are zero: the torque of the normal and of friction about the axis at the contact is zero.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-20/' | relative_url }}">&larr; p.&nbsp;20</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-22/' | relative_url }}">p.&nbsp;22 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-21/' | relative_url }}">Scan p.&nbsp;21</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
