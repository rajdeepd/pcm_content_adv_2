"""Typed bodies for Basic Organic Chemistry class notes, pages 37 (22 Oct part) to 52."""

IMG = "/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/images/"


def fig(name, alt, width):
    return f'![{alt}]({IMG}{name}.svg){{: style="width:{width}px;max-width:100%;height:auto;display:block;margin:0.4rem 0;"}}'


def explain(title, body):
    return (
        '<details class="notebook-explain" markdown="1">\n'
        f"<summary>{title}</summary>\n"
        '<div class="notebook-explain-body" markdown="1">\n\n'
        + body.strip("\n")
        + '\n\n<p class="pcm-explain-source">Source — expands on class notes.</p>\n\n</div>\n</details>\n'
    )


def strip(color, heading, body):
    return (
        f'<div class="manuscript-strip manuscript-strip--{color}" markdown="1">\n\n'
        f"### ★ {heading} ★\n{{: .notebook-manuscript-heading}}\n\n"
        + body.strip("\n")
        + "\n\n</div>\n"
    )


def date(s):
    return f'<div class="notebook-date">{s}</div>\n'


P37_TAIL = date("22 Oct 2026") + "\n" + strip("teal", "Amine", r'''
**⑤** Amine: prefix **amino**, suffix **amine**.

| | Structure | Name |
| --- | --- | --- |
| $1^{\circ}$ amine | $\mathrm{R{-}NH_2}$ | alkanamine |
| $2^{\circ}$ amine | $\mathrm{R{-}NH{-}R'}$, and $\mathrm{R'}$ is the side chain | $N$-alkyl alkanamine |
| $3^{\circ}$ amine | $\mathrm{R{-}N(R')(R'')}$, both alkyls side chains | $N$-alkyl-$N$-alkyl alkanamine |

**Ex 1.** $\mathrm{CH_3{-}C(CH_3){=}CH{-}NH_2}$ is written as **2-methyl prop-1-enamine**.

**Ex 2.** $\mathrm{CH_3CH_2CH_2{-}NH{-}CH_2CH_3}$ is written as **N-ethyl propanamine**. The longer chain (three carbons) is the parent; the ethyl on nitrogen is the side chain.

''' + fig("p37-amine-examples", "Ex 1: bond-line 2-methyl prop-1-enamine, numbered 1 to 3 with NH2 on C1. Ex 2: N-ethyl propanamine, propyl chain numbered 1 to 3 on NH, ethyl on the other side", 493)) + "\n" + explain("Full IUPAC names for the two amines", r'''
<span class="ms-arrow">→</span> When the amine group sits on a chain with more than two carbons, the IUPAC name gives its locant.

<span class="ms-label-blue">Ex 1</span> The amine is on C1 and the double bond is between C1 and C2, so the full name is **2-methylprop-1-en-1-amine**. Note that this is an enamine: the $\mathrm{NH_2}$ is on a double-bonded carbon.

<span class="ms-label-teal">Ex 2</span> The full name is **N-ethylpropan-1-amine**. The capital-letter locant $N$ says the ethyl is on nitrogen, not on a carbon of the chain.
''')


LATE2 = {}

