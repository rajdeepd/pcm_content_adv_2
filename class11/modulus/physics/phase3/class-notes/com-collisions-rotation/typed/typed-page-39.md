---
layout: default
title: "Typed p. 39"
notes_page: 39
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=39 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="notebook-date">27 Oct</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Rod, rope and hinge friction
{: .notebook-manuscript-heading}

**Q.** The rod is at rest. Find the friction and the tension acting on the rod.

{% include pcm_phyph2_figure.html scan="p39_fig01_rod_rope.png" drawn="p39_fig01_rod_rope.svg" alt="Horizontal rod of mass m hinged at a rough wall, held by a rope at angle theta" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Sol.
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p39_fig02_fbd.png" drawn="p39_fig02_fbd.svg" alt="FBD of the rod: hinge normal N, friction f, tension T and its components, weight mg" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=64 %}

$$
N-T\cos\theta=0
$$

$$
T\sin\theta=mg
$$

Torque about the hinge:

$$
mg\,\tfrac{\ell}{2}\,(-\hat{k})+T\sin\theta\,(\ell)\,(\hat{k})=0
$$

$$
\Rightarrow\quad T=\frac{mg}{2\sin\theta}
$$

$$
f=mg-T\sin\theta
$$

<div class="notebook-yellow-box" markdown="1">

The line $T\sin\theta=mg$ next to the FBD omits the hinge friction. Vertical equilibrium is $f+T\sin\theta=mg$, which is why the last line is $f=mg-T\sin\theta$. With the torque result, $T\sin\theta=mg/2$ and $f=mg/2$.

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-39/' | relative_url }}">Scan p.&nbsp;39</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-38/' | relative_url }}">&larr; Typed p.&nbsp;38</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-40/' | relative_url }}">Typed p.&nbsp;40 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
