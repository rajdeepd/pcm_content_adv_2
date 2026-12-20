---
layout: default
title: "Typed p. 13"
notes_page: 13
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: " Vessel that topples — p. 13"
status: typed
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=13 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Vessel that topples
{: .notebook-manuscript-heading}

**Question.** A light cylindrical vessel of radius $r$ is kept on a rough horizontal surface so that it cannot slide. It is filled with water to a height $2h$.

A small hole of area $a$ is punched in its side. The hole is positioned so that the water jet has maximum horizontal range from the wall. Find the condition on $h$ for the vessel to topple.

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p13-toppling-vessel.svg" alt="Two views of a vessel of radius r filled to depth 2h. A side hole at mid-height produces a horizontal reaction F. Weight mg acts through the centre, and the opposite bottom edge is the tipping pivot." style="width:700px;max-width:100%;height:auto;display:block;margin:0.8rem auto;" />

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Solution — torque condition
{: .notebook-manuscript-heading}

For maximum jet range, the hole lies halfway between the free surface and the ground. It is therefore at depth $h$ below the surface and height $h$ above the ground.

The jet’s reaction force $F$ tends to turn the vessel about the opposite bottom edge. The water’s weight $mg$ supplies the restoring torque, with lever arm $r$.

At the tipping threshold,

$$Fh=mg\,r.$$

The outflow speed is $v=\sqrt{2gh}$. The reaction force is $F=(\rho av)v$, while the water mass is $m=\pi r^2(2h)\rho$. Substituting gives the condition written in the notes:

<div class="notebook-yellow-box" markdown="1">

$$\boxed{a\rho(2gh)\,h\geq\left[\pi r^2(2h)\rho\right]g\,r}$$

</div>

Equality gives the onset of tipping; the overturning torque exceeds the restoring torque when the left side is larger.

<details class="notebook-explain" id="toppling-torque-explanation" markdown="1">
<summary>Explanation: why mgr, and how to simplify the final equation</summary>
<div class="notebook-explain-body" markdown="1">

**Why is the restoring torque mgr?** Take moments about the bottom edge opposite the hole—the edge about which the vessel begins to tip. Torque is force multiplied by the **perpendicular distance from the pivot to the force’s line of action**.

The water’s weight $mg$ acts vertically downward through the centre of the vessel. Its line of action is a horizontal distance $r$ from the pivot. Therefore

$$\tau_{\text{weight}}=mg\times r=mgr.$$

The lever arm is $r$, not $2r$: the weight acts through the centre, halfway across the diameter. It is not the height of the centre of mass either, because the weight acts vertically. This torque tends to keep the vessel upright. The vessel is described as light, so its own weight is neglected.

**Why is the overturning torque Fh?** The reaction to the horizontal jet acts at the hole, a height $h$ above the pivot. Its perpendicular lever arm is therefore $h$:

$$\tau_{\text{jet}}=Fh.$$

At incipient tipping, the ground’s normal reaction acts through the pivot and contributes no torque about it. Thus $Fh=mgr$ at the threshold; a larger jet torque causes tipping, assuming the vessel cannot slide.

**Where does the final equation come from?** The mass leaving each second is $\dot m=\rho av$. Its horizontal momentum per second gives

$$F=\dot m\,v=\rho av^2=\rho a(2gh).$$

The water mass is density times cylindrical volume:

$$m=\rho\,\pi r^2(2h).$$

Substitute these into $Fh\geq mgr$:

$$\underbrace{a\rho(2gh)\,h}_{\text{overturning torque}}\geq\underbrace{\left[\pi r^2(2h)\rho\right]g\,r}_{\text{restoring torque}}.$$

$$2a\rho gh^2\geq2\pi\rho gr^3h.$$

For $h>0$, divide both sides by $2\rho gh$:

$$ah\geq\pi r^3.$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{h_{\text{critical}}=\frac{\pi r^3}{a}}$$

</div>

Equality is the tipping threshold. In this idealised model, the overturning torque is larger when $h>\pi r^3/a$. Here $h$ is **half the water depth**, so the critical total depth is $2\pi r^3/a$.

</div>
</details>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-12/' | relative_url }}">← p.&nbsp;12</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-13/' | relative_url }}">Scan p.&nbsp;13</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-14/' | relative_url }}">p.&nbsp;14 →</a></p>

</div>
