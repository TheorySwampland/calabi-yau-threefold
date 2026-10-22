# The dual-span bundle saturates the primitive BMT bound

Date: 2026-10-22. Status: exact bundle and tilt-wall calculation. The bundle statements and wall are unconditional; an application of the general Bayer–Macrì–Toda inequality to an arbitrary strict CY threefold is explicitly conditional. This records a failed general section-count route, not a degree bound.

## Setting

Let \(X\) be a smooth strict projective Calabi–Yau threefold and assume

\[
\operatorname{Pic}(X)/\mathrm{torsion}=\mathbf Z[H],
\qquad H\text{ ample and globally generated}.
\]

The actual line bundle \(H\) is primitive modulo torsion. Put \(s=h^0(X,H)\), \(r=s-1\), and \(d=H^3\). The dual of the complete evaluation sequence is

\[
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X^s
\longrightarrow F\longrightarrow0.
\tag{1}
\]

Global generation makes \(F\) a vector bundle. Its Chern character is

\[
\operatorname{ch}(F)
=\left(r,H,-\frac{H^2}{2},\frac{H^3}{6}\right).
\tag{2}
\]

The following calculations show that \(F\) is slope-stable and spherical, yet the primitive-first-Chern-class consequence of BMT is an identity on \(F\). The full tilt inequality fails numerically only in the region where (1) supplies an actual destabilizing subobject.

## Slope stability

Completeness of the evaluation system gives \(H^0(X,F^\vee)=0\). Let \(Q\) be a nonzero torsion-free proper quotient of \(F\), of rank \(q<r\). Since \(F\) is globally generated, \(Q\) is generically generated, so its determinant has a nonzero section. Write \(c_1(Q)\equiv aH\), with \(a\in\mathbf Z\). Effectivity implies \(a\ge0\).

If \(a=0\), the determinant section has no zero divisor, since every nonzero effective divisor has positive intersection with \(H^2\). It also trivializes the possible torsion factor. Choosing \(q\) sections with nonzero determinant identifies \(Q\) with \(\mathcal O_X^q\) outside codimension two, hence \(Q^{\vee\vee}\simeq\mathcal O_X^q\) by reflexive extension. A nonzero composite \(F\to Q\to Q^{\vee\vee}\to\mathcal O_X\) contradicts \(H^0(F^\vee)=0\). Thus \(a\ge1\), and

\[
\mu_H(Q)=\frac{ad}{q}>\frac dr=\mu_H(F).
\]

The quotient criterion proves \(\mu_H\)-stability. The integral determinant step is precisely where rank one and primitivity enter; the proof allows Picard torsion.

## Spherical calculation

Kodaira vanishing, Serre duality and (1) give

\[
H^0(X,F)\simeq\mathbf C^s,
\qquad H^i(X,F)=0\quad(i>0).
\tag{3}
\]

For the last two vanishings, the map \(H^3(\mathcal O_X(-H))\to H^3(\mathcal O_X)^s\) is dual to the isomorphism \(\mathbf C^s\to H^0(X,H)\) furnished by the complete basis. Twisting (1) by \(H\) also gives

\[
h^0(X,F(H))=s^2-1,
\qquad H^1(X,F(H))=0.
\tag{4}
\]

Apply \(\operatorname{Hom}(-,F)\) to (1). The relevant part is

\[
0\to\operatorname{Hom}(F,F)
\to\operatorname{End}(\mathbf C^s)
\to H^0(F(H))
\to\operatorname{Ext}^1(F,F)\to0.
\]

The middle map is the quotient by scalar endomorphisms, as follows by taking sections of (1) twisted by \(H\). Equivalently, stability gives a one-dimensional kernel and (4) then forces surjectivity. Hence \(\operatorname{Hom}(F,F)=\mathbf C\) and \(\operatorname{Ext}^1(F,F)=0\). Serre duality on the CY threefold gives

\[
\operatorname{Ext}^i(F,F)=
\begin{cases}
\mathbf C,&i=0,3,\\
0,&i=1,2.
\end{cases}
\tag{5}
\]

Thus this naturally available section bundle is spherical as well as stable. Its rigidity supplies no section-count restriction by itself.

## Conditional inequality is saturated

