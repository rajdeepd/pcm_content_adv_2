---
layout: default
title: "Typed p. 2"
notes_page: 2
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=2 total=29 first=1 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="notebook-date">Wedge and block, continued</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

$\theta = 37^{\circ}$, so $\sin\theta = 3/5$ and $\cos\theta = 4/5$. Take the incoming horizontal momentum as $mu\sin\theta = 6$.

{% include pcm_phyph2_figure.html scan="p02_fig01.png" drawn="p02_fig01.svg" alt="Block on the wedge with incoming momentum components 6 horizontal and 8 vertical" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images" width=48 %}

Along $x$, with the wedge's speed $v_1 = 2\,\mathrm{m\,s^{-1}}$:

$$mu\sin\theta = Mv_1 - mv_x.$$

$$6 = 4\times 2 - mv_x \implies v_x = 2\,\mathrm{m\,s^{-1}}.$$

Vertical momentum is not conserved, so use the impulse–momentum theorem. For the wedge the normal impulse $J_N$ satisfies

{% include pcm_phyph2_figure.html scan="p02_fig02.png" drawn="p02_fig02.svg" alt="Normal impulse JN on the wedge, resolved into JN sin theta and JN cos theta" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/images" width=48 %}

$$J_N\sin\theta = Mv_1, \qquad J_N\times\frac{3}{5} = 8, \qquad J_N = \frac{40}{3}.$$

The ground impulse balances the vertical part of $J_N$, so the wedge does not accelerate vertically:

$$J_{\mathrm{ground}} = J_N\cos\theta.$$

For the block, along the normal:

$$J_N\cos\theta = mv_y - (-mu\cos\theta)$$

$$\frac{40}{3}\times\frac{4}{5} = v_y + 10\times\frac{4}{5} = v_y + 8$$

$$\frac{32}{3} = v_y + 8, \qquad v_y = \frac{8}{3}\,\mathrm{m\,s^{-1}}.$$

<div class="notebook-yellow-box" markdown="1">

$$e = -\frac{(v_x+v_1)\sin\theta + v_y\cos\theta}{u} = \frac{68}{150} = 0.453.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-1/' | relative_url }}">&larr; p.&nbsp;1</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-3/' | relative_url }}">p.&nbsp;3 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-2/' | relative_url }}">Scan p.&nbsp;2</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
