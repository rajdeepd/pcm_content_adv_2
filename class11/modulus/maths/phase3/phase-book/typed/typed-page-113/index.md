---
layout: default
title: "Typed p. 12.27"
book_page: "12.27"
scan: 113
nav_order: 113
parent: Typed pages
grand_parent: Maths Ph-3 Phase Book
description: "Vectors Exercise-1 Q17–Q35 with solutions — booklet p. 12.27 (scan 113)"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_mathph3_typed_nav.html scan=113 book_page="12.27" chapter="Vectors · Exercise-1" %}

{% assign bk = '/class11/modulus/maths/phase3/phase-book/scan/scan-page-' %}
{% assign nt = '/class11/modulus/maths/phase3/class-notes/vectors-15-dec/typed/typed-page-' %}

<div class="booklet-page booklet-page--modulus booklet-page--mathph3-ex">
<div class="booklet-spread">

<div class="booklet-col" markdown="1">
<div class="pcm-qa-sheet" markdown="1">

<div id="q-ex1-17" style="scroll-margin-top:5rem"></div>

**17.** What should be added in vector $\vec{a}=3\hat{i}+4\hat{j}-2\hat{k}$ to get its resultant a unit vector $\hat{i}$

<ul class="pcm-opts">
<li>(a) $-2\hat{i}-4\hat{j}+2\hat{k}$</li>
<li>(b) $-2\hat{i}+4\hat{j}-2\hat{k}$</li>
<li>(c) $2\hat{i}+4\hat{j}-2\hat{k}$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** The required sum is $\hat{i}$, so the added vector is $\hat{i}-\vec{a}=-2\hat{i}-4\hat{j}+2\hat{k}$. Check: $\vec{a}+(-2\hat{i}-4\hat{j}+2\hat{k})=\hat{i}$.

References: [book 12.1 · unit vector $\hat{i}$]({{ bk | append: '87/' | relative_url }}), [book 12.3 · addition and subtraction]({{ bk | append: '89/' | relative_url }}); class notes [p. 4 · unit vector]({{ nt | append: '4/' | relative_url }}), [p. 7 · triangle law]({{ nt | append: '7/' | relative_url }}).

</details>

<div id="q-ex1-18" style="scroll-margin-top:5rem"></div>

**18.** If $\vec{a}=\hat{i}+2\hat{j}+3\hat{k}$, $\vec{b}=-\hat{i}+2\hat{j}+\hat{k}$ and $\vec{c}=3\hat{i}+\hat{j}$, then the unit vector along their resultant is

<ul class="pcm-opts">
<li>(a) $3\hat{i}+5\hat{j}+4\hat{k}$</li>
<li>(b) $\dfrac{3\hat{i}+5\hat{j}+4\hat{k}}{50}$</li>
<li>(c) $\dfrac{3\hat{i}+5\hat{j}+4\hat{k}}{5\sqrt{2}}$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** The resultant is $3\hat{i}+5\hat{j}+4\hat{k}$. Its modulus is $\sqrt{9+25+16}=\sqrt{50}=5\sqrt{2}$, so the unit vector is $\dfrac{3\hat{i}+5\hat{j}+4\hat{k}}{5\sqrt{2}}$.

References: [book 12.1 · unit vector]({{ bk | append: '87/' | relative_url }}), [book 12.2 · Illustration 2]({{ bk | append: '88/' | relative_url }}), [book 12.3 · addition]({{ bk | append: '89/' | relative_url }}); class notes [p. 4 · unit vector]({{ nt | append: '4/' | relative_url }}), [p. 13 · magnitude]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-19" style="scroll-margin-top:5rem"></div>

**19.** If $D$, $E$, $F$ be the middle points of the sides $BC$, $CA$ and $AB$ of the triangle $ABC$, then $\overrightarrow{AD}+\overrightarrow{BE}+\overrightarrow{CF}$ is

