---
layout: default
title: "Typed 10.4"
book_page: "10.4"
scan: 76
parent: Typed pages
grand_parent: Phase Book
description: "Field of a spherical shell and a solid sphere; force on a ring and on concentric shells"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=76 book_page="10.4" chapter="Gravitation · Theory" %}

<div class="pcm-phyph3-sheet pb104">
<header class="pb104-head">
  <span class="pb104-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb104-logo">MODULUS</span>
    <span class="pb104-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>
<div class="pb104-cols">
<div class="pb104-col">

<p>From \(\Delta OAP\), \(z^{2} = a^{2} + r^{2} - 2ar\cos\theta\)</p>
<p>or \(2z\, dz = 2ar\sin\theta\, d\theta\)</p>
<p>or \(\sin\theta\, d\theta = z\, dz/a.r\)</p>
<p>Also, from \(\Delta OAP\), \(a^{2} = z^{2} + r^{2} - 2zr\cdot\cos\alpha\)</p>
<p>\(\cos\alpha = \dfrac{z^{2} + r^{2} - a^{2}}{2\cdot z\cdot r}\)</p>
<p>\(dg = \dfrac{GM}{2z^{2}}\left(\dfrac{z\, dz}{ar}\right)\left[\dfrac{z^{2} + r^{2} - a^{2}}{2zr}\right]\)</p>
<p>Thus, \(dg = \dfrac{GM}{4ar^{2}}\left[1 - \dfrac{a^{2} - r^{2}}{z^{2}}\right]dz\)</p>
<p>\(\displaystyle\int dg = \dfrac{GM}{4a^{2}r^{2}}\left[\displaystyle\int dz - \displaystyle\int\dfrac{a^{2} - r^{2}}{z^{2}}dz\right]\)</p>

<p><strong>Case I:</strong> (Point \(P\) is Outside the Shell, \(r > a\)):</p>
<p>\(\displaystyle\int dg = \dfrac{GM}{4a^{2}r^{2}}\left[\displaystyle\int_{a-r}^{a+r} dz - \displaystyle\int_{a-r}^{a+r}\dfrac{a^{2} - r^{2}}{z^{2}}dz\right]\)</p>
<p>\(g = \dfrac{GM}{4ar^{2}}\left[z + \dfrac{a^{2} - r^{2}}{z}\right]_{r-z}^{r+a} = \dfrac{GM}{r^{2}}\)</p>
<p>We see that the shell may be treated as a point particle of the same mass placed at its centre to calculate the gravitational field at an external point.</p>

<p><strong>Case II.</strong> ( Point \(P\) is inside the shell, \(r < a\)).</p>
<p>\(\displaystyle\int dg = \dfrac{GM}{4a^{2}r^{2}}\left[\displaystyle\int_{a-r}^{a+r} dz - \displaystyle\int_{a-r}^{a+r}\dfrac{a^{2} - r^{2}}{z^{2}}dz\right]\)</p>
<p>\(g = \dfrac{GM}{4ar^{2}}\left[z + \dfrac{a^{2} - r^{2}}{z}\right]_{a-r}^{a+r} = 0\)</p>
<p>We see that the field inside a uniform spherical shell is zero.</p>

