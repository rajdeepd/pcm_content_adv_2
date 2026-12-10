---
layout: default
title: "Typed p. 49"
notes_page: 49
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=49 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Disc proof (finish)
{: .notebook-manuscript-heading}

From the previous page,

$$I=\frac{1}{2}\sigma\pi R^{4}=\frac{1}{2}\left(\frac{M}{\pi R^{2}}\right)\pi R^{4}=\frac{MR^{2}}{2}.$$

<div class="notebook-yellow-box" markdown="1">

Uniform disc (or solid cylinder) about its central axis: $I=\dfrac{1}{2}MR^{2}$.

</div>

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: uniform disc about its central axis — $I=\tfrac12 MR^{2}$</summary>
<div class="notebook-explain-body" markdown="1">

Walk-through of the integration that starts on typed p.&nbsp;48 and finishes here.

### Setup

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p49_fig01_disc_setup.svg" alt="Uniform disc of radius R; axis through the centre; ring element of radius r and width dr." style="width:360px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

- Uniform disc: mass $M$, radius $R$.
- **Surface density** $\sigma=M/(\pi R^{2})$ (mass per unit area, constant).
- Axis: through the centre, **perpendicular to the plane**.
- Element: a thin **ring** of radius $r$ and width $\mathrm{d}r$, with $r$ running from $0$ to $R$.

### Step 1 — area and mass of the ring

The ring is a strip of length $2\pi r$ and width $\mathrm{d}r$:

$$\mathrm{d}A=2\pi r\,\mathrm{d}r,\qquad \mathrm{d}m=\sigma\,\mathrm{d}A=\sigma\,2\pi r\,\mathrm{d}r.$$

Every point of this ring is at the **same** perpendicular distance $r$ from the axis.

### Step 2 — $\mathrm{d}I$ for the ring

$$\mathrm{d}I=(\mathrm{d}m)\,r^{2}=\sigma\,2\pi r\cdot r^{2}\,\mathrm{d}r=\sigma\,2\pi r^{3}\,\mathrm{d}r.$$

### Step 3 — integrate from the centre to the rim

$$I=\int_{0}^{R}\sigma\,2\pi r^{3}\,\mathrm{d}r=2\pi\sigma\int_{0}^{R}r^{3}\,\mathrm{d}r=2\pi\sigma\cdot\frac{R^{4}}{4}=\frac12\sigma\pi R^{4}.$$

That is the last displayed line on p.&nbsp;48.

### Step 4 — replace $\sigma$ with $M$

$$\sigma=\frac{M}{\pi R^{2}}\implies I=\frac12\left(\frac{M}{\pi R^{2}}\right)\pi R^{4}=\frac{MR^{2}}{2}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac12 MR^{2}$$

(disc, or solid cylinder, about its central axis)

</div>

A solid cylinder about its own axis is the same result: each disc slice has $I=\tfrac12(\mathrm{d}m)\,R^{2}$, and these add to $\tfrac12 MR^{2}$.

### Summary of every substitution

| Step | What you do | Why |
| ---- | ----------- | --- |
| $\mathrm{d}A=2\pi r\,\mathrm{d}r$ | area of a ring | circumference times width |
| $\mathrm{d}m=\sigma\,\mathrm{d}A$ | mass of the ring | uniform surface density |
| $\mathrm{d}I=(\mathrm{d}m)\,r^{2}$ | definition of $I$ | the whole ring sits at distance $r$ |
| limits $0$ to $R$ | cover the disc | — |
| $\sigma=M/(\pi R^{2})$ | answer in terms of $M$ | — |

<p class="pcm-explain-source">Source — expands the integration on class notes pp.&nbsp;48–49.</p>

</div>
</details>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-49/' | relative_url }}">Scan p.&nbsp;49</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-48/' | relative_url }}">&larr; Typed p.&nbsp;48</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-50/' | relative_url }}">Typed p.&nbsp;50 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
