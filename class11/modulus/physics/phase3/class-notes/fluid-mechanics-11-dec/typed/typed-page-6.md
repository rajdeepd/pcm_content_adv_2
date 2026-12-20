---
layout: default
title: "Typed p. 6"
notes_page: 6
parent: Typed pages
grand_parent: "Fluid Mechanics — 11 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=6 total=19 first=1 title="Fluid Mechanics — 11 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec" cleaned=true toc="phys_classnotes_ph3_dec11_scan_toc" toc_book="phys-ph3-dec11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Self-energy of a solid sphere
{: .notebook-manuscript-heading}

This sheet is gravitation, kept in the fluid-mechanics notebook. It is the energy needed to assemble a uniform solid sphere.

{% include pcm_phyph2_figure.html scan="p06_fig01.png" drawn="p06_fig01.svg" alt="A spherical shell of outer radius R and inner radius r, beside a uniform sphere of mass M and radius r" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images" width=72 %}

Energy required to remove a small $dm$ from the shell:

$$m = \rho \int \left(\frac{4\pi}{3} r^3\right), \qquad E = -\int_R^{0} G \frac{m\, dm}{r}$$

$$dm = \int 4\pi r^2\, dr$$

$$E = -\int_R^{0} \frac{G\,\rho\left(\dfrac{4\pi}{3} r^3\right)\left(\int 4\pi r^2\, dr\right)}{r}$$

$$E = -\frac{G\rho^2 (4\pi)^2}{3} \int_R^{0} r^4\, dr = -\frac{G\rho^2 (4\pi)^2}{3}\left[\frac{r^5}{5}\right]$$

<div class="notebook-yellow-box" markdown="1">

$$E = \frac{3GM^2}{5R}$$

</div>

<details class="notebook-explain" markdown="1">
<summary>Step-by-step derivation</summary>
<div class="notebook-explain-body" markdown="1">

Build the sphere by adding thin shells. At an intermediate stage the part already assembled is a uniform sphere of radius $r$, mass $m$ and density $\rho$. The next shell has the same radius $r$ and a thickness $dr$, and is brought in from infinity.

<figure>
<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images/p06_explain_sphere.svg" alt="Inner sphere of mass m and radius r, with a thin shell of mass dm and thickness dr brought in from infinity." style="width:420px;max-width:100%;display:block;margin:0.4rem auto;">
</figure>

### Mass of the inner sphere

$$m = \rho \cdot \frac{4\pi}{3} r^3$$

### Mass of the thin shell

The shell has volume $4\pi r^2\, dr$, so

$$dm = \rho \cdot 4\pi r^2\, dr$$

### Energy to bring the shell in from infinity

The potential at the surface of the sphere already built is

$$V = -\frac{Gm}{r}$$

The energy to bring $dm$ from infinity to that surface is

$$dE = V\, dm = -\frac{Gm}{r}\, dm$$

The sheet writes the total as

$$E = -\int_R^{0} G \frac{m\, dm}{r}$$

The sphere is assembled with $r$ running from $0$ to $R$, so the integral worked below is

$$E = -\int_0^{R} G \frac{m\, dm}{r}$$

### Substitute $m$ and $dm$

$$E = -\int_0^{R} G \frac{\displaystyle\rho\left(\frac{4\pi}{3} r^3\right)\cdot\rho\left(4\pi r^2\, dr\right)}{r}$$

$$E = -\int_0^{R} G\rho^2 \frac{(4\pi)^2}{3}\, r^4\, dr$$

### Integrate

$$E = -\frac{G\rho^2 (4\pi)^2}{3} \int_0^{R} r^4\, dr, \qquad \int_0^{R} r^4\, dr = \left[\frac{r^5}{5}\right]_0^{R} = \frac{R^5}{5}$$

$$E = -\frac{G\rho^2 (4\pi)^2}{3}\cdot\frac{R^5}{5}$$

### Write $\rho$ in terms of $M$

The finished sphere has mass $M = \rho \dfrac{4\pi}{3} R^3$, so $\rho = \dfrac{3M}{4\pi R^3}$ and

$$\rho^2 = \frac{9M^2}{16\pi^2 R^6}$$

$$E = -\frac{G(4\pi)^2}{3}\cdot\frac{9M^2}{16\pi^2 R^6}\cdot\frac{R^5}{5}$$

$(4\pi)^2 = 16\pi^2$, so those factors cancel. Then $\dfrac{1}{3}\cdot 9 = 3$ and $\dfrac{R^5}{R^6} = \dfrac{1}{R}$.

<div class="notebook-yellow-box" markdown="1">

$$E = -\frac{3GM^2}{5R}$$

</div>

The sheet boxes the positive value $\dfrac{3GM^2}{5R}$.

| Symbol | Meaning |
| --- | --- |
| $G$ | Gravitational constant |
| $M$ | Total mass of the sphere |
| $R$ | Radius of the finished sphere |
| Negative sign | Energy released while the sphere is assembled. Supply $\dfrac{3GM^2}{5R}$ to take it apart. |

- Self-energy is negative for gravity: the sphere is bound.
- It scales as $M^2$. Doubling the mass multiplies the self-energy by $4$.
- It scales as $1/R$. The same mass in a smaller sphere is more tightly bound.
- The factor $3/5$ comes from $\int r^4\, dr$ for a uniform sphere.

<p class="pcm-explain-source">Additional. The integral on this page is filled in here. The boxed line above the fold is the value written on the sheet.</p>

</div>
</details>

→ The self-energy of a solid sphere is the energy required to assemble a solid sphere of mass $M$ and radius $r$.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-5/' | relative_url }}">← p.&nbsp;5</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-7/' | relative_url }}">p.&nbsp;7 →</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/scan/scan-page-6/' | relative_url }}">Scan p.&nbsp;6</a></p>
