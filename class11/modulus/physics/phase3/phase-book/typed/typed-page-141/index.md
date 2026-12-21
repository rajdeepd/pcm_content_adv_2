---
layout: default
title: "Typed 11.19"
book_page: "11.19"
scan: 141
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-1, questions 23–35 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=141 book_page="11.19" chapter="Fluid Mechanics · Exercise-1" %}

<div class="pcm-phyph3-sheet ex141">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**23.** A body floats in a liquid contained in a beaker. The whole system is shown in figure falling under gravity. The upthrust on the body due to liquid is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q23.svg" alt="Body floating in a beaker of liquid; the entire system is in free fall.">

<div class="ex-options ex-options-long" markdown="1">

(a) zero

(b) equal to weight of liquid displaced

(c) equal to weight of the body in air

(d) equal to the weight of the immersed body.

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 23</summary>
<div class="notebook-explain-body" markdown="1">

The beaker, liquid and body are all in free fall with downward acceleration $g$. In their common frame, effective gravity is

$$g_{\mathrm{eff}}=g-g=0.$$

The hydrostatic pressure gradient vanishes. Uniform pressure cannot produce a net upthrust on the body, so

$$F_b=\rho V_{\mathrm{displaced}}g_{\mathrm{eff}}=\boxed{0}.$$

**Answer: (a).** The usual expression $\rho Vg$ assumes liquid at rest in a nonaccelerating container; here the appropriate acceleration is effective gravity. Transient effects and surface tension are neglected.

</div>
</details>

**24.** A boat having a length of 3 metre and breadth 2 metre is floating on a lake. The boat sinks by one cm when a man gets on it. The mass of the man is

<div class="ex-options" markdown="1">

(a) 60 kg

(b) 62 kg

(c) 72 kg

(d) 128 kg

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 24</summary>
<div class="notebook-explain-body" markdown="1">

The man's weight equals the extra buoyancy after he boards. The boat's waterline area is taken as $A=3\times2=6\,\mathrm{m^2}$, and the extra immersion is $\Delta h=0.01\,\mathrm m$.

$$mg=\rho_wgA\Delta h.$$

Cancel $g$ and use $\rho_w=1000\,\mathrm{kg\,m^{-3}}$:

$$m=1000(6)(0.01)=\boxed{60\,\mathrm{kg}}.$$

**Answer: (a).** The extra displaced water volume is $0.06\,\mathrm{m^3}$.

</div>
</details>

**25.** A wooden cube first floats inside water when a 200 g mass is placed on it. When the mass is removed the cube is 2 cm above water level. The side of cube is:

<div class="ex-options" markdown="1">

(a) 5 cm

(b) 10 cm

(c) 15 cm

(d) 20 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 25</summary>
<div class="notebook-explain-body" markdown="1">

Interpret “floats inside water” as the cube being just fully submerged with the 200 g load. Assume the load itself is above the water and does not displace water.

Let the cube's side be $s$ cm and mass be $M$ g. With the load, floating equilibrium gives $M+200=\rho_ws^3$. Without it, the submerged height is $s-2$, so $M=\rho_ws^2(s-2)$. Subtracting,

$$200=\rho_w\left[s^3-s^2(s-2)\right]=2\rho_ws^2.$$

With $\rho_w=1\,\mathrm{g\,cm^{-3}}$,

$$s^2=100\,\mathrm{cm^2},\qquad \boxed{s=10\,\mathrm{cm}}.$$

**Answer: (b).** Removing 200 g reduces the displaced water volume by $200\,\mathrm{cm^3}$, which equals base area times the 2 cm rise.

</div>
</details>

**26.** A rectangular block is $5\,\mathrm{cm}\times5\,\mathrm{cm}\times10\,\mathrm{cm}$. The block is floating in water with 5 cm side vertical. If it floats with 10 cm side vertical, what change will occur in the level of water:

<div class="ex-options ex-options-long" markdown="1">

(a) No change

(b) It will rise

(c) It will fall

(d) It may rise or fall depending on the density of block.

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 26</summary>
<div class="notebook-explain-body" markdown="1">

For a freely floating block, its weight equals the weight of displaced water:

