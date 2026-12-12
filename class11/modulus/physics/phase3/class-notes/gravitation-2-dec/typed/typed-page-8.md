---
layout: default
title: "Typed p. 8"
notes_page: 8
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=8 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=true toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Uniform rod — completing the integral
{: .notebook-manuscript-heading}

$$\Rightarrow x\sec^{2}\alpha\,d\alpha = dl \qquad\text{--- (2)}$$

$$E = \int_{-\theta}^{\theta} \frac{G(\lambda\,dl)}{x^{2}\sec^{2}\alpha}\cdot\cos\alpha$$

$$= G\int_{-\theta}^{\theta} \frac{\lambda\,(x\sec^{2}\alpha\,d\alpha)}{x^{2}\sec^{2}\alpha}\cdot\cos\alpha$$

$$= \frac{G\lambda}{x}\int_{-\theta}^{\theta}\cos\alpha\,d\alpha$$

$$= \frac{G\lambda}{x}\bigl[\sin\alpha\bigr]_{-\theta}^{\theta}$$

$$\therefore E = \frac{G\lambda}{x}\bigl[\sin\theta - \sin(-\theta)\bigr]$$

<div class="notebook-yellow-box" markdown="1">

$$E = \frac{2G\lambda\sin\theta}{x}$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Special case — 1. Infinite rod
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p08_fig01.png" drawn="p08_fig01.svg" alt="Infinite vertical rod of density lambda; point P at distance x with theta equals 90 degrees above and below; field E toward the rod" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=48 %}

For $\theta = 90^{\circ}$:

<div class="notebook-yellow-box" markdown="1">

$$E = \frac{2G\lambda}{x}$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-9/' | relative_url }}">p.&nbsp;9 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-8/' | relative_url }}">Scan p.&nbsp;8</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