LATE2[38] = strip("blue", "Amine examples", r'''
**Ex 3.** A nitrogen carrying a cyclohexyl, a cyclopentyl and a cyclopropyl ring. The largest ring is the parent: **N-cyclopentyl-N-cyclopropyl cyclohexanamine**.

**Ex 4.** $\mathrm{CH_3{-}CH(Br){-}CH_2{-}CH_2{-}NH{-}CH_2CH_3}$ is written as **3-bromo-N-ethyl butanamine**.

''' + fig("p38-amines", "Ex 3: cyclohexane ring on N, with a cyclopentyl and a cyclopropyl ring also on N. Ex 4: four-carbon chain numbered 4 to 1 toward NH, Br on C3, ethyl on N", 585)) + "\n" + strip("teal", "Ether", r'''
**⑥** Ether: prefix **alkoxy**, suffix **NA** (an ether has no suffix).

$\mathrm{PC{-}R{-}O{-}R'}$: the principal chain is the larger alkyl; the smaller one, with the oxygen, is named as **alkoxy**.

**Naming format:** alkoxy alkane.

**(a)** $\mathrm{CH_3CH_2{-}O{-}CH_2CH_2CH_3}$ is **ethoxy propane**.

**(b)** $\mathrm{CH_2{=}CH{-}O{-}CH_2CH_2CH_3}$ is **propoxy ethene**.

''' + fig("p38-ethers", "(a) ethoxy propane, bond-line ethyl-O-propyl. (b) propoxy ethene, vinyl group C2=C1 on O, propyl on the other side", 427)) + "\n" + explain("Ether names, and the double bond in (b)", r'''
<span class="ms-label-blue">Full names</span> (a) is **1-ethoxypropane**: the ethoxy group is on C1 of propane. (b) is **propoxyethene** (also called propyl vinyl ether).

<span class="ms-label-teal">The double bond in (b)</span> In the notes the double line in (b) is drawn on the C1–O bond. Oxygen cannot carry a double bond to that carbon here, because it already has two single bonds (one to each side). The double bond belongs between the two carbons of the ethene: $\mathrm{C2{=}C1{-}O}$. The drawing above shows it that way.

<span class="ms-label-violet">Why alkoxy, not a suffix</span> In IUPAC priority, ethers rank below every group that has a suffix. They are always named as an alkoxy prefix on the larger chain.
''')

LATE2[39] = strip("blue", "Epoxide (cyclic ether)", r'''
**⑦** Epoxide: prefix **epoxy**.

Select the longest chain that **includes the carbons of the cyclic ether**. The locants tell which two carbons the oxygen bridges.

1. Three-membered ring of two carbons and an O: **1,2-epoxy ethane**.
2. Four-membered ring of three carbons and an O: **1,3-epoxy propane**.
3. Three-membered ring with a methyl outside the ring: **1,2-epoxy propane**.

''' + fig("p39-epoxides", "1,2-epoxy ethane (three-membered ring C1, C2, O); 1,3-epoxy propane (square ring C1, C2, C3, O); 1,2-epoxy propane (three-membered ring with C3 methyl outside)", 519) + r'''

The margin says **(Q-book)**.
''') + "\n" + strip("teal", "Acid halide", r'''
**⑧** Acid halide $\mathrm{R{-}C(=O){-}Cl}$: prefix **halocarbonyl**; suffix **oyl halide**, or **carbonyl halide** when the $\mathrm{C{=}O}$ carbon is not part of the principal chain.

**(a)** $\mathrm{CH_3CH_2{-}C(=O){-}Cl}$ is **propanoyl chloride**.

**(b)** A cyclohexene ring with $\mathrm{\cdot C(=O){-}Br}$ on it is **cyclohex-2-ene carbonyl bromide**. The $\mathrm{C{=}O}$ carbon is outside the ring, so it gets no number; ring numbering starts at the carbon that carries it.

''' + fig("p39-acid-halides", "(a) propanoyl chloride, C1 is the C=O carbon with Cl; (b) cyclohexene ring with C(=O)Br on ring carbon 1 and the double bond at C2", 417)) + "\n" + explain("Common names of the epoxides, and the full name of (b)", r'''
<span class="ms-label-blue">Epoxides</span> 1,2-epoxyethane is **oxirane** (ethylene oxide). 1,3-epoxypropane is **oxetane**. 1,2-epoxypropane is **methyloxirane** (propylene oxide).

<span class="ms-label-teal">Acid halide (b)</span> The full IUPAC name is **cyclohex-2-ene-1-carbonyl bromide**. The ring carbon bearing the $\mathrm{COBr}$ group is C1, and the double bond starts at C2.
''')

