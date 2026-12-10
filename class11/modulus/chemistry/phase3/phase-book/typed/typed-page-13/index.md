---
layout: default
title: "Typed p. 9.7"
book_page: "9.7"
scan: 13
parent: Typed pages
grand_parent: Chem Ph-3 Phase Book
description: "IUPAC Nomenclature — Intext Exercise 1 continued, condensed formula, word roots — booklet p. 9.7"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_chemph3_typed_nav.html scan=13 book_page="9.7" chapter="Ch 9: IUPAC Nomenclature" prev_scan=12 next_scan=14 %}

<div class="booklet-page booklet-page--modulus booklet-page--chemph4 booklet-page--chemph4-cont booklet-page--sblock-eq">

<p class="booklet-intext-rule">INTEXT EXERCISE: 1</p>

<div class="pcm-qa-sheet">
<div class="booklet-spread">
<div class="booklet-col" markdown="1">

**4.** How many $\pi$ and $\sigma$ bonds are present in $\mathrm{N\equiv C{-}C\equiv N}$?

<ul class="pcm-opts-stack">
<li>(a) $\pi = 4$, $\sigma = 4$</li>
<li>(b) $\pi = 4$, $\sigma = 5$</li>
<li>(c) $\pi = 4$, $\sigma = 3$</li>
<li>(d) $\pi = 2$, $\sigma = 1$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(c)** The chain is $\mathrm{N{\equiv}C{-}C{\equiv}N}$. Each triple bond is $1\,\sigma+2\,\pi$. The $\mathrm{C{-}C}$ link is one more $\sigma$.

- $\sigma$: $\mathrm{N{-}C}$, $\mathrm{C{-}C}$, $\mathrm{C{-}N}$ $\Rightarrow 3$
- $\pi$: two triples $\Rightarrow 2+2=4$

So $\pi=4$, $\sigma=3$.

</details>

**5.** Which of the following is a pair of homologues?

<ul class="pcm-opts-stack">
<li>(a) $\mathrm{CH_3OH}$, $\mathrm{CH_3{-}O{-}CH_3}$</li>
<li>(b) $\mathrm{CH_3OH}$, $\mathrm{CH_3SH}$</li>
<li>(c) $\mathrm{CH_3{-}O{-}CH_3}$, $\mathrm{CH_3{-}CH_2{-}OH}$</li>
<li>(d) $\mathrm{CH_3OH}$, $\mathrm{CH_3CH_2OH}$</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(d)** Homologues have the **same functional group** and differ by $\mathrm{CH_2}$.

- (a) alcohol vs ether
- (b) alcohol vs thiol
- (c) ether vs alcohol (also $\mathrm{C_2H_6O}$ isomers)
- (d) methanol and ethanol — both $-\mathrm{OH}$, differ by one $\mathrm{CH_2}$

[Typed p. 9.6 — homologous series]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/typed-page-12/' | relative_url }})

</details>

**6.** Which of the following is smallest homologus of ketone?

<img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/typed/images/p97-q6.svg" alt="Acetone, propenal, methanal and a longer ketone" class="booklet-struct" width="340" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(a)** A ketone needs $\mathrm{C{-}CO{-}C}$. The smallest is acetone, $\mathrm{CH_3COCH_3}$.

- (a) acetone — ketone, 3 carbons
- (b) $\mathrm{CH_2=CH{-}CHO}$ — aldehyde
- (c) $\mathrm{HCHO}$ — aldehyde
- (d) butanone — ketone, but larger than acetone

</details>

**7.** How many $1^{\circ}$ carbon atom will be present in a simplest hydrocarbon having two $3^{\circ}$ and one $2^{\circ}$ carbon atom?

<ul class="pcm-opts">
<li>(a) 3</li>
<li>(b) 4</li>
<li>(c) 5</li>
<li>(d) 6</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(b)** Each $3^{\circ}$ carbon needs three carbon neighbours; the $2^{\circ}$ carbon needs two. The smallest alkane is $\mathrm{C_7H_{16}}$ — 2,4-dimethylpentane or 2,3-dimethylpentane:

$$\mathrm{(CH_3)_2CH{-}CH_2{-}CH(CH_3)_2}$$

Two $3^{\circ}$ carbons, one $2^{\circ}$ ($\mathrm{CH_2}$), and **four** methyl $1^{\circ}$ carbons.

</details>

</div>
<div class="booklet-col" markdown="1">

**8.** All members of a homologous series have:

<ul class="pcm-opts-stack">
<li>(a) same I.U.P.A.C.</li>
<li>(b) same functional group</li>
<li>(c) same boiling point</li>
<li>(d) same number of carbons</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(b)** Homologues share the **same functional group** (and the same general formula). They do **not** have the same IUPAC name, the same boiling point, or the same carbon count — consecutive members differ by $\mathrm{CH_2}$.

[Typed p. 9.6 — homologous series]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/typed-page-12/' | relative_url }})

</details>

**9.** Among the following compounds identify the one which is both homocyclic and alicyclic.

<img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/typed/images/p97-q9.svg" alt="Tetrahydropyran, benzene, cyclohexane and buta-1,3-diene" class="booklet-struct" width="300" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**(c)** Need **both** homocyclic and alicyclic.

```mermaid
graph TD
  OC[Organic compounds]
  OC --> Open[Open chain / acyclic]
  OC --> Closed[Closed chain / cyclic]
  Closed --> Ali[Alicyclic]
  Closed --> Aro[Aromatic]
  Ali --> Homo[Homocyclic — all C]
  Ali --> Hetero[Heterocyclic — other atom]
```

- **Alicyclic** = cyclic but **not** aromatic
- **Homocyclic** = ring of carbon only
- **Heterocyclic** = ring has a non-carbon atom