$$mg=\rho_wgV_{\mathrm{displaced}},\qquad V_{\mathrm{displaced}}=\frac m{\rho_w}.$$

Turning the block changes its submerged depth and waterline area, but neither its mass nor the required displaced volume. Therefore the water level remains unchanged.

**Answer: (a), no change.** This compares the two floating states, with the block free of contact with the vessel.

</div>
</details>

**27.** A balloon filled with air is weighted, so that it barely floats in water as shown in figure. When it is pushed down slowly so that it gets submerged a short distance in water, then the balloon:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q27.svg" alt="Air-filled balloon just below the water surface, with a weight attached by a string.">

<div class="ex-options ex-options-long" markdown="1">

(a) Will come up again to its former position

(b) Will remain in the position it is left

(c) Will sink to the bottom

(d) Will emerge out of liquid

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 27</summary>
<div class="notebook-explain-body" markdown="1">

The attached weight makes the balloon–weight system approximately neutrally buoyant initially. When it is pushed deeper, the external water pressure increases:

$$p=p_{\mathrm{surface}}+\rho_wgh.$$

The flexible air-filled balloon contracts. For slow compression at approximately constant temperature, $pV\approx\text{constant}$, so higher $p$ means smaller $V$. The displaced volume and buoyant force decrease while the total weight remains fixed. Weight then exceeds buoyancy, and it continues to descend.

**Answer: (c), it will sink to the bottom**, under the intended idealised model. This is unstable buoyant equilibrium for a compressible balloon; the balloon is not treated as a rigid object.

</div>
</details>

**28.** A wooden ball of density $D$ is immersed in water of density $d$ to a depth $h$ below the surface of water. The height to which the ball will jump out of water upon release is:

<div class="ex-options" markdown="1">

(a) $\frac dD h$

(b) $\left[\frac dD-1\right]h$

(c) $h$

(d) zero

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 28</summary>
<div class="notebook-explain-body" markdown="1">

Use the ideal model implicit in the options: negligible water resistance, a rigid ball small compared with the depth $h$, and negligible partial-emergence distance. While fully submerged,

$$F_{\mathrm{net}}=(d-D)Vg,\qquad m=DV.$$

Starting from rest and rising through depth $h$, work–energy gives

$$\frac12mv^2=(d-D)Vgh.$$

After leaving the water, this kinetic energy becomes gravitational potential energy $mgH$:

$$DVgH=(d-D)Vgh.$$

Thus the height above the water surface is

$$\boxed{H=\left(\frac dD-1\right)h}.$$

**Answer: (b).** A finite-sized sphere loses buoyancy gradually during emergence; an exact correction would require its radius and a precise definition of the initial depth.

</div>
</details>

**29.** Find the tension in the string holding the block below the surface of a liquid $(\rho_{\mathrm{liquid}}>\rho_{\mathrm{block}})$. $T$ is the tension when the system is at rest.

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q29.svg" alt="Submerged block tied to the vessel bottom; vessel accelerates upwards with acceleration a.">

<div class="ex-options" markdown="1">

(a) $T\left(1-\frac ag\right)$

(b) $T\left(1+\frac ag\right)$

(c) $T\left(\frac ag-1\right)$

(d) $\frac agT$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 29</summary>
<div class="notebook-explain-body" markdown="1">

The upward arrow in the figure specifies acceleration $a$ of the vessel. Let $T'$ be the new string tension and $V$ the block's volume. At rest,

$$T=(\rho_l-\rho_b)Vg.$$

In the upward-accelerating vessel, effective gravity is $g+a$, giving buoyancy $\rho_lV(g+a)$. In the ground frame the block also accelerates upwards, so

$$\rho_lV(g+a)-\rho_bVg-T'=\rho_bVa.$$

Therefore

$$T'=(\rho_l-\rho_b)V(g+a)=\boxed{T\left(1+\frac ag\right)}.$$

**Answer: (b).** The string pulls downwards on the less-dense block.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**30.** A block of wood is floating in water in a closed vessel as shown in the figure. The vessel is connected to an air pump. When more air is pushed into the vessel, the block of wood floats with (neglect compressibility of water)

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q30.svg" alt="Wooden block floating in water in a closed vessel connected to an air pump.">

