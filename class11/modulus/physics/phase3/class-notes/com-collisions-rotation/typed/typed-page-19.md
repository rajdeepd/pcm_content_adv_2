---
layout: default
title: "Typed p. 19"
notes_page: 19
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=19 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Outgoing mass
{: .notebook-manuscript-heading}

$-\vec{F}$ comes as a reaction to the system:

$$
\vec{F}_{\mathrm{ext}}+\frac{\mathrm{d}m}{\mathrm{d}t}(\vec{u}_{\mathrm{rel}})=m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t}
$$

{% include pcm_phyph2_figure.html scan="p19_fig01_outgoing.png" drawn="p19_fig01_outgoing.svg" alt="Mass m with velocity v and F ext, ejecting dm at relative velocity u rel" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

To eject a mass $\mathrm{d}m$ with $\vec{u}_{\mathrm{rel}}$, the system exerts a force $\vec{F}$ so that

$$
\vec{F}\,\mathrm{d}t=(-\mathrm{d}m)\,\vec{u}_{\mathrm{rel}}
$$

$$
\Rightarrow\quad \vec{F}=\Bigl(-\frac{\mathrm{d}m}{\mathrm{d}t}\Bigr)\vec{u}_{\mathrm{rel}}
$$

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Variable-mass equation.** The first line of this section is the equation of motion for a system whose mass is changing, such as a rocket ejecting gas or a chain falling onto a pile:

$$
\vec{F}_{\mathrm{ext}}+\frac{\mathrm{d}m}{\mathrm{d}t}\,\vec{u}_{\mathrm{rel}}=m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t}.
$$

**Where it comes from.** Use impulse equals change of momentum.

- At time $t$ the system has mass $m$ and velocity $\vec{v}$, so $\vec{p}_{i}=m\vec{v}$.
- At time $t+\mathrm{d}t$ a chunk has left. The mass still in the system is $m+\mathrm{d}m$, moving at $\vec{v}+\mathrm{d}\vec{v}$. The chunk’s absolute velocity is $\vec{u}$.

Here $\mathrm{d}m$ is the change in the system’s mass. For outgoing mass it is negative, so the chunk’s mass is $-\mathrm{d}m$, which is positive.

Momentum of what remains, plus the chunk:

$$
\vec{p}_{f}=(m+\mathrm{d}m)(\vec{v}+\mathrm{d}\vec{v})+(-\mathrm{d}m)\vec{u}.
$$

Expand and drop $\mathrm{d}m\,\mathrm{d}\vec{v}$, which is second-order small:

$$
\vec{p}_{f}=m\vec{v}+m\,\mathrm{d}\vec{v}+\mathrm{d}m\,\vec{v}-\mathrm{d}m\,\vec{u}.
$$

The external impulse equals the gain in momentum:

$$
\vec{F}_{\mathrm{ext}}\,\mathrm{d}t=\vec{p}_{f}-\vec{p}_{i}=m\,\mathrm{d}\vec{v}-\mathrm{d}m\,(\vec{u}-\vec{v}).
$$

$\vec{u}_{\mathrm{rel}}=\vec{u}-\vec{v}$ is the velocity of the ejected mass relative to the system, so

$$
\vec{F}_{\mathrm{ext}}\,\mathrm{d}t=m\,\mathrm{d}\vec{v}-\mathrm{d}m\,\vec{u}_{\mathrm{rel}}.
$$

Divide by $\mathrm{d}t$:

$$
\vec{F}_{\mathrm{ext}}+\frac{\mathrm{d}m}{\mathrm{d}t}\,\vec{u}_{\mathrm{rel}}=m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t}.
$$

**What each term is.**

| Term | Meaning |
| --- | --- |
| $\vec{F}_{\mathrm{ext}}$ | External force on the system, such as gravity |
| $\dfrac{\mathrm{d}m}{\mathrm{d}t}\,\vec{u}_{\mathrm{rel}}$ | Thrust: the reaction from ejecting mass |
| $m\dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}$ | Mass that remains, times its acceleration |

**Signs for a rocket.** $\mathrm{d}m/\mathrm{d}t<0$, because mass is leaving. $\vec{u}_{\mathrm{rel}}$ points backward, opposite the rocket’s motion. Their product points forward, and that forward push is the thrust.

**The force written in the notes.** To send the chunk off at $\vec{u}_{\mathrm{rel}}$, the system has to push it.

The chunk has mass $-\mathrm{d}m$, and its velocity changes by $\vec{u}_{\mathrm{rel}}$, so the force $\vec{F}$ on the chunk is

$$
\vec{F}\,\mathrm{d}t=(-\mathrm{d}m)\,\vec{u}_{\mathrm{rel}},\qquad \vec{F}=\Bigl(-\frac{\mathrm{d}m}{\mathrm{d}t}\Bigr)\vec{u}_{\mathrm{rel}}.
$$

The reaction on the system is $-\vec{F}$. That reaction is the thrust term:

$$
-\vec{F}=\frac{\mathrm{d}m}{\mathrm{d}t}\,\vec{u}_{\mathrm{rel}}.
$$

So $\vec{F}_{\mathrm{ext}}+(-\vec{F})$ is the left-hand side above. On the previous page an incoming chunk was sped from $\vec{u}$ to $\vec{v}$, and the reaction on the system was minus the force on that chunk. The same reaction idea applies here; the chunk is leaving instead of joining.

