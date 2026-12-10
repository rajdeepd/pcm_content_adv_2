---
layout: default
title: "Typed 9.29"
book_page: "9.29"
scan: 35
parent: Typed pages
grand_parent: Phase Book
description: "Exercise-2 Equilibrium of Rigid Bodies, Toppling Q21–Q27 — Rotational Dynamics 9.29"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=35 book_page="9.29" chapter="Rotational Dynamics · Exercise-2" %}

{% assign img = '/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/' %}

<div class="pcm-phyph3-sheet pb929">

<header class="pb929-head">
  <span class="pb929-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb929-logo">MODULUS</span>
    <span class="pb929-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb929-cols">
<div class="pb929-col" markdown="1">

<p class="pb929-sec">Equilibrium of Rigid Bodies, Toppling</p>

**21.** An equilateral uniform prism of mass $m$ rests on a rough horizontal surface with coefficient of friction $\mu$. A horizontal force $F$ is applied on the prism as shown in the figure. If the coefficient of friction is sufficiently high so that the prism does not slide before toppling, then the minimum force required to topple the prism is:

![Equilateral triangular prism of side a on rough ground; horizontal force F at the top vertex.]({{ img }}p9-29-q21.png){: .pb929-fig-mid style="width:150px"}

<div class="pb929-opts" markdown="1">

(a) $\dfrac{mg}{\sqrt{3}}$

(b) $\dfrac{mg}{4}$

(c) $\dfrac{2mg}{\sqrt{3}}$

(d) $\dfrac{3mg}{4}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-12/' | relative_url }}#pb-ill10" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.6 · Illustration 10</a> is the minimum force that topples a block about an edge.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $\dfrac{mg}{\sqrt{3}}$

![Torques about pivot B: F at height √3a/2, mg at horizontal distance a/2.]({{ img }}p9-29-q21-sol.svg){: .pb929-sol-fig}

At the point of toppling the prism pivots about its far bottom corner, and the normal force and friction both act there. Take torques about that corner. $F$ acts at the apex, height $h=\dfrac{\sqrt{3}}{2}a$. The weight acts through the centroid, horizontal distance $\dfrac{a}{2}$ from the corner.

$$F\cdot\dfrac{\sqrt{3}}{2}a = mg\cdot\dfrac{a}{2}\quad\Rightarrow\quad F=\dfrac{mg}{\sqrt{3}}.$$

</details>

**22.** A uniform ladder of length $5\ \mathrm{m}$ is placed against the wall in vertical plane as shown in the figure. If coefficient of friction $\mu$ is the same for both the wall and the floor then minimum value of $\mu$ for it not to slip is

![Ladder 5 m long against a vertical wall; top 4 m up, foot 3 m out.]({{ img }}p9-29-q22.png){: .pb929-fig-mid style="width:190px"}

<div class="pb929-opts" markdown="1">

(a) $\mu=1/2$

(b) $\mu=1/4$

(c) $\mu=1/3$

(d) $\mu=1/5$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-12/' | relative_url }}#pb-eq" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.6 · equilibrium</a>: the external forces sum to zero and the external torques sum to zero. <a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-13/' | relative_url }}#pb-q16" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.7 · Q16</a> is a 5 m rod against a smooth wall.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $\mu=\dfrac{1}{3}$

![Ladder free-body diagram: N1 and μN1 at the foot A, N2 and μN2 at the wall B, W at the middle.]({{ img }}p9-29-q22-sol.svg){: .pb929-sol-fig}

At limiting equilibrium: floor normal $N_1$ with friction $\mu N_1$ toward the wall; wall normal $N_2$ with friction $\mu N_2$ upward.

$$N_2=\mu N_1,\qquad N_1+\mu N_2=W\ \Rightarrow\ N_1=\dfrac{W}{1+\mu^2}$$

Torques about the foot (weight at $1.5\ \mathrm{m}$ horizontally; top at $4\ \mathrm{m}$ high, $3\ \mathrm{m}$ out):

$$W(1.5)=N_2(4)+\mu N_2(3)\ \Rightarrow\ \dfrac{\mu(4+3\mu)}{1+\mu^2}=1.5$$

$$3\mu^2+8\mu-3=0\ \Rightarrow\ (3\mu-1)(\mu+3)=0\ \Rightarrow\ \mu=\dfrac{1}{3}.$$

</details>

**23.** A uniform rod of length $l$ is placed symmetrically on two walls as shown in figure. The rod is in equilibrium. If $N_1$ and $N_2$ are the normal forces exerted by the walls on the rod then

![Inclined rod resting on two walls of different heights, l/4 overhanging each support; normals N1, N2 perpendicular to the rod.]({{ img }}p9-29-q23.png){: .pb929-fig-mid style="width:240px"}

<div class="pb929-opts pb929-opts-stack" markdown="1">

(a) $N_1\gt N_2$

(b) $N_1\lt N_2$

