---
layout: default
title: "Typed p. 12.26"
book_page: "12.26"
scan: 112
nav_order: 112
parent: Typed pages
grand_parent: Maths Ph-3 Phase Book
description: "Vectors Exercise-1 Q1–Q16 with solutions — booklet p. 12.26 (scan 112)"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_mathph3_typed_nav.html scan=112 book_page="12.26" chapter="Vectors · Exercise-1" %}

{% assign bk = '/class11/modulus/maths/phase3/phase-book/scan/scan-page-' %}
{% assign nt = '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-' %}

<style>
  .booklet-page--mathph3-ex .booklet-banner {
    text-align: center;
    font-weight: 700;
    font-size: 1.15rem;
    letter-spacing: 0.02em;
    margin: 0.2rem 0 0.45rem;
  }
  .booklet-page--mathph3-ex .booklet-ex-pill {
    display: inline-block;
    background: #4b5563;
    color: #fff;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    padding: 0.12rem 0.55rem;
    border-radius: 2px;
    margin: 0 0 0.35rem;
  }
  .booklet-page--mathph3-ex .booklet-ex-topic {
    font-style: italic;
    margin: 0 0 0.55rem;
  }
</style>

<div class="booklet-page booklet-page--modulus booklet-page--mathph3-ex">
<div class="booklet-spread">

<div class="booklet-col" markdown="1">
<div class="pcm-qa-sheet" markdown="1">

<p class="booklet-banner">Unsolved Exercises</p>
<p class="booklet-ex-pill">EXERCISE – 1</p>
<p class="booklet-ex-topic">Definition, modulus, addition of vectors</p>

<div id="q-ex1-1" style="scroll-margin-top:5rem"></div>

**1.** If $\vec{a}=2\hat{i}+5\hat{j}$ and $\vec{b}=2\hat{i}-\hat{j}$, then the unit vector along $\vec{a}+\vec{b}$ will be

<ul class="pcm-opts">
<li>(a) $\dfrac{\hat{i}-\hat{j}}{\sqrt{2}}$</li>
<li>(b) $\hat{i}+\hat{j}$</li>
<li>(c) $\sqrt{2}(\hat{i}+\hat{j})$</li>
<li>(d) $\dfrac{\hat{i}+\hat{j}}{\sqrt{2}}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** Add the components: $\vec{a}+\vec{b}=4\hat{i}+4\hat{j}$. The modulus is $\lvert\vec{a}+\vec{b}\rvert=\sqrt{16+16}=4\sqrt{2}$. The unit vector along the sum is

$$
\frac{\vec{a}+\vec{b}}{\lvert\vec{a}+\vec{b}\rvert}=\frac{4\hat{i}+4\hat{j}}{4\sqrt{2}}=\frac{\hat{i}+\hat{j}}{\sqrt{2}}.
$$

This matches the printed key on [p. 12.62]({{ bk | append: '148/' | relative_url }}).

References: [book 12.1 · unit vector]({{ bk | append: '87/' | relative_url }}), [book 12.2 · Illustration 2]({{ bk | append: '88/' | relative_url }}), [book 12.3 · addition in components]({{ bk | append: '89/' | relative_url }}); class notes [p. 4 · unit vector]({{ nt | append: '4/' | relative_url }}), [p. 13 · magnitude in components]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-2" style="scroll-margin-top:5rem"></div>

**2.** If $\vec{a}=2\hat{i}+\hat{j}-8\hat{k}$ and $\vec{b}=\hat{i}+3\hat{j}-4\hat{k}$, then the magnitude of $\vec{a}+\vec{b}=$

<ul class="pcm-opts">
<li>(a) $13$</li>
<li>(b) $\dfrac{13}{3}$</li>
<li>(c) $\dfrac{3}{13}$</li>
<li>(d) $\dfrac{4}{13}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $\vec{a}+\vec{b}=3\hat{i}+4\hat{j}-12\hat{k}$, so

$$
\lvert\vec{a}+\vec{b}\rvert=\sqrt{9+16+144}=\sqrt{169}=13.
$$

