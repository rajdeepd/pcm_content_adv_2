---
layout: default
title: "Typed 10.13"
book_page: "10.13"
scan: 85
parent: Typed pages
grand_parent: Phase Book
description: "Kepler’s first and second laws; Illustrations 18–19; Kepler’s third law."
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=85 book_page="10.13" chapter="Gravitation · Theory" %}

<div class="pcm-phyph3-sheet pb1013">

<header class="pb1013-head">
  <span class="pb1013-mark" aria-hidden="true">M</span>
  <span><span class="pb1013-logo">MODULUS</span><span class="pb1013-tag">MAKES EVERYONE POSITIVE</span></span>
</header>

<div class="pb1013-cols">
<div class="pb1013-col">

<p class="pb1013-sec">5.2 KEPLER’S FIRST LAW (LAW OF ORBITS)</p>
<p>All planets move in elliptical orbits with the sun at one of the foci.</p>

<p class="pb1013-sec">5.3 KEPLER’S SECOND LAW (LAW OF AREAS)</p>
<img class="pb1013-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-13-fig1.png" alt="Ellipse with the sun at S and equal hatched areas ABS and DSC">
<p>The line joining the sun and a planet sweeps out equal areas in equal intervals of time. A planet takes the same time to travel from \(A\) to \(B\) as from \(C\) to \(D\) as shown in figure. (The shaded areas are equal). Naturally the planet has to move faster from \(C\) to \(D\). The law of areas is identical with the law of conservation of angular momentum.</p>
<img class="pb1013-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-13-fig2.png" alt="Ellipse with the sun at S, position r and velocity v">
<p>At an instant position vector of the planet relative to the sun is \(\vec{r}\) and its velocity is \(\vec{v}\). In time \(dt\) the area swept by the radius vector \(\vec{r}\) is \(d\vec{A} = \dfrac{1}{2}(\vec{r}\times\vec{v}\,dt)\)</p>
<p>Now Areal velocity or area swept per unit time will be</p>
<p>\(\dfrac{d\vec{A}}{dt} = \dfrac{1}{2}(\vec{r}\times\vec{v})\)</p>
<p>Multiplying dividing by mass ‘\(m\)’ we get</p>
<p>\(\dfrac{d\vec{A}}{dt} = \dfrac{m(\vec{r}\times\vec{v})}{2m} = \dfrac{\vec{L}}{2m}\)</p>
<p>\(\vec{L}\) is angular momentum of the planet relative to the sun (Focus).</p>
<p>There is no torque on the planet about the location of sun and therefore the angular momentum of the planet relative to the sun will remain constant</p>
<p>\(\dfrac{d\vec{A}}{dt} = \dfrac{\vec{L}}{2m} = \mathrm{constant}\)</p>
<p>If \(V_a\) and \(V_p\) are the speeds of the planet at apogee and perigee respectively</p>
<img class="pb1013-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-13-fig3.png" alt="Ellipse with apogee A and speed Va on the left, perigee P and speed Vp on the right, sun S between them">
<p>By conservation of angular momentum</p>
<p>\(m V_a r_a = m V_p r_p\)</p>
<p>clearly \(V_p &gt; V_a\)</p>
<p>(planets move faster when it is closest to sun)</p>
<p>\(-\dfrac{GMm}{r_a} + \dfrac{1}{2}m V_a^{2} = -\dfrac{GMm}{r_p} + \dfrac{1}{2}m V_p^{2}\)</p>
<p>Where \(r_a = a + ae,\ r_p = a - ae\)</p>
<p>Solving for the velocities, we get</p>
<p>\(V_a = \sqrt{\dfrac{GM}{a}\left(\dfrac{1-e}{1+e}\right)}\)</p>

</div>
<div class="pb1013-col">

<p>\(V_p = \sqrt{\dfrac{GM}{a}\left(\dfrac{1+e}{1-e}\right)}\)</p>
<p>Total energy of planet = Total energy at perigee</p>
<p>\(= -\dfrac{GMm}{r_p} + \dfrac{1}{2}m V_p^{2} = -\dfrac{GMm}{2a}\)</p>
<p>Magnitude of angular momentum \(= \lvert\vec{L}\rvert = m v_p r_p\)</p>
<p>\(= \sqrt{GMm^{2}\,a(1-e^{2})} = \sqrt{\dfrac{GMm^{2} b^{2}}{a}}\)</p>
<p>Note that the angular momentum does not depend on position of planet.</p>

