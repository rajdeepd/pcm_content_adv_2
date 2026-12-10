---
layout: default
title: "Typed p. 9.34"
book_page: "9.34"
scan: 40
parent: Typed pages
grand_parent: Chem Ph-3 Phase Book
description: "IUPAC Nomenclature — Exercise 2 Q52–Q55 and Exercise 3 Q1–Q11 with solutions — booklet p. 9.34"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_chemph3_typed_nav.html scan=40 book_page="9.34" chapter="Ch 9: IUPAC Nomenclature" prev_scan=39 next_scan=41 %}

{% assign img = '/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/typed/images/' %}

<div class="booklet-page booklet-page--modulus booklet-page--chemph4 booklet-page--chemph4-cont booklet-page--sblock-eq">

<div class="booklet-spread">

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

**52.** The IUPAC name of the compound is

<img src="{{ img }}p934-q52.svg" alt="Cyclohexane spiro-fused to a cyclopentene that carries a methyl on the double bond" class="booklet-struct" width="150" />

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> 2-Methylspiro[4.5]dec-1-ene</li>
<li><strong>(b)</strong> 2-Methylspiro[5.4]dec-1-ene</li>
<li><strong>(c)</strong> 2-Methylspiro[4.5]dec-2-ene</li>
<li><strong>(d)</strong> 2-Methylspiro[5.4]dec-2-ene</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** The rings are 6-membered and 5-membered, so the parent is **spiro[4.5]decane** (smaller ring first: four atoms besides the spiro carbon, then five). Do not write [5.4].

Number the smaller ring first, starting next to the spiro atom so the double bond gets C1. The methyl sits on the other alkene carbon: **2-methylspiro[4.5]dec-1-ene**.

- (b) and (d) reverse the bracket numbers
- (c) would put the double bond at C2, a higher locant

