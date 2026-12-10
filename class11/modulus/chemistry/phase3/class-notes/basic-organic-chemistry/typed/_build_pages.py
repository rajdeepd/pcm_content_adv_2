#!/usr/bin/env python3
"""One-shot authoring of the Basic Organic Chemistry typed pages. Safe to re-run before KaTeX bake."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry"

RANGES = [
    (1, 2, "history"),
    (3, 3, "bond-line"),
    (4, 5, "carbon-hydrogen"),
    (6, 8, "dou"),
    (9, 13, "functional-groups"),
    (14, 15, "classification"),
    (16, 18, "principal-chain"),
    (19, 22, "prefixes"),
    (23, 25, "suffixes"),
    (26, 26, "naming"),
    (27, 28, "common-names"),
    (29, 30, "vinyl-allyl"),
    (31, 32, "side-chains"),
    (33, 35, "acids"),
    (36, 37, "ester-amide"),
    (38, 40, "ether-nitrile-aldehyde"),
    (41, 41, "ketone-alcohol"),
    (42, 43, "benzene"),
    (44, 44, "spiro"),
    (45, 47, "benzene-derivatives"),
    (48, 52, "isomerism"),
]

def topic(n):
    for a, b, slug in RANGES:
        if a <= n <= b:
            return slug
    raise SystemExit(n)

BODIES = {}

BODIES[1] = r'''
<div class="notebook-date">29 Sept 2026</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Basic Organic Chemistry ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> John Jacob Berzelius, in the 1800s, divided chemistry into two parts.

| | Organic chemistry | Inorganic chemistry |
| --- | --- | --- |
| What it studied | Elements and compounds found in living matter, or that used to be living matter | Compounds present in non-living matter |
| Examples | Aspirin (a pain killer), found in willow bark | Fe, salts, Na |

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ According to Berzelius ★
{: .notebook-manuscript-heading}

- An organic compound is formed under the influence of a vital force (a mysterious force).
- An organic compound cannot be prepared in the laboratory.

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Friedrich Wöhler ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> **Father of organic chemistry.** In 1828 he made an organic compound in the laboratory: **urea**.

</div>
'''

BODIES[2] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Wöhler's preparation of urea ★
{: .notebook-manuscript-heading}

$$\mathrm{AgOCN + NH_4Cl \longrightarrow NH_4OCN + AgCl\downarrow}$$

The notes label $\mathrm{AgOCN}$ as silver cyanate ("thio" is struck out) and $\mathrm{NH_4Cl}$ as ammonium chloride. The product $\mathrm{NH_4OCN}$ is ammonium cyanate. $\downarrow$ means a precipitate.

![NH4OCN heated at 60 degrees C gives urea, NH2-C(=O)-NH2 with the O drawn above the carbon](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p2-urea.svg){: style="width:420px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ What this showed ★
{: .notebook-manuscript-heading}

1. An organic compound can be prepared in the laboratory.
2. **Isomerism.** Compounds having the same molecular formula but different structural formulae are called isomers.

<span class="ms-arrow">→</span> **Organic chemistry is the study of compounds of carbon.**

</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Representation of an organic compound ★
{: .notebook-manuscript-heading}

**① Bond-line formula**

- A $\mathrm{C{-}C}$ bond is drawn as a line.
- No $\mathrm{C{-}H}$ bond is drawn, and the carbon atom itself is not written.

</div>
'''

BODIES[3] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Bond-line examples ★
{: .notebook-manuscript-heading}

**(i)** $\mathrm{C_3H_8}$

Condensed form: $\mathrm{CH_3{-}CH_2{-}CH_3}$.

![Two bond-line drawings of propane: a horizontal stroke turning down to the right, and a horizontal stroke turning up to the right. Two strokes means three carbons. Both are marked as the bond-line formula.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p3-propane.svg){: style="width:420px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**(ii)** $\mathrm{C_2H_6}$ — condensed $\mathrm{CH_3{-}CH_3}$

![Bond-line formula of ethane: a single horizontal stroke](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p3-ethane.svg){: style="width:120px;max-width:100%;height:auto;display:block;margin:0.2rem 0 0.6rem;"}

**(iii)** $\mathrm{CH_3{-}CH_2{-}CH_2{-}CH_3}$

![Two bond-line drawings of butane. Each zigzag has three strokes, so four carbons.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p3-butane.svg){: style="width:460px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**(iv)** The same ring written both ways. On the left the atoms are shown; on the right only the bonds, with oxygen in the ring. The notes mark it "(double bonds)". The margin says to refer to the question book for the formula.

![Expanded formula with two double bonds and oxygen, beside the bond-line pentagon with oxygen at the bottom vertex](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p3-double-bonds.svg){: style="width:480px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
'''

BODIES[4] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Types of carbon ★
{: .notebook-manuscript-heading}

There are four types. A carbon is named by how many carbons are directly attached to it.

| | Name | Attached directly to |
| --- | --- | --- |
| ① | $1^{\circ}$ carbon, primary carbon (one-degree carbon) | one carbon, or none |
| ② | $2^{\circ}$ carbon, secondary carbon | two carbons |
| ③ | $3^{\circ}$ carbon, tertiary carbon | three carbons |
| ④ | $4^{\circ}$ carbon, quaternary carbon | four carbons |

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Examples ★
{: .notebook-manuscript-heading}

**(i)** $\mathrm{CH_3{-}CH_2{-}CH(CH_3){-}C(CH_3)_2{-}CH_3}$

![Each carbon marked by how many carbons are attached. End methyls are 1 degree, the CH2 is 2 degree, the CH is 3 degree, and the carbon carrying four carbons is 4 degree.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p4-carbons.svg){: style="width:520px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**(ii)** $\mathrm{CH_3{-}O{-}CH_3}$. Both carbons are $1^{\circ}$.

![Both carbons of CH3-O-CH3 marked 1 degree.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p4-ether.svg){: style="width:240px;max-width:100%;height:auto;display:block;margin:0.2rem 0 0.4rem;"}

</div>
'''

BODIES[5] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Types of hydrogen ★
{: .notebook-manuscript-heading}

| | Name | Where it sits |
| --- | --- | --- |
| ① | $1^{\circ}\mathrm{H}$, primary hydrogen | on a $1^{\circ}$ carbon |
| ② | $2^{\circ}\mathrm{H}$, secondary hydrogen | on a $2^{\circ}$ carbon |
| ③ | $3^{\circ}\mathrm{H}$, tertiary hydrogen | on a $3^{\circ}$ carbon |

<span class="ms-arrow">→</span> **Note.** A $4^{\circ}$ hydrogen does not exist. A quaternary carbon has no hydrogen left on it.

</div>

<div class="notebook-date">30 Sept</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ General formula ★
{: .notebook-manuscript-heading}

| Family | Formula | Condition |
| --- | --- | --- |
| ① Alkane | $\mathrm{C_nH_{2n+2}}$ | |
| ② Alkene | $\mathrm{C_nH_{2n}}$ | $n \ge 2$ |
| ③ Alkyne | $\mathrm{C_nH_{2n-2}}$ | $n \ge 2$ |

</div>
'''

BODIES[6] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Saturated and unsaturated ★
{: .notebook-manuscript-heading}

**① Saturated compound.** An open-chain organic compound which contains only single bonds. Example: an alkane, $\mathrm{C_nH_{2n+2}}$.

![Bond-line chain of single bonds, with Br on one carbon and Cl on the next.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p6-bromo-chloro.svg){: style="width:200px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**② Unsaturated compound.** An organic compound having a multiple bond (a double or a triple bond), or containing any ring. Examples: an alkene, $\mathrm{C_nH_{2n}}$, and an alkyne, $\mathrm{C_nH_{2n-2}}$.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Degree of unsaturation (DOU) ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> The number of hydrogen molecules ($\mathrm{H_2}$) required to convert an unsaturated compound into a saturated compound.

Example, $\mathrm{C_3H_6}$. One $\pi$ bond gives DOU $= 1$. A three-membered ring, with no $\pi$ bond, also gives DOU $= 1$.

![C3H6 drawn two ways: a double bond rising to the right then a single bond, with one pi bond and DOU 1, and a three-membered ring, with no pi bond and DOU 1.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p6-c3h6.svg){: style="width:460px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
'''

BODIES[7] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ What one unit of DOU is ★
{: .notebook-manuscript-heading}

<div class="notebook-yellow-box" markdown="1">

Loss of $2\mathrm{H}$ $= 1$ DOU

One $\pi$ bond $= 1$ DOU

One ring $= 1$ DOU

</div>

Example: $\mathrm{C_3H_4}$.

![Three drawings of C3H4. (i) a chain whose first bond is a triple bond. (ii) an open chain of two bonds meeting at a peak, both bonds double. (iii) a three-membered ring with the double bond along the base.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p7-c3h4.svg){: style="width:440px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

<span class="ms-arrow">→</span> **Note.** An alkane of three carbons is $\mathrm{C_3H_8}$. $\mathrm{C_3H_4}$ has four fewer hydrogens, so two molecules of $\mathrm{H_2}$ are missing and DOU $= 2$. The formula gives the same count: $(C+1) - \tfrac{1}{2}H = (3+1) - \tfrac{1}{2}(4) = 2$.

**(i)** The chain. The first bond is a triple bond, and a triple bond is two $\pi$ bonds. There is no ring, so DOU $= 2$.

**(ii)** An open chain of two bonds meeting at a peak, and both bonds are double ($\mathrm{CH_2{=}C{=}CH_2}$). Two $\pi$ bonds and no ring, so DOU $= 2$.

**(iii)** A three-membered ring with the double bond drawn along the base. One ring and one $\pi$ bond, so DOU $= 1 + 1 = 2$.

The three drawings use up the same two units in different ways.

</div>

<details class="notebook-explain" markdown="1">
<summary>The DOU formula explained</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> **What DOU counts.** The degree of unsaturation is the number of $\pi$ bonds plus the number of rings in a molecule.

<span class="ms-label-blue">Where the formula comes from</span> Start from a saturated alkane, $\mathrm{C}_n\mathrm{H}_{2n+2}$, which has no $\pi$ bonds and no rings. A saturated chain of $C$ carbons has exactly $H = 2C + 2$ hydrogens. If a molecule has fewer hydrogens than $2C + 2$, the missing hydrogens measure the unsaturation, and every 2 missing H is 1 DOU:

$$\mathrm{DOU} = \frac{(2C+2) - H}{2} = (C+1) - \frac{H}{2}$$

$$\boxed{\mathrm{DOU} = (C+1) - \tfrac{1}{2}H}$$

<span class="ms-label-teal">Applied to $\mathrm{C_3H_4}$</span> With $C = 3$ and $H = 4$:

$$\mathrm{DOU} = (3+1) - \tfrac{1}{2}(4) = 4 - 2 = 2$$

<span class="ms-label-violet">What DOU = 2 means</span> The three drawings above each use up the two units differently:

| Structure | Rings | $\pi$ bonds | DOU |
| --- | --- | --- | --- |
| (i) Propyne, $\mathrm{CH_3{-}C{\equiv}CH}$ | 0 | 2 (one triple bond) | **2** |
| (ii) Allene, $\mathrm{CH_2{=}C{=}CH_2}$ | 0 | 2 (two double bonds) | **2** |
| (iii) Cyclopropene | 1 | 1 (one double bond) | **2** |

All three have the same formula and the same DOU, but different arrangements.

<span class="ms-label-red">Quick memory rule</span> A saturated alkane has $2C + 2$ hydrogens. Every pair of missing H costs 1 DOU, and the formula just counts those missing pairs:

$$\mathrm{DOU} = \underbrace{(C+1)}_{\frac{2C+2}{2}} - \underbrace{\frac{H}{2}}_{\text{actual H pairs}}$$

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Two ways to count it ★
{: .notebook-manuscript-heading}

**If the structure is given**

<div class="notebook-yellow-box" markdown="1">

$\mathrm{DOU} = \text{number of }\pi\text{ bonds} + \text{number of rings}$

</div>

**If the molecular formula is given**

<div class="notebook-yellow-box" markdown="1">

$$\mathrm{DOU} = (C+1) - \tfrac{1}{2}(H + X - N)$$

</div>

- $C$ = number of carbon atoms
- $H$ = number of hydrogen atoms
- $X$ = number of halogen atoms
- $N$ = number of nitrogen atoms

</div>
'''

BODIES[8] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Rings, the other way ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> **Note.** The number of rings is the minimum number of bonds that must be broken to make the compound open-chain.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Count the $\sigma$ and $\pi$ bonds ★
{: .notebook-manuscript-heading}

Four structures, with the counts written beside them.

![Four structures. (i) a six-membered ring with a circle, a Kekule double bond, Ph and C triple-bond N, pi 8 and sigma 24. (ii) H2C=CH-CH=CH-CH3, pi 2 and sigma 12. (iii) two fused six-membered rings, pi 3 and sigma 23. (iv) a six-membered ring with a circle and a hydrogen on each carbon, pi 3 and sigma 12.](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p8-sigma-pi.svg){: style="width:520px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>

<details class="notebook-explain" markdown="1">
<summary>How to count the pi bonds</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> A $\pi$ bond is the extra bond in a multiple bond. Count them with this rule:

| What you see | $\pi$ bonds |
| --- | --- |
| One double bond ($\mathrm{C{=}C}$, $\mathrm{C{=}O}$) | **1** |
| One triple bond ($\mathrm{C{\equiv}C}$, $\mathrm{C{\equiv}N}$) | **2** |
| A circle in a six-membered ring (benzene / $\mathrm{Ph}$) | **3** |

The circle is shorthand for the three Kekulé double bonds of that ring. **Do not add the circle and a Kekulé line on the same ring** — that is one $\pi$ system, not two.

<span class="ms-label-blue">(i) $\pi = 8$</span> Three separate $\pi$ systems:

- the drawn ring's circle → **3**
- $\mathrm{Ph}$ is another benzene ring → **3**
- $\mathrm{C{\equiv}N}$ is a triple bond → **2**

$3 + 3 + 2 = 8$. The extra double-bond stroke on the right of the first ring is only one Kekulé form. It is already inside those 3.

<span class="ms-label-teal">(ii) $\pi = 2$</span> Open chain $\mathrm{H_2C{=}CH{-}CH{=}CH{-}CH_3}$. Two $\mathrm{C{=}C}$ double bonds, no ring, no triple bond → **2**.

<span class="ms-label-violet">(iii) $\pi = 3$</span> Two fused rings. Only the **left** ring has a circle, so only that ring is aromatic → **3**. The right ring has the circle scribbled out: it is saturated ($\mathrm{CH_2}$ groups), so it adds **0** $\pi$.

<span class="ms-label-red">(iv) $\pi = 3$</span> One six-membered ring with a circle and an H on each carbon: benzene → **3**.

The notes' $\pi$ numbers are “circle = 3, double = 1, triple = 2”, added up, with no double-counting of the same ring.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

<details class="notebook-explain" open markdown="1">
<summary>How to count the sigma bonds</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> **The rule.** Every join between two atoms is one $\sigma$ bond. A double bond is still one $\sigma$ (the second line is $\pi$). A triple bond is still one $\sigma$ (the other two lines are $\pi$). The circle in a ring does not add a $\sigma$ bond.

An open chain of $N$ atoms has $N - 1$ joins. Each ring is one extra join — the bond the ring note says you would break to open the chain. So

**$\sigma$ = (number of atoms) − 1 + (number of rings).**

<span class="ms-label-blue">(i) $\sigma = 24$</span> Drawn ring 6 C, phenyl 6 C, the C of CN, the N, four H on the drawn ring, five H on the phenyl: **23 atoms**. Two rings. $23 - 1 + 2 = 24$.

Joins, the same 24: drawn ring 6 C–C, plus 4 C–H, plus the bond to Ph, plus the bond to the CN carbon = **12**. Phenyl 6 C–C and 5 C–H = **11**. The $\mathrm{C{\equiv}N}$ triple bond contributes **1** $\sigma$. $12 + 11 + 1 = 24$.

<span class="ms-label-teal">(ii) $\sigma = 12$</span> $\mathrm{H_2C{=}CH{-}CH{=}CH{-}CH_3}$ is $\mathrm{C_5H_8}$: **13 atoms**, no ring. $13 - 1 = 12$.

Joins: eight C–H ($2 + 1 + 1 + 1 + 3$) and four C–C links along the chain. Each $\mathrm{C{=}C}$ still counts as one $\sigma$. $8 + 4 = 12$.

<span class="ms-label-violet">(iii) $\sigma = 23$</span> Ten carbons and twelve hydrogens: four H on the aromatic ring and eight H on the four $\mathrm{CH_2}$ groups. **22 atoms**, two rings. $22 - 1 + 2 = 23$.

Joins: two six-membered rings share one edge, so the C–C $\sigma$ bonds are $6 + 6 - 1 = 11$. Twelve C–H bonds. $11 + 12 = 23$. The right ring is saturated, so it adds $\sigma$ bonds and no $\pi$ bonds.

<span class="ms-label-red">(iv) $\sigma = 12$</span> Benzene: six carbons and six hydrogens, **12 atoms**, one ring. $12 - 1 + 1 = 12$. The same count is 6 C–C plus 6 C–H.

<p class="pcm-explain-source">Source — expands on class notes. The sheet writes 24, 12, 23, 12.</p>

</div>
</details>

<details class="notebook-explain" markdown="1">
<summary>Number of rings = bonds to break</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> **The note.** The number of rings is the minimum number of bonds that must be broken to make the compound open-chain.

A ring is a closed loop of atoms. Opening it takes **at least one cut** in that loop:

- 1 ring → break 1 bond → open chain
- 2 rings → break 2 bonds → open chain

That is why a ring contributes **1 DOU**, the same as one $\pi$ bond, but for a different reason.

<span class="ms-label-blue">On the four structures</span>

**(i)** A six-membered ring with a $\mathrm{Ph}$ and a $\mathrm{C{\equiv}N}$. The notes write $\pi = 8$ and $\sigma = 24$.

- the drawn ring is one ring
- $\mathrm{Ph}$ is a benzene ring: 1 ring and 3 $\pi$ bonds
- $\mathrm{C{\equiv}N}$ is 2 $\pi$ bonds, and adds no ring

Two rings, so **two bonds** must be broken to make an open chain. The eight $\pi$ bonds are counted separately.

**(ii)** An open-chain diene. The notes write $\pi = 2$ and $\sigma = 12$.

- already open-chain, so **zero** bonds to break
- the 2 DOU are only the two double bonds

**(iii)** Two fused six-membered rings. The notes write $\pi = 3$ and $\sigma = 23$.

- two rings sharing an edge
- the shortest way to open both is **two cuts**

![Two fused six-membered rings with the shared bond marked cut 1 and a base bond marked cut 2](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p8-rings-cut.svg){: style="width:320px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**(iv)** A six-membered ring with a circle, and a hydrogen on each carbon. The notes write $\pi = 3$ and $\sigma = 12$.

- one ring, so **one bond** opens it
- the three $\pi$ bonds are the circle (the Kekulé double bonds)

<span class="ms-label-red">The key insight</span>

| Structural feature | DOU | Bonds to break to open |
| --- | --- | --- |
| One $\pi$ bond (double bond) | 1 | 0 (already open) |
| One triple bond | 2 | 0 (already open) |
| **One ring** | **1** | **1** |
| Two fused rings | 2 | 2 |

A ring and a $\pi$ bond both add 1 DOU. The ring's unit is the one snip that opens it.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>
'''

BODIES[9] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Functional group ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> The segment of an organic compound which is responsible for the chemical properties of the compound.

Example. The hydrocarbon chain is the part behind the physical properties. The carboxyl group is the part behind the chemical properties.

![CH3-CH2-CH2 braced as physical properties, and the carboxyl group, with oxygen double-bonded above the carbon, marked as chemical properties](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-example.svg){: style="width:460px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ The list, 1 to 4 ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-list" markdown="1">
<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**① Carboxylic acid.** Formic acid, $\mathrm{HCOOH}$, is this shape with H in place of R; the notes label it **ant acid**. Acetic acid is the one drawn with $\mathrm{CH_3}$.

![Carboxylic acid: R-C with a double bond up to oxygen and OH to the right, and acetic acid in the same shape](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-carboxylic.svg){: style="width:400px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{COOH}$ · $R\mathrm{COOH}$

Formic $\mathrm{HCOOH}$ · acetic $\mathrm{CH_3COOH}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on carboxylic acid</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The general shape is $R{-}\mathrm{C}(=O){-}OH$.

<span class="ms-label-blue">Formic acid</span> $\mathrm{HCOOH}$ — R is replaced by H. The notes call it **ant acid**.

<span class="ms-label-teal">Acetic acid</span> $\mathrm{CH_3COOH}$ — R is $\mathrm{CH_3}$. This is the structure drawn next to ①.

The first figure on the page is the same carboxyl: $\mathrm{CH_3{-}CH_2{-}CH_2}$ is marked physical properties; $-\mathrm{COOH}$ on the right is marked chemical properties.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**② Sulphonic acid.**

![Sulphonic acid: sulfur with a double bond up to oxygen, a double bond down to oxygen, and OH, and the methyl example](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-sulphonic.svg){: style="width:400px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{SO_3H}$ · $R\mathrm{SO_3H}$

S with two $\mathrm{S{=}O}$ and one $-\mathrm{OH}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on sulphonic acid</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-label-red">Stronger acid</span> than a carboxylic acid.

The notes draw the methyl example $\mathrm{CH_3SO_3H}$. A common named example is benzene sulphonic acid, $\mathrm{C_6H_5SO_3H}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**③ Acid anhydride.**

![Acid anhydride: two carbonyls joined through oxygen, each with a double bond up to oxygen](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-anhydride.svg){: style="width:280px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

Example (the line runs off the edge of the page):

![CH3-C(=O)-O-C(=O)- running off the page](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-anhydride-example.svg){: style="width:260px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{CO}{-}O{-}\mathrm{CO}R^{\prime}$

Two acids, lose water

</div>

<details class="notebook-explain" markdown="1">
<summary>More on acid anhydride</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Two acyl groups joined by an oxygen: $R{-}\mathrm{C}(=O){-}O{-}\mathrm{C}(=O){-}R^{\prime}$.

<span class="ms-label-blue">The cutoff example</span> The notes draw $\mathrm{CH_3{-}C}(=O){-}O{-}\mathrm{C}(=O){-}$ and the line runs off the page. Completing it gives acetic anhydride, $(\mathrm{CH_3CO})_2\mathrm{O}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**④ Ester.**

![Ester: carbon double-bonded up to oxygen, then single-bonded to oxygen and R prime](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-ester.svg){: style="width:220px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

Example:

![CH3-C(=O)-O-CH3](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p9-ester-example.svg){: style="width:200px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{COO}-$ · $R\mathrm{COO}R^{\prime}$

Acid + alcohol, lose water

</div>

<details class="notebook-explain" markdown="1">
<summary>More on ester, and the four together</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $R{-}\mathrm{C}(=O){-}O{-}R^{\prime}$. Formed from a carboxylic acid and an alcohol, with loss of water.

The notes draw $\mathrm{CH_3COOCH_3}$ (methyl acetate); the right end is short on the scan. A common named example is ethyl acetate, $\mathrm{CH_3COOC_2H_5}$.

<span class="ms-label-violet">The four together</span>

| # | Group | General formula | Key feature |
| --- | --- | --- | --- |
| ① | Carboxylic acid | $R\mathrm{COOH}$ | $-\mathrm{OH}$ on the carbonyl |
| ② | Sulphonic acid | $R\mathrm{SO_3H}$ | S with two $\mathrm{S{=}O}$ and one $-\mathrm{OH}$ |
| ③ | Acid anhydride | $R\mathrm{CO}{-}O{-}\mathrm{CO}R^{\prime}$ | Two carbonyls bridged by O |
| ④ | Ester | $R\mathrm{COO}R^{\prime}$ | Carbonyl + ether oxygen |

All four are related to carboxylic acids. ③ and ④ are derived from ① by reaction with another molecule.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
</div>
'''

BODIES[10] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ The list, 5 to 12 ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑤ Acid halide.**

![Acid halide: carbon double-bonded up to oxygen and single-bonded to X, and CH3-C(=O)-Cl](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-halide.svg){: style="width:340px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{COX}$ · $R\mathrm{COX}$

X = F, Cl, Br, I

</div>

<details class="notebook-explain" markdown="1">
<summary>More on acid halide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> An acyl group joined to a halogen: $R{-}\mathrm{C}(=O){-}X$.

The notes draw acetyl chloride, $\mathrm{CH_3COCl}$. Also called an acid chloride when $X = \mathrm{Cl}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑥ Acid amide.**

![Amide: carbon double-bonded up to oxygen and single-bonded to NH2, and the methyl example](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-amide.svg){: style="width:400px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{CONH_2}$ · $R\mathrm{CONH_2}$

Carbonyl + $\mathrm{NH_2}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on acid amide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $R{-}\mathrm{C}(=O){-}\mathrm{NH_2}$. The notes draw the methyl example $\mathrm{CH_3CONH_2}$ (acetamide).

Page 12 splits this into $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ amides and counts them as different functional groups.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑦ Cyanide.**

![Cyanide: carbon triple-bonded to nitrogen, and CH3-C≡N](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-cyanide.svg){: style="width:360px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{CN}$ · $R\mathrm{C{\equiv}N}$

C of the triple bond on R

</div>

<details class="notebook-explain" markdown="1">
<summary>More on cyanide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Also called a nitrile. The notes draw $\mathrm{CH_3C{\equiv}N}$.

<span class="ms-label-red">The trap</span> Cyanide is $R{-}\mathrm{C{\equiv}N}$. Isocyanide (⑧) is $R{-}\mathrm{N{\equiv}C}$ — the atom joined to R is N, not C.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑧ Isocyanide.**

![Isocyanide: nitrogen triple-bonded to carbon, and CH3-N≡C](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-isocyanide.svg){: style="width:360px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{NC}$ · $R\mathrm{N{\equiv}C}$

N of the triple bond on R

</div>

<details class="notebook-explain" markdown="1">
<summary>More on isocyanide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The notes draw $\mathrm{CH_3N{\equiv}C}$. Also called an isonitrile.

R is attached to nitrogen. That is the only difference from cyanide.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑨ Aldehyde.**

![Aldehyde: carbon double-bonded up to oxygen and single-bonded to hydrogen, and the methyl example](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-aldehyde.svg){: style="width:320px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{CHO}$ · $R\mathrm{CHO}$

H on the carbonyl

</div>

<details class="notebook-explain" markdown="1">
<summary>More on aldehyde</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $R{-}\mathrm{C}(=O){-}H$. The notes draw the methyl example $\mathrm{CH_3CHO}$ (acetaldehyde).

<span class="ms-label-red">The trap</span> A ketone (⑩) has two carbon groups on the carbonyl and no H on that carbon.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑩ Ketone.**

![Ketone: carbon double-bonded up to oxygen between two groups, a bond-line V with oxygen on top, and a zigzag with oxygen double-bonded down](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-ketone.svg){: style="width:420px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{COR}^{\prime}$

Two alkyls on the carbonyl

</div>

<details class="notebook-explain" markdown="1">
<summary>More on ketone</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $R{-}\mathrm{C}(=O){-}R^{\prime}$. The notes draw the general shape, then a bond-line V, then a zigzag with the oxygen double-bonded on one carbon.

Those three drawings are the same group: a carbonyl between two carbons.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑪ Alcohol.** Methanol is drawn beside the general shape.

![Alcohol: R-OH and CH3-OH](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-alcohol.svg){: style="width:240px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{OH}$

Methanol $\mathrm{CH_3OH}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on alcohol</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The $\mathrm{OH}$ is on carbon. Page 13 splits $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ alcohols but still counts them as the **same** functional group.

Thiol (⑫) is the sulphur analogue: $R{-}\mathrm{SH}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑫ Thiol.**

![Thiol: R-SH](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p10-thiol.svg){: style="width:110px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{SH}$

S analogue of alcohol

</div>

<details class="notebook-explain" markdown="1">
<summary>More on thiol</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Also called a mercaptan. Replace the O of an alcohol with S.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[11] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ The list, 13 to 15 ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑬ Amine.** $\mathrm{R{-}NH_2}$. Example $\mathrm{CH_3NH_2}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{NH_2}$

N on one alkyl

</div>

<details class="notebook-explain" markdown="1">
<summary>More on amine</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> This row is the primary amine. Page 12 splits $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ amines and counts them as **different** functional groups.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑭ Ether.** $\mathrm{R{-}O{-}R'}$. Example $\mathrm{CH_3{-}O{-}CH_3}$ with the condition $\mathrm{R' \ne H}$, $\mathrm{R \ne H}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}O{-}R^{\prime}$

$R, R^{\prime} \ne \mathrm{H}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on ether</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-label-red">The condition</span> If either side is H, the group is an alcohol, not an ether. Dimethyl ether is $\mathrm{CH_3OCH_3}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑮ Thioether.** $\mathrm{R{-}S{-}R}$. Example $\mathrm{CH_3{-}S{-}CH_3}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}S{-}R$

S analogue of ether

</div>

<details class="notebook-explain" markdown="1">
<summary>More on thioether</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Also called a sulphide. Replace the O of an ether with S. The notes draw $\mathrm{CH_3SCH_3}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>

<div class="notebook-date">11 Oct</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ The list, 16 to 21 ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑯ Halogen.** $\mathrm{X = F, Cl, Br, I}$. Example $\mathrm{CH_3Cl}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}X$

$X = \mathrm{F, Cl, Br, I}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on halogen</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> An alkyl halide. The notes give $\mathrm{CH_3Cl}$. This is not the same as an acid halide (⑤), where the halogen is on a carbonyl.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑰ Nitro.** $\mathrm{R{-}NO_2}$. Example $\mathrm{CH_3NO_2}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{NO_2}$

N attached to R

</div>

<details class="notebook-explain" markdown="1">
<summary>More on nitro</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The notes draw $\mathrm{CH_3NO_2}$.

<span class="ms-label-red">The trap</span> Nitro is $R{-}\mathrm{NO_2}$ (N on R). Nitrito (⑱) is $R{-}O{-}N{=}O$ (O on R). Nitroso (⑲) is $R{-}\mathrm{NO}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑱ Nitrito.** $\mathrm{R{-}O{-}N{=}O}$. Example $\mathrm{CH_3ONO}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}O{-}N{=}O$

O between R and N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on nitrito</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The notes draw $\mathrm{CH_3ONO}$. Same atoms as a nitro group, different attachment: here oxygen sits between R and nitrogen.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑲ Nitroso.** $\mathrm{R{-}NO}$. Example $\mathrm{CH_3NO}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{NO}$

One oxygen on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on nitroso</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The notes draw $\mathrm{CH_3NO}$. Nitro has two oxygens ($\mathrm{NO_2}$); nitroso has one ($\mathrm{NO}$).

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑳ Azide.** $\mathrm{R{-}N_3}$ (the notes write $\mathrm{R{-}(N{\equiv}N)}$). Example $\mathrm{CH_3N_3}$ (the notes write $\mathrm{CH_3{-}N_2}$).

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{N_3}$

Notes: $R{-}(N{\equiv}N)$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on azide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The usual formula is $R{-}\mathrm{N_3}$. The notes sketch it as $R{-}(N{\equiv}N)$ and the example as $\mathrm{CH_3{-}N_2}$ — a shortened drawing of the same three-nitrogen chain.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**㉑ Oxime.** $\mathrm{RCH{=}N{-}OH}$. Example $\mathrm{CH_3CH{=}N{-}OH}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{CH{=}NOH}$

$\mathrm{C{=}N}$ with $\mathrm{OH}$ on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on oxime</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The notes draw $\mathrm{CH_3CH{=}NOH}$. An oxime is the $\mathrm{C{=}N{-}OH}$ group; page 12’s imine is $\mathrm{C{=}NH}$ without that $\mathrm{OH}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[12] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ ㉒ Imine, then the amines ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**㉒ Imine** $\mathrm{RR'C{=}NH}$: R and R′ on a carbon double-bonded to NH. Example $\mathrm{(CH_3)_2C{=}NH}$.

![Imine: R and R prime on a carbon double-bonded to NH, and the example with two CH3 groups on that carbon](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p12-imine.svg){: style="width:330px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$RR^{\prime}\mathrm{C{=}NH}$

No $\mathrm{OH}$ on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on imine</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Carbon double-bonded to nitrogen. The notes draw $\mathrm{(CH_3)_2C{=}NH}$.

<span class="ms-label-red">The trap</span> An oxime (㉑) is $\mathrm{C{=}N{-}OH}$. An imine is $\mathrm{C{=}NH}$ — no $\mathrm{OH}$ on that nitrogen.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

**Types of amine** ($\mathrm{-NH_2}$ and its replacements)

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**①** $1^{\circ}$ amine. $\mathrm{R{-}NH_2}$. The nitrogen is attached to one alkyl group.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R{-}\mathrm{NH_2}$

N on **one** alkyl

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 1° amine</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Count alkyl groups on nitrogen, not on the carbon that carries the nitrogen.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**②** $2^{\circ}$ amine. $\mathrm{R_2NH}$. The nitrogen is attached to two alkyl groups.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R_2\mathrm{NH}$

N on **two** alkyls

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 2° amine</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> One H remains on nitrogen. The notes draw $R{-}N{-}H$ with $R^{\prime}$ hanging below.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**③** $3^{\circ}$ amine. $\mathrm{R_3N}$. The nitrogen is attached to three alkyl groups.

![Primary amine R-NH2. Secondary amine R-N-H with R prime hanging below the nitrogen. Tertiary amine R-N-R double prime with R prime hanging below the nitrogen](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p12-amines.svg){: style="width:470px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R_3\mathrm{N}$

N on **three** alkyls

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 3° amine</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> No H on nitrogen. The notes draw $R{-}N{-}R^{\prime\prime}$ with $R^{\prime}$ hanging below.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**Note.** $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ amines are counted as different functional groups.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$1^{\circ}$, $2^{\circ}$, $3^{\circ}$

**Different** functional groups

</div>

<details class="notebook-explain" markdown="1">
<summary>More on the amine note</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-label-red">Opposite of alcohols</span> Page 13 says $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ alcohols are the **same** functional group. For amines the notes count each class separately.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Types of amide ★
{: .notebook-manuscript-heading}

The group is $\mathrm{-CONH_2}$.

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**①** $1^{\circ}$ amide. $\mathrm{RCONH_2}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{CONH_2}$

Two H on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 1° amide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $R{-}\mathrm{C}(=O){-}\mathrm{NH_2}$. Count alkyl groups on the **amide nitrogen**, not on the carbonyl carbon.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**②** $2^{\circ}$ amide. $\mathrm{RCONHR'}$.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{CONHR}^{\prime}$

One H on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 2° amide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> One alkyl has replaced one H of $\mathrm{NH_2}$. The notes draw $R{-}\mathrm{C}(=O){-}\mathrm{NH}{-}R^{\prime}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**③** $3^{\circ}$ amide. $\mathrm{RCONR'R''}$.

![Primary amide R-C(=O)-NH2. Secondary amide R-C(=O)-NH-R prime. Tertiary amide R-C(=O)-N with R prime and R double prime forking off the nitrogen](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p12-amides.svg){: style="width:500px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$R\mathrm{CON}R^{\prime}R^{\prime\prime}$

No H on N

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 3° amide</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Both hydrogens of $\mathrm{NH_2}$ are replaced. The notes draw the nitrogen forking to $R^{\prime}$ and $R^{\prime\prime}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**Note.** $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ amides are counted as different functional groups.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$1^{\circ}$, $2^{\circ}$, $3^{\circ}$

**Different** functional groups

</div>

<details class="notebook-explain" markdown="1">
<summary>More on the amide note</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Same rule as amines on this page. Alcohols on page 13 are the opposite: all three classes stay one functional group.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[13] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Types of alcohol ($\mathrm{-OH}$) ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**①** $1^{\circ}$ alcohol: the $\mathrm{OH}$ is on a $1^{\circ}$ carbon.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$1^{\circ}$ alcohol

$\mathrm{OH}$ on a $1^{\circ}$ carbon

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 1° alcohol</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The **type** of an alcohol is the type of carbon that holds $-\mathrm{OH}$.

Recall the carbons first:

- $1^{\circ}$ carbon — attached to **1** other carbon
- $2^{\circ}$ carbon — attached to **2** other carbons
- $3^{\circ}$ carbon — attached to **3** other carbons

$1^{\circ}$ alcohol: $\mathrm{CH_3{-}CH_2{-}OH}$. The $\mathrm{OH}$ sits on $\mathrm{CH_2}$, which has only one other carbon.

Methanol $\mathrm{CH_3OH}$ is also counted $1^{\circ}$.

![1 degree CH3CH2OH, 2 degree CH3CHOHCH3, 3 degree C(OH)(CH3)3](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p13-explain-degrees.svg){: style="width:100%;max-width:100%;height:auto;display:block;margin:0.35rem 0;"}

<span class="ms-label-red">The trap</span> Amine class is counted on **nitrogen**. Alcohol class is counted on the **carbon** that holds $\mathrm{OH}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**②** $2^{\circ}$ alcohol: the $\mathrm{OH}$ is on a $2^{\circ}$ carbon.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$2^{\circ}$ alcohol

$\mathrm{OH}$ on a $2^{\circ}$ carbon

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 2° alcohol</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Example $\mathrm{CH_3{-}CH(OH){-}CH_3}$. The $\mathrm{OH}$ sits on a $\mathrm{CH}$ attached to **two** other carbons.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**③** $3^{\circ}$ alcohol: the $\mathrm{OH}$ is on a $3^{\circ}$ carbon.

A chain carrying three $\mathrm{OH}$ groups is drawn as the example.

![Bond-line chain carrying three OH groups: one on the end carbon, one on a CH in the middle, and one on a carbon that also carries two methyl branches](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p13-alcohol-example.svg){: style="width:230px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$3^{\circ}$ alcohol

$\mathrm{OH}$ on a $3^{\circ}$ carbon

</div>

<details class="notebook-explain" markdown="1">
<summary>More on 3° alcohol</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Example $\mathrm{(CH_3)_3C{-}OH}$. The $\mathrm{OH}$ sits on a carbon attached to **three** other carbons.

The scan chain is $\mathrm{HO{-}CH_2{-}CH(OH){-}C(OH)(CH_3){-}CH_3}$. Read each $-\mathrm{OH}$:

- bottom-left $\mathrm{CH_2OH}$ — 1 other C — **$1^{\circ}$**
- middle $\mathrm{CH(OH)}$ — 2 other C — **$2^{\circ}$**
- right $\mathrm{C(OH)(CH_3)}$ — 3 other C — **$3^{\circ}$**

All three types sit in the **same molecule**.

![The three-OH chain with 1 degree, 2 degree and 3 degree locants](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p13-explain-three-oh.svg){: style="width:280px;max-width:100%;height:auto;display:block;margin:0.35rem 0;"}

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Two notes ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**(i)** $1^{\circ}$, $2^{\circ}$ and $3^{\circ}$ alcohols are the **same** functional group. This is the opposite of what the notes say for amines and amides.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$1^{\circ}$, $2^{\circ}$, $3^{\circ}$

**Same** functional group

</div>

<details class="notebook-explain" markdown="1">
<summary>More on note (i)</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> All three still contain $-\mathrm{OH}$ on a carbon. Degree changes **reactivity** (oxidation), not the identity of the group.

<span class="ms-label-red">Opposite of page 12</span> $1^{\circ}$, $2^{\circ}$, $3^{\circ}$ amines are **different** functional groups: the nitrogen itself changes ($\mathrm{NH_2}$ vs $\mathrm{NH}$ vs $\mathrm{N}$). Alcohols stay one group $(-\mathrm{OH})$ whether the carbon is $1^{\circ}$, $2^{\circ}$ or $3^{\circ}$.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**(ii)** An aliphatic alcohol and an aromatic alcohol are different functional groups. Aromatic here means the $\mathrm{OH}$ is attached directly to the benzene ring. Two rings are drawn: one with $\mathrm{OH}$ on the ring, labelled aromatic alcohol, and one with $\mathrm{CH_2OH}$ on the ring, labelled aliphatic alcohol.

![Benzene ring with OH directly on a ring carbon, labelled aromatic alcohol, and benzene ring with CH2-OH, labelled aliphatic alcohol](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p13-aromatic-aliphatic.svg){: style="width:390px;max-width:100%;height:auto;display:block;margin:0.3rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

Aromatic: $\mathrm{OH}$ on the ring

Aliphatic: $\mathrm{CH_2OH}$

</div>

<details class="notebook-explain" markdown="1">
<summary>More on note (ii)</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> This is a JEE split, not a $1^{\circ}/2^{\circ}/3^{\circ}$ split.

- **Aromatic alcohol** — $\mathrm{OH}$ on a ring carbon. Example: phenol $\mathrm{C_6H_5OH}$.
- **Aliphatic alcohol** — $\mathrm{OH}$ on $\mathrm{CH_2}$, not the ring. Example: benzyl alcohol $\mathrm{C_6H_5CH_2OH}$.

<button type="button" class="booklet-figure-zoom-btn" aria-label="Open full view of aromatic versus aliphatic alcohol">
<img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p13-explain-aro-ali.svg" alt="Phenol, OH on the ring, versus benzyl alcohol, CH2OH" style="width:360px;max-width:100%;height:auto;display:block;margin:0.35rem 0;" />
</button>
<p class="booklet-figure-zoom-hint">Click to enlarge</p>

They are **different functional groups**. Phenol ($\mathrm{ArOH}$) is **much more acidic** than benzyl alcohol ($\mathrm{ROH}$), because the phenoxide ion is resonance-stabilised.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[14] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Multiple bonds are their own functional groups ★
{: .notebook-manuscript-heading}

**(iii)** A double bond ($\mathrm{C{=}C}$) and a triple bond ($\mathrm{C{\equiv}C}$) are also counted as different functional groups.

| | Alkane | Alkene | Alcohol |
| --- | --- | --- | --- |
| Formula | $\mathrm{C_nH_{2n+2}}$ | $\mathrm{C_nH_{2n}}$ | $\mathrm{C_nH_{2n+1}OH}$ (or $\mathrm{C_nH_{2n+2}O}$) |
| | $\mathrm{CH_4}$ | $\mathrm{C_2H_4}$ | $\mathrm{CH_3OH}$ |
| | $\mathrm{C_2H_6}$ | $\mathrm{C_3H_6}$ | $\mathrm{C_2H_5OH}$ |
| | $\mathrm{C_3H_8}$ | $\mathrm{C_4H_8}$ | $\mathrm{C_3H_7OH}$ |

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Homologous series ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> A series of compounds represented by the same general formula and having the same functional group.

For any homologous series:

1. It can be represented by one general formula.
2. Two adjacent members differ by a $\mathrm{CH_2}$ group.
3. They must have the same functional group.
4. They have the same chemical properties, but …

</div>
'''

BODIES[15] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

… **different physical properties.**

### ★ Classification of organic compounds ★
{: .notebook-manuscript-heading}

![Tree: organic compounds split into open chain (acyclic) and closed chain (cyclic). Open chain splits into saturated and unsaturated. Closed chain splits into aliphatic and aromatic, each split into homocyclic and heterocyclic. Under the aliphatic pair a pentagon is drawn for homocyclic and a triangle with O marked on it for heterocyclic](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p15-classification.svg){: style="width:720px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

The notes write **aliphatic** for the cyclic branch that is usually called alicyclic. Under it they draw a pentagon for homocyclic and a triangle with O marked on it for heterocyclic.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

- **Homocyclic compound.** A compound in which the complete ring is formed by carbon atoms.
- **Heterocyclic compound.** A compound in which the ring also contains other atoms.

</div>
'''

BODIES[16] = r'''
<div class="notebook-date">3 Oct</div>

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ Nomenclature ★
{: .notebook-manuscript-heading}

<span class="ms-arrow">→</span> **IUPAC.** The notes split a name into three branches, and two of those split again:

![Nomenclature splits into prefix, word root and suffix; prefix into 2° and 1° prefix, suffix into 1° and 2° suffix](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p16-nomenclature-tree.svg){: style="width:440px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

<div class="notebook-yellow-box" markdown="1">

Name $= 2^{\circ}$ prefix $+ 1^{\circ}$ prefix $+$ word root $+ 1^{\circ}$ suffix $+ 2^{\circ}$ suffix

</div>

In any name of an organic compound, a maximum of **five terms** can appear.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Choosing the principal chain ★
{: .notebook-manuscript-heading}

**①** A chain is the principal chain if it is the longest chain with the highest number of **F > M > S**:

![F > M > S: main functional group (BOSS), then multiple bond, then side chain or substituent; the first is the priority order](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p16-fms.svg){: style="width:420px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

On the left the whole molecule is drawn with its principal chain circled. On the right that ten-carbon chain is redrawn on its own; it is chosen because it is the longest.

![A branched molecule with its long chain circled, and the ten-carbon chain with two C=O groups redrawn alone, labelled is chosen coz longest](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p16-principal-chain.svg){: style="width:480px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
'''

BODIES[17] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

**②** For a hydrocarbon (an alkane) the longest chain is always the principal chain.

**③** If more than one longest chain is present, the longest chain with the greater number of substituents is the principal chain. Two drawings: the chain that picks up more branches is ticked.

![Branched skeleton with two five-carbon chains circled. The straight horizontal chain is crossed out; the chain that bends down through the branch, picking up two substituents, is ticked. The same skeleton is redrawn on the right and ticked](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p17-longest-chain.svg){: style="width:500px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Numbering the principal chain ★
{: .notebook-manuscript-heading}

**①** Number the principal chain so that the main functional group (the boss) gets the lowest number. Follow **F > M > S**.

Example: a chain carrying both $\mathrm{OH}$ and a carbonyl. Numbering from the carbonyl end (written below the chain) is ticked: the carbonyl carbon is C-2 and the OH carbon is C-4. Numbering from the OH end (written above) is crossed out.

![Five-carbon zigzag with OH up on the second carbon and C=O up on the fourth. Numbering from the OH end, written above, is crossed out. Numbering from the carbonyl end, written below, is ticked](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p17-numbering.svg){: style="width:290px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
'''

BODIES[18] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

**②** Numbering runs from one end of the chain to the other.

**Note.** When any of these is the main functional group, the carbon of that group is C-1:

$\mathrm{-OH}$, $\mathrm{-COOR}$, $\mathrm{-COX}$, $\mathrm{-CONH_2}$, $\mathrm{-CN}$, $\mathrm{-CHO}$.

</div>

<div class="notebook-date">6 Oct</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ ③ Least locant rule ★
{: .notebook-manuscript-heading}

A chain with $\mathrm{Br}$, $\mathrm{Cl}$ and $\mathrm{I}$. Compare the two directions, taking the lowest number first:

![Seven-carbon zigzag chain with Br up on the second carbon, I down on the third and Cl down on the fifth. Numbers 1 to 7 left to right sit above the carbons; numbers 7 to 1 right to left sit below them](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p18-least-locant.svg){: style="width:440px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

The numbers above each carbon run left to right; the numbers below run right to left. Under the chain the notes write **(Bromine should get least)**.

| Direction | Locants | |
| --- | --- | --- |
| left to right | 2, 5, 3 | kept — bromine gets the lower number |
| right to left | 6, 3, 5 | rejected |

A second case, where the first locant ties:

| Direction | Locants | |
| --- | --- | --- |
| left to right | 2, 2, 6 | |
| right to left | 2, 2, 4 | kept, because 4 is the lower number |

</div>
'''

BODIES[19] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

**④** If the same locant is obtained from both sides, use alphabetical order.

The columns of the table are headed $\mathrm{Br}$, $\mathrm{Cl}$ and $\mathrm{I}$:

| Direction | Locants | |
| --- | --- | --- |
| left to right | 2, 3, 4 | kept |
| right to left | 4, 3, 2 | rejected |

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ The $2^{\circ}$ prefix ★
{: .notebook-manuscript-heading}

The name, written out again: $2^{\circ}$ prefix $+ 1^{\circ}$ prefix $+$ word root $+ 1^{\circ}$ suffix $+ 2^{\circ}$ suffix.

The $2^{\circ}$ prefix is used for a **side chain or a substituent**. A chain with $\mathrm{Br}$ and $\mathrm{Cl}$ is numbered both ways; left to right is ticked.

![A six-carbon zigzag with Br and two Cl substituents and a methyl, numbered 1 to 6 from both ends; left to right is ticked, right to left crossed](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p19-numbering.svg){: style="width:360px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

- Halogen as a side chain: prefix **bromo**, **chloro**, **iodo**.
- An alkyl group $\mathrm{-R}$: $\mathrm{-CH_3}$ is **methyl**, $\mathrm{-C_2H_5}$ is **ethyl**.

</div>
'''

BODIES[20] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

- An alkoxy group $\mathrm{-OR}$: $\mathrm{-OCH_3}$ is **methoxy**, $\mathrm{-OCH_2CH_3}$ is **ethoxy**.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{OR}$

methyl $\to$ **methoxy**

</div>

<details class="notebook-explain" markdown="1">
<summary>More on alkoxy</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> An alkoxy group is $-\mathrm{OR}$ (oxygen + alkyl). Take the alkyl name and add **-oxy**.

- $-\mathrm{OCH_3}$ — **methoxy** (methyl + oxy)
- $-\mathrm{OCH_2CH_3}$ — **ethoxy** (ethyl + oxy)
- $-\mathrm{OCH_2CH_2CH_3}$ — propoxy

<span class="ms-label-teal">Memory</span> Drop the “yl” of methyl / ethyl, then add “oxy”.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

- $\mathrm{NO_2}$ is **nitro**.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$-\mathrm{NO_2}$

**nitro**

</div>

<details class="notebook-explain" markdown="1">
<summary>More on nitro</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $-\mathrm{NO_2}$ is always **nitro**. Fixed name — no methoxy-style variation.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

<span class="ms-arrow">→</span> If no substituent is present, the $2^{\circ}$ prefix does not appear in the name.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

No substituent

No $2^{\circ}$ prefix

</div>

<details class="notebook-explain" markdown="1">
<summary>More on a missing 2° prefix</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The parent chain name is used alone. Write a locant such as “2-” only when something actually sits at that carbon.

Example: $\mathrm{CH_3CH_2CH_3}$ is **propane**, not “2-propane”.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Writing the $2^{\circ}$ prefix ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

1. Always in alphabetical order.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

Alphabetical

chloro before methyl

</div>

<details class="notebook-explain" markdown="1">
<summary>More on rule ①</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The $2^{\circ}$ prefixes are written in alphabetical order of the substituent **names**.

Chloro and methyl: write **chloro** before **methyl** (c before m).

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

2. Always with its position.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

Every group

needs its locant

</div>

<details class="notebook-explain" markdown="1">
<summary>More on rule ②</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Every substituent carries its **locant** (position number): $\mathrm{2{-}chloro}$, $\mathrm{3{-}methyl}$, …

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

3. The same substituent more than once:

| How many | Prefix |
| --- | --- |
| twice | di |
| thrice | tri |
| four | tetra |
| five | penta |

Example: **3,5-dichloro…**

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

twice **di** · thrice **tri**

**3,5-dichloro**

</div>

<details class="notebook-explain" markdown="1">
<summary>More on rule ③</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Repeat the same group? Use a multiplying prefix:

- twice — **di**
- thrice — **tri**
- four — **tetra**
- five — **penta**

The scan example $3,5$-dichloro means chloro at carbons 3 and 5.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

4. If the same substituent occurs more than once, give the position of each of them.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

List **every**

position

</div>

<details class="notebook-explain" markdown="1">
<summary>More on rule ④</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> $3,5$-dichloro means chloro at **both** C-3 **and** C-5. Write every locant. Do not write only “dichloro” and drop the numbers.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

5. While alphabetising, **di, tri and tetra are ignored**.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

Ignore di / tri / tetra

when alphabetising

</div>

<details class="notebook-explain" markdown="1">
<summary>More on rule ⑤</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> Strip the multiplying prefix first, then alphabetise:

- “dimethyl” $\to$ **m**ethyl
- “trichloro” $\to$ **c**hloro

So trichloro comes **before** dimethyl (c before m).

<span class="ms-label-teal">Together</span> chloro at C2, methyl at C4 and C6 $\to$ **2-chloro-4,6-dimethyl…**

- **c**hloro before **m**ethyl (di ignored)
- both 4 and 6 listed
- “di” because methyl appears twice

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[21] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

**⑥** If the name of the side chain itself already contains di, tri or tetra, repeating that side chain uses a different set:

| How many | Use |
| --- | --- |
| twice | bis |
| thrice | tris |
| four | tetrakis |
| five | pentakis |

Example drawn: a chain with a $\mathrm{CHCl_2}$ branch at C-2 and another at C-3, named **2,3-bis(dichloromethyl)**.

![A zigzag chain with a CHCl2 group up at C-2 and another down at C-3, labelled 2,3 bis dichloromethyl](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p21-bis.svg){: style="width:300px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

Open chain

No $1^{\circ}$ prefix

</div>

<details class="notebook-explain" markdown="1">
<summary>More on the bis example</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The drawn chain is **acyclic**. Its $1^{\circ}$ prefix is **none** — the name starts with the substituent prefixes: **2,3-bis(dichloromethyl)…**

bis / tris / tetrakis replace di / tri / tetra when the side-chain name already contains di, tri or tetra. Here each branch is dichloromethyl, so two of them are **bis**(dichloromethyl).

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ The $1^{\circ}$ prefix ★
{: .notebook-manuscript-heading}

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

It tells the nature of the principal chain.

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

$1^{\circ}$ prefix

= skeleton type

</div>

<details class="notebook-explain" markdown="1">
<summary>More on the 1° prefix</summary>
<div class="notebook-explain-body" markdown="1">

<span class="ms-arrow">→</span> The $1^{\circ}$ prefix is the first piece of an IUPAC name. It tells **what kind of skeleton** the principal chain has — not the substituents, and not the functional group.

A full name is built as:

$1^{\circ}$ prefix (chain type) $+$ $2^{\circ}$ prefix(es) (substituents) $+$ word root (carbon count) $+$ suffix (functional group)

Example: **cyclo** · **hex** · **ane**

- **cyclo** — ring ($1^{\circ}$ prefix)
- **hex** — 6 carbons (root)
- **ane** — no extra functional group (suffix)

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

<div class="pcm-fg-row" markdown="1">
<div class="pcm-fg-concept" markdown="1">

| Principal chain | $1^{\circ}$ prefix |
| --- | --- |
| acyclic | none |
| cyclic | cyclo |
| bicyclic | bicyclo |
| spiro | spiro |

</div>
<div class="pcm-fg-aside" markdown="1">

<div class="notebook-yellow-box" markdown="1">

none · cyclo

bicyclo · spiro

</div>

<details class="notebook-explain" markdown="1">
<summary>More on the four cases</summary>
<div class="notebook-explain-body" markdown="1">

- **Acyclic** (open chain) — no $1^{\circ}$ prefix. Example: hexane. Silence itself is the signal.
- **Cyclic** (one ring) — **cyclo**. Example: cyclohexane.
- **Bicyclic** (two fused or bridged rings) — **bicyclo**. Example: bicyclo[2.2.1]heptane.
- **Spiro** (two rings sharing one atom) — **spiro**. Example: spiro[4.5]decane.

The $1^{\circ}$ prefix only describes the **shape of the skeleton**. The page-21 bis example is open-chain, so it gets none.

<p class="pcm-explain-source">Source — expands on class notes.</p>

</div>
</details>

</div>
</div>

</div>
'''

BODIES[22] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

**① Spiro.** A compound in which at least two rings have exactly one carbon in common. Two drawings: a triangle joined to a four-membered ring at one atom, and two four-membered rings joined at one atom.

![Spiro compounds: a triangle and a square sharing one corner, and two squares sharing one corner](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p22-spiro.svg){: style="width:380px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

**② Bicyclic.** A compound in which two rings have at least two carbons in common. Two drawings: two fused six-membered rings, and a bridged system.

![Bicyclic compounds: two fused hexagons, and a bridged bicyclic ring](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p22-bicyclic.svg){: style="width:380px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Word root ★
{: .notebook-manuscript-heading}

It gives the number of carbon atoms in the principal chain (the main chain).

| Carbons | Root | Carbons | Root |
| ---: | --- | ---: | --- |
| 1 | meth | 8 | oct |
| 2 | eth | 9 | non |
| 3 | prop | 10 | dec |
| 4 | but | 11 | undec |
| 5 | pent | 12 | dodec |
| 6 | hex | 13 | tridec |
| 7 | hept | 14 | tetradec |

</div>
'''

BODIES[23] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ The $1^{\circ}$ suffix ★
{: .notebook-manuscript-heading}

It gives the nature of the carbon–carbon bond in the principal chain.

- Every $\mathrm{C{-}C}$ bond single → **ane**
- Any one $\mathrm{C{=}C}$ bond → **ene**
- Any one $\mathrm{C{\equiv}C}$ bond → **yne**

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ Notes ★
{: .notebook-manuscript-heading}

1. More than one multiple bond: use di, tri, and so on.
2. The $1^{\circ}$ suffix is always written with its position.
3. The $1^{\circ}$ suffix is written in alphabetical order.
4. If the suffix contains di, tri, and so on, an extra **a** is added to the word root, as in hexa and penta.
5. If the $2^{\circ}$ suffix starts with a vowel, the final **e** of the $1^{\circ}$ suffix is dropped.

</div>
'''

BODIES[24] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ The $2^{\circ}$ suffix ★
{: .notebook-manuscript-heading}

It is used for the main functional group, the boss, present in the compound.

A chain is drawn with $\mathrm{OH}$, $\mathrm{CHO}$, a ketone $\mathrm{C{=}O}$ and $\mathrm{COOH}$ on it.

![Six-carbon zigzag with OH up on C2, CHO down on C3, C=O up on C4 and COOH at the end](/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/p24-chain.svg){: style="width:400px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}

In any compound, every functional group except the main one acts as a substituent.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

| | Functional group | Prefix | Suffix |
| --- | --- | --- | --- |
| ① | Carboxylic acid ($\mathrm{COOH}$) | carboxy | oic acid, carboxylic acid |
| ② | Sulphonic acid ($\mathrm{-SO_3H}$) | sulpho | sulphonic acid |
| ③ | Acid anhydride | — | oic anhydride, or carboxylic anhydride |
| ④ | Ester ($\mathrm{-C(=O)OR}$) | on the chain: alkoxy carbonyl; off the chain: alkanoyloxy | oate |
| ⑤ | Acid halide ($\mathrm{-C(=O)-X}$) | halo carbonyl | oyl halide, or carbonyl halide |
| ⑥ | Acid amide ($\mathrm{-C(=O)-NH_2}$) | carbonyl amide | amide, or carboxamide |

The prefix written for the amide is "carbonyl amide", as in the notes.

</div>
'''

BODIES[25] = r'''
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### ★ The same table, continued ★
{: .notebook-manuscript-heading}

| | Functional group | Prefix | Suffix |
| --- | --- | --- | --- |
| ⑦ | Cyanide ($\mathrm{-C{\equiv}N}$) | cyano | nitrile, or carbonitrile |
| ⑧ | Isocyanide ($\mathrm{-N{\equiv}C}$) | isocyano | isonitrile |
| ⑨ | Aldehyde ($\mathrm{-CHO}$) | formyl, or oxo | al, or carbaldehyde |
| ⑩ | Ketone ($\mathrm{-C(=O)-}$) | keto, or oxo | one |
| ⑪ | Alcohol ($\mathrm{-OH}$) | hydroxy | ol |
| ⑫ | Thiol ($\mathrm{-SH}$) | mercapto | thiol |
| ⑬ | Amine ($\mathrm{-NH_2}$) | amino | amine |
| ⑭ | Ether ($\mathrm{-OR}$) | alkoxy | — |
| ⑮ | Halogen ($\mathrm{-X}$) | halo | — |
| ⑯ | Nitro ($\mathrm{-NO_2}$) | nitro | — |

A dash in the suffix column means that group is never the boss: it is always named as a prefix.

</div>
'''

DESCS = {
1: "Berzelius, vital force, and Wöhler — booklet class notes p. 1",
2: "Urea from ammonium cyanate, isomerism, start of bond-line — p. 2",
3: "Bond-line drawings for C3H8, C2H6 and butane — p. 3",
4: "Primary, secondary, tertiary and quaternary carbon — p. 4",
5: "Types of hydrogen and the alkane, alkene, alkyne formulae — p. 5",
6: "Saturated and unsaturated compounds, and what DOU counts — p. 6",
7: "DOU from a structure and from a molecular formula — p. 7",
8: "Rings as bonds to break, and four sigma/pi counts — p. 8",
9: "What a functional group is, acids to esters — p. 9",
10: "Functional groups from acid halide to thiol — p. 10",
11: "Functional groups from amine to oxime — p. 11",
12: "Imine, and the types of amine and amide — p. 12",
13: "Primary, secondary and tertiary alcohols — p. 13",
14: "Multiple bonds as functional groups, and a homologous series — p. 14",
15: "Open chain, closed chain, homo- and heterocyclic — p. 15",
16: "The five terms of an IUPAC name, and the principal chain — p. 16",
17: "Which longest chain, and numbering toward the boss — p. 17",
18: "Carbon 1 for the main group, and the least locant rule — p. 18",
19: "Alphabetical order, and the secondary prefix — p. 19",
20: "Alkoxy and nitro, and di, tri, tetra — p. 20",
21: "bis and tris, and the primary prefix — p. 21",
22: "Spiro and bicyclic compounds, and the word root — p. 22",
23: "ane, ene, yne, and the five notes on the primary suffix — p. 23",
24: "The secondary suffix: carboxylic acid through amide — p. 24",
25: "The secondary suffix: cyanide through nitro — p. 25",
26: "Solved bond-line names, and alkyl, alkenyl, alkynyl — p. 26",
27: "Iso: a methyl on carbon 2, and isopropyl — p. 27",
28: "Neo: two methyls on carbon 2 — p. 28",
29: "n-butyl, sec-butyl, tert-butyl, and the vinyl position — p. 29",
30: "The allyl position, vinylic alcohol and allylic alcohol — p. 30",
31: "Naming a side chain: yl, numbering from the principal chain — p. 31",
32: "Ylene and ylidene, and priority for the principal chain — p. 32",
33: "Carboxylic acids, common and IUPAC, oxalic to heptanedioic — p. 33",
34: "Maleic, fumaric, cyclic acids, and acid anhydrides — p. 34",
35: "Anhydride examples, opened back to the acids — p. 35",
36: "Esters and amides: prefix, suffix, and the naming format — p. 36",
37: "Functional-group carbons outside the chain, and naming amines — p. 37",
38: "Amine examples, and ethers named as alkoxy alkanes — p. 38",
39: "Epoxides and acid halides — p. 39",
40: "Nitriles, isocyanides and aldehydes — p. 40",
41: "Ketones and alcohols: oxo, one, hydroxy, ol — p. 41",
42: "Benzene: resonating structures and the phenyl group — p. 42",
43: "Allene, methyl benzoate, acetophenone, tricarbonitrile — p. 43",
44: "Spiro compounds and tricarbaldehydes — p. 44",
45: "Toluene, benzal and benzo, xylenes and cresols — p. 45",
46: "p-xylene, cresol, the benzenediols and phthalic acids — p. 46",
47: "Terephthalic and toluic acids, mesitylene, TNT, picric acid — p. 47",
48: "Isomerism: structural and stereo classification — p. 48",
49: "Structural and chain isomers, C4H10 — p. 49",
50: "Chain isomers of C4H8, C5H10, C4H8O2 and C8H16 — p. 50",
51: "Positional isomers: propanols and butenes — p. 51",
52: "Dimethylcyclohexanes, and functional isomers — p. 52",
}

from bodies_late import LATE_BODIES
BODIES.update(LATE_BODIES)
from bodies_late2 import LATE2, P37_TAIL
BODIES[37] = BODIES[37].rstrip("\n") + "\n\n" + P37_TAIL
BODIES.update(LATE2)

def page(n):
    slug = topic(n)
    toggle = ""
    if BODIES[n].count('class="notebook-explain"') >= 2:
        toggle = (
            '{% include pcm_explain_all_toggle.html label="Explain" '
            'note="The yellow boxes expand the class notes on this page; they are not part of the original handwritten notes." %}\n\n'
        )
    return f"""---
layout: default
title: "Typed p. {n}"
notes_page: {n}
notes_topic: {slug}
parent: Typed pages
grand_parent: Basic Organic Chemistry Class Notes
description: "{DESCS[n]}"
mathjax: true
nav_exclude: true
---
""" + "{% include pcm_chem_classnotes_typed_nav.html page=" + str(n) + ' total=63 title="Basic Organic Chemistry Class Notes" base="' + BASE + '" topic="' + slug + '" typed_start=1 typed_end=52' + (' next_href="' + BASE + '/typed/typed-page-57/" next_label="p. 57 →"' if n == 52 else '') + ' %}\n\n' + toggle + '<div class="pcm-classnotes-pad" markdown="1">\n\n' + BODIES[n].strip("\n") + "\n\n</div>\n"

def main():
    import sys
    pages = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else list(range(1, 53))
    missing = [n for n in pages if n not in BODIES]
    if missing:
        raise SystemExit(f"missing bodies: {missing}")
    for n in pages:
        (ROOT / f"typed-page-{n}.md").write_text(page(n))
    print("wrote", len(pages))

if __name__ == "__main__":
    main()
