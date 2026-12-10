---
layout: default
title: "Typed 9.9"
book_page: "9.9"
scan: 15
parent: Typed pages
grand_parent: Phase Book
description: "Conservation of mechanical energy, Illustration 15, Intext Exercise 3 Q21–Q27"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=15 book_page="9.9" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb99">

<header class="pb99-head">
  <span class="pb99-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb99-logo">MODULUS</span>
    <span class="pb99-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb99-top">
<div class="pb99-col" markdown="1">

<p class="pb99-sec">Problems Related to Conservation of Mechanical Energy</p>

Potential energy of a rigid body

$$dU=(dm)gy$$

$$U=\int y\,dm$$

$$=Mg\dfrac{\int y\,dm}{M}=Mg\,y_{cm}$$

$y\_{cm}=$ height of com above reference line

![Irregular rigid body of mass M. Element dm at height y above the U=0 reference line.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-pe.svg){: .pb99-fig}

**Kinetic energy of rigid body in fixed axis rotation** kinetic energy $dK$ of a element of mass is given as

$$dK=\dfrac{1}{2}\,dm\,v^{2}=\dfrac{1}{2}\,dm\,(\omega r)^{2}$$

$$K=\dfrac{1}{2}\omega^{2}\int dm\,r^{2}=\dfrac{1}{2}I_{p}\omega^{2}$$

![Rigid body rotating about fixed point P with angular speed omega. Element dm is at distance r from P.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-ke.svg){: .pb99-fig}

</div>
<div class="pb99-col" markdown="1">

<div class="pb99-ill" markdown="1">

<p class="pb99-ill-h">Illustration 15</p>

![Vertical rod of length l, lower end clamped. Dashed semicircle shows the path of the free end to the lowest position.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-ill15.svg){: .pb99-fig}

A uniform rod of mass $m$ and length $l$ is kept vertical with the lower end clamped. It is slightly pushed to let it fall down under gravity. Find its angular speed when the rod is passing through its lowest position. Neglect any friction at the clamp. What will be the linear speed of the free end at this instant?

**Solution:**

As the rod reaches its lowest position, the centre of mass is lowered by a distance $l$. Its gravitational potential energy is decreased by $mgl$. As no energy is lost against friction, this should be equal to the increase in the kinetic energy. As the rotation occurs about the horizontal axis through the clamped end, the moment of inertia is $I=ml^{2}/3$. Thus,

$$\dfrac{1}{2}I\omega^{2}=mgl\implies\dfrac{1}{2}\left(\dfrac{ml^{2}}{3}\right)\omega^{2}=mgl\quad\text{or}\quad\omega=\sqrt{\dfrac{6g}{l}}$$

The linear speed of the free end is $v=l\omega=\sqrt{6gl}$.

</div>

</div>
</div>

<div class="pb99-bar" aria-hidden="true"><span class="pb99-bar-label">INTEXT EXERCISE: 3</span></div>

<div class="pb99-cols">
<div class="pb99-col" markdown="1">

**21.** At any angular speed, a certain uniform solid sphere of diameter $D$ has half as much rotational kinetic energy as a certain uniform thin-walled hollow sphere of the same diameter when both are spinning about an axis through their centers. If the mass of the solid sphere is $M$, the mass of the hollow sphere is

<div class="pb99-opts" markdown="1">

(a) $3/5\,M$

(b) $5/3\,M$

(c) $5/6\,M$

(d) $6/5\,M$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $6/5\,M$

Same $\omega$ and $R$. Solid: $I=\dfrac{2}{5}MR^{2}$, so $K\_{s}=\dfrac{1}{5}MR^{2}\omega^{2}$. Thin hollow sphere: $I=\dfrac{2}{3}mR^{2}$, so $K\_{h}=\dfrac{1}{3}mR^{2}\omega^{2}$. Given $K\_{s}=\dfrac{1}{2}K\_{h}$:

$$\dfrac{1}{5}M=\dfrac{1}{6}m\implies m=\dfrac{6}{5}M.$$