<ul class="pcm-opts">
<li>(a) A zero vector</li>
<li>(b) A unit vector</li>
<li>(c) vector with magnitude $3$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** With position vectors $\vec{a}$, $\vec{b}$, $\vec{c}$,

$$
\overrightarrow{AD}=\frac{\vec{b}+\vec{c}}{2}-\vec{a},\quad
\overrightarrow{BE}=\frac{\vec{c}+\vec{a}}{2}-\vec{b},\quad
\overrightarrow{CF}=\frac{\vec{a}+\vec{b}}{2}-\vec{c}.
$$

The sum is $\vec{0}$.

References: [book 12.5 · midpoint]({{ bk | append: '91/' | relative_url }}), [book 12.3 · addition]({{ bk | append: '89/' | relative_url }}); class notes [p. 13 · midpoint]({{ nt | append: '13/' | relative_url }}), [p. 4 · zero vector]({{ nt | append: '4/' | relative_url }}).

</details>

<div id="q-ex1-20" style="scroll-margin-top:5rem"></div>

**20.** If $\vec{a}$ and $\vec{b}$ are the position vectors of $A$ and $B$ respectively, then the position vector of a point $C$ on $AB$ produced such that $\overrightarrow{AC}=3\overrightarrow{AB}$ is

<ul class="pcm-opts">
<li>(a) $3\vec{a}-\vec{b}$</li>
<li>(b) $3\vec{b}-\vec{a}$</li>
<li>(c) $3\vec{a}-2\vec{b}$</li>
<li>(d) $3\vec{b}-2\vec{a}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** $\overrightarrow{AC}=3\overrightarrow{AB}$ means $\vec{c}-\vec{a}=3(\vec{b}-\vec{a})$, so $\vec{c}=3\vec{b}-2\vec{a}$. The point $C$ lies on $AB$ produced beyond $B$.

References: [book 12.5 · position vector and $\overrightarrow{AB}=\vec{b}-\vec{a}$]({{ bk | append: '91/' | relative_url }}), [book 12.3 · scalar multiple]({{ bk | append: '89/' | relative_url }}); class notes [p. 6 · scalar multiple and position vector]({{ nt | append: '6/' | relative_url }}), [p. 8 · $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$]({{ nt | append: '8/' | relative_url }}).

</details>

<div id="q-ex1-21" style="scroll-margin-top:5rem"></div>

**21.** If $ABCD$ is a parallelogram and the position vectors of $A$, $B$, $C$ are $\hat{i}+3\hat{j}+5\hat{k}$, $\hat{i}+\hat{j}+\hat{k}$ and $7\hat{i}+7\hat{j}+7\hat{k}$, then the position vector of $D$ will be

<ul class="pcm-opts">
<li>(a) $7\hat{i}+5\hat{j}+3\hat{k}$</li>
<li>(b) $7\hat{i}+9\hat{j}+11\hat{k}$</li>
<li>(c) $9\hat{i}+11\hat{j}+13\hat{k}$</li>
<li>(d) $8\hat{i}+8\hat{j}+8\hat{k}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** In parallelogram $ABCD$, $\overrightarrow{AB}=\overrightarrow{DC}$, so $\vec{d}=\vec{a}+\vec{c}-\vec{b}=7\hat{i}+9\hat{j}+11\hat{k}$.

References: [book 12.3 · parallelogram law]({{ bk | append: '89/' | relative_url }}), [book 12.5 · Illustration 9]({{ bk | append: '91/' | relative_url }}); class notes [p. 8 · parallelogram law]({{ nt | append: '8/' | relative_url }}), [p. 2 · equal vectors]({{ nt | append: '2/' | relative_url }}).

</details>

<div id="q-ex1-22" style="scroll-margin-top:5rem"></div>

**22.** $A$ and $B$ are two points. The position vector of $A$ is $6\vec{b}-2\vec{a}$. A point $P$ divides the line $AB$ in the ratio $1:2$. If $\vec{a}-\vec{b}$ is the position vector of $P$, then the position vector of $B$ is given by

