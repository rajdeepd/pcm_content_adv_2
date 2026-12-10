---
layout: default
title: "Typed p. 48"
notes_page: 48
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=48 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Proof: thin rod about the COM
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p48_fig01_rod_disc.png" drawn="p48_fig01_rod_disc.svg" alt="Thin rod from minus ell over 2 to plus ell over 2 with a dm strip at distance x" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

Uniform rod, mass $M$, length $\ell$, linear density $\lambda=M/\ell$. Axis through the midpoint, perpendicular to the rod.

$$\mathrm{d}I=(\mathrm{d}m)\,x^{2},\qquad \mathrm{d}m=\lambda\,\mathrm{d}x.$$

$$I=2\int_{0}^{\ell/2}\lambda x^{2}\,\mathrm{d}x=2\lambda\left[\frac{x^{3}}{3}\right]_{0}^{\ell/2}=2\lambda\frac{1}{3}\left(\frac{\ell}{2}\right)^{3}=\frac{M\ell^{2}}{12}.$$

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: thin rod about the COM — $I=\tfrac{M\ell^{2}}{12}$</summary>
<div class="notebook-explain-body" markdown="1">

Walk-through of the scan’s integration.

### Setup

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p48_fig01_rod_setup.svg" alt="Uniform rod from minus ell over 2 to plus ell over 2; axis through the midpoint O; element dm at distance x." style="width:360px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

- Uniform rod: mass $M$, length $\ell$.
- **Linear mass density** $\lambda=M/\ell$ (mass per unit length, constant).
- Axis: **perpendicular to the rod, through its midpoint O**.
- Coordinate $x$: measured from O along the rod, so $x$ runs from $-\ell/2$ to $+\ell/2$.

### Step 1 — write $\mathrm{d}I$ for a tiny element

Take a small element of length $\mathrm{d}x$ at position $x$ from the centre.

Its mass:

$$\mathrm{d}m=\lambda\,\mathrm{d}x.$$

Its moment of inertia about the axis (perpendicular distance $x$):

$$\mathrm{d}I=(\mathrm{d}m)\,x^{2}=\lambda\,x^{2}\,\mathrm{d}x.$$

### Step 2 — set up the integral

$$I=\int_{-\ell/2}^{+\ell/2}\lambda\,x^{2}\,\mathrm{d}x.$$

The rod is **symmetric** about O, so the left half ($-\ell/2$ to $0$) contributes the same as the right half ($0$ to $+\ell/2$). The scan uses that shortcut:

$$I=2\int_{0}^{\ell/2}\lambda\,x^{2}\,\mathrm{d}x.$$

### Step 3 — evaluate the integral

$\lambda$ is constant, so pull it out:

$$I=2\lambda\int_{0}^{\ell/2}x^{2}\,\mathrm{d}x.$$

The power rule $\displaystyle\int x^{2}\,\mathrm{d}x=x^{3}/3$ gives

$$I=2\lambda\left[\frac{x^{3}}{3}\right]_{0}^{\ell/2}=2\lambda\cdot\frac{1}{3}\left(\frac{\ell}{2}\right)^{3}=2\lambda\cdot\frac{1}{3}\cdot\frac{\ell^{3}}{8}=\frac{\lambda\,\ell^{3}}{12}.$$

### Step 4 — replace $\lambda$ with $M$

Since $\lambda=M/\ell$:

$$I=\frac{\lambda\,\ell^{3}}{12}=\frac{M}{\ell}\cdot\frac{\ell^{3}}{12}.$$

<div class="notebook-yellow-box" markdown="1">

$$I=\dfrac{M\ell^{2}}{12}.$$

</div>

### Summary of every substitution

| Step | What you do | Why |
| ---- | ----------- | --- |
| $\mathrm{d}m=\lambda\,\mathrm{d}x$ | mass of a tiny slice | $\lambda$ is mass per unit length |
| $\mathrm{d}I=(\mathrm{d}m)\,x^{2}$ | definition of $I$ | $x$ is the perpendicular distance from the axis |
| limits $-\ell/2$ to $\ell/2$, written $2\int_{0}^{\ell/2}$ | symmetry | the rod is symmetric about O |
| $\int x^{2}\,\mathrm{d}x=x^{3}/3$ | power rule | — |
| $\lambda=M/\ell$ | answer in terms of $M$ | — |

<p class="pcm-explain-source">Source — expands the integration on class notes p.&nbsp;48.</p>

</div>
</details>


<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Rod at an angle to the axis
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p48_fig02_rod_theta.png" drawn="p48_fig02_rod_theta.svg" alt="Thin rod at angle theta to a vertical axis through its midpoint" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

If the rod makes an angle $\theta$ with the axis, the perpendicular distance of $\mathrm{d}m$ from the axis is $x\sin\theta$:

$$\mathrm{d}I=(\mathrm{d}m)\,(x\sin\theta)^{2}\implies I_{\theta}=\frac{M\ell^{2}}{12}\sin^{2}\theta.$$

Putting $\theta=0$ (rod along the axis) gives $I_{\mathrm{cm}}=0$ — the third rod case on p.&nbsp;50.

</div>

<div class="manuscript-strip manuscript-strip--violet" markdown="1">

### Proof for a disc
{: .notebook-manuscript-heading}

Uniform disc, mass $M$, radius $R$, surface density $\sigma=M/(\pi R^{2})$. A ring of radius $r$ and width $\mathrm{d}r$ has

$$\mathrm{d}A=2\pi r\,\mathrm{d}r,\qquad \mathrm{d}m=\sigma\,\mathrm{d}A,\qquad \mathrm{d}I=(\mathrm{d}m)\,r^{2}.$$

$$I=\int_{0}^{R} \sigma\,2\pi r\cdot r^{2}\,\mathrm{d}r=2\pi\sigma\int_{0}^{R} r^{3}\,\mathrm{d}r=2\pi\sigma\,\frac{R^{4}}{4}=\frac{1}{2}\sigma\pi R^{4}.$$

The last step $\sigma=M/(\pi R^{2})$ is finished on the next page: $I=MR^{2}/2$. The full walk-through is in the collapsible on [typed p.&nbsp;49]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-49/' | relative_url }}).

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-48/' | relative_url }}">Scan p.&nbsp;48</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-47/' | relative_url }}">&larr; Typed p.&nbsp;47</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-49/' | relative_url }}">Typed p.&nbsp;49 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}

