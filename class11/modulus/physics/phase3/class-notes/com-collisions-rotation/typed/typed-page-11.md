---
layout: default
title: "Typed p. 11"
notes_page: 11
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=11 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="notebook-date">3 Oct</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Two-body collision
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p11_fig01_collision.png" drawn="p11_fig01_collision.svg" alt="Blocks m1 and m2 before collision with speeds u1, u2 and after hitting with speeds v1, v2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=72 %}

$F_{\mathrm{ext}}$ on the system along the line of impact is $0$, so momentum of the system is conserved along the line of impact.

$$
m_{1}u_{1}+m_{2}u_{2}=m_{1}v_{1}+m_{2}v_{2}
$$

$$
\Rightarrow\quad \tfrac12 m_{1}u_{1}^{2}+\tfrac12 m_{2}u_{2}^{2}=\tfrac12 m_{1}v_{1}^{2}+\tfrac12 m_{2}v_{2}^{2}
\quad\text{(elastic collision)}
$$

Coefficient of restitution

$$
e=\frac{v_{2}-v_{1}}{u_{1}+u_{2}}
$$

- for elastic collision, $e=1$
- for inelastic collision, $e\lt 1$

<div class="notebook-yellow-box" markdown="1">

The notes write the denominator as $u_{1}+u_{2}$. Relative speed of approach is $u_{1}-u_{2}$ (both rightward, $u_{1}\gt u_{2}$), so

$$
e=\frac{v_{2}-v_{1}}{u_{1}-u_{2}}.
$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Deformation phase and relaxation / restitution phase
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p11_fig02_phases.png" drawn="p11_fig02_phases.svg" alt="Approach at u1 greater than u2, common speed v at maximum compression, then separation at v1 and v2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=72 %}

$u_{1}\gt u_{2}$. $J_{D}$ is the deformation impulse.

$$
v=\frac{m_{1}u_{1}+m_{2}u_{2}}{m_{1}+m_{2}}
$$

$$
m_{1}u_{1}-J_{D}=m_{1}v,\qquad m_{2}u_{2}+J_{D}=m_{2}v
$$

$$
\Rightarrow\quad J_{D}=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(u_{1}-u_{2})
$$

$$
m_{1}v-J_{R}=m_{1}v_{1},\qquad m_{2}v+J_{R}=m_{2}v_{2}
$$

$$
\Rightarrow\quad J_{R}=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(v_{2}-v_{1})
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-11/' | relative_url }}">Scan p.&nbsp;11</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-10/' | relative_url }}">&larr; Typed p.&nbsp;10</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-12/' | relative_url }}">Typed p.&nbsp;12 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
