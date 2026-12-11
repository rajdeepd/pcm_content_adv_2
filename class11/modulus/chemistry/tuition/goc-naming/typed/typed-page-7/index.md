---
layout: default
title: "Typed p. 7"
notes_page: 7
parent: Typed pages
grand_parent: "22 Oct 2026 — GOC Naming: Isomerism"
description: "E–Z naming and the Cahn–Ingold–Prelog steps"
mathjax: true
nav_exclude: true
---

{% include pcm_chem_tuition_typed_nav.html page=7 total=24 title="22 Oct 2026 — GOC Naming: Isomerism" base="/class11/modulus/chemistry/tuition/goc-naming" img_root="/pcm_content_adv_2/class11/modulus/chemistry/tuition/goc-naming/scans/page-" ext="jpg" %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### ★ E and Z naming ★
{: .notebook-manuscript-heading}

![Z and E alkenes from which side the two priority-1 groups lie on](/pcm_content_adv_2/class11/modulus/chemistry/tuition/goc-naming/typed/images/p7-ez.svg){: style="width:560px;max-width:100%;height:auto;display:block;margin:0.4rem 0 0.8rem;"}

Heading in red: **E &amp; Z naming**, for **unsymmetrical alkenes**.

**C.I.P. rule** — written as the **Chan–Ingold–Prelog rule**, then three steps:

1. Identify the double bond.
2. Assign priority as per the attached atom's mass.
3. Same priority, same side: **Z**. Opposite side: **E**.

</div>

<div class="notebook-yellow-box" markdown="1">

**Phase book — the Cahn–Ingold–Prelog (CIP) rules, explained step by step.** The booklet spells the names **Cahn–Ingold–Prelog** and lists five rules in one line each. Below is what each rule means and how to use it.

**First, the big idea.** A double bond has two carbons. Each carbon carries two groups. Look at **one carbon at a time** and ask: which of its two groups is senior (priority 1)? Do the same for the other carbon. Then look only at those two priority-1 groups:

- same side of the double bond: **Z** (German *zusammen*, together);
- opposite sides: **E** (German *entgegen*, opposite).

You never compare a group on the left carbon with a group on the right carbon. Each carbon is a separate contest.

**Rule I — look at the atom directly attached.** The atom with the higher **atomic number** wins.

Order to remember: $\mathrm{I}$ (53) $>$ $\mathrm{Br}$ (35) $>$ $\mathrm{Cl}$ (17) $>$ $\mathrm{S}$ (16) $>$ $\mathrm{F}$ (9) $>$ $\mathrm{O}$ (8) $>$ $\mathrm{N}$ (7) $>$ $\mathrm{C}$ (6) $>$ $\mathrm{H}$ (1).

- $\mathrm{-Cl}$ vs $\mathrm{-CH_3}$: the attached atoms are Cl (17) and C (6). Chlorine wins.
- $\mathrm{-OH}$ vs $\mathrm{-CH_2CH_3}$: O (8) beats C (6). OH wins, even though ethyl (29) is a heavier group than OH (17). The size of the whole group does not matter, only the first atom.
- $\mathrm{-CH_3}$ vs $\mathrm{-H}$: C beats H.

The class wrote "attached atom's **mass**". For ordinary atoms mass and atomic number give the same order, so the class shortcut works. The real rule is atomic number; mass is used only in Rule II.

**Rule II — isotopes.** If the attached atoms are the same element, the heavier isotope wins: tritium $\mathrm{T}$ ($^3$H) $>$ deuterium $\mathrm{D}$ ($^2$H) $>$ $\mathrm{H}$. So on a carbon carrying H and D, D is priority 1.

**Rule III — tie on the first atom? Walk one step further.** If both groups start with the same atom (say both start with C), write down the **three atoms** attached to that first atom, highest first. Compare the two lists item by item. The first difference decides.

| Group | First atom | Its three neighbours |
| ----- | ---------- | -------------------- |
| $\mathrm{-CH_2Cl}$ | C | Cl, H, H |
| $\mathrm{-CH_2OH}$ | C | O, H, H |
| $\mathrm{-CH_2NH_2}$ | C | N, H, H |
| $\mathrm{-CH_2CH_3}$ | C | C, H, H |
| $\mathrm{-CH_3}$ | C | H, H, H |

The first entries are Cl $>$ O $>$ N $>$ C $>$ H, which gives the booklet's order $\mathrm{-CH_2Cl > -CH_2OH > -CH_2NH_2 > -CH_2CH_3 > -CH_3}$.

**Trap: do not add up, do not count atoms.** Compare the highest neighbour first. $\mathrm{-CH_2Cl}$ (Cl, H, H) beats tert-butyl $\mathrm{-C(CH_3)_3}$ (C, C, C), because at the first position Cl beats C. The two extra carbons of tert-butyl never get a chance to count.

**Rule IV — double and triple bonds are counted twice or three times.** A double bond to an atom is treated as two single bonds to that atom. A triple bond is treated as three.

- $\mathrm{-CH{=}O}$ (aldehyde): the carbon has O, O (the double bond counted twice) and H, so its list is **O, O, H**.
- $\mathrm{-CH_2OH}$: list **O, H, H**.
- First entries tie (O = O). Second entries: O beats H. So $\mathrm{-CHO}$ is senior to $\mathrm{-CH_2OH}$. This is the "π C — duplication" on page 9.
- $\mathrm{-COOH}$: O, O (from $\mathrm{C{=}O}$) and O (from OH), list **O, O, O**, so it beats $\mathrm{-CHO}$.
- $\mathrm{-C{\equiv}N}$: list **N, N, N**.

**Rule V — a lone pair is the lowest of all.** A lone pair counts as if it had atomic number 0, below even H. This matters for $\mathrm{C{=}N}$ in oximes (pages 17–18): the nitrogen carries $\mathrm{OH}$ and a lone pair, so $\mathrm{OH}$ is always its priority 1.

**Worked example 1.** $\mathrm{CH_3{-}CH{=}CH{-}Cl}$ with $\mathrm{CH_3}$ and $\mathrm{Cl}$ on the same side.

1. Left carbon: $\mathrm{CH_3}$ vs $\mathrm{H}$. C beats H, so $\mathrm{CH_3}$ is priority 1.
2. Right carbon: $\mathrm{Cl}$ vs $\mathrm{H}$. Cl beats H, so $\mathrm{Cl}$ is priority 1.
3. The two priority-1 groups are on the same side: **Z**. This is page 8.

**Worked example 2 — where cis and Z disagree.** 2-chlorobut-2-ene, $\mathrm{CH_3{-}CH{=}C(Cl){-}CH_3}$, drawn with the two methyls on the same side (so it is the *cis* form).

1. Left carbon: $\mathrm{CH_3}$ vs $\mathrm{H}$. Priority 1 is $\mathrm{CH_3}$.
2. Right carbon: $\mathrm{Cl}$ vs $\mathrm{CH_3}$. Priority 1 is $\mathrm{Cl}$, not the methyl.
3. The left $\mathrm{CH_3}$ and the right $\mathrm{Cl}$ are on opposite sides: **E**.

So the cis compound is E. Cis/trans looks at **similar** groups; E/Z looks at **senior** groups. They often agree, but not always. Do not translate cis to Z blindly.

**Checklist for any E/Z question.**

1. Split at the double bond. Work on each carbon separately.
2. Compare first attached atoms (Rule I, then Rule II).
3. If tied, list neighbours and find the first difference (Rule III), counting double bonds twice (Rule IV).
4. Mark priority 1 on each carbon.
5. Same side Z, opposite side E.

Source: sequence rules on [booklet p.&nbsp;10.8](https://rajdeepd.github.io/pcm_content_adv_2/class11/modulus/chemistry/phase3/phase-book/scan/scan-page-60/).

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/chemistry/tuition/goc-naming/scan/scan-page-7/' | relative_url }}">Scan p.&nbsp;7</a> · <a href="{{ '/class11/modulus/chemistry/tuition/goc-naming/typed/typed-page-6/' | relative_url }}">← p.&nbsp;6</a> · <a href="{{ '/class11/modulus/chemistry/tuition/goc-naming/typed/typed-page-8/' | relative_url }}">p.&nbsp;8 →</a> · <a href="{{ '/class11/modulus/chemistry/tuition/goc-naming/typed/' | relative_url }}">All typed</a> · <a href="{{ '/class11/modulus/chemistry/tuition/goc-naming/' | relative_url }}">Notes hub</a></p>
