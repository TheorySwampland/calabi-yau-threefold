# A curve selector and its stability obstruction

Date: 2026-10-28. Status: new deductions with explicit hypotheses, awaiting independent review. No uniform selector on arbitrary Calabi–Yau threefolds is constructed.

This continues [the numerical twist criterion](numerical-twist.md) beyond its spectral formula. There is an unconditional geometric mechanism: a primitive subcanonical curve of bounded genus gives a bounded primitive cube through a stable rank-two vector bundle. The currently available general corrected BMT inequality does not force the required curve. A second natural test object, the logarithmic cotangent bundle of a primitive section, gives a sharper conditional inequality whose lost term can be identified exactly.

## Convention and source

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be an ample generator modulo torsion. Set

\[
d=H^3,\qquad c=c_2(X)H,\qquad e=-\frac{c_3(X)}2=h^{2,1}(X)-1.
\tag{1}
\]

For an object \(E\), write \(\operatorname{ch}^\beta(E)=e^{-\beta H}\operatorname{ch}(E)\), and use the first tilted heart \(\operatorname{Coh}^\beta(X)\) and slope

\[
\nu_{\alpha,\beta}(E)=
\frac{H\operatorname{ch}_2^\beta(E)-\frac{\alpha^2}{2}d\operatorname{ch}_0(E)}
{H^2\operatorname{ch}_1^\beta(E)},\qquad \alpha>0.
\tag{2}
\]

The uncorrected BMT expression is

\[
Q_{\alpha,\beta}(E)=\alpha^2\overline\Delta_H(E)
+4\bigl(H\operatorname{ch}_2^\beta(E)\bigr)^2
-6\bigl(H^2\operatorname{ch}_1^\beta(E)\bigr)\operatorname{ch}_3^\beta(E),
\tag{3}
\]

\[
\overline\Delta_H(E)
=\bigl(H^2\operatorname{ch}_1(E)\bigr)^2
-2d\operatorname{ch}_0(E)\,H\operatorname{ch}_2(E).
\tag{4}
\]

Two inputs must be distinguished.

