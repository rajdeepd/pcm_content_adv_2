---
layout: default
title: "Typed p. 12"
notes_page: 12
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=12 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Deformation and restoration impulses
{: .notebook-manuscript-heading}

$J_{D}$ $\rightarrow$ deformation impulse

$J_{R}$ $\rightarrow$ restoration impulse

$$
J_{D}=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(u_{2}-u_{1}),\qquad
J_{R}=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(v_{2}-v_{1})
$$

$$
e=\frac{J_{R}}{J_{D}}=\frac{v_{2}-v_{1}}{u_{2}-u_{1}}
$$

<div class="notebook-yellow-box" markdown="1">

The notes take the approach as $u_{2}-u_{1}$. The usual form (both velocities to the right, $u_{1}\gt u_{2}$) is

$$
e=\frac{J_{R}}{J_{D}}=\frac{v_{2}-v_{1}}{u_{1}-u_{2}},
$$

with $J_{D}=\dfrac{m_{1}m_{2}}{m_{1}+m_{2}}(u_{1}-u_{2})$ as on the previous page, so both impulses come out positive.

</div>

<div class="notebook-yellow-box" markdown="1">

$$
\mathrm{KE}=\frac{J_{D}^{2}}{2}\left(\frac{1}{m_{1}}+\frac{1}{m_{2}}\right)
$$

$$
\mathrm{KE}=\frac{J_{R}^{2}}{2}\left(\frac{1}{m_{1}}+\frac{1}{m_{2}}\right)
$$

</div>

$$
\mathrm{KE}_{m}=\frac12\frac{m_{1}m_{2}}{m_{1}+m_{2}}u_{\mathrm{r}}^{2}(1-e^{2})
$$

**Net impulse during the collision**

$$
J=J_{D}+J_{R}=J_{D}+eJ_{D}=(1+e)J_{D}
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-12/' | relative_url }}">Scan p.&nbsp;12</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-11/' | relative_url }}">&larr; Typed p.&nbsp;11</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-13/' | relative_url }}">Typed p.&nbsp;13 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