<p><strong>(III)</strong> Gravitational field due to a uniform Solid sphere</p>
<p><strong>Case I.</strong> Gravitational field outside a solid sphere: The sphere can be thought of as composed of many shells from radius = 0 to radius = \(a\). The point \(P\) is at a distance \(r\) from the centre of all these concentric shells.</p>
<p>\(\Rightarrow g = \dfrac{G}{r^{2}}[\Delta M_{1} + \Delta M_{2}...]\)</p>
<p>\(g = \dfrac{GM}{r^{2}}\)</p>
<p><strong>Case II:</strong> Gravitational field inside a uniform solid sphere: Consider a sphere of radius \(r\) and a point \(P\) on its surface. Since this point is inside the shells having radii larger than \(r\), they do not contribute to the field at \(P\).</p>
<img class="pb104-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-4-fig1.png" alt="Solid sphere of radius R with a shaded inner sphere of radius r and point P on its surface.">
<p>Shells that are less than radius ‘\(r\)’, contribute to the gravitational field at \(P\). The mass of the sphere of radius \(r\) is</p>
<p>\(M' = \dfrac{M\cdot\dfrac{4}{3}\pi r^{3}}{\dfrac{4}{3}\pi R^{3}} = \dfrac{M\cdot r^{3}}{R^{3}}\)</p>

</div>
<div class="pb104-col">

<p>\(\because g_{P} = \dfrac{GM'}{r^{2}} \Rightarrow g_{P} = \dfrac{GMr}{R^{3}}\)</p>
<p>(i) The graph shows the variation of \(E\) due to solid sphere of radius \(Rg\) with the distance \(r\) from its centre.</p>
<img class="pb104-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-4-fig2.png" alt="Graph of field versus r: linear rise to R, then a 1 over r squared fall.">
<p>\(E = \dfrac{GM}{r^{2}};\ r \ge R\)</p>
<p>\(E = \dfrac{GM}{R^{3}}\cdot r,\ r < R\)</p>

<div class="pb104-ill">
<p class="pb104-ill-h">Illustration 5</p>
<p>Find the force of interaction between the ring and the sphere as shown below:</p>
<img class="pb104-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-4-fig3.png" alt="Ring of mass M and radius R, and a sphere of mass m and radius r, a distance x apart.">
<p>Solution:</p>
<img class="pb104-fig pb104-fig-side" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-4-fig4.png" alt="Ring of mass M and radius R with the sphere replaced by a point mass m on the axis.">
<p>Field due to a point mass and a solid sphere having same mass is identical. If the sphere of mass ‘\(m\)’ exerts an attractive force \(F\) on the ring. Then the force would remain the same even if the sphere is replaced by a point mass. Replacing the sphere with a point mass ‘\(m\)’ and placing it at the location of spheres center \(C\). Fore on the mass \(m\) can be calculated as</p>
<p>\(F = m\) (field due to ring at \(C\))</p>
<p>\(= m\dfrac{GMx}{(R^{2}+x^{2})^{3/2}}\) towards the ring.</p>
<p>This is also the force experienced by the ring.</p>
</div>

<div class="pb104-ill">
<p class="pb104-ill-h">Illustration 6</p>
<p>Two concentric shells of masses \(M_{1}\) and \(M_{2}\) are situated as shown in fig. Find the force on a particle of mass \(m\) when the particle is located at (a) \(r = a\) (b) \(r = b\) and (c) \(r = c\). The distance \(r\) is measured from the centre of the shell.</p>
<img class="pb104-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p10-4-fig5.png" alt="Two concentric shells M1 and M2, with points at distances a, b and c from the centre.">
<p>Solution:</p>
<p>We know that attraction at an external point due to a spherical shell of mass \(M\) is \((GM/r^{2})\) while at an internal point is zero. So,</p>
<p>(a) For \(r = a\), the point is external to both the shells; So, \(g_{A} = \dfrac{G(M_{1}+M_{2})}{a^{2}}\). So, \(F_{A} = mg_{A} = Gm(M_{1}+M_{2})/a^{2}\)</p>
<p>(b) For \(r = b\), the point is external to the shell of mass \(M_{2}\) and internal to the shell of mass \(M_{1}\); so \(g_{B} = \dfrac{GM_{2}}{b^{2}} + 0\), i.e., \(F_{B} = mg_{B} = (GM_{2}m/b^{2})\)</p>
<p>(c) For \(r = c\) the point is internal to both the shells, so \(g_{C} = 0 + 0 = 0\)</p>
</div>

</div>
</div>
<footer class="pb104-foot">
  <div class="pb104-foot-rule"><span class="pb104-brand">Physics</span></div>
  <span class="pb104-num">10.4</span>
</footer>
</div>
<style>
  .pb104 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb104-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb104-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb104-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb104-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb104-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.15rem; align-items: start; }
  .pb104-col { min-width: 0; }
  .pb104-sec { font-weight: 800; font-size: 0.98rem; margin: 0.45rem 0 0.25rem; }
  .pb104-fig { display: block; width: min(100%, 260px); height: auto; margin: 0.25rem auto; }
  .pb104-fig-side { float: right; width: min(46%, 180px); margin: 0.1rem 0 0.3rem 0.4rem; }
  .pb104-ill { border: 1px solid #222; margin: 0.35rem 0 0.55rem; padding: 0 0.45rem 0.4rem; }
  .pb104-ill-h { background: #d9d9d9; margin: 0 -0.45rem 0.35rem; padding: 0.1rem 0.45rem; font-style: italic; font-weight: 700; }
  .pb104-foot { margin-top: 0.8rem; text-align: center; }
  .pb104-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb104-foot-rule::before, .pb104-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb104-foot .pb104-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb104-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb104 p { margin: 0.22rem 0; font-size: 0.92rem; line-height: 1.35; }
</style>
{% include pcm_phyph3_typed_foot.html %}
