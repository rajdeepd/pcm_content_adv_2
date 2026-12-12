---
layout: default
title: "Typed p. 7"
notes_page: 7
parent: Typed pages
grand_parent: "Gravitation — 2 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=7 total=39 first=1 title="Gravitation — 2 Dec" base="/class11/modulus/physics/phase3/class-notes/gravitation-2-dec" cleaned=true toc="phys_classnotes_ph3_dec2_toc" toc_book="phys-ph3-dec2" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Gravitational field due to a uniform rod
{: .notebook-manuscript-heading}

**Q.** Rod $AB$ having mass density $\lambda$ subtends angle $\theta$ above and below the perpendicular from the origin. Find the field at $P$.

{% include pcm_phyph2_figure.html scan="p07_fig01.png" drawn="p07_fig01.svg" alt="Vertical rod AB with linear density lambda; point P at perpendicular distance x from centre O; rod subtends angle theta above and below" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=48 %}

**Sol.**

- Consider the rod as a collection of point masses.
- Each point mass contributes to the resultant field at point $P$.
- Consider one such element at a distance $l$ from the origin. The field due to this element at $P$ is $dE$.
- The components of this vector are $dE_{x}$ and $dE_{y}$ as shown.
- Integrating each component separately gives the total field at $P$.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Element and geometry
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p07_fig02.png" drawn="p07_fig02.svg" alt="Rod element dm of length dl at height l; distance r to P at angle alpha; components dEx and dEy at P" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/images" width=58 %}

<div class="notebook-yellow-box" markdown="1">

$$E = \int (dE)_{x} = \int_{-\theta}^{\theta} dE\cos\alpha$$

</div>

but

$$dE = \frac{G(dm)}{r^{2}} \qquad\text{--- (1)}$$

$$dm = \lambda\,dl,\qquad x\tan\alpha = l$$

$$\Rightarrow r^{2} = l^{2} + x^{2}$$

$$\Rightarrow r^{2} = x^{2}\tan^{2}\alpha + x^{2} = x^{2}\bigl[1 + \tan^{2}\alpha\bigr]$$

$$\Rightarrow r^{2} = x^{2}\sec^{2}\alpha \qquad\text{--- (3)}$$

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/typed/typed-page-8/' | relative_url }}">p.&nbsp;8 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/gravitation-2-dec/scan/scan-page-7/' | relative_url }}">Scan p.&nbsp;7</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