(c) $N_1=N_2$

(d) $N_1$ and $N_2$ would be in the vertical directions.

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-12/' | relative_url }}#pb-eq" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.6 · equilibrium</a>: the external torques about any point sum to zero.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (c)** $N_1=N_2$

![Rod on two walls: N1 and N2 perpendicular to the rod, each l/4 from the centre G; W at G.]({{ img }}p9-29-q23-sol.svg){: .pb929-sol-fig}

Each support is $\dfrac{l}{4}$ from an end, so both are $\dfrac{l}{4}$ from the centre. Take torques about the centre of mass. The weight acts there. Friction at each edge acts along the rod, through the CM. Only $N_1$ and $N_2$ give torque. Both are perpendicular to the rod with equal arms $\dfrac{l}{4}$:

$$N_1\cdot\dfrac{l}{4}=N_2\cdot\dfrac{l}{4}\ \Rightarrow\ N_1=N_2.$$

They are perpendicular to the rod, not vertical, so (d) is wrong.

</details>

**24.** A block with a square base measuring $a\times a$ and height $h$, is placed on an inclined plane. The coefficient of friction is $\mu$. The angle of inclination $(\theta)$ of the plane is gradually increased. The block will:

</div>
<div class="pb929-col" markdown="1">

![Block of base a and height h on an incline of angle θ, coefficient μ.]({{ img }}p9-29-q24.png){: .pb929-fig-mid style="width:170px"}

<div class="pb929-opts pb929-opts-stack" markdown="1">

(a) topple before sliding if $\mu\gt\dfrac{a}{h}$

(b) topple before sliding if $\mu\lt\dfrac{a}{h}$

(c) slide before toppling if $\mu\gt\dfrac{a}{h}$

(d) slide before toppling if $\mu\lt\dfrac{a}{h}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-13/' | relative_url }}#pb-ill11" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.7 · Illustration 11</a> compares sliding before toppling with toppling before sliding, for a cylinder on a rough incline.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a), (d)**

![Block on incline: vertical through G meets the incline just uphill of the lower edge (pivot).]({{ img }}p9-29-q24-sol.svg){: .pb929-sol-fig}

- **Sliding** starts when $\tan\theta=\mu$.
- **Toppling** starts when the vertical through the CM passes the lower edge: $\tan\theta=\dfrac{a/2}{h/2}=\dfrac{a}{h}$.

Whichever threshold is smaller is reached first. If $\mu\gt\dfrac{a}{h}$ the block topples first (a). If $\mu\lt\dfrac{a}{h}$ it slides first (d).

</details>

**25.** A homogenous block having its cross-section to be a parallelogram of sides '$a$' and '$b$' (as shown) is lying at rest and is in equilibrium on a smooth horizontal surface. Then for acute angle $\theta$

![Parallelogram block: base b on the ground, slant side a at acute angle θ.]({{ img }}p9-29-q25.png){: .pb929-fig-mid style="width:140px"}

<div class="pb929-opts" markdown="1">

(a) $\cos\theta\le\dfrac{b}{a}$

(b) $\cos\theta\ge\dfrac{b}{a}$

(c) $\cos\theta\lt\dfrac{b}{a}$

(d) $\cos\theta\gt\dfrac{b}{a}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-12/' | relative_url }}#pb-ill10" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.6 · Illustration 10</a> topples about an edge when the vertical through the centre reaches that edge.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $\cos\theta\le\dfrac{b}{a}$

![Parallelogram block: centre G at (b + a cosθ)/2 from the left corner must lie over the base b.]({{ img }}p9-29-q25-sol.svg){: .pb929-sol-fig}

The block stands only if the vertical through its centre falls on the base. Measured from the lower-left corner, the top edge is shifted by $a\cos\theta$, so the centre is at $x=\dfrac{b+a\cos\theta}{2}$. Require $x\le b$:

$$\dfrac{b+a\cos\theta}{2}\le b\ \Rightarrow\ \cos\theta\le\dfrac{b}{a}.$$

Equality is the borderline (CM just over the edge), still in equilibrium.

</details>

**26.** In figure the uniform gate weighs $300\ \mathrm{N}$ and is $3\ \mathrm{m}$ wide and $2\ \mathrm{m}$ high. It is supported by a hinge at the bottom left corner and a horizontal cable at the top left corner, as shown. The tension in the cable and the force that the hinge exerts on the gate (magnitude and direction):

![Gate 3 m wide, 2 m high; hinge at bottom-left, horizontal cable at top-left.]({{ img }}p9-29-q26.png){: .pb929-fig-mid style="width:140px"}

<div class="pb929-opts pb929-opts-stack" markdown="1">

(a) $T=225\ \mathrm{N},\ F_X=225\ \mathrm{N},\ F_Y=300\ \mathrm{N}$

(b) $T=300\ \mathrm{N},\ F_X=225\ \mathrm{N},\ F_Y=300\ \mathrm{N}$