References: [book 12.2 · modulus in 3D]({{ bk | append: '88/' | relative_url }}), [book 12.3 · addition in components]({{ bk | append: '89/' | relative_url }}); class notes [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}), [p. 12 · $a\hat{i}+b\hat{j}+c\hat{k}$]({{ nt | append: '12/' | relative_url }}).

</details>

<div id="q-ex1-3" style="scroll-margin-top:5rem"></div>

**3.** If the position vectors of the points $A$, $B$, $C$, $D$ be $2\hat{i}+3\hat{j}+5\hat{k}$, $\hat{i}+2\hat{j}+3\hat{k}$, $-5\hat{i}+4\hat{j}-2\hat{k}$ and $\hat{i}+10\hat{j}+10\hat{k}$ respectively, then

<ul class="pcm-opts">
<li>(a) $\overrightarrow{AB}=\overrightarrow{CD}$</li>
<li>(b) $\overrightarrow{AB}\parallel\overrightarrow{CD}$</li>
<li>(c) $\overrightarrow{AB}\perp\overrightarrow{CD}$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** Position vectors give

$$
\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}=-\hat{i}-\hat{j}-2\hat{k},
$$

$$
\overrightarrow{CD}=\overrightarrow{OD}-\overrightarrow{OC}=6\hat{i}+6\hat{j}+12\hat{k}=-6\overrightarrow{AB}.
$$

The two vectors are parallel and opposite, so they are not equal. Their dot product is $ -6\lvert\overrightarrow{AB}\rvert^{2}\neq 0$, so they are not perpendicular.

References: [book 12.2 · position vector]({{ bk | append: '88/' | relative_url }}), [book 12.5 · $\overrightarrow{AB}=\vec{b}-\vec{a}$]({{ bk | append: '91/' | relative_url }}), [book 12.7 · parallel vectors]({{ bk | append: '93/' | relative_url }}); class notes [p. 6 · position vector]({{ nt | append: '6/' | relative_url }}), [p. 8 · $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$]({{ nt | append: '8/' | relative_url }}), [p. 3 · parallel vectors]({{ nt | append: '3/' | relative_url }}).

</details>

<div id="q-ex1-4" style="scroll-margin-top:5rem"></div>

**4.** The vectors $\hat{i}+2\hat{j}+3\hat{k}$, $\lambda\hat{i}+4\hat{j}+7\hat{k}$, $-3\hat{i}-2\hat{j}-5\hat{k}$ are collinear, if $\lambda$ equals

<ul class="pcm-opts">
<li>(a) $3$</li>
<li>(b) $4$</li>
<li>(c) $5$</li>
<li>(d) $6$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** Treat the three vectors as position vectors of points $A$, $B$, $C$. Then

$$
\overrightarrow{AB}=(\lambda-1)\hat{i}+2\hat{j}+4\hat{k},\qquad
\overrightarrow{AC}=-4\hat{i}-4\hat{j}-8\hat{k}=-4(\hat{i}+\hat{j}+2\hat{k}).
$$

Collinear points require $\overrightarrow{AB}=t\overrightarrow{AC}$. Matching the $\hat{j}$ components gives $2=-4t$, so $t=-\frac12$. Then $\lambda-1=-4\bigl(-\frac12\bigr)=2$, hence $\lambda=3$. The $\hat{k}$ components agree: $4=-8t$.

References: [book 12.7 · collinear vectors and collinear points]({{ bk | append: '93/' | relative_url }}), [book 12.1 · collinear vectors]({{ bk | append: '87/' | relative_url }}); class notes [p. 4 · collinear vectors]({{ nt | append: '4/' | relative_url }}), [p. 16 · collinear points]({{ nt | append: '16/' | relative_url }}).

</details>

<div id="q-ex1-5" style="scroll-margin-top:5rem"></div>

**5.** The value of $k$ for which the vectors $\vec{a}=\hat{i}-\hat{j}$ and $\vec{b}=-2\hat{i}+k\hat{j}$ are collinear is

<ul class="pcm-opts">
<li>(a) $2$</li>
<li>(b) $\dfrac{1}{2}$</li>
<li>(c) $\dfrac{1}{3}$</li>
<li>(d) $3$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** Collinear vectors satisfy $\vec{b}=\lambda\vec{a}$. Then $-2=\lambda$ and $k=-\lambda$, so $k=2$. Equivalently the component ratios match: $\dfrac{1}{-2}=\dfrac{-1}{k}$.

