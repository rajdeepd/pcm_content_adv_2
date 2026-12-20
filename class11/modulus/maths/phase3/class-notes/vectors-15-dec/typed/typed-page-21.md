---
layout: default
title: "Typed p. 21"
notes_page: 21
parent: Typed pages
grand_parent: "Vectors — 15 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=21 total=33 first=1 title="Vectors — 15 Dec" base="/class11/modulus/maths/phase3/class-notes/vectors-15-dec" cleaned=true toc="maths_classnotes_dec15_scan_toc" toc_book="maths-dec15" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Two non-parallel vectors
{: .notebook-manuscript-heading}

Continuing the proof from the previous sheet: $x = 0$ and $y = 0$, so

$$x\vec{a} + y\vec{c} = \vec{0} \implies x = y = 0.$$

Hence $\vec{a}$ and $\vec{c}$ are independent.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### (4) Three coplanar vectors
{: .notebook-manuscript-heading}

Three coplanar vectors are linearly dependent.

If $\vec{a}$, $\vec{b}$ and $\vec{c}$ are coplanar, then

$$\vec{a} = x\vec{b} + y\vec{c},$$

$$\vec{a} - x\vec{b} - y\vec{c} = \vec{0},$$

so $\vec{a}$, $\vec{b}$ and $\vec{c}$ are dependent.

</div>

<div class="manuscript-strip manuscript-strip--violet" markdown="1">

### (5) Three non-coplanar vectors
{: .notebook-manuscript-heading}

Three non-coplanar vectors are always independent.

Let $\vec{a}$, $\vec{b}$ and $\vec{c}$ be non-coplanar, and suppose

$$x\vec{a} + y\vec{b} + z\vec{c} = \vec{0}.$$

If $x \neq 0$, then

$$\vec{a} = -\frac{y}{x}\,\vec{b} + \left(-\frac{z}{x}\right)\vec{c},$$

so $\vec{a}$ lies in the plane of $\vec{b}$ and $\vec{c}$. That contradicts the assumption that the three vectors are non-coplanar. Hence $x = 0$, and then $y = z = 0$.

So $\vec{a}$, $\vec{b}$ and $\vec{c}$ are independent.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-20/' | relative_url }}">← p.&nbsp;20</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-22/' | relative_url }}">p.&nbsp;22 →</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/scan/scan-page-21/' | relative_url }}">Scan p.&nbsp;21</a></p>
