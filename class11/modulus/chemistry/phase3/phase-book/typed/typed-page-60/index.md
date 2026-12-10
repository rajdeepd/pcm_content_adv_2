---
layout: default
title: "Typed p. 10.8"
book_page: "10.8"
scan: 60
parent: Typed pages
grand_parent: Chem Ph-3 Phase Book
description: "Isomerism — trans-cycloalkenes, cis/trans vs E/Z nomenclature, CIP sequence rules I–V, Ex. 16, Solved Example, Ex. 18 — booklet p. 10.8 (scan 60)"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_chemph3_typed_nav.html scan=60 book_page="10.8" chapter="Ch 10: Isomerism" prev_scan=59 next_scan=61 %}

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
  .booklet-page--modulus img.pcm-fig {
    display: block;
    max-width: 100%;
    height: auto;
    margin: 0.2rem 0 0.35rem;
  }
  .pcm-cfg-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.78rem;
    line-height: 1.3;
    margin: 0.3rem 0 0.5rem;
  }
  .pcm-cfg-table th,
  .pcm-cfg-table td {
    border: 1px solid #1a1a1a;
    padding: 0.2rem 0.3rem;
    vertical-align: top;
    text-align: left;
  }
  .pcm-cfg-table th { text-align: center; font-weight: 700; }
  .pcm-cfg-table td:last-child { text-align: justify; }
  .pcm-rule-list {
    list-style: none;
    margin: 0.1rem 0 0.35rem 1.2em;
    padding: 0;
  }
  .pcm-rule-list li { margin: 0.1rem 0; }
  .pcm-r4-row {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin: 0.15rem 0 0.3rem;
    text-indent: 0;
  }
  .pcm-r4-row img { display: block; margin: 0 !important; height: auto; }
  .booklet-page--modulus ul.pcm-opts-stack.pcm-se-opts { margin: 0.25rem 0 0.3rem; }
  .booklet-page--modulus ul.pcm-opts-stack.pcm-se-opts img {
    display: inline-block;
    vertical-align: middle;
    margin: 0 0 0 0.3rem !important;
  }
  .booklet-page--modulus ul.pcm-opts.pcm-opts--two {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    margin: 0.25rem 0 0.3rem;
  }
  .pcm-ex18-row {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    margin: 0.15rem 0 0;
  }
  .pcm-ex18-row img { display: block; margin: 0 !important; max-width: 100%; height: auto; }
  .pcm-sol-cap {
    text-align: center;
    font-size: 0.78rem;
    margin: 0 0 0.3rem;
  }
</style>

<div class="booklet-page booklet-page--modulus booklet-page--chemph4 booklet-page--chemph4-cont booklet-page--sblock-eq">

<div class="booklet-spread">
<div class="booklet-col" markdown="1">

{: .booklet-prose}
Usually in cycloalkenes double bond has cis configuration. Their trans isomers do not exist due to large angle strain. But if the ring is large enough then the trans stereoisomer is also possible. The smallest trans cycloalkene that is stable enough to be isolated &amp; stored is trans–cyclooctene.

<img src="{{ img }}p60-tcyclohexene.svg" alt="trans-Cyclohexene in perspective, equivalent to a cyclohexene ring with one H outside and one H inside the ring; highly unstable (does not exist)" class="pcm-fig" width="235" />

<img src="{{ img }}p60-tcyclooctene.svg" alt="trans-Cyclooctene in perspective, equivalent to an eight-membered ring with one H inside and one H outside; less stable than cis, isolable at −90 °C" class="pcm-fig" width="298" />

<p class="booklet-subhead pcm-sec-ital">(c) Configurational nomenclature in geometrical isomerism</p>

<table class="pcm-cfg-table">
  <colgroup><col style="width:24%" /><col style="width:22%" /><col /></colgroup>
  <thead>
    <tr><th>Configuration</th><th>Criteria</th><th>Remarks</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>cis/trans</td>
      <td>Similarity of groups</td>
      <td>If the two similar groups are on same side of restricted bond the configuration is cis otherwise trans.</td>
    </tr>
    <tr>
      <td>E/Z</td>
      <td>Seniority of groups</td>
      <td>If the two senior groups are on same side of restricted bond the configuration is Z (Z = zusammen = together) otherwise E (E = entgegen = opposite)</td>
    </tr>
  </tbody>
</table>

<p class="booklet-subhead pcm-sec-ital">Sequence Rules (Cahn – Ingold – Prelog Sequence Rules)</p>

{: .booklet-prose}
For deciding the seniority of groups following (CIP) rules are applied :

{: .booklet-prose}
**Rule I :** The group with the first atom having higher atomic number is senior. According to this rule the seniority of atoms is :

<ul class="pcm-rule-list">
<li>$\mathrm{I > Br > Cl > S > F > O > N > C > H}$</li>
</ul>

{: .booklet-prose}
**Rule II :** The higher mass isotope is senior. (If all atomic numbers are same)

Thus