The primitive-first-Chern-class consequence of BMT is

\[
3\bigl(H^2c_1(E)\bigr)\operatorname{ch}_3(E)
\le2\bigl(H\operatorname{ch}_2(E)\bigr)^2
\tag{6}
\]

for a slope-stable sheaf whose \(H^2c_1\) is the least positive value of \(H^2D\) on integral divisors. See [Bayer–Macrì–Stellari, *The space of stability conditions on abelian threefolds, and on some Calabi–Yau threefolds*, Corollary 1.6 and Example 4.4](https://arxiv.org/pdf/1410.1585v2#page=5). The corollary is proved there for its specified threefold classes; its application to the unrestricted class here is conditional on the stated BMT conjecture.

Our hypotheses give the least positive value \(d\), and (2) makes both sides of (6) equal:

\[
3d\cdot\frac d6
=2\left(-\frac d2\right)^2
=\frac{d^2}{2}.
\tag{7}
\]

Thus even granting BMT, this inequality imposes no further bound on \(s\), \(r\), or \(d\).

## Actual tilt wall

Use \(\operatorname{ch}^{\beta}=e^{-\beta H}\operatorname{ch}\), \(\alpha>0\), and

\[
\nu_{\alpha,\beta}(E)=
\frac{H\operatorname{ch}_2^\beta(E)-\frac{\alpha^2}{2}d\operatorname{ch}_0(E)}
{H^2\operatorname{ch}_1^\beta(E)}.
\]

In the convention of [Bayer–Macrì–Stellari, Conjecture 4.1, equation (10)](https://arxiv.org/pdf/1410.1585v2#page=14), the proposed inequality for tilt-semistable objects is \(Q_{\alpha,\beta}\ge0\), where

\[
Q_{\alpha,\beta}(E)
=\alpha^2\overline\Delta_H(E)
+4\bigl(H\operatorname{ch}_2^\beta(E)\bigr)^2
-6\bigl(H^2\operatorname{ch}_1^\beta(E)\bigr)\operatorname{ch}_3^\beta(E),
\]

\[
\overline\Delta_H(E)
=\bigl(H^2\operatorname{ch}_1(E)\bigr)^2
-2d\operatorname{ch}_0(E)\,H\operatorname{ch}_2(E).
\]

Direct substitution of (2) gives the exact expression

\[
Q_{\alpha,\beta}(F)
=(r+1)d^2\bigl(\alpha^2+\beta^2+\beta\bigr).
\tag{8}
\]

For \(-1<\beta<0\), slope stability puts \(F\) and \(\mathcal O_X\) in the torsion part of the tilted heart \(\operatorname{Coh}^\beta(X)\), while \(\mathcal O_X(-H)\) lies in its torsion-free part. Thus (1) becomes the short exact sequence

\[
0\to\mathcal O_X^s\to F\to\mathcal O_X(-H)[1]\to0
\quad\text{in }\operatorname{Coh}^{\beta}(X).
\tag{9}
\]

Its slopes satisfy

\[
\nu_{\alpha,\beta}(\mathcal O_X)
-\nu_{\alpha,\beta}(F)
=\frac{\alpha^2+\beta^2+\beta}
{2\beta(1-r\beta)}.
\tag{10}
\]

The denominator is negative on this interval. Therefore \(\mathcal O_X^s\) destabilizes \(F\) throughout

\[
\alpha^2+\left(\beta+\frac12\right)^2<\frac14,
\]

which is exactly the region where (8) is negative. On the boundary semicircle the factors in (9) have equal tilt slope. Line bundles, or their appropriate shifts, are tilt-stable here by [Bayer–Macrì–Stellari, Corollary 3.11](https://arxiv.org/pdf/1410.1585v2#page=12), so \(F\) is strictly tilt-semistable on that boundary. This is an actual wall, not only a numerical equality of slopes.

The wall calculation does not assume BMT. It explains why the conjectural inequality cannot bound the primitive section count using this bundle: every numerical violation is already excluded from its semistability domain by (9), and the primitive specialization (6) is identically saturated. The conclusion is confined to this natural dual-span construction; it does not preclude a different sheaf or a different consequence of stability theory from supplying new information.
