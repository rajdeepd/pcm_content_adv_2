---
layout: default
title: "Typed p. 20"
notes_page: 20
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=20 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Rocket — result
{: .notebook-manuscript-heading}

$$
\Bigl(\alpha u\Bigr)\frac{\ln(M_{0}-\alpha t)}{-\alpha}\Big\rvert_{0}^{t}-gt=v
$$

$$
\Rightarrow\quad v=-u\ln\frac{M_{0}-\alpha t}{M_{0}}-gt
$$

<div class="notebook-yellow-box" markdown="1">

$$
v=u\ln\frac{M_{0}}{M_{0}-\alpha t}-gt
$$

</div>

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Evaluating the definite integral.** This is the rocket equation from the previous page, now taken between limits. Upward is positive. The rocket starts from rest, so at $t=0$ the speed is $v=0$, and at time $t$ the speed is $v$.

The separated equation was

$$
\int\frac{\alpha u\,\mathrm{d}t}{M_{0}-\alpha t}-\int g\,\mathrm{d}t=\int\mathrm{d}v.
$$

**Antiderivative of the thrust term.** Differentiate the log that appears in the notes:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\ln(M_{0}-\alpha t)=\frac{-\alpha}{M_{0}-\alpha t}.
$$

Turn that around:

$$
\int\frac{\mathrm{d}t}{M_{0}-\alpha t}=\frac{\ln(M_{0}-\alpha t)}{-\alpha}.
$$

Multiply by the constant $\alpha u$:

$$
\int\frac{\alpha u\,\mathrm{d}t}{M_{0}-\alpha t}=(\alpha u)\frac{\ln(M_{0}-\alpha t)}{-\alpha}.
$$

The gravity integral from $0$ to $t$ is $gt$. The right-hand side, from rest up to speed $v$, is just $v$. So the thrust antiderivative, evaluated from $0$ to $t$, minus $gt$, equals $v$:

$$
(\alpha u)\frac{\ln(M_{0}-\alpha t)}{-\alpha}\Big\rvert_{0}^{t}-gt=v.
$$

That is the first line of the notes. The fraction still holds the variable $t$; the bar means “substitute the top limit, then subtract the bottom limit.”

**Upper limit, $t$.** The factor in front simplifies, because $\alpha u/(-\alpha)=-u$:

$$
(\alpha u)\frac{\ln(M_{0}-\alpha t)}{-\alpha}=-u\ln(M_{0}-\alpha t).
$$

**Lower limit, $0$.** The same simplification gives $-u\ln M_{0}$.

**Subtract the limits, then subtract $gt$.**

$$
\bigl[-u\ln(M_{0}-\alpha t)-(-u\ln M_{0})\bigr]-gt=v
$$

$$
v=-u\ln(M_{0}-\alpha t)+u\ln M_{0}-gt=-u\ln\frac{M_{0}-\alpha t}{M_{0}}-gt.
$$

**Flip the fraction inside the log.** A minus sign in front of a logarithm swaps the fraction, $-\ln(A/B)=\ln(B/A)$:

$$
v=u\ln\frac{M_{0}}{M_{0}-\alpha t}-gt.
$$

**The two terms.** The logarithm is the speed gained from thrust. It grows as fuel burns and the rocket gets lighter. $gt$ is the speed lost to gravity.

In free space, $g=0$, and the formula reduces to the Tsiolkovsky equation

$$
v=u\ln\frac{M_{0}}{M_{f}}.
$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Q. Chain held up and dropped
{: .notebook-manuscript-heading}

$u=$ rate of change of mass vertically. If the chain is held up and dropped, find $N$.

{% include pcm_phyph2_figure.html scan="p20_fig01_chain_drop.png" drawn="p20_fig01_chain_drop.svg" alt="Chain of length L held up, then dropped so it piles on the floor; find N" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=52 %}

{% include pcm_phyph2_figure.html scan="p20_fig02_pile.png" drawn="p20_fig02_pile.svg" alt="Falling chain of hanging length y with speed v" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=36 %}

Sol. $\mathrm{d}m=\mu\,\mathrm{d}y$.

$$
(\mu\,\mathrm{d}y)\,v=N_{2}\,\mathrm{d}t
$$

$$
N_{1}=\mu g y
$$

$$
\Rightarrow\quad N_{2}=\mu v^{2}=\mu(2gy)
$$

<div class="notebook-yellow-box" markdown="1">

$$
N=N_{1}+N_{2}=3\mu g y
$$

</div>

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Chain dropped onto the floor.** A chain of length $L$ and linear density $\mu$ (mass per unit length) is held vertical, with its lower end at the floor, and released. The solution’s $\mathrm{d}m=\mu\,\mathrm{d}y$ is what fixes $\mu$: a length $\mathrm{d}y$ carries mass $\mu\,\mathrm{d}y$.

After a length $y$ has landed, that part lies in a pile and the rest is still falling. The floor pushes up on the pile with the normal reaction $N$.

**Two contributions.**

$$
N=N_{1}+N_{2}
$$

**Weight of the pile.** The length $y$ is already at rest on the floor, so the floor must hold its weight:

$$
N_{1}=\mu g y.
$$

That is the static part.

**Impact of the links still arriving.** The moving part was released from rest and has fallen a distance $y$, so

$$
v=\sqrt{2gy}.
$$

In a time $\mathrm{d}t$ a further length $\mathrm{d}y=v\,\mathrm{d}t$ reaches the floor. Its mass is

$$
\mathrm{d}m=\mu\,\mathrm{d}y=\mu v\,\mathrm{d}t.
$$

That piece arrives with downward momentum $(\mathrm{d}m)\,v$ and stops. The impulse that stops it is $N_{2}\,\mathrm{d}t$:

$$
N_{2}\,\mathrm{d}t=(\mathrm{d}m)\,v=(\mu v\,\mathrm{d}t)\,v
$$

$$
N_{2}=\mu v^{2}=\mu(2gy).
$$

That is the dynamic part: the force needed to stop each arriving link. It is the same thrust idea as the variable-mass equation. The pile is at rest, so the relative speed of the incoming chain is $v$.

**Total.**

$$
N=\mu g y+2\mu g y=3\mu g y.
$$

**Why the factor is 3.**

| Contribution | Value | Meaning |
| --- | --- | --- |
| $N_{1}=\mu g y$ | $1\times\mu g y$ | weight of the piled length $y$ |
| $N_{2}=2\mu g y$ | $2\times\mu g y$ | impact of the arriving links |
| $N$ | $3\mu g y$ | three times the weight of the chain that has landed |

Free fall gives $v^{2}=2gy$, so the impact force is twice the weight of the landed length. Adding the weight itself makes the scale read three times that weight.

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-20/' | relative_url }}">Scan p.&nbsp;20</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-19/' | relative_url }}">&larr; Typed p.&nbsp;19</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-21/' | relative_url }}">Typed p.&nbsp;21 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
