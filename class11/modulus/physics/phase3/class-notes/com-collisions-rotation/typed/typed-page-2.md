---
layout: default
title: "Typed p. 2"
notes_page: 2
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=2 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Solid hemisphere — result
{: .notebook-manuscript-heading}

Evaluate from $y=0$ (base) to $y=R$ (pole):

$$
y_{\mathrm{cm}} = \frac{3}{2R^{3}}\left[\frac{R^{2}y^{2}}{2}-\frac{y^{4}}{4}\right]_{0}^{R} = \frac{3}{2R^{3}}\left(\frac{R^{4}}{2}-\frac{R^{4}}{4}\right) = \frac{3}{2R^{3}}\cdot\frac{R^{4}}{4}
$$

<div class="notebook-yellow-box" markdown="1">

$$
y_{\mathrm{cm}} = \frac{3R}{8}
$$

from the centre of the base, along the axis.

</div>

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### COM of a hollow cone
{: .notebook-manuscript-heading}

$\sigma$ is the mass per unit area. Height $H$, base radius $R$, slant $L$. A ring of slant-width $\mathrm{d}\ell$ at distance $\ell$ from the apex has radius $r$.

{% include pcm_phyph2_figure.html scan="p02_fig01_hollow_cone.png" drawn="p02_fig01_hollow_cone.svg" alt="Hollow cone of height H and base radius R; ring slice of slant width d ell" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=64 %}

Similar triangles:

$$
\frac{r}{R} = \frac{y}{H} = \frac{\ell}{L}
$$

$$
y_{\mathrm{cm}} = \frac{\int (\mathrm{d}m)\,y}{M} = \frac{\int \sigma\cdot 2\pi r\,\mathrm{d}\ell\cdot y}{\sigma\pi R L} = \frac{2}{RL}\int r\, y\,\mathrm{d}\ell
$$

With $r=(R/H)y$ and $\mathrm{d}\ell=(L/H)\,\mathrm{d}y$:

$$
y_{\mathrm{cm}} = \frac{2}{H^{2}}\int_{0}^{H} y^{2}\,\mathrm{d}y = \frac{2}{H^{2}}\cdot\frac{H^{3}}{3}
$$

{% include pcm_phyph2_figure.html scan="p02_fig02_hollow_result.png" drawn="p02_fig02_hollow_result.svg" alt="Hollow cone with CM marked at 2H/3 from the apex" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

<div class="notebook-yellow-box" markdown="1">

$$
y_{\mathrm{cm}} = \frac{2H}{3}
$$

from the **apex**, along the axis.

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-2/' | relative_url }}">Scan p.&nbsp;2</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-1/' | relative_url }}">&larr; Typed p.&nbsp;1</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-3/' | relative_url }}">Typed p.&nbsp;3 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