<div class="ex-options ex-options-long" markdown="1">

(a) larger part in the water

(b) smaller part in the water

(c) same part in the water

(d) at some instant it will sink

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 30</summary>
<div class="notebook-explain-body" markdown="1">

**Intended textbook approximation:** neglect air buoyancy and treat the wood and water as incompressible. Pumping air raises the surface pressure by a uniform amount $\Delta p$. This adds the same pressure offset throughout the water and on the exposed block, without changing the pressure-gradient contribution to buoyancy.

Floating equilibrium remains

$$\rho_wgV_{\mathrm{submerged}}=mg.$$

Since $m$ and $\rho_w$ are unchanged, the submerged volume is unchanged.

**Intended answer: (c), same part in the water.**

**Assumption note:** The printed instruction only explicitly neglects water compressibility. If increased air density and air buoyancy are included, then

$$mg=\rho_wgV_s+\rho_ag(V-V_s),$$

so $V_s=(m-\rho_aV)/(\rho_w-\rho_a)$ decreases as $\rho_a$ increases for a floating wooden block. That refined model predicts **(b)**. Option (c) uses the usual elementary approximation of negligible air buoyancy and negligible wood compression.

</div>
</details>

**31.** An empty balloon weighs $W_1$. If air equal in weight to $W$ is pumped into the balloon, the weight of the balloon becomes $W_2$. Suppose that the density of air inside and outside the balloon is the same. Then

<div class="ex-options" markdown="1">

(a) $W_2=W_1+W$

(b) $W_2=\sqrt{W_1W}$

(c) $W_2=W_1$

(d) $W_2=W_1-W$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 31</summary>
<div class="notebook-explain-body" markdown="1">

Here “weight” must mean the apparent weight measured in surrounding air. Let the added air mass be $m_a$, so its true weight is $W=m_ag$. Since its density equals the surrounding air density $\rho_a$, the added balloon volume is approximately

$$\Delta V=\frac{m_a}{\rho_a}.$$

The additional buoyancy is

$$\Delta F_b=\rho_ag\Delta V=m_ag=W.$$

This exactly offsets the extra weight of the contained air:

$$W_2=W_1+W-\Delta F_b=\boxed{W_1}.$$

**Answer: (c).** This assumes a flexible balloon whose volume increases by the added gas volume. Its true gravitational weight increases by $W$; its apparent weight stays the same under the stated equal-density idealisation.

</div>
</details>

**32.** A metal piece of mass 160 g lies in equilibrium inside a glass of water. The piece touches the glass at small number of points. If the density of the metal is $8000\,\mathrm{kg/m^3}$, then the normal force exerted by the bottom of the glass on the metal piece is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q32.svg" alt="Submerged metal piece supported at isolated points on the glass bottom; water reaches underneath.">

<div class="ex-options" markdown="1">

(a) 2 N

(b) 8 N

(c) 0.16 N

(d) 1.4 N

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 32</summary>
<div class="notebook-explain-body" markdown="1">

The piece touches the glass only at a few points, allowing water to act underneath it. Its volume is

$$V=\frac m{\rho_m}=\frac{0.160}{8000}=2\times10^{-5}\,\mathrm{m^3}.$$

Taking $g=10\,\mathrm{m\,s^{-2}}$, its weight is $mg=1.6\,\mathrm N$ and buoyancy is

$$F_b=1000(10)(2\times10^{-5})=0.2\,\mathrm N.$$

Vertical equilibrium gives $N+F_b=mg$, hence

$$\boxed{N=1.6-0.2=1.4\,\mathrm N}.$$

**Answer: (d).** A watertight seal against the bottom would change the pressure forces, but point contact is specified to avoid that situation.

</div>
</details>

**33.** Two bodies are in equilibrium when suspended in water from the arms of a balance. The mass of one body is 36 g and its density is 9 g/cc. If the mass of the other is 48 g, its density in g/cc is:

<div class="ex-options" markdown="1">

(a) $4/3$

(b) $3/2$

(c) 3

(d) 5

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 33</summary>
<div class="notebook-explain-body" markdown="1">

Assume equal balance arms and both bodies fully submerged. Equal apparent weights imply

