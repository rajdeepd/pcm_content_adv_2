---
layout: default
title: Rotation — class-notes ready reckoner
nav_order: 3
description: "A4 ready reckoner from Phys Ph-3 Oct/Nov class notes only (rotation block)"
parent: Physics Class Notes — Phase 3
grand_parent: Physics
mathjax: true
---

<h2 class="formulas-exam-page-kicker no-print">Ready Reckoner · Class notes (rotation)</h2>

<p class="formulas-exam-print-hint no-print"><a href="{{ '/class11/modulus/ready-reckoner/' | relative_url }}">Ready reckoner</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/' | relative_url }}">Class notes</a> · <a href="{{ '/class11/modulus/physics/phase3/phase-book/class-notes-map/' | relative_url }}">Ch 9 map</a> · <a href="{{ '/class11/modulus/physics/phase3/phase-book/ready-reckoner/' | relative_url }}">Phase-book RR</a> · <kbd>⌘P</kbd> / <kbd>Ctrl+P</kbd> · <strong>A4</strong> · 2 pages</p>

{% include pcm_reckoner_howto.html %}

<div class="formulas-exam-sheet formulas-reckoner formulas-exam-sheet--two-page formulas-exam-sheet--a4 formulas-exam-sheet--bare formulas-reckoner--eq-sm formulas-reckoner--eq-tight" markdown="1">

<!-- ========== PAGE 1 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Oct + Nov class notes</span>
  <h1 class="formulas-exam-title">Rotation — Class Notes Ready Reckoner</h1>
  <p class="formulas-exam-subtitle">Motion · $\alpha$ · $I$ · torque · equilibrium · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/' | relative_url }}">Oct</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Nov</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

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

<div class="formulas-reckoner-col" markdown="1">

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

</div>

</div>

<!-- ========== PAGE 2 ========== -->
<div class="formulas-reckoner-page">

<p class="formulas-reckoner-page-tag"><span class="formulas-reckoner-page-label formulas-reckoner-page-label--theory">Theory</span></p>

<header class="formulas-exam-header">
  <span class="formulas-exam-badge">Phys Ph-3 · Oct + Nov class notes</span>
  <h1 class="formulas-exam-title">Energy · Angular momentum · Collisions</h1>
  <p class="formulas-exam-subtitle"><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}">Nov</a> energy / $L$ · <a href="{{ '/class11/modulus/physics/phase3/phase-book/class-notes-map/' | relative_url }}">map to Ch 9</a></p>
</header>

<div class="formulas-reckoner-cols">

<div class="formulas-reckoner-col" markdown="1">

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

<div class="pcm-rr-notes" markdown="1">
**Class notes** · [Nov p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }})–[29]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-29/' | relative_url }})

**Energy of a body on a surface / vertical circle** — [Nov p.&nbsp;24]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-24/' | relative_url }})–[26]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-26/' | relative_url }})

**Definition.** Treat the body as rotating about a hinge or contact (IC): use $K=\tfrac12 I\omega^{2}$ about that axis and PE of the COM. Pure rolling / no-slip fixes $v=\omega R$ when needed.

**Formula.**

<div class="pcm-rr-formula" markdown="1">

$$K=\tfrac12 I_{\mathrm{axis}}\omega^{2}$$

$$\Delta(K+U)=0\quad\text{(conservative; static friction does no work in pure rolling)}$$

</div>

**Example.** Disc / ring energy on a surface $\Rightarrow$ $v=\sqrt{gR}$: [Nov p.&nbsp;26]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-26/' | relative_url }}).
</div>

</div>

<div class="formulas-reckoner-col" markdown="1">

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
    white-space: normal !important;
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
    white-space: normal !important;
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
