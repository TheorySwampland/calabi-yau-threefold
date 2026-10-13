# A genus-one pencil on the zero-residue weak surface

## Result

Suppose the isotrivial holonomy reduction has produced an algebraic weak surface for a compact elliptic Kupka saddle-node, analytically equivalent to its zero-residue normal form. If the weak surface has uniruled normalization, its distinguished weak elliptic curve generates a genus-one pencil. The restricted foliation normal bundle is numerically nonzero. If the normalization is irrational ruled, the pencil is isotrivial.

The new point is the irrational ruled case. The weak normal Bott connection has an irregular pole with zero residue along the distinguished curve. This forces another horizontal adjunction-boundary component. That component removes the indecomposable ruled-surface obstruction to semiampleness of the torsion-normal elliptic curve.

These are derived statements with full arguments below, pending independent review. They neither assume that the weak normalization is rational nor produce trivial full holonomy along its elliptic fibers.

## Hypothesis

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a nondicritical codimension-one foliation with nef normal bundle \(N\) of numerical dimension one. Suppose:

* \(C\) is a compact smooth elliptic everywhere-Kupka saddle-node curve.
* Its transverse foliation is analytically orbitally equivalent to

    \[
    \omega_0=x\,dy-y^{k+1}\,dx,
    \qquad k\ge1.
    \tag{1}
    \]

* The strong surface has algebraic closure \(A\), with rational normalization resolution as in the previous strong-pencil construction.
* The convergent weak surface has an invariant prime algebraic closure \(B\).
* The normalization of \(B\) is uniruled.

The [weak algebraization note](isotrivial-weak-algebraization.md) supplies the analytic normal form and algebraic weak closure in the surviving finite-monodromy orders \(3,4,6\), once the rational-pullback alternative is excluded. The uniruled-normalization hypothesis is supplied separately by [the invariant-surface exclusion](singular-invariant-surface.md) in the full residual setting. It is stated explicitly here rather than assumed for every invariant surface on every Calabi–Yau threefold.

Let \(g:T\to B\subset X\) be the minimal resolution of the normalization, and let \(C_w\subset T\) be the distinguished weak lift. It maps isomorphically to \(C\), is smooth, and satisfies

\[
C_w^2=K_T\cdot C_w=0,
\qquad N_{C_w/T}\text{ is torsion}.
\tag{2}
\]

The weak torsion order equals the strong torsion order by Calabi–Yau curve adjunction.

## Adjunction boundary

The same conductor and cofactor construction used for the strong surface gives

\[
M:=g^*\mathcal O_X(B)\simeq\mathcal O_T(K_T+\Gamma),
\qquad
L:=g^*N\simeq\mathcal O_T(K_T+mC_w+E),
\tag{3}
\]

where

\[
m=k+1\ge2,\qquad \Gamma\ge0,\quad E\ge0,
\quad C_w\not\subset\operatorname{Supp}E.
\tag{4}
\]

The weak coefficient \(m\) is the total conductor/cofactor coefficient. If \(B\) is smooth along \(C\), it is supplied by the cofactor of (1) on \(x=0\); if the surface returns along its strong branch, it is the sum of the conductor coefficient one and the cofactor coefficient \(m-1\).

The Kupka derivative and Calabi–Yau adjunction give \(N|_C\simeq\mathcal O_C\). Consequently \(L\cdot C_w=0\), and (2)–(3) imply

\[
E\cdot C_w=0.
\tag{5}
\]

Thus \(E\) is disjoint from \(C_w\).

If \(B=A\), its normalization is rational by the hypothesis on the strong closure. This includes the possible returning case when the torsion order is one. If \(B\ne A\), the surface \(B\) has only its weak branch along \(C\): a strong branch would have Zariski closure \(A\) and force equality. It is therefore smooth along \(C\), and

\[
\operatorname{Supp}\Gamma\subset\operatorname{Supp}E.
\tag{6}
\]

In particular (6) holds whenever the weak normalization is irrational ruled. No equality or distinctness is inferred solely from the torsion order one. For torsion order greater than one, the earlier rational-pencil argument already gives \(A\ne B\).

## Rational normalization

If \(T\) is rational, the torsion-normal elliptic-curve lemma in [the strong-pencil note](kupka-genus-one-pencil.md) applies directly to \(C_w\). It gives a connected genus-one pencil with a multiple of \(C_w\) as a fiber. This argument uses the smooth reduced curve; the thickened singular scheme of the weak separatrix is irrelevant to it.

The restricted normal class is nonzero. Indeed, the residue exact sequence for \(K_T+C_w\), together with \(p_g(T)=q(T)=0\), gives a nonzero section of \(K_T+C_w\). Write its effective divisor as \(Z\). Equation (3) then gives

