---
layout: default
title: "Typed 11.21"
book_page: "11.21"
scan: 143
parent: Typed pages
grand_parent: Phase Book
description: "Fluid Mechanics Exercise-1, questions 48–55 with detailed solutions"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=143 book_page="11.21" chapter="Fluid Mechanics · Exercise-1" %}

<div class="pcm-phyph3-sheet ex143">
<header class="ex-title">MODULUS <small>MAKES EVERYONE POSITIVE</small></header>
<div class="ex-cols">
<div class="ex-col" markdown="1">

**48.** Water coming out of the mouth of a tap and falling vertically in streamline flow forms a tapering column, i.e., the area of cross-section of the liquid column decreases as it moves down. Which of the following is the most accurate explanation for this:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q48.svg" alt="Tap with water jet narrowing as it falls vertically.">

<div class="ex-options ex-options-long" markdown="1">

(a) As the water moves down, its speed increases and hence its pressure decreases. It is then compressed by the atmosphere.

(b) Falling water tries to reach a terminal velocity and hence reduces the area of cross-section to balance upward and downward forces.

(c) The mass of water flowing past any cross-section must remain constant. Also, water is almost incompressible. Hence, the rate of volume flow must remain constant. As this is equal to velocity × area, the area decreases as velocity increases.

(d) The surface tension causes the exposed surface area of the liquid to decrease continuously.

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 48</summary>
<div class="notebook-explain-body" markdown="1">

Steady flow conserves mass per unit time:

$$\dot m=\rho Av=\text{constant}.$$

Water is nearly incompressible, so $Av=Q$ is constant. As the water falls, gravity increases its speed: $v^2=u^2+2gh$. Consequently,

$$A(h)=\frac{Q}{\sqrt{u^2+2gh}},$$

which decreases with distance below the tap.

**Answer: (c).** Pressure in a free jet is approximately atmospheric; the taper is not caused by the atmosphere compressing water. Surface tension is not the main explanation for this steady gravity-driven narrowing.

</div>
</details>

**49.** For a fluid which is flowing steadily in a horizontal tube as shown in the figure, the level in the vertical tubes is best represented by

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q49.svg" alt="Four candidate pressure-column diagrams: a wide-section level higher; b throat level higher; c equal levels; d no rise in wide-section tube.">

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 49</summary>
<div class="notebook-explain-body" markdown="1">

The narrow section has smaller area, so continuity requires a higher speed there. For an ideal fluid in a horizontal pipe, Bernoulli's equation gives

$$P+\frac12\rho v^2=\text{constant}.$$

Therefore the static pressure is lower at the throat. Each vertical open tube measures the local pressure head: $h=P_{\mathrm{gauge}}/(\rho g)$. The liquid level must be **higher over the wide section and lower over the throat**.

**Answer: (a).** Option (c) would describe equal static pressures, which would not support acceleration through the constriction.

</div>
</details>

**50.** Figure shows an ideal fluid flowing through a uniform cross-sectional tube in the vertical tube with liquid velocities $v_A$ and $v_B$ and pressure $P_A$ and $P_B$ at points $A$ and $B$ respectively. Knowing that tube offers no resistance to fluid flow then which of the following is true.

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q50.svg" alt="Uniform bent pipe with upper point A and lower point B separated vertically by h.">

<div class="ex-options" markdown="1">

(a) $P_B>P_A$

(b) $P_B<P_A$

(c) $P_A=P_B$

(d) none of these

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 50</summary>
<div class="notebook-explain-body" markdown="1">

The tube has uniform cross-sectional area. In steady incompressible flow, continuity gives $v_A=v_B$. Bernoulli's equation between the upper point $A$ and lower point $B$ is

$$P_A+\frac12\rho v_A^2+\rho gz_A
=P_B+\frac12\rho v_B^2+\rho gz_B.$$

The kinetic terms cancel. Since $z_A-z_B=h>0$,

$$\boxed{P_B-P_A=\rho gh>0}.$$

