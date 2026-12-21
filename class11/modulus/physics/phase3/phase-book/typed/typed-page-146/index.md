---
layout: default
title: "Typed 11.24"
book_page: "11.24"
scan: 146
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-2, questions 12–23 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=146 book_page="11.24" chapter="Fluid Mechanics · Exercise-2" %}

<div class="pcm-phyph3-sheet ex146">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**12.** A crown made of gold and copper weighs 210 g in air and 198 g in water. The weight of gold in crown is: [Given: Density of gold $=19.3\,\mathrm{g/cm^3}$ and density of copper $=8.5\,\mathrm{g/cm^3}$]

<div class="ex-options" markdown="1">

(a) 93 g

(b) 100 g

(c) 150 g

(d) 193 g

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 12</summary>
<div class="notebook-explain-body" markdown="1">

The loss of apparent weight is $210-198=12\,\mathrm{gf}$. Thus the crown displaces $12\,\mathrm{cm^3}$ of water. Let the gold mass be $x$ g, so copper mass is $(210-x)$ g. Assuming additive volumes,

$$\frac{x}{19.3}+\frac{210-x}{8.5}=12.$$

Multiply through and solve:

$$8.5x+19.3(210-x)=12(19.3)(8.5),$$

$$4053-10.8x=1968.6\quad\Rightarrow\quad\boxed{x=193\,\mathrm g}.$$

**Answer: (d).** The remaining copper mass is 17 g; the volumes are $193/19.3=10$ and $17/8.5=2\,\mathrm{cm^3}$, confirming the total 12. The source's gram readings are interpreted as mass-equivalent balance readings; air buoyancy is neglected.

</div>
</details>

**13.** A piece of ice with a stone frozen in it on water is kept in a beaker. The level of water when ice completely melts:

<div class="ex-options" markdown="1">

(a) Increase

(b) Decrease

(c) Remain the same

(d) None of these

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 13</summary>
<div class="notebook-explain-body" markdown="1">

Assume the ice–stone combination initially floats and the stone is denser than water. Let the masses be $m_i$ and $m_s$, with stone density $\rho_s>\rho_w$.

Initially the floating combination displaces

$$V_{\mathrm{initial}}=\frac{m_i+m_s}{\rho_w}.$$

After melting, the ice contributes $m_i/\rho_w$ of liquid water, while the sunk stone displaces its own volume $m_s/\rho_s$. Therefore

$$V_{\mathrm{final}}-V_{\mathrm{initial}}=m_s\left(\frac1{\rho_s}-\frac1{\rho_w}\right)<0.$$

**Answer: (b), the water level decreases.** Melting pure floating ice alone would leave the level unchanged; the dense stone causes the decrease.

</div>
</details>

**14.** A boat carrying a number of large stones is floating in a water tank. What will happen to the water level if the stones are unloaded into the water:

<div class="ex-options ex-options-long" markdown="1">

(a) Rise

(b) Fall

(c) Remain unchanged

(d) Rise till half the number of stones are unloaded and then begin to fall

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 14</summary>
<div class="notebook-explain-body" markdown="1">

Let the total stone mass be $m$ and density be $\rho_s>\rho_w$. While carried in the boat, the stones cause additional displaced water volume $m/\rho_w$ because the boat must support their weight.

Once unloaded, the stones sink and displace only their own volume $m/\rho_s$. Since

$$\frac m{\rho_s}<\frac m{\rho_w},$$

the total displaced volume decreases.

**Answer: (b), the water level falls.** This assumes no water spills and the stones sink rather than float.

</div>
</details>

**15.** Figure shows a weighing-bridge, with a beaker $P$ with water on one pan and a balancing weight $R$ on the other. A solid ball $Q$ is hanging with a thread outside water. It has volume $40\,\mathrm{cm^3}$ and weighs 80 g. If this solid is lowered to sink fully in water, but not touching the beaker anywhere, the balancing weight $R\prime$ will be

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-24-q15.svg" alt="Balance with beaker P on left pan, externally suspended ball Q above its water, balancing mass R on right.">

<div class="ex-options" markdown="1">

(a) same as $R$

(b) 40 g less than $R$

(c) 40 g more than $R$

(d) 80 g more than $R$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 15</summary>
<div class="notebook-explain-body" markdown="1">

