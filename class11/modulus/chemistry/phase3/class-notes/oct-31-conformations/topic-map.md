---
layout: default
title: Topic map
nav_order: 2
description: "Topic map — 31 Oct 2026 conformations (3 pages)"
parent: 31 Oct 2026 — Conformations
grand_parent: Chemistry Class Notes — Phase 3
mathjax: false
nav_exclude: true
---

# Topic map — 31 Oct 2026 conformations

<span class="badge badge-modulus">Modulus</span> Scan page ranges for the **31 Oct 2026** conformations class (3 pages).

<div markdown="0">
<table>
  <thead>
    <tr><th>#</th><th>Topic</th><th>Pages</th><th>Scan</th></tr>
  </thead>
  <tbody>
{% for t in site.data.chem_classnotes_oct31_conformations_topics %}
    <tr>
      <td>{{ forloop.index }}</td>
      <td>{{ t.name }}</td>
      <td>{% if t.end != t.start %}{{ t.start }}–{{ t.end }}{% else %}{{ t.start }}{% endif %}</td>
      <td><a href="{{ '/class11/modulus/chemistry/phase3/class-notes/oct-31-conformations/scan/scan-page-' | append: t.start | append: '/' | relative_url }}">Open →</a></td>
    </tr>
{% endfor %}
  </tbody>
</table>
</div>

---

[← Notes hub]({{ '/class11/modulus/chemistry/phase3/class-notes/oct-31-conformations/' | relative_url }})