**Answer: (a), $P_B>P_A$.** The pressure comparison follows from height once the speeds are equal.

</div>
</details>

**51.** One end of a horizontal pipe is closed with the help of a valve and the reading of a barometer attached to the pipe is $3\times10^5$ pascal. When the valve in the pipe is opened then the reading of barometer falls to $10^5$ pascal. The velocity of water flowing through the pipe will be in m/s:

<div class="ex-options" markdown="1">

(a) 0.2

(b) 2

(c) 20

(d) 200

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 51</summary>
<div class="notebook-explain-body" markdown="1">

Use the standard ideal-flow interpretation: the closed-valve pressure is the available stagnation pressure, and opening the valve converts the pressure drop into kinetic energy per unit volume. Assume negligible losses and unchanged upstream head.

$$P_0-P=\frac12\rho_wv^2.$$

Here $P_0-P=3\times10^5-10^5=2\times10^5\,\mathrm{Pa}$. Thus

$$v=\sqrt{\frac{2(2\times10^5)}{1000}}=\boxed{20\,\mathrm{m\,s^{-1}}}.$$

**Answer: (c).** The instrument in this context measures pipe pressure; the source calls it a “barometer”. In a real supply system the result also depends on losses and the pump's operating behaviour.

</div>
</details>

</div>
<div class="ex-col" markdown="1">

**52.** In the figure below is shown the flow of liquid through a horizontal pipe. Three tubes $A$, $B$ and $C$ are connected to the pipe. The radii of the tubes, $A$, $B$ and $C$ at the junction are respectively 2 cm, 1 cm and 2 cm. It can be said that the:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q52.svg" alt="Horizontal pipe with wide sections A and C and narrow throat B; three vertical pressure tubes.">

<div class="ex-options ex-options-long" markdown="1">

(a) Height of the liquid in the tube $A$ is maximum

(b) Height of the liquid in the tubes $A$ and $B$ is the same

(c) Height of the liquid in all the three tubes is the same

(d) Height of the liquid in the tubes $A$ and $C$ is the same

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 52</summary>
<div class="notebook-explain-body" markdown="1">

The stated radii are interpreted as the main pipe radii at the three tapping sections shown. Sections $A$ and $C$ have equal radius and hence equal flow area. Continuity gives $v_A=v_C$, while at $B$ the radius is half as large, so $v_B=4v_A$.

For ideal horizontal flow,

$$P_A+\frac12\rho v_A^2=P_B+\frac12\rho v_B^2=P_C+\frac12\rho v_C^2.$$

Thus $P_A=P_C>P_B$. Open vertical tubes measure pressure head, giving

$$\boxed{h_A=h_C>h_B}.$$

**Answer: (d).** Both $A$ and $C$ share the maximum level; (d) states their equality explicitly. This neglects friction and capillary effects in the measuring tubes.

</div>
</details>

**53.** The diagram (figure) shows a venturi-meter, through which water is flowing. The speed of water at $X$ is 2 cm/s. The speed of water at $Y$ (taking $g=1000\,\mathrm{cm/s^2}$) is:

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q53.svg" alt="Horizontal venturi with wide point X and throat Y; water-column level difference 5.1 mm.">

<div class="ex-options" markdown="1">

(a) 23 cm/s

(b) 32 cm/s

(c) 101 cm/s

(d) 1024 cm/s

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 53</summary>
<div class="notebook-explain-body" markdown="1">

The difference between the water-column levels is $h=5.1\,\mathrm{mm}=0.51\,\mathrm{cm}$. Hence $P_X-P_Y=\rho gh$. Bernoulli's equation for the horizontal venturi gives

$$\rho gh=\frac12\rho(v_Y^2-v_X^2).$$

Using centimetre units throughout, $g=1000\,\mathrm{cm\,s^{-2}}$ and $v_X=2\,\mathrm{cm\,s^{-1}}$:

