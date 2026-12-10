---
layout: default
title: "Typed p. 1"
notes_page: 1
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=1 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="notebook-date">30 Sept</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Hemispherical shell
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p01_fig01_shell.png" drawn="p01_fig01_shell.svg" alt="Hemispherical shell of radius R; centre of mass at R/2 from the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=62 %}

<div class="notebook-yellow-box" markdown="1">

Centre of mass of a thin hemispherical **shell** of radius $R$ (from the centre of the base):

$$
y_{\mathrm{cm}} = \frac{R}{2}
$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### C.O.M. of a solid hemisphere
{: .notebook-manuscript-heading}

Take a circular slice of thickness $\mathrm{d}y$ at height $y$ from the centre. The slice radius $r$ satisfies $r^{2}+y^{2}=R^{2}$.

{% include pcm_phyph2_figure.html scan="p01_fig02_solid.png" drawn="p01_fig02_solid.svg" alt="Solid hemisphere of radius R with a disc slice of thickness dy" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

Uniform density $\rho$. Mass of the hemisphere is $\tfrac{2}{3}\pi R^{3}\rho$. Then

$$
y_{\mathrm{cm}} = \frac{\int (\mathrm{d}m)\,y}{\int \mathrm{d}m} = \frac{\int \rho\pi r^{2}\,y\,\mathrm{d}y}{\rho\cdot\tfrac{2}{3}\pi R^{3}}
$$

$$
= \frac{\rho\pi\int r^{2} y\,\mathrm{d}y}{\tfrac{2}{3}\pi R^{3}\rho} = \frac{3}{2R^{3}}\int r^{2} y\,\mathrm{d}y
$$

Put $r^{2}=R^{2}-y^{2}$:

$$
\int r^{2} y\,\mathrm{d}y = \int (R^{2}-y^{2})y\,\mathrm{d}y = \frac{R^{2}y^{2}}{2}-\frac{y^{4}}{4}
$$

so

$$
y_{\mathrm{cm}} = \frac{3}{2R^{3}}\left(\frac{R^{2}y^{2}}{2}-\frac{y^{4}}{4}\right)
$$

(the definite integral from the base to the pole is finished on the next page).

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-1/' | relative_url }}">Scan p.&nbsp;1</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-2/' | relative_url }}">Typed p.&nbsp;2 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