LATE2[40] = strip("blue", "Cyanide and isocyanide", r'''
**⑨**

| Group | Prefix | Suffix |
| --- | --- | --- |
| $\mathrm{-C{\equiv}N}$ (cyanide) | cyano | nitrile, or carbonitrile |
| $\mathrm{-N{\equiv}C}$ (isocyanide) | isocyano | isonitrile, or carbylamine |

**(a)** $\mathrm{CH_3CH_2{-}CN}$ is **propane nitrile**. The CN carbon is counted in the chain.

**(b)** $\mathrm{CH_3CH_2{-}NC}$ is written as **ethane iso nitrile**.

**(c)** $\mathrm{CH_3{-}CH(CN){-}CH_2CH_2{-}COOH}$ is **4-cyano pentanoic acid**. The acid is the boss, so CN becomes a prefix.

**(d)** $\mathrm{NC{-}CH_2CH_2{-}COOH}$ is **3-cyano propanoic acid**.

''' + fig("p40-nitriles", "(a) propane nitrile; (b) ethane iso nitrile; (c) 4-cyano pentanoic acid with CN up on C4; (d) 3-cyano propanoic acid", 776)) + "\n" + strip("teal", "Aldehyde", r'''
**⑩** Aldehyde $\mathrm{-CHO}$: prefix **oxo** (or **formyl**); suffix **al**, or **carbaldehyde**.

$\mathrm{H{-}CHO}$ is **methanal** (formaldehyde).

$\mathrm{CH_3{-}CHO}$ is **ethanal** (acetaldehyde).

''' + fig("p40-aldehydes", "H-C(=O)-H methanal, formaldehyde; CH3-CHO ethanal, acetaldehyde", 332)) + "\n" + explain("Isocyanide names, and oxo versus formyl", r'''
<span class="ms-label-blue">Isocyanide (b)</span> "Ethane isonitrile" is the form in the notes. The accepted names are **ethyl isocyanide** (common) and **isocyanoethane** (substitutive IUPAC). Ethyl carbylamine is the old name.

<span class="ms-label-teal">Oxo or formyl</span> When the CHO carbon is part of the principal chain, the prefix is **oxo** (the C is already counted, only the $\mathrm{=O}$ is added). When the CHO carbon is outside the chain, the whole group is **formyl**.
''')

LATE2[41] = date("23 Oct 2026") + "\n" + strip("blue", "Ketone", r'''
**⑪** Ketone: prefix **oxo** (older: keto); suffix **one**.

**(a)** $\mathrm{CH_3{-}CO{-}CH_2CH_2{-}COOH}$ is written as **4-keto pentanoic acid** ✱.

**(b)** A cyclohexene ring with two ring $\mathrm{C{=}O}$ groups: **cyclohex-4-ene-1,3-dione**.

**(c)** A cyclohexane ring with COOH, OH and a ring $\mathrm{C{=}O}$: **2-hydroxy-5-oxo cyclohexane carboxylic acid**.

''' + fig("p41-ketones", "(a) 4-keto pentanoic acid, marked with a star; (b) cyclohex-4-ene-1,3-dione with ring C=O at C1 and C3 and the double bond C4=C5; (c) cyclohexane with COOH on C1, OH on C2 and C=O at C5", 679)) + "\n" + strip("teal", "Alcohol", r'''
**⑫** Alcohol: prefix **hydroxy**; suffix **ol**.

**(a)** $\mathrm{HO{-}CH_2CH_2CH_2{-}CO{-}CH_3}$ is **5-hydroxy pentan-2-one**. The ketone outranks the alcohol.

**(b)** A carbon carrying OH and three cyclobutyl rings: **1,1,1-tricyclobutyl methanol**.

**(c)** A five-carbon chain with OH at both ends and a $\mathrm{CH_2CH_2OH}$ branch on C3: **3-(2-hydroxyethyl) pentane-1,5-diol**.

''' + fig("p41-alcohols", "(a) 5-hydroxy pentan-2-one; (b) a C with OH and three cyclobutyl rings; (c) pentane-1,5-diol with a 2-hydroxyethyl branch on C3", 649)) + "\n" + explain("Correcting 4-keto pentanoic acid, and the other names", r'''
<span class="ms-label-red">✱ (a)</span> **Keto** is not an IUPAC prefix. The correct name is **4-oxopentanoic acid** (common name levulinic acid).

<span class="ms-label-blue">(b)</span> Numbering gives the two $\mathrm{C{=}O}$ carbons the lowest locants (1 and 3), then the double bond the lowest possible (4). Hence cyclohex-4-ene-1,3-dione.

<span class="ms-label-teal">(c)</span> The carboxylic acid is the boss and its ring carbon is C1. The full name is **2-hydroxy-5-oxocyclohexane-1-carboxylic acid**.

<span class="ms-label-violet">(b) alcohol</span> Methanol has only one carbon, so the locants 1,1,1 are dropped in the IUPAC name: **tricyclobutylmethanol**.

<span class="ms-label-blue">(c) alcohol</span> The longest chain through both $\mathrm{CH_2OH}$ ends holds five carbons, so pentane-1,5-diol is the parent and the third OH sits on the 2-hydroxyethyl branch.
''')