</div>

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Propulsion of a rocket
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p19_fig02_rocket.png" drawn="p19_fig02_rocket.svg" alt="Rocket of mass M0 at t=0, and of mass M0 minus alpha t with velocity v and exhaust u at time t" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=64 %}

Mass-loss rate $\alpha$ (kg/s). Exhaust speed $u$ relative to the rocket.

$$
\mathrm{d}t\bigl[\alpha u-(M_{0}-\alpha t)g\bigr]=(M_{0}-\alpha t)\,\mathrm{d}v
$$

$$
\int\frac{\alpha u\,\mathrm{d}t}{M_{0}-\alpha t}-g\int\mathrm{d}t=\int\mathrm{d}v
$$

<div class="pcm-added-explanation" markdown="1">
<p class="pcm-added-explanation__label">Additional explanation</p>

**Rocket propulsion — the derivation.** The scan writes the rocket equation. Here it is built from the variable-mass result above. Take upward as positive.

**Setup.**

- At time $t$: rocket mass $M_{0}-\alpha t$, speed $v$ upward.
- At time $t+\mathrm{d}t$: rocket mass $M_{0}-\alpha(t+\mathrm{d}t)$, speed $v+\mathrm{d}v$ upward. An exhaust chunk of mass $\alpha\,\mathrm{d}t$ leaves downward.

Symbols:

- $M_{0}$ = initial mass of the rocket
- $\alpha$ = mass-loss rate, so the mass at time $t$ is $M=M_{0}-\alpha t$
- $u$ = exhaust speed **relative to the rocket** ($u>0$)
- $g$ = gravitational acceleration

**Step 1 — the variable-mass equation.** From the outgoing-mass result on this page,

$$
F_{\mathrm{ext}}+\frac{\mathrm{d}m}{\mathrm{d}t}\,u_{\mathrm{rel}}=m\frac{\mathrm{d}v}{\mathrm{d}t}.
$$

For the rocket, with upward positive:

- $m=M_{0}-\alpha t$
- $\dfrac{\mathrm{d}m}{\mathrm{d}t}=-\alpha$ (the rocket is losing mass)
- $u_{\mathrm{rel}}=-u$ (the exhaust goes downward, opposite the rocket)
- $F_{\mathrm{ext}}=-mg=-(M_{0}-\alpha t)g$ (gravity pulls down)

Substituting:

$$
-(M_{0}-\alpha t)g+(-\alpha)(-u)=(M_{0}-\alpha t)\frac{\mathrm{d}v}{\mathrm{d}t}
$$

$$
-(M_{0}-\alpha t)g+\alpha u=(M_{0}-\alpha t)\frac{\mathrm{d}v}{\mathrm{d}t}
$$

The thrust term $\alpha u$ points up: $(-\alpha)$ times $(-u)$. Rearranged, this is the line in the notes,

$$
\mathrm{d}t\bigl[\alpha u-(M_{0}-\alpha t)g\bigr]=(M_{0}-\alpha t)\,\mathrm{d}v.
$$

**Step 2 — separate the variables.** Divide by $(M_{0}-\alpha t)$:

$$
\frac{\alpha u}{M_{0}-\alpha t}-g=\frac{\mathrm{d}v}{\mathrm{d}t}.
$$

Multiply by $\mathrm{d}t$:

$$
\frac{\alpha u\,\mathrm{d}t}{M_{0}-\alpha t}-g\,\mathrm{d}t=\mathrm{d}v.
$$

**Step 3 — integrate.**

$$
\int\frac{\alpha u\,\mathrm{d}t}{M_{0}-\alpha t}-\int g\,\mathrm{d}t=\int\mathrm{d}v.
$$

First term. Factor out the constant $u$ and set $w=M_{0}-\alpha t$, so $\mathrm{d}w=-\alpha\,\mathrm{d}t$ and $\alpha\,\mathrm{d}t=-\mathrm{d}w$:

$$
\int\frac{\alpha\,\mathrm{d}t}{M_{0}-\alpha t}=\int\frac{-\mathrm{d}w}{w}=-\ln w=-\ln(M_{0}-\alpha t).
$$

The first term is therefore $-u\ln(M_{0}-\alpha t)$. The second term is $\int g\,\mathrm{d}t=gt$. So

$$
-u\ln(M_{0}-\alpha t)-gt=v+C.
$$

At $t=0$ the rocket starts from rest, $v=0$:

$$
C=-u\ln M_{0}.
$$

Hence

$$
v=-u\ln(M_{0}-\alpha t)-gt-(-u\ln M_{0})=u\ln\frac{M_{0}}{M_{0}-\alpha t}-gt.
$$

**Result.**

$$
v(t)=u\ln\left(\frac{M_{0}}{M_{0}-\alpha t}\right)-gt
$$

The next page evaluates the same integral between $0$ and $t$ and reaches this formula. $u\ln\left(\dfrac{M_{0}}{M_{0}-\alpha t}\right)$ is the speed gained from thrust: it grows as fuel burns and the rocket gets lighter. $gt$ is the speed lost to gravity.

**Check — in space ($g=0$).**

$$
v=u\ln\frac{M_{0}}{M_{f}}
$$

where $M_{f}=M_{0}-\alpha t$ is the mass left when the burn ends. This is the Tsiolkovsky rocket equation. The derivation above reduces to it when $g=0$.

</div>

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-19/' | relative_url }}">Scan p.&nbsp;19</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-18/' | relative_url }}">&larr; Typed p.&nbsp;18</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-20/' | relative_url }}">Typed p.&nbsp;20 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
