---
layout: default
title: "Typed p. 30"
notes_page: 30
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=30 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### M.I. of a uniform spherical ball about its diameter
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p30_fig01_sphere.png" drawn="p30_fig01_sphere.svg" alt="Solid sphere built from thin spherical shells of radius r and thickness dr" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

Use $I_{\mathrm{shell}}=\tfrac{2}{3}(\mathrm{d}m)\,r^{2}$:

$$
I=\int\tfrac{2}{3}(\mathrm{d}m)\,r^{2}
=\tfrac{2}{3}\int\frac{M\cdot 4\pi r^{2}\,\mathrm{d}r}{\tfrac{4}{3}\pi R^{3}}\,r^{2}
$$

<div class="notebook-yellow-box" markdown="1">

$$
I=\frac{2}{5}MR^{2}
$$

</div>

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: uniform solid sphere about a diameter — $I=\tfrac25 MR^{2}$</summary>
<div class="notebook-explain-body" markdown="1">

Walk-through of the scan’s integration. The solid ball is built from thin spherical shells. The same box is on [typed p.&nbsp;50]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-50/' | relative_url }}), next to the standard-$I$ table.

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

That is the displayed line on this page.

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

A thin **hollow** sphere of mass $M$ and radius $R$ is just this one shell: $I=\tfrac23 MR^{2}$.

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

### Parallel axes theorem
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p30_fig02_parallel_axes.png" drawn="p30_fig02_parallel_axes.svg" alt="Body with axis 2 through the COM and a parallel axis 1 a distance d away; r1 = d + r2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

$$
I_{1}=\int(\mathrm{d}m)\,r_{1}^{2},\qquad \vec{r}_{1}=\vec{d}+\vec{r}_{2}
$$

$$
I_{1}=\int(\mathrm{d}m)\,(d^{2}+r_{2}^{2}+2\vec{d}\cdot\vec{r}_{2})
=\int(\mathrm{d}m)\,d^{2}+\int(\mathrm{d}m)\,r_{2}^{2}+2\int(\mathrm{d}m)\,\vec{d}\cdot\vec{r}_{2}
$$

$$
I_{1}=I_{2}+Md^{2}+2\vec{d}\cdot\int\vec{r}_{2}\,\mathrm{d}m
$$

<div class="notebook-yellow-box" markdown="1">

If axis 2 passes through the COM, $\int\vec{r}_{2}\,\mathrm{d}m=0$, so

$$
I_{1}=I_{\mathrm{cm}}+Md^{2}.
$$

</div>

</div>

<details class="notebook-explain" markdown="1">
<summary>Proof: parallel axes theorem — $I_{1}=I_{\mathrm{cm}}+Md^{2}$</summary>
<div class="notebook-explain-body" markdown="1">

Walk-through of the scan’s argument. Axis 2 is the one through the COM; $d$ is the perpendicular distance to a parallel axis 1.

### Setup

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p30_fig02_parallel_axes.svg" alt="Body with axis 2 through the COM and a parallel axis 1 a distance d away; mass element dm with r1 = d + r2." style="width:380px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

- **Axis 1** — the axis we want $I$ about.
- **Axis 2** — parallel to axis 1 and through the **COM**.
- $d$ — perpendicular distance between the two axes.
- $\mathrm{d}m$ — a small mass element in the body.

For that element

$$\vec{r}_{1}=\vec{d}+\vec{r}_{2}$$

- $\vec{r}_{1}$ — perpendicular vector from **axis 1** to $\mathrm{d}m$
- $\vec{r}_{2}$ — from **axis 2 (COM)** to $\mathrm{d}m$
- $\vec{d}$ — from axis 1 to axis 2

### Step 1 — write $I_{1}$ by definition

$$I_{1}=\int (\mathrm{d}m)\,r_{1}^{2}.$$

### Step 2 — expand $r_{1}^{2}$

$$r_{1}^{2}=\lvert\vec{r}_{1}\rvert^{2}=\lvert\vec{d}+\vec{r}_{2}\rvert^{2}.$$

The dot-product rule $\lvert\vec{A}+\vec{B}\rvert^{2}=A^{2}+B^{2}+2\vec{A}\cdot\vec{B}$ gives

$$r_{1}^{2}=d^{2}+r_{2}^{2}+2\,\vec{d}\cdot\vec{r}_{2}.$$

### Step 3 — substitute into the integral

$$I_{1}=\int (\mathrm{d}m)\bigl(d^{2}+r_{2}^{2}+2\,\vec{d}\cdot\vec{r}_{2}\bigr).$$

### Step 4 — split into three integrals

$$I_{1}=\int(\mathrm{d}m)\,d^{2}+\int(\mathrm{d}m)\,r_{2}^{2}+2\int(\mathrm{d}m)\,\vec{d}\cdot\vec{r}_{2}.$$

| Integral | Result | Why |
| -------- | ------ | --- |
| $\int(\mathrm{d}m)\,d^{2}$ | $Md^{2}$ | $d$ is the same for every $\mathrm{d}m$, so it comes out; $\int\mathrm{d}m=M$ |
| $\int(\mathrm{d}m)\,r_{2}^{2}$ | $I_{2}$ | definition of MI about axis 2 |
| $2\int(\mathrm{d}m)\,\vec{d}\cdot\vec{r}_{2}$ | $2\,\vec{d}\cdot\int\vec{r}_{2}\,\mathrm{d}m$ | $\vec{d}$ is constant, so it comes out |

So

$$I_{1}=I_{2}+Md^{2}+2\,\vec{d}\cdot\int\vec{r}_{2}\,\mathrm{d}m.$$

### Step 5 — the last term vanishes

$\int\vec{r}_{2}\,\mathrm{d}m$ is $M$ times the position of the COM measured from axis 2.

Axis 2 **is** the COM axis, so that position is $\vec{0}$:

$$\int\vec{r}_{2}\,\mathrm{d}m=M\cdot\vec{0}=\vec{0}.$$

The last term is therefore zero. This is why axis 2 must go through the COM; for any other parallel axis the extra term would survive.

### Step 6 — result

<div class="notebook-yellow-box" markdown="1">

$$I_{1}=I_{\mathrm{cm}}+Md^{2}$$

</div>

### What this says

- $I_{\mathrm{cm}}$ is the **smallest** MI for a given direction of axis: $Md^{2}\ge 0$, so $I_{1}\ge I_{\mathrm{cm}}$.
- To move to a parallel axis, compute $I_{\mathrm{cm}}$ first, then add $Md^{2}$.

### Example — sphere about a tangent

From the box above, a solid sphere about a **diameter** has $I_{\mathrm{cm}}=\tfrac25 MR^{2}$. A **tangent** axis is parallel and a distance $d=R$ away:

$$I=\frac{2}{5}MR^{2}+MR^{2}=\frac{7}{5}MR^{2}.$$

<p class="pcm-explain-source">Source — expands the parallel-axes argument on class notes p.&nbsp;30.</p>

</div>
</details>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-30/' | relative_url }}">Scan p.&nbsp;30</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-29/' | relative_url }}">&larr; Typed p.&nbsp;29</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-31/' | relative_url }}">Typed p.&nbsp;31 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
