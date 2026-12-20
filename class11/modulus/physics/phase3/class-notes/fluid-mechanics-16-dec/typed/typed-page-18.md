---
layout: default
title: "Typed p. 18"
notes_page: 18
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: " Excess pressure in a drop — p. 18"
status: typed
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=18 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

*Continuation of the previous solution:* the agent supplies energy to increase the surface area of the drop.

### Excess pressure in a water droplet
{: .notebook-manuscript-heading}

Imagine a spherical water droplet of radius $R$ in air. Let $P$ be the pressure inside, $P_0$ the surrounding pressure and $S$ the surface tension. Prove that

$$\boxed{P-P_0=\frac{2S}{R}}.$$

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p18-droplet-pressure.svg" alt="Pressure and surface-tension forces on half a water drop." style="width:680px;max-width:100%;height:auto;display:block;margin:0.8rem auto;" />

#### Force balance on half-drop A

Imagine dividing the droplet into two hemispheres. Surface tension acts along the circumference of the circular cut:

$$\sum S\,d\ell=S\sum d\ell=S(2\pi R).$$

The pressure forces act over the projected circular area $\pi R^2$. The external-pressure force and surface-tension force oppose the internal-pressure force:

$$P_0(\pi R^2)+S(2\pi R)-P(\pi R^2)=0.$$

Therefore,

$$P\pi R^2=P_0\pi R^2+2\pi RS.$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{P=P_0+\frac{2S}{R}}.$$

</div>

The next sheet explains why the resultant pressure force uses $\pi R^2$, although the curved hemisphere has area $2\pi R^2$.

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-17/' | relative_url }}">← p.&nbsp;17</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-18/' | relative_url }}">Scan p.&nbsp;18</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-19/' | relative_url }}">p.&nbsp;19 →</a></p>

</div>