References: [book 12.7 · $\vec{a}=\lambda\vec{b}$]({{ bk | append: '93/' | relative_url }}), [book 12.2 · Illustration 3, parallel vectors]({{ bk | append: '88/' | relative_url }}); class notes [p. 4 · collinear vectors]({{ nt | append: '4/' | relative_url }}), [p. 3 · $\vec{a}=t\vec{b}$]({{ nt | append: '3/' | relative_url }}).

</details>

<div id="q-ex1-6" style="scroll-margin-top:5rem"></div>

**6.** The magnitudes of mutually perpendicular forces $\vec{a}$, $\vec{b}$ and $\vec{c}$ are $2$, $10$ and $11$ respectively. Then the magnitude of its resultant is

<ul class="pcm-opts">
<li>(a) $12$</li>
<li>(b) $15$</li>
<li>(c) $9$</li>
<li>(d) None</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** Mutually perpendicular forces have vanishing pairwise scalar products, so

$$
\lvert\vec{a}+\vec{b}+\vec{c}\rvert^{2}=\lvert\vec{a}\rvert^{2}+\lvert\vec{b}\rvert^{2}+\lvert\vec{c}\rvert^{2}=4+100+121=225.
$$

The resultant has magnitude $15$.

References: [book 12.9 · scalar product]({{ bk | append: '95/' | relative_url }}), [book 12.10 · $\lvert\vec{a}+\vec{b}\rvert^{2}=\lvert\vec{a}\rvert^{2}+\lvert\vec{b}\rvert^{2}+2\vec{a}\cdot\vec{b}$]({{ bk | append: '96/' | relative_url }}), [book 12.3 · parallelogram law]({{ bk | append: '89/' | relative_url }}); class notes [p. 8 · parallelogram law]({{ nt | append: '8/' | relative_url }}).

</details>

<div id="q-ex1-7" style="scroll-margin-top:5rem"></div>

**7.** The direction cosines of the resultant of the vectors $(\hat{i}+\hat{j}+\hat{k})$, $(-\hat{i}+\hat{j}+\hat{k})$, $(\hat{i}-\hat{j}+\hat{k})$ and $(\hat{i}+\hat{j}-\hat{k})$, are

<ul class="pcm-opts-stack">
<li>(a) $\biggl(\dfrac{1}{\sqrt{2}},\dfrac{1}{\sqrt{3}},\dfrac{1}{\sqrt{6}}\biggr)$</li>
<li>(b) $\biggl(\dfrac{1}{\sqrt{6}},\dfrac{1}{\sqrt{6}},\dfrac{1}{\sqrt{6}}\biggr)$</li>
<li>(c) $\biggl(-\dfrac{1}{\sqrt{6}},-\dfrac{1}{\sqrt{6}},-\dfrac{1}{\sqrt{6}}\biggr)$</li>
<li>(d) $\biggl(\dfrac{1}{\sqrt{3}},\dfrac{1}{\sqrt{3}},\dfrac{1}{\sqrt{3}}\biggr)$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** The resultant is $2\hat{i}+2\hat{j}+2\hat{k}$. Its modulus is $2\sqrt{3}$, so the direction cosines are

$$
\ell=m=n=\frac{2}{2\sqrt{3}}=\frac{1}{\sqrt{3}}.
$$

References: [book 12.2 · direction cosines]({{ bk | append: '88/' | relative_url }}), [book 12.3 · addition]({{ bk | append: '89/' | relative_url }}); class notes [p. 32 · direction cosines]({{ nt | append: '32/' | relative_url }}), [p. 33 · direction ratios]({{ nt | append: '33/' | relative_url }}).

</details>

</div>
</div>

<div class="booklet-col" markdown="1">
<div class="pcm-qa-sheet" markdown="1">

<div id="q-ex1-8" style="scroll-margin-top:5rem"></div>

**8.** The position vectors of $P$ and $Q$ are $5\hat{i}+4\hat{j}+a\hat{k}$ and $-\hat{i}+2\hat{j}-2\hat{k}$ respectively. If the distance between them is $7$, then the value of $a$ will be

