---
layout: default
title: "Typed p. 23"
notes_page: 23
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=23 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### First-order linear DE
{: .notebook-manuscript-heading}

<div class="notebook-yellow-box" markdown="1">

$$
\frac{\mathrm{d}v}{\mathrm{d}x}+P(x)\,v=Q(x)
$$

</div>

The box on the scan is cramped; the next line is the $v$-multiplied form of $\mathrm{d}v/\mathrm{d}x+P(x)v=Q(x)$.

$$
v\frac{\mathrm{d}v}{\mathrm{d}x}+P(x)\,v^{2}=Q(x)\,v
$$

With integrating factor $v(x)$,

$$
\int \mathrm{d}\bigl(y(x)\,v(x)\bigr)=\int Q(x)\,v(x)\,\mathrm{d}x
$$

$$
\Rightarrow\quad y(x)\,v(x)=\int Q(x)\,v(x)\,\mathrm{d}x
$$

$$
\Rightarrow\quad y(x)=\frac{1}{v(x)}\int Q(x)\,v(x)\,\mathrm{d}x
$$

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Q. Force on the floor
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p23_fig01_floor.png" drawn="p23_fig01_floor.svg" alt="Chain of linear density mu falling onto the floor; find F of y" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

Sol.

<div class="notebook-yellow-box" markdown="1">

$$
F(y)=\mu g y+\mu v^{2}
$$

</div>

<details class="notebook-explain" markdown="1">
<summary>Why $F(y)=\mu g y+\mu v^{2}$, and the force on the floor</summary>

<div class="notebook-explain-body" markdown="1">

**Setup.** A chain of linear mass density $\mu$ lies in a heap on the floor. Its top end is pulled straight up at constant speed $v$. When the top is at height $y$, a length $y$ of chain is off the floor and moving at speed $v$. The rest is still at rest in the heap.

**Momentum of the moving part.** The hanging part has mass $\mu y$, so its momentum is

$$
p=\mu y\,v .
$$

$v$ is constant, but $y$ keeps growing because new links are lifted off the heap. So $p$ changes at the rate

$$
\frac{\mathrm{d}p}{\mathrm{d}t}=\mu v\,\frac{\mathrm{d}y}{\mathrm{d}t}=\mu v^{2}.
$$

**Newton's second law for the hanging part.** Two external forces act on it: the pull $F$ upward and its weight $\mu g y$ downward.

$$
F-\mu g y=\frac{\mathrm{d}p}{\mathrm{d}t}=\mu v^{2}
\quad\Rightarrow\quad
F(y)=\mu g y+\mu v^{2}.
$$

- $\mu g y$ holds up the weight of the part already in the air.
- $\mu v^{2}$ is the extra force needed to jerk each new link from rest up to speed $v$. In time $\mathrm{d}t$ a mass $\mu v\,\mathrm{d}t$ gains speed $v$, so momentum $\mu v^{2}\,\mathrm{d}t$ is added.

**Force on the floor.** For a chain of total length $L$, the part still on the floor has length $L-y$ and is at rest. For an ideal chain, the link being lifted gets its momentum from the tension above it, not from the floor. So the floor only supports the heap:

$$
N=\mu g\,(L-y).
$$

**Check with the whole chain.** External forces on the whole chain are $F$, $N$ and the weight $\mu g L$. The whole chain's momentum also changes at the rate $\mu v^{2}$:

$$
F+N-\mu g L=\bigl(\mu g y+\mu v^{2}\bigr)+\mu g(L-y)-\mu g L=\mu v^{2}. \checkmark
$$

Compare this with a chain *falling* onto the floor. There the floor has to stop each link, so it takes an extra $\mu v^{2}$ on top of the weight resting on it.

</div>
</details>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-23/' | relative_url }}">Scan p.&nbsp;23</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-22/' | relative_url }}">&larr; Typed p.&nbsp;22</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-24/' | relative_url }}">Typed p.&nbsp;24 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