<ul class="pcm-opts">
<li>(a) $7\vec{a}-15\vec{b}$</li>
<li>(b) $7\vec{a}+15\vec{b}$</li>
<li>(c) $15\vec{a}-7\vec{b}$</li>
<li>(d) $15\vec{a}+7\vec{b}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $P$ divides $AB$ in the ratio $1:2$, so

$$
\vec{a}-\vec{b}=\frac{2(6\vec{b}-2\vec{a})+\overrightarrow{OB}}{3}.
$$

Then $3\vec{a}-3\vec{b}=12\vec{b}-4\vec{a}+\overrightarrow{OB}$, hence $\overrightarrow{OB}=7\vec{a}-15\vec{b}$.

References: [book 12.5 · internal division]({{ bk | append: '91/' | relative_url }}); class notes [p. 13 · section formula]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-23" style="scroll-margin-top:5rem"></div>

**23.** In a triangle $ABC$, if $2\overrightarrow{AC}=3\overrightarrow{CB}$, then $2\overrightarrow{OA}+3\overrightarrow{OB}$ equals

<ul class="pcm-opts">
<li>(a) $5\overrightarrow{OC}$</li>
<li>(b) $-\overrightarrow{OC}$</li>
<li>(c) $\overrightarrow{OC}$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $2(\vec{c}-\vec{a})=3(\vec{b}-\vec{c})$ rearranges to $2\vec{a}+3\vec{b}=5\vec{c}$. Therefore $2\overrightarrow{OA}+3\overrightarrow{OB}=5\overrightarrow{OC}$.

References: [book 12.5 · position vectors]({{ bk | append: '91/' | relative_url }}), [book 12.7 · collinear relation]({{ bk | append: '93/' | relative_url }}); class notes [p. 16 · collinear points]({{ nt | append: '16/' | relative_url }}), [p. 8 · $\overrightarrow{AC}=\overrightarrow{OC}-\overrightarrow{OA}$]({{ nt | append: '8/' | relative_url }}).

</details>

<div id="q-ex1-24" style="scroll-margin-top:5rem"></div>

**24.** If $D,E,F$ are respectively the mid points of $AB,AC$ and $BC$ in $\triangle ABC$, then $\overrightarrow{BE}+\overrightarrow{AF}=$

<ul class="pcm-opts">
<li>(a) $\overrightarrow{DC}$</li>
<li>(b) $\dfrac{1}{2}\overrightarrow{BF}$</li>
<li>(c) $2\overrightarrow{BF}$</li>
<li>(d) $\dfrac{3}{2}\overrightarrow{BF}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** With position vectors $\vec{a}$, $\vec{b}$, $\vec{c}$,

$$
\overrightarrow{BE}=\frac{\vec{a}+\vec{c}}{2}-\vec{b},\qquad
\overrightarrow{AF}=\frac{\vec{b}+\vec{c}}{2}-\vec{a}.
$$

The sum is $\vec{c}-\dfrac{\vec{a}+\vec{b}}{2}=\overrightarrow{DC}$, because $D$ is the midpoint of $AB$.

References: [book 12.5 · midpoint]({{ bk | append: '91/' | relative_url }}); class notes [p. 13 · midpoint]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-25" style="scroll-margin-top:5rem"></div>

**25.** If three points $A$, $B$, $C$ are collinear, whose position vectors are $\hat{i}-2\hat{j}-8\hat{k}$, $5\hat{i}-2\hat{k}$ and $11\hat{i}+3\hat{j}+7\hat{k}$ respectively, then the ratio in which $B$ divides $AC$ is

<ul class="pcm-opts">
<li>(a) $1:2$</li>
<li>(b) $2:3$</li>
<li>(c) $2:1$</li>
<li>(d) $1:1$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** $\overrightarrow{AB}=4\hat{i}+2\hat{j}+6\hat{k}=2(2\hat{i}+\hat{j}+3\hat{k})$ and $\overrightarrow{BC}=6\hat{i}+3\hat{j}+9\hat{k}=3(2\hat{i}+\hat{j}+3\hat{k})$. So $B$ divides $AC$ in the ratio $AB:BC=2:3$.

