---
layout: default
title: "Typed p. 17"
notes_page: 17
parent: Typed pages
grand_parent: "Vectors — 15 Dec"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=17 total=33 first=1 title="Vectors — 15 Dec" base="/class11/modulus/maths/phase3/class-notes/vectors-15-dec" cleaned=true toc="maths_classnotes_dec15_scan_toc" toc_book="maths-dec15" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Four coplanar points
{: .notebook-manuscript-heading}

11/12

If $A(x_1, y_1, z_1)$, $B(x_2, y_2, z_2)$, $C(x_3, y_3, z_3)$ and $D(x_4, y_4, z_4)$ are coplanar, then

$$\begin{vmatrix} x_2 - x_1 & y_2 - y_1 & z_2 - z_1 \\ x_3 - x_1 & y_3 - y_1 & z_3 - z_1 \\ x_4 - x_1 & y_4 - y_1 & z_4 - z_1 \end{vmatrix} = 0.$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Example
{: .notebook-manuscript-heading}

Show that

$$\vec{a} = 2\hat{i} + 3\hat{j} + 5\hat{k}, \quad \vec{b} = 3\hat{i} - 2\hat{j} + \hat{k}, \quad \vec{c} = 5\hat{i} + \hat{j} + 6\hat{k}$$

are coplanar.

$$\begin{vmatrix} 2 & 3 & 5 \\ 3 & -2 & 1 \\ 5 & 1 & 6 \end{vmatrix} = 2(-12 - 1) - 3(18 - 5) + 5(13)$$

$$= -26 - 39 + 65 = 0.$$

Hence the vectors are coplanar.

</div>

<div class="manuscript-strip manuscript-strip--violet" markdown="1">

### Question
{: .notebook-manuscript-heading}

If $(1, 0, 2)$, $(2, -1, 3)$, $(4, 2, 0)$ and $(5, 3, k)$ are coplanar, find $k$.

$$\begin{vmatrix} 2 - 1 & -1 - 0 & 3 - 2 \\ 4 - 1 & 2 - 0 & 0 - 2 \\ 5 - 1 & 3 - 0 & k - 2 \end{vmatrix} = \begin{vmatrix} 1 & -1 & 1 \\ 3 & 2 & -2 \\ 4 & 3 & k - 2 \end{vmatrix} = 0.$$

The sheet expands this as

$$1\bigl[2(k - 2) + 6\bigr] + 1\bigl[3(k - 2) + 8\bigr] + 1\bigl[9 - 8\bigr] = 0,$$

$$(2k + 2) + (3k + 2) + 1 = 0,$$

$$5k + 5 = 0, \qquad k = -1.$$

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-16/' | relative_url }}">← p.&nbsp;16</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-18/' | relative_url }}">p.&nbsp;18 →</a> · <a href="{{ '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/scan/scan-page-17/' | relative_url }}">Scan p.&nbsp;17</a></p>
