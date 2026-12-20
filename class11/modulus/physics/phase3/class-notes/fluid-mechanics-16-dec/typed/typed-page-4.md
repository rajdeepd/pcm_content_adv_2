---
layout: default
title: "Typed p. 4"
notes_page: 4
parent: Typed pages
grand_parent: "Fluid Mechanics — 16 Dec"
description: "Equation of continuity — volume V and speed v — p. 4"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=4 total=22 first=1 title="Fluid Mechanics — 16 Dec" base="/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec" cleaned=true toc="phys_classnotes_ph3_dec16_scan_toc" toc_book="phys-ph3-dec16" dock_toc=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Equation of continuity
{: .notebook-manuscript-heading}

To find the volume rate. Based on conservation of mass.

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/images/p4-continuity.svg" alt="Orange capital V is volume, in delta V and dV/dt. Blue lowercase v is velocity, in Av and on the flow arrow. The graph shows that velocity falling as area grows." style="width:680px;max-width:100%;height:auto;display:block;margin:0.6rem auto;" />

The inlet section is $MM'$, area $A$ (called $A_1$ in the algebra). The outlet section is $NN'$, area $A_2$.

Observe the liquid for a time $\Delta t$ at the input and the output.

At the input $MM'$, the volume of water entered is $A_1 x_1$.

$$A_1 x_1 = A_2 x_2 = \Delta V$$

Volume of water emitting $= A_2 x_2$.

Since there is no acceleration, the distance travelled at each end is speed times time, $x = v\,\Delta t$.

$$\Delta V = A_1 x_1 = A_2 x_2 \qquad (1)$$

$$\Delta V = A_1(v_1 \Delta t) = A_2(v_2 \Delta t)$$

$$\frac{Av}{\Delta t} = A_1 v_1 \qquad (2)$$

$$\frac{\Delta V}{\Delta t} = A_2 v_2 \qquad (3)$$

The sheet writes under these lines: **V → volume**.

<div class="notebook-yellow-box" markdown="1">

$$R = \frac{dV}{dt} = Av \qquad (1)$$

</div>

$R$ is the volume rate.

</div>

<div class="key-points" markdown="1">

**$V$ is volume. $v$ is velocity.**

The two letters are written the same size on the sheet. The gloss **V → volume** names the capital $V$.

- **Volume** is $V$ in $\Delta V$ and in $dV/dt$. $\Delta V$ is the volume of liquid that passes a section in time $\Delta t$. $R = dV/dt$ is how fast that volume passes. The arrow from the box says "volume rate".
- **Velocity** is $v$. It is $v_1$ and $v_2$, and it is the $v$ in $Av$ and in $Av\rho$. It sits next to an area, or it carries a subscript.

They meet because $x = v\,\Delta t$, so the volume that passes is $\Delta V = Ax = Av\,\Delta t$. Divide by the time:

$$\frac{dV}{dt} = Av$$

The $V$ on the left is volume. The $v$ on the right is speed. Area times volume is not a volume rate, so the second letter is not the volume.

On line (3), $\Delta V/\Delta t$ is that volume rate, and it equals $A_2$ times the outlet speed $v_2$. On line (2) the $v$ in the numerator is the same kind of speed, matched to $v_1$ at the inlet.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Mass rate
{: .notebook-manuscript-heading}

$$\frac{dm}{dt} = \rho R = Av\rho$$

$R$ is already the volume rate, so density times $R$ is the mass per unit time. The $v$ in $Av\rho$ is the speed again.

The lower figure opens from a narrow end at speed $v_1$ to a wide end at speed $v_2$. The graph beside it has area along the horizontal axis, from $A_1$ to $A_2$, and the curve falls. The sheet heads that graph "Area of cross section is constantly": a larger area goes with a smaller speed, and $Av$ does not change along the tube.

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-3/' | relative_url }}">← p.&nbsp;3</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/' | relative_url }}">Notes hub</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/scan/scan-page-4/' | relative_url }}">Scan p.&nbsp;4</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/fluid-mechanics-16-dec/typed/typed-page-5/' | relative_url }}">p.&nbsp;5 →</a></p>

</div>
