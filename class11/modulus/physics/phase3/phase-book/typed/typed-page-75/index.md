---
layout: default
title: "Typed 10.3"
book_page: "10.3"
scan: 75
parent: Typed pages
grand_parent: Phase Book
description: "Point-mass field, then field of a triangle, a rod, a ring and a spherical shell"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=75 book_page="10.3" chapter="Gravitation · Theory" %}

<div class="pcm-phyph3-sheet pb103">
<header class="pb103-head">
  <span class="pb103-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb103-logo">MODULUS</span>
    <span class="pb103-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>
<div class="pb103-cols">
<div class="pb103-col">

<p>The intensity of this gravitational field at a point \(P\) is given by the force per unit mass on a test particle kept at \(P\):</p>
<p>\(\vec{g} = \dfrac{\vec{F}_{g}}{m_{0}}\)</p>
<p>Where \(\vec{g}\) is the gravitational intensity or gravitational field strength. The gravitational field is, as we can see, a vector quantity.</p>
<p>The gravitational field at \(P\) due to a particle of mass \(m\) kept at the point \(O\) (origin) is given by</p>
<p>\(\vec{g} = \dfrac{\vec{F}_{g}}{m_{0}} = \left\lbrace -\dfrac{Gmm_{0}}{r^{2}}\hat{r} \right\rbrace \times \dfrac{1}{m_{0}} = -\dfrac{Gm}{r^{2}}\hat{r}\)</p>
<p>We could summarize this as:</p>
<img class="pb103-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-3-fig1.png" alt="Field at P points toward mass m, a distance r away.">
<p>Gravitational field at \(P\)</p>
<table class="pb103-tbl">
<tr><td>magnitude</td><td>direction</td></tr>
<tr><td>\(\dfrac{Gm}{r^{2}}\)</td><td>towards \(m\)</td></tr>
</table>
<p>Gravitational field, like gravitational force, follows superposition principle.</p>

<div class="pb103-ill">
<p class="pb103-ill-h">Illustration 3</p>
<p>Two points masses each of mass are placed at the corners of an equilateral triangle of side \(a\). Find the net gravitational field intensity at the third corner of the triangle.</p>
<p>Solution :</p>
<img class="pb103-fig pb103-fig-side" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-3-fig2.png" alt="Equilateral triangle PQR of side a, with equal fields at P from masses at Q and R, 60 degrees apart.">
<p>At point \(P\) there are two fields due to two mass kept at \(Q\) and \(R\) as each mass is \(m\) and its distance from \(P\) is equal hence both fields are equal \(g = \dfrac{Gm}{a^{2}}\).</p>
<p>Hence by law of parallelogram the net gravitational field <u>intensity is given by</u></p>
<p>\(g_{\mathrm{net}} = \sqrt{g^{2} + g^{2} + 2g.g\cos 60^{\circ}} = \sqrt{3}\, g\)</p>
<p>Hence \(g_{\mathrm{net}} = \dfrac{\sqrt{3}\, GM}{r^{2}}\)</p>
</div>

<div class="pb103-ill">
<p class="pb103-ill-h">Illustration 4</p>
<p>Find the field strength at a point along the axis of a thin rod of length \(L\) and mass \(M\), at a distance \(d\) from one end.</p>
<p>Solution:</p>
<img class="pb103-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-3-fig3.png" alt="Thin rod of length L, element dx, and field dg at a distance x, with d beyond the near end.">
<p>First we need to find the field due to an element of length \(dx\). The mass of the element is \(dm = \left(\dfrac{M}{L}\right)dx\), so contribution to the field is \(dg = G\dfrac{M}{L}\dfrac{dx}{x^{2}}\)</p>
<p>The total field strength is \(g = \dfrac{GM}{L}\displaystyle\int_{d}^{L+d}\dfrac{dx}{x^{2}}\)</p>
</div>

</div>
<div class="pb103-col">

<div class="pb103-box">
<p>\(= \dfrac{GM}{L}\left[\dfrac{1}{d} - \dfrac{1}{L+d}\right] = \dfrac{GM}{d(L+d)}\)</p>
<p>Notice that when \(d >> L\), we find \(g \to \dfrac{GM}{d^{2}}\), the result for a point particle.</p>
</div>

