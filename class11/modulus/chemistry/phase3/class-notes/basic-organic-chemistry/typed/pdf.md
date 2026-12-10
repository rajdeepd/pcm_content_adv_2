---
layout: default
title: Typed notes PDF
nav_order: 1
parent: Typed pages
grand_parent: Basic Organic Chemistry Class Notes
description: "All 37 typed pages as one PDF"
mathjax: false
nav_exclude: true
---

# Typed notes PDF

All **37** pages in one file, matching the scans. Yellow boxes and explain boxes are not included. Body text is 14 pt.

[← Typed pages]({{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/' | relative_url }})
·
[Download PDF]({{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/basic-organic-chemistry-typed-notes.pdf' | relative_url }})

<div class="pcm-typed-pdf-wrap" id="typed-notes-pdf-view">
  <div class="pcm-typed-pdf-bar">
    <button type="button" class="pcm-typed-pdf-full">Full screen</button>
  </div>
  <iframe
    class="pcm-typed-pdf"
    allow="fullscreen"
    allowfullscreen
    src="{{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/basic-organic-chemistry-typed-notes.pdf' | relative_url }}"
    title="Basic Organic Chemistry typed notes PDF"></iframe>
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
