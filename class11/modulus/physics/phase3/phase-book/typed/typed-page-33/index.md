---
layout: default
title: "Typed 9.27"
book_page: "9.27"
scan: 33
parent: Typed pages
grand_parent: Phase Book
description: "Exercise-2 Moment of Inertia Q1–Q10 — Rotational Dynamics 9.27"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=33 book_page="9.27" chapter="Rotational Dynamics · Exercise-2" %}

<div class="pcm-phyph3-sheet pb927">

<header class="pb927-head">
  <span class="pb927-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb927-logo">MODULUS</span>
    <span class="pb927-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb927-bar" aria-hidden="true"><span class="pb927-bar-label">EXERCISE - 2</span></div>

<div class="pb927-cols">
<div class="pb927-col" markdown="1">

<p class="pb927-sec">Moment of Inertia</p>

**1.** A thin uniform rod of length $4l$, mass $4m$ is bent at the points as shown in the fig. What is the moment of inertia of the rod about the axis passing point $O$ and perpendicular to the plane of the paper.

![W-shaped rod of four segments of length l meeting at 90 degrees; axis through centre peak O.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-27-q1.svg){: .pb927-fig-mid}

<div class="pb927-opts" markdown="1">

(a) $\dfrac{ml^{2}}{3}$

(b) $\dfrac{10ml^{2}}{3}$

(c) $\dfrac{ml^{2}}{12}$

(d) $\dfrac{ml^{2}}{24}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-shapes" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · thin rod</a> and <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-shapes-2" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · rod about one end</a>, <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">parallel axis</a>.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (b)** $\dfrac{10ml^{2}}{3}$

Each of the four equal parts has mass $m$ and length $l$. The two segments that meet at $O$ contribute $2\times\dfrac{ml^{2}}{3}$. Each outer segment has $I_{cm}=\dfrac{ml^{2}}{12}$ and its centre of mass at distance $\sqrt{5}\,l/2$ from $O$, so each outer contributes $\dfrac{ml^{2}}{12}+m\dfrac{5l^{2}}{4}=\dfrac{4ml^{2}}{3}$. Total

$$I_{O}=\dfrac{2ml^{2}}{3}+2\cdot\dfrac{4ml^{2}}{3}=\dfrac{10ml^{2}}{3}.$$

</details>

**2.** Three identical uniform rods, each of length $l$, are joined to form a rigid equilateral triangle. Its radius of gyration about an axis passing through a corner and perpendicular to the plane of the triangle is:

<div class="pb927-opts" markdown="1">

(a) $\dfrac{l}{\sqrt{3}}$

(b) $\dfrac{l}{\sqrt{2}}$

(c) $\dfrac{l}{\sqrt{5}}$

(d) $\dfrac{l}{\sqrt{7}}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-k" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · radius of gyration</a> and <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">parallel axis</a>. <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-shapes" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · thin rod</a>.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (b)** $\dfrac{l}{\sqrt{2}}$

Two rods through the corner: $I=2\times\dfrac{ml^{2}}{3}$. Opposite rod: $I=\dfrac{ml^{2}}{12}+m\left(\dfrac{\sqrt{3}\,l}{2}\right)^{2}=\dfrac{5ml^{2}}{6}$. Total $I=\dfrac{3ml^{2}}{2}$. With total mass $3m$,

$$k=\sqrt{\dfrac{I}{3m}}=\dfrac{l}{\sqrt{2}}.$$

</details>

**3.** Three rings each of mass $m$ and radius $r$ are so placed that they touch each other. The radius of gyration of the system about the axis as shown in the figure is:

![Three coplanar rings touching; dashed vertical axis through the top centre and the contact of the bottom two.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-27-q3.svg){: .pb927-fig}

<div class="pb927-opts" markdown="1">

(a) $\sqrt{\dfrac{6}{5}}\,r$

(b) $\sqrt{\dfrac{5}{6}}\,r$

(c) $\sqrt{\dfrac{6}{7}}\,r$

(d) $\sqrt{\dfrac{7}{6}}\,r$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-shapes" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · ring</a>, <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · parallel axis</a> and <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-k" style="font-weight:400;color:#2f6f54;text-decoration:none">radius of gyration</a>.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $\sqrt{\dfrac{7}{6}}\,r$

About the vertical axis in the plane of the rings: top ring about a diameter $I=\dfrac{1}{2}mr^{2}$. Each bottom ring: $\dfrac{1}{2}mr^{2}+mr^{2}=\dfrac{3}{2}mr^{2}$. Total $I=\dfrac{7}{2}mr^{2}$. With mass $3m$,

$$k=\sqrt{\dfrac{7r^{2}}{6}}=\sqrt{\dfrac{7}{6}}\,r.$$

</details>

**4.** A hollow cylinder has mass $M$, outside radius $R\_{2}$ and inside radius $R\_{1}$. Its moment of inertia about an axis parallel to its symmetry axis and tangential to the outer surface is equal to:

<div class="pb927-opts" markdown="1">

(a) $\dfrac{M}{2}(R\_{2}^{2}+R\_{1}^{2})$

