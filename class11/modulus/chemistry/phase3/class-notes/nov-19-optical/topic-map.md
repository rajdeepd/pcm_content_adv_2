---
layout: default
title: Topic map
nav_order: 2
description: "Topic map — 19 Nov 2026 — Optical isomerism (13 pages)"
parent: 19 Nov 2026 — Optical isomerism
grand_parent: Chemistry Class Notes — Phase 3
mathjax: false
nav_exclude: true
---

# Topic map — 19 Nov 2026 — Optical isomerism

<span class="badge badge-modulus">Modulus</span> Scan page ranges for the **19 Nov 2026** optical-isomerism class notes (13 pages).

<div markdown="0">
<table>
  <thead>
    <tr><th>#</th><th>Topic</th><th>Pages</th><th>Scan</th></tr>
  </thead>
  <tbody>
{% for t in site.data.chem_classnotes_nov19_optical_topics %}
    <tr>
      <td>{{ forloop.index }}</td>
      <td>{{ t.name }}</td>
      <td>p.&nbsp;{{ t.start }}{% if t.end != t.start %}–{{ t.end }}{% endif %}</td>
      <td><a href="{{ '/class11/modulus/chemistry/phase3/class-notes/nov-19-optical/scan/scan-page-' | append: t.start | append: '/' | relative_url }}">Open</a></td>
    </tr>
{% endfor %}
  </tbody>
</table>
</div>

[← Notes hub]({{ '/class11/modulus/chemistry/phase3/class-notes/nov-19-optical/' | relative_url }})
