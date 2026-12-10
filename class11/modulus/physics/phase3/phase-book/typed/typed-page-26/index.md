---
layout: default
title: "Typed 9.20"
book_page: "9.20"
scan: 26
parent: Typed pages
grand_parent: Phase Book
description: "Intext Exercise 5 Question 50 — record dropped onto a turntable"
mathjax: true
nav_exclude: true
status: typed
---

{% include pcm_phyph3_typed_nav.html scan=26 book_page="9.20" chapter="Rotational Dynamics · Theory" %}

<div class="pcm-phyph3-sheet pb920">

<header class="pb920-head">
  <span class="pb920-mark" aria-hidden="true">M</span>
  <span>
    <span class="pb920-logo">MODULUS</span>
    <span class="pb920-tag">MAKES EVERYONE POSITIVE</span>
  </span>
</header>

<div class="pb920-q" markdown="1">

**50.** A record is dropped vertically onto a freely rotating (undriven) turntable. Frictional forces act to bring the record and turntable to a common angular speed. If the rotational inertia of the record is 0.54 times that of the turntable, what percentage of the initial kinetic energy is lost?

<div class="pb920-opts" markdown="1">

(a) 35%

(b) 18%

(c) 46%

(d) 60%

</div>

<details class="pb920-sol" markdown="1">
<summary>Solution</summary>

**Answer: (a)** 35%

Let the turntable have inertia $I$ and angular speed $\omega$; the record has $0.54\,I$. Conservation of angular momentum: $I\omega=(I+0.54I)\omega'\implies\omega'=\dfrac{\omega}{1.54}$.

$$\dfrac{K_{f}}{K_{i}}=\dfrac{\tfrac{1}{2}(1.54I)\omega'^{2}}{\tfrac{1}{2}I\omega^{2}}=\dfrac{1}{1.54}\approx 0.65$$

So about $35\%$ of the initial kinetic energy is lost.

</details>

</div>

<div class="pb920-end" aria-hidden="true"></div>

<footer class="pb920-foot">
  <div class="pb920-foot-rule"><span class="pb920-brand">Physics</span></div>
  <span class="pb920-num">9.20</span>
</footer>

</div>

<style>
  .pb920 { font-family: Georgia, "Times New Roman", serif; color: #111; background: #fff; max-width: 100%; padding: 0.25rem 0.35rem 0.15rem; }
  .pb920-head { display: flex; align-items: center; gap: 0.55rem; border-top: 3px double #111; border-bottom: 3px double #111; padding: 0.15rem 0.1rem; margin: 0 0 0.55rem; }
  .pb920-mark { font-weight: 800; font-size: 1.35rem; line-height: 1; border: 2px solid #111; padding: 0.05rem 0.28rem; }
  .pb920-logo { display: block; font-weight: 800; letter-spacing: 0.06em; font-size: 1.05rem; }
  .pb920-tag { display: block; font-size: 0.62rem; letter-spacing: 0.12em; }
  .pb920-opts { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.05rem 0.6rem; margin: 0 0 0.45rem 1.4rem; max-width: 36rem; }
  .pb920-opts p { margin: 0; }
  .pb920-end { position: relative; border-top: 2px solid #222; margin: 0.9rem 0 1.4rem; }
  .pb920-end::before, .pb920-end::after { content: ""; position: absolute; top: -6px; width: 9px; height: 9px; border-radius: 50%; background: #333; }
  .pb920-end::before { left: 0; }
  .pb920-end::after { right: 0; }
  .pb920-sol { margin: 0.15rem 0 0.55rem; border: 1px solid #d1d5db; background: #fafafa; padding: 0.15rem 0.45rem 0.25rem; }
  .pb920-sol > summary { cursor: pointer; font-weight: 700; font-size: 0.88rem; }
  .pb920-sol[open] > summary { margin-bottom: 0.25rem; }
  .pb920-foot { margin-top: 1rem; text-align: center; }
  .pb920-foot-rule { display: flex; align-items: center; gap: 0.55rem; width: 100%; }
  .pb920-foot-rule::before, .pb920-foot-rule::after { content: ""; flex: 1 1 0; border-top: 3px double #111; }
  .pb920-foot .pb920-brand { font-style: italic; font-size: 0.95rem; white-space: nowrap; }
  .pb920-num { display: block; text-align: center; font-weight: 700; margin: 0.15rem 0 0.05rem; }
  .pb920 p { margin: 0.2rem 0; font-size: 0.92rem; line-height: 1.35; }
  .pb920 mjx-container[jax="CHTML"][display="true"] { margin: 0.25rem 0 !important; }
</style>

{% include pcm_phyph3_typed_foot.html %}
