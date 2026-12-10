---
layout: default
title: "Typed p. 17"
notes_page: 17
parent: Typed pages
grand_parent: 11 Nov 2026 — Isomerism
description: "CIP rules 3–6 — p. 17"
mathjax: true
nav_exclude: true
---
{% include pcm_chem_classnotes_typed_nav.html page=17 total=33 title="11 Nov 2026 — Isomerism" base="/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism" cleaned=true typed_start=1 typed_end=33 %}

<div class="pcm-classnotes-pad" markdown="1">
<div class="manuscript-strip manuscript-strip--blue" markdown="1">

**Rule 3.** Multiple bonds: treat as duplicated / triplicated phantom atoms.

<div class="pcm-classnotes-visual" data-pcm-fig-toggle markdown="0">
  <div class="pcm-classnotes-visual-bar" role="group" aria-label="Figure source">
    <button type="button" class="pcm-classnotes-visual-btn is-active" data-mode="scan">Scan crop</button>
    <button type="button" class="pcm-classnotes-visual-btn" data-mode="drawn">Redrawn</button>
    <button type="button" class="pcm-classnotes-visual-btn" data-mode="codex">Codex</button>
  </div>
  <span class="pcm-classnotes-visual-panel" data-panel="scan"><img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/images/p17_fig01.png" alt="CHO vs CN with phantom atoms (scan crop)" style="width:420px;max-width:100%;height:auto;display:block;margin:0.5rem auto;" /></span>
  <span class="pcm-classnotes-visual-panel" data-panel="drawn" hidden><img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/images/p17_fig01.svg" alt="CHO vs CN with phantom atoms (redrawn)" style="width:420px;max-width:100%;height:auto;display:block;margin:0.5rem auto;" /></span>
  <span class="pcm-classnotes-visual-panel" data-panel="codex" hidden><img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/images/p17_fig01_codex.svg" alt="CHO vs CN with phantom atoms (Codex)" style="width:420px;max-width:100%;height:auto;display:block;margin:0.5rem auto;" /></span>
</div>


- $\mathrm{CHO}$ → $\mathrm{C}$ bound to $\mathrm{O,O,H}$
- $\mathrm{C\equiv N}$ → $\mathrm{C}$ bound to $\mathrm{N,N,N}$

**Rule 4.** Heavier isotope wins.  
**Rule 5.** Lone pair has least priority.  
**Rule 6.** Higher-priority groups same side → $Z$; opposite → $E$.

</div>

<div class="pcm-notes-insert pcm-notes-insert--theory notebook-delta-box" markdown="1">
<span class="pcm-notes-insert__tag">Theory</span>

### CIP rules 3–6 — applied to this scan
{: .notebook-manuscript-heading}

The scan molecule is $\mathrm{H(Cl)C{=}C(CHO)(C{\equiv}N)}$:

| Left carbon | Right carbon |
|-------------|--------------|
| $\mathrm{Cl}$ (1) · $\mathrm{H}$ (2) | $\mathrm{CHO}$ (1) · $\mathrm{C{\equiv}N}$ (2) |

Circled **(1)** = higher priority; **(2)** = lower.

#### Rule 3 — Multiple bonds → phantom atoms

> If the 1st or 2nd atom of a group is connected by a double or triple bond, treat it hypothetically as connected twice / thrice to that atom.

| Group | Real bonding | Phantom expansion | Sorted atoms |
|-------|--------------|-------------------|--------------|
| $\mathrm{CHO}$ | $\mathrm{C{=}O}$ + $\mathrm{H}$ | $\mathrm{C(O,O,H)}$ | $\mathrm{O}$, $\mathrm{O}$, $\mathrm{H}$ |
| $\mathrm{C{\equiv}N}$ | $\mathrm{C{\equiv}N}$ | $\mathrm{C(N,N,N)}$ | $\mathrm{N}$, $\mathrm{N}$, $\mathrm{N}$ |

Both first atoms are **C**, so compare the lists atom-by-atom. At the first position: $Z(\mathrm{O})=8 > Z(\mathrm{N})=7$, so

$$\mathrm{CHO} \succ \mathrm{C{\equiv}N}$$

even though the nitrile has three nitrogens — **oxygen beats nitrogen at the first point of difference**.

#### Rules 4 and 5 (quick)

| Rule | Statement | Typical use |
|------|-----------|-------------|
| Rule 4 | Heavier isotope wins | $\mathrm{D} \succ \mathrm{H}$, $\mathrm{^{13}C} \succ \mathrm{^{12}C}$ |
| Rule 5 | Lone pair has least priority | Used for chiral centres with a lone pair (e.g. amines, sulfoxides) |

#### Rule 6 — Assign $E$ or $Z$

<div class="pcm-classnotes-visual" data-pcm-fig-toggle markdown="0">
  <div class="pcm-classnotes-visual-bar" role="group" aria-label="Figure source">
    <button type="button" class="pcm-classnotes-visual-btn is-active" data-mode="drawn">Redrawn</button>
    <button type="button" class="pcm-classnotes-visual-btn" data-mode="codex">Codex</button>
  </div>
  <span class="pcm-classnotes-visual-panel" data-panel="drawn"><img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/images/p17_fig02_ez_assign.svg" alt="High-priority Cl and CHO on opposite sides of C=C → E (redrawn)" style="width:380px;max-width:100%;height:auto;display:block;margin:0.75rem auto;" /></span>
  <span class="pcm-classnotes-visual-panel" data-panel="codex" hidden><img src="/pcm_content_adv_2/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/images/p17_fig02_ez_assign_codex.svg" alt="High-priority Cl and CHO on opposite sides of C=C → E (Codex)" style="width:380px;max-width:100%;height:auto;display:block;margin:0.75rem auto;" /></span>
</div>
- High on left = $\mathrm{Cl}$ → **bottom left**
- High on right = $\mathrm{CHO}$ → **top right**

High-priority groups on **opposite sides** → **$E$** (*Entgegen* = opposite).

#### One-line summary

| Rule | Idea |
|------|------|
| Rule 3 | Double/triple → duplicate/triplicate phantom atoms |
| Rule 4 | Heavier isotope beats lighter |
| Rule 5 | Lone pair = lowest priority |
| Rule 6 | Same side → $Z$; opposite → $E$ |

</div>
</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/scan/scan-page-17/' | relative_url }}">Scan p.&nbsp;17</a> · <a href="{{ '/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/typed/' | relative_url }}">All typed</a> · <a href="{{ '/class11/modulus/chemistry/phase3/class-notes/nov-11-isomerism/' | relative_url }}">Notes hub</a></p>