Map the options:

- (a) tetrahydropyran — alicyclic but **heterocyclic** ($\mathrm{O}$ in the ring)
- (b) benzene — homocyclic but **aromatic**, not alicyclic
- (c) cyclohexane — carbon ring, saturated, not aromatic $\Rightarrow$ **both**
- (d) butadiene — **open chain** (acyclic)

</details>

**10.** Identify the $3^{\circ}$ amine.

<img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/typed/images/p97-q10.svg" alt="Piperidine, a diaryl amine, a branched amine and N-methylpiperidine" class="booklet-struct" width="320" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

A **$3^{\circ}$ (tertiary) amine** is $\mathrm{R_3N}$: **three carbons** are attached directly to nitrogen, and $\mathrm{N}$ has **no** $\mathrm{H}$.

| Degree | On $\mathrm{N}$ | Pattern |
| --- | --- | --- |
| $1^{\circ}$ | 1 carbon | $\mathrm{RNH_2}$ |
| $2^{\circ}$ | 2 carbons | $\mathrm{R_2NH}$ |
| $3^{\circ}$ | 3 carbons | $\mathrm{R_3N}$ |

Degree of an amine is counted on **N**. Degree of an alcohol or alkyl halide is counted on **C**.

**(d)** $N$-methylpiperidine — $\mathrm{N}$ is attached to two ring carbons and a methyl $\Rightarrow 3^{\circ}$.

- (a) piperidine — $\mathrm{N}$ has $\mathrm{H}$ + two ring carbons $\Rightarrow 2^{\circ}$
- (b) $\mathrm{N}$ still has $\mathrm{H}$ $\Rightarrow 2^{\circ}$
- (c) branched $\mathrm{N{-}H}$ $\Rightarrow 2^{\circ}$, not $3^{\circ}$

[Typed p. 9.6 — amines]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/typed-page-12/' | relative_url }})

</details>

</div>
</div>
</div>

<p class="booklet-intext-rule booklet-intext-rule--end">End of Intext Exercise: 1</p>

<div class="booklet-spread">
<div class="booklet-col" markdown="1">

<p class="booklet-subhead">6. Condensed Structural Formula</p>

{: .booklet-prose}
A condensed structural formula shows all the atoms of the molecule. Vertical bonds, and most of the horizontal bonds, are omitted.

Ethane $\mathrm{CH_3CH_3}$ · Propane $\mathrm{CH_3CH_2CH_3}$ · Ethanol $\mathrm{CH_3CH_2OH}$

{: .booklet-prose}
A polyatomic group written in parentheses is attached to the nearest non-hydrogen atom on its left. Propan-2-ol in condensed form is $\mathrm{CH_3CH(OH)CH_3}$.

<p class="booklet-subhead">7. IUPAC System of Nomenclature</p>

{: .booklet-prose}
The parent name gives the basic carbon skeleton of the compound. The nomenclature of alkanes is the basis of the IUPAC system.

</div>
<div class="booklet-col" markdown="1">

<p class="booklet-subhead">7.1 General Rules for IUPAC Nomenclature</p>

{: .booklet-prose}
One structure is given one name. The name has five parts:

1. Word root
2. Primary suffix
3. Secondary suffix
4. Primary prefix
5. Secondary prefix

{: .booklet-prose}
These parts are written in the order:

Secondary prefix + Primary prefix + Word root + Primary suffix + Secondary suffix

<p class="booklet-subhead" id="pb-root">7.2 Word Root</p>

{: .booklet-prose}
The word root is the basic unit of the name. It shows the number of carbon atoms in the principal chain — the longest continuous chain, including the carbon of the principal functional group. The roots follow the common names of the alkanes.

<table>
  <tbody>
    <tr>
      <td>$\mathrm{C_1}$ Meth</td><td>$\mathrm{C_2}$ Eth</td><td>$\mathrm{C_3}$ Prop</td><td>$\mathrm{C_4}$ But</td>
    </tr>
    <tr>
      <td>$\mathrm{C_5}$ Pent</td><td>$\mathrm{C_6}$ Hex</td><td>$\mathrm{C_7}$ Hept</td><td>$\mathrm{C_8}$ Oct</td>
    </tr>
    <tr>
      <td>$\mathrm{C_9}$ Non</td><td>$\mathrm{C_{10}}$ Dec</td><td>$\mathrm{C_{11}}$ Undec</td><td>$\mathrm{C_{12}}$ Dodec</td>
    </tr>
    <tr>
      <td>$\mathrm{C_{13}}$ Tridec</td><td>$\mathrm{C_{14}}$ Tetradec</td><td>$\mathrm{C_{15}}$ Pentadec</td><td>$\mathrm{C_{16}}$ Hexadeca</td>
    </tr>
    <tr>
      <td>$\mathrm{C_{20}}$ Icos</td><td>$\mathrm{C_{30}}$ Triacont</td><td>$\mathrm{C_{40}}$ Tetracont</td><td>$\mathrm{C_{50}}$ Pentacont</td>
    </tr>
    <tr>
      <td>$\mathrm{C_{60}}$ Hexacont</td><td>$\mathrm{C_{70}}$ Heptacont</td><td>$\mathrm{C_{80}}$ Octacont</td><td>$\mathrm{C_{100}}$ Cent &amp; Hect</td>
    </tr>
  </tbody>
</table>

<p class="booklet-subhead">7.3 Primary Suffix</p>

{: .booklet-prose}
A primary suffix is added to the word root to show whether the parent chain is saturated or unsaturated.

</div>
</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">IUPAC Nomenclature</span>
  <span class="booklet-page-num">9.7</span>
</footer>

</div>
