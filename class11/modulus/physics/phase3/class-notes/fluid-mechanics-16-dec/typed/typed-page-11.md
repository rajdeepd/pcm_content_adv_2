---
layout: default
title: "Typed p. 11"
notes_page: 11
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: "Siphon speed, pressure at the bend and maximum water-jet range — p. 11"
status: typed
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=11 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Siphon — speed of liquid at B
{: .notebook-manuscript-heading}

Continuing the siphon diagram on page 10, apply Bernoulli’s equation between the free surface S and the outlet B. Take the outlet level as the reference level and neglect the free-surface speed:

$$P_0 + \rho g(h_1+h_2) + 0 = P_0 + 0 + \frac12\rho v^2.$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{v=\sqrt{2g(h_1+h_2)}}$$

</div>

### (ii) Pressure at C
{: .notebook-manuscript-heading}

The tube has a uniform cross-section, so the liquid has the same speed at C and B:

$$\left(\frac{\mathrm{TE}}{V}\right)_C=\left(\frac{\mathrm{TE}}{V}\right)_B.$$

$$P_C+\frac12\rho v^2+\rho g(h_1+h_2+h_3)=P_0+0+\frac12\rho v^2.$$

Cancel the equal kinetic-energy terms:

<div class="notebook-yellow-box" markdown="1">

$$\boxed{P_C=P_0-\rho g(h_1+h_2+h_3)}$$

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Maximum range of a water jet
{: .notebook-manuscript-heading}

**Question.** Find the depth $h$ of a small hole below the liquid’s free surface so that the horizontal range of the water jet is maximum. The free surface is at height $H$ above the ground; the hole is at height $H-h$.

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p11-maximum-range.svg" alt="Water leaves a small hole horizontally at speed v. The free surface is H above the ground, the hole is h below the surface and H minus h above the ground. The jet lands at P after horizontal range x." style="width:640px;max-width:100%;height:auto;display:block;margin:0.8rem auto;" />

**Solution.** For horizontal motion,

$$x=vt.$$

The initial vertical speed is zero, so the fall through height $H-h$ gives

$$H-h=\frac12gt^2,$$

$$x=v\sqrt{\frac{2(H-h)}{g}}.$$

Using the speed of efflux, $v=\sqrt{2gh}$,

$$x=\sqrt{2gh}\,\sqrt{\frac{2(H-h)}{g}}=2\sqrt{h(H-h)}.$$

For maximum range, set

$$\frac{dx}{dh}=0.$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{h=\frac H2}$$

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-10/' | relative_url }}">← p.&nbsp;10</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-11/' | relative_url }}">Scan p.&nbsp;11</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-12/' | relative_url }}">p.&nbsp;12 →</a></p>

</div>
