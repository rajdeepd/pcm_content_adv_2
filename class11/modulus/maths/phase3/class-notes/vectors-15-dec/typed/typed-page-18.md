---
layout: default
title: "Typed p. 18"
notes_page: 18
parent: Typed pages
grand_parent: "Vectors — 15 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=18 total=33 first=1 title="Vectors — 15 Dec" base="/class11/modulus/maths/phase3/class-notes/vectors-15-dec" cleaned=true toc="maths_classnotes_dec15_scan_toc" toc_book="maths-dec15" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Theorem
{: .notebook-manuscript-heading}

$A(\vec{a})$, $B(\vec{b})$, $C(\vec{c})$ and $D(\vec{d})$ are coplanar if and only if

$$x\vec{a} + y\vec{b} + z\vec{c} + w\vec{d} = \vec{0}$$

and

$$x + y + z + w = 0,$$

where at least one of $x, y, z, w$ is not zero.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Proof
{: .notebook-manuscript-heading}

Suppose $A$, $B$, $C$ and $D$ are coplanar. Then $\overrightarrow{AB}$, $\overrightarrow{AC}$ and $\overrightarrow{AD}$ are coplanar.

By the plane representation theorem, assuming $\overrightarrow{AC}$ and $\overrightarrow{AD}$ are non-collinear,

$$\overrightarrow{AB} = m\,\overrightarrow{AC} + n\,\overrightarrow{AD}.$$

(If $\overrightarrow{AC}$ and $\overrightarrow{AD}$ are collinear, the dependence follows immediately.)

$$\vec{b} - \vec{a} = m(\vec{c} - \vec{a}) + n(\vec{d} - \vec{a}),$$

$$\vec{a} - \vec{b} + m\vec{c} - m\vec{a} + n\vec{d} - n\vec{a} = \vec{0},$$

$$(1 - m - n)\vec{a} - \vec{b} + m\vec{c} + n\vec{d} = \vec{0}.$$

Let $x = 1 - m - n$, $y = -1$, $z = m$ and $w = n$. Then

$$x\vec{a} + y\vec{b} + z\vec{c} + w\vec{d} = \vec{0}$$

and $x + y + z + w = 0$.

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-17/' | relative_url }}">← p.&nbsp;17</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-19/' | relative_url }}">p.&nbsp;19 →</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/scan/scan-page-18/' | relative_url }}">Scan p.&nbsp;18</a></p>
