---
layout: default
title: "Typed p. 27"
notes_page: 27
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=27 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=false toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### q) $V = (2x) + (3 x^2 y)$, $\vec{E} = ?$
{: .notebook-manuscript-heading}

at $\vec{r} = 3\hat{\imath} + 4\hat{\jmath}$.

**Sol.**

$$\vec{E} = \left(-\frac{\partial V}{\partial x}\right)\hat{\imath} + \left(-\frac{\partial V}{\partial y}\right)\hat{\jmath} + \left(-\frac{\partial V}{\partial z}\right)\hat{k}$$

$$= -(2 + 6 x y)\hat{\imath} - (0 + 3 x^2)\hat{\jmath} + 0\,\hat{k}$$

$$= -\bigl[(2 + 6 x y)\hat{\imath} + 3 x^2\hat{\jmath}\bigr]$$

Putting $x = 3$, $y = 4$ from $\vec{r}$,

$$\vec{E} = -\bigl[74\hat{\imath} + 27\hat{\jmath}\bigr]$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Law of conservation of M.E.
{: .notebook-manuscript-heading}

Since gravitational is a conservative force, M.E. of any gravitational system is always a constant.

<div class="notebook-yellow-box" markdown="1">

$$M_i = M_f$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Escape velocity
{: .notebook-manuscript-heading}

**For Earth:** (from the surface)

It is the $v_{\min}$ to escape the gravitational field of the Earth.

{% include pcm_phyph2_figure.html scan="p27_fig01.png" drawn="p27_fig01.svg" alt="Earth as a circle with escape velocity ve arrow from the surface" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=36 %}

$$M_i = M_f$$

$$U_i + K_i = U_f^{0} + K_f^{0}$$

$$-\frac{G M m}{R} + \frac{1}{2} m v_e^2 = 0$$

<div class="notebook-yellow-box" markdown="1">

$$v_e \ge \sqrt{\frac{2 G M}{R}} \quad\Rightarrow\quad v_e = \sqrt{2 g R}$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-28/' | relative_url }}">p.&nbsp;28 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-27/' | relative_url }}">Scan p.&nbsp;27</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