References: [book 12.5 · section formula]({{ bk | append: '91/' | relative_url }}), [book 12.7 · collinear points]({{ bk | append: '93/' | relative_url }}); class notes [p. 13 · section formula]({{ nt | append: '13/' | relative_url }}), [p. 16 · collinear points]({{ nt | append: '16/' | relative_url }}).

</details>

<div id="q-ex1-26" style="scroll-margin-top:5rem"></div>

**26.** If $ABCDEF$ is a regular hexagon and $\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}+\overrightarrow{AE}+\overrightarrow{AF}=\lambda\overrightarrow{AD}$, then $\lambda=$

<ul class="pcm-opts">
<li>(a) $2$</li>
<li>(b) $3$</li>
<li>(c) $4$</li>
<li>(d) $6$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** Place the hexagon on the unit circle with $A$ at $(1,0)$. Then

$$
\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}+\overrightarrow{AE}+\overrightarrow{AF}=(-6,0)=3\overrightarrow{AD},
$$

since $\overrightarrow{AD}=(-2,0)$. The same count follows from symmetry: the five vectors from $A$ pair as $\overrightarrow{AB}+\overrightarrow{AF}$, $\overrightarrow{AC}+\overrightarrow{AE}$ and the diameter $\overrightarrow{AD}$, and each pair is a multiple of $\overrightarrow{AD}$.

References: [book 12.3 · addition of vectors]({{ bk | append: '89/' | relative_url }}), [book 12.2 · components]({{ bk | append: '88/' | relative_url }}); class notes [p. 8 · polygon law]({{ nt | append: '8/' | relative_url }}), [p. 12 · components]({{ nt | append: '12/' | relative_url }}).

</details>

</div>
</div>

<div class="booklet-col" markdown="1">
<div class="pcm-qa-sheet" markdown="1">

<div id="q-ex1-27" style="scroll-margin-top:5rem"></div>

**27.** $A$, $B$, $C$, $D$, $E$ are five coplanar points, then $\overrightarrow{DA}+\overrightarrow{DB}+\overrightarrow{DC}+\overrightarrow{AE}+\overrightarrow{BE}+\overrightarrow{CE}$ is equal to

<ul class="pcm-opts">
<li>(a) $\overrightarrow{DE}$</li>
<li>(b) $3\overrightarrow{DE}$</li>
<li>(c) $2\overrightarrow{DE}$</li>
<li>(d) $4\overrightarrow{EB}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** Write every vector from a common origin:

$$
(\vec{a}-\vec{d})+(\vec{b}-\vec{d})+(\vec{c}-\vec{d})+(\vec{e}-\vec{a})+(\vec{e}-\vec{b})+(\vec{e}-\vec{c})=3(\vec{e}-\vec{d})=3\overrightarrow{DE}.
$$

Coplanarity is not required for this identity.

References: [book 12.5 · $\overrightarrow{AB}=\vec{b}-\vec{a}$]({{ bk | append: '91/' | relative_url }}), [book 12.3 · addition]({{ bk | append: '89/' | relative_url }}); class notes [p. 8 · $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$]({{ nt | append: '8/' | relative_url }}), [p. 16 · coplanar vectors]({{ nt | append: '16/' | relative_url }}).

</details>

<div id="q-ex1-28" style="scroll-margin-top:5rem"></div>

**28.** If three points $A$, $B$ and $C$ have position vectors $(1,x,3)$, $(3,4,7)$ and $(y,-2,-5)$ respectively and if they are collinear, then $(x,y)=$

<ul class="pcm-opts">
<li>(a) $(2,-3)$</li>
<li>(b) $(-2,3)$</li>
<li>(c) $(2,3)$</li>
<li>(d) $(-2,-3)$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $\overrightarrow{AB}=(2,4-x,4)$ and $\overrightarrow{AC}=(y-1,-2-x,-8)$. Collinear points have parallel joining vectors, and $\dfrac{4}{-8}=-\dfrac12$, so

