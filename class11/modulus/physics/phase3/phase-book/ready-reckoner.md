---
layout: default
title: Rotational Dynamics — ready reckoner
nav_order: 4
description: "A4 ready reckoner for Phys Ph-3 Phase Book Ch 9 (9.1–9.20), with class-notes results in boxes"
parent: Phase Book
grand_parent: Phase 3
mathjax: true
---

<h2 class="formulas-exam-page-kicker no-print">Ready Reckoner · Phase Book Ch 9</h2>

<p class="formulas-exam-print-hint no-print"><a href="{{ '/class11/modulus/ready-reckoner/' | relative_url }}">Ready reckoner</a> · <a href="{{ '/class11/modulus/physics/phase3/phase-book/' | relative_url }}">Phase Book</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/ready-reckoner-rotation/' | relative_url }}">Class-notes RR</a> · <a href="{{ '/class11/modulus/physics/phase3/phase-book/class-notes-map/' | relative_url }}">Class-notes map</a> · <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/' | relative_url }}">Typed 9.1–9.20</a> · <kbd>⌘P</kbd> / <kbd>Ctrl+P</kbd> · <strong>A4</strong> · 4 pages</p>

{% include pcm_reckoner_howto.html %}

<div class="formulas-exam-sheet formulas-reckoner formulas-exam-sheet--two-page formulas-exam-sheet--a4 formulas-exam-sheet--bare formulas-reckoner--eq-sm formulas-reckoner--eq-tight" markdown="1">

<!-- ========== PAGE 1 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Ch 9 · pp. 9.1–9.4</span>
  <h1 class="formulas-exam-title">Rotational Dynamics — Ready Reckoner</h1>
  <p class="formulas-exam-subtitle">Motion · kinematics · moment of inertia · <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-7/' | relative_url }}">9.1</a>–<a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-10/' | relative_url }}">9.4</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

#### 1 · Rigid-body motion {#motion}

A **rigid body**: mutual distances between particles stay fixed (no deformation).

| Type | Meaning |
| --- | --- |
| Translation | Every particle has the same velocity; body moves parallel to itself |
| Pure rotation | Every particle circles about a fixed **axis of rotation** |
| Combined | Plane motion $=$ translation of a reference point $+$ rotation about an axis through it |

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Oct p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-24/' | relative_url }})–[25]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-25/' | relative_url }})

**Describing rotation** — [Oct p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-24/' | relative_url }})

**Definition.** General motion of a rigid body $=$ **translation** of a point $A$ in the body $+$ **rotation** about an axis through $A$. Points on the axis have $v=0$; every other point moves on a circle about the axis. Rigidity $\Rightarrow$ every point turns through the same $\Delta\theta$.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$\mathrm{d}s=r\,\mathrm{d}\theta$$

$$\mathrm{d}\vec s=\mathrm{d}\vec\theta\times\vec r \implies \vec v=\vec\omega\times\vec r$$

</div>

**Example.** Axis $AA'$ sketch and equal-angle argument: [Oct p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-24/' | relative_url }}).
</div>

#### 2 · Rotational kinematics {#kin}

For a point at perpendicular distance $r$ from the axis:

$$v=r\omega,\qquad a_t=r\alpha,\qquad a_n=\omega^{2}r=\frac{v^{2}}{r}$$

$$\vec v=\vec\omega\times\vec r,\qquad \vec a_t=\vec\alpha\times\vec r$$

**Constant $\alpha$** (same role as constant-$a$ linear trio):

$$\omega=\omega_0+\alpha t,\quad \Delta\theta=\omega_0 t+\tfrac12\alpha t^{2},\quad \omega^{2}=\omega_0^{2}+2\alpha\Delta\theta$$

**Belt / no-slip link** (Ill. 1): $a=\alpha_A r_A=\alpha_B r_B$ on the belt. This connects two pulleys (or wheels) linked by a belt that does not slip on either pulley: the belt has one linear acceleration, equal to each rim's tangential acceleration.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Oct p.&nbsp;25]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-25/' | relative_url }}), [57]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-57/' | relative_url }})–[61]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-61/' | relative_url }})

**Angular acceleration of a rigid body** — [Oct p.&nbsp;57]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-57/' | relative_url }})

