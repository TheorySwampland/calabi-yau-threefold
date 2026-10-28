# A nilpotent boundary of the primitive Serre locus

Date: 2026-10-28. Status: explicit construction and deductions at the stated scope, awaiting independent review. No genus-decreasing locally free bundle or uniform genus bound is obtained.

## Result

Let \(X\) belong to the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), let \(\rho(X)=1\), and let \(H\) generate the numerical divisor lattice with \(d=H^3\). Use the [universal primitive Serre curve](serre-curve-existence.md), with \(m\ge2\), smooth connected complete-intersection support \(Z\in|mH|\cap|mH|\), and primitive-subcanonical double ribbon \(C\). Put

\[
L=\mathcal O_Z((2m-1)H)=\omega_Z\otimes\mathcal O_Z(-H).
\]

The square-zero ideal of \(Z\) in \(C\) is \(L\), and \(H^0(Z,L)\ne0\). Choose any nonzero \(n\in H^0(Z,L)\), and regard it as a global nilpotent section of \(\mathcal O_C\).

**Theorem.** There is a flat one-parameter family \(F_t\) of slope-stable rank-two torsion-free sheaves with determinant \(H\), a unique section, and

\[
c_2(F_t)=2m^2H^2,\qquad c_3(F_t)=0.
\tag{1}
\]

For \(t\ne0\), \(F_t\) is locally free and its section has zero scheme exactly \(C\). The special member \(F_0\) has a stable reflexive hull \(R_n\) and an exact sequence

\[
0\longrightarrow F_0\longrightarrow R_n
\longrightarrow\mathcal O_Z(2mH)\longrightarrow0.
\tag{2}
\]

The hull has a unique section with zero curve \(Z\), and

\[
\det R_n=H,\qquad
c_2(R_n)=m^2H^2,\qquad
c_3(R_n)=(2m-1)m^2d>0.
\tag{3}
\]

