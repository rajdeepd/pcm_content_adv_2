---
layout: default
title: "Typed p. 27"
notes_page: 27
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=27 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Moment of inertia
{: .notebook-manuscript-heading}

$$
\tau_{\mathrm{net}}\propto\alpha
$$

$$
\tau_{\mathrm{net}}=I\cdot\alpha
$$

$I$ is the **moment of inertia**:

$$
I=\sum m_{i}r_{i}^{2}\quad/\quad\int (\mathrm{d}m)\,r^{2}
$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Calculating moment of inertia
{: .notebook-manuscript-heading}

Moment of inertia depends on mass and its distance from the axis.

{% include pcm_phyph2_figure.html scan="p27_fig01_two_masses.png" drawn="p27_fig01_two_masses.svg" alt="Two equal masses m separated by length ell; axis through the midpoint" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

Two equal masses, axis through their COM (midpoint):

$$
I=m\ell^{2}=2m\Bigl(\frac{\ell}{2}\Bigr)^{2}=\frac{m\ell^{2}}{2}
$$

$I$ about an axis through their COM, unequal masses:

$$
I=m_{1}d_{1}^{2}+m_{2}d_{2}^{2}
=m_{1}\Bigl(\frac{m_{2}\ell}{m_{1}+m_{2}}\Bigr)^{2}+m_{2}\Bigl(\frac{m_{1}\ell}{m_{1}+m_{2}}\Bigr)^{2}
$$

The notes compact this to $\bigl(m_{1}m_{2}\ell/(m_{1}+m_{2})\bigr)^{2}$.

<div class="notebook-yellow-box" markdown="1">

The last factoring is a slip. Expanding gives

$$
I=\frac{m_{1}m_{2}\ell^{2}}{m_{1}+m_{2}}=\mu\ell^{2}.
$$

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-27/' | relative_url }}">Scan p.&nbsp;27</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-26/' | relative_url }}">&larr; Typed p.&nbsp;26</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-28/' | relative_url }}">Typed p.&nbsp;28 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