</details>

**22.** A uniform rod mass $M$ and length $L$ is pivoted at one end such that it can rotate in a vertical plane. There is negligible friction at the pivot. The free end of the rod is held vertically above the pivot and then released. The angular acceleration of the rod when it makes an angle $\theta$ with the vertical is

![Rod of length L pivoted at the bottom, tilted by angle theta from the vertical, with Mg at the centre of mass.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-q22.svg){: .pb99-fig}

<div class="pb99-opts" markdown="1">

(a) $g\sin\theta$

(b) $\dfrac{g}{l}\sin\theta$

(c) $\dfrac{3g}{2l}\sin\theta$

(d) $\dfrac{6g}{l}\sin\theta$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $\dfrac{3g}{2l}\sin\theta$

Torque about the pivot: $\tau=Mg\cdot\dfrac{L}{2}\sin\theta$. With $I=\dfrac{ML^{2}}{3}$,

$$\alpha=\dfrac{\tau}{I}=\dfrac{Mg(L/2)\sin\theta}{ML^{2}/3}=\dfrac{3g}{2L}\sin\theta.$$

</details>

**23.** A body is rotating with constant angular velocity about a vertical axis fixed in an inertial frame. The net force on a particle of the body not on the axis is

<div class="pb99-opts-stack" markdown="1">

(a) horizontal and skew with the axis

(b) vertical

(c) horizontal and intersecting the axis

(d) none of these

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** horizontal and intersecting the axis

$\omega$ is constant, so $\alpha=0$ and there is no tangential force. Each off-axis particle needs a centripetal force $m\omega^{2}r$ toward the axis, which is horizontal and meets the axis.

</details>

**24.** A uniform rod of mass $m$ and length $L$ is shown in figure. Find $\alpha$ on releasing the rod.

![Horizontal rod hinged at O on the left wall, with mg downward at the midpoint.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-q24.svg){: .pb99-fig-mid}

</div>
<div class="pb99-col" markdown="1">

<div class="pb99-opts" markdown="1">

(a) $\dfrac{3g}{2L}$

(b) $\dfrac{6g}{5L}$

(c) $\dfrac{3g}{L}$

(d) $\dfrac{7g}{11L}$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $\dfrac{3g}{2L}$

Just after release from the horizontal, $\tau\_{O}=mg\cdot\dfrac{L}{2}$ and $I\_{O}=\dfrac{mL^{2}}{3}$, so

$$\alpha=\dfrac{mgL/2}{mL^{2}/3}=\dfrac{3g}{2L}.$$

</details>

**25.** Find $\alpha$ on releasing the rod

![Rod of mass m and length L hinged at O, held at 30 degrees above the horizontal, with mg at the centre.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-q25.svg){: .pb99-fig-mid}

<div class="pb99-opts" markdown="1">

(a) $\dfrac{3g}{4l}$

(b) $\dfrac{3\sqrt{3}\,g}{4l}$

(c) $\dfrac{7\sqrt{3}\,g}{2l}$

(d) $\dfrac{8\sqrt{3}\,g}{5l}$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (b)** $\dfrac{3\sqrt{3}\,g}{4l}$

Rod at $30^{\circ}$ above the horizontal. Moment arm of $mg$ about $O$ is $\dfrac{L}{2}\cos 30^{\circ}$. With $I_{O}=\dfrac{mL^{2}}{3}$,

$$\alpha=\dfrac{mg\cdot(L/2)\cdot(\sqrt{3}/2)}{mL^{2}/3}=\dfrac{3\sqrt{3}\,g}{4L}.$$

</details>

**26.** A rope is wound round a hollow cylinder of mass $2\,\mathrm{kg}$ and radius $0.5\,\mathrm{m}$. If the rope is pulled with a force of $80\,\mathrm{N}$, the angular acceleration of the cylinder will be:

<div class="pb99-opts" markdown="1">

(a) $20\,\mathrm{rad/s}^{2}$

(b) $40\,\mathrm{rad/s}^{2}$

