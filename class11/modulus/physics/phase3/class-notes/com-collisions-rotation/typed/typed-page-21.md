---
layout: default
title: "Typed p. 21"
notes_page: 21
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=21 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Q. Chain hanging over a ledge
{: .notebook-manuscript-heading}

A chain is hanging over a ledge; it falls till the last part remains on the ledge. Find the velocity of the chain when it comes to the last part.

{% include pcm_phyph2_figure.html scan="p21_fig01_ledge.png" drawn="p21_fig01_ledge.svg" alt="Chain of length ell with ell minus h on the table and h hanging" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

{% include pcm_phyph2_figure.html scan="p21_fig02_last.png" drawn="p21_fig02_last.svg" alt="Last part of the chain remaining on the ledge, hanging length h, pile on the floor" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=48 %}

Sol.

$$
(\lambda h)g=\lambda(\ell-x)\,a
$$

$$
\Rightarrow\quad a=\frac{\mathrm{d}v}{\mathrm{d}t}=\frac{gh}{\ell-x}
$$

$$
\Rightarrow\quad v\frac{\mathrm{d}v}{\mathrm{d}x}=\frac{gh}{\ell-x}
$$

$$
\int v\,\mathrm{d}v=\int\frac{gh\,\mathrm{d}x}{\ell-x}
$$

$$
\Rightarrow\quad \frac{v^{2}}{2}=-gh\ln(\ell-x)
$$

(evaluated on the notes between the initial remaining-on-table length and the last part)

<div class="notebook-yellow-box" markdown="1">

$$
v=\sqrt{2gh\ln\Bigl(\frac{\ell}{h}\Bigr)}
$$

</div>

The next fall is free fall:

$$
v^{2}=2gh\ln\Bigl(\frac{\ell}{h}\Bigr)+2gh
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-21/' | relative_url }}">Scan p.&nbsp;21</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-20/' | relative_url }}">&larr; Typed p.&nbsp;20</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-22/' | relative_url }}">Typed p.&nbsp;22 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
