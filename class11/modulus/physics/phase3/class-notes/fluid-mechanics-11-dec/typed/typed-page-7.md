---
layout: default
title: "Typed p. 7"
notes_page: 7
parent: Typed pages
grand_parent: "Fluid Mechanics — 11 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=7 total=19 first=1 title="Fluid Mechanics — 11 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec" cleaned=true toc="phys_classnotes_ph3_dec11_scan_toc" toc_book="phys-ph3-dec11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Force and torque on a vertical wall
{: .notebook-manuscript-heading}

10 Dec. Liquid stands against a vertical wall of horizontal width $L$. A strip of height $dy$ lies at depth $y$.

{% include pcm_phyph2_figure.html scan="p07_fig01.png" drawn="p07_fig01.svg" alt="Vertical wall with liquid on one side and a horizontal strip of height dy at depth y, carrying a horizontal force dF" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images" width=70 %}

**(i)** Force on the wall.

$$\int dF = (\rho g y)(L\, dy)$$

<div class="notebook-yellow-box" markdown="1">

$$F = \frac{\rho g L h^2}{2}$$

</div>

<details class="notebook-explain" markdown="1">
<summary>Why $F = \rho g L h^{2}/2$</summary>
<div class="notebook-explain-body" markdown="1">

The wall is vertical, of height $h$ and horizontal width $L$. Liquid of density $\rho$ stands against it. $y$ is measured **downward from the surface**, so $y = 0$ at the top and $y = h$ at the bottom.

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images/p07_explain_wall.svg" alt="Vertical wall of height h. A strip of width L and height dy sits at depth y below the surface, with dF toward the wall." style="width:420px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

### Pressure at depth $y$

Gauge pressure at depth $y$ is the pressure due to the liquid alone:

$$P = \rho g y$$

It increases linearly with depth.

### Force on a thin strip

A thin horizontal strip at depth $y$ has height $dy$, width $L$, and area $dA = L\,dy$.

$$dF = P \cdot dA = (\rho g y)(L\,dy)$$

That is the integral written on this page. Each strip feels a force equal to its pressure times its area.

### Add the strips

$$F = \int_0^h dF = \int_0^h \rho g y \cdot L\,dy = \rho g L \int_0^h y\,dy$$

$$\int_0^h y\,dy = \left[\frac{y^2}{2}\right]_0^h = \frac{h^2}{2}$$

<div class="notebook-yellow-box" markdown="1">

$$F = \frac{\rho g L h^2}{2}$$

</div>

### Why $h^2$, not $h$

Pressure itself increases with $y$. The force on a strip grows with depth, $dF \propto y\,dy$, so the total is proportional to $h^2$. A uniform pressure would give $F = P \cdot Lh$, proportional to $h$.

| Quantity | Expression |
| --- | --- |
| Pressure at depth $y$ | $\rho g y$ |
| Strip area | $L\,dy$ |
| Strip force | $\rho g y \cdot L\,dy$ |
| Total force on the wall | $\dfrac{\rho g L h^2}{2}$ |

<p class="pcm-explain-source">Additional. The two lines are the ones on this page (10 Dec). The steps between them are filled in here.</p>

</div>
</details>

**(ii)** Torque on the wall, about the bottom. The sheet uses $c$ for the torque, with moment arm $(h - y)$.

$$\int_0^{h} dc = \int_0^{h} (dF)(h - y) = \int_0^{h} (\rho g y\, L\, dy)(h - y)$$

<div class="notebook-yellow-box" markdown="1">

$$c = \frac{\rho g L h^3}{6}$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-6/' | relative_url }}">← p.&nbsp;6</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-8/' | relative_url }}">p.&nbsp;8 →</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/scan/scan-page-7/' | relative_url }}">Scan p.&nbsp;7</a></p>
