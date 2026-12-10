---
layout: default
title: "Typed p. 40"
notes_page: 40
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=40 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Massless plank
{: .notebook-manuscript-heading}

**Q.** Masses $12\,\mathrm{kg}$, $m$ and $3\,\mathrm{kg}$ sit on a massless plank. Find $m$ so that the plank is in equilibrium.

{% include pcm_phyph2_figure.html scan="p40_fig01_plank.png" drawn="p40_fig01_plank.svg" alt="Massless plank with 12 kg, m and 3 kg; supports separated by ell/2" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=72 %}

<div class="notebook-yellow-box" markdown="1">

Ans: $m=15\,\mathrm{kg}$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Sol.
{: .notebook-manuscript-heading}

The plank has no weight of its own, so equilibrium is the two rigid-body conditions: the forces add to zero, and the torques add to zero. A support pushes upward. It does not pull the plank down, so each reaction is zero or positive.

The supports are $\ell/2$ apart. The $12\,\mathrm{kg}$ mass is $\ell$ to the left of the left support, $m$ stands on the right support, and the $3\,\mathrm{kg}$ mass is $\ell$ to the right of that support.

Put the left support at $x=0$, with upward positive:

- $12\,\mathrm{kg}$ at $x=-\ell$
- right support and $m$ at $x=\ell/2$
- $3\,\mathrm{kg}$ at $x=3\ell/2$

**Vertical forces.**

$$
N_1+N_2=(12+m+3)g=(15+m)g.
$$

**Torques about the left support.** The moment of a vertical force is its $x$-coordinate times the force. That sum is zero:

$$
(-\ell)(-12g)+\frac{\ell}{2}N_2+\frac{\ell}{2}(-mg)+\frac{3\ell}{2}(-3g)=0.
$$

$$
12g\ell+\frac{\ell}{2}N_2-\frac{\ell}{2}mg-\frac{9}{2}g\ell=0.
$$

$$
\frac{\ell}{2}N_2=\frac{\ell}{2}mg+\frac{9}{2}g\ell-12g\ell=\frac{\ell}{2}(m-15)g.
$$

$$
N_2=(m-15)g.
$$

The left support then carries whatever is left:

$$
N_1=(15+m)g-(m-15)g=30g.
$$

**The limiting mass.** $N_1=30g$ for every $m$, so the left support stays pressed down. The right support is pressed down only when $N_2\ge 0$, which is $m\ge 15\,\mathrm{kg}$.

At $m=15\,\mathrm{kg}$, $N_2=0$ and $N_1=30g$. The plank balances on the left support alone: the moment of the $12\,\mathrm{kg}$ overhang, $12g\ell$, is held by the $3\,\mathrm{kg}$ mass and by $m$ sitting $\ell/2$ to the right. Any smaller $m$ would need a downward pull at the right support, which the stand cannot give, and the left end drops.

Check the same limit about the right support. With $m=15\,\mathrm{kg}$ and $N_2=0$, the forces left are $N_1=30g$ upward, $\ell/2$ to the left, the $12\,\mathrm{kg}$ weight $3\ell/2$ to the left, and the $3\,\mathrm{kg}$ weight $\ell$ to the right:

$$
\left(-\frac{\ell}{2}\right)(30g)+\left(-\frac{3\ell}{2}\right)(-12g)+\ell(-3g)=-15g\ell+18g\ell-3g\ell=0.
$$

<div class="notebook-yellow-box" markdown="1">

$$
m=15\,\mathrm{kg},\qquad N_1=30g,\qquad N_2=0.
$$

For every larger $m$ the right support is loaded as well, and the plank is still in equilibrium. $15\,\mathrm{kg}$ is the smallest such mass.

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Two strings — $T_1/T_2$
{: .notebook-manuscript-heading}

**Q.** A rod of mass $m$ hangs from two strings. Find $T_1/T_2$.

{% include pcm_phyph2_figure.html scan="p40_fig02_two_tensions.png" drawn="p40_fig02_two_tensions.svg" alt="Rod of mass m hung from T1 at L/4 and T2 at the right end" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=64 %}

**Sol.**

{% include pcm_phyph2_figure.html scan="p40_fig03_tensions_fbd.png" drawn="p40_fig03_tensions_fbd.svg" alt="FBD of the rod: T1, T2 upward and mg down at the centre" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

$$
T_2\cdot\frac{L}{2}\,(\hat{k})-T_1\Bigl(\frac{L}{4}\Bigr)\hat{k}=0
$$

<div class="notebook-yellow-box" markdown="1">

$$
\frac{T_1}{T_2}=2
$$

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-40/' | relative_url }}">Scan p.&nbsp;40</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-39/' | relative_url }}">&larr; Typed p.&nbsp;39</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-41/' | relative_url }}">Typed p.&nbsp;41 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
