# Primitive section-ring presentation

Author: Lacia. Date: 2026-10-28. Status: a new deduction from the stated base-point-freeness theorem and elementary graded algebra; independent review pending.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold and let \(H\) be an ample integral line bundle. Write

\[
R=R(X,H)=\bigoplus_{n\geq0}H^0(X,nH),\qquad d=H^3.
\]

The full section ring, with its original \(H\)-grading, has a weighted polynomial presentation whose variable degrees are at most \(16\) and whose defining relation degrees are at most \(32\). No replacement of \(H\) by a power is made in this presentation.

More precisely, four suitable sections of \(4H\) give a polynomial subring

\[
P=\mathbf C[s_0,s_1,s_2,s_3]\subset R,\qquad \deg s_i=4,
\]

over which \(R\) is free of rank \(256d\). Its Artinian reduction is Gorenstein of socle degree \(16\), and is smoothable as a finite scheme. Lifting an Artinian basis and writing its multiplication table proves the asserted presentation bounds.

For the rank-one problem, this preserves the primitive polarization and its class-group information. It bounds the degrees of algebraic data, but does not bound their number. The missing numerical bound is still the number of generators, equivalently the primitive volume. No unbounded family or volume bound is constructed here.

## Free presentation over four parameters

[Liu, *Note on quasi-polarized canonical Calabi–Yau threefolds*, Theorem 2, printed p. 415](https://www.numdam.org/item/10.5802/crmath.55.pdf), proves that \(4H\) is globally generated. Its hypotheses include the present smooth ample case. Choose four general sections \(s_i\in H^0(X,4H)\) with no common zero. This is possible because \(\dim X=3\).

Kodaira vanishing, Serre duality and the strict Calabi–Yau conditions give

\[
H^1(X,nH)=H^2(X,nH)=0\qquad(n\in\mathbf Z).
\tag{1}
\]

The full section ring is normal and Cohen–Macaulay of dimension four, and

\[
\omega_R\simeq R,\qquad a(R)=0.
\tag{2}
\]

These statements hold without normal generation of \(H\). The exact section-ring inputs are [Watanabe, *Some remarks concerning Demazure’s construction of normal graded rings*, Corollary 2.4 and Theorem 2.8, printed pp. 207–208](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/31997484DFE30EA9AAF713B13B25301F/S0027763000019498a.pdf/some-remarks-concerning-demazure-s-construction-of-normal-graded-rings.pdf).

Since the \(s_i\) have no common projective zero, \(R/(s_0,s_1,s_2,s_3)\) is finite dimensional. Thus the \(s_i\) are a homogeneous system of parameters. They are algebraically independent, \(R\) is finite over \(P\), and Cohen–Macaulayness makes them a regular sequence. Put

\[
A=R/(s_0,s_1,s_2,s_3).
\]

The canonical-module formula for a regular sequence gives

\[
\omega_A\simeq A(16).
\tag{3}
\]

Thus \(A\) is a connected Artinian Gorenstein algebra with top nonzero degree \(16\), one-dimensional socle \(A_{16}\), and perfect multiplication pairings

\[
A_j\otimes A_{16-j}\longrightarrow A_{16}\simeq\mathbf C.
\tag{4}
\]

Choose a homogeneous vector-space basis \(1,\bar e_1,\ldots,\bar e_{N-1}\) of \(A\), and lift it to \(1,e_1,\ldots,e_{N-1}\) in \(R\). Graded Nakayama gives a surjection from the corresponding graded free \(P\)-module onto \(R\). The regular-sequence Hilbert identity

\[
\operatorname{Hilb}_R(t)=\frac{\operatorname{Hilb}_A(t)}{(1-t^4)^4}
\tag{5}
\]

shows that this map is an isomorphism. In particular,

\[
R=P\oplus\bigoplus_{i=1}^{N-1}P(-\deg e_i),
\qquad 1\leq\deg e_i\leq16.
\tag{6}
\]

Riemann–Roch gives \(\dim R_n=d n^3/6+(c_2(X)H)n/12\) for \(n>0\), so

\[
\operatorname{Hilb}_R(t)\sim\frac{d}{(1-t)^4}
\quad(t\to1),
\qquad
N=\dim A=4^4d=256d.
\tag{7}
\]

The factor \(4^4\) is essential. The projective finite map \(X\to\mathbf P^3\) given by the four sections has degree \((4H)^3=64d\), and the fourth Veronese has rank \(64d\) over the same parameter ring after regrading. The full primitive ring has an additional radial degree-four cover, hence rank \(256d\).

## Relation bound

Set \(e_0=1\). The unique multiplication table over \(P\) is

\[
e_i e_j=\sum_{k=0}^{N-1}c_{ijk}(s)e_k,
\tag{8}
\]

where every coefficient is homogeneous and

\[
\deg c_{ijk}+\deg e_k=\deg e_i+\deg e_j\leq32.
\]

In

\[
T=P[y_1,\ldots,y_{N-1}],\qquad \deg y_i=\deg e_i,
\]

impose the relations obtained from (8), with \(y_0=1\). They all have original \(H\)-degree at most \(32\).

These relations generate the entire kernel of \(T\to R\). Indeed, each application of a multiplication-table relation lowers the number of \(y\)-factors in a monomial. Consequently every residue class is a \(P\)-linear combination of \(1,y_1,\ldots,y_{N-1}\). Any such combination mapping to zero in \(R\) is zero because the corresponding \(e_i\) form the free basis (6). This proves the presentation claim, including its relation bound; it is not only a bound on module generators.

The same argument gives a useful general statement: whenever \(mH\) is globally generated, the original section ring admits variable degrees at most \(4m\), relation degrees at most \(8m\), and a free parameter-module rank of \(m^4d\). The uniform choice \(m=4\) gives the result above.

In the regime relevant to unbounded volume, there is a stronger version. For smooth \(X\) and \(d>1\), \(3H\) is globally generated, as stated and used in [Gallego–Purnaprajna, *Very ampleness and higher syzygies for algebraic surfaces and Calabi–Yau threefolds*, Part 2, proof of Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036v3). Taking \(m=3\) gives generator degrees at most \(12\), relation degrees at most \(24\), and free rank \(81d\). These bounds concern the full primitive ring; the corresponding projective map has degree \(27d\).

The middle coefficient of the Artinian Hilbert series also supplies a genuine necessary numerical inequality. Write \(c=c_2(X)H\), and let \(A^{(m)}\) denote the quotient by the four degree-\(m\) parameters. Then

\[
\begin{aligned}
\dim A^{(m)}_{2m}
&=h^0(X,2mH)-4h^0(X,mH)+6\\
&=\frac{2m^3d}{3}-\frac{mc}{6}+6\geq0.
\end{aligned}
\]

Consequently

\[
c\leq64d+9\quad\text{for every }d,
\qquad
c\leq36d+12\quad\text{if }d\geq2.
\]

These inequalities constrain the Chern pairing relative to volume. They do not give an upper bound on volume.

## Smoothability of the Artinian reduction

There is a geometric condition on this finite algebra beyond its Gorenstein Hilbert function. The finite map

\[
F:\operatorname{Spec}R\longrightarrow\operatorname{Spec}P\simeq\mathbf A^4
\]

is flat by (6). Its generic function-field extension is separable in characteristic zero. Therefore it is étale over a nonempty open subset of \(\mathbf A^4\); every closed fiber there consists of \(256d\) distinct points.

The fiber at the origin is \(\operatorname{Spec}A\), supported at the vertex. Restricting the finite flat family to a general line through the origin gives a smoothing of this finite scheme. The construction can be viewed inside the affine space of the presentation above, so it is also a smoothing in the usual Hilbert scheme of points.

This does not deform the four-dimensional cone into a smooth fourfold. It varies a zero-dimensional parameter fiber inside the fixed cone. No implication from smoothability of this Artinian reduction to smoothability of \(\operatorname{Spec}R\) is used.

## Primitive root in the fixed Veronese

Now assume \(\rho(X)=1\) and that \(H\) generates \(\operatorname{Pic}(X)\) modulo torsion. Write

\[
\operatorname{Pic}(X)=\mathbf Z[H]\oplus T_0,
\qquad T_0=\operatorname{Pic}(X)_{\mathrm{tors}}.
\]

For an integral ample divisor, [Watanabe, Theorem 1.6 and Corollary 1.7, printed pp. 205–206](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/31997484DFE30EA9AAF713B13B25301F/S0027763000019498a.pdf/some-remarks-concerning-demazure-s-construction-of-normal-graded-rings.pdf), specialize to

\[
\operatorname{Cl}(R(X,H))\simeq\operatorname{Pic}(X)/\mathbf Z[H]\simeq T_0.
\tag{9}
\]

Thus the full primitive ring is factorial when the Picard group is torsion free, and has finite class group in the general rank-one case. Its punctured spectrum is the multiplicative torsor of \(H^{-1}\) over the smooth \(X\), so it is smooth. Neither factoriality nor isolatedness is being replaced by a property of an abstract Artinian ring.

For \(m=121\), retain

\[
B=R^{(m)}=R(X,mH),
\qquad
M_i=\bigoplus_{j\in\mathbf Z}H^0(X,(mj+i)H),
\quad 0\leq i<m,
\tag{10}
\]

where the coarse degree is \(j\). For these residues, the negative-degree section spaces vanish. Each \(M_i\) is a rank-one reflexive maximal Cohen–Macaulay \(B\)-module: its associated line bundle on \(X\) is \(iH\), and (1) supplies the intermediate-cohomology vanishings.

The class-group calculation now gives

\[
\operatorname{Cl}(B)\simeq\mathbf Z/m\mathbf Z\oplus T_0,
\qquad [M_1]\text{ has exact order }m.
\tag{11}
\]

With the convention \(B(1)_j=B_{j+1}\), multiplication and reflexive extension give the graded identity

\[
M_1^{[m]}\simeq B(1).
\tag{12}
\]

The shift in (12) must be retained. The residue products have the corresponding carry: when \(i+j\geq m\), multiplication lands in \(M_{i+j-m}(1)\). Reassembling the modules with their original degrees \(mj+i\) and these multiplication maps recovers \(R\), with its faithful \(\mu_m\)-action. The quotient map \(\operatorname{Spec}R\to\operatorname{Spec}B\) has degree \(m\) and is étale away from the vertex.

In particular, forgetting the residue module and its graded root identity discards the specified primitive polarization. Keeping them makes the fixed Veronese an exact encoding, but supplies no volume bound by itself.

## Remaining numerical obstruction

When \(R(X,H)\) happens to be generated in degree one, its regularity is four and an Artinian reduction by four linear forms has Hilbert vector

\[
(1,r,h_2,r,1),\qquad r=h^0(X,H)-4,
\]

as in [Schenck–Stillman–Yuan, *Calabi–Yau threefolds in projective space and Gorenstein rings*, §1.1](https://arxiv.org/pdf/2011.10871). The numerical identities are

\[
d=2+2r+h_2,
\qquad c_2(X)H=44+8r-2h_2,
\qquad h_2\leq\binom{r+1}{2}.
\tag{13}
\]

They bound degree after fixing \(r\). The cited paper's classification fixes codimension four; its higher-codimension constructions do not furnish a uniform codimension bound for the present class. No such bound is inferred here from (13), smoothness or (9).

The presentation above identifies the missing quantity without assuming degree-one generation. Let

\[
\mu(R)=\dim_{\mathbf C}R_+/(R_+)^2
\]

be the number of minimal homogeneous algebra generators. Since all degree-one sections are indecomposable, Riemann–Roch and \(c_2(X)H\geq0\) give

\[
\frac d6\leq h^0(X,H)\leq\mu(R).
\]

The constructed presentation has \(256d-1\) basis variables and four parameter variables, so

\[
\boxed{\qquad \frac d6\leq\mu(R)\leq256d+3.\qquad}
\tag{14}
\]

For \(d\geq2\), the degree-three parameter construction improves the upper bound to \(81d+3\).

Therefore a uniform bound on primitive volume is equivalent to a uniform bound on the number of generators of these actual primitive rings. Uniform generator and relation *degrees* are already available. Combined with a bound on their number they would give finitely many weighted polynomial parameter spaces and a bounded family, but the number is not controlled by this argument.

The remaining algebraic task is to use smoothness of the punctured cone, its finite class group, and the primitive root data to bound \(\mu(R)\). The finite free presentation and smoothable Artinian reduction do not yet do so. No smaller integral polarization has been produced, and unrestricted deformation finiteness remains unresolved.