**Definition.** Every particle of a rigid body in rotation about a fixed axis has the **same** $\alpha$, $\omega$, $\theta$. Same force at a different point produces a different $\alpha$ — that turning effect is torque.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$\tau_{\mathrm{net}}=I\alpha,\qquad a_t=r\alpha,\qquad a_n=r\omega^{2}$$

</div>

**Example.** Rod about one end, $\tau=F\ell$, $I=\tfrac13 M\ell^{2}$ $\Rightarrow$ $\alpha=\dfrac{3\tau}{M\ell^{2}}$: [Oct p.&nbsp;57]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-57/' | relative_url }}).
</div>

</div>

<div class="formulas-reckoner-col" markdown="1">

#### 3 · Moment of inertia {#mi}

$$I=\sum_i m_i r_i^{2}=\int r^{2}\,\mathrm{d}m,\qquad I=Mk^{2}\ \text{(radius of gyration $k$)}$$

$I$ depends on **mass distribution about the chosen axis** — not a scalar property of the body alone.

**Parallel-axis theorem** (axis $\parallel$ to a COM axis, distance $h$):

$$I=I_{\mathrm{cm}}+Mh^{2}$$

**Perpendicular-axis theorem** (lamina in $xy$-plane):

$$I_z=I_x+I_y$$

**Standard $I$ (book catalogue + Oct table)**

| Body | Axis | $I$ |
| --- | --- | --- |
| Thin rod $L$ | COM, $\perp$ length | $\tfrac1{12}ML^{2}$ |
| Thin rod | end, $\perp$ length | $\tfrac1{3}ML^{2}$ |
| Thick rod | COM, $\perp$ | $\tfrac1{12}ML^{2}+\tfrac14 MR^{2}$ |
| Ring / thin hoop | centre, $\perp$ plane | $MR^{2}$ |
| Hollow cylinder | central axis | $MR^{2}$ |
| Disc / solid cylinder | central axis | $\tfrac12 MR^{2}$ |
| Disc | diameter | $\tfrac14 MR^{2}$ |
| Solid sphere | diameter | $\tfrac25 MR^{2}$ |
| Thin spherical shell | diameter | $\tfrac23 MR^{2}$ |
| Rectangular plate $a\times b$ | centre, $\perp$ plane | $\tfrac1{12}M(a^{2}+b^{2})$ |

Sphere about a **tangent**: $I=\tfrac25 MR^{2}+MR^{2}=\tfrac75 MR^{2}$ (Ill. 3).

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Oct p.&nbsp;27]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-27/' | relative_url }}), [46]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-46/' | relative_url }}), [52]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-52/' | relative_url }})–[53]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-53/' | relative_url }}) · [Nov p.&nbsp;4]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-4/' | relative_url }})–[7]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-7/' | relative_url }})

**Moment of inertia & axis theorems** — [Oct p.&nbsp;27]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-27/' | relative_url }}), [52]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-52/' | relative_url }})

**Definition.** $I$ measures how mass is distributed about a chosen axis; it is the rotational inertia in $\tau_{\mathrm{net}}=I\alpha$. Parallel axis: only for an axis **parallel to a COM axis**. Perpendicular axis: **laminas only**.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$I=\sum m_i r_i^{2}=\int r^{2}\,\mathrm{d}m$$

$$I_A=I_{\mathrm{cm}}+MD^{2},\qquad I_z=I_x+I_y$$

</div>

**Example.** Rod about an end: $\tfrac1{12}M\ell^{2}+M(\ell/2)^{2}=\tfrac1{3}M\ell^{2}$ ([Oct p.&nbsp;52]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-52/' | relative_url }})). Two masses about COM: $I=\mu\ell^{2}$ ([Oct p.&nbsp;27]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-27/' | relative_url }})). Standard table: [Oct p.&nbsp;46]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-46/' | relative_url }}).
</div>

</div>

</div>

</div>

<!-- ========== PAGE 2 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Ch 9 · pp. 9.5–9.9</span>
  <h1 class="formulas-exam-title">Torque · Equilibrium · Fixed axis</h1>
  <p class="formulas-exam-subtitle"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-11/' | relative_url }}">9.5</a>–<a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-15/' | relative_url }}">9.9</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

#### 4 · Torque {#torque}

$$\vec\tau=\vec r\times\vec F,\qquad \lvert\tau\rvert=rF\sin\theta=Fd$$

($d=$ perpendicular lever arm). Sense by right-hand rule about the axis.

