---
layout: default
title: "Typed p. 18"
notes_page: 18
parent: Typed pages
grand_parent: "Fluid Mechanics — 11 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=18 total=19 first=1 title="Fluid Mechanics — 11 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec" cleaned=true toc="phys_classnotes_ph3_dec11_scan_toc" toc_book="phys-ph3-dec11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Centre of buoyancy
{: .notebook-manuscript-heading}

A hinged rod is left in the liquid and comes to rest. The rod is $1\,\mathrm{m}$ long, the water is $0.5\,\mathrm{m}$ deep, and the specific gravity is $0.5$. Find $\theta$.

{% include pcm_phyph2_figure.html scan="p18_fig01.png" drawn="p18_fig01.svg" alt="Rod of length 1 m hinged at A on the bottom, tilted at angle theta in water 0.5 m deep, with buoyancy and weight marked" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/images" width=58 %}

**Angle convention:** In the equations below, $\theta$ is the angle between the **vertical and the rod**. The angle between the rod and the horizontal is $90^\circ-\theta$; the sketch labels both angles with $\theta$, but they are complementary (and equal only when $\theta=45^\circ$).

$$B = V_i \rho_w g$$

Moments about the hinge:

$$B\left(\frac{\ell_1}{2}\sin\theta\right) - W\left(\frac{\ell}{2}\sin\theta\right) = 0$$

$$\frac{B \ell_1}{2} = \frac{W \ell}{2} \qquad (1)$$

<details class="notebook-explain" markdown="1">
<summary>Additional explanation: moments about the hinge and the angle convention</summary>
<div class="notebook-explain-body" markdown="1">

Taking moments about hinge $A$ means balancing the turning effects of the forces around $A$:

$$\text{Moment magnitude} = \text{force} \times \text{perpendicular distance from } A \text{ to the force's line of action}.$$

Both weight and buoyancy act **vertically**, so their perpendicular moment arms are **horizontal distances**.

- **Weight $W$** acts downward at the midpoint of the whole uniform rod, a distance $\ell/2$ along it from $A$. Its moment is clockwise.
- **Buoyancy $B$** acts upward at the centre of the displaced liquid. For this uniform rod, that is the midpoint of the submerged length $\ell_1$, a distance $\ell_1/2$ along the rod from $A$. Its moment is anticlockwise.
- **The hinge force has zero moment about $A$**, because its line of action passes through $A$.

Since $\theta$ is measured from the vertical, a point a distance $s$ along the rod has horizontal distance $s\sin\theta$ and vertical height $s\cos\theta$. Thus the moment arms are

$$d_B=\frac{\ell_1}{2}\sin\theta, \qquad d_W=\frac{\ell}{2}\sin\theta.$$

For rotational equilibrium, anticlockwise moment equals clockwise moment:

$$B\left(\frac{\ell_1}{2}\sin\theta\right)=W\left(\frac{\ell}{2}\sin\theta\right).$$

Cancelling the common factor $\sin\theta/2$ for the inclined rod gives

$$B\ell_1=W\ell.$$

The same angle convention gives the submerged-length relation

$$\ell_1\cos\theta=h.$$

Using the rod's specific gravity $0.5$, with $A$ denoting its cross-sectional area in the force formulas,

$$B=\rho_w gA\ell_1, \qquad W=0.5\rho_w gA\ell.$$

Substitution into the moment balance gives $\ell_1^2=0.5\ell^2$, hence $\ell_1=\ell/\sqrt{2}$. Therefore,

$$\cos\theta=\frac{h}{\ell_1}=\frac{h\sqrt{2}}{\ell}=\frac{0.5\sqrt{2}}{1}=\frac{1}{\sqrt{2}}, \qquad \theta=45^\circ.$$

**So the page's moment and height equations are correct when $\theta$ is measured from the vertical.** If the angle were measured from the horizontal instead, the moment arms would use cosine and the height relation would use sine.

</div>
</details>

$$B = (A \ell_1)\,\rho_w g, \qquad W = (0.5\,\rho_w)(A \ell)\, g$$

<div class="notebook-yellow-box" markdown="1">

$$\ell_1 = \frac{\ell}{\sqrt{2}}$$

</div>

$$\cos\theta = \frac{h}{\ell_1}, \qquad \frac{\ell}{\sqrt{2}} = \frac{h}{\cos\theta}$$

<div class="notebook-yellow-box" markdown="1">

$$\theta = 45^\circ$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-17/' | relative_url }}">← p.&nbsp;17</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/typed/typed-page-19/' | relative_url }}">p.&nbsp;19 →</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-11-dec/scan/scan-page-18/' | relative_url }}">Scan p.&nbsp;18</a></p>
