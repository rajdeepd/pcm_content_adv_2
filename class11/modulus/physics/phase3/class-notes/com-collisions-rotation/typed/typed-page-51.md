---
layout: default
title: "Typed p. 51"
notes_page: 51
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=51 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Moment of inertia of combined mass
{: .notebook-manuscript-heading}

Saturday 31/10/26. Each piece below has mass $m$. The axis is perpendicular to the drawing, through the marked centre.

**(a)** A rod, a plate and a ring. The sheet sets $\ell=2R$.

{% include pcm_phyph2_figure.html scan="p51_fig01_combined.png" drawn="p51_fig01_combined.svg" alt="Rod of length l on a plate, above a ring of radius R" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

The rod’s own term is $m\ell^{2}/12$. Shifting the axis to O adds $m(2R)^{2}=4mR^{2}$:

$$I_{1}=4mR^{2}+\frac{m\ell^{2}}{12}.$$

With $\ell=2R$,

$$\frac{m\ell^{2}}{12}=\frac{m(2R)^{2}}{12}=\frac{mR^{2}}{3},$$

so $I_{1}=4mR^{2}+mR^{2}/3$. The plate and the ring are written

$$I_{2}=mR^{2},\qquad I_{3}=\frac{mR^{2}}{2}.$$

$$I=I_{1}+I_{2}+I_{3}=4mR^{2}+\frac{mR^{2}}{3}+mR^{2}+\frac{mR^{2}}{2}=\frac{24+2+6+3}{6}\,mR^{2}=\frac{35}{6}\,mR^{2}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{35}{6}\,mR^{2}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Rods at $60^{\circ}$
{: .notebook-manuscript-heading}

**(b)** Two rods of length $\ell$ stand at $60^{\circ}$ to the horizontal rod. That horizontal rod lies on the axis, so its own $I$ is $0$.

{% include pcm_phyph2_figure.html scan="p51_fig02_rods60.png" drawn="p51_fig02_rods60.svg" alt="Two rods at 60 degrees to a horizontal rod" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

From the inclined-rod result on p.&nbsp;50, a rod at angle $\theta$ to a centre-of-mass axis has $I=(m\ell^{2}/12)\sin^{2}\theta$. Here $\sin 60^{\circ}=\sqrt{3}/2$, so $\sin^{2}60^{\circ}=3/4$. Each slanted rod contributes the same amount:

$$I=2\times\frac{m\ell^{2}}{12}\times\frac{3}{4}=\frac{m\ell^{2}}{8}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{m\ell^{2}}{8}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Disc with a portion removed
{: .notebook-manuscript-heading}

**(c)** A disc of radius $R$ has a circular hole of radius $r=R/2$. The rim of the hole passes through the centre of the disc, so the hole’s centre is $R/2$ from O.

{% include pcm_phyph2_figure.html scan="p51_fig03_hole.png" drawn="p51_fig03_hole.svg" alt="Disc of radius R with a hole of radius r whose edge passes through the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=40 %}

Area scales as radius squared, so the removed mass is $m/4$.

The full disc about O is $mR^{2}/2$. The hole’s own spin about its centre is

$$\frac{1}{2}\left(\frac{m}{4}\right)\left(\frac{R}{2}\right)^{2}=\frac{mR^{2}}{32}.$$

$$\frac{mR^{2}}{2}-\frac{mR^{2}}{32}=\frac{15mR^{2}}{32}.$$

<div class="notebook-yellow-box" markdown="1">

$$\dfrac{15mR^{2}}{32}.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-51/' | relative_url }}">Scan p.&nbsp;51</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-50/' | relative_url }}">&larr; Typed p.&nbsp;50</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-52/' | relative_url }}">Typed p.&nbsp;52 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