**Couple:** two equal opposite forces; net $\vec F=\vec 0$, net $\vec\tau$ is free (same about every point) and magnitude $Fd$.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Oct p.&nbsp;25]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-25/' | relative_url }}), [37]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-37/' | relative_url }}), [46]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-46/' | relative_url }})

**Concept of torque $(\tau)$** — [Oct p.&nbsp;37]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-37/' | relative_url }})

**Definition.** Torque is the **turning effect of a force**.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$\vec{\tau}=\vec{r}\times\vec{F}$$

$$\lvert\vec{\tau}\rvert=rF\sin\theta=(\text{force})\times(\perp\text{ distance from the line of force to the axis})$$

</div>

Direction by the right-hand rule. Forces through the chosen axis contribute $\tau=0$.

**Example.** Same $F=5\,\mathrm{N}$ on two dumbbells — closer masses $\Rightarrow$ smaller $I$ $\Rightarrow$ larger $\alpha$ ($5$ vs $2.5\,\mathrm{rad/s}^{2}$); do not judge from $\tau$ alone: [Oct p.&nbsp;46]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-46/' | relative_url }}).
</div>

#### 5 · Equilibrium of a rigid body {#eq}

$$\sum\vec F=\vec 0\qquad\text{and}\qquad\sum\vec\tau=\vec 0$$

(torque about **any** convenient point / axis). For coplanar forces, $\sum\tau=0$ about an axis $\perp$ the plane.

Pick the pivot so unknown forces (hinge, corner reaction) drop out of the torque equation.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Oct p.&nbsp;36]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-36/' | relative_url }})–[45]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-45/' | relative_url }}) · [Nov p.&nbsp;11]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-11/' | relative_url }})–[16]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-16/' | relative_url }})

**Equilibrium of a rigid body** — [Oct p.&nbsp;36]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-36/' | relative_url }})

**Definition.** A rigid body is in equilibrium when it has no linear and no angular acceleration: $\sum\vec F=\vec 0$ and $\sum\vec\tau=\vec 0$ (any convenient point). Pick the pivot so unknown forces drop out.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$\sum\vec F=\vec 0,\qquad \sum\vec\tau=I\vec\alpha=\vec 0\ \ (\alpha=0)$$

</div>

**Example.** Leaning rod (smooth wall, rough floor): [Oct p.&nbsp;36]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-36/' | relative_url }}). Hinge reaction after release ($a_{\mathrm{cm}}=3g/4$ $\Rightarrow$ $N_y=mg/4$): [Nov p.&nbsp;11]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-11/' | relative_url }}).
</div>

</div>

<div class="formulas-reckoner-col" markdown="1">

#### 6 · Rotation about a fixed axis {#fixed}

$$\tau_P=I_P\alpha$$

($P$ on the fixed axis; $I_P$ about that axis). For the COM $Q$ at distance $r$ from $P$:

$$a_t=r\alpha,\qquad a_n=r\omega^{2}$$

**Rotational KE** (derive by summing $\tfrac12 m_i v_i^{2}$ with $v_i=r_i\omega$):

$$K=\tfrac12 I\omega^{2}$$

**Work–energy** about a fixed axis: $W_{\mathrm{ext}}=\Delta K$, or with PE: $\Delta(K+U)=0$ if only conservative forces do work (hinge force / static friction often do zero work).

**Released horizontal rod** (Ill. 12): $I_H=\tfrac13 ml^{2}$, $\tau=mg\cdot\tfrac l2$ $\Rightarrow$ $\alpha=\dfrac{3g}{2l}$; tip $a_t=\dfrac{3g}{2}$.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Nov p.&nbsp;17]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-17/' | relative_url }})–[24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }}) · [Oct p.&nbsp;57]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-57/' | relative_url }})–[61]({{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-61/' | relative_url }})

**Rotational kinetic energy & work** — [Nov p.&nbsp;17]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-17/' | relative_url }})–[18]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-18/' | relative_url }})

**Definition.** Rotational KE is the sum of $\tfrac12 m_i v_i^{2}$ for all particles with $v_i=r_i\omega$. Rotational work follows from $\mathrm{d}W=\vec F\cdot\mathrm{d}\vec r$ with $\mathrm{d}\vec r=\mathrm{d}\vec\theta\times\vec r$.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$K=\tfrac12 I\omega^{2},\qquad W=\int\tau\,\mathrm{d}\theta$$

