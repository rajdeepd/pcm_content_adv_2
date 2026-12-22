---
layout: default
title: Topic map
nav_order: 2
description: "Topic map — Basic Organic Chemistry class notes (63 pages)"
parent: Basic Organic Chemistry Class Notes
grand_parent: Chemistry Class Notes — Phase 3
mathjax: true
nav_exclude: true
---

# Topic map — Basic Organic Chemistry

<span class="badge badge-modulus">Modulus</span> Scan page ranges for the notes (63 pages). The book runs through p.&nbsp;52. Pages 53–56 are the 29 Oct missed class, 57–59 the 31 Oct class, and 60–63 the 5 Nov missed class. The next arrow on p.&nbsp;63 opens the 5 Nov conformations book.

<div markdown="0">
<table>
  <thead>
    <tr><th>#</th><th>Topic</th><th>Pages</th><th>Scan</th><th>Typed</th></tr>
  </thead>
  <tbody>
{% for t in site.data.chem_classnotes_basic_organic_topics %}
    <tr>
      <td>{{ forloop.index }}</td>
      <td>{{ t.name }}</td>
      <td>{% if t.range %}{{ t.range }}{% elsif t.end != t.start %}{{ t.start }}–{{ t.end }}{% else %}{{ t.start }}{% endif %}</td>
      <td>{% if t.href %}<a href="{{ t.href | relative_url }}">Open →</a>{% else %}<a href="{{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/scan/scan-page-' | append: t.start | append: '/' | relative_url }}">Open →</a>{% endif %}</td>
      <td>{% if t.no_typed %}—{% elsif t.typed_href %}<a href="{{ t.typed_href | relative_url }}">Typed →</a>{% elsif t.href %}—{% else %}<a href="{{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/typed/typed-page-' | append: t.start | append: '/' | relative_url }}">Typed →</a>{% endif %}</td>
    </tr>
{% endfor %}
  </tbody>
</table>
</div>

---

[← Notes hub]({{ '/class11/modulus/chemistry/phase3/class-notes/basic-organic-chemistry/' | relative_url }})