$$v_Y=\sqrt{v_X^2+2gh}=\sqrt{4+2(1000)(0.51)}
=\sqrt{1024}=\boxed{32\,\mathrm{cm\,s^{-1}}}.$$

**Answer: (b).** The number 1024 is the squared speed in these units, not the speed.

</div>
</details>

**54.** Water flows through a horizontal tube as shown in the figure. If the difference of heights of water column in the vertical tubes is $h=0.02\,\mathrm m$, and the areas of cross section at $A$ and $B$ are $4\times10^{-4}\,\mathrm{m^2}$ and $2\times10^{-4}\,\mathrm{m^2}$, respectively, then the rate of flow of water across any section is

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q54.svg" alt="Horizontal venturi: wide section A and throat B with pressure-column height difference h.">

<div class="ex-options" markdown="1">

(a) $130\times10^{-6}\,\mathrm{m^3/s}$

(b) $146\times10^{-6}\,\mathrm{m^3/s}$

(c) $160\times10^{-6}\,\mathrm{m^3/s}$

(d) $170\times10^{-6}\,\mathrm{m^3/s}$

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 54</summary>
<div class="notebook-explain-body" markdown="1">

The pressure-head difference gives $P_A-P_B=\rho gh$. The throat area is half the wide-section area, so continuity gives $v_B=2v_A$. Bernoulli then gives

$$\rho gh=\frac12\rho(v_B^2-v_A^2)=\frac32\rho v_A^2.$$

Taking $g=10\,\mathrm{m\,s^{-2}}$,

$$v_A=\sqrt{\frac{2gh}{3}}=\sqrt{\frac{2(10)(0.02)}3}\approx0.365\,\mathrm{m\,s^{-1}}.$$

The volume flow rate is

$$Q=A_Av_A=(4\times10^{-4})(0.365)
\approx\boxed{146\times10^{-6}\,\mathrm{m^3\,s^{-1}}}.$$

**Answer: (b), the second option.** The scan mislabels the fourth option “(b)”; it is shown as (d) here.

</div>
</details>

**55.** Figure shows a capillary tube $C$ dipped in a liquid that wets it. The liquid rises to a point $A$. If we blow air through the horizontal tube $H$, what will happen to the liquid column in the capillary tube?

<img class="ex-fig" src="/pcm_content_adv_2/class11/modulus/physics/phase3/phase-book/typed/images/p11-21-q55.svg" alt="Capillary C connects liquid reservoir to horizontal air tube H; initial meniscus at A above reservoir surface.">

<div class="ex-options ex-options-long" markdown="1">

(a) Level will rise above $A$

(b) Level will fall below $A$

(c) Level will remain at $A$

(d) It is difficult to predict

</div>

<details class="notebook-explain" markdown="1">
<summary>Detailed solution — Question 55</summary>
<div class="notebook-explain-body" markdown="1">

In the intended aspirator model, blowing a fast air stream over the capillary mouth reduces the pressure there below atmospheric pressure. The reservoir's free surface remains at atmospheric pressure, so the pressure difference drives liquid further up the capillary.

If $\gamma$ is surface tension, $r$ the capillary radius and $\theta$ the contact angle, the height satisfies

$$\rho gh=\frac{2\gamma\cos\theta}{r}+(P_{\mathrm{atm}}-P_{\mathrm{mouth}}).$$

Initially $P_{\mathrm{mouth}}=P_{\mathrm{atm}}$ and the liquid ends at $A$. With $P_{\mathrm{mouth}}<P_{\mathrm{atm}}$, the extra positive term raises the equilibrium height.

**Answer: (a), the level rises above $A$.** This assumes the usual suction arrangement shown, with negligible changes in the wetting properties.

</div>
</details>

</div>
</div>
<footer class="ex-foot"><span>Fluid Mechanics</span><strong>11.21</strong></footer>
</div>

