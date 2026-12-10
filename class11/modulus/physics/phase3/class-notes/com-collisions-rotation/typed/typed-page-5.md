---
layout: default
title: "Typed p. 5"
notes_page: 5
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=5 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Stacked blocks
{: .notebook-manuscript-heading}

HC Verma fig. 159.

{% include pcm_phyph2_figure.html scan="p05_fig01_stack.png" drawn="p05_fig01_stack.svg" alt="Four slabs of length l stacked with successive overhangs l/10; origin at the left of the bottom slab" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

Each slab has length $\ell$. Successive left edges are stepped by $\ell/10$. Masses $2m$, $2m$, $2m$, $m$ (total $7m$). Origin at the left of the leftmost slab.

**Sol.**

$$
x_{\mathrm{cm}} = \frac{2m\bigl(\tfrac{\ell}{2}\bigr)+2m\bigl(\tfrac{\ell}{2}+\tfrac{\ell}{10}\bigr)+2m\bigl(\tfrac{\ell}{2}+\tfrac{2\ell}{10}\bigr)+m\bigl(\tfrac{\ell}{2}+\tfrac{3\ell}{10}\bigr)}{7m}
$$

$$
x_{\mathrm{cm}} = \frac{\tfrac{\ell}{2}+2m\cdot\tfrac{\ell}{10}+2m\cdot\tfrac{2\ell}{10}+m\cdot\tfrac{3\ell}{10}}{7m}
$$

<div class="notebook-yellow-box" markdown="1">

The second line puts $\ell/2$ in the numerator without the $7m$ factor. Factoring the first line gives

$$
x_{\mathrm{cm}} = \frac{\ell}{2}+\frac{2m(\ell/10)+2m(2\ell/10)+m(3\ell/10)}{7m} = \frac{\ell}{2}+\frac{9\ell}{70}.
$$

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-5/' | relative_url }}">Scan p.&nbsp;5</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-4/' | relative_url }}">&larr; Typed p.&nbsp;4</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-6/' | relative_url }}">Typed p.&nbsp;6 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