Its singularity sheaf \(\mathcal E\!xt^1_X(R_n,\mathcal O_X)\) is supported at the zero divisor of \(n\), and its length is the last number in (3). Thus an actual stable curve-quotient boundary exists, and taking its reflexive hull halves the second-Chern degree. The hull is singular, so the [locally free hull descent criterion](serre-genus-descent.md#a-genuine-boundary-descent-criterion) does not apply.

For the universal choice \(m=10\), the respective second-Chern degrees are \(200d\) and \(100d\), while the isolated singularity length is \(1900d\).

## Extension parameter

The ribbon sequence and adjunction are

\[
0\longrightarrow L\longrightarrow\mathcal O_C\longrightarrow\mathcal O_Z\longrightarrow0,
\qquad \omega_C\simeq\mathcal O_C(H).
\tag{4}
\]

Kodaira vanishing and Serre duality give \(H^1(X,-H)=H^2(X,-H)=0\). The global extension groups are therefore

\[
\begin{aligned}
\operatorname{Ext}^1_X(I_C(H),\mathcal O_X)
&\simeq H^0(C,\omega_C(-H))\simeq H^0(C,\mathcal O_C),\\
\operatorname{Ext}^1_X(I_Z(H),\mathcal O_X)
&\simeq H^0(Z,\omega_Z(-H))=H^0(Z,L).
\end{aligned}
\tag{5}
\]

The map between these extension groups induced by \(I_C(H)\hookrightarrow I_Z(H)\) is the inclusion of the nilpotent ideal in (4). One way to see this is finite duality for \(Z\hookrightarrow C\): the image of \(\omega_Z(-H)\to\omega_C(-H)\) is the annihilator of \(I_{Z/C}\); on a double ribbon, that annihilator is precisely \(I_{Z/C}=L\).

The line bundle \(L\) has positive Euler characteristic:

\[
\chi(Z,L)=(m-1)m^2d>0.
\tag{6}
\]

Indeed \(g(Z)=m^3d+1\) and \(\deg L=(2m-1)m^2d\). Thus a nonzero \(n\) as above always exists; no effectiveness assumption beyond the existing construction is added.

Choose the family of extension classes

\[
e_t=t\cdot1+n\in H^0(C,\mathcal O_C),
\qquad
0\longrightarrow\mathcal O_X\longrightarrow F_t
\longrightarrow I_C(H)\longrightarrow0.
\tag{7}
\]

This is an algebraic family of extensions with flat end terms, so its middle term is flat over \(\mathbf A^1\). If \(t\ne0\), the class is a unit, since \(n^2=0\) and

\[
(t+n)^{-1}=t^{-1}-t^{-2}n.
\]

More globally, the projective extension pencil \([a:b]\mapsto[a\cdot1+b n]\) contains the original Serre bundle at \([1:0]\) and the special extension at \([0:1]\). It is realized by the universal extension after the usual \(\mathcal O_{\mathbf P^1}(1)\) twist of its first term. Every point with \(a\ne0\) is locally free. Thus the displayed special member lies in the same Brill–Noether component as the original universal bundle, not merely in a moduli space with matching Chern data.

For a codimension-two lci ideal \((a,b)\), the local extension has presentation with relation \((e_t,a,b)\). It is free exactly when the image of \(e_t\) in \(\mathcal O_C\) is a unit. Consequently \(F_t\) is locally free for every \(t\ne0\), and its distinguished section has zero scheme \(C\).

The extension at \(t=0\) is the pullback, along \(I_C(H)\hookrightarrow I_Z(H)\), of

\[
0\longrightarrow\mathcal O_X\longrightarrow R_n
\longrightarrow I_Z(H)\longrightarrow0
\tag{8}
\]

with class \(n\). Since \(I_Z/I_C=L\), the pullback square gives

\[
R_n/F_0=(I_Z/I_C)(H)=L(H)=\mathcal O_Z(2mH),
\]

proving (2).

## Reflexive hull and stability

At a point of \(Z\), write its ideal as \((x,y)\), and let \(\widetilde n\) be a local lift of \(n\). Up to signs and invertible changes of generators, (8) has presentation

\[
0\longrightarrow\mathcal O_X
\xrightarrow{(\widetilde n,x,y)}\mathcal O_X^{\oplus3}
\longrightarrow R_n\longrightarrow0.
\tag{9}
\]

The section \(n\) is nonzero on the connected smooth curve \(Z\), so its zero scheme is finite. Off that zero scheme one entry in (9) is a unit. At a zero, \(x,y,\widetilde n\) is a regular sequence in the regular local ring of the smooth threefold. The cokernel is torsion-free of depth two, and is locally free in codimension two. Hence it is reflexive. Since (2) has a quotient supported in codimension two, \(F_0^{**}=R_n\).

Both \(Z\) and \(C\) are nonempty, and their ideals have no sections at nonpositive numerical degree. It follows from (7)–(8) that, for every torsion line bundle \(T\) and every \(k\ge1\),

\[
H^0(X,R_n(-kH)\otimes T)=0,
\qquad
H^0(X,F_t(-kH)\otimes T)=0\quad(t\ne0).
\tag{10}
\]

For the locally free or reflexive sheaves in (10), a map from a rank-one subsheaf extends to its determinant line bundle across codimension two. A destabilizing determinant would have numerical class \(kH\) with \(k\ge1\), contradicting (10). Thus \(R_n\) and every \(F_t\), \(t\ne0\), are slope-stable. Since \(F_0\subset R_n\) has the same rank and determinant, \(F_0\) is also slope-stable. In particular it is a valid stable point in the Gieseker compactification.

The existing low-degree ideal calculation gives \(H^0(I_C(H))=0\), while the complete-intersection resolution gives \(H^0(I_Z(H))=0\) for \(m\ge2\). The two extension sequences therefore give

\[
h^0(F_t)=h^0(R_n)=1.
\tag{11}
\]

In particular, the degeneration preserves a genuine section at every stage.

## Chern and singularity defect

The Serre sequence (8) gives

\[
c_2(R_n)=[Z],\qquad
c_3(R_n)=2g(Z)-2-HZ=(2m-1)m^2d.
\tag{12}
\]

Alternatively, dualizing (9) gives a local description

\[
\mathcal E\!xt^1_X(R_n,\mathcal O_X)
\simeq \mathcal O_X/(x,y,\widetilde n)
\]

up to an irrelevant line-bundle twist. Its length is exactly \(\deg\operatorname{div}(n)=\deg L\), agreeing with (12). The zeros cannot be removed by choosing another nonzero section: every such section has a divisor of this fixed positive degree.

The quotient in (2) has

\[
q=[Z],\qquad
\chi\bigl(\mathcal O_Z(2mH)\bigr)=m^3d.
\]

Hence the general boundary identity is verified exactly:

\[
c_3(F_0)=c_3(R_n)+Hq-2\chi(R_n/F_0)
=(2m-1)m^2d+m^2d-2m^3d=0.
\tag{13}
\]

The half-degree hull is not a primitive-subcanonical Serre bundle. Its section vanishes on \(Z\), whose canonical bundle is \(2mH|_Z\); the difference from \(H|_Z\) is the effective zero divisor of \(n\). The decrease of \(c_2\) is therefore accompanied by a positive canonical defect, rather than by the desired arithmetic-genus decrease within the primitive-subcanonical locus.

A flat deformation of \(R_n\) itself cannot make it locally free of rank two: flatness preserves \(c_3\), while a locally free rank-two bundle has \(c_3=0\). Any successful continuation must change the sheaf before smoothing and account for this defect.

## General ribbon form

The same extension argument applies to any primitive-subcanonical lci double ribbon \(C\) with smooth connected support \(Z\), square-zero ideal

\[
L=\omega_Z\otimes\mathcal O_Z(-H),
\]

and a nonzero global nilpotent section \(n\in H^0(Z,L)\). It produces a curve quotient \(L(H)=\omega_Z\), and a reflexive hull with \(c_2=[Z]\) and \(c_3=\deg L\). The hull is locally free exactly when \(n\) has no zero. That case forces \(L\simeq\mathcal O_Z\), so the reduced support already satisfies \(\omega_Z\simeq H|_Z\).

Thus the nilpotent boundary realizes the missing curve quotient, but a locally free outcome through this operation alone requires the desired primitive-subcanonical support in advance. The universal ribbon lies in the positive-defect case. Removing that isolated defect while keeping the half-degree second Chern class is the focused remaining question.

## Point correction does not preserve the selector

The [section obstruction](serre-derived-boundary.md#result) closes the most direct correction of this singular hull. For every finite-length quotient \(R_n\twoheadrightarrow T\), its kernel \(P\) is excluded from the closure of stable locally free rank-two sheaves with determinant \(H\) and a nonzero section. This statement includes nongeneral \(n\) with even zero multiplicities.

The numerical balance alone would require

\[
2\operatorname{length}T=(2m-1)m^2d,
\tag{14}
\]

and would preserve the desired half-degree second Chern class. The extra obstruction comes from the section: \(h^0(R_n)=1\) forces any retained section of \(P\) to be the original one. Its quotient then defines the smooth reduced curve \(Z\) with added zero-dimensional structure. A flat family of pure curves cannot acquire an isolated point, or an embedded point on smooth multiplicity-one support. The companion note proves the latter assertion by a finite local projection to \(\mathbf C[[z,t]]\): purity and parameter flatness give a torsion-free rank-one finite algebra, and normality of the base ring forces that algebra to be the base ring itself.

Thus the actual curve-quotient degeneration (2) does not admit a further point-only repair inside the primitive Serre locus. The obstruction is stronger than the nonzero \(c_3(R_n)\): it remains after the candidate correction has numerical \(c_3=0\).

There is a complementary boundary in the [fixed-support ribbon parameter family](serre-ribbon-boundary.md). If the two defining conormal sections acquire a common zero divisor of length \(\ell\), the actual stable flat limit has the same \(c_2=2m^2H^2\), a point quotient of length \(\ell\), and a singular reflexive hull with \(c_3=2\ell\). This boundary is smoothable within the section-bearing family, but it does not lower the degree. Its section has a multiple curve as zero support, so it is outside the smooth-support hypothesis of the obstruction above.

Together the two constructions distinguish an actual boundary that lowers the hull's degree from an actual boundary with a point defect that smooths while retaining the section. Neither combines the required two properties. A remaining genus descent must change the section's support geometry, use another curve-supported correction, or construct a different section-bearing bundle; it cannot be obtained by repairing only the isolated singularities of the displayed half-degree hull.
