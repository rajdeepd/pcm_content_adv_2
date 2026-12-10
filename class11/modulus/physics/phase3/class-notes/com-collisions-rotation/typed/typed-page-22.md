---
layout: default
title: "Typed p. 22"
notes_page: 22
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=22 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Ledge chain — final speed
{: .notebook-manuscript-heading}

<div class="notebook-yellow-box" markdown="1">

$$
v=\sqrt{2gh\ln\Bigl(\frac{e\ell}{h}\Bigr)}
$$

</div>

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

This box finishes the ledge problem from the previous page. The motion there happens in two stages.

**Stage 1: the chain slides off the table.** The hanging length stays $h$, because the part that reaches the floor piles up and stops. The moving part is the length still on the table plus the hanging $h$. Only the weight of the hanging part, $\lambda hg$, drives it. This stage ends when the last of the chain leaves the table edge:

$$
v_{1}^{2}=2gh\ln\frac{\ell}{h}.
$$

**Stage 2: the last length $h$ falls freely.** Nothing on the table holds it back any more, so its top end falls a height $h$ under gravity alone:

$$
v^{2}=v_{1}^{2}+2gh=2gh\left(\ln\frac{\ell}{h}+1\right).
$$

**Combining the logs.** Since $1=\ln e$,

$$
\ln\frac{\ell}{h}+1=\ln\frac{\ell}{h}+\ln e=\ln\frac{e\ell}{h},
$$

which gives the boxed result. Here $e\approx 2.718$ is the base of the natural log.

**Check.** If $\ell=h$, the whole chain is already hanging. Then $\ln(e\ell/h)=1$ and $v=\sqrt{2gh}$, which is plain free fall through $h$.

</div>

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Q. Folded chain
{: .notebook-manuscript-heading}

A chain of length $\ell$ is connected like this. You cut the string so it falls like this. Speed with which it falls? Tension in the supporting string?

{% include pcm_phyph2_figure.html scan="p22_fig01_folded.png" drawn="p22_fig01_folded.svg" alt="Chain of length ell folded in two, bottoms joined" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

{% include pcm_phyph2_figure.html scan="p22_fig02_cut.png" drawn="p22_fig02_cut.svg" alt="After the bottom link is cut: one side hangs, the other falls a distance y with speed v; support tension T" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=40 %}

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Setup.** Both ends of the chain start at the support, so it hangs as a U with two arms of $\ell/2$ each. $\mu$ is the mass per unit length. One end stays fixed. The other end is released and that arm drops.

**Keeping track of the lengths.** Let the free end fall a distance $y$. The bend moves down only half as far, $y/2$, because the chain does not stretch. So

$$
\text{fixed arm}=\frac{\ell+y}{2}\ \text{(at rest)},\qquad \text{falling arm}=\frac{\ell-y}{2}\ \text{(moving)}.
$$

When the free end drops a further $\mathrm{d}y$, a piece of length $\mathrm{d}y/2$ goes round the bend and joins the fixed arm. That is where the notes' $\mathrm{d}m=\mu\,\mathrm{d}y/2$ comes from.

{% include pcm_phyph2_figure.html scan="p22_fig02_cut.png" drawn="p22_fig03_bookkeeping.svg" alt="Fixed arm of length (ell plus y)/2 at rest; falling arm of length (ell minus y)/2 moving at v; the element dm equals mu dy/2 stops at the bend" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

**Speed of the falling arm.** In this standard model, the falling arm feels no pull from the bend. Each link is stopped *at* the bend, by the fixed arm, rather than slowed down beforehand. So the falling arm is in free fall:

$$
v=\sqrt{2gy}.
$$

The arm reaches its fastest just as the chain straightens out ($y\to\ell$): $v=\sqrt{2g\ell}$.

Mechanical energy is **not** conserved here. Every link that stops at the bend is like a small perfectly inelastic collision, and kinetic energy is lost each time.

</div>

Sol. $\mathrm{d}m=\mu\,\mathrm{d}y/2$.

$$
T\,\mathrm{d}t=(\mathrm{d}m)\,v=\frac{\mu\,\mathrm{d}y}{2}\,v
$$

$$
\Rightarrow\quad T=\frac{\mu v^{2}}{2}=\frac{\mu}{2}(2gy)=\mu g y
$$

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Where $T\,\mathrm{d}t=(\mathrm{d}m)\,v$ comes from.** In time $\mathrm{d}t$, the element $\mathrm{d}m$ goes from speed $v$ to rest at the bend. The fixed arm must take away its momentum, $(\mathrm{d}m)\,v$. By impulse equals change in momentum, that is the extra pull $T$ times $\mathrm{d}t$.

To get $T$, divide by $\mathrm{d}t$ and use $\mathrm{d}y/\mathrm{d}t=v$, so $\mu v^{2}/2$ follows. Then substitute the free-fall speed $v^{2}=2gy$.

This is the same idea as thrust in a variable-mass problem: mass $\mu v/2$ arrives at the bend every second with speed $v$.

</div>

<div class="notebook-yellow-box" markdown="1">

$$
T_{\mathrm{support}}=\mu\frac{(\ell+y)}{2}g+\mu g y
$$

</div>

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Why two terms.** The support holds the fixed arm, which is at rest. Two downward loads act on it:

1. its own weight: $\mu\,\dfrac{\ell+y}{2}\,g$;
2. the pull $\mu g y$ needed to stop the links arriving at the bend.

**Checks.**

- At the instant of release ($y=0$): $\mu g\ell/2$. That is the weight of the fixed arm alone, since nothing is moving yet.
- Just before the chain straightens ($y\to\ell$): $\mu g\ell+\mu g\ell=2Mg$, where $M=\mu\ell$. That is **twice the weight of the whole chain**. The support has to stop the last links, which arrive at the highest speed.

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-22/' | relative_url }}">Scan p.&nbsp;22</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-21/' | relative_url }}">&larr; Typed p.&nbsp;21</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-23/' | relative_url }}">Typed p.&nbsp;23 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