$$m_1\left(1-\frac{\rho_w}{\rho_1}\right)=m_2\left(1-\frac{\rho_w}{\rho_2}\right).$$

Using grams and $\mathrm{g\,cm^{-3}}$, with $\rho_w=1$,

$$36\left(1-\frac19\right)=48\left(1-\frac1{\rho_2}\right).$$

Thus $32=48-48/\rho_2$, so $48/\rho_2=16$ and

$$\boxed{\rho_2=3\,\mathrm{g\,cm^{-3}}}.$$

**Answer: (c).** Their apparent weights are both $32\,\mathrm{gf}$.

</div>
</details>

**34.** A block is partially immersed in a liquid and the vessel is accelerating upwards with an acceleration “$a$”. The block is observed by two observers $O_1$ and $O_2$, one at rest and the other accelerating with an acceleration “$a$” upward as shown in the figure. The total buoyant force on the block is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-19-q34.svg" alt="Partially submerged block in an upward-accelerating vessel; observer O2 accelerates upwards and O1 is at rest.">

<div class="ex-options ex-options-long" markdown="1">

(a) same for $O_1$ and $O_2$

(b) greater for $O_1$ than $O_2$

(c) greater for $O_2$ than $O_1$

(d) data is not sufficient

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 34</summary>
<div class="notebook-explain-body" markdown="1">

Buoyancy is the actual resultant of pressure forces exerted by the liquid. Both observers describe the same liquid pressure field and the same submerged volume $V_s$.

Since the liquid accelerates upwards with acceleration $a$, its pressure gradient has magnitude $\rho(g+a)$, giving

$$F_b=\rho V_s(g+a).$$

The inertial observer $O_1$ uses the block's upward acceleration in Newton's law. The accelerating observer $O_2$ adds a downward pseudo-force. These different equations do not change the actual pressure force.

**Answer: (a), same for $O_1$ and $O_2$.** Do not use $\rho V_sg$ for one observer and $\rho V_s(g+a)$ for the other; the physical pressure field is common to both.

</div>
</details>

**35.** The total weight of a piece of wood is 6 kg. In the floating state in water its $1/3$ part remains inside the water. On this floating solid, what maximum weight is to be put such that the whole of the piece of wood is to be drowned in the water:

<div class="ex-options" markdown="1">

(a) 12 kg

(b) 10 kg

(c) 14 kg

(d) 15 kg

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 35</summary>
<div class="notebook-explain-body" markdown="1">

Let the wood's total volume be $V$. Initially one third is submerged, so its weight equals buoyancy:

$$W_{\mathrm{wood}}=\rho_wg\frac V3.$$

When it is just fully submerged, the maximum buoyancy is $\rho_wgV=3W_{\mathrm{wood}}$. Therefore the additional load it can support is

$$W_{\mathrm{load}}=3W_{\mathrm{wood}}-W_{\mathrm{wood}}=2W_{\mathrm{wood}}.$$

The wood's stated 6 kg corresponds to a 6 kg mass (or 6 kgf weight). Hence

$$\boxed{m_{\mathrm{load}}=12\,\mathrm{kg}}.$$

**Answer: (a).** This is the threshold of complete submergence, assuming the added load does not itself displace water. The source uses kg for “weight”; the corresponding load force is $120\,\mathrm N$ if $g=10\,\mathrm{m\,s^{-2}}$.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.19</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex141 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex141 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex141 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex141 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex141 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex141 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex141 p,.pcm-phyph3-sheet.ex141 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex141 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex141 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex141 .ex-options p { margin:.12em 0!important; }
.ex141 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex141 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex141 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex141 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex141 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex141 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex141 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex141 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex141 mjx-container { font-size:100%!important; }
.ex141 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex141 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex141 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex141 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex141 { font-size:3.7cqw; }
 .ex141 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex141 p,.pcm-phyph3-sheet.ex141 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex141 h2 { font-size:4.2cqw!important; }
 .ex141 .notebook-explain { font-size:3.7cqw; }
 .ex141 .ex-title { font-size:6cqw; }
 .ex141 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex141 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex141 .ex-title { text-align:right; }
</style>

{% include pcm_phyph3_typed_foot.html %}
