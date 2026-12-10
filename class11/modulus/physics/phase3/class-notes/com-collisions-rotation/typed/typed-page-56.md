---
layout: default
title: "Typed p. 56"
notes_page: 56
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=56 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Solid cone about its axis
{: .notebook-manuscript-heading}

**3 Nov**

→ Solid cone of mass $M$, base radius is $R$, find moment of inertia.

{% include pcm_phyph2_figure.html scan="p56_fig01_cone.png" drawn="p56_fig01_cone.svg" alt="Solid cone of base radius R with a disc slice of radius r" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

**Sol.**

$$\mathrm{d}I=(I_{\mathrm{cm}})_{\parallel}+\frac{1}{2}(\mathrm{d}m)\,r^{2}$$

where $\mathrm{d}m=\rho\,(\pi r^{2}\,\mathrm{d}y)$

$$\Rightarrow \mathrm{d}I=\frac{1}{2}\bigl(\rho\,\pi r^{2}\,\mathrm{d}y\bigr)\,r^{2}$$

$$\int_{0}^{H}\mathrm{d}I=\int_{0}^{R}\frac{1}{2}\bigl(\rho\,\pi r^{2}\,\mathrm{d}y\bigr)\,r^{2}$$

$$\rho=\frac{M}{\tfrac{1}{3}\pi R^{2}H}\qquad \tan\theta=\frac{R}{H}\qquad \tan\theta=\frac{r}{y}\qquad \mathrm{d}y=\frac{\mathrm{d}r}{\tan\theta}$$

$\therefore$ substitute in the equation.

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{3}{10}MR^{2}.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-56/' | relative_url }}">Scan p.&nbsp;56</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-55/' | relative_url }}">&larr; Typed p.&nbsp;55</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-57/' | relative_url }}">Typed p.&nbsp;57 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
