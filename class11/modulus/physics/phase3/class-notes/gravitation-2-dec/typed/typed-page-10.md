---
layout: default
title: "Typed p. 10"
notes_page: 10
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=10 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=false toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Field due to a uniform ring of mass $M$ and radius $R$ at a point on the axial line
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p10_fig01.png" drawn="p10_fig01.svg" alt="Uniform ring of mass M and radius R; axial point P at distance x; elements dm at top and bottom contribute dE at angle theta; distance from P to element is r" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=72 %}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Derivation
{: .notebook-manuscript-heading}

$$E = \int dE\cos\theta$$

but

$$dE = \frac{G(dm)}{r^{2}}$$

$$E = \int \frac{G(dm)}{r^{2}}\cdot\cos\theta$$

$$= \frac{G\cos\theta}{r^{2}}\int_{0}^{M} dm$$

$$= \frac{GM\cos\theta}{r^{2}} = \frac{GMx}{r^{3}}$$

<div class="notebook-yellow-box" markdown="1">

$$E = \frac{GMx}{(x^{2} + R^{2})^{3/2}}$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-11/' | relative_url }}">p.&nbsp;11 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-10/' | relative_url }}">Scan p.&nbsp;10</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
