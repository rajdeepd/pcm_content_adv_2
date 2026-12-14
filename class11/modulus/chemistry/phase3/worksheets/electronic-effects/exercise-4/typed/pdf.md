---
layout: default
title: Exercise 4 solutions PDF
nav_order: 2
parent: Chapter 11 Exercise 4
grand_parent: Electronic Effects Worksheet
description: "Exercise 4 worked solutions as one PDF, with the booklet key and the agree or disagree marks"
mathjax: false
---

# Exercise 4 solutions PDF

All worked solutions for the electronic-effects questions, **24** A4 pages. Each solution is open. The fold shows the booklet 11.58 key, then whether that key is agreed.

[← Exercise 4]({{ '/class11/modulus/chemistry/phase3/worksheets/electronic-effects/exercise-4/' | relative_url }})
·
[Download PDF]({{ '/class11/modulus/chemistry/phase3/worksheets/electronic-effects/exercise-4/typed/exercise-4-solutions.pdf' | relative_url }})

<div class="pcm-typed-pdf-wrap" id="exercise-4-pdf-view">
  <div class="pcm-typed-pdf-bar">
    <button type="button" class="pcm-typed-pdf-full">Full screen</button>
  </div>
  <iframe
    class="pcm-typed-pdf"
    allow="fullscreen"
    allowfullscreen
    src="{{ '/class11/modulus/chemistry/phase3/worksheets/electronic-effects/exercise-4/typed/exercise-4-solutions.pdf' | relative_url }}"
    title="Exercise 4 solutions PDF"></iframe>
</div>

<script>
(function () {
  var wrap = document.getElementById("exercise-4-pdf-view");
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