<ul class="pcm-opts">
<li>(a) $-5,1$</li>
<li>(b) $5,1$</li>
<li>(c) $0,5$</li>
<li>(d) $1,0$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $\overrightarrow{PQ}=-6\hat{i}-2\hat{j}-(2+a)\hat{k}$. Distance $7$ gives

$$
36+4+(a+2)^{2}=49\implies(a+2)^{2}=9\implies a+2=\pm 3.
$$

Hence $a=1$ or $a=-5$.

References: [book 12.5 · distance $\lvert\vec{b}-\vec{a}\rvert$]({{ bk | append: '91/' | relative_url }}), [book 12.2 · modulus]({{ bk | append: '88/' | relative_url }}); class notes [p. 8 · $\overrightarrow{PQ}=\overrightarrow{OQ}-\overrightarrow{OP}$]({{ nt | append: '8/' | relative_url }}), [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-9" style="scroll-margin-top:5rem"></div>

**9.** The perimeter of the triangle whose vertices have the position vectors $(\hat{i}+\hat{j}+\hat{k})$, $(5\hat{i}+3\hat{j}-3\hat{k})$ and $(2\hat{i}+5\hat{j}+9\hat{k})$, is given by

<ul class="pcm-opts">
<li>(a) $15+\sqrt{157}$</li>
<li>(b) $15-\sqrt{157}$</li>
<li>(c) $\sqrt{15}-\sqrt{157}$</li>
<li>(d) $\sqrt{15}+\sqrt{157}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** Label the vertices $A$, $B$, $C$ in the printed order. Then

$$
\overrightarrow{AB}=4\hat{i}+2\hat{j}-4\hat{k},\quad\lvert\overrightarrow{AB}\rvert=6,
$$

$$
\overrightarrow{AC}=\hat{i}+4\hat{j}+8\hat{k},\quad\lvert\overrightarrow{AC}\rvert=9,
$$

$$
\overrightarrow{BC}=-3\hat{i}+2\hat{j}+12\hat{k},\quad\lvert\overrightarrow{BC}\rvert=\sqrt{157}.
$$

The perimeter is $15+\sqrt{157}$.

References: [book 12.5 · side lengths from position vectors]({{ bk | append: '91/' | relative_url }}); class notes [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}), [p. 6 · position vector]({{ nt | append: '6/' | relative_url }}).

</details>

<div id="q-ex1-10" style="scroll-margin-top:5rem"></div>

**10.** The direction cosines of vector $\vec{a}=3\hat{i}+4\hat{j}+5\hat{k}$ in the direction of positive axis of $x$, is

<ul class="pcm-opts">
<li>(a) $\pm\dfrac{3}{\sqrt{50}}$</li>
<li>(b) $\dfrac{4}{\sqrt{50}}$</li>
<li>(c) $\dfrac{3}{\sqrt{50}}$</li>
<li>(d) $-\dfrac{4}{\sqrt{50}}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** $\lvert\vec{a}\rvert=\sqrt{9+16+25}=\sqrt{50}$. The direction cosine with the positive $x$-axis is the $x$-component of the unit vector:

$$
\ell=\frac{3}{\sqrt{50}}.
$$

The printed key on [p. 12.62]({{ bk | append: '148/' | relative_url }}) lists (a). The phrase “positive axis of $x$” fixes the sign, so the computed value is the positive choice in (c).

References: [book 12.2 · $\cos\alpha=x/\lvert\vec{r}\rvert$]({{ bk | append: '88/' | relative_url }}); class notes [p. 32 · direction cosines]({{ nt | append: '32/' | relative_url }}).

</details>

<div id="q-ex1-11" style="scroll-margin-top:5rem"></div>

**11.** The point having position vectors $2\hat{i}+3\hat{j}+4\hat{k}$, $3\hat{i}+4\hat{j}+2\hat{k}$, $4\hat{i}+2\hat{j}+3\hat{k}$ are the vertices of

