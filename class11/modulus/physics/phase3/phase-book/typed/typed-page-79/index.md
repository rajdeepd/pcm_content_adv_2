---
layout: default
title: "Typed 10.7"
book_page: "10.7"
scan: 79
parent: Typed pages
grand_parent: Phase Book
description: "Latitude formula for g, shape of the earth, and intext questions 11–14"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=79 book_page="10.7" chapter="Gravitation · Theory" %}

<div class="pcm-phyph3-sheet pb107">
<header class="pb107-head">
  <span class="pb107-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb107-logo">MODULUS</span>
    <span class="pb107-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>
<div class="pb107-cols">
<div class="pb107-col">

<p class="pb107-eq">\(R = \sqrt{(mg)^{2} + (mr\omega^{2})^{2} + 2(mg)(mr\omega^{2})\cos(180 - \varphi)}\)</p>
<p class="pb107-eq">\(= \sqrt{(mg)^{2} + \left(mR\cos\varphi\,\omega^{2}\right)^{2} - 2m^{2}gR\omega^{2}\cos^{2}\varphi}\)</p>
<p class="pb107-eq">\(\left(\because\ r = R\cos\varphi;\ \cos(180^{\circ} - \varphi) = -\cos\varphi\right)\)</p>
<p class="pb107-eq">\(= \sqrt{(mg)^{2}\left[1 + \dfrac{R^{2}\omega^{4}\cos^{2}\varphi}{g^{2}} - 2\dfrac{R\omega^{2}}{g}\cos^{2}\varphi\right]}\)</p>
<p class="pb107-eq">\(= mg\sqrt{1 - 2\left(\dfrac{R\omega^{2}}{g}\right)\cos^{2}\varphi + \left(\dfrac{R\omega^{2}\cos\varphi}{g}\right)^{2}}\)</p>
<p class="pb107-eq">\(= mg\left(1 - 2\left(\dfrac{R\omega^{2}}{g}\right)\cos^{2}\varphi\right)^{1/2}\)</p>
<p class="pb107-eq">\(\left(\because\left(\dfrac{R\omega^{2}\cos\varphi}{g}\right)^{2} \ll 1,\ \text{it is neglected}\right)\)</p>
<p class="pb107-eq">\(= mg\left[1 - 2\left(\dfrac{1}{2}\right)\left(\dfrac{R\omega^{2}}{g}\right)(\cos^{2}\varphi)\right]\)</p>
<p class="pb107-eq">\(\left(\because\ \text{By binomial expression }(1 + x)^{n} \approx 1 + nx\text{ if }x \ll 1.\right)\)</p>
<p class="pb107-eq">\(= mg\left(1 - \dfrac{R\omega^{2}}{g}\cos^{2}\varphi\right)\)</p>
<p class="pb107-eq">\(\therefore\ R = m(g - R\omega^{2}\cos^{2}\varphi)\)</p>
<p>The resultant force is equal to the weight \(mg\) of the object at that latitude.</p>
<p class="pb107-eq">\(mg_{\varphi} = m(g - R\omega^{2}\cos^{2}\varphi)\)</p>
<p>Hence acceleration due to gravity at latitude \(\varphi\) is</p>
<p class="pb107-eq">\(g_{\varphi} = g - R\omega^{2}\cos^{2}\varphi\)</p>
<p>At equator, \(\varphi = 0^{\circ} \Rightarrow g_{0} = g - R\omega^{2}\); which is minimum</p>
<p>At poles \(\varphi = 90^{\circ} \Rightarrow g_{90} = g\); which is maximum</p>
<p>\(\therefore\) As latitude \(\varphi\) increases, \(g_{\varphi}\) increases.</p>
<p>If \(\omega\) changes, g at poles does not change, g at any other latitude decreases as \(w\) increases.</p>
<p class="pb107-sec" style="font-style: italic;">Variation of g due to shape of the earth</p>
<p>There will be variation of ‘g’ with latitude due to non spherical nature of the earth. The earth is not a perfect sphere. It is an ellipsoid, bulging at the equator and flattened at the poles. As the value of \(R\), the distance of object from centre of the earth changes, the value of g will also change. As that equatorial radius \(R_E\) is greater than the polar radius \(R_p\), the value of ‘\(g_E\)’ at the equator will be less and \(g_p\) at the poles will be more.</p>

</div>
<div class="pb107-col">

<div class="pb107-ill">
<p class="pb107-ill-h">Illustration 8</p>
<p>Two equal masses \(m\) and \(m\) are hung from a balance whose scale pans differ in vertical height by ‘h’. Determine the error in weighing in terms of density of the Earth \(\rho\).</p>
<p><strong>Solution:</strong></p>
<p class="pb107-eq">\(g_h = g\left[1 - \dfrac{2h}{R_e}\right],\ W_2 - W = mg_2 - mg_1\)</p>
<p class="pb107-eq">\(= 2mg\left[\dfrac{h_1}{R_e} - \dfrac{h_2}{R_e}\right]\)</p>
<p class="pb107-eq">\(= 2m\dfrac{GM}{R_e^{2}} \times \dfrac{h}{R_e}\ \left[\because g = \dfrac{GM}{R_e^{2}}\text{ and }h_1 - h_2 = h\right]\)</p>
<p>Error in weighing</p>
<p class="pb107-eq">\(= W_2 - W_1 = 2mG\dfrac{4}{3}\pi R_e^{3}\rho\dfrac{h}{R_e^{3}} = \dfrac{8\pi}{3}Gm\rho h\)</p>
</div>