LATE2[42] = strip("blue", "Nomenclature of benzene and its derivatives", r'''
The margin says **Refer (Q book) for extra theory**.

Benzene, $\mathrm{C_6H_6}$, is drawn as two **resonating structures** (canonical structures), each with alternating single and double bonds. The ring with a circle stands for both.

Removing one H from benzene gives the **phenyl** group, $\mathrm{C_6H_5{-}}$.

''' + fig("p42-benzene", "Two Kekulé structures of benzene with H on each carbon and a double-headed arrow; benzene C6H6 with one H circled, minus H gives phenyl C6H5-", 627)) + "\n" + explain("Resonance in benzene", r'''
<span class="ms-arrow">→</span> Neither Kekulé structure exists on its own. All six C–C bonds in benzene have the same length (139 pm), between a single (154 pm) and a double bond (134 pm). The real molecule is the **resonance hybrid**, which is why it is drawn with a circle inside the hexagon.

<span class="ms-label-blue">Phenyl versus benzyl</span> Phenyl is $\mathrm{C_6H_5{-}}$ (the ring itself is attached). Benzyl is $\mathrm{C_6H_5CH_2{-}}$ (attached through a $\mathrm{CH_2}$).
''')

LATE2[43] = strip("blue", "Allene and the allylic position", r'''
$\mathrm{CH_2{=}C{=}CH_2}$ is **allene** (IUPAC: propadiene).

In propene, $\mathrm{CH_3{-}CH{=}CH_2}$, the $\mathrm{CH_3}$ carbon next to the double bond is the **allylic position**.

''' + fig("p43-allene", "Allene H2C=C=CH2; propene CH3-CH=CH2 with the CH3 labelled allylic position", 358)) + "\n" + strip("teal", "Benzene derivatives", r'''
$\mathrm{C_6H_5{-}C(=O){-}OCH_3}$ is **methyl benzoate** (or methyl benzenecarboxylate).

$\mathrm{C_6H_5{-}C(=O){-}CH_3}$ is **phenylethanone** in IUPAC, or **acetophenone**.

''' + fig("p43-benzoyl", "Methyl benzoate, ring with C(=O)OCH3; phenylethanone (acetophenone), ring with C(=O)CH3", 464)) + "\n" + strip("violet", "Three of the same group", r'''
When three identical carbon groups hang on a three-carbon chain, the chain carbons are boxed as the parent and the groups take the **carbo** suffix.

**(i)** **propane-1,2,3-tricarbonitrile**

**(ii)** **propane-1,2,3-tricarboxylic acid**

''' + fig("p43-tri", "CH2-CH-CH2 boxed, each carrying CN: propane-1,2,3-tricarbonitrile; the same with COOH: propane-1,2,3-tricarboxylic acid", 574)) + "\n" + explain("Why the carbo- suffix here", r'''
<span class="ms-arrow">→</span> A chain can be numbered so that at most two ends carry a group whose carbon is counted in the chain. With **three** CN or COOH groups, the middle one cannot be a chain end. IUPAC then keeps all three group carbons out of the parent and uses **carbonitrile** and **carboxylic acid** for each.

<span class="ms-label-blue">Phenylethanone</span> The full IUPAC name is **1-phenylethan-1-one**; the locants are often dropped because there is only one possible position.
''')

