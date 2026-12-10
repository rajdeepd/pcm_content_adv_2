---
layout: default
title: "Typed p. 50"
notes_page: 50
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=50 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### More standard $I$
{: .notebook-manuscript-heading}

| Body | $I$ |
| ---- | --- |
| Thin rod, spinning about a perpendicular axis through an **end** | $M\ell^{2}/3$ |
| Rectangular plate about an edge | $M\ell^{2}/3$ |
| Solid sphere | $\tfrac{2}{5}MR^{2}$ |
| Hollow sphere | $\tfrac{2}{3}MR^{2}$ |

**Annular disc** (inner radius $R_{1}$, outer radius $R_{2}$), axis through the centre and perpendicular to the disc:

$$I=\frac{M}{2}\left(R_{1}^{2}+R_{2}^{2}\right)$$

{% include pcm_phyph2_figure.html scan="p50_fig01_annular.png" drawn="p50_fig01_annular.svg" alt="Annular disc with inner radius R1 and outer radius R2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

**Thick hollow cylinder** (same radii, about its own axis) — same result, $I=\dfrac{M}{2}\left(R_{1}^{2}+R_{2}^{2}\right)$:

{% include pcm_phyph2_figure.html scan="p50_fig02_hollow_cyl.png" drawn="p50_fig02_hollow_cyl.svg" alt="Thick hollow cylinder with inner and outer walls" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

Any axis that passes through the centre of mass is a **centre-of-mass axis**.

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: uniform solid sphere about a diameter — $I=\tfrac25 MR^{2}$</summary>
<div class="notebook-explain-body" markdown="1">

Walk-through of the integration on [typed p.&nbsp;30]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-30/' | relative_url }}). The solid ball is built from thin spherical shells.

### Setup

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p50_fig06_sphere_setup.svg" alt="Solid sphere of radius R about a diameter z; thin spherical shell of radius r and thickness dr." style="width:360px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

- Uniform solid sphere: mass $M$, radius $R$.
- **Volume density** $\rho=M\big/\bigl(\tfrac43\pi R^{3}\bigr)$ (mass per unit volume, constant).
- Axis: a **diameter** (the $z$-axis through the centre).
- Element: a thin **spherical shell** of radius $r$ and thickness $\mathrm{d}r$, with $r$ running from $0$ to $R$.

### Step 1 — MI of one thin spherical shell

A thin shell of mass $\mathrm{d}m$, radius $r$, about a diameter:

$$I_{\mathrm{shell}}=\frac{2}{3}(\mathrm{d}m)\,r^{2}.$$

(Standard result: every mass element of the shell is at distance $r$ from the centre, but the perpendicular distance from the diameter is $r\sin\theta$. Justification at the end.)

### Step 2 — mass of the shell

The shell at radius $r$ has volume $4\pi r^{2}\,\mathrm{d}r$, so

$$\mathrm{d}m=\rho\cdot 4\pi r^{2}\,\mathrm{d}r=\frac{M\cdot 4\pi r^{2}\,\mathrm{d}r}{\tfrac43\pi R^{3}}.$$

### Step 3 — set up the integral

$$I=\int_{0}^{R}\frac{2}{3}(\mathrm{d}m)\,r^{2}=\frac{2}{3}\int_{0}^{R}\frac{M\cdot 4\pi r^{2}\,\mathrm{d}r}{\tfrac43\pi R^{3}}\cdot r^{2}.$$

That is the displayed line on p.&nbsp;30.

### Step 4 — simplify the constants

$$I=\frac{2}{3}\cdot\frac{M\cdot 4\pi}{\tfrac43\pi R^{3}}\int_{0}^{R}r^{4}\,\mathrm{d}r=\frac{2}{3}\cdot\frac{3M}{R^{3}}\int_{0}^{R}r^{4}\,\mathrm{d}r=\frac{2M}{R^{3}}\int_{0}^{R}r^{4}\,\mathrm{d}r.$$

### Step 5 — evaluate the integral

$$\int_{0}^{R}r^{4}\,\mathrm{d}r=\frac{R^{5}}{5}.$$

### Step 6 — final answer

$$I=\frac{2M}{R^{3}}\cdot\frac{R^{5}}{5}=\frac{2}{5}MR^{2}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{2}{5}MR^{2}$$

(solid sphere about a diameter)

</div>

The **hollow** sphere in the table is the same shell formula with the whole mass $M$ sitting at radius $R$: $I=\tfrac23 MR^{2}$.

### Why $I_{\mathrm{shell}}=\tfrac23 mr^{2}$

On a thin shell every particle is at the **same** distance $r$ from the centre. About a diameter (the $z$-axis) the perpendicular distance of a particle at colatitude $\theta$ is $r\sin\theta$. Averaging $\sin^{2}\theta$ over the sphere surface:

$$I_{\mathrm{shell}}=m\langle r^{2}\sin^{2}\theta\rangle=mr^{2}\cdot\langle\sin^{2}\theta\rangle=mr^{2}\cdot\frac{2}{3}=\frac{2}{3}mr^{2},$$

since $\langle\sin^{2}\theta\rangle=\dfrac{2}{3}$ on a spherical surface.

### Summary of every substitution

| Step | What you do | Why |
| ---- | ----------- | --- |
| $I_{\mathrm{shell}}=\tfrac23(\mathrm{d}m)\,r^{2}$ | MI of one shell | $\langle\sin^{2}\theta\rangle=2/3$ |
| $\mathrm{d}m=\rho\cdot 4\pi r^{2}\,\mathrm{d}r$ | mass of the shell | volume of a spherical shell |
| $\rho=M\big/\bigl(\tfrac43\pi R^{3}\bigr)$ | uniform density | — |
| limits $0$ to $R$ | cover the ball | — |
| $\int r^{4}\,\mathrm{d}r=R^{5}/5$ | power rule | — |

<p class="pcm-explain-source">Source — expands the integration on class notes p.&nbsp;30.</p>

</div>
</details>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Thin rod — various COM axes
{: .notebook-manuscript-heading}

Three cases, all through the COM:

1. Rod along the axis: $I_{\mathrm{cm}}=0$.

{% include pcm_phyph2_figure.html scan="p50_fig03_rod_vertical.png" drawn="p50_fig03_rod_vertical.svg" alt="Thin rod along a vertical COM axis" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=28 %}

2. Rod horizontal, axis vertical: $I_{\mathrm{cm}}=M\ell^{2}/12$.

{% include pcm_phyph2_figure.html scan="p50_fig04_rod_horizontal.png" drawn="p50_fig01_rod_axes.svg" alt="Thin rod horizontal about a vertical COM axis" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

3. Rod at angle $\theta$ to the axis: $I_{\theta}=(M\ell^{2}/12)\sin^{2}\theta$.

{% include pcm_phyph2_figure.html scan="p50_fig05_rod_theta.png" drawn="p50_fig05_rod_theta.svg" alt="Thin rod at angle theta to a vertical COM axis" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-50/' | relative_url }}">Scan p.&nbsp;50</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-49/' | relative_url }}">&larr; Typed p.&nbsp;49</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-51/' | relative_url }}">Typed p.&nbsp;51 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}