$$I=\sum_i m_i r_i^{2}$$

</div>

**Example.** Vertical-circle rod about an end: $\omega_{\min}=\sqrt{6g/\ell}$ at the bottom to just reach the top: [Nov p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }}). Falling rod / frame: [Nov p.&nbsp;20]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-20/' | relative_url }})–[23]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-23/' | relative_url }}).
</div>

</div>

</div>

</div>

<!-- ========== PAGE 3 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Ch 9 · pp. 9.10–9.14</span>
  <h1 class="formulas-exam-title">Combined motion · IC · Rolling</h1>
  <p class="formulas-exam-subtitle"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-16/' | relative_url }}">9.10</a>–<a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-20/' | relative_url }}">9.14</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

#### 7 · Combined rotation & translation {#combined}

$$K=\tfrac12 Mv_{\mathrm{cm}}^{2}+\tfrac12 I_{\mathrm{cm}}\omega^{2}$$

Dynamics: $\sum\vec F=M\vec a_{\mathrm{cm}}$ and $\tau_{\mathrm{cm}}=I_{\mathrm{cm}}\alpha$ (or about a fixed / IC point when allowed).

**Pure rolling (no slip) on a fixed surface:**

$$v_{\mathrm{cm}}=\omega R,\qquad a_{\mathrm{cm}}=\alpha R$$

Contact point is instantaneously at rest $\Rightarrow$ body $=$ pure rotation about the **instantaneous centre (IC)** at the contact: $K=\tfrac12 I_{\mathrm{IC}}\omega^{2}$.

**Sphere rolling:** $K=\tfrac12 Mv^{2}+\tfrac12\cdot\tfrac25 MR^{2}\cdot(v/R)^{2}=\dfrac{7}{10}Mv^{2}$ (Ill. 19).

**IC between two plates** (Ill. 17): locate $P$ by similar triangles from no-slip velocities; $\omega=v/x$, $v_{\mathrm{cm}}=\omega\cdot(PC)$.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Nov p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }})–[29]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-29/' | relative_url }})

**Energy of a body on a surface / vertical circle** — [Nov p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }})–[26]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-26/' | relative_url }})

**Definition.** Treat the body as rotating about a hinge or contact (IC): use $K=\tfrac12 I\omega^{2}$ about that axis and PE of the COM. Pure rolling / no-slip fixes $v=\omega R$ when needed.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$K=\tfrac12 I_{\mathrm{axis}}\omega^{2}$$

$$\Delta(K+U)=0\quad\text{(conservative; static friction does no work in pure rolling)}$$

</div>

