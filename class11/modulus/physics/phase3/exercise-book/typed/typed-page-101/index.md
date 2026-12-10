---
layout: default
title: "Typed p. 99"
book_page: "99"
scan: 101
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Variable mass — a small mass joins the main mass, and the thrust equation"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3ex_typed_nav.html scan=101 book_page="99" chapter="Centre of Mass · Variable mass" prev_scan=100 prev_label="98" next_scan=102 next_label="100" %}

<div class="booklet-page booklet-page--modulus booklet-page--fulltext">

<header class="booklet-page-header booklet-page-header--modulus">
  <span class="booklet-modulus-logo">MODULUS</span>
  <span class="booklet-modulus-tagline">Makes Everyone Positive</span>
</header>

<p class="booklet-section">Phase 3 · Physics · Centre of Mass · Variable mass</p>

<div markdown="1" style="padding: 0.35rem 1.35rem 1rem;">

### Variable mass system
{: .notebook-manuscript-heading}

Consider at any time $t$ a mass $m$ (call it main mass) and a small mass (call it elementary mass) $\mathrm{d}m$ are moving as shown. In time $\mathrm{d}t$ the elementary mass $\mathrm{d}m$ is added to the main mass $m$ and both move with velocity $\vec{v}+\mathrm{d}\vec{v}$ at time $t+\mathrm{d}t$ as shown in the figure. Let $\vec{F}_{\text{ext}}$ be the external force acting on the system for time $\mathrm{d}t$.

![At time t, a small mass dm moves at u beside the main mass m moving at v, with Fext to the right. At time t+dt the two have joined into one body of mass m+dm moving at v+dv.](/pcm_content_adv_2/class11/modulus/physics/phase3/exercise-book/typed/images/p101-variable-mass.svg){: style="width:min(100%,680px);height:auto;display:block;margin:0.6rem auto;" loading="lazy"}

<div class="info-card" markdown="1">

**What the two pictures are counting**

At time $t$ the system is still two pieces: main mass $m$ at velocity $\vec{v}$, and the chunk $\mathrm{d}m$ at velocity $\vec{u}$. Over $\mathrm{d}t$ the chunk joins the main mass, so at $t+\mathrm{d}t$ there is one body, mass $m+\mathrm{d}m$, velocity $\vec{v}+\mathrm{d}\vec{v}$. The impulse of $\vec{F}_{\text{ext}}$ equals the momentum of that one body minus the momentum the two pieces had.

</div>

Impulse $=$ change in momentum

$$\vec{F}_{\text{ext}}\,\mathrm{d}t=(m+\mathrm{d}m)(\vec{v}+\mathrm{d}\vec{v})-\left(m\vec{v}-\mathrm{d}m\,\vec{u}\right)$$

$$=m\,\mathrm{d}\vec{v}+\vec{v}\,\mathrm{d}m+\mathrm{d}m\cdot\mathrm{d}\vec{v}-\mathrm{d}m\,\vec{u}.$$

But $\mathrm{d}m\cdot\mathrm{d}\vec{v}$ is very small, so it is negligible

$$\vec{F}_{\text{ext}}\,\mathrm{d}t=m\,\mathrm{d}\vec{v}-\left(\vec{u}-\vec{v}\right)\mathrm{d}m$$

$$\vec{F}_{\text{ext}}\,\mathrm{d}t+\vec{v}_{\text{rel}}\,\mathrm{d}m=m\,\mathrm{d}\vec{v}.$$

Where $\vec{v}_{\text{rel}}=\vec{u}-\vec{v}$ is the relative velocity of the elementary mass $\mathrm{d}m$ w.r.t. the main mass of the system.

<div class="formula-box" markdown="1">

$$\vec{F}_{\text{ext}}+\vec{v}_{\text{rel}}\frac{\mathrm{d}m}{\mathrm{d}t}=m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t}.$$

</div>

<div class="info-card" markdown="1">

**How the thrust term appears**

The momentum at $t+\mathrm{d}t$ is $(m+\mathrm{d}m)(\vec{v}+\mathrm{d}\vec{v})$. The two pieces at time $t$ had momentum $m\vec{v}+(\mathrm{d}m)\vec{u}$. The sheet prints a minus in front of $\mathrm{d}m\,\vec{u}$ inside the bracket. The next line, which ends in $-\mathrm{d}m\,\vec{u}$, is the expansion of $m\vec{v}+(\mathrm{d}m)\vec{u}$, and the lines after that follow this expansion.

Drop the product of two small quantities, $\mathrm{d}m\cdot\mathrm{d}\vec{v}$:

$$\vec{F}_{\text{ext}}\,\mathrm{d}t=m\,\mathrm{d}\vec{v}+\vec{v}\,\mathrm{d}m-\vec{u}\,\mathrm{d}m=m\,\mathrm{d}\vec{v}-\left(\vec{u}-\vec{v}\right)\mathrm{d}m.$$

$\vec{v}_{\text{rel}}=\vec{u}-\vec{v}$ is the velocity of the chunk relative to the main mass, so

$$\vec{F}_{\text{ext}}\,\mathrm{d}t+\vec{v}_{\text{rel}}\,\mathrm{d}m=m\,\mathrm{d}\vec{v}.$$

Divide by $\mathrm{d}t$ and the boxed equation is the result. The term $\vec{v}_{\text{rel}}\,\mathrm{d}m/\mathrm{d}t$ is the thrust.

</div>

### Note
{: .notebook-manuscript-heading}

(i) In the above equation $\dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}$ is the acceleration of main mass $m$ at any time $t$, therefore $m\dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}$ is the net force on the main mass $m$ at time $t$.

(ii) If we include only main mass in the system, then the net external force on the main mass $m$ has two parts. (i) $\vec{F}_{\text{ext}}$ and (ii) $\vec{v}_{\text{rel}}\left(\dfrac{\mathrm{d}m}{\mathrm{d}t}\right)$.

Here the second term $\vec{v}_{\text{rel}}\left(\dfrac{\mathrm{d}m}{\mathrm{d}t}\right)$ is the force exerted by elementary mass $\mathrm{d}m$ on main mass $m$ and is called thrust force.

<div class="info-card" markdown="1">

**Which way the thrust points**

On the main mass alone, that second term is an extra force from the chunk that is joining or leaving. If the mass of the body is decreasing, $\mathrm{d}m/\mathrm{d}t$ is negative and the thrust is applied along $-\vec{v}_{\mathrm{r}}$, opposite the velocity of the departing mass relative to the body. A rocket is pushed forward because the exhaust goes backward.

</div>

### Problems related to variable mass can be solved in following four steps
{: .notebook-manuscript-heading}

1. Make a list of all external forces acting on the main mass and apply them on it.

2. Apply an additional thrust force $\vec{F}$ on the mass, the magnitude of which is $\left\lvert\vec{v}_{\mathrm{r}}\left(\pm\dfrac{\mathrm{d}m}{\mathrm{d}t}\right)\right\rvert$ and direction of $-\vec{v}_{\mathrm{r}}$, if it is decreasing.

3. Find net forces on the mass and apply $\vec{F}_{\text{net}}=m\dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}$ ($m=$ mass at that particular instant).

4. Integrate it with proper limits to find velocity at any time $t$.

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Centre of Mass</span>
  <span class="booklet-page-num">99</span>
</footer>

</div>

{% include pcm_phyph3ex_typed_foot.html %}
