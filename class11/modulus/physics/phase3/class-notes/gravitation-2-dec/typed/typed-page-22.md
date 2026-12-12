---
layout: default
title: "Typed p. 22"
notes_page: 22
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=22 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=false toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Potential at a point
{: .notebook-manuscript-heading}

Potential at a point means that it is the potential possessed by a unit mass at that point.

### Due to group of point masses
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p22_fig01.png" drawn="p22_fig01.svg" alt="Four point masses m1–m4 at distances r1–r4 from point P" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=58 %}

$$V = V_1 + V_2 + V_3 + V_4$$

$$V = -\frac{G m_1}{r_1} - \frac{G m_2}{r_2} - \frac{G m_3}{r_3} - \frac{G m_4}{r_4}$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Find field &amp; potential at centroid $P$
{: .notebook-manuscript-heading}

Equilateral triangle of side $a$ with mass $m$ at each vertex.

{% include pcm_phyph2_figure.html scan="p22_fig02.png" drawn="p22_fig02.svg" alt="Equilateral triangle of side a with masses m at vertices; field arrows E from centroid P toward each mass" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=52 %}

**Sol.**

$$E = 0$$

$$V = 3 V_1 = 3\left[-\frac{G m}{R}\right] = \frac{-3 G m}{(a/\sqrt{3})} = \frac{-3\sqrt{3}\, G m}{a}$$

<span class="ms-label-violet">★</span> Field can be zero but potential need not be zero.

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Potential due to continuous mass distribution
{: .notebook-manuscript-heading}

**1) Ring**

{% include pcm_phyph2_figure.html scan="p22_fig03.png" drawn="p22_fig03.svg" alt="Ring of mass M and radius R; axial point at distance x; element dm at distance r from the point" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=58 %}

$$\int \mathrm{d}V = -\int_0^{M} \frac{G\,(\mathrm{d}m)}{r}$$

<div class="notebook-yellow-box" markdown="1">

$$V = \frac{-G M}{r} = \frac{-G M}{\sqrt{x^2 + R^2}}$$

</div>

At $x = 0$,

$$V = \frac{-G M}{R}$$

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-23/' | relative_url }}">p.&nbsp;23 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-22/' | relative_url }}">Scan p.&nbsp;22</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