**Theory:** [Basic Organic Chemistry class notes, typed p. 44]({{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/typed-page-44/' | relative_url }}) — spiro compounds (bracket order and numbering).

</details>

**53.** The compound has been named in IUPAC as

<img src="{{ img }}p934-q53.svg" alt="Hexagon projection with two ketone oxygens at the 1,3 positions" class="booklet-struct" width="140" />

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> Bicyclo[2.2.1]octane-2,6-dione</li>
<li><strong>(b)</strong> Bicyclo[1.2.2]octane-2,6-dione</li>
<li><strong>(c)</strong> Bicyclo[2.2.2]octane-2,6-dione</li>
<li><strong>(d)</strong> Bicyclo[1.1.1]octane-2,6-dione</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (c).** The drawing is the hexagon projection of **bicyclo[2.2.2]octane**: look along the C1–C4 axis and the three ethano bridges make a hexagon. The two ketones sit at C2 and C6.

[2.2.1] is norbornane (one-carbon bridge). [1.2.2] and [1.1.1] are the wrong cage.

**Theory:** [Phase book p. 9.19, §13.2]({{ '/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-25/' | relative_url }}) — bicyclo[x.y.z]: each number is one bridge, written largest first. Three bridges of 2 give [2.2.2].

</details>

<p class="booklet-intext-rule">EXERCISE – 3</p>

<p class="booklet-subhead">Integer Type</p>

**1.** How many methyl ($-\mathrm{CH_3}$) groups are present in the given alkane?

<img src="{{ img }}p934-q1.svg" alt="Branched heptane with a methyl and an ethyl on the chain" class="booklet-struct" width="150" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 4.** The chain is 5-ethyl-3-methylheptane (or the same carbon set numbered the other way). Terminal $\mathrm{CH_3}$ groups: C1, the C3-methyl, C7, and the ethyl $\mathrm{CH_3}$.

</details>

**2.** How many $2^{\circ}$ carbons are present in the above compound?

<img src="{{ img }}p934-q2.svg" alt="Hexane chain with an ethyl branch on C4" class="booklet-struct" width="130" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 4.** This is **4-ethylhexane**. Secondary carbons: C2, C3, C5, and the $\mathrm{CH_2}$ of the ethyl. C4 is $3^{\circ}$; the three methyl ends are $1^{\circ}$.

</details>

**3.** How many different functional groups are present in the given compound?

<img src="{{ img }}p934-q3.svg" alt="Decalin with a carboxyl, an acetyl, a hydroxy and an aldehyde" class="booklet-struct" width="210" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 4.** The skeleton is decalin (two fused cyclohexane rings). The rings are hydrocarbon, so they are not a functional group. Each substituent is a different group.

1. **Carboxylic acid.** $\mathrm{HO_2C-}$ sits on the upper-left carbon of the left ring. Inside a carboxyl the $\mathrm{C=O}$ and the $\mathrm{OH}$ are one group, so they are not counted as a ketone plus an alcohol.

2. **Ketone.** The acetyl hangs from the bottom carbon of the left ring. The carbonyl carbon is joined to the ring and to a methyl, so the group is $\mathrm{-COCH_3}$, a ketone. The short line to the lower left is only that methyl.

3. **Alcohol.** $\mathrm{-OH}$ is on the top carbon of the right ring. That carbon is saturated, so this is an alcohol, and it is separate from the $\mathrm{OH}$ of the carboxyl.

4. **Aldehyde.** $\mathrm{-CHO}$ is on the lower-right carbon of the right ring. The exocyclic carbon is the end of the chain and is double-bonded to oxygen, so the group is an aldehyde. An aldehyde and a ketone are different functional groups.

Four groups, so the integer is $4$.

</details>

**4.** How many carbon atoms are present in the parent carbon chain in the given following compound?

<img src="{{ img }}p934-q4.svg" alt="Central C-C with two n-propyl groups on the left carbon and ethyl plus two methyls on the right carbon" class="booklet-struct" width="170" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 7.** Each left arm is $n$-propyl. The right carbon carries an ethyl and two methyls.

Longest chain: $n$-propyl $+$ $\mathrm{C_a}$ $+$ $\mathrm{C_b}$ $+$ ethyl $= 3+1+1+2 = 7$ (heptane). The two propyls through $\mathrm{C_a}$ also give 7. There is no 8-carbon path.

</details>

**5.** Count the total degree of unsaturation in the following compounds and add the digits to give a single-digit integer.

<img src="{{ img }}p934-q5.svg" alt="Chlorocyclopentenol with an isopropenyl group; methylenecyclohexane with a methyl; benzene with SO3H, CHO and COOH" class="booklet-struct" width="280" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 2.**

| Compound | Count | DU |
| --- | --- | --- |
| cyclopentene $+$ isopropenyl $+$ $\mathrm{Cl},\mathrm{OH}$ | 1 ring $+$ 2 double bonds | 3 |
| methylenecyclohexane $+$ methyl | 1 ring $+$ 1 exocyclic $=\mathrm{CH_2}$ | 2 |
| 2-formyl-4-sulfobenzoic acid | benzene 4 $+$ $\mathrm{CHO}$ 1 $+$ $\mathrm{COOH}$ 1 | 6 |

Sum $3+2+6=11$. Digits $1+1=\mathbf{2}$.

</details>

</div>

</div>

<div class="booklet-col" markdown="1">

<div class="pcm-qa-sheet" markdown="1">

**54.** The IUPAC name of the well-known terpene camphor having the structure:

<img src="{{ img }}p934-q54.svg" alt="Norbornane with a ketone and three methyls, two of them on the one-carbon bridge" class="booklet-struct" width="150" />

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> 6-Oxo-1,2,2-trimethylbicyclo[2.2.1]heptane</li>
<li><strong>(b)</strong> 1,7,7-Trimethylbicyclo[2.2.1]heptan-2-one</li>
<li><strong>(c)</strong> 1,5,5-Trimethylbicyclo[2.1.1]heptan-2-one</li>
<li><strong>(d)</strong> 1,7,7-Trimethylbicyclo[2.1.2]heptan-2-one</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (b).** Camphor is **1,7,7-trimethylbicyclo[2.2.1]heptan-2-one**.

The two bridgeheads are the carbons where all three bridges meet. Count only the carbons **in** each bridge, then write those counts largest first:

- each side of the ring is a $\mathrm{CH_2{-}CH_2}$ bridge: **2** and **2**
- the carbon that carries the two methyls is a bridge by itself: **1**

The bracket is **[2.2.1]**. Add the two bridgeheads: $2+2+1+2=7$, so the parent is heptane. Number from a bridgehead so the ketone gets C2. The one-carbon bridge is numbered last, so it is C7 and those two methyls are 7,7. The third methyl is on the C1 bridgehead.

- (a) uses the oxo prefix and the wrong methyl locants
- (c) and (d) change the cage to [2.1.1] or [2.1.2]

**Theory:** [Phase book p. 9.19, §13.2]({{ '/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-25/' | relative_url }}) — bicyclo[x.y.z], each number one bridge, largest first. The parent **bicyclo[2.2.1]heptane** is the example on [class notes typed p. 21]({{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/typed-page-21/' | relative_url }}).

</details>

**55.** The correct IUPAC name of the compound

<img src="{{ img }}p934-q55.svg" alt="Benzene with COOH and an ortho phenoxycarbonyl ester" class="booklet-struct" width="180" />

<ul class="pcm-opts-stack">
<li><strong>(a)</strong> 2-Phenoxycarbonylbenzenecarboxylic acid</li>
<li><strong>(b)</strong> Phenyl 2-carboxybenzenecarboxylate</li>
<li><strong>(c)</strong> 2-Benzoyloxybenzenecarboxylic acid</li>
<li><strong>(d)</strong> 2-Benzyloxycarbonylbenzenecarboxylic acid</li>
</ul>

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer (a).** The free acid is senior, so the parent is **benzenecarboxylic acid**. The ortho group is $\mathrm{PhO{-}C({=}O){-}}$, **phenoxycarbonyl**.

- (b) names the same molecule as a phenyl ester; the acid suffix is preferred
- (c) benzoyloxy is $\mathrm{PhC({=}O)O{-}}$ (oxygen on the first ring)
- (d) benzyloxycarbonyl needs a $\mathrm{CH_2}$ between the phenyl and the oxygen

</details>

**6.** Count the total number of $2^{\circ}$ and $3^{\circ}$ hydrogens in the following compounds and add the digits to give an answer from 0–9.

<img src="{{ img }}p934-q6.svg" alt="2,2,5,5-tetramethylheptane and 4-isopropyloctane" class="booklet-struct" width="270" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 9.**

Left, **2,2,5,5-tetramethylheptane**: three $\mathrm{CH_2}$ groups $\Rightarrow$ six $2^{\circ}$ H; no $3^{\circ}$ H. Subtotal **6**.

Right, **4-isopropyloctane**: five chain $\mathrm{CH_2}$ $\Rightarrow$ ten $2^{\circ}$ H; C4 and the isopropyl $\mathrm{CH}$ $\Rightarrow$ two $3^{\circ}$ H. Subtotal **12**.

$6+12=18$. Digits $1+8=\mathbf{9}$.

</details>

**7.** Count the number of heterocyclic compounds which contain 2 degrees of unsaturation.

<img src="{{ img }}p934-q7.svg" alt="Eight candidate rings: beta-lactone, dihydropyran, decahydroquinoline, aminodecalin, vinyloxirane, cyclohexene, oxane-acid, and a tricyclic amine" class="booklet-struct" width="260" />

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 5.** Keep a compound only if it has a ring heteroatom **and** $\mathrm{DU}=2$.

| Structure | Hetero? | DU | Keep? |
| --- | --- | --- | --- |
| oxetan-2-one | yes (O) | ring $+$ $\mathrm{C{=}O}$ $=2$ | yes |
| dihydropyran | yes (O) | ring $+$ one $\mathrm{C{=}C}$ $=2$ | yes |
| decahydroquinoline | yes (N) | two rings $=2$ | yes |
| aminodecalin | no ($\mathrm{NH_2}$ is a side chain) | 2 | no |
| 2-vinyloxirane | yes (O) | oxirane $+$ alkene $=2$ | yes |
| cyclohexene | no | 2 | no |
| oxane-$\mathrm{(CH_2)_3COOH}$ | yes (O) | ring $+$ $\mathrm{COOH}$ $=2$ | yes |
| tricyclic amine | yes (N) | three rings $=3$ | no |

</details>

**8.** In a compound named 2-ethanoyloxy-3-hexenedioic acid, how many carbon atoms have $\mathrm{sp^2}$ hybridisation?

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 5.**

$$\mathrm{HO_2C{-}CH(OAc){-}CH{=}CH{-}CH_2{-}CO_2H}$$

$\mathrm{sp^2}$: both carboxyl carbons, both alkene carbons, and the acetyl carbonyl. C2, C5 and the acetyl methyl are $\mathrm{sp^3}$.

</details>

**9.** How many different IUPAC names can be assigned to a compound with molecular formula $\mathrm{C_7H_8O}$ with a phenyl ring along its compounds?

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 5.** The phenyl-containing $\mathrm{C_7H_8O}$ isomers are **anisole**, **phenylmethanol**, and the three **cresols** ($o/m/p$).

</details>

**10.** How many $1^{\circ}$ carbon atoms will be present in the simplest hydrocarbon having two $3^{\circ}$ and one $2^{\circ}$ carbon atom?

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 4.** The simplest open-chain case is **2,4-dimethylpentane**, $\mathrm{(CH_3)_2CH{-}CH_2{-}CH(CH_3)_2}$: two $3^{\circ}$ carbons, one $2^{\circ}$ carbon, and **four** methyl carbons.

</details>

**11.** Count the correct options

| Principal functional group | Compound |
| --- | --- |
| aldehyde | <img src="{{ img }}p934-q11.svg" alt="Cyclohexanone with an ethoxycarbonyl group next to the ketone" class="booklet-struct" width="140" /> |

The rest of this table is on [typed p. 9.35]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/typed-page-41/' | relative_url }}).

<details class="pcm-intext-sol" markdown="1">
<summary>Solution</summary>

**Answer 6** (full table, this page $+$ 9.35).

This first row is **wrong**: the drawing is ethyl 2-oxocyclohexane-1-carboxylate (ketone $+$ ester), not an aldehyde. Ester outranks ketone; there is no $\mathrm{-CHO}$.

On 9.35 every row matches: the amide, the carboxylic acid, 4-(2-amino-4-hydroxycyclopentyl)cyclohex-2-enecarboxylic acid, cyclohexylidenemethanone, ethyl 4-acetylbenzoate, and 2-formyl-4-sulfobenzoic acid. Six correct rows in the whole table.

</details>

</div>

</div>

</div>

<footer class="booklet-page-foot">
  <span class="booklet-page-brand">IUPAC Nomenclature</span>
  <span class="booklet-page-num">9.34</span>
</footer>

</div>

---

[Scan p. 9.34]({{ '/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-40/' | relative_url }}) · [All typed]({{ '/class11/modulus/chemistry/phase3/phase-book/typed/' | relative_url }}) · [Phase-book hub]({{ '/class11/modulus/chemistry/phase3/phase-book/' | relative_url }})

<!-- typed 9.34 -->
