---
layout: default
title: Topic map
nav_order: 2
description: "Topic map — Collisions & Rotation — 11 Nov class notes (46 pages)"
parent: "Collisions & Rotation — 11 Nov"
grand_parent: Physics Class Notes — Phase 3
mathjax: true
nav_exclude: true
---

# Topic map — Collisions & Rotation — 11 Nov

<span class="badge badge-modulus">Modulus</span> Scan page ranges for the **11–16 Nov 2026** notes (46 pages). Pages 30–36 are the typeset angular-momentum sheets. Pages 37–46 are the next problems, and they are typed.

<div markdown="0">
<table>
  <thead>
    <tr><th>#</th><th>Topic</th><th>Pages</th><th>Scan</th><th>Typed</th></tr>
  </thead>
  <tbody>
{% for t in site.data.phys_classnotes_ph3_nov11_topics %}
    <tr>
      <td>{{ forloop.index }}</td>
      <td>{{ t.name }}</td>
      <td>{% if t.end != t.start %}{{ t.start }}–{{ t.end }}{% else %}{{ t.start }}{% endif %}</td>
      <td><a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/scan/scan-page-' | append: t.start | append: '/' | relative_url }}">Open →</a></td>
      <td>{% if t.start >= 30 and t.end <= 36 %}typeset sheet{% elsif t.start >= 37 %}<a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-' | append: t.start | append: '/' | relative_url }}">Typed →</a>{% else %}<a href="{{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/typed/typed-page-' | append: t.start | append: '/' | relative_url }}">Typed →</a>{% endif %}</td>
    </tr>
{% endfor %}
  </tbody>
</table>
</div>

---

[← Notes hub]({{ '/class11/modulus/physics/phase3/class-notes/collisions-rotation-11-nov/' | relative_url }}) · [Ch 9 class-notes map]({{ '/class11/modulus/physics/phase3/phase-book/class-notes-map/' | relative_url }})
