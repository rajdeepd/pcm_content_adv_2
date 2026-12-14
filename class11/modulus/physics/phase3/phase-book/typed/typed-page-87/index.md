---
layout: default
title: "Typed 10.15"
book_page: "10.15"
scan: 87
parent: Typed pages
grand_parent: Phase Book
description: "Circular-orbit satellites: speed, energy, angular momentum; Illustration 21; geostationary satellite."
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=87 book_page="10.15" chapter="Gravitation · Theory" %}

<div class="pcm-phyph3-sheet pb1015">

<header class="pb1015-head">
  <span class="pb1015-mark" aria-hidden="true">M</span>
  <span><span class="pb1015-logo">MODULUS</span><span class="pb1015-tag">MAKES EVERYONE POSITIVE</span></span>
</header>

<div class="pb1015-cols">
<div class="pb1015-col">

<p class="pb1015-sec">6. MOTION OF SATELLITES IN CIRCULAR ORBITS</p>
<p class="pb1015-sub">Orbital Speed</p>

<p>Suppose that a satellite of mass \(m\) orbits a planet in a circular orbit of radius \(r\).</p>

<p class="pb1015-eq">\(\Rightarrow \qquad F_g = \dfrac{GMm}{r^{2}}\)</p>

<img class="pb1015-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-15-fig1.png" alt="Planet M and satellite m a distance r apart. Force F sub g points toward M. Velocity v is tangent to the orbit.">

<p>If \(v_0\) is the orbital velocity of the satellite, then,</p>

<p class="pb1015-eq">\(\dfrac{mv_0^{2}}{r} = \dfrac{GMm}{r^{2}}\)</p>

<p class="pb1015-eq">\(\Rightarrow \qquad v_0 = \sqrt{\dfrac{GM}{r}} \qquad \text{...(1)}\)</p>

<p>Putting \(\dfrac{GM}{R^{2}} = g\) (acceleration due to gravity on the surface), we obtain,</p>

<p class="pb1015-eq">\(\Rightarrow \qquad v_0 = \sqrt{\dfrac{gR^{2}}{r}} \qquad \text{...(2)}\)</p>

<p>If the altitude of the orbit is \(h\), then,</p>

<p class="pb1015-eq">\(\Rightarrow \qquad v_0 = \sqrt{\dfrac{GM}{R+h}} = \sqrt{\dfrac{GM}{R(1+h/R)}} = \sqrt{\dfrac{gR}{(1+h/R)}}\)</p>

<p class="pb1015-sub">Angular Speed</p>

<p>The corresponding angular speed is, \(\omega = v_0/r\)</p>

<img class="pb1015-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-15-fig2.png" alt="Hatched Earth of mass M and radius R. Satellite m at P on a circular orbit of radius r, with inward force F sub g and tangent velocity v.">

<p>Putting \(v_0 = \sqrt{\dfrac{GM}{r}}\), we obtain, \(\omega = \sqrt{\dfrac{GM}{r^{3}}} = \sqrt{\dfrac{GM}{(R+h)^{3}}}\)</p>

<p class="pb1015-sub">Time Period of Revolution</p>

<p>The period of revolution \(T = 2\pi/\omega\)</p>

<p>Putting,</p>

<p class="pb1015-eq">\(\omega = \sqrt{\dfrac{GM}{r^{3}}}\),</p>

<p class="pb1015-eq">\(T = 2\pi\sqrt{\dfrac{r^{3}}{GM}} = 2\pi\sqrt{\dfrac{(R+h)^{3}}{GM}}\)</p>

<p class="pb1015-sub">Potential Energy</p>

<p>The Gravitational potential energy of the planet satellite system is \(PE = -\dfrac{GMm}{r}\). The –ve sign indicates that the satellite is subject to planet’s gravitational field.</p>

<p class="pb1015-sub">Kinetic Energy</p>

<p>KE of a satellite in orbit is given by</p>

<p class="pb1015-eq">\(\mathrm{KE} = \dfrac{1}{2}mv_0^{2}\), where \(v_0 = \sqrt{\dfrac{GM}{r}}\),</p>

<p class="pb1015-eq">\(\mathrm{KE} = \dfrac{GMm}{2r}\).</p>

</div>
<div class="pb1015-col">

<p class="pb1015-sub">Total Energy</p>

<p>The total mechanical energy of the satellite is equal to the sum of its potential and kinetic energies.</p>

<p class="pb1015-eq">Total energy \(E = \left(-\dfrac{GMm}{r}\right) + \left(\dfrac{GMm}{2r}\right)\)</p>

<p class="pb1015-eq">\(= -\dfrac{GMm}{2r}\)</p>

<p>The total energy is negative because the satellite is bound by the planet’s gravitational field.</p>