<div class="pb107-ill">
<p class="pb107-ill-h">Illustration 9</p>
<p>If a pendulum has a period of exactly 1.00 sec at the equator, what would be its period at the south pole? Assume the earth to be spherical and rotational effect of the Earth is to be taken.</p>
<p><strong>Solution:</strong></p>
<p>Period of pendulum \(= 2\pi\sqrt{\dfrac{l}{g}}\)</p>
<p>Let \(T_1\) be the time period at pole and \(T_2\) is time period at equator. \(\dfrac{T_1}{T_2} = \sqrt{\dfrac{g_2}{g_1}}\)</p>
<p class="pb107-eq">\(\dfrac{T_1}{1} = \sqrt{\dfrac{g\left(1 - \dfrac{R_e\omega^{2}}{g}\right)}{g}} = 1 - \left(\dfrac{R_e\omega^{2}}{g}\right)^{\frac{1}{2}}\)</p>
<p class="pb107-eq">\(T_1 = 1 - \dfrac{R_e\omega^{2}}{2g}\). Since \(\dfrac{R_e\omega^{2}}{g} \ll 1\)</p>
<p>So, \(T_1 = 1 - \dfrac{1}{2}\dfrac{R_e\omega^{2}}{g}\)</p>
<p class="pb107-eq">\(= 0.998\) Second</p>
</div>

</div>
</div>

<div class="pb107-bar">
  <span class="pb107-dot" aria-hidden="true"></span>
  <span class="pb107-ln" aria-hidden="true"></span>
  <span class="pb107-pill">INTEXT EXERCISE: 2</span>
  <span class="pb107-ln" aria-hidden="true"></span>
  <span class="pb107-dot" aria-hidden="true"></span>
</div>

<div class="pb107-cols">
<div class="pb107-col">

<p><strong>11.</strong> If g on the surface of the earth is \(9.8\ \mathrm{ms^{-2}}\), its value at a height of 6400 km is (Radius of the earth = 6400 km).</p>
<p class="pb107-choice">(a) \(4.9\ \mathrm{ms^{-2}}\)</p>
<p class="pb107-choice">(b) \(9.8\ \mathrm{ms^{-2}}\)</p>
<p class="pb107-choice">(c) \(2.45\ \mathrm{ms^{-2}}\)</p>
<p class="pb107-choice">(d) \(19.6\ \mathrm{ms^{-2}}\)</p>
<p><strong>12.</strong> The correct graph between the Gravitational field intensity (\(I_G\)) due to a solid sphere and distance from the centre (\(r\)) will be</p>
<img class="pb107-fig-wide" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-7-fig1.png" alt="Graphs (a) and (b) of field intensity I_G against distance r. (a) falls from the vertical axis. (b) rises from the origin to a peak at R_e, then falls.">

</div>
<div class="pb107-col">

<img class="pb107-fig-wide" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-7-fig2.png" alt="Graphs (c) and (d) of field intensity I_G against distance r. (c) is level until a dashed line at R_e, then falls. (d) is a straight segment sloping down and ending above the axis near R_e.">
<p><strong>13.</strong> The acceleration due to gravity at an altitude of 1600 km and at a depth of 1600 km from the surface of the earth are in the ratio of</p>
<div class="pb107-opts">
<p>(a) 4 : 3</p>
<p>(b) 64 : 75</p>
<p>(c) 75 : 64</p>
<p>(d) 3 : 4</p>
</div>
<p><strong>14.</strong> The gravitational field at some point in space is \(\vec{g} = 3\hat{i} + 4\hat{j}\) N/kg. The force exerted on a 2 kg mass placed at that point is</p>
<div class="pb107-opts">
<p>(a) 5 N, \(53^{\circ}\) with x-axis</p>
<p>(b) 5 N, \(37^{\circ}\) with x-axis</p>
<p>(c) 10 N, \(53^{\circ}\) with x-axis</p>
<p>(d) 10 N, \(37^{\circ}\) with x-axis</p>
</div>

</div>
</div>
<footer class="pb107-foot">
  <div class="pb107-foot-rule"><span class="pb107-brand">Gravitation</span></div>
  <span class="pb107-num">10.7</span>
</footer>
</div>
<style>
  .pb107 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb107-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb107-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb107-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb107-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb107-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb107-col { min-width: 0; overflow-x: auto; }
  .pb107-sec { font-weight: 800; font-size: 0.98rem; margin: 0.45rem 0 0.25rem; }
  .pb107-fig { display: block; width: min(100%, 260px); height: auto; margin: 0.25rem auto; }
  .pb107-fig-wide { display: block; width: 100%; height: auto; margin: 0.25rem auto; }
  .pb107-eq { text-align: center; max-width: 100%; overflow-x: auto; }
  .pb107-choice { padding-left: 1.15rem; }
  .pb107-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.6rem; margin: 0.15rem 0 0.35rem; }
  .pb107-opts p { margin: 0.08rem 0; }
  .pb107-ill { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0 0.45rem 0.4rem; }
  .pb107-ill-h { background: #d9d9d9; margin: 0 -0.45rem 0.35rem; padding: 0.1rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb107-bar { display: flex; align-items: center; margin: 0.45rem 0 0.5rem; }
  .pb107-dot { width: 0.55rem; height: 0.55rem; background: #111; border-radius: 50%; flex: none; }
  .pb107-ln { flex: 1 1 0; border-top: 2px solid #111; }
  .pb107-pill { background: #111; color: #fff; font-weight: 800; font-style: italic; font-size: 0.78rem; letter-spacing: 0.04em; padding: 0.1rem 0.7rem; border-radius: 0.55rem; white-space: nowrap; }
  .pb107-foot { margin-top: 0.8rem; text-align: center; }
  .pb107-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb107-foot-rule::before, .pb107-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb107-foot .pb107-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb107-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb107 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>
{% include pcm_phyph3_typed_foot.html %}
