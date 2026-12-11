---
layout: default
title: "3 Dec 2026 — Homework: Meso compounds"
nav_order: 10
description: "Chemistry tuition homework, 3 Dec 2026 — Electron Academy meso compounds worksheet (10 integer-type questions)"
parent: Chemistry Tuition
grand_parent: Chemistry
mathjax: false
---

# 3 Dec 2026 — Homework: Meso compounds

<span class="badge badge-modulus">Homework</span> <span class="tag tag-medium">3 Dec 2026</span>

Electron Academy worksheet on **meso compounds** (stereoisomerism). 10 integer-type questions, 4 marks each, total 40.

| Q | Topic |
| - | ----- |
| 1 | Which named compounds show meso isomerism |
| 2, 9 | Meso Fischer projections |
| 3 | Meso cyclic compounds (dimethylcycloalkanes) |
| 4, 10 | Counting meso stereoisomers |
| 5 | True statements about meso compounds |
| 6 | Meso wedge-and-dash structures |
| 7 | Reactions that give a meso product (Br₂ anti-addition, syn-hydroxylation) |
| 8 | Meso compounds from R/S configurations |

[← Chemistry Tuition]({{ '/class11/modulus/chemistry/tuition/' | relative_url }})
·
[Download PDF]({{ '/class11/modulus/chemistry/tuition/meso-hw-03-dec-2026/Electron_Academy_Meso_Compounds_Worksheet.pdf' | relative_url }})

<div class="pcm-typed-pdf-wrap" id="meso-hw-pdf-view">
  <div class="pcm-typed-pdf-bar">
    <button type="button" class="pcm-typed-pdf-full">Full screen</button>
  </div>
  <iframe
    class="pcm-typed-pdf"
    allow="fullscreen"
    allowfullscreen
    src="{{ '/class11/modulus/chemistry/tuition/meso-hw-03-dec-2026/Electron_Academy_Meso_Compounds_Worksheet.pdf' | relative_url }}"
    title="Electron Academy meso compounds worksheet, 3 pages"></iframe>
</div>

<script>
(function () {
  var wrap = document.getElementById("meso-hw-pdf-view");
  var btn = wrap && wrap.querySelector(".pcm-typed-pdf-full");
  if (!wrap || !btn) return;
  function current() {
    return document.fullscreenElement || document.webkitFullscreenElement || null;
  }
  function sync() {
    var on = current() === wrap;
    btn.textContent = on ? "Exit full screen" : "Full screen";
    wrap.classList.toggle("is-fullscreen", on);
  }
  btn.addEventListener("click", function () {
    if (current() === wrap) {
      if (document.exitFullscreen) document.exitFullscreen();
      else if (document.webkitExitFullscreen) document.webkitExitFullscreen();
      return;
    }
    var req = wrap.requestFullscreen || wrap.webkitRequestFullscreen;
    if (req) req.call(wrap);
  });
  document.addEventListener("fullscreenchange", sync);
  document.addEventListener("webkitfullscreenchange", sync);
})();
</script>