The ball remains suspended from an external support and does not touch the beaker. When fully submerged, it experiences buoyancy equal to the weight of $40\,\mathrm{cm^3}$ of water:

$$F_b=\rho_wVg=40\,\mathrm{gf}.$$

By Newton's third law, the ball pushes the water down with an equal force. The beaker pan therefore gains an effective load of $40\,\mathrm{gf}$, requiring an additional 40 g balancing mass:

$$\boxed{R'=R+40\,\mathrm g}.$$

**Answer: (c).** The ball's full 80 g weight is not transferred to the pan; the external thread still supports its apparent weight. No overflow is assumed.

</div>
</details>

**16.** A uniform rod $OB$ of length 1 m, cross-sectional area $0.012\,\mathrm{m^2}$ and relative density 2.0 is free to rotate about $O$ in a vertical plane. The rod is held with a horizontal string $AB$ which can withstand a maximum tension of 45 N. The rod and string system is kept in water as shown in the figure. The maximum value of angle $\alpha$ which the rod can make with vertical without breaking the string is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-24-q16.svg" alt="Fully submerged rod OB hinged at bottom left O, horizontal string AB to left wall; alpha measured from vertical.">

<div class="ex-options" markdown="1">

(a) $45^\circ$

(b) $37^\circ$

(c) $53^\circ$

(d) $60^\circ$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 16</summary>
<div class="notebook-explain-body" markdown="1">

The rod is fully submerged, so its weight and buoyancy both act at its midpoint. With $L=1\,\mathrm m$, cross-sectional area $S=0.012\,\mathrm{m^2}$ and rod density $2000\,\mathrm{kg/m^3}$, the effective downward force is

$$W-F_b=(2000-1000)SLg=120\,\mathrm N$$

using $g=10\,\mathrm{m\,s^{-2}}$. If the rod makes angle $\alpha$ with the vertical, the horizontal string at its upper end has moment arm $L\cos\alpha$. The effective weight has moment arm $(L/2)\sin\alpha$.

Taking moments about hinge $O$,

$$TL\cos\alpha=120\frac L2\sin\alpha,$$

$$T=60\tan\alpha.$$

At the breaking threshold $T=45\,\mathrm N$,

$$\tan\alpha_{\max}=\frac{45}{60}=\frac34,
\qquad\boxed{\alpha_{\max}\approx37^\circ}.$$

**Answer: (b).** The angle is measured from the vertical, as drawn.

</div>
</details>

**17.** A block of iron is kept at the bottom of a bucket full of water at $2^\circ\mathrm C$. The water exerts buoyant force on the block. If the temperature of water is increased by $1^\circ\mathrm C$ the temperature of iron block also increases by $1^\circ\mathrm C$. The buoyant force on the block by water

<div class="ex-options ex-options-long" markdown="1">

(a) will increase

(b) will decrease

(c) will not change

(d) may decrease or increase depending on the values of their coefficient of expansion

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 17</summary>
<div class="notebook-explain-body" markdown="1">

For a fully submerged block with water acting around it, buoyancy is

$$F_b=\rho_w(T)V_{\mathrm{iron}}(T)g.$$

On warming from $2^\circ\mathrm C$ to $3^\circ\mathrm C$, water contracts towards its maximum-density state near $4^\circ\mathrm C$, so $\rho_w$ increases. Iron expands on warming, so its volume also increases. Both factors increase their product.

**Answer: (a), the buoyant force increases.** The question explicitly states that water exerts buoyancy; it therefore excludes a watertight seal preventing water from reaching underneath the block.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**18.** A 10 cm side cube weighing 5 N is immersed in a liquid of relative density 0.8 contained in a rectangular tank of cross-section area $15\,\mathrm{cm}\times15\,\mathrm{cm}$. If the tank contained liquid to a height of 8 cm before the immersion, the level of the liquid surface is:

<div class="ex-options" markdown="1">

(a) $100/9\,\mathrm{cm}$

(b) $97/9\,\mathrm{cm}$

(c) 10 cm

(d) 11 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 18</summary>
<div class="notebook-explain-body" markdown="1">

A fully submerged cube could displace $1000\,\mathrm{cm^3}=10^{-3}\,\mathrm{m^3}$. The corresponding buoyancy would be $800(10)(10^{-3})=8\,\mathrm N$, greater than its 5 N weight, so the freely released cube floats partially immersed.

The displaced liquid volume required is

$$V_s=\frac{W}{\rho_lg}=\frac5{800(10)}=6.25\times10^{-4}\,\mathrm{m^3}=625\,\mathrm{cm^3}.$$

The tank area is $15\times15=225\,\mathrm{cm^2}$, so the level rise is

$$\Delta h=\frac{625}{225}=\frac{25}{9}\,\mathrm{cm}.$$

Hence the final level above the bottom is

$$h_f=8+\frac{25}{9}=\boxed{\frac{97}{9}\,\mathrm{cm}}.$$

**Answer: (b).** Its submerged depth is $625/100=6.25$ cm, less than the final liquid depth, so floating without bottom contact is possible.

</div>
</details>

**19.** A cubical block of copper of side 10 cm is floating in a vessel containing mercury. Water is poured into the vessel so that the copper block just gets submerged. The height of water column is $(\rho_{\mathrm{Hg}}=13.6\,\mathrm{g/cc},\ \rho_{\mathrm{Cu}}=7.3\,\mathrm{g/cc},\ \rho_{\mathrm{water}}=1\,\mathrm{g/cc})$

<div class="ex-options" markdown="1">

(a) 1.25 cm

(b) 2.5 cm

(c) 5 cm

(d) 7.5 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 19</summary>
<div class="notebook-explain-body" markdown="1">

Use the densities supplied in the question. Let the water-layer depth be $h$ cm. At the moment the cube is just covered, height $h$ of the cube displaces water and $(10-h)$ cm displaces mercury. Its horizontal area is $S=100\,\mathrm{cm^2}$.

Weight equals total buoyancy, so common factors $Sg$ cancel:

$$7.3(10)=1(h)+13.6(10-h).$$

Thus

$$73=136-12.6h\quad\Rightarrow\quad\boxed{h=5\,\mathrm{cm}}.$$

**Answer: (c).** The numerical result uses the printed block density $7.3\,\mathrm{g/cm^3}$ rather than substituting a different tabulated value for copper.

</div>
</details>

**20.** A spherical ball of radius $r$ and relative density 0.5 is floating in equilibrium in water with half of it immersed in water. The work done in pushing the ball down so that whole of it is just immersed in water is [$\rho$ is the density of water]

<div class="ex-options" markdown="1">

(a) $0.25\rho rg$

(b) $0.5\rho rg$

(c) $\frac43\pi r^3\rho g$

(d) $\frac5{12}\pi r^4\rho g$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 20</summary>
<div class="notebook-explain-body" markdown="1">

Assume the sphere is pushed down quasistatically in a large body of water, so the surface height remains effectively fixed. Let $x$ be the downward displacement from the initial half-immersed state; $0\le x\le r$.

Initially its weight equals the buoyancy from half its volume. After displacement $x$, the extra submerged volume is the slice from the original equatorial plane to height $x$:

$$\Delta V(x)=\int_0^x\pi(r^2-y^2)\,dy
=\pi\left(r^2x-\frac{x^3}{3}\right).$$

The required downward force is the excess buoyancy,

$$F(x)=\rho g\Delta V(x).$$

Integrate this varying force over the full displacement $r$:

$$W=\int_0^rF(x)\,dx
=\pi\rho g\left[\frac{r^2x^2}{2}-\frac{x^4}{12}\right]_0^r
=\boxed{\frac5{12}\pi r^4\rho g}.$$

**Answer: (d).** Using the final force times $r$ would overestimate the work because the force increases during immersion.

</div>
</details>

**21.** A wooden rod of a uniform cross section and of length 120 cm is hinged at the bottom of the tank which is filled with water to a height of 40 cm. In the equilibrium position, the rod makes an angle of $60^\circ$ with the vertical. The centre of buoyancy is located on the rod at a distance (from the hinge) of

<div class="ex-options" markdown="1">

(a) 20 cm

(b) 40 cm

(c) 60 cm

(d) 75 cm

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 21</summary>
<div class="notebook-explain-body" markdown="1">

Let the submerged length measured from the bottom hinge be $s$. The rod is inclined at $60^\circ$ to the vertical, so the vertical projection of this length equals the 40 cm water depth:

$$s\cos60^\circ=40\quad\Rightarrow\quad s=80\,\mathrm{cm}.$$

A uniform cross-section gives a uniform displaced volume per unit length. The centre of buoyancy is therefore the midpoint of the immersed 80 cm segment:

$$\boxed{s_{\mathrm{CB}}=\frac{80}{2}=40\,\mathrm{cm}}.$$

**Answer: (b).** It is not the midpoint of the full 120 cm rod.

</div>
</details>

## Force on Submerged Surfaces

**22.** Water stands up to a height $h$ behind the vertical wall of a dam. What is the net horizontal force pushing the dam down the stream, if width of the dam is $\sigma$? ($\rho=$ density of water):

<div class="ex-options" markdown="1">

(a) $2h\sigma g$

(b) $h^2\sigma\rho g/2$

(c) $h^2\sigma\rho g/4$

(d) $h\sigma\rho g/4$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 22</summary>
<div class="notebook-explain-body" markdown="1">

Use gauge pressure, since atmospheric pressure on the two sides cancels. At depth $y$ below the free surface, $p(y)=\rho gy$. A horizontal strip of width $\sigma$ and height $dy$ experiences

$$dF=p(y)\sigma\,dy=\rho gy\sigma\,dy.$$

Integrating over the submerged wall,

$$F=\int_0^h\rho g\sigma y\,dy
=\boxed{\frac12\rho g\sigma h^2}.$$

**Answer: (b).** Equivalently, average pressure $\rho gh/2$ multiplied by area $\sigma h$ gives the same result. The resultant acts $2h/3$ below the water surface.

</div>
</details>

**23.** A square of size $1\,\mathrm m\times1\,\mathrm m$ is hinged at its midpoint. A fluid of density $\rho$ fills the space to the left of the gate. The force $F$ required to hold the fluid at rest is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-24-q23.svg" alt="Vertical square gate, free surface at top, horizontal hinge through midpoint, force F directed left at bottom.">

<div class="ex-options" markdown="1">

(a) $\rho g/3$

(b) $\rho g/2$

(c) $\rho g/6$

(d) $\rho g/8$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 23</summary>
<div class="notebook-explain-body" markdown="1">

Interpret the diagram as a vertical square gate of side $a=1$ m, with the free surface at its top, hinged about a horizontal axis through mid-height. The applied horizontal force $F$ acts at the lower edge.

At depth $y$, pressure is $\rho gy$ and the strip force is $dF_p=\rho gy\,a\,dy$. Its signed moment arm about the hinge is $y-a/2$. The net fluid torque is

$$\tau=\rho ga\int_0^a y\left(y-\frac a2\right)dy
=\rho ga\left(\frac{a^3}{3}-\frac{a^3}{4}\right)
=\frac{\rho ga^4}{12}.$$

The force at the bottom has lever arm $a/2$, so

$$F\frac a2=\tau\quad\Rightarrow\quad
F=\frac{\rho ga^3}{6}.$$

For $a=1$ m,

$$\boxed{F=\frac{\rho g}{6}}$$

with the metre factors understood in the printed options.

**Answer: (c).** The hinge carries part of the net horizontal force, so $F$ is found from torque balance, not by equating it to the total pressure force.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.24</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex146 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex146 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex146 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex146 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex146 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex146 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex146 p,.pcm-phyph3-sheet.ex146 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex146 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex146 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex146 .ex-options p { margin:.12em 0!important; }
.ex146 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex146 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex146 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex146 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex146 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex146 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex146 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex146 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex146 mjx-container { font-size:100%!important; }
.ex146 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex146 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex146 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex146 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex146 { font-size:3.7cqw; }
 .ex146 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex146 p,.pcm-phyph3-sheet.ex146 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex146 h2 { font-size:4.2cqw!important; }
 .ex146 .notebook-explain { font-size:3.7cqw; }
 .ex146 .ex-title { font-size:6cqw; }
 .ex146 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex146 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex146 .ex-title { text-align:left; }
.ex146 .ex-banner { margin-top:1.5em; }
.ex146 .notebook-explain-body table { width:100%; min-width:0; font-size:.75rem; }
.ex146 .notebook-explain-body th,.ex146 .notebook-explain-body td { padding:.25rem; }
</style>

{% include pcm_phyph3_typed_foot.html %}
