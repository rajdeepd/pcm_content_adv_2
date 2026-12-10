---
layout: default
title: "Typed p. 53"
notes_page: 53
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=53 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Perpendicular axis theorem
{: .notebook-manuscript-heading}

**(2) Perpendicular axis theorem.**

→ It is valid only for laminas (sheets).

{% include pcm_phyph2_figure.html scan="p53_fig01_lamina.png" drawn="p53_fig01_lamina.svg" alt="Lamina with perpendicular axes x, y and z through the centre of mass" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

→ This theorem involves 3 axes, mutually perpendicular, passing through the COM of the body.

<div class="notebook-yellow-box" markdown="1">

$$I_{zz}=(I_{\mathrm{cm}})_{\perp}=I_{xx}+I_{yy}.$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Disc, by symmetry
{: .notebook-manuscript-heading}

→ Due to symmetry, the mass distribution is the same for

{% include pcm_phyph2_figure.html scan="p53_fig02_discs.png" drawn="p53_fig02_discs.svg" alt="Disc seen face-on and edge-on, with Ixx equal to Iyy" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=70 %}

<div class="notebook-yellow-box" markdown="1">

$$I_{xx}=I_{yy}.$$

</div>

</div>

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**A lamina is a flat sheet.** A disc, a ring, a square plate, or a rectangular sheet is a lamina: the thickness is negligible, so the body is treated as two-dimensional. The perpendicular-axis theorem applies only to a lamina. It does not apply to a solid sphere, a solid cylinder, or any other body with thickness along the third axis.

**The three axes.** All three pass through the centre of mass, and each is perpendicular to the other two.

![Lamina in the x-y plane. The x-axis and y-axis lie in the sheet; the z-axis is perpendicular to the sheet. All three pass through the centre of mass.](/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p53_fig03_axes.svg){: style="width:min(100%,520px);height:auto;display:block;margin:0.6rem auto;"}

- The $x$-axis and the $y$-axis lie in the plane of the sheet.
- The $z$-axis is perpendicular to that plane.

**The statement.** The moment of inertia about the perpendicular axis equals the sum of the moments of inertia about the two axes in the plane:

$$I_{zz}=I_{xx}+I_{yy}.$$

**Why the sum is exact.** Take a small mass $m_{i}$ at $(x_{i},y_{i})$ in the sheet. Its distance from the $z$-axis is $r_{i}=\sqrt{x_{i}^{2}+y_{i}^{2}}$, its distance from the $x$-axis is $y_{i}$, and its distance from the $y$-axis is $x_{i}$. So

$$I_{zz}=\sum m_{i}r_{i}^{2}=\sum m_{i}(x_{i}^{2}+y_{i}^{2})=\sum m_{i}x_{i}^{2}+\sum m_{i}y_{i}^{2}=I_{yy}+I_{xx}.$$

That is Pythagoras’s theorem applied to every mass element. Nothing is neglected.

**When symmetry gives $I_{xx}=I_{yy}$.** The notes say the mass distribution is the same for $I_{xx}$ and $I_{yy}$. A disc or a ring looks the same along $x$ as along $y$, so the mass is spread the same way about both diameters:

$$I_{xx}=I_{yy}.$$

The theorem then splits the perpendicular moment in half:

$$I_{zz}=2I_{xx},\qquad I_{xx}=I_{yy}=\frac{I_{zz}}{2}.$$

For a disc, $I_{zz}=\dfrac{1}{2}MR^{2}$, so the moment about a diameter is

$$I_{xx}=I_{yy}=\frac{MR^{2}}{4}.$$

| Axis | Symbol | Where it lies |
| --- | --- | --- |
| First axis in the sheet | $I_{xx}$ | In the plane of the lamina |
| Second axis in the sheet | $I_{yy}$ | In the plane of the lamina |
| Perpendicular axis | $I_{zz}$ | Straight out of the lamina |

$$I_{zz}=I_{xx}+I_{yy}.$$

The relation holds only for a lamina. A solid sphere or a solid cylinder needs a different argument.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-53/' | relative_url }}">Scan p.&nbsp;53</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-52/' | relative_url }}">&larr; Typed p.&nbsp;52</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-54/' | relative_url }}">Typed p.&nbsp;54 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
