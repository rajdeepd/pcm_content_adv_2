---
layout: default
title: "Typed p. 12"
notes_page: 12
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: " Time to empty a tank — p. 12"
status: typed
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=12 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Time to drain a tank
{: .notebook-manuscript-heading}

**16 Dec — Question.** A tank of constant cross-sectional area $A$ initially contains water to depth $H$. Water drains through a small hole of area $a$ in its bottom, with $a\ll A$. Find the time for the level to fall to height $h$.

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p12-draining-tank.svg" alt="A tank of area A drains through a bottom hole of area a. Initial depth H, current depth h, a small change dh, falling surface speed v1 and discharge speed v2 are marked." style="width:640px;max-width:100%;height:auto;display:block;margin:0.8rem auto;" />

**Solution.** The speed of efflux at instantaneous depth $h$ is

$$v_2=\sqrt{2gh}.$$

By continuity, the volume flow rate is

$$R=Av_1=av_2.$$

Since the water level falls, $v_1=-dh/dt$. Hence

$$-A\frac{dh}{dt}=a\sqrt{2gh}.\qquad (1)$$

Separating the variables,

$$-\frac Aa\frac{dh}{\sqrt h}=\sqrt{2g}\,dt.\qquad (2)$$

### On integrating
{: .notebook-manuscript-heading}

Integrate from the initial depth $H$ at time zero to depth $h$ at time $t$:

$$-\frac Aa\int_H^h\frac{du}{\sqrt u}=\sqrt{2g}\int_0^t d\tau.$$

$$2\frac Aa\left(\sqrt H-\sqrt h\right)=\sqrt{2g}\,t.$$

$$t=\frac{2}{\sqrt{2g}}\frac Aa\left(\sqrt H-\sqrt h\right).$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{t=\sqrt{\frac2g}\,\frac Aa\left(\sqrt H-\sqrt h\right)}$$

</div>

<details class="notebook-explain" markdown="1">
<summary>Correction to the scan: sign and square roots</summary>
<div class="notebook-explain-body" markdown="1">

Because $h$ decreases, $dh/dt$ is negative. The minus sign makes the elapsed time positive. Integrating $dh/\sqrt h$ gives $2\sqrt h$, so the result contains $\sqrt H-\sqrt h$, not $\sqrt{H-h}$.

</div>
</details>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-11/' | relative_url }}">← p.&nbsp;11</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-12/' | relative_url }}">Scan p.&nbsp;12</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-13/' | relative_url }}">p.&nbsp;13 →</a></p>

</div>
