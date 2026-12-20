---
layout: default
title: "Typed p. 4"
notes_page: 4
parent: Typed pages
grand_parent: "Fluid Mechanics — 11 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=4 total=19 first=1 title="Fluid Mechanics — 11 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec" cleaned=true toc="phys_classnotes_ph3_dec11_scan_toc" toc_book="phys-ph3-dec11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Immiscible liquids
{: .notebook-manuscript-heading}

**Q.** Three immiscible liquids stand in a container. Find the pressures at A, B and C.

{% include pcm_phyph2_figure.html scan="p04_fig01.png" drawn="p04_fig01.svg" alt="Three immiscible layers of densities rho1, rho2 and rho3, depths h1, h2 and h3, with points A, B and C" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images" width=42 %}

$$P_A = P_0 + \rho_1 g h_1$$

$$P_B = P_A + \rho_2 g h_2 = P_0 + \rho_1 g h_1 + \rho_2 g h_2$$

$$P_C = P_B + \rho_3 g h_3 = P_0 + \rho_1 g h_1 + \rho_2 g h_2 + \rho_3 g h_3$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Force on the base equal to the force on the wall
{: .notebook-manuscript-heading}

**Q.** An empty cylindrical vessel is filled to a height $h$. Find $h$ so that the force of the liquid on the bottom equals the force on the side wall.

{% include pcm_phyph2_figure.html scan="p04_fig02.png" drawn="p04_fig02.svg" alt="Cylinder of radius R filled to height h, with a horizontal strip at height y" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images" width=36 %}

Take $y$ as the depth. A strip at depth $y$ has pressure $\rho g y$ and area $2\pi R\, dy$.

$$\int_0^{h} (\rho g y)(2\pi R\, dy) = (\rho g h)(\pi R^2)$$

$$2\pi R \rho g \left[\frac{h^2}{2}\right] = \rho g h \,(\pi R^2)$$

<div class="notebook-yellow-box" markdown="1">

$$h = R$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-3/' | relative_url }}">← p.&nbsp;3</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-5/' | relative_url }}">p.&nbsp;5 →</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/scan/scan-page-4/' | relative_url }}">Scan p.&nbsp;4</a></p>