<ul class="pcm-opts">
<li>(a) Right angled triangle</li>
<li>(b) Isosceles triangle</li>
<li>(c) Equilateral triangle</li>
<li>(d) Collinear</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** The side vectors are $\hat{i}+\hat{j}-2\hat{k}$, $2\hat{i}-\hat{j}-\hat{k}$ and $\hat{i}-2\hat{j}+\hat{k}$. Each has modulus $\sqrt{6}$, so the triangle is equilateral. Equal sides also make it isosceles, but the printed choices treat equilateral as the precise description, matching the key.

References: [book 12.5 · distances from position vectors]({{ bk | append: '91/' | relative_url }}); class notes [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-12" style="scroll-margin-top:5rem"></div>

**12.** If the position vectors of the vertices of a triangle is $6\hat{i}-2\hat{j}+3\hat{k}$, $2\hat{i}+3\hat{j}-6\hat{k}$ and $3\hat{i}+6\hat{j}-2\hat{k}$ then it is

<ul class="pcm-opts">
<li>(a) Right angled</li>
<li>(b) Scalene acute angled</li>
<li>(c) Equilateral</li>
<li>(d) Isosceles</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** The sides are

$$
\overrightarrow{AB}=-4\hat{i}+5\hat{j}-9\hat{k},\quad
\overrightarrow{AC}=-3\hat{i}+8\hat{j}-5\hat{k},\quad
\overrightarrow{BC}=\hat{i}+3\hat{j}+4\hat{k}.
$$

Their moduli $\sqrt{122}$, $7\sqrt{2}$ and $\sqrt{26}$ are all different, so the triangle is scalene. The scalar products $\overrightarrow{AB}\cdot\overrightarrow{AC}=97$, $\overrightarrow{BA}\cdot\overrightarrow{BC}=25$ and $\overrightarrow{CA}\cdot\overrightarrow{CB}=1$ are all positive, so every angle is acute.

References: [book 12.9 · $\vec{a}\cdot\vec{b}>0$ means an acute angle]({{ bk | append: '95/' | relative_url }}), [book 12.5 · side vectors]({{ bk | append: '91/' | relative_url }}); class notes [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-13" style="scroll-margin-top:5rem"></div>

**13.** The vectors $\overrightarrow{AB}=3\hat{i}+4\hat{k}$, and $\overrightarrow{AC}=5\hat{i}-2\hat{j}+4\hat{k}$ are the sides of a triangle $ABC$. The length of the median through $A$ is

<ul class="pcm-opts">
<li>(a) $\sqrt{18}$</li>
<li>(b) $\sqrt{72}$</li>
<li>(c) $\sqrt{33}$</li>
<li>(d) $\sqrt{288}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** If $M$ is the midpoint of $BC$, then $\overrightarrow{AM}=\dfrac{\overrightarrow{AB}+\overrightarrow{AC}}{2}=4\hat{i}-\hat{j}+4\hat{k}$. The length is $\sqrt{16+1+16}=\sqrt{33}$.

References: [book 12.5 · midpoint]({{ bk | append: '91/' | relative_url }}), [book 12.3 · triangle law]({{ bk | append: '89/' | relative_url }}); class notes [p. 13 · midpoint]({{ nt | append: '13/' | relative_url }}), [p. 7 · triangle law]({{ nt | append: '7/' | relative_url }}).

</details>

<div id="q-ex1-14" style="scroll-margin-top:5rem"></div>

**14.** If the position vectors of the vertices $A$, $B$, $C$ of a triangle $ABC$ are $7\hat{j}+10\hat{k}$, $-\hat{i}+6\hat{j}+6\hat{k}$ and $-4\hat{i}+9\hat{j}+6\hat{k}$ respectively, the triangle is

<ul class="pcm-opts">
<li>(a) Equilateral</li>
<li>(b) Isosceles</li>
<li>(c) Scalene</li>
<li>(d) Right angled and isosceles also</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** The side vectors are

$$
\overrightarrow{AB}=-\hat{i}-\hat{j}-4\hat{k},\quad
\overrightarrow{BC}=-3\hat{i}+3\hat{j},\quad
\overrightarrow{CA}=4\hat{i}-2\hat{j}-4\hat{k}.
$$

Then $\lvert\overrightarrow{AB}\rvert=\lvert\overrightarrow{BC}\rvert=3\sqrt{2}$ and $\lvert\overrightarrow{CA}\rvert=6$, so the triangle is isosceles. Also $\overrightarrow{AB}\cdot\overrightarrow{BC}=3-3+0=0$, so $\angle B=90^{\circ}$.

References: [book 12.5 · position vectors of vertices]({{ bk | append: '91/' | relative_url }}), [book 12.9 · perpendicular vectors]({{ bk | append: '95/' | relative_url }}); class notes [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-15" style="scroll-margin-top:5rem"></div>

**15.** The figure formed by the four points $\hat{i}+\hat{j}-\hat{k}$, $2\hat{i}+3\hat{j}$, $3\hat{i}+5\hat{j}-2\hat{k}$ and $\hat{k}-\hat{j}$ is

<ul class="pcm-opts">
<li>(a) Rectangle</li>
<li>(b) Parallelogram</li>
<li>(c) Trapezium</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** Take the points in printed order as $A$, $B$, $C$, $D$. Then

$$
\overrightarrow{AB}=\hat{i}+2\hat{j}+\hat{k},\quad
\overrightarrow{BC}=\hat{i}+2\hat{j}-2\hat{k},\quad
\overrightarrow{AD}=-\hat{i}-2\hat{j}+2\hat{k}=-\overrightarrow{BC}.
$$

So $AD\parallel BC$. The other pair is not parallel: $\overrightarrow{DC}=3\hat{i}+6\hat{j}-3\hat{k}$ is not a scalar multiple of $\overrightarrow{AB}$. Exactly one pair of opposite sides is parallel, so the figure is a trapezium. The four points are coplanar because $\overrightarrow{AB}\cdot(\overrightarrow{AC}\times\overrightarrow{AD})=0$.

References: [book 12.7 · coplanar points]({{ bk | append: '93/' | relative_url }}), [book 12.3 · parallelogram law]({{ bk | append: '89/' | relative_url }}); class notes [p. 16 · coplanar vectors]({{ nt | append: '16/' | relative_url }}), [p. 3 · parallel vectors]({{ nt | append: '3/' | relative_url }}).

</details>

<div id="q-ex1-16" style="scroll-margin-top:5rem"></div>

**16.** If $P$ and $Q$ be the middle points of the sides $BC$ and $CD$ of the parallelogram $ABCD$, then $\overrightarrow{AP}+\overrightarrow{AQ}=$

<ul class="pcm-opts">
<li>(a) $\overrightarrow{AC}$</li>
<li>(b) $\dfrac{1}{2}\overrightarrow{AC}$</li>
<li>(c) $\dfrac{2}{3}\overrightarrow{AC}$</li>
<li>(d) $\dfrac{3}{2}\overrightarrow{AC}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** Take $A$ as origin, $\overrightarrow{AB}=\vec{b}$ and $\overrightarrow{AD}=\vec{d}$. Then $C$ has position vector $\vec{b}+\vec{d}$, $P$ has $\dfrac{\vec{b}+(\vec{b}+\vec{d})}{2}=\vec{b}+\dfrac{\vec{d}}{2}$, and $Q$ has $\dfrac{(\vec{b}+\vec{d})+\vec{d}}{2}=\dfrac{\vec{b}}{2}+\vec{d}$. Adding,

$$
\overrightarrow{AP}+\overrightarrow{AQ}=\frac{3}{2}(\vec{b}+\vec{d})=\frac{3}{2}\overrightarrow{AC}.
$$

This is the same midpoint construction as Illustration 9 on the position-vector page.

References: [book 12.5 · Illustration 9, midpoints of a parallelogram]({{ bk | append: '91/' | relative_url }}), [book 12.3 · parallelogram law]({{ bk | append: '89/' | relative_url }}); class notes [p. 13 · midpoint]({{ nt | append: '13/' | relative_url }}), [p. 8 · parallelogram law]({{ nt | append: '8/' | relative_url }}).

</details>

<p class="q-fn" style="margin:0.4rem 0 0;font-size:0.82em;color:#57534e">Mathematics · 12.26. Solutions are added commentary. Answer key: <a href="{{ bk | append: '148/' | relative_url }}">p. 12.62</a>.</p>

</div>
</div>

</div>
</div>