<ul class="pcm-rule-list">
<li><em>(a)</em> $-\mathrm{T} > -\mathrm{D} > -\mathrm{H}$</li>
<li><em>(b)</em> $-\mathrm{C^{14}H_3} > -\mathrm{C^{12}H_3}$</li>
<li>(c) $-\mathrm{CH_2{-}CH_2{-}CH_3} > -\mathrm{CD_2{-}CH_3}$</li>
</ul>

{: .booklet-prose}
**Rule III :** If the first atom of group is identical then second atom is observed for seniority.

<ul class="pcm-rule-list">
<li><em>(a)</em> $-\mathrm{CH_2Cl} > -\mathrm{CH_2OH} > -\mathrm{CH_2NH_2}$<br>$\qquad\qquad > -\mathrm{CH_2CH_3} > -\mathrm{CH_3}$</li>
</ul>

</div>
<div class="booklet-col" markdown="1">

{: .booklet-prose}
**Rule IV :** Groups containing double or triple bonds are assigned seniority as if both atoms were duplicated or triplicated that

<div class="pcm-r4-row">
<span>$\rangle\mathrm{C = Y}$ is written hypothetical as</span>
<img src="{{ img }}p60-r4-dbl.svg" alt="C=Y written as C–Y with a duplicate (Y) on C and a duplicate (C) on Y" width="68" />
<span>and</span>
</div>

<div class="pcm-r4-row">
<span>$-\mathrm{C \equiv Y}$ is written hypothetical as</span>
<img src="{{ img }}p60-r4-tpl.svg" alt="C≡Y written as C–Y with two duplicate (Y) on C and two duplicate (C) on Y" width="68" />
</div>

<div class="pcm-r4-row">
<img src="{{ img }}p60-r4-cho.svg" alt="–CH=O" width="46" />
<span>is written hypothetical as</span>
<img src="{{ img }}p60-r4-cho-h.svg" alt="–CH=O written as H–C–O with a duplicate (O) on C and a duplicate (C) on O" width="62" />
<span>and $-\mathrm{C{\equiv}N}$ is</span>
</div>

<div class="pcm-r4-row">
<span>written hypothetical as</span>
<img src="{{ img }}p60-r4-cn.svg" alt="C≡N written as C–N with two duplicate (N) on C and two duplicate (C) on N" width="68" />
<span>.</span>
</div>

{: .booklet-prose}
**Ex. 16** To decide seniority of multiple bonded groups ($-\mathrm{C{\equiv}CH}$, $-\mathrm{CH{=}CH_2}$) their hypothetical equivalents are compared.

<img src="{{ img }}p60-ex16.svg" alt="Expanded –C≡C–H carries C, C on each carbon; expanded –CH=CH2 carries C, H on each carbon; so –C≡CH is senior to –CH=CH2" class="pcm-fig" width="210" />

{: .booklet-prose}
**Rule V :** Bond pair is senior to lone pair.

**Solved Example:** In which compound, Cis–Trans nomenclature cannot be used

<ul class="pcm-opts-stack pcm-se-opts">
<li><em>(a)</em> $\mathrm{CH_3{-}CH{=}CH{-}CH_3}$</li>
<li><em>(b)</em> $\mathrm{CH_3{-}CH{=}CH{-}COOH}$</li>
<li>(c)<img src="{{ img }}p60-se-c.svg" alt="Alkene with Cl and Br on one carbon and CH3 and C2H5 on the other" width="166" /></li>
<li><em>(d)</em> $\mathrm{C_6H_5{-}CH{=}CH{-}CHO}$</li>
</ul>

**Ans. (C)**

**Ex. 18** Which of the following structures will display geometrical isomerism ?

<ul class="pcm-opts pcm-opts--two">
<li><em>(a)</em> $\mathrm{CH_3CH = CCl_2}$</li>
<li><em>(b)</em> $\mathrm{CH_3\,CCl = CBr\,CH_3}$</li>
<li><em>(c)</em> $\mathrm{CH_3CH = CHBr}$</li>
<li><em>(d)</em> $\mathrm{Ph{-}CH{=}N{-}OH}$</li>
</ul>

**Ans. *(B, C, D)***

**Sol.**

<div class="pcm-ex18-row">
<em>(a)</em>
<img src="{{ img }}p60-ex18a.svg" alt="CH3CH=CCl2 drawn with H and CH3 swapped; both drawings are identical" width="244" />
</div>
<p class="pcm-sol-cap">Both are identical</p>

<div class="pcm-ex18-row">
<em>(b)</em>
<img src="{{ img }}p60-ex18b.svg" alt="CH3CCl=CBrCH3 with Br and CH3 swapped on the lower carbon; non-identical geometrical isomers" width="244" />
</div>
<p class="pcm-sol-cap">Non – identical (Geometrical Isomer)</p>

</div>
</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">Chemistry</span>
  <span class="booklet-page-num">10.8</span>
</footer>

</div>

---

[Scan p. 10.8]({{ '/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-60/' | relative_url }}) · [All typed]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/' | relative_url }}) · [Phase-book hub]({{ '/class11/modulus/chemistry/phase3/phase-book/' | relative_url }})
