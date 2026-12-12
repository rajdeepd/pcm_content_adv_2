---
layout: default
title: "Typed p. 11"
notes_page: 11
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=11 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=true toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Special case
{: .notebook-manuscript-heading}

**i)** $x \gg R$

$$E = \frac{GMx}{(x^2)^{3/2}} = \frac{GMx}{x^3} = \frac{GM}{x^2} \qquad \left(E \propto \frac{1}{x^2}\right)$$

The ring behaves as a point mass.

{% include pcm_phyph2_figure.html scan="p11_fig01.png" drawn="p11_fig01.svg" alt="Ring of mass M and radius R with field point P far along the axis at distance x much greater than R" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=72 %}

**ii)** $x \ll R$

$$E = \frac{GMx}{R^3} \qquad \left(E \propto x\right)$$

{% include pcm_phyph2_figure.html scan="p11_fig02.png" drawn="p11_fig02.svg" alt="Ring of mass M with field point P close to the centre along the axis, x much less than R" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=62 %}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Distance at which field is maximum
{: .notebook-manuscript-heading}

In this case find distance at which field is maximum, $x_{\max}$; find that maximum field.

$$E = \frac{GMx}{(x^2 + R^2)^{3/2}}$$

Let $u := x$, $\quad v := (x^2 + R^2)^{3/2}$.

$$\frac{\mathrm{d}u}{\mathrm{d}x} = 1$$

$$\frac{\mathrm{d}v}{\mathrm{d}x} = \frac{3}{2}(x^2 + R^2)^{1/2}(2x) = 3x(x^2 + R^2)^{1/2}$$

$$\frac{\mathrm{d}E}{\mathrm{d}x} = GM\left[\frac{(x^2 + R^2)^{3/2}(1) - x\cdot 3x(x^2 + R^2)^{1/2}}{(x^2 + R^2)^3}\right]$$

Set $\mathrm{d}E/\mathrm{d}x = 0$:

$$\Rightarrow\quad x^2 + R^2 - 3x^2 = 0$$

$$2x^2 = R^2$$

<div class="notebook-yellow-box" markdown="1">

$$x = \pm \frac{R}{\sqrt{2}}$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-12/' | relative_url }}">p.&nbsp;12 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-11/' | relative_url }}">Scan p.&nbsp;11</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
