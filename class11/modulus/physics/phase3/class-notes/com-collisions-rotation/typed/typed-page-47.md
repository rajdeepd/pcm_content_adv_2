---
layout: default
title: "Typed p. 47"
notes_page: 47
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=47 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Concept of moment of inertia
{: .notebook-manuscript-heading}

**Mass** measures translational inertia — the resistance a body offers to a change of its linear motion.

**Moment of inertia** $I$ measures the resistance a body offers to a change of its *rotation*. It depends on **how the mass is distributed** about the axis. (Mass distribution does not matter for linear motion.)

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Four equal masses
{: .notebook-manuscript-heading}

**About the centre**, square of side $a$. Each mass is $a/\sqrt{2}$ from the centre:

{% include pcm_phyph2_figure.html scan="p47_fig01_square_masses.png" drawn="p47_fig01_square_masses.svg" alt="Four equal masses m on a square of side a, axis through the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

$$I_{1}=4m\left(\frac{a}{\sqrt{2}}\right)^{2}=2ma^{2}.$$

**If the distribution changes** to a square of side $2a$, each mass is $a\sqrt{2}$ from the centre:

{% include pcm_phyph2_figure.html scan="p47_fig02_square_2a.png" drawn="p47_fig02_square_2a.svg" alt="Four equal masses m on a square of side 2a, axis through the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

$$I_{2}=4m(a\sqrt{2})^{2}=8ma^{2}.$$

**Change the axis** to a corner $A$ (perpendicular to the plane). One mass is on the axis; two neighbours are $2a$ away; the opposite mass is $2a\sqrt{2}$ away:

{% include pcm_phyph2_figure.html scan="p47_fig03_square_corner.png" drawn="p47_fig03_square_corner.svg" alt="Four equal masses on a square of side 2a, axis through corner A" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

$$I_{A}=0+2\bigl[m(2a)^{2}\bigr]+m(2a\sqrt{2})^{2}=8ma^{2}+8ma^{2}=16ma^{2}.$$

<div class="notebook-yellow-box" markdown="1">

$I$ also depends on the **axis of rotation**. Moment of inertia is “how difficult it is to rotate”.

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-47/' | relative_url }}">Scan p.&nbsp;47</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-46/' | relative_url }}">&larr; Typed p.&nbsp;46</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-48/' | relative_url }}">Typed p.&nbsp;48 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