(c) $60\,\mathrm{rad/s}^{2}$

(d) $80\,\mathrm{rad/s}^{2}$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $80\,\mathrm{rad/s}^{2}$

For a hollow cylinder about its axis, $I=mR^{2}$. Then $\tau=FR=I\alpha$ gives

$$\alpha=\dfrac{F}{mR}=\dfrac{80}{2\times 0.5}=80\,\mathrm{rad/s}^{2}.$$

</details>

**27.** Two masses $m\_{1}=12\,\mathrm{kg}$ and $m\_{2}=8\,\mathrm{kg}$ are tied to the ends of a string which passes over a a pulley of an Atwood’s machine. the mass of the pulley is $M=10\,\mathrm{kg}$ and its radius $R=0.1\,\mathrm{m}$. The acceleration of each mass is

![Atwood machine with pulley mass M radius R and hanging masses m1 and m2, with tensions T1, T2 and accelerations a.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-9-q27.svg){: .pb99-fig}

<div class="pb99-opts" markdown="1">

(a) $2.57\,\mathrm{m/s}^{2}$

(b) $3.57\,\mathrm{m/s}^{2}$

(c) $4.57\,\mathrm{m/s}^{2}$

(d) $1.57\,\mathrm{m/s}^{2}$

</div>

<details class="pb99-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $1.57\,\mathrm{m/s}^{2}$

Take the pulley as a disc, $I=\dfrac{1}{2}MR^{2}$. Then

$$a=\dfrac{(m\_{1}-m\_{2})g}{m\_{1}+m\_{2}+I/R^{2}}=\dfrac{(12-8)g}{12+8+M/2}=\dfrac{4g}{20+5}=\dfrac{4g}{25}\approx 1.57\,\mathrm{m/s}^{2}.$$

</details>

</div>
</div>

<footer class="pb99-foot">
  <div class="pb99-foot-rule"><span class="pb99-brand">Rotational Dynamics</span></div>
  <span class="pb99-num">9.9</span>
</footer>

</div>

<style>
  .pb99 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb99-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb99-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb99-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb99-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb99-top, .pb99-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb99-col { min-width: 0; overflow: hidden; }
  .pb99-col::after { content: ""; display: table; clear: both; }
  .pb99-bar { position: relative; border-top: 2px solid #222; margin: 0.45rem 0 0.55rem; min-height: 0.9rem; }
  .pb99-bar::before, .pb99-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb99-bar::before { left: 0; }
  .pb99-bar::after { right: 0; }
  .pb99-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; }
  .pb99-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0 0 0.35rem; letter-spacing: 0.01em; border-bottom: 2px double #222; padding-bottom: 0.12rem; }
  .pb99-ill { border: 1px solid #222; margin: 0.15rem 0; padding: 0 0.4rem 0.35rem; overflow: hidden; }
  .pb99-ill-h { background: #e6e6e6; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb99-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb99-opts-stack { display: grid; grid-template-columns: 1fr; gap: 0.05rem; margin: 0 0 0.45rem; }
  .pb99-opts p, .pb99-opts-stack p { margin: 0; }
  .pb99 img.pb99-fig, .pb99 .pb99-fig { float: right; clear: right; width: 42%; max-width: 148px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb99 img.pb99-fig-mid { display: block; width: min(100%, 240px); height: auto; margin: 0.2rem auto; }
  .pb99-foot { margin-top: 1rem; text-align: center; }
  .pb99-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb99-foot-rule::before, .pb99-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb99-foot .pb99-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb99-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb99 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb99 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  .pb99-sol { margin: 0.15rem 0 0.55rem; border: 1px solid #d1d5db; background: #fafafa; padding: 0.15rem 0.45rem 0.25rem; clear: both; }
  .pb99-sol > summary { cursor: pointer; font-weight: 700; font-size: 0.88rem; }
  .pb99-sol[open] > summary { margin-bottom: 0.25rem; }
</style>

{% include pcm_phyph3_typed_foot.html %}