(b) $\dfrac{M}{2}(R\_{2}^{2}-R\_{1}^{2})$

(c) $\dfrac{M}{4}(R\_{2}+R\_{1})^{2}$

(d) $\dfrac{M}{2}(3R\_{2}^{2}+R\_{1}^{2})$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-shapes-2" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · thick hollow cylinder</a> and <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">parallel axis</a>. <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-ill3" style="font-weight:400;color:#2f6f54;text-decoration:none">Illustration 3</a> is the same shift out to a tangent axis, worked for a sphere.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $\dfrac{M}{2}(3R\_{2}^{2}+R\_{1}^{2})$

About the symmetry axis $I\_{cm}=\dfrac{M}{2}(R\_{1}^{2}+R\_{2}^{2})$. Shift by $R\_{2}$:

$$I=I_{cm}+MR_{2}^{2}=\dfrac{M}{2}(R_{1}^{2}+3R_{2}^{2}).$$

</details>

**5.** A circular plate of radius $R/2$ is cut from one edge of a thin circular plate of radius $R$. The moment of inertia of the remaining portion about an axis through $O$ perpendicular to plane of the plate (i.e., about the $z$-axis) is ($M=$ mass of remaining circular plate.)

![Large disc of radius R centred at O with a circular cut-out of radius R/2 whose rim touches O and the outer edge.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-27-q5.svg){: .pb927-fig-mid}

</div>
<div class="pb927-col" markdown="1">

<div class="pb927-opts" markdown="1">

(a) $\dfrac{13}{24}MR^{2}$

(b) $\dfrac{7}{12}MR^{2}$

(c) $\dfrac{13}{32}MR^{2}$

(d) $\dfrac{5}{7}MR^{2}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-10/' | relative_url }}#pb-ill4" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.4 · Illustration 4</a> removes a circular cavity from a disc and takes I about the z-axis through O.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $\dfrac{13}{24}MR^{2}$

Removed disc has area ratio $1/4$, so if remaining mass is $M$ then original mass is $\dfrac{4M}{3}$. Then

$$I=\dfrac{1}{2}\left(\dfrac{4M}{3}\right)R^{2}-\left[\dfrac{1}{2}\left(\dfrac{M}{3}\right)\left(\dfrac{R}{2}\right)^{2}+\left(\dfrac{M}{3}\right)\left(\dfrac{R}{2}\right)^{2}\right]=\dfrac{13}{24}MR^{2}.$$

</details>

**6.** Four holes radius $R$ are cut from a thin square plate of side $4R$ and mass $M$. The moment of inertia of the remaining portion about $z$-axis is

![Square plate of side 4R centred on dashed x–y axes with four circular holes of radius R, one in each quadrant.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-27-q6.svg){: .pb927-fig}

<div class="pb927-opts" markdown="1">

(a) $\dfrac{\pi}{12}MR^{2}$

(b) $\left(\dfrac{4}{3}-\dfrac{\pi}{4}\right)MR^{2}$

(c) $\left(\dfrac{8}{3}-\dfrac{10\pi}{16}\right)MR^{2}$

(d) $\left(\dfrac{4}{3}-\dfrac{\pi}{6}\right)MR^{2}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-10/' | relative_url }}#pb-ill4" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.4 · Illustration 4</a> removes a disc from a lamina. <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-10/' | relative_url }}#pb-ill6" style="font-weight:400;color:#2f6f54;text-decoration:none">Illustration 6</a> is a square plate about its centre.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $\left(\dfrac{8}{3}-\dfrac{10\pi}{16}\right)MR^{2}$

Square about the centre, perpendicular: $I=\dfrac{M(4R)^{2}}{6}=\dfrac{8}{3}MR^{2}$. Each hole has mass $m=\dfrac{\pi M}{16}$ and $I_{O}=\dfrac{1}{2}mR^{2}+m(2R^{2})=\dfrac{5}{2}mR^{2}$. Four holes remove $\dfrac{10\pi}{16}MR^{2}$.

</details>

**7.** A uniform disc of radius $8\,\mathrm{cm}$ lies in the $x$-$y$ plane, with its centre at origin. Its moment of inertia about $z$-axis is equal to its moment of inertia about the line $4y=3x+4c$. Value of $c$ is ($\tan 37^{\circ}=0.75$)

<div class="pb927-opts" markdown="1">

(a) $\pm 2\,\mathrm{cm}$

(b) $\pm 4\,\mathrm{cm}$

(c) $\pm 5\,\mathrm{cm}$

(d) $\pm 8\,\mathrm{cm}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-shapes" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · disc</a>, <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-10/' | relative_url }}#pb-ill5" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.4 · Illustration 5</a> (disc about a diameter), <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · parallel axis</a>.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $\pm 5\,\mathrm{cm}$

$I_{z}=\dfrac{1}{2}MR^{2}$. About the given line (distance $d=\lvert 4c\rvert/5$ from the origin): $I=\dfrac{1}{4}MR^{2}+Md^{2}$. Setting equal gives $d=R/2=4\,\mathrm{cm}$, so $\lvert c\rvert=5\,\mathrm{cm}$.