<p class="pb1015-sub">Angular Momentum</p>

<p>The angular momentum of the satellite is given by</p>

<p class="pb1015-eq">\(L = \qquad mv_0 r\).</p>

<p>Putting \(v_0 = \sqrt{\dfrac{GM}{r}}\), we obtain,</p>

<p class="pb1015-eq">\(L = m(\sqrt{GMr})\).</p>

<div class="pb1015-mvp">
<p class="pb1015-mvp-h">Most Valuable Point</p>
<p>○ The KE of the satellite is equal in magnitude to its total energy and one-half of its potential energy.</p>
<p>○ If we want to remove the satellite from its orbit to infinity we have to impart an additional energy equal in magnitude to its total energy, that is \(\dfrac{GMm}{2r}\).</p>
</div>

<div class="pb1015-ill">
<p class="pb1015-ill-h">Illustration 21</p>
<p>A space-ship is launched into a circular orbit close to the Earth’s surface. What additional speed should now be imparted to the spaceship to overcome the gravitational pull of the Earth.</p>
<p><em>Solution:</em></p>
<p>Let \(\Delta\) be the additional kinetic energy imparted to the spaceship to overcome the gravitation pull then</p>
<p class="pb1015-eq">\(K = \dfrac{GMm}{2R}\)</p>
<p class="pb1015-eq">Total kinetic energy \(= \dfrac{GMm}{2R} + \Delta K\)</p>
<p class="pb1015-eq">\(= \dfrac{GMm}{2R} + \dfrac{GMm}{2R} = \dfrac{GMm}{R}\)</p>
<p class="pb1015-eq">then \(\qquad \dfrac{1}{2}mv_2^{2} = \dfrac{GMm}{R} \Rightarrow v_2 = \sqrt{\dfrac{2GM}{R}}\)</p>
<p>But \(v_1 = \sqrt{\dfrac{GM}{R}}\). So Additional velocity</p>
<p class="pb1015-eq">\(= v_2 - v_1\)</p>
<p class="pb1015-eq">\(= \sqrt{\dfrac{2GM}{R}} - \sqrt{\dfrac{GM}{R}} = (\sqrt{2}-1)\sqrt{\dfrac{GM}{R}}\)</p>
</div>

<div class="pb1015-gray">
<p class="pb1015-sec">6.1 GEOSTATIONARY SATELLITE</p>
<p>A satellite which appears to be stationary when seen from earth is called a Geostationary satellite. For a satellite to be geostationary. <em>(i)</em> Its orbit must be circular</p>
<p class="pb1015-ind"><em>(ii)</em> It must rotate about the same axis as earth, <em>i.e.</em> it must move in the equatorial plane.</p>
<p><em>(iii)</em> It must revolve form west to east.</p>
<p><em>(iv)</em> Its time period must be 24 hours.</p>
</div>

</div>
</div>

<footer class="pb1015-foot"><div class="pb1015-foot-rule"><span class="pb1015-brand">Gravitation</span></div><span class="pb1015-num">10.15</span></footer>

</div>

<style>
  .pb1015 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb1015-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.75rem; }
  .pb1015-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb1015-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb1015-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb1015-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 1.15rem; align-items: start; }
  .pb1015-col { min-width: 0; }
  .pb1015-sec { font-weight: 800; margin: 0.45rem 0 0.2rem; }
  .pb1015-sub { font-weight: 800; font-style: italic; margin: 0.45rem 0 0.2rem; }
  .pb1015-fig { display: block; width: min(100%, 260px); height: auto; margin: 0.35rem auto; }
  .pb1015-eq { text-align: center; }
  .pb1015-ill { border: 1px solid #111; padding: 0.15rem 0.45rem 0.35rem; margin: 0.65rem 0; }
  .pb1015-ill-h { background: #d9d9d9; font-style: italic; font-weight: 700; display: inline-block; margin: 0 0 0.3rem; padding: 0.05rem 0.45rem; }
  .pb1015-mvp { border: 1px solid #111; margin: 0.55rem 0 0.7rem; padding: 0 0.4rem 0.35rem; }
  .pb1015-mvp-h { background: #333; color: #fff; font-style: italic; font-weight: 700; text-align: center; margin: 0 -0.4rem 0.35rem; padding: 0.2rem 0.4rem; }
  .pb1015-gray { background: #e4e4e4; padding: 0.35rem 0.45rem 0.45rem; margin: 0.4rem 0 0; }
  .pb1015-ind { padding-left: 1.1rem; }
  .pb1015-foot { margin-top: 1rem; text-align: center; }
  .pb1015-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb1015-foot-rule::before, .pb1015-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb1015-foot .pb1015-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb1015-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb1015 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>

{% include pcm_phyph3_typed_foot.html %}
