---
layout: default
title: "Typed p. 3"
notes_page: 3
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=3 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Solid cone
{: .notebook-manuscript-heading}

For volume take $\mathrm{d}y$, not $\mathrm{d}\ell$. A disc of thickness $\mathrm{d}y$ at height $y$ from the apex has radius $r=(R/H)y$.

{% include pcm_phyph2_figure.html scan="p03_fig01_solid_cone.png" drawn="p03_fig01_solid_cone.svg" alt="Solid cone with a disc slice of thickness dy and radius r" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

Mass of the cone is $\tfrac{1}{3}\pi R^{2}H\rho$. Then

$$
y_{\mathrm{cm}} = \frac{\int (\mathrm{d}m)\,y}{\int \mathrm{d}m} = \frac{\int \rho\pi r^{2}\,\mathrm{d}y\cdot y}{\rho\cdot\tfrac{1}{3}\pi R^{2}H} = \frac{3}{R^{2}H}\int r^{2} y\,\mathrm{d}y
$$

With $r=(R/H)y$,

$$
y_{\mathrm{cm}} = \frac{3}{H^{3}}\int_{0}^{H} y^{3}\,\mathrm{d}y = \frac{3}{H^{3}}\left[\frac{y^{4}}{4}\right]_{0}^{H} = \frac{3H}{4}
$$

{% include pcm_phyph2_figure.html scan="p03_fig02_solid_result.png" drawn="p03_fig02_solid_result.svg" alt="Solid cone with CM marked at 3H/4 from the apex" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

<div class="notebook-yellow-box" markdown="1">

$$
y_{\mathrm{cm}} = \frac{3H}{4}
$$

from the **apex**, along the axis (equivalently $H/4$ from the base).

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-3/' | relative_url }}">Scan p.&nbsp;3</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-2/' | relative_url }}">&larr; Typed p.&nbsp;2</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-4/' | relative_url }}">Typed p.&nbsp;4 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