**Example.** Disc / ring energy on a surface $\Rightarrow$ $v=\sqrt{gR}$: [Nov p.&nbsp;26]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-26/' | relative_url }}). Book IC toolkit: [9.10]({{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-16/' | relative_url }})–[9.12]({{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-18/' | relative_url }}).
</div>

</div>

<div class="formulas-reckoner-col" markdown="1">

#### Rolling vs sliding (cases) {#cases}

Compare $v_{\mathrm{cm}}$ with $\omega R$ (ground fixed):

| Case | Condition | Friction |
| --- | --- | --- |
| 1 | $v_{\mathrm{cm}}>\omega R$ | Kinetic, opposite $v_{\mathrm{cm}}$ (contact drifts forward) |
| 2 | $v_{\mathrm{cm}}<\omega R$ | Kinetic, same sense as $v_{\mathrm{cm}}$ (how a driven wheel accelerates) |
| 3 | $v_{\mathrm{cm}}=\omega R$ | **Perfect rolling** — static $f\in[0,\mu_s N]$; $W_f=0$; $E$ conserved |
| 4 | Moving surface | Match velocity of contact point to the surface |

**Given $v_0$, $\omega_0=0$ on rough ground** (Ill. 23) → pure rolling after

$$t=\dfrac{v_0}{\mu g\bigl(1+R^{2}/k^{2}\bigr)},\qquad v=\dfrac{v_0}{1+k^{2}/R^{2}}$$

$$W_f=\dfrac{Mv_0^{2}}{2\bigl(1+R^{2}/k^{2}\bigr)}\quad\text{(= KE lost)}$$

#### Incline, rolls without slipping {#incline}

$$a=\dfrac{g\sin\theta}{1+k^{2}/R^{2}},\qquad f=\dfrac{Mg\sin\theta\cdot(k^{2}/R^{2})}{1+k^{2}/R^{2}}$$

$$\mu\ge\dfrac{\tan\theta}{1+R^{2}/k^{2}}$$

Speed after drop $h$: $v=\sqrt{\dfrac{2gh}{1+k^{2}/R^{2}}}=\sqrt{\dfrac{2gh}{\beta}}$, $\beta=1+I/(MR^{2})$.

| Body | $k^{2}/R^{2}$ | $a$ down incline |
| --- | --- | --- |
| Solid sphere | $2/5$ | $\tfrac57 g\sin\theta$ |
| Disc / solid cylinder | $1/2$ | $\tfrac23 g\sin\theta$ |
| Hollow sphere | $2/3$ | $\tfrac35 g\sin\theta$ |
| Ring / hoop | $1$ | $\tfrac12 g\sin\theta$ |

Smaller $k^{2}/R^{2}$ $\Rightarrow$ larger $a$ (sphere beats hoop).

</div>

</div>

</div>

<!-- ========== PAGE 4 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Ch 9 · pp. 9.15–9.20</span>
  <h1 class="formulas-exam-title">Angular momentum · Collisions</h1>
  <p class="formulas-exam-subtitle"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-21/' | relative_url }}">9.15</a>–<a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-26/' | relative_url }}">9.20</a> · map <a href="{{ '/class11/modulus/physics/phase3/phase-book/class-notes-map/' | relative_url }}">class notes</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

#### 8 · Angular momentum {#L}

**Particle** about $O$: $\vec L=\vec r\times m\vec v=m\,v\,d_\perp\,\hat n$.

**Rigid body**, fixed / symmetry axis: $\vec L=I\vec\omega$ (along the axis for the axial component in general).

**Combined motion:**

$$\vec L=\vec r_{\mathrm{cm}}\times M\vec v_{\mathrm{cm}}+I_{\mathrm{cm}}\vec\omega$$

**Theorem:** $\vec\tau_{\mathrm{ext}}=\dfrac{d\vec L}{dt}$. If $\tau_{\mathrm{ext}}=0$ about a point / axis $\Rightarrow$ $\vec L$ conserved about that point / axis.

**Angular impulse** $=\int\tau\,\mathrm{d}t=\Delta L$.

**Projectile about launch point** (Ill. 25): at apex $L=mu\cos\theta\cdot(u^{2}\sin^{2}\theta)/(2g)$; at landing $L=mu\sin\theta\cdot R$.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Nov p.&nbsp;30]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-30/' | relative_url }})–[36]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-36/' | relative_url }}) (sheets) · [p.&nbsp;37]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-37/' | relative_url }})–[39]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-39/' | relative_url }})

**Angular momentum of a system** — [Nov p.&nbsp;37]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-37/' | relative_url }})

**Definition.** About a fixed point $O$, $\vec L_O=\sum(\vec r_i\times m_i\vec v_i)$. A particle whose line of motion passes through $O$ contributes $0$. For two masses about their COM, $\vec L=I_{\mathrm{cm}}\vec\omega=\mu\ell^{2}\vec\omega$.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$\vec L_O=\sum_i(\vec r_i\times m_i\vec v_i)$$

$$\vec L=\mu\ell^{2}\vec\omega,\quad \mu=\frac{m_1 m_2}{m_1+m_2}$$

</div>

**Example.** Three particles that cancel to $\vec L_O=\vec 0$: [Nov p.&nbsp;37]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-37/' | relative_url }}). Angular impulse on a rotating rod: [p.&nbsp;39]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-39/' | relative_url }}).
</div>

</div>

<div class="formulas-reckoner-col" markdown="1">

#### Collisions — free vs hinged {#coll}

| System | Conserve | Do **not** assume |
| --- | --- | --- |
| Free bodies, $\tau_{\mathrm{ext}}=0$ about a fixed point / COM | $L$ about that point; sometimes $p$ if no external impulse | KE (unless elastic given) |
| Body on a **smooth hinge** | $L$ about the **hinge** (hinge impulse has zero torque) | Linear $p$ (hinge impulse) |
| Rough / impulsive friction | Case by case | Blind $L$ everywhere |

**Restitution** at contact: $e=$ (relative speed of separation)/(approach) along the line of impact.