$$
\frac{2}{y-1}=-\frac12\implies y=-3,
$$

$$
\frac{4-x}{-2-x}=-\frac12\implies x=2.
$$

References: [book 12.7 · test of collinearity]({{ bk | append: '93/' | relative_url }}), [book 12.2 · Illustration 3]({{ bk | append: '88/' | relative_url }}); class notes [p. 16 · collinear points]({{ nt | append: '16/' | relative_url }}), [p. 3 · parallel vectors]({{ nt | append: '3/' | relative_url }}).

</details>

<div id="q-ex1-29" style="scroll-margin-top:5rem"></div>

**29.** Let $\vec{a}$ and $\vec{b}$ be two unit vectors inclined at an angle $\theta$, then $\sin(\theta/2)$ is equal to

<ul class="pcm-opts">
<li>(a) $\dfrac{1}{2}\lvert\vec{a}-\vec{b}\rvert$</li>
<li>(b) $\dfrac{1}{2}\lvert\vec{a}+\vec{b}\rvert$</li>
<li>(c) $\lvert\vec{a}-\vec{b}\rvert$</li>
<li>(d) $\lvert\vec{a}+\vec{b}\rvert$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** For unit vectors,

$$
\lvert\vec{a}-\vec{b}\rvert^{2}=2-2\cos\theta=4\sin^{2}\frac{\theta}{2}.
$$

Hence $\lvert\vec{a}-\vec{b}\rvert=2\sin(\theta/2)$ for $\theta\in[0,\pi]$, so $\sin(\theta/2)=\dfrac12\lvert\vec{a}-\vec{b}\rvert$.

References: [book 12.10 · $\lvert\vec{a}-\vec{b}\rvert^{2}=\lvert\vec{a}\rvert^{2}+\lvert\vec{b}\rvert^{2}-2\vec{a}\cdot\vec{b}$]({{ bk | append: '96/' | relative_url }}), [book 12.9 · scalar product]({{ bk | append: '95/' | relative_url }}); class notes [p. 4 · unit vector]({{ nt | append: '4/' | relative_url }}).

</details>

<div id="q-ex1-30" style="scroll-margin-top:5rem"></div>

**30.** The position vector of a point $C$ with respect to $B$ is $\hat{i}+\hat{j}$ and that of $B$ with respect to $A$ is $\hat{i}-\hat{j}$. The position vector of $C$ with respect to $A$ is

<ul class="pcm-opts">
<li>(a) $2\hat{i}$</li>
<li>(b) $2\hat{j}$</li>
<li>(c) $-2\hat{j}$</li>
<li>(d) $-2\hat{i}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $\overrightarrow{BC}=\hat{i}+\hat{j}$ and $\overrightarrow{AB}=\hat{i}-\hat{j}$. By the triangle law,

$$
\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=2\hat{i}.
$$

References: [book 12.3 · triangle law]({{ bk | append: '89/' | relative_url }}), [book 12.2 · position vector]({{ bk | append: '88/' | relative_url }}); class notes [p. 7 · position relative to $A$, triangle law]({{ nt | append: '7/' | relative_url }}).

</details>

<div id="q-ex1-31" style="scroll-margin-top:5rem"></div>

**31.** If $4\hat{i}+7\hat{j}+8\hat{k}$, $2\hat{i}+3\hat{j}+4\hat{k}$ and $2\hat{i}+5\hat{j}+7\hat{k}$ are the position vectors of the vertices $A$, $B$ and $C$ respectively of triangle $ABC$. The position vector of the point where the bisector of angle $A$ meets $BC$ is

