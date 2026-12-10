---
layout: default
title: "Typed p. 46"
notes_page: 46
parent: Typed pages
grand_parent: "COM, Collisions & Rotation — Class Notes"
mathjax: true
nav_exclude: true
---
{% include pcm_phys_classnotes_typed_nav.html page=46 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Same force, two dumbbells
{: .notebook-manuscript-heading}

**Q.** Two $1\,\mathrm{kg}$ masses on a light rod. $F=5\,\mathrm{N}$ acts perpendicular to the rod at one mass. Find $\alpha$.

<div class="pcm-note-row" markdown="1">
<div class="pcm-note-row__main" markdown="1">

{% include pcm_phyph2_figure.html scan="p46_fig01_dumbbells.png" drawn="p46_fig01_dumbbells.svg" alt="Dumbbell: two 1 kg masses, each 0.5 m from the midpoint, F = 5 N at the right mass" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=100 %}

</div>
<div class="pcm-note-row__notes" style="flex:0 0 auto;align-self:center;" markdown="1">

$\tau = 5(0.5) = 2.5$

</div>
</div>

$$\tau_{1}=(I_{1})\,\alpha_{1}$$

$$2.5=\alpha_{1}\left(2\right)\left(1\times\left(\frac{1}{2}\right)^{2}\right)$$

$$\alpha_{1}=5\,\mathrm{rad/s^{2}}.$$

**Q.** Each mass is now $1\,\mathrm{m}$ from the midpoint. Same force.

<div class="pcm-note-row" markdown="1">
<div class="pcm-note-row__main" markdown="1">

{% include pcm_phyph2_figure.html scan="p46_fig02_dumbbells_wide.png" drawn="p46_fig02_dumbbells_wide.svg" alt="Dumbbell: two 1 kg masses, each 1 m from the midpoint, 5 N at the right mass" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=100 %}

</div>
<div class="pcm-note-row__notes" style="flex:0 0 auto;align-self:center;" markdown="1">

$\tau = 5(1)$

</div>
</div>

$$\tau_{2}=I_{2}\,\alpha_{2}$$

$$5=\alpha_{2}\left(2\left[1\times 1^{2}\right]\right)$$

$$\alpha_{2}=\frac{5}{2}=2.5\,\mathrm{rad/s^{2}}.$$

<div class="notebook-yellow-box" markdown="1">

For the same force, the first system is easier to rotate, since $\alpha$ is higher.

(If we went purely by torque, it would be wrong.)

</div>

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Type of body
{: .notebook-manuscript-heading}

| Type of body | Moment of inertia |
| --- | --- |
| Thin rod<br><img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p46_icon_thin_rod.svg" alt="Thin rod of length ell" style="height:40px;width:auto;"> | $I_{C}=\dfrac{M\ell^{2}}{12}$ |
| Thick rod<br><img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p46_icon_thick_rod.svg" alt="Thick rod of length ell and radius R" style="height:52px;width:auto;"> | $\dfrac{M\ell^{2}}{12}+\dfrac{MR^{2}}{4}$ |
| Ring <img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p46_icon_ring.svg" alt="Ring" style="height:26px;width:auto;vertical-align:middle;"> | $MR^{2}$ |
| Hollow cylinder | $MR^{2}$ |
| Disc <img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p46_icon_disc.svg" alt="Disc" style="height:26px;width:auto;vertical-align:middle;"> | $\dfrac{MR^{2}}{2}$ |
| Solid cylinder | $\dfrac{MR^{2}}{2}$ |

</div>

</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-46/' | relative_url }}">Scan p.&nbsp;46</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-45/' | relative_url }}">&larr; Typed p.&nbsp;45</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-47/' | relative_url }}">Typed p.&nbsp;47 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