<div class="pb1013-ill">
<p class="pb1013-ill-h">Illustration 18</p>
<p>A satellite revolves round a planet in a elliptical orbit. Its maximum and minimum distances from planet are \(1.5\times 10^{7}\) and \(0.5\times 10^{7}\) meter respectively. If the speed of the satellite at the farthest point is \(5\times 10^{3}\) m/s. Calculate the speed at the nearest point.</p>
<p><b>Solution:</b></p>
<p>The angular momentum of the satellite about the planet is constant or \(m v_1 r_1 = m v_2 r_2\)</p>
<p>or \(v_1 r_1 = v_2 r_2\) …(i)</p>
<p>\(v_1 = \dfrac{v_2 r_2}{r_1} = \dfrac{5\times 10^{3}\times 1.5\times 10^{7}}{0.5\times 10^{7}}\)</p>
<p>\(v_1 = 1.5\times 10^{4}\) m/s.</p>
</div>

<div class="pb1013-ill">
<p class="pb1013-ill-h">Illustration 19</p>
<p>If a satellite is revolving around a planet of mass \(M\) in an elliptical orbit of semi-major axis \(a\) show that the orbital speed of the satellite when it is at a distance \(r\) from the focus will be given by</p>
<p>\(v^{2} = GM\left[\dfrac{2}{r}-\dfrac{1}{a}\right]\)</p>
<p><b>Solution:</b></p>
<p>For a satellite of mass \(m\) moving in an elliptical orbit around a planet of mass \(M\) the mechanical energy is given by \(E = \left(\dfrac{GMm}{2a}\right)\) and remain constant.</p>
<p>So, K.E. + P.E. \(= -\left(\dfrac{GMm}{2a}\right)\). When the satellite is at a distance \(r\)</p>
<p>\(\dfrac{1}{2}mv^{2} - \dfrac{GMm}{r} = -\dfrac{GMm}{2a}\)</p>
<p>\(\Rightarrow \dfrac{1}{2}mv^{2} = GMm\left[\dfrac{1}{r} - \dfrac{1}{2a}\right]\)</p>
<p>\(\Rightarrow v^{2} = 2GM\left[\dfrac{1}{r} - \dfrac{1}{2a}\right] = GM\left[\dfrac{2}{r} - \dfrac{1}{a}\right]\)</p>
</div>

<p class="pb1013-sec">5.4 KEPLER’S THIRD LAW (Law of Periods)</p>
<p>The square of the time for the planet to complete a revolution about the sun is proportional to the cube of semi-major axis of the elliptical orbit.</p>
<p>\(\dfrac{d\vec{A}}{dt} = \dfrac{\text{Area of ellipse}}{\text{Time period}} = \dfrac{\lvert\vec{L}\rvert}{2m}\)</p>
<p>Time period \(= \dfrac{2m(\pi\, ab)}{\lvert\vec{L}\rvert} = \dfrac{2\pi}{\sqrt{GM}}\, a^{3/2}\)</p>
<p>\(T \propto a^{3/2}\)</p>
<p>or \(T^{2} \propto a^{3}\)</p>

</div>
</div>

<footer class="pb1013-foot"><div class="pb1013-foot-rule"><span class="pb1013-brand">Gravitation</span></div><span class="pb1013-num">10.13</span></footer>
</div>

<style>
  .pb1013 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem; }
  .pb1013-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb1013-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb1013-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb1013-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb1013-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 1.15rem; align-items: start; }
  .pb1013-col { min-width: 0; }
  .pb1013-sec { font-weight: 800; font-size: 0.98rem; margin: 0.45rem 0 0.25rem; }
  .pb1013-fig { display: block; width: min(100%, 260px); height: auto; margin: 0.3rem auto; }
  .pb1013-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.7rem; margin: 0.12rem 0 0.28rem; }
  .pb1013-opts p { margin: 0.06rem 0; }
  .pb1013-ill { border: 1px solid #111; margin: 0.35rem 0; padding: 0 0.4rem 0.35rem; }
  .pb1013-ill-h { background: #d9d9d9; margin: 0 -0.4rem 0.3rem; padding: 0.08rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb1013-foot { margin-top: 1rem; text-align: center; }
  .pb1013-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb1013-foot-rule::before, .pb1013-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb1013-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb1013-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb1013 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>

{% include pcm_phyph3_typed_foot.html %}
