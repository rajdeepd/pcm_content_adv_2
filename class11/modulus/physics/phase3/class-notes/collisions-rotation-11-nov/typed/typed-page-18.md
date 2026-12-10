---
layout: default
title: "Typed p. 18"
notes_page: 18
parent: Typed pages
grand_parent: "Collisions & Rotation — 11 Nov"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=18 total=29 first=1 title="Collisions & Rotation — 11 Nov" base="/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov" cleaned=true toc="phys_classnotes_ph3_nov11_toc" toc_book="phys-ph3-nov11" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Proof of $W = \int \tau\,\mathrm{d}\theta$
{: .notebook-manuscript-heading}

A force $\mathbf{F}$ acts at a point $P$ of the rotating body, at position $\mathbf{r}$ from the axis.

$$\mathrm{d}W = \mathbf{F}\cdot\mathrm{d}\mathbf{r}.$$

$$\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r} \implies \mathrm{d}\mathbf{r} = \mathrm{d}\boldsymbol{\theta}\times\mathbf{r}.$$

$$\mathrm{d}W = \mathbf{F}\cdot(\mathrm{d}\boldsymbol{\theta}\times\mathbf{r}).$$

The scalar triple product gives $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C}) = \mathbf{B}\cdot(\mathbf{C}\times\mathbf{A})$, so

$$\mathrm{d}W = \mathrm{d}\boldsymbol{\theta}\cdot(\mathbf{r}\times\mathbf{F}) = \mathrm{d}\boldsymbol{\theta}\cdot\boldsymbol{\tau}.$$

<div class="notebook-yellow-box" markdown="1">

$$W = \int \tau\,\mathrm{d}\theta.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-17/' | relative_url }}">&larr; p.&nbsp;17</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-19/' | relative_url }}">p.&nbsp;19 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-18/' | relative_url }}">Scan p.&nbsp;18</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
