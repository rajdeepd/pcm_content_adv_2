---
layout: default
title: "Typed p. 9"
notes_page: 9
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=9 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=true toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### 2. Semi-infinite rod
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p09_fig01.png" drawn="p09_fig01.svg" alt="Semi-infinite vertical rod of density lambda from O upward to infinity; point P at horizontal distance x with Ex left, Ey up, and resultant E" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=52 %}

$$E_{x} = \int dE_{x} = \int_{0}^{\theta} (dE)\cos\alpha$$

$$= \frac{G\lambda}{x}\int_{0}^{\theta}\cos\alpha\,d\alpha$$

$$= \frac{G\lambda}{x}\bigl[\sin\alpha\bigr]_{0}^{\theta}$$

$$= \frac{G\lambda}{x}\sin\theta$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### $E_{y}$ component
{: .notebook-manuscript-heading}

$$E_{y} = \frac{G\lambda}{x}\int_{0}^{\theta}\sin\alpha\,d\alpha$$

$$= -\frac{G\lambda}{x}\bigl[\cos\alpha\bigr]_{0}^{\theta}$$

$$= \frac{G\lambda}{x}\bigl(1 - \cos\theta\bigr)$$

For a semi-infinite rod, $\theta$ is $90^{\circ}$.

$$\therefore E_{x} = E_{y} = \frac{G\lambda}{x}$$

<div class="notebook-yellow-box" markdown="1">

$$\vec{E} = \frac{G\lambda}{x}\bigl(-\hat{i} + \hat{j}\bigr)$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-10/' | relative_url }}">p.&nbsp;10 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-9/' | relative_url }}">Scan p.&nbsp;9</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
