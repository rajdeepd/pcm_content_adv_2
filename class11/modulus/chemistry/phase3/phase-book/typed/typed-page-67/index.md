---
layout: default
title: "Typed p. 10.15"
book_page: "10.15"
scan: 67
parent: Typed pages
grand_parent: Chem Ph-3 Phase Book
description: "Isomerism — meso 2,3-butanediol, optical purity, enantiomeric excess, resolution — booklet p. 10.15 (scan 67)"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_chemph3_typed_nav.html scan=67 book_page="10.15" chapter="Ch 10: Isomerism" prev_scan=66 next_scan=68 %}

{% assign img = '/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/typed/images/' %}

<style>
  .booklet-page--chemph4 .booklet-section,
  .booklet-page--chemph4 .booklet-subhead {
    display: block;
    width: fit-content;
    max-width: 100%;
  }
  .booklet-page--chemph4 .booklet-subhead.pcm-sec-ital {
    font-family: Calibri, Carlito, "Segoe UI", Arial, sans-serif !important;
    font-style: italic !important;
  }
  .booklet-page--chemph4 .pcm-ex {
    font-weight: 700;
    text-indent: 0;
    margin: 0.35rem 0 0.15rem;
  }
</style>

<div class="booklet-page booklet-page--modulus booklet-page--chemph4 booklet-page--chemph4-cont booklet-page--sblock-eq">

<div class="booklet-spread">
<div class="booklet-col" markdown="1">

<img src="{{ img }}p1015-butane.svg" alt="Fischer projections III and IV of 2,3-butanediol. A dashed line marks the plane of symmetry in each." class="booklet-struct" />

{: .booklet-prose}
In all the possible isomers I &amp; II are enantiomers but III &amp; IV are not enantiomers since they have plane of symmetry and are superimposable to each other

{: .booklet-prose}
**Note:** All symmetrical compounds are superimposable to their mirror images. (∴ optically inactive)

{: .booklet-prose}
Thus III &amp; IV are identical &amp; meso compounds.

{: .booklet-prose}
Thus total stereoisomers of 2, 3-butanediol is 3. Two enantiomers and one meso isomer.

<p class="pcm-ex" id="ex-30">Ex. 30</p>

<img src="{{ img }}p1015-ex30.svg" alt="Meso compounds: two substituted rings with a dotted plane of symmetry, a four-membered ring, and a Fischer projection with s and r at the ends and a plane through the middle carbon." class="booklet-struct" />

<p class="booklet-subhead pcm-sec-ital" id="pb-purity">(m) Optical Purity</p>

{: .booklet-prose}
Sometimes we deal with mixture that is neither optically pure nor racemic mixture. In these cases we specify the optical purity of the mixture. It is defined as the ratio of its rotation to the rotation of pure enantiomer.

$$\text{Optical purity} = \frac{\text{observed optical rotation}}{\text{optical rotation of pure enantiomer}} \times 100$$

{: .booklet-prose}
Ex. If we have some 2-butanol with observed rotation of + 9.72, we compare this rotation with + 13.5 rotation of the pure (+) enantiomer.

$$\text{optical purity} = \frac{9.72}{13.5} \times 100 = 0.72 \times 100 = 72\%.$$

{: .booklet-prose}
That means 72% is pure (+) 2-Butanol and 28% is racemic (± mixture)

{: .booklet-prose}
Total (+) isomer = 72 + 14 = 86%, (−) isomer = 14%

<p class="booklet-subhead pcm-sec-ital" id="pb-ee">(n) Enantiomeric Excess</p>

{: .booklet-prose}
To compute the enantiomeric excess of a mixture we calculate the excess of predominant enantiomer as a percentage of the entire mixture. The calculation of enantiomeric excess gives the same result as the calculation of optical purity.

$$\therefore\ \text{Optical purity} = \text{Enantiomeric excess} = \frac{\lvert d - l \rvert}{d + l} \times 100$$

</div>
<div class="booklet-col" markdown="1">

$$= \frac{\text{excess of one enantiomer over other}}{\text{entire mixture}} \times 100$$

{: .booklet-prose}
Thus for above example optical purity = enantiomeric excess

$$= d - l = 72\% \quad \text{and} \quad d + l = 100\%$$

{: .booklet-prose}
so, 2d = 172 ⇒ d = 86% &amp;

{: .booklet-prose}
and l = 14% (composition of mixture)

<p class="pcm-ex" id="ex-30-chol">Ex. 30</p>

{: .booklet-prose}
Cholesterol, when isolated from natural sources, is obtained as a single enantiomer. The observed rotation α of a 0.3 g sample of cholesterol in 15 mL of chloroform solution contained in a 10 cm polarimeter tube is −0.78°. Calculate the specific rotation of cholesterol. A sample of synthetic cholesterol was prepared consisting entirely of (+)-cholesterol. This synthetic (+)-cholesterol was mixed with some natural (−)-cholesterol. The mixture had a specific rotation [α]<sub>D</sub><sup>20</sup> of −13°. What fraction of the mixture was (+)-cholesterol?

**Sol.** Specific rotation,

$$[\alpha]_{t}^{\lambda} = \frac{\theta}{l \times C} = -\frac{0.78}{1 \times \dfrac{0.3}{15}} = -39^{\circ}$$

{: .booklet-prose}
Enantiomeric excess

$$= \frac{\text{observed optical rotation}}{\text{optical rotation of pure enantiomer}} \times 100 = \frac{-13^{\circ}}{-39^{\circ}} \times 100 = 33.3\%.$$

{: .booklet-prose}
Therefore (+)-cholesterol is of 33.3% and (−)-cholesterol is of 66.6% in the mixture.

<p class="booklet-subhead pcm-sec-ital" id="pb-resolution">(o) Reaction of Chiral Molecules with Optically Active Reagent (Optical Resolution)</p>

{: .booklet-prose}
Resolution refers to the method of separating a racemic mixture into its enantiomeric constituents.

**Method :** A racemic mixture is allowed to react with another optically pure compound. This changes a racemic mixture into a mixture of diastereomers which have different melting and boiling point and solubilities. These can be separated from one another by conventional method of separation of compounds. The separated diastereomers is then broken down to give pure enantiomers.

{: .booklet-prose}
Suppose a racemic mixture (±) A is to be separated. It is reacted with an optically pure compound (+) B. Thus the schematic diagram for resolution will be.

<img src="{{ img }}p1015-resolve.svg" alt="Racemic A reacts with (+) B to give two diastereomers, which separate and are then broken down into (+) A, (−) A and (+) B." class="booklet-struct" />

</div>
</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Isomerism</span>
  <span class="booklet-page-num">10.15</span>
</footer>

</div>

---

[Scan p. 10.15]({{ '/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-67/' | relative_url }}) · [All typed]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/' | relative_url }}) · [Phase-book hub]({{ '/class11/modulus/chemistry/phase3/phase-book/' | relative_url }})
