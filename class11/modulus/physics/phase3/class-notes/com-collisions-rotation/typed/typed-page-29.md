---
layout: default
title: "Typed p. 29"
notes_page: 29
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=29 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### M.I. of a disc about an axis through the centre, perpendicular to the plane
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p29_fig01_disc.png" drawn="p29_fig01_disc.svg" alt="Uniform disc of mass M and radius R; axis through the centre perpendicular to the plane" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

$$
I=\int (\mathrm{d}m)\,r^{2}
=\int \frac{M\cdot 2\pi r\,\mathrm{d}r}{\pi R^{2}}\,r^{2}
=\frac{2M}{R^{2}}\left[\frac{r^{4}}{4}\right]_{0}^{R}
$$

<div class="notebook-yellow-box" markdown="1">

$$
I=\frac{MR^{2}}{2}
$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### M.I. of a uniform hollow cone about an axis through its vertex and the centre of the base
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p29_fig02_hollow_cone.png" drawn="p29_fig02_hollow_cone.svg" alt="Hollow cone with a ring slice of slant width d ell and base radius R" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

$$
I=\int (\mathrm{d}m)\,r^{2}
=M\int\frac{r^{2}\,\mathrm{d}\ell}{L}
$$

<div class="notebook-yellow-box" markdown="1">

$$
I=\frac{MR^{2}}{2}
$$

</div>

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: hollow cone about its axis — $I=\tfrac12 MR^{2}$</summary>
<div class="notebook-explain-body" markdown="1">

The scan writes $\displaystyle I=\int(\mathrm{d}m)\,r^{2}=M\int r^{2}\,\mathrm{d}\ell/L$. Here is the full build from that line.

### Setup

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p29_fig02_cone_setup.svg" alt="Hollow cone with vertex, symmetry axis, ring of radius r at slant distance ell, slant height L and base radius R." style="width:360px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

- Hollow cone = **curved lateral surface only**, no base disc.
- Mass $M$, base radius $R$, slant height $L$.
- Axis through the vertex and the centre of the base.

### Step 1 — a ring at slant distance $\ell$ from the vertex

Measure $\ell$ **along the slant**. That ring has slant width $\mathrm{d}\ell$ and radius $r$. Similar triangles give

$$\frac{r}{\ell}=\frac{R}{L}\implies r=\frac{R\ell}{L}.$$

### Step 2 — $\mathrm{d}m$ for the ring

Curved surface of the whole cone: $A=\pi RL$.

Area of the thin ring (circumference times slant width): $\mathrm{d}A=2\pi r\,\mathrm{d}\ell$.

Uniform surface, so mass scales with area:

$$\mathrm{d}m=\frac{M}{\pi RL}\cdot 2\pi r\,\mathrm{d}\ell=\frac{2Mr}{RL}\,\mathrm{d}\ell.$$

Put in $r=R\ell/L$:

$$\mathrm{d}m=\frac{2M}{RL}\cdot\frac{R\ell}{L}\,\mathrm{d}\ell=\frac{2M\ell}{L^{2}}\,\mathrm{d}\ell.$$

### Step 3 — $\mathrm{d}I$ for the ring

Every point of the ring is at the same perpendicular distance $r$ from the axis:

$$\mathrm{d}I=(\mathrm{d}m)\,r^{2}=\frac{2M\ell}{L^{2}}\,\mathrm{d}\ell\cdot\left(\frac{R\ell}{L}\right)^{2}=\frac{2MR^{2}\ell^{3}}{L^{4}}\,\mathrm{d}\ell.$$

### Step 4 — integrate from the vertex to the base

$$I=\int_{0}^{L}\frac{2MR^{2}}{L^{4}}\,\ell^{3}\,\mathrm{d}\ell=\frac{2MR^{2}}{L^{4}}\left[\frac{\ell^{4}}{4}\right]_{0}^{L}=\frac{2MR^{2}}{L^{4}}\cdot\frac{L^{4}}{4}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{MR^{2}}{2}.$$

</div>

The height of the cone never appears: only $M$ and the base radius $R$.

### What the scan’s shortcut means

The scan writes $M\displaystyle\int\dfrac{r^{2}\,\mathrm{d}\ell}{L}$. Taken literally as $\mathrm{d}m=(M/L)\,\mathrm{d}\ell$ (equal mass per slant length, ignoring that rings get bigger) that integral would give $MR^{2}/3$, which is wrong. The rigorous mass element is $\mathrm{d}m=(2M\ell/L^{2})\,\mathrm{d}\ell$, because area — and therefore mass — grows with the ring radius. After substituting $r=R\ell/L$ it integrates to $MR^{2}/2$.

### Why $\tfrac12 MR^{2}$ makes sense

| Shape | $I$ about the symmetry axis |
| ---- | --- |
| thin hollow cylinder (all mass at radius $R$) | $MR^{2}$ |
| hollow cone | $\tfrac12 MR^{2}$ |
| disc | $\tfrac12 MR^{2}$ |

Rings near the vertex are small and contribute little; rings near the base are large. The mass-weighted mean square radius is $R^{2}/2$.

<p class="pcm-explain-source">Source — expands the integration on class notes p.&nbsp;29.</p>

</div>
</details>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-29/' | relative_url }}">Scan p.&nbsp;29</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-28/' | relative_url }}">&larr; Typed p.&nbsp;28</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-30/' | relative_url }}">Typed p.&nbsp;30 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