<p class="pb103-sec">2.1 &nbsp; FORCE ON A MASS KEPT IN A GRAVITATIONAL<br>FIELD</p>
<p>If gravitational field at any point \(P\) in space is \(\vec{g}_{P}\). Then the force on a point mass located at \(P\) is</p>
<p>\(F = m\)(gravitational field at \(P\))</p>
<p>\(= m\vec{g}_{P}\)</p>
<p>Clearly direction of force is in the direction of field \(\vec{g}_{P}\).</p>

<p class="pb103-sec">2.2 &nbsp; GRAVITATIONAL FIELD DUE TO SOME SYMMETRICALLY SHAPED OBJECTS :</p>
<p><strong>(I)</strong> The gravitational field of a ring on its axis: Let us consider a ring of mass \(M\) in the plane perpendicular to the plane of the paper. We want to find the gravitational field on its axis at a distance \(x\). Consider a differential length of the ring of mass \(dm\).</p>
<p>\(dg = \dfrac{Gdm}{Z^{2}}\)</p>
<img class="pb103-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-3-fig4.png" alt="Ring of radius a, element dm, and field dE at axial distance x, at angle alpha.">
<p>The Y components of the fields due to diametrically opposite elements cancel each other. Thus, the X components add up.</p>
<p>\(g = \displaystyle\int\dfrac{Gdm}{Z^{2}}\cos\alpha = \dfrac{G\cos\alpha}{z^{2}}\displaystyle\int dm\)</p>
<p>\(= \dfrac{GM\cos\alpha}{z^{2}} = \dfrac{GM\cdot x}{(a^{2}+x^{2})^{3/2}}\)</p>

<p><strong>(II)</strong> Gravitational field due to a uniform thin spherical shell: Consider a thin spherical shell of radius \(a\), mass \(M\) and of negligible thickness. Out of the spherical shell we consider a small ring of thickness \(a\, d\theta\). The shaded ring has mass \(dm = (M/2)\sin\theta\, d\theta\). The field at \(p\) due to this ring is</p>
<p>\(dg = \dfrac{G\cdot dm}{z^{2}}\cos\alpha = \dfrac{GM}{2}\dfrac{\sin\theta\, d\theta\cdot\cos\alpha}{z^{2}}\)</p>
<img class="pb103-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-3-fig5.png" alt="Spherical shell, shaded ring of width ad theta, point P at distance r, angles theta and alpha.">

</div>
</div>
<footer class="pb103-foot">
  <div class="pb103-foot-rule"><span class="pb103-brand">Gravitation</span></div>
  <span class="pb103-num">10.3</span>
</footer>
</div>
<style>
  .pb103 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb103-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb103-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb103-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb103-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb103-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb103-col { min-width: 0; }
  .pb103-sec { font-weight: 800; font-size: 0.98rem; margin: 0.45rem 0 0.25rem; }
  .pb103-fig { display: block; width: min(100%, 280px); height: auto; margin: 0.25rem auto; }
  .pb103-fig-side { float: right; width: min(52%, 220px); margin: 0.1rem 0 0.3rem 0.4rem; }
  .pb103-tbl { border-collapse: collapse; margin: 0.15rem 0 0.4rem; font-size: 0.92rem; }
  .pb103-tbl td { border: 1px solid #222; padding: 0.18rem 0.7rem; text-align: center; }
  .pb103-box { border: 1px solid #222; margin: 0 0 0.55rem; padding: 0.35rem 0.45rem 0.4rem; }
  .pb103-ill { border: 1px solid #222; margin: 0.35rem 0 0.55rem; padding: 0 0.45rem 0.4rem; }
  .pb103-ill-h { background: #d9d9d9; margin: 0 -0.45rem 0.35rem; padding: 0.1rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb103-foot { margin-top: 0.8rem; text-align: center; }
  .pb103-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb103-foot-rule::before, .pb103-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb103-foot .pb103-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb103-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb103 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>
{% include pcm_phyph3_typed_foot.html %}
