---
layout: default
title: "Typed p. 31"
notes_page: 31
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=31 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Perpendicular axes theorem
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p31_fig01_perp_axes.png" drawn="p31_fig01_perp_axes.svg" alt="Planar body in the xy-plane with z perpendicular through O" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

$$
I_{x}=\int(\mathrm{d}m)\,(y^{2}+z^{2}),\qquad
I_{y}=\int(\mathrm{d}m)\,(z^{2}+x^{2}),\qquad
I_{z}=\int(\mathrm{d}m)\,(x^{2}+y^{2})
$$

$$
I_{x}+I_{y}=\int(\mathrm{d}m)\,(x^{2}+y^{2}+2z^{2})=I_{z}+2\int(\mathrm{d}m)\,z^{2}
$$

Suppose the body is planar and lies entirely in the $xy$ plane. Then $z=0$ for all points, so

<div class="notebook-yellow-box" markdown="1">

$$
I_{x}+I_{y}=I_{z}
$$

</div>

For a planar object, the sum of the moments of inertia about two perpendicular axes within the plane equals the moment of inertia about a third axis passing through their intersection and perpendicular to the plane.

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-31/' | relative_url }}">Scan p.&nbsp;31</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-30/' | relative_url }}">&larr; Typed p.&nbsp;30</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-32/' | relative_url }}">Typed p.&nbsp;32 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