\[
L\sim Z+(m-1)C_w+E.
\tag{7}
\]

This is a nonzero effective divisor, since \(m\ge2\). It cannot be numerically trivial.

## Irrational normalization and the residue test

Assume \(T\) is irrational ruled. It has a ruling

\[
\pi:T\longrightarrow D
\]

over a curve of positive genus. The elliptic curve \(C_w\) cannot lie in a ruling fiber, because every irreducible component of such a fiber is rational. Riemann–Hurwitz therefore gives

\[
g(D)=1,\qquad
C_w\longrightarrow D\text{ is finite étale}.
\tag{8}
\]

Write its degree as \(d\ge1\), and write \(\ell\) for a general ruling fiber.

**Claim.** The residual divisor \(E\) has a horizontal component:

\[
E\cdot\ell\ge1.
\tag{9}
\]

Suppose instead that every component of \(E\) is vertical. By (6), so is the conductor contribution. Resolution-exceptional curves are rational, hence vertical for the ruling over the elliptic base. A general \(\ell\simeq\mathbf P^1\) therefore avoids all these loci and maps into the smooth part of \(B\). Its only intersections with the foliation singular locus are its \(d\) transverse intersections with \(C_w\).

On the weak surface \(x=0\), the normal variational equation of (1) is

\[
dx-x\frac{dy}{y^{k+1}}=0.
\]

Thus, with a choice of normal frame, its Bott connection has local form

\[
-\frac{dy}{y^{k+1}}.
\tag{10}
\]

This has residue zero. Analytic changes of the coordinate \(y\), and holomorphic changes of the normal frame, preserve that residue. The Kupka product has no extra term in the curve direction, so restriction to any curve in the weak surface transverse to \(C_w\), in particular \(\ell\), still has residue zero.

Away from those \(d\) points, the connection on \(M|_\ell\) is holomorphic. It is a meromorphic connection on a line bundle over \(\mathbf P^1\), all of whose polar residues vanish. The degree-residue identity gives

\[
\deg(M|_\ell)=-\sum_{p\in\ell}\operatorname{Res}_p\nabla=0.
\tag{11}
\]

But (3), (6), and verticality give

\[
\deg(M|_\ell)=K_T\cdot\ell+\Gamma\cdot\ell=-2,
\]

a contradiction. This proves (9). The identity (11) is the elementary residue formula for a meromorphic connection on a line bundle: connection forms change by logarithmic derivatives of transition functions, and their residue sum represents the negative first Chern degree. Irregular poles contribute through their residues, so the higher pole order in (10) does not evade the calculation.

Intersecting (3) with \(\ell\) now gives the quantitative consequence

\[
L\cdot\ell=-2+md+E\cdot\ell
\ge md-1\ge1.
\tag{12}
\]

Thus \(L\not\equiv0\) also in the irrational case. In particular the zero-restriction alternative is impossible for the algebraized zero-residue weak surface.

## Ruled-surface lemma

**Lemma.** Let \(\pi:T\to D\) be a smooth projective surface birationally ruled over an elliptic curve. Let \(C_0\subset T\) be a smooth elliptic curve mapping finite étale onto \(D\), with \(C_0^2=0\) and torsion normal bundle. If an effective divisor \(H\) disjoint from \(C_0\) has a horizontal component, then \(C_0\) is semiample.

First suppose \(C_0\) is a section. There is a birational contraction

\[
p:T\longrightarrow T_0
\tag{13}
\]

to a geometrically ruled surface which is an isomorphism near \(C_0\). Here is a direct way to choose its contractions. In any reducible ruling fiber \(F=\sum n_iR_i\), the section meets exactly one component, transversely, with multiplicity \(n_i=1\). Every component has negative self-intersection. If every \((-1)\)-component met the section, there would be at most one, of multiplicity one. All other components would satisfy \(R_i^2\le-2\), hence

\[
K_T\cdot R_i=-2-R_i^2\ge0.
\]

The sole possible \((-1)\)-component contributes \(-1\), giving \(K_T\cdot F\ge-1\), contrary to \(K_T\cdot F=-2\). Thus some \((-1)\)-component is disjoint from the section. Contract it and repeat. This proves (13), preserving the section's self-intersection and normal bundle.

The image \(\overline C_0\subset T_0\) remains a section with square zero and torsion normal bundle \(P\in\operatorname{Pic}^0(D)\). Its associated rank-two bundle, after twisting by a line bundle, fits into

\[
0\longrightarrow\mathcal O_D
\longrightarrow V
\longrightarrow P
\longrightarrow0.
\tag{14}
\]