LATE2[44] = date("24 Oct 2026") + "\n" + strip("blue", "Spiro compounds", r'''
Two rings joined through **one common carbon** (the spiro carbon).

**Ex 1.** A three-membered ring and a four-membered ring: **spiro[2.3]hexane**.

**Ex 2.** A six-membered ring and a four-membered ring: **spiro[3.5]nonane**.

''' + fig("p44-spiro-a", "Ex 1: triangle and square sharing a spiro carbon (red dot); Ex 2: hexagon and square sharing a spiro carbon", 345) + r'''

**Numbering.** Start in the **smaller ring** at a carbon next to the spiro carbon. Number round the smaller ring, then through the spiro carbon, and on into the larger ring.

**Ex 3.** Two six-membered rings: written as **spiro (5,5) undecane** ✱.

**Ex 4.** A four-membered and a five-membered ring with a double bond in the larger ring: written as **spiro (3,4) oct-6-ene** ✱.

''' + fig("p44-spiro-b", "Ex 3: two hexagons numbered 1 to 11 with spiro carbon 6; Ex 4: square numbered 1 to 3, spiro carbon 4, pentagon 5 to 8 with the double bond at C6=C7", 493)) + "\n" + strip("teal", "Tricarbaldehydes", r'''
**(i)** Three CHO on a three-carbon chain: **propane-1,2,3-tricarbaldehyde**.

**(ii)** Three CHO on a five-carbon chain (C1, C3, C5): **pentane-1,3,5-tricarbaldehyde**.

''' + fig("p44-tricarbaldehyde", "CH2-CH-CH2 each with CHO, propane-1,2,3-tricarbaldehyde; five-carbon chain with CHO on C1, C3 and C5, pentane-1,3,5-tricarbaldehyde", 594)) + "\n" + explain("Writing spiro names correctly", r'''
<span class="ms-arrow">→</span> The ring sizes go inside **square brackets**, separated by a **full stop**, and count only the carbons **other than** the spiro carbon, smaller ring first.

<span class="ms-label-red">✱ Ex 3</span> The correct form is **spiro[5.5]undecane** (5 + 5 + 1 = 11 carbons).

<span class="ms-label-red">✱ Ex 4</span> The correct form is **spiro[3.4]oct-6-ene** (3 + 4 + 1 = 8 carbons). The four-membered ring is C1–C3, the spiro carbon is C4, and the double bond in the five-membered ring gets locant 6.

<span class="ms-label-blue">Check Ex 2</span> A six-ring has 5 non-spiro carbons and a four-ring has 3. Smaller first: [3.5], total 3 + 5 + 1 = 9, nonane.
''')

LATE2[45] = date("27 Oct 2026") + "\n" + strip("blue", "Toluene", r'''
$\mathrm{C_6H_5{-}CH_3}$ is **methyl benzene** (toluene).

Removing hydrogens from the methyl carbon:

- minus 2H gives $\mathrm{C_6H_5{-}CH{=}}$, called **benzal** (benzylidene);
- minus 3H gives $\mathrm{C_6H_5{-}C{\equiv}}$, called **benzo** (benzylidyne).

''' + fig("p45-toluene", "Toluene; minus 2H gives C6H5-CH with two free bonds (benzal); minus 3H gives C6H5-C with three free bonds (benzo)", 406)) + "\n" + strip("teal", "Disubstituted benzene", r'''
The prefixes **o-** (ortho, 1,2), **m-** (meta, 1,3) and **p-** (para, 1,4) give the relative positions.

| Structure | Name |
| --- | --- |
| two $\mathrm{CH_3}$, 1,2 | o-xylene, or 1,2-dimethyl benzene |
| OH and $\mathrm{CH_3}$, 1,2 | 2-methyl benzenol, or 2-methyl phenol, or o-cresol |
| two $\mathrm{CH_3}$, 1,3 | 1,3-dimethyl benzene, or m-xylene |
| OH and $\mathrm{CH_3}$, 1,3 | 3-methyl benzol ✱, or 3-methyl phenol, or m-cresol |

''' + fig("p45-disubstituted", "o-xylene, o-cresol, m-xylene and m-cresol drawn as substituted benzene rings", 454)) + "\n" + explain("Benzyl, benzal, benzo, and the name benzol", r'''
<span class="ms-label-blue">The three groups from toluene</span>

| Hydrogens removed | Group | Name |
| --- | --- | --- |
| 1 | $\mathrm{C_6H_5CH_2{-}}$ | **benzyl** |
| 2 | $\mathrm{C_6H_5CH{=}}$ | benzal (benzylidene) |
| 3 | $\mathrm{C_6H_5C{\equiv}}$ | benzo (benzylidyne) |

<span class="ms-label-red">✱ 3-methyl benzol</span> **Benzol** is an old (German-derived) name for **benzene** itself, not for phenol. The OH compound is **3-methylphenol** (m-cresol).
''')