<ul class="pcm-opts-stack">
<li>(a) $\dfrac{1}{3}(6\hat{i}+13\hat{j}+18\hat{k})$</li>
<li>(b) $\dfrac{2}{3}(6\hat{i}+12\hat{j}-8\hat{k})$</li>
<li>(c) $\dfrac{1}{3}(-6\hat{i}-8\hat{j}-9\hat{k})$</li>
<li>(d) $\dfrac{2}{3}(-6\hat{i}-12\hat{j}+8\hat{k})$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** $\lvert\overrightarrow{AB}\rvert=6$ and $\lvert\overrightarrow{AC}\rvert=3$. The internal bisector meets $BC$ at $D$ with $BD:DC=\lvert AB\rvert:\lvert AC\rvert=2:1$, so

$$
\vec{d}=\frac{1\cdot\vec{b}+2\cdot\vec{c}}{3}=\frac{6\hat{i}+13\hat{j}+18\hat{k}}{3}.
$$

References: [book 12.11 · Illustration 23, bisector divides $BC$ in $\lvert AB\rvert:\lvert AC\rvert$]({{ bk | append: '97/' | relative_url }}), [book 12.5 · section formula]({{ bk | append: '91/' | relative_url }}); class notes [p. 30 · angle bisector]({{ nt | append: '30/' | relative_url }}), [p. 13 · section formula]({{ nt | append: '13/' | relative_url }}).

</details>

<div id="q-ex1-32" style="scroll-margin-top:5rem"></div>

**32.** The position vectors of four points $P$, $Q$, $R$, $S$ are $2\vec{a}+4\vec{c}$, $5\vec{a}+3\sqrt{3}\,\vec{b}+4\vec{c}$, $-2\sqrt{3}\,\vec{b}+\vec{c}$ and $2\vec{a}+\vec{c}$ respectively, then

<ul class="pcm-opts-stack">
<li>(a) $\overrightarrow{PQ}$ is parallel to $\overrightarrow{RS}$</li>
<li>(b) $\overrightarrow{PQ}$ is not parallel to $\overrightarrow{RS}$</li>
<li>(c) $\overrightarrow{PQ}$ is equal to $\overrightarrow{RS}$</li>
<li>(d) $\overrightarrow{PQ}$ is parallel and equal to $\overrightarrow{RS}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).**

$$
\overrightarrow{PQ}=3\vec{a}+3\sqrt{3}\,\vec{b}=3(\vec{a}+\sqrt{3}\,\vec{b}),
$$

$$
\overrightarrow{RS}=2\vec{a}+2\sqrt{3}\,\vec{b}=2(\vec{a}+\sqrt{3}\,\vec{b}).
$$

The two vectors are parallel. They are not equal, because the scalars $3$ and $2$ differ.

References: [book 12.7 · parallel vectors]({{ bk | append: '93/' | relative_url }}), [book 12.5 · joining vector]({{ bk | append: '91/' | relative_url }}); class notes [p. 2 · equal and parallel vectors]({{ nt | append: '2/' | relative_url }}), [p. 3 · $\vec{a}=t\vec{b}$]({{ nt | append: '3/' | relative_url }}).

</details>

<div id="q-ex1-33" style="scroll-margin-top:5rem"></div>

**33.** A vector whose modulus is $\sqrt{51}$ and makes the same angle with $\vec{a}=\dfrac{\hat{i}-2\hat{j}+2\hat{k}}{3}$, $\vec{b}=\dfrac{-4\hat{i}-3\hat{k}}{5}$ and $\vec{c}=\hat{j}$, will be

<ul class="pcm-opts">
<li>(a) $5\hat{i}+5\hat{j}+\hat{k}$</li>
<li>(b) $5\hat{i}+\hat{j}-5\hat{k}$</li>
<li>(c) $5\hat{i}+\hat{j}+5\hat{k}$</li>
<li>(d) $\pm(5\hat{i}-\hat{j}-5\hat{k})$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (d).** The three given vectors are unit vectors, so a vector $\vec{r}=x\hat{i}+y\hat{j}+z\hat{k}$ that makes the same angle with each of them satisfies $\vec{r}\cdot\vec{a}=\vec{r}\cdot\vec{b}=\vec{r}\cdot\vec{c}$. That gives $x=-5y$ and $z=5y$. The modulus condition $51y^{2}=51$ yields $y=\pm 1$, hence $\vec{r}=\pm(5\hat{i}-\hat{j}-5\hat{k})$.