If \(P\ne\mathcal O_D\), then \(H^1(D,P^{-1})=0\), so (14) splits. If \(P=\mathcal O_D\), it either splits or is the nontrivial self-extension.

The nontrivial self-extension is excluded by the horizontal divisor disjoint from the section. Indeed, its ruled surface minus the distinguished section is the nontrivial additive \(\mathcal O_D\)-torsor represented by the extension class in \(H^1(D,\mathcal O_D)\). The image of a horizontal component of \(H\), normalized, is a compact finite cover \(D'\to D\) contained in this complement. It trivializes the pulled-back torsor. Pullback on \(H^1(\mathcal O)\) for a finite map of smooth projective curves is injective in characteristic zero, because composition with trace is multiplication by its degree. This contradicts nontriviality of the extension.

Hence

\[
T_0\simeq\mathbf P(\mathcal O_D\oplus P),
\qquad P\text{ torsion}.
\]

The two disjoint distinguished sections have line bundles differing by the pullback of \(P\). Some positive multiples of them are therefore linearly equivalent. They give a basepoint-free pencil, proving that \(\overline C_0\) is semiample. Since all contractions in (13) were disjoint from \(C_0\), its line bundle is the pullback of that of \(\overline C_0\), so \(C_0\) is semiample on \(T\).

For a general étale multisection \(C_0\to D\), make the finite étale base change by this curve. A connected finite étale cover between elliptic curves is an isogeny after choosing origins and is Galois with translation deck group. Thus the inverse image of \(C_0\) is a disjoint union of sections. Each has torsion normal bundle and is disjoint from the pullback of \(H\), so the section argument makes each semiample. Their sum, the pullback of \(C_0\), is semiample as well.

Semiampleness descends under the finite étale covering. For completeness, choose a common globally generated power upstairs. At a point downstairs, a linear combination of its sections can be chosen nonzero at every point of the finite fiber. Its norm gives a section of a fixed power downstairs nonzero at that point. Hence that fixed power is globally generated. This proves the lemma.

## Weak pencil and regular fiber

Apply the lemma with \(C_0=C_w\) and \(H=E\), using (2), (5), (8), and (9). It gives a morphism defined by a multiple of \(C_w\). Its connected-fiber factor has base \(\mathbf P^1\): a positive-genus base would force every rational ruling fiber to be contracted and hence make the morphism factor through \(\pi:T\to D\), contradicting that \(C_w\) is both horizontal for \(\pi\) and contained in a fiber of the new morphism.

Thus there is a connected genus-one fibration

\[
f_w:T\longrightarrow\mathbf P^1
\tag{15}
\]

with a multiple of \(C_w\) as a fiber. The general connected fiber is elliptic by (2) and adjunction. It maps to the fixed elliptic ruling base \(D\) with fixed finite degree. Those maps are étale, so there are only finitely many possible isomorphism classes of the fibers. The pencil (15) is therefore isotrivial.

This proves existence of the weak pencil for both possible uniruled normalizations. In both cases \(L\not\equiv0\). Since \(L\) is nef, \(L^2=0\), and \(L\cdot C_w=0\), the Hodge index theorem gives

\[
L\equiv aC_w,\qquad a>0.
\tag{16}
\]

Every component of \(E\) is vertical for the weak pencil. The full conductor/cofactor boundary is also vertical, including \(C_w\) itself when a returning branch contributes conductor there. All resolution-exceptional curves are disjoint from \(C_w\), since the normalization is smooth along its distinguished lift, and are vertical too.

A general weak-pencil fiber \(F_w\) therefore maps to a smooth embedded elliptic curve in the regular foliation locus. Equations (3) and adjunction give

\[
L|_{F_w}\simeq M|_{F_w}\simeq\mathcal O_{F_w}.
\tag{17}
\]

The conclusion is a second compact genus-one family together with positive restricted normal class. It does not assert rationality of its normalization or nontrivial finite elliptic monodromy when that normalization is irrational.

## Remaining comparison

In the local normal form (1), a multivalued leaf coordinate can be expressed using

\[
x\exp\!\left(\frac{1}{k y^k}\right).
\]

This suggests comparing strong-fiber parabolic flow times with the linear holonomy of the weak family. A global conclusion requires identifying the relevant finite-index cycle groups and controlling the weak family's linear character. Those comparisons are not proved here.

The presence of both algebraic surfaces and both genus-one pencils does not itself provide a global closed meromorphic defining form or an effective multiple of \(N\). The surviving obstruction has nevertheless been narrowed: the weak closure has positive restricted normal class and carries regular compact elliptic fibers, even when its normalization is irrational ruled.
