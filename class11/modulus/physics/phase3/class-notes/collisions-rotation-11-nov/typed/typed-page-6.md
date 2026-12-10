---
layout: default
title: "Typed p. 6"
notes_page: 6
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=6 total=29 first=1 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Proof of the parallel-axis theorem
{: .notebook-manuscript-heading}

Origin at the centre of mass. Axis through $A$ is parallel to the axis through the centre of mass, a distance $D$ away.

{% include pcm_phyph2_figure.html scan="p06_fig01.png" drawn="p06_fig01.svg" alt="Side view of a body with parallel axes through the centre of mass O and a point A a distance D away" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images" width=88 %}

$$I_A = I_{\mathrm{cm}} + MD^{2}.$$

From the top view, with $P(x_i,y_i)$ and $A$ at $x = D$,

{% include pcm_phyph2_figure.html scan="p06_fig02.png" drawn="p06_fig02.svg" alt="Top view: particle P at (xi, yi), centre of mass at the origin, and point A a distance D along x" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images" width=70 %}

$$I_A = \sum_i m_i(AP)^{2} = \sum_i m_i\left[(x_i-D)^{2}+y_i^{2}\right]$$

$$= \sum_i m_i\left(x_i^{2}+D^{2}-2x_i D+y_i^{2}\right)$$

$$= \sum_i m_i\left(x_i^{2}+y_i^{2}\right) + D^{2}\sum_i m_i - 2D\sum_i m_i x_i.$$

The origin is the centre of mass, so $\sum m_i x_i = 0$, and $\sum m_i = M$.

<div class="notebook-yellow-box" markdown="1">

$$I_A = I_{\mathrm{cm}} + MD^{2}.$$

</div>

Hence proved.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-5/' | relative_url }}">&larr; p.&nbsp;5</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-7/' | relative_url }}">p.&nbsp;7 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-6/' | relative_url }}">Scan p.&nbsp;6</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