**Elastic hit on hinged rod** (equal masses $m$, hit at free end; Nov):

$$mu\ell=I_A\omega+mv\ell,\quad I_A=\tfrac13 m\ell^{2},\quad e=1\Rightarrow \ell\omega-v=u$$

$$\Rightarrow\quad v=\tfrac12 u,\qquad \omega=\dfrac{3u}{2\ell}$$

**Turntable + dropped record** (Intext Q50): $I\omega=(I+0.54I)\omega'$ $\Rightarrow$ $\sim 35\%$ of $K$ lost.

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Nov p.&nbsp;40]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-40/' | relative_url }})–[46]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-46/' | relative_url }})

**Conservation of $L$ — platforms & hinged collisions** — [Nov p.&nbsp;41]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-41/' | relative_url }}), [44]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-44/' | relative_url }})

**Definition.** If $\tau_{\mathrm{ext}}=0$ about an axis, $L$ about that axis is conserved. A smooth hinge: conserve $L$ about the hinge (hinge impulse has zero torque); do **not** conserve linear $p$. Restitution $e$ relates separation / approach along the line of impact.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$L_i=L_f$$

$$e=\frac{\text{relative speed of separation}}{\text{relative speed of approach}}$$

</div>

**Example.** Boy walks rim $\to$ centre on a disc: $\omega_f=(1+2m/M)\omega_0$ ($L$ conserved, $K$ not): [Nov p.&nbsp;41]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-41/' | relative_url }}). Elastic hit on hinged rod $\Rightarrow$ $v=u/2$, $\omega=3u/(2\ell)$: [Nov p.&nbsp;44]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-44/' | relative_url }}).
</div>

</div>

</div>

</div>

</div>

<style>
  .pcm-rr-notes {
    background: #fafcff;
    border: 1px solid #e2e8f0;
    border-left: 3px solid #93c5fd;
    border-radius: 0 4px 4px 0;
    padding: 0.5rem 0.65rem 0.55rem;
    margin: 0.45rem 0 0.65rem;
    font-size: 0.8rem;
    line-height: 1.4;
    color: #334155;
    overflow: visible;
  }
  .pcm-rr-notes > p:first-child { margin: 0 0 0.3rem; font-weight: 600; }
  .pcm-rr-notes p { margin: 0.2rem 0; }
  .pcm-rr-notes ul {
    margin: 0.15rem 0 0;
    padding-left: 1.1rem;
  }
  .pcm-rr-notes li { margin: 0.15rem 0; }
  .pcm-rr-notes a { color: #1d4ed8; text-decoration: none; border-bottom: 1px dotted #93c5fd; }
  .pcm-rr-notes a:hover { border-bottom-style: solid; }
  /* Beat sheet-wide --eq-sm / --eq-tight (0.88em) so notes formulas stay readable */
  .pcm-rr-notes .pcm-rr-formula,
  .formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula,
  .formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula,
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula,
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula {
    display: block;
    box-sizing: border-box;
    width: 100%;
    background: #fff;
    border: 1px dotted #94a3b8;
    border-radius: 4px;
    padding: 0.55rem 0.7rem 0.45rem;
    margin: 0.35rem 0 0.45rem;
    overflow: visible;
  }
  .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"],
  .formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"],
  .formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"],
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"],
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] {
    display: block !important;
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    margin: 0.2rem 0 !important;
    padding: 0.15rem 0 !important;
    background: transparent !important;
    border: none !important;
    font-size: 1.05rem !important;
    line-height: 1.4 !important;
    overflow: visible !important;
    text-align: center;
  }
  .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] mjx-math,
  .formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] mjx-math,
  .formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] mjx-math,
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-sm .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] mjx-math,
  .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] mjx-math {
    font-size: 1em !important;
    max-width: 100% !important;
    overflow: visible !important;
  }
  @media print {
    .pcm-rr-notes { break-inside: avoid; background: #fcfcfd; }
    .pcm-rr-notes .pcm-rr-formula,
    .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula {
      background: #fff;
      border: 1px dotted #94a3b8;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }
    .formulas-exam-sheet--a4.formulas-exam-sheet--two-page.formulas-reckoner--eq-tight .formulas-reckoner-col .pcm-rr-notes .pcm-rr-formula mjx-container[display="true"] {
      font-size: 1.0rem !important;
      overflow: visible !important;
    }
  }
</style>