LATE2[46] = strip("blue", "More disubstituted benzenes", r'''
| Structure | Name |
| --- | --- |
| two $\mathrm{CH_3}$, 1,4 | 1,4-dimethyl benzene, p-xylene |
| OH and $\mathrm{CH_3}$, 1,4 | p-cresol, or 4-methyl phenol |
| two OH, 1,2 | benzene-1,2-diol, catechol |
| two OH, 1,3 | benzene-1,3-diol, resorcinol |
| two OH, 1,4 | benzene-1,4-diol, quinol |
| CHO and OH, 1,2 | 2-hydroxybenzenecarbaldehyde, or 2-hydroxybenzaldehyde, or salicylaldehyde |
| two COOH, 1,2 | benzene-1,2-dicarboxylic acid, phthalic acid |
| two COOH, 1,3 | benzene-1,3-dicarboxylic acid, isophthalic acid |

''' + fig("p46-derivatives", "p-xylene, p-cresol, catechol, resorcinol, quinol, salicylaldehyde, phthalic acid and isophthalic acid drawn as substituted benzene rings", 515)) + "\n" + explain("Quinol, and the H-bond in salicylaldehyde", r'''
<span class="ms-label-blue">Quinol</span> Benzene-1,4-diol is also called **hydroquinone**; it is oxidised to 1,4-benzoquinone.

<span class="ms-label-teal">Salicylaldehyde</span> The OH and CHO are next to each other, so the OH hydrogen bonds to the C=O oxygen **within the same molecule** (intramolecular H-bond). This makes salicylaldehyde more volatile than its 4-isomer, which can only H-bond between molecules.
''')

LATE2[47] = strip("blue", "Acids and trisubstituted benzenes", r'''
| Structure | Name |
| --- | --- |
| two COOH, 1,4 | benzene-1,4-dicarboxylic acid, terephthalic acid |
| COOH and $\mathrm{CH_3}$, 1,2 | 2-methyl benzoic acid, o-toluic acid |
| COOH and $\mathrm{CH_3}$, 1,3 | m-toluic acid |
| COOH and $\mathrm{CH_3}$, 1,4 | p-toluic acid |
| three $\mathrm{CH_3}$, 1,3,5 | mesitylene, 1,3,5-trimethyl benzene |
| $\mathrm{CH_3}$ with three $\mathrm{NO_2}$ | 2,4,6-trinitro toluene (TNT) |
| OH with three $\mathrm{NO_2}$ | 2,4,6-trinitro phenol, picric acid |

''' + fig("p47-derivatives", "Terephthalic acid, o-toluic, m-toluic and p-toluic acid, mesitylene, TNT and picric acid drawn as substituted benzene rings", 493)) + "\n" + explain("Systematic name of TNT", r'''
<span class="ms-arrow">→</span> In a benzene ring with no principal group, all substituents are prefixes and the lowest locant set wins, with ties broken alphabetically. For TNT that gives **2-methyl-1,3,5-trinitrobenzene**. The name 2,4,6-trinitrotoluene keeps toluene as the parent with $\mathrm{CH_3}$ on C1.

<span class="ms-label-blue">Picric acid</span> Phenol is a retained parent, so OH is C1 and the name **2,4,6-trinitrophenol** is correct. Three nitro groups pull electron density from the ring, which makes its OH much more acidic than phenol's; hence "acid".
''')

