---
layout: default
title: Rotational Mechanics PDF
nav_order: 1
parent: Typed pages
grand_parent: Phase and Ex Book
description: "Rotational Mechanics typed notes, printed pages 105–114, as one PDF"
mathjax: false
nav_exclude: true
---

# Rotational Mechanics — typed notes PDF

Printed pages **105–114** (scans 107–116): the fixed-axis theory, then Day 1 Mains. Each typed page starts on a new sheet, and a long page continues. Worked solutions stay off this file.

Days 2–39 are still TODO, so they are not in this PDF.

[← Typed pages]({{ '/class11/modulus/physics/phase3/exercise-book/typed/' | relative_url }})
·
[Download PDF]({{ '/class11/modulus/physics/phase3/exercise-book/typed/rotation-typed-notes.pdf' | relative_url }})

<div class="pcm-typed-pdf-wrap" id="typed-notes-pdf-view">
  <div class="pcm-typed-pdf-bar">
    <button type="button" class="pcm-typed-pdf-full">Full screen</button>
  </div>
  <iframe
    class="pcm-typed-pdf"
    allow="fullscreen"
    allowfullscreen
    src="{{ '/class11/modulus/physics/phase3/exercise-book/typed/rotation-typed-notes.pdf' | relative_url }}"
    title="Rotational Mechanics typed notes, pages 105 to 114"></iframe>
</div>

<script>
(function () {
  var wrap = document.getElementById("typed-notes-pdf-view");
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