References: [book 12.9 · angle between two vectors]({{ bk | append: '95/' | relative_url }}), [book 12.2 · unit vector]({{ bk | append: '88/' | relative_url }}); class notes [p. 4 · unit vector]({{ nt | append: '4/' | relative_url }}), [p. 32 · direction cosines]({{ nt | append: '32/' | relative_url }}).

</details>

<div id="q-ex1-34" style="scroll-margin-top:5rem"></div>

**34.** If $OP=8$ and $\overrightarrow{OP}$ makes angles $45^{\circ}$ and $60^{\circ}$ with $OX$-axis and $OY$-axis respectively, then $\overrightarrow{OP}=$

<ul class="pcm-opts">
<li>(a) $8(\sqrt{2}\,\hat{i}+\hat{j}\pm\hat{k})$</li>
<li>(b) $4(\sqrt{2}\,\hat{i}+\hat{j}\pm\hat{k})$</li>
<li>(c) $\dfrac{1}{4}(\sqrt{2}\,\hat{i}+\hat{j}\pm\hat{k})$</li>
<li>(d) $\dfrac{1}{8}(\sqrt{2}\,\hat{i}+\hat{j}\pm\hat{k})$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** The direction cosines are $\ell=\cos 45^{\circ}=\dfrac{1}{\sqrt{2}}$ and $m=\cos 60^{\circ}=\dfrac12$. Then $n^{2}=1-\dfrac12-\dfrac14=\dfrac14$, so $n=\pm\dfrac12$. Therefore

$$
\overrightarrow{OP}=8\biggl(\frac{1}{\sqrt{2}}\hat{i}+\frac12\hat{j}\pm\frac12\hat{k}\biggr)=4(\sqrt{2}\,\hat{i}+\hat{j}\pm\hat{k}).
$$

References: [book 12.2 · direction cosines and $\ell^{2}+m^{2}+n^{2}=1$]({{ bk | append: '88/' | relative_url }}); class notes [p. 32 · direction cosines]({{ nt | append: '32/' | relative_url }}), [p. 33 · direction ratios]({{ nt | append: '33/' | relative_url }}).

</details>

<div id="q-ex1-35" style="scroll-margin-top:5rem"></div>

**35.** $3\overrightarrow{OD}+\overrightarrow{DA}+\overrightarrow{DB}+\overrightarrow{DC}=$

<ul class="pcm-opts">
<li>(a) $\overrightarrow{OA}+\overrightarrow{OB}-\overrightarrow{OC}$</li>
<li>(b) $\overrightarrow{OA}+\overrightarrow{OB}-\overrightarrow{BD}$</li>
<li>(c) $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$</li>
<li>(d) None of these</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** $\overrightarrow{DA}=\overrightarrow{OA}-\overrightarrow{OD}$, and likewise for $B$ and $C$. The left-hand side collapses to $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}$.

References: [book 12.5 · position vector]({{ bk | append: '91/' | relative_url }}), [book 12.3 · addition]({{ bk | append: '89/' | relative_url }}); class notes [p. 8 · $\overrightarrow{DA}=\overrightarrow{OA}-\overrightarrow{OD}$]({{ nt | append: '8/' | relative_url }}), [p. 6 · position vector]({{ nt | append: '6/' | relative_url }}).

</details>

<p class="q-fn" style="margin:0.4rem 0 0;font-size:0.82em;color:#57534e">Vectors · 12.27. Solutions are added commentary. Answer key: <a href="{{ bk | append: '148/' | relative_url }}">p. 12.62</a>.</p>

</div>
</div>

</div>
</div>