LATE2[48] = strip("blue", "Isomerism", r'''
**Isomers:** compounds with the **same molecular formula** but **different physical and/or chemical properties**.

**Classification**

- **Structural** (constitutional) isomers
  - chain
  - positional
  - functional (including ring–chain)
  - metamers
  - tautomers
- **Stereo** (spacial) isomers
  - confrontational ✱
  - configurational
    - geometrical
    - optical
''') + "\n" + explain("Conformational, and the two branches", r'''
<span class="ms-label-red">✱</span> The word is **conformational**. Conformational isomers (conformers) differ only by rotation about a single bond, such as the staggered and eclipsed forms of ethane.

<span class="ms-label-blue">Structural</span> The atoms are joined in a different order (different connectivity).

<span class="ms-label-teal">Stereo</span> Same connectivity, different arrangement in space. Configurational isomers can only interconvert by breaking a bond; conformers interconvert by rotation alone.
''')

LATE2[49] = strip("blue", "Structural isomers", r'''
**Structural isomers:** same molecular formula, different structural formula (different connectivity of atoms).
''') + "\n" + strip("teal", "Chain isomers", r'''
Chain isomers differ in the **length of the parent chain**. The functional group, the unsaturation and the substituent type must stay the same.

**$\mathrm{C_4H_{10}}$**

$$\mathrm{DoU} = \frac{2C + 2 + N - H - X}{2} = \frac{2(4) + 2 - 10}{2} = 0$$

So both isomers are saturated, open-chain alkanes.

''' + fig("p49-c4h10", "H3C-CH2-CH2-CH3 boxed as but; H3C-CH(CH3)-CH3 with the three-carbon chain boxed as prop", 232) + r'''

**(i)** butane (parent: but, four carbons)

**(ii)** 2-methylpropane (parent: prop, three carbons)
''')

LATE2[50] = strip("blue", "Chain isomers: more examples", r'''
**$\mathrm{C_4H_8O_2}$:** (a) **butanoic acid**; (b) **2-methylpropanoic acid**.

''' + fig("p50-acids", "(a) butanoic acid, bond-line; (b) 2-methylpropanoic acid, bond-line", 322) + r'''

**$\mathrm{C_4H_8}$:** (a) **but-1-ene**; (b) **2-methylpropene**.

''' + fig("p50-c4h8", "(a) but-1-ene; (b) 2-methylpropene", 263) + r'''

**$\mathrm{C_5H_{10}}$:** (a) **pent-2-ene**; (b) **3-methylbut-1-ene**.

''' + fig("p50-c5h10", "(a) pent-2-ene; (b) 3-methylbut-1-ene", 311)) + "\n" + strip("teal", "Same parent, different substituent", r'''
**$\mathrm{C_8H_{16}}$:** ethylcyclohexane and 1,2-dimethylcyclohexane.

''' + fig("p50-c8h16", "Ethylcyclohexane, circled; 1,2-dimethylcyclohexane", 333) + r'''

| | 2°P | 1°P | RW | 1°S | 2°S |
| --- | --- | --- | --- | --- | --- |
| (a) | ethyl | cyclo | hex | ane | — |
| (b) | 1,2-dimethyl | cyclo | hex | ane | — |

The written name of (a) is **1-ethyl cyclohexane**. Both have a six-carbon ring as parent; the substituent carbons are split differently (one ethyl versus two methyls).
''') + "\n" + explain("Ethylcyclohexane, and are these chain isomers?", r'''
<span class="ms-label-blue">Locant</span> A ring with only one substituent needs no locant: the name is just **ethylcyclohexane**.

<span class="ms-label-teal">Classification</span> Both compounds have the same parent (cyclohexane) and differ in how the two side-chain carbons are arranged (one $\mathrm{C_2}$ group or two $\mathrm{C_1}$ groups). This is a difference in the carbon skeleton, so they are counted as **chain isomers**. The rule on page 52 makes this precise.

<span class="ms-label-violet">Check $\mathrm{C_8H_{16}}$</span> DoU = (2·8 + 2 − 16)/2 = 1, which matches one ring and no double bond.
''')