</details>

**8.** Moment of inertia of a triangle plane of mass $M$ shown in the figure, about vertical axis $AB$ is:

![Isosceles right triangle of legs l to the left of vertical axis AB through the right-hand vertex; 45 degrees at that vertex.](/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p9-27-q8.svg){: .pb927-fig}

<div class="pb927-opts" markdown="1">

(a) $\dfrac{Ml^{2}}{2}$

(b) $\dfrac{Ml^{2}}{3}$

(c) $\dfrac{Ml^{2}}{6}$

(d) $\dfrac{Ml^{2}}{4}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-continuous" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · continuous body</a>, I = ∫ r² dm.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $\dfrac{Ml^{2}}{2}$

With $AB$ as the axis in the plane of the lamina through the right-hand vertex, $I=\int x^{2}\,dm$. For the right isosceles triangle of leg $l$ this integrates to $\dfrac{Ml^{2}}{2}$.

</details>

**9.** Moment of inertia of a uniform quarter disc of radius $R$ and mass $M$ about an axis through its centre of mass and perpendicular to its plane is:

<div class="pb927-opts" markdown="1">

(a) $\dfrac{MR^{2}}{2}-M\left(\dfrac{4R}{3\pi}\right)^{2}$

(b) $\dfrac{MR^{2}}{2}-M\left(\sqrt{2}\,\dfrac{4R}{3\pi}\right)^{2}$

(c) $\dfrac{MR^{2}}{2}+M\left(\dfrac{4R}{3\pi}\right)^{2}$

(d) $\dfrac{MR^{2}}{2}+M\left(\sqrt{2}\,\dfrac{4R}{3\pi}\right)^{2}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-8/' | relative_url }}#pb-shapes" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.2 · disc</a> and <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-9/' | relative_url }}#pb-parallel" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.3 · parallel axis</a>.</p>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (b)** $\dfrac{MR^{2}}{2}-M\left(\sqrt{2}\,\dfrac{4R}{3\pi}\right)^{2}$

About the disc centre (corner of the quarter) $I=\dfrac{1}{2}MR^{2}$. The CM lies at distance $\sqrt{2}\cdot\dfrac{4R}{3\pi}$ from that centre, so shift with the parallel-axis theorem (subtract $Md^{2}$).

</details>

**10.** The moment of inertia of an elliptical disc of uniform mass distribution of mass '$m$', semi major axis '$r$', semi minor axis '$d$' about its axis is:

<div class="pb927-opts" markdown="1">

(a) $=\dfrac{mr^{2}}{2}$

(b) $=\dfrac{md^{2}}{2}$

(c) $>\dfrac{mr^{2}}{2}$

(d) $<\dfrac{mr^{2}}{2}$

</div>

<details class="pb927-sol" markdown="1">
<summary>Solution</summary>

**Answer: (d)** $<\dfrac{mr^{2}}{2}$

For an elliptical lamina, $I_{z}=\dfrac{m}{4}(r^{2}+d^{2})$. Since $d<r$, this is strictly less than $\dfrac{mr^{2}}{2}$.

</details>

</div>
</div>

<footer class="pb927-foot">
  <div class="pb927-foot-rule"><span class="pb927-brand">Rotational Dynamics</span></div>
  <span class="pb927-num">9.27</span>
</footer>

</div>

<style>
  .pb927 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb927-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb927-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb927-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb927-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb927-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb927-col { min-width: 0; overflow: hidden; }
  .pb927-col::after { content: ""; display: table; clear: both; }
  .pb927-bar { position: relative; border-top: 2px solid #222; margin: 0.15rem 0 0.65rem; min-height: 0.9rem; }
  .pb927-bar::before, .pb927-bar::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb927-bar::before { left: 0; }
  .pb927-bar::after { right: 0; }
  .pb927-bar-label { position: absolute; left: 50%; top: -0.7rem; transform: translateX(-50%); background: #333; color: #fff; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.04em; padding: 0.08rem 0.55rem; white-space: nowrap; font-style: italic; }
  .pb927-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0 0 0.35rem; letter-spacing: 0.01em; }
  .pb927-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb927-opts p { margin: 0; }
  .pb927 img.pb927-fig, .pb927 .pb927-fig { float: right; clear: right; width: 42%; max-width: 160px; height: auto; margin: 0 0 0.2rem 0.35rem; }
  .pb927 img.pb927-fig-mid { display: block; width: min(100%, 260px); height: auto; margin: 0.2rem auto; }
  .pb927-sol { margin: 0 0 0.55rem; font-size: 0.88rem; }
  .pb927-sol summary { cursor: pointer; font-weight: 600; }
  .pb927-foot { margin-top: 1rem; text-align: center; }
  .pb927-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb927-foot-rule::before, .pb927-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb927-foot .pb927-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb927-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb927 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb927 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  @media (max-width: 720px) {
    .pb927-cols { grid-template-columns: 1fr; }
  }
</style>

{% include pcm_phyph3_typed_foot.html %}