(c) $T=225\ \mathrm{N},\ F_X=300\ \mathrm{N},\ F_Y=250\ \mathrm{N}$

(d) $T=300\ \mathrm{N},\ F_X=300\ \mathrm{N},\ F_Y=250\ \mathrm{N}$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-12/' | relative_url }}#pb-ill8" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.6 · Illustration 8</a> is a hinged rod held by a cable: tension and the pivot reaction.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)**

![Gate free-body diagram: T at the top-left corner, 300 N at the centre, hinge components FX and FY.]({{ img }}p9-29-q26-sol.svg){: .pb929-sol-fig}

Torques about the hinge. The weight acts at the centre, $1.5\ \mathrm{m}$ out. The cable is horizontal, $2\ \mathrm{m}$ above the hinge:

$$T(2)=300(1.5)\ \Rightarrow\ T=225\ \mathrm{N}.$$

Force balance: $F_X=T=225\ \mathrm{N}$ (opposite to the cable), $F_Y=300\ \mathrm{N}$ (upward).

</details>

**27.** A spool of mass $M$ and radius $2R$ lies on an inclined plane as shown in fig. A light thread is wound around the connecting tube of the spool and its free end carries a weight of mass $m$. The value of $m$ so that system is in equilibrium is

![Spool of outer radius 2R and tube radius R on an incline α; thread from the tube over a pulley to hanging mass m.]({{ img }}p9-29-q27.png){: .pb929-fig-mid style="width:200px"}

<div class="pb929-opts" markdown="1">

(a) $2M\sin\alpha$

(b) $2M\tan\alpha$

(c) $M\sin\alpha$

(d) $M\cos\alpha$

</div>



<p class="q-fn" style="margin:0.15rem 0 0.55rem;font-size:0.82em;line-height:1.35;font-weight:400;color:#57534e"><a href="{{ '/class11/modulus/physics/phase3/phase-book/typed/typed-page-11/' | relative_url }}#pb-torque" style="font-weight:400;color:#2f6f54;text-decoration:none">book 9.5 · torque</a>, the moment of a force about its line of action.</p>

<details class="pb929-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** $2M\sin\alpha$

[![Spool free-body diagram: Mg at C with moment arm 2R sin α about contact point P; T parallel to the incline with moment arm R.]({{ img }}p9-29-q27-sol.jpg){: .pb929-sol-fig .pb929-sol-fig-wide}]({{ img }}p9-29-q27-sol.jpg)

The hanging mass is at rest, so $T=mg$. Take torques about the contact point $P$, where the normal force and friction act and give no torque.

- **Weight** $Mg$ acts at the centre $C$, $2R$ above $P$ along the normal. Its line is $2R\sin\alpha$ from $P$.
- **Tension** $T$ runs parallel to the incline from the lower side of the tube. Its line is $2R-R=R$ from $P$.

$$T\,R=Mg\,(2R\sin\alpha)\ \Rightarrow\ mg\,R=2MgR\sin\alpha\ \Rightarrow\ m=2M\sin\alpha.$$

</details>

</div>
</div>

<footer class="pb929-foot">
  <div class="pb929-foot-rule"><span class="pb929-brand">Rotational Dynamics</span></div>
  <span class="pb929-num">9.29</span>
</footer>

</div>

<style>
  .pb929 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb929-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb929-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb929-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb929-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb929-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 0.35rem 1.1rem; align-items: start; }
  .pb929-col { min-width: 0; overflow: hidden; }
  .pb929-col::after { content: ""; display: table; clear: both; }
  .pb929-sec { font-weight: 800; font-style: italic; font-size: 0.98rem; margin: 0 0 0.35rem; letter-spacing: 0.01em; }
  .pb929-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 0.05rem 0.4rem; margin: 0 0 0.45rem; }
  .pb929-opts.pb929-opts-stack { grid-template-columns: 1fr; }
  .pb929-opts p { margin: 0; }
  .pb929 img.pb929-fig, .pb929 img.pb929-fig-mid { display: block; max-width: 100%; height: auto; margin: 0.3rem auto 0.4rem; }
  .pb929 img.pb929-sol-fig { display: block; width: 100%; max-width: 380px; height: auto; margin: 0.3rem auto 0.4rem; border: 1px solid #e2e8f0; border-radius: 4px; }
  .pb929 img.pb929-sol-fig-wide { max-width: 100%; }
  .pb929-sol { margin: 0 0 0.55rem; font-size: 0.88rem; clear: both; }
  .pb929-sol summary { cursor: pointer; font-weight: 600; }
  .pb929-foot { margin-top: 1rem; text-align: center; }
  .pb929-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb929-foot-rule::before, .pb929-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb929-foot .pb929-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb929-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb929 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb929 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
  @media (max-width: 720px) {
    .pb929-cols { grid-template-columns: 1fr; }
  }
</style>

{% include pcm_phyph3_typed_foot.html %}