LATE2[51] = strip("blue", "Positional isomers", r'''
**Positional isomers:** same parent chain and same functional group (or substituent, or multiple bond), but at a **different position** on the chain.

**$\mathrm{C_3H_6O}$** ✱: (a) **propan-1-ol**; (b) **propan-2-ol**.

| | RW | 1°S | 2°S |
| --- | --- | --- | --- |
| (a) | prop | ane | 1-ol |
| (b) | prop | ane | 2-ol |

**$\mathrm{C_4H_8}$:** (a) **but-1-ene**; (b) **but-2-ene**.

''' + fig("p51-positional", "Propan-1-ol, propan-2-ol, but-1-ene, but-2-ene in bond-line form", 661)) + "\n" + explain("The formula of propanol", r'''
<span class="ms-label-red">✱</span> Propanol is $\mathrm{CH_3CH_2CH_2OH}$: 3 C, 8 H, 1 O. The formula is **$\mathrm{C_3H_8O}$**, not $\mathrm{C_3H_6O}$. ($\mathrm{C_3H_6O}$ is the formula of propanal and propanone, used on page 52.)

<span class="ms-label-blue">Check with DoU</span> For $\mathrm{C_3H_8O}$: (2·3 + 2 − 8)/2 = 0, so no ring or π bond, as an alcohol needs.
''')

LATE2[52] = strip("blue", "Positional isomers in a ring", r'''
**$\mathrm{C_8H_{16}}$:** 1,2-, 1,3- and 1,4-dimethylcyclohexane.

''' + fig("p52-dimethyl", "1,2-, 1,3- and 1,4-dimethylcyclohexane with ring locants", 420) + r'''

**Note.** Let $x$ be the number of carbons in the parent chain and $y$ the number of carbon substituents.

- Same $x$ and same $y$: **positional isomers**.
- Different $x$ or different $y$: **chain isomers**.
''') + "\n" + strip("teal", "Functional isomers", r'''
**Functional isomers:** same molecular formula, **different functional group**.

**$\mathrm{C_3H_6O}$:** $\mathrm{CH_3{-}CO{-}CH_3}$ (ketone, **propanone**) and $\mathrm{CH_3CH_2{-}CHO}$ (aldehyde, **propanal**).

**$\mathrm{C_3H_6O_2}$:**

- (a) $\mathrm{CH_3CH_2{-}COOH}$, **propanoic acid**
- (b) $\mathrm{CH_3{-}COO{-}CH_3}$, **methyl ethanoate**
- (c) $\mathrm{H{-}COO{-}CH_2CH_3}$, **ethyl methanoate**

''' + fig("p52-functional", "Propanone (ketone) and propanal (aldehyde) with the functional groups circled; propanoic acid, methyl ethanoate and ethyl methanoate with the COOH or COO circled", 597)) + "\n" + explain("Acid versus ester, and metamers", r'''
<span class="ms-label-blue">(a) against (b), (c)</span> The acid and the esters have different functional groups, so they are functional isomers.

<span class="ms-label-teal">(b) against (c)</span> Both are esters with the same formula. They differ only in how the carbons are shared on the two sides of the $\mathrm{-COO{-}}$ group (methyl/ethanoate versus ethyl/methanoate). Isomers of this kind are **metamers**.

<span class="ms-label-violet">Applying the note to $\mathrm{C_8H_{16}}$</span> Ethylcyclohexane has $x = 6$, $y = 1$; 1,2-dimethylcyclohexane has $x = 6$, $y = 2$. Since $y$ differs, they are chain isomers. The three dimethylcyclohexanes all have $x = 6$, $y = 2$, so they are positional isomers.
''')
