---
layout: default
title: "Typed p. 54"
notes_page: 54
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=54 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Hollow sphere about a diameter
{: .notebook-manuscript-heading}

**2 Nov**

→ To prove $\displaystyle I_{\mathrm{cm}}=\frac{2}{3}\,mR^{2}$ for a hollow sphere.

**Pf.**

{% include pcm_phyph2_figure.html scan="p54_fig01_sphere.png" drawn="p54_fig01_sphere.svg" alt="Hollow sphere with upper and lower ring elements, r = R sin theta" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=42 %}

$$\mathrm{d}m=\sigma\,[\,2\pi r\times R\,\mathrm{d}\theta\,]\qquad\text{thickness}$$

$$r=R\sin\theta$$

$$\int_{0}^{\pi}\mathrm{d}I=\int_{0}^{\pi}(\mathrm{d}m)\,r^{2}$$

$$=\int_{0}^{\pi}\sigma\,\bigl[2\pi(R\sin\theta)\,R\,\mathrm{d}\theta\bigr]\,[R\sin\theta]^{2}$$

$$=2\pi R^{4}\sigma\int_{0}^{\pi}\sin^{3}\theta\,\mathrm{d}\theta$$

<div class="notebook-yellow-box" markdown="1">

$$=\dfrac{2MR^{2}}{3}.$$

</div>

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-54/' | relative_url }}">Scan p.&nbsp;54</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-53/' | relative_url }}">&larr; Typed p.&nbsp;53</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-55/' | relative_url }}">Typed p.&nbsp;55 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
