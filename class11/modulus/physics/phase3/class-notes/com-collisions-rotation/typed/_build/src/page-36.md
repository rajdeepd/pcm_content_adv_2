{% include pcm_phys_classnotes_typed_nav.html page=36 total=61 first=1 title="COM, Collisions & Rotation — Class Notes" base="/class11/modulus/physics/phase3/class-notes/com-collisions-rotation" toc="phys_classnotes_ph3_oct_toc" toc_book="phys-ph3-oct" dock_toc=true cleaned=true %}

<div class="pcm-classnotes-pad" markdown="1">

<div class="manuscript-strip manuscript-strip--blue" markdown="1">

### Concept of torque $(\tau)$
{: .notebook-manuscript-heading}

**Q.** A rod of mass $m$ leans against a smooth wall (no friction at the wall). The floor is rough, coefficient $\mu$. The rod is at rest, with $f \lt \mu N$. The friction along the rod is:

{% include pcm_phyph2_figure.html scan="p36_fig01_leaning_rod.png" drawn="p36_fig01_leaning_rod.svg" alt="Rod of mass m leaning at angle theta; no friction at the wall, mu on the floor" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

A) $\mu mg$
B) $\mu mg\sin\theta$
C) $\dfrac{mg}{2}\cot\theta$
D) $mg\tan\theta$

(slides down) $+$ friction.

</div>

<div class="manuscript-strip manuscript-strip--teal" markdown="1">

### Ans. — free-body diagram
{: .notebook-manuscript-heading}

{% include pcm_phyph2_figure.html scan="p36_fig02_rod_fbd.png" drawn="p36_fig02_rod_fbd.svg" alt="Leaning rod FBD: wall normal N1, floor normal N2, weight mg, friction f" img_base="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images" width=58 %}

Equilibrium condition $\rightarrow$ translational $(\sum\vec{F}=0)$:

$$
(x)\quad N_1-f=0 \quad\Rightarrow\quad f=N_1
$$

$$
(y)\quad N_2-mg=0
$$

Using rotational equilibrium $\rightarrow$ to study about torque $(\sum\vec{\tau}=0)$:

$$
\sum\vec{\tau}=I\vec{\alpha}\quad\text{and}\quad \alpha=0
$$

$\therefore$ here $\alpha$ is $0$, so $\sum\vec{\tau}=0$.

[Question continued after Note (4).]

</div>

<div class="info-card" markdown="1">

### $\sum\vec{\tau}=I\vec{\alpha}$ — Explained (p. 36)
{: .notebook-manuscript-heading}

The highlighted line from the scan reads:

> $\sum\vec{\tau}=I\vec{\alpha}$ and $\alpha=0$, $\therefore$ here $\alpha$ is $0$, so $\sum\vec{\tau}=0$.

#### What is $I$ — moment of inertia

$I$ is the **rotational equivalent of mass**. Just as mass resists linear acceleration, $I$ resists **angular acceleration**.

$$
I=\sum m_i r_i^2
$$

- $m_i$ = mass of each particle
- $r_i$ = perpendicular distance of that particle from the **axis of rotation**
- Unit: $\mathrm{kg\,m^2}$

For the rod in this question, $I$ depends on the axis chosen and the mass distribution along the rod.

#### What is $\vec{\alpha}$ — angular acceleration

$\vec{\alpha}$ is the **rate of change of angular velocity** $\omega$:

$$
\vec{\alpha}=\frac{d\vec{\omega}}{dt}
$$

- Unit: $\mathrm{rad\,s^{-2}}$
- If the body rotates at **constant speed** $\rightarrow$ $\alpha=0$
- If the body is **stationary** $\rightarrow$ $\omega=0$ $\rightarrow$ $\alpha=0$

#### The full equation — Newton’s 2nd law for rotation

$$
\sum\vec{\tau}=I\vec{\alpha}
$$

This is the **rotational analogue** of $\vec{F}=m\vec{a}$:

<table>
  <thead>
    <tr><th>Linear</th><th>Rotational</th></tr>
  </thead>
  <tbody>
    <tr><td>Force $\vec{F}$</td><td>Torque $\vec{\tau}$</td></tr>
    <tr><td>Mass $m$</td><td>Moment of inertia $I$</td></tr>
    <tr><td>Acceleration $\vec{a}$</td><td>Angular acceleration $\vec{\alpha}$</td></tr>
    <tr><td>$\vec{F}=m\vec{a}$</td><td>$\sum\vec{\tau}=I\vec{\alpha}$</td></tr>
  </tbody>
</table>

#### Why $\sum\vec{\tau}=0$ for this rod

The rod is **at rest** $\rightarrow$ it is not rotating $\rightarrow$ $\omega=0$ and not changing $\rightarrow$ $\alpha=0$.

Substituting into $\sum\vec{\tau}=I\vec{\alpha}$:

$$
\sum\vec{\tau}=I\times 0=0
$$

<img src="/pcm_content_adv_2/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/images/p36_fig03_tau_eq.svg" alt="Leaning rod FBD: wall at left, N1 from the wall, N2 and friction at the floor, mg at the centre; alpha = 0 so net torque is zero" style="width:86%;max-width:520px;display:block;margin:1rem auto;"/>

#### Two equilibrium conditions for the rod

**Translational equilibrium** ($\sum\vec{F}=0$):

- $x$: $N_1-f=0 \Rightarrow f=N_1$
- $y$: $N_2-mg=0 \Rightarrow N_2=mg$

**Rotational equilibrium** ($\sum\vec{\tau}=0$):

Take torques about the **base of the rod** (bottom end on the floor). This eliminates $N_2$ and $f$ from the torque equation, since their moment arms are $0$ at that point:

$$
\tau_{mg}=\tau_{N_1}
$$

$$
mg\cdot\frac{L}{2}\cos\theta=N_1\cdot L\sin\theta
$$

$$
f=N_1=\frac{mg\cos\theta}{2\sin\theta}=\frac{mg}{2}\cot\theta
$$

$$
f=\frac{mg}{2}\cot\theta \qquad\text{→ Answer (C)}
$$

</div>


</div>

<p class="pcm-classnotes-foot"><a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/scan/scan-page-36/' | relative_url }}">Scan p.&nbsp;36</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-35/' | relative_url }}">&larr; Typed p.&nbsp;35</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/typed-page-37/' | relative_url }}">Typed p.&nbsp;37 &rarr;</a> · <a href="{{ '/class11/modulus/physics/phase3/class-notes/com-collisions-rotation/typed/' | relative_url }}">All typed</a></p>
{% include pcm_phys_classnotes_typed_foot.html dock_toc=true %}