<style>
.pcm-phyph3-sheet.ex143 { container-type:inline-size; background:#fff; color:#111; padding:2%; font-family:"Times New Roman",Times,serif; font-size:1.85cqw; }
.ex143 .ex-title { border-bottom:4px double #555; padding:.4em 0; font:bold 3.6cqw Arial,sans-serif; margin-bottom:1em; }
.ex143 .ex-title small { display:block; font-size:1.2cqw; letter-spacing:.08em; }
.ex143 .ex-banner { width:27%; margin:0 auto 2%; text-align:center; background:#777; color:white; border:3px double #bbb; padding:.35em; font:bold italic 2.15cqw Arial,sans-serif; }
.ex143 .ex-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:4%; align-items:start; }
.ex143 .ex-col { min-width:0; }
.pcm-phyph3-sheet.ex143 p,.pcm-phyph3-sheet.ex143 li { font-family:"Times New Roman",Times,serif!important; font-size:1.85cqw!important; line-height:1.28; margin:.55em 0; }
.pcm-phyph3-sheet.ex143 h2 { font:bold italic 2.15cqw/1.25 Arial,sans-serif!important; color:#111!important; margin:.5em 0 .7em; }
.ex143 .ex-options { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 .6em; margin:.3em 0 1em; }
.ex143 .ex-options p { margin:.12em 0!important; }
.ex143 .ex-fig { display:block; width:85%; height:auto; margin:.5em auto; }
.pcm-phyph3-sheet.ex143 .notebook-explain { border:0; border-left:2px solid #cbdce8; border-radius:0; background:transparent; padding:0; margin:.5em 0 1.2em; font-size:1.9cqw; box-shadow:none; overflow:hidden; }
.pcm-phyph3-sheet.ex143 .notebook-explain > summary { cursor:pointer; color:#315b78; background:transparent; font-size:.8rem; font-weight:600; line-height:1.35; padding:.35rem .6rem; gap:.4rem; transition:background .15s ease; }
.pcm-phyph3-sheet.ex143 .notebook-explain > summary::before { font-size:.7rem; color:#64859c; }
.pcm-phyph3-sheet.ex143 .notebook-explain > summary:hover { background:#f0f5f8; }
.pcm-phyph3-sheet.ex143 .notebook-explain > summary:focus-visible { outline:2px solid #46799c; outline-offset:-2px; }
.pcm-phyph3-sheet.ex143 .notebook-explain[open] { border-left-color:#648fae; background:#f7fafc; }
.pcm-phyph3-sheet.ex143 .notebook-explain-body { padding:.15rem .65rem .5rem; }
.ex143 mjx-container { font-size:100%!important; }
.ex143 mjx-container[display="true"] { overflow-x:auto; overflow-y:hidden; max-width:100%; padding:.15em 0; }
.pcm-phyph3-sheet.ex143 .ex-foot { text-align:center; border-top:4px double #444; padding-top:.4rem; margin-top:1rem; font-size:.8rem!important; line-height:1.35; font-style:italic; }
.pcm-phyph3-sheet.ex143 .ex-foot span { font-size:inherit!important; }
.pcm-phyph3-sheet.ex143 .ex-foot strong { display:block; margin-top:.15rem; font-size:.75rem!important; line-height:1.35; font-style:normal; }
@media(max-width:600px) {
 .pcm-phyph3-sheet.ex143 { font-size:3.7cqw; }
 .ex143 .ex-cols { grid-template-columns:minmax(0,1fr); }
 .pcm-phyph3-sheet.ex143 p,.pcm-phyph3-sheet.ex143 li { font-size:3.7cqw!important; }
 .pcm-phyph3-sheet.ex143 h2 { font-size:4.2cqw!important; }
 .ex143 .notebook-explain { font-size:3.7cqw; }
 .ex143 .ex-title { font-size:6cqw; }
 .ex143 .ex-banner { width:45%; font-size:3.8cqw; }
}
.ex143 .ex-options-long { grid-template-columns:minmax(0,1fr); }
.ex143 .ex-title { text-align:right; }
</style>

{% include pcm_phyph3_typed_foot.html %}
