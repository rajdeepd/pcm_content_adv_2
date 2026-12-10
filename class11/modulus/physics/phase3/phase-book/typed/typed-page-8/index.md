---
layout: default
title: "Typed 9.2"
book_page: "9.2"
scan: 8
parent: Typed pages
grand_parent: Phase Book
description: "Illustration 1 solution; Illustration 2; 3. Moment of inertia; common shapes begin"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=8 book_page="9.2" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb92">

<header class="pb92-head">
  <span class="pb92-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb92-logo">MODULUS</span>
    <span class="pb92-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb92-cols">
<div class="pb92-col">

<p><strong>Solution:</strong></p>

<p>Since the belt does not slide on the pulleys, magnitude of velocity and acceleration of any point on the belt are same as velocity and tangential acceleration of any point on periphery of either of the pulleys.</p>

<p>We have</p>

<p>\(\vec{a}_{T} = \vec{\alpha} \times \vec{r},\quad a_{C} = \alpha_{A} r_{A} = \alpha_{B} r_{B}\)</p>

<p>Substituting \(r_{A} = 0.5\,\mathrm{m}\), \(r_{B} = 0.8\,\mathrm{m}\) and \(\alpha = 0.8\,\mathrm{rad/s}^{2}\), we have</p>

<p>\(a_{C} = 0.4\,\mathrm{m/s}^{2}\) and \(\alpha_{B} = \dfrac{a_{C}}{r_{B}} = \dfrac{\alpha_{A} r_{A}}{r_{B}} = 0.5\,\mathrm{rad/s}^{2}\)</p>

<p>Also,</p>

<p>\(\omega = \omega_{0} + \alpha t \Rightarrow t = \dfrac{\omega_{B} - \omega_{B0}}{\alpha_{B}}\)</p>

<p>Substituting \(\omega_{B0} = 0\), \(\omega_{B} = 10\,\mathrm{rad/s}\) and \(\alpha_{B} = 0.5\,\mathrm{rad/s}^{2}\), we have \(t = 20\,\mathrm{s}\).</p>

<span id="pb-moi" style="scroll-margin-top:5rem"></span>
<p class="pb92-sec">3. &nbsp; MOMENT OF INERTIA</p>

<p>The measure of a body’s rotational inertia is called moment of inertia and it is represented by \(I\). The moment of inertia of a body is a function of the mass of the body, the distribution of that mass around the axis of rotation.</p>

<p>Consider a particle of mass \(m\) situated at a distance \(r\) from the axis as shown in figure. Its moment of inertia \(I\) is defined as</p>

<p>\(I = mr^{2}\)</p>

<img class="pb92-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-2-particles.png" alt="Particles P, Q and R at distances r1, r2 and r3 from an axis through O.">

<p>If a system of particles is made of number of particles of masses \(m_{1}, m_{2}, m_{3}, \ldots, m_{n}\) at distance \(r_{1}, r_{2}, r_{3}, \ldots, r_{n}\) from the axis of rotation, its moment of inertia is defined as</p>

<p>\(I = m_{1}r_{1}^{2} + m_{2}r_{2}^{2} + m_{3}r_{3}^{2} + \cdots + m_{n}r_{n}^{2} = \displaystyle\sum_{i=1}^{n} m_{i}r_{i}^{2}\)</p>

</div>
<div class="pb92-col">

<div class="pb92-ill">

<p class="pb92-ill-h">Illustration 2</p>

<p>Four point masses lie at the corners of a rectangle with sides of length 3 m and 4 m, as shown in figure. Find the moment of inertia about each of the diagonals. Take \(M = 1\,\mathrm{kg}\).</p>

<img class="pb92-rect" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-2-rect.png" alt="Rectangle 3 m by 4 m with masses 4M, 3M, 2M and M. Diagonals are the axes A and B.">

<p><strong>Solution:</strong></p>

<p>For each mass we need its perpendicular distance from the axis. For each axis, two masses do not contribute to the moment of inertia. The other two are at the same distance</p>

<p>\(r = 3\sin 53^{\circ} = 2.4\,\mathrm{m}\)</p>

<p>\(I_{A} = (4\,\mathrm{kg})(2.4\,\mathrm{m})^{2} + (2\,\mathrm{kg})(2.4\,\mathrm{m})^{2} = 34.6\,\mathrm{kg\,m}^{2}\)</p>

<p>\(I_{B} = (1\,\mathrm{kg})(2.4\,\mathrm{m})^{2} + (3\,\mathrm{kg})(2.4\,\mathrm{m})^{2} = 23.0\,\mathrm{kg\,m}^{2}\)</p>

</div>

<span id="pb-continuous" style="scroll-margin-top:5rem"></span>
<p><strong>Moment of Inertia of a Continuous Body</strong></p>

<p>For calculating moment of inertia of a continuous body, we first divide the body into suitably chosen infinitesimal elements. The choice depends on symmetry of body. Consider an element of the body at a distance \(r\) from the axis of rotation. The moment of inertia of this element about the axis we defined as \((dm)r^{2}\) and the discrete sum over particles becomes integral over the body:</p>

<img class="pb92-dm" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-2-dm.png" alt="Continuous body beside an axis, with an element dm at distance r.">

<p>\(I = \displaystyle\int (dm)\, r^{2}\)</p>

</div>
</div>

<span id="pb-shapes" style="scroll-margin-top:5rem"></span>
<figure class="pb92-wide">
  <img src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-2-shapes.png" alt="Moment of inertia of a thin rod, a thick rod, a ring, a hollow cylinder, a disc, and a solid cylinder.">
</figure>

<footer class="pb92-foot">
  <div class="pb92-foot-rule"><span class="pb92-brand">Physics</span></div>
  <span class="pb92-num">9.2</span>
</footer>

</div>

<style>
  .pb92 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb92-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb92-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb92-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb92-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb92-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb92-col { min-width: 0; }
  .pb92-sec { font-weight: 800; font-size: 0.98rem; margin: 0.55rem 0 0.25rem; }
  .pb92-fig { display: block; width: min(100%, 220px); height: auto; margin: 0.2rem auto; }
  .pb92-rect { display: block; width: min(100%, 280px); height: auto; margin: 0.3rem auto; }
  .pb92-dm { float: right; width: 42%; max-width: 150px; height: auto; margin: 0 0 0.2rem 0.4rem; }
  .pb92-wide { margin: 0.6rem 0 0.2rem; }
  .pb92-wide img { display: block; width: 100%; height: auto; }
  .pb92-ill { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0 0.45rem 0.35rem; }
  .pb92-ill-h { background: #e6e6e6; margin: 0 -0.45rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb92-foot { margin-top: 0.8rem; text-align: center; }
  .pb92-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb92-foot-rule::before, .pb92-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb92-foot .pb92-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb92-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb92 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>

{% include pcm_phyph3_typed_foot.html %}
