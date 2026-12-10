---
layout: default
title: "Typed p. 42"
notes_page: 42
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=42 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Ball falling on a wedge
{: .notebook-manuscript-heading}

**Q.** A ball of mass $m=1\,\mathrm{kg}$ falls with $u=2\,\mathrm{m/s}$ onto a wedge of mass $M=2\,\mathrm{kg}$, angle $30^{\circ}$, $e=1/2$. The wedge is initially at rest ($u=0$). Find the velocities of the wedge and the ball after the collision.

{% include pcm_phyph2_figure.html scan="p42_fig01_wedge_ball.png" drawn="p42_fig01_wedge_ball.svg" alt="Ball of 1 kg falling at 2 m/s onto a 2 kg wedge of angle 30 degrees, e=1/2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=62 %}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Sol. — conservation of $p$
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p42_fig02_after.png" drawn="p42_fig02_after.svg" alt="After collision: ball velocity components vy and vx+V at angle theta to the face" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

$$
0=mv_x-MV \qquad\Rightarrow\qquad v_x=2V \quad (1)
$$

$$
e=\frac{1}{2}=-\frac{(v_x+V)\sin\theta+v_y\cos\theta}{u\cos\theta} \quad (2)
$$

Wedge: $I\sin\theta=MV$ $\quad (3)$

Ball: $I\cos\theta=mv_y$ $\quad (4)$

Solving,

$$
v_y=0,\qquad v_x=\frac{2}{3},\qquad V=\frac{1}{3}
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-42/' | relative_url }}">Scan p.&nbsp;42</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-41/' | relative_url }}">&larr; Typed p.&nbsp;41</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-43/' | relative_url }}">Typed p.&nbsp;43 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