* The assertion \(Q_{\alpha,\beta}(E)\ge0\) for all tilt-semistable objects is an **additional hypothesis** here. It is not supplied by this unit's three authoritative papers. The convention is [Bayer–Macrì–Stellari, v2, Conjecture 4.1](https://arxiv.org/pdf/1410.1585v2#page=14).
* The external preprint [Li–Liu–Perry–Zhao, *Generalized Bogomolov–Gieseker inequalities via Frobenius*, v1, 2026-10-13, Theorem 1.1 and Remark 5.4](https://arxiv.org/html/2610.18595v1) gives instead

\[
Q_{\alpha,\beta}(E)
+6\bigl(H^2\operatorname{ch}_1^\beta(E)\bigr)
\mathsf C\sqrt{\overline\Delta_H(E)}\ge0.
\tag{5}
\]

On a Calabi–Yau threefold one may use \(\mathsf C=96m^2\) when \(mH\) is very ample. Thus the classical uniform very-ampleness of \(10H\), recalled in [Bayer–Macrì–Stellari, introduction, p. 5](https://arxiv.org/pdf/1410.1585v2#page=5), gives the single constant \(\mathsf C=9600\) throughout the present ample setting. This is an application of an externally sourced preprint theorem, not a replacement of the authority assigned to the supplied input.

The distinction concerns the size of the error, not merely whether a stability condition exists. In the tests below, that error remains large enough to allow unbounded primitive degree.

## An unconditional geometric selector

**Proposition.** Suppose there is a nonempty locally complete intersection curve \(C\subset X\), pure of dimension one, with an isomorphism

\[
\omega_C\simeq\mathcal O_C(H).
\tag{6}
\]

Put \(\delta=H\cdot C\) and \(g=p_a(C)\). Then

\[
\boxed{d\le4\delta=8(g-1).}
\tag{7}
\]

No BMT inequality is needed.

**Proof.** The Hartshorne–Serre extension in this situation can be obtained directly. Local duality for the codimension-two regular immersion gives

\[
\mathcal E\!xt^2_X(\mathcal O_C(H),\mathcal O_X)
\simeq\omega_C\otimes\mathcal O_C(-H)\simeq\mathcal O_C,
\]

with the lower sheaf Ext groups zero. Moreover \(H^1(X,\mathcal O_X(-H))=H^2(X,\mathcal O_X(-H))=0\), by Kodaira vanishing and Serre duality. The long exact Ext sequence and local-to-global spectral sequence therefore identify

\[
\operatorname{Ext}^1_X(I_C(H),\mathcal O_X)
\simeq H^0(C,\mathcal O_C).
\tag{8}
\]

Lift the unit section under (8). It gives

\[
0\longrightarrow\mathcal O_X\longrightarrow E
\longrightarrow I_C(H)\longrightarrow0.
\tag{9}
\]

The bundle \(E\) is locally free: in a local Koszul presentation of the lci ideal, the extension parameter is a unit, so the middle module is free of rank two. Its Chern classes satisfy

\[
\operatorname{rk}E=2,\qquad c_1(E)=H,\qquad c_2(E)=[C].
\tag{10}
\]

The bundle is slope-stable. A destabilizing rank-one subsheaf would have determinant \(\mathcal O_X(aH)\otimes T\), where \(a\ge1\) and \(T\) is torsion. Its map to \(E\) extends to the determinant line bundle across codimension two. There are no maps from this line bundle to either term on the right of (9): the map to \(\mathcal O_X\) vanishes by negativity, while

\[
H^0\bigl(X,I_C((1-a)H)\otimes T^{-1}\bigr)=0.
\tag{11}
\]

For \(a>1\), this again follows by negativity. For \(a=1\), a nonzero section of a numerically trivial line bundle has no zero divisor, trivializes the line bundle, and cannot vanish on the nonempty curve. This proves (11) and stability.

Ordinary Bogomolov–Gieseker now gives

\[
0\le\bigl(4c_2(E)-c_1(E)^2\bigr)H=4\delta-d.
\tag{12}
\]

Finally \(C\) is Gorenstein and (6) gives \(\delta=\deg\omega_C=2p_a(C)-2\). This proves (7). \(\square\)

Consequently, if every threefold in a rank-one collection contains such a curve with \(p_a(C)\le G\), the collection has \(\eta(X)=d\le8(G-1)\), hence finitely many of the specified deformation classes by the retained volume criterion. This is a geometric existence problem about curves with a prescribed dualizing bundle. It is not an assumption that a small polarization already exists.

The proposition does not prove that such curves always exist, nor that their genus can be bounded. General high-degree existence theorems for vector bundles do not provide the needed bound on \(c_2(E)H\). Curves cut out by two sections of \(H\) have \(\omega_C=\mathcal O_C(2H)\), so they do not supply (6).

## The curve ideal test

For any pure one-dimensional closed subscheme \(C\), let \(\delta=HC\) and \(z=p_a(C)-1\). Riemann–Roch gives

\[
\operatorname{ch}(I_C)=(1,0,-[C],z).
\tag{13}
\]

Direct expansion of (3) gives

\[
\boxed{
Q_{\alpha,\beta}(I_C)
=2d\delta(\alpha^2+\beta^2)+6\beta dz+4\delta^2.
}
\tag{14}
\]

There is a convenient slice on which tilt-stability needs no new wall-control hypothesis. The rank-one sheaf \(I_C(H)\) is slope-stable and has the smallest positive integral first-Chern degree \(H^2c_1=d\). The primitive-first-Chern lemma, used explicitly in [Bayer–Macrì–Stellari, Example 4.4](https://arxiv.org/pdf/1410.1585v2#page=15), therefore makes it tilt-stable at \((\alpha,0)\) for every \(\alpha>0\).

Tensoring (14) by \(H\) and sending \(\alpha\) to zero gives the following precise alternatives:

\[
\begin{array}{ll}
\text{Uncorrected BMT:}&
\displaystyle z\le\frac\delta3+\frac{2\delta^2}{3d},\\[6pt]
\text{Corrected theorem (5):}&
\displaystyle z\le\frac\delta3+\frac{2\delta^2}{3d}
+\mathsf C\sqrt{2d\delta}.
\end{array}
\tag{15}
\]

These formulas follow from (3)–(5), with \(\overline\Delta_H(I_C(H))=2d\delta\). In particular, under uncorrected BMT, any curve with \(3z>\delta\) would give

\[
d\le\frac{2\delta^2}{3z-\delta}.
\tag{16}
\]

For the subcanonical curve in (6), \(z=\delta/2\), so (16) is exactly \(d\le4\delta\). Thus the stability inequality reproduces the unconditional rank-two bundle argument in this natural sector; it does not improve it.

For fixed \(\delta,z\), the corrected bound in (15) permits arbitrarily large \(d\), even with \(\mathsf C\) uniform. Its square-root term grows rather than decays. A stronger inequality for these particular ideal sheaves, or a geometric construction controlling their degree and genus, remains necessary.

The usual complete-intersection curves cannot force a degree bound through the uncorrected test either. If \(C\) is cut out by divisors in \(|aH|\) and \(|bH|\), then \(\delta=ab d\) and \(z=ab(a+b)d/2\). The first inequality in (15) reduces to

\[
3(a+b)\le2+4ab,
\tag{17}
\]

which holds for all integers \(a,b\ge1\), since its difference is \(4(a-1)(b-1)+a+b-2\). Every occurrence of \(d\) cancels.

## A logarithmic cotangent test

First suppose \(\Omega_X^1\) is slope-stable and a smooth divisor \(S\in|H|\) exists. The residue sequence

\[
0\longrightarrow\Omega_X^1\longrightarrow\Omega_X^1(\log S)
\longrightarrow\mathcal O_S\longrightarrow0
\tag{18}
\]

suggests a natural test. Smoothness of this primitive section is not inferred from freeness of a higher multiple. The following construction handles the singular primitive divisor directly, using a torsion-free sheaf rather than assuming that its reflexive logarithmic extension has the same Chern character.

**Lemma.** Assume \(\Omega_X^1\) is slope-stable. Every nonzero effective divisor \(D\in|H|\) gives a torsion-free slope-stable sheaf \(G_D\) of rank three in an exact sequence

\[
0\longrightarrow\Omega_X^1\longrightarrow G_D
\longrightarrow\mathcal O_D\longrightarrow0.
\tag{18a}
\]

In particular \(c_1(G_D)=H\). A nonzero effective \(D\) always exists.

**Proof.** Riemann–Roch, Kodaira vanishing and \(c\ge0\) give \(h^0(X,H)=d/6+c/12>0\). Primitivity forces every member of \(|H|\) to be irreducible and reduced: in a decomposition \(D=\sum m_iD_i\), each prime has numerical class \(a_iH\) with \(a_i\in\mathbf Z_{>0}\), so \(\sum m_i a_i=1\).

On a chart where \(D=(f=0)\), define \(G_D\) as the subsheaf of meromorphic one-forms generated by \(\Omega_X^1\) and \(df/f\). These definitions glue because changing \(f\) by a unit changes \(df/f\) by a regular form. There is a local presentation

\[
G_D=\bigl(\Omega_X^1\oplus\mathcal O_X\bigr)
/\mathcal O_X\cdot(-df,f).
\tag{18b}
\]

To check that this presentation embeds in meromorphic forms, a relation \(f\omega+a\,df=0\) forces \(f\mid a\). Indeed, the local regular ring is factorial and \(f\) is square-free in characteristic zero; at the generic point of each factor of \(f\), some component of \(df\) is a unit modulo that factor. Thus the displayed relation generates the kernel. The sheaf is coherent and torsion-free, and its quotient by regular forms is \(\mathcal O_X/(f)\), proving (18a).

Let \(A\subset G_D\) have rank one or two, and set \(B=A\cap\Omega_X^1\). Its rank equals that of \(A\). Stability of \(\Omega_X^1\) and primitivity make the coefficient of \(H\) in \(c_1(B)\) at most \(-1\). The image in \(\mathcal O_D\) contributes either zero or \([D]=H\) to the first Chern class. Hence \(\mu_H(A)\le0<d/3=\mu_H(G_D)\). This proves stability. \(\square\)

For smooth \(D\), this is exactly \(\Omega_X^1(\log D)\). For normal \(D\), its singular locus has codimension at least three in \(X\); the length-one local presentation (18b) gives depth at least two there, so \(G_D\) is already reflexive. For a nonnormal divisor it need not be reflexive. Its hull adds a quotient of dimension at most one and can alter \(\operatorname{ch}_2\) and \(\operatorname{ch}_3\). That replacement is unnecessary: the primitive-first-Chern lemma accepts slope-stable torsion-free sheaves, as it does the curve ideals above.

The cotangent-stability hypothesis holds in the rank-one positive-Chern sector. The standard holonomy argument is also recorded in the prior [primitive extension note](../../calabi-yau-threefold-deformation-finiteness/work/rank-one-nonextendability.md#the-discriminant-calculation): a finite Beauville–Bogomolov cover in dimension three is either of irreducible \(\mathrm{SU}(3)\) type, a product of a K3 surface and an elliptic curve, or an abelian threefold. The abelian case gives \(c=0\). In the product case the two factor directions are preserved by deck transformations and their averaged ample classes descend to two independent nef classes, contradicting \(\rho(X)=1\). Thus \(c>0\) leaves irreducible holonomy, and the Ricci-flat Hermitian–Einstein cotangent bundle is slope-stable. No smooth primitive divisor is needed for (18a).

The exact sequence gives

\[
\operatorname{ch}(G_D)
=\left(3,H,-c_2(X)-\frac{H^2}{2},e+\frac d6\right),
\qquad
\overline\Delta_H(G_D)=4d^2+6dc.
\tag{19}
\]

The same primitive-first-Chern lemma makes \(G_D\) tilt-stable at \((\alpha,0)\) for every \(\alpha>0\). Thus this test avoids any assumption that ordinary slope stability persists at an unspecified small-volume point.

Under uncorrected BMT, taking \(\alpha\to0\) in (3) gives

\[
\boxed{d(3e-2c)\le2c^2.}
\tag{20}
\]

In particular \(3e>2c\) would force

\[
d\le\frac{2c^2}{3e-2c}.
\tag{21}
\]

This is a concrete conditional restriction on the ordinary Chern data of a primitive rank-one threefold with \(c>0\). It is not a consequence of the ordinary discriminant inequality, whose left-hand side on \(G_D\) is \(4d^2+6dc>0\).

The corrected theorem yields only

\[
\boxed{
d(3e-2c)
\le2c^2+3\mathsf C d\sqrt{4d^2+6dc}.
}
\tag{22}
\]

For fixed \(c,e\), the additional term is asymptotic to \(6\mathsf C d^2\), so (22) does not bound \(d\). The distinction is particularly sharp here because tilt-stability of the test object is already proved. To recover (21), an object-specific replacement for the third-character error would have to be smaller than the positive gap \(e-2c/3\); the current error \(\mathsf C\sqrt{4d^2+6dc}\) grows linearly with \(d\).

No assertion of uncorrected BMT on the unrestricted class is made. Nor do (20)–(21) bound the whole rank-one sector: the branch \(3e\le2c\) remains even if uncorrected BMT is assumed.

## A positive consequence of the corrected theorem

Using the external preprint theorem (5) as stated, the sheaf construction gives a genuine estimate without assuming uncorrected BMT. Dividing (22) by \(3d\) yields

\[
e\le\frac{2c+2c^2/d}{3}
+\mathsf C\sqrt{4d^2+6dc}.
\tag{22a}
\]

The same uniform very-ampleness of \(10H\) used to set \(\mathsf C=9600\) supplies a simple bound on \(c\). A smooth surface in \(|10H|\), adjunction, and Noether's inequality give

\[
c\le400d+\frac{36}{10}\le404d.
\tag{22b}
\]

This is the ample specialization of the surface calculation in [the numerical twist note](numerical-twist.md#exact-bound-from-the-spectrum). Substitution in (22a) gives

\[
\boxed{
h^{2,1}(X)\le1+K\,\eta(X),\qquad
K=109080+9600\sqrt{2428},\qquad \rho(X)=1.
}
\tag{22c}
\]

Here \(\eta(X)=d\) in rank one. If \(c=0\), the Ricci-flat Chern–Weil equality makes \(X\) a finite étale quotient of an abelian threefold, so \(c_3(X)=0\) and \(h^{2,1}(X)=1\); this branch also satisfies (22c). Thus (22c) does not need an additional fundamental-group restriction.

The scope of (22c) is source-sensitive: it uses the external 2026 preprint inequality and classical effective very-ampleness, but no uncorrected BMT conjecture or unproved small-volume stability of the test sheaf. Its constant is deliberately not optimized. Linear Hodge bounds in terms of polarized degree were already available from the prior [Chern-inequality route](../../calabi-yau-threefold-deformation-finiteness/work/rank-one-geometry.md#chern-inequality-and-its-direction); (22c) is a positive consequence of the new stable logarithmic sheaf, not a claim of the strongest such bound. Its direction remains \(h^{2,1}\) controlled by \(\eta\), and does not supply an upper bound on \(\eta\).

## Point and evaluation test

For a zero-dimensional subscheme \(Z\) of length \(\ell>0\),

\[
\operatorname{ch}(I_Z)=(1,0,0,-\ell),\qquad
\overline\Delta_H(I_Z)=0,\qquad
Q_{\alpha,\beta}(I_Z)=-6\ell\beta d.
\tag{23}
\]

On \(\beta<0\) the expression is nonnegative for every \(d\). On \(\beta>0\), the shifted object has the same negative quadratic expression, but there is an actual exact sequence in the tilted heart

\[
0\longrightarrow\mathcal O_Z\longrightarrow I_Z[1]
\longrightarrow\mathcal O_X[1]\longrightarrow0.
\tag{24}
\]

The subobject \(\mathcal O_Z\) has infinite tilt slope, while \(I_Z[1]\) has finite slope, so it destabilizes. The vanishing discriminant removes the correction in (5), but does not create a degree restriction.

The natural complete-evaluation bundle has already been treated in the prior [dual-span calculation](../../calabi-yau-threefold-deformation-finiteness/work/general-dual-span-bound.md). It is spherical and slope-stable, but its primitive BMT test is an equality; the numerical negative region of the full test is excluded by its actual evaluation-sequence wall. Those unchanged arguments are retained without redoing them.

## Next geometric target

The most concrete positive mechanism obtained here is (6)–(12): produce a bounded-genus lci curve whose dualizing bundle is the restriction of the primitive ample generator. This supplies an actual stable vector bundle and gives a degree bound without any unresolved stability inequality.

The logarithmic test isolates a different possibility: improve the third-character bound for the actual torsion-free sheaf \(G_D\), agreeing with \(\Omega_X^1(\log D)\) in the smooth case. Its primitive determinant already removes the tilt-stability uncertainty, and (22) identifies the error that prevents a bound. Neither the uniform corrected BMT theorem nor categorical existence alone supplies such an improvement.

These targets retain genuine geometric existence or analytic-estimate gaps. They do not assume that a derived equivalence transports the primitive polarization, and they do not identify finite-dimensional numerical K-theory with a bounded geometric category.
