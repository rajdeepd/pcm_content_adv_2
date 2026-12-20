---
layout: default
title: "Typed p. 17"
notes_page: 17
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: " Work to break a drop — p. 17"
status: typed
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=17 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Work required to break a drop
{: .notebook-manuscript-heading}

**Question.** A water drop of radius $R=1\,\mathrm{cm}$ is broken into **1,000 equal small droplets** without any loss of mass. The surface tension of water is $S=7\times10^{-3}\,\mathrm{N\,m^{-1}}$. Find the work done by the agent.

*The number 1,000 is specified in the sheet’s diagram and solution.*

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p17-drop-fragmentation.svg" alt="One large drop breaks into 1,000 smaller equal droplets." style="width:680px;max-width:100%;height:auto;display:block;margin:0.8rem auto;" />

#### Solution

The work done increases the surface energy:

$$W=\Delta U=S\Delta A.$$

The initial and final surface areas are

$$A_i=4\pi R^2,\qquad A_f=1000(4\pi r^2).$$

Since no mass is lost, the total volume remains constant:

$$\frac43\pi R^3=1000\left(\frac43\pi r^3\right).$$

$$r^3=\frac{R^3}{1000}\quad\Rightarrow\quad r=\frac{R}{10}.$$

Hence,

$$\begin{aligned}
\Delta A&=A_f-A_i\\
&=1000\left[4\pi\left(\frac{R}{10}\right)^2\right]-4\pi R^2\\
&=36\pi R^2.
\end{aligned}$$

Using $R=10^{-2}\,\mathrm m$,

$$\begin{aligned}
W&=\Delta U=S\Delta A\\
&=7\times10^{-3}\times36\times3.14\times10^{-4}\\
&=7.9128\times10^{-5}\,\mathrm J.
\end{aligned}$$

<div class="notebook-yellow-box" markdown="1">

$$\boxed{W\approx7.91\times10^{-5}\,\mathrm J}$$

</div>

**Arithmetic correction.** The sheet gives $8.47\times10^{-6}\,\mathrm J$, but its displayed substitution evaluates to $7.91\times10^{-5}\,\mathrm J$. The surface tension above is retained exactly as supplied in the question.

Since the work is positive, energy must be supplied to create the additional surface area.

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-16/' | relative_url }}">← p.&nbsp;16</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-17/' | relative_url }}">Scan p.&nbsp;17</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-18/' | relative_url }}">p.&nbsp;18 →</a></p>

</div>
