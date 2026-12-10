---
layout: default
title: "Typed p. 14"
notes_page: 14
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=14 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="notebook-date">7 Oct</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Recap
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p14_fig01_recap.png" drawn="p14_fig01_recap.svg" alt="Blocks m1 and m2 with incident speeds u1 and u2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

$$
m_{1}u_{1}+m_{2}u_{2}=m_{1}v_{1}+m_{2}v_{2}\qquad\text{—(1)}
$$

$$
v_{2}-v_{1}=e(u_{1}-u_{2})\qquad\text{—(2)}
$$

{% include pcm_phyph2_figure.html scan="p14_fig02_headon.png" drawn="p14_fig02_headon.svg" alt="Head-on approach: u1 right, u2 left; after collision both to the right" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=72 %}

If $u_{2}$ is drawn leftward, taking speeds as positive,

$$
v_{2}-v_{1}=e(u_{1}+u_{2})
$$

- $e=1$ for elastic
- $e\lt 1$ for inelastic
- $e=0$ for perfectly inelastic
- $e\gt 1$ for superelastic

For an elastic collision, kinetic energy is also conserved:

$$
\tfrac12 m_{1}u_{1}^{2}+\tfrac12 m_{2}u_{2}^{2}=\tfrac12 m_{1}v_{1}^{2}+\tfrac12 m_{2}v_{2}^{2}
$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Impulse during the collision
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p14_fig03_impulse.png" drawn="p14_fig03_impulse.svg" alt="Three stages: compression impulse J, common velocity v, restoration impulse JR" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=82 %}

Compression (to a common $v$):

$$
m_{1}u_{1}-J=m_{1}v,\qquad m_{2}u_{2}+J=m_{2}v
$$

$$
v=\frac{m_{1}u_{1}+m_{2}u_{2}}{m_{1}+m_{2}},\qquad
J=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(u_{1}-u_{2})
$$

Restoration:

$$
m_{1}v-J_{R}=m_{1}v_{1},\qquad m_{2}v+J_{R}=m_{2}v_{2}
$$

$$
J_{R}=\frac{m_{1}m_{2}}{m_{1}+m_{2}}(v_{2}-v_{1})
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-14/' | relative_url }}">Scan p.&nbsp;14</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-13/' | relative_url }}">&larr; Typed p.&nbsp;13</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-15/' | relative_url }}">Typed p.&nbsp;15 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
