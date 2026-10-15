# Serre instability and a null divisor

Research date: 2026-10-16. Status: complete deductions under the stated residual hypotheses, pending separate independent review. The conclusion constrains the global Serre target; it does not establish surjectivity of the Atiyah morphism or the missing Euler sign.

## Result

Use the smooth simply connected nonabundant numerical-dimension-one setting of [Derived defect comparison](derived-defect-comparison.md). Write \(N=M^k\), with \(M\) the primitive positive generator of the saturated Picard ray containing \(N\), and put \(n=c_1(N)\). Thus \(N\) is nef, \(n^2\equiv0\), \(c_2(X)n=0\), and every nonzero power of \(M\) is acyclic. Let \(P\ne\varnothing\) be the persistent Cohen–Macaulay subcurve of [Persistent curve decomposition](persistent-curve-decomposition.md), and let

\[
0\longrightarrow\mathcal O_X\longrightarrow V_P
\longrightarrow I_P\otimes N\longrightarrow0
\tag{1}
\]

be its reflexive Serre extension. Its singularity sheaf is \(Q_P\), and \(c_2(V_P)=[P]\). When every generic singular-curve point is Kupka, \(P=C\) and this is exactly the target in the established Atiyah diagram.

Fix an integral ample divisor \(H\), set \(a=nH^2>0\), and use the curve polarization

\[
\alpha_\varepsilon=nH+\varepsilon H^2,
\qquad 0<\varepsilon<\frac2a.
\tag{2}
\]

If \(V_P\) is slope-unstable for (2), then there is a nonzero effective divisor \(D\) satisfying

\[
\boxed{P\subset D\text{ scheme-theoretically},\quad
nD\equiv0,\quad D^2H<0,\quad
0<DH^2<\frac{nH^2}{2}.}
\tag{3}
\]

Every prime component of \(D\) is numerically trivial for \(N\) after restriction to its normalization. Absence of \(N\)-null prime divisors therefore forces \(V_P\) to be \(\alpha_\varepsilon\)-semistable. The residual Picard-rank-two case has no such prime divisor, by [Nef divisor of numerical dimension one](nef-dimension-one.md), so it satisfies this conclusion.

This is a statement about \(V_P\). It does not assert semistability or local freeness of \(T_{\mathcal F}\), or compare the point cokernel with \(Q_P\).

## Atiyah construction for the selected subcurve

The persistent section \(\sigma_P\in H^0(P,\omega_P N^{-1}|_P)\) generates the dualizing module at every generic point of \(P\). Acyclicity of \(N^{-1}\) gives (1), as in [Serre target budget](serre-target-budget.md). Pull back (1) along

\[
T_X\longrightarrow I_ZN\longrightarrow I_PN.
\]

Finite duality identifies the image of \(\sigma_P\) in \(\omega_CN^{-1}\) with the original persistent class \(\sigma\). Thus the extension class of this pullback is still \(c_1(N)\), by the differentiated-transition-function computation in the established Atiyah diagram. We obtain

\[
0\longrightarrow T_{\mathcal F}\longrightarrow A_N
\longrightarrow V_P\longrightarrow (I_P/I_Z)\otimes N
\longrightarrow0.
\tag{4}
\]

For \(P=C\), the last term is the original finite-length defect. Otherwise it also has one-dimensional support on the holomorphic-division subcurve; that contribution is not punctual.

The bundle \(A_N\) is an extension of \(T_X\) by \(\mathcal O_X\). The Ricci-flat tangent bundle restricts to a nef bundle on sufficiently general complete-intersection curves: generic semipositivity applies to \(T_X\simeq\Omega_X^2\), and its degree is zero. The extension by \(\mathcal O_X\) is nef there as well. General such curves avoid the codimension-two support of the last term in (4), so \(V_P\) restricts to a quotient of a nef bundle. Hence \(V_P\) is generically nef for every ample multipolarization.

Only the numerical quotient inequalities from this fact are used below. It does not imply nefness on every curve.

## The destabilizing line

Let \(L\subset V_P\) be a saturated destabilizing line subsheaf and put \(l=c_1(L)\). Saturation in a reflexive sheaf with torsion-free quotient makes this rank-one subsheaf reflexive, by the depth lemma. It is therefore a line bundle on the smooth threefold. The quotient has determinant \(N\otimes L^{-1}\), and generic nefness gives

\[
(n-l)H^2\ge0,\qquad (n-l)nH\ge0.
\tag{5}
\]

The second inequality is the limit of the quotient inequalities for the ample multipolarizations \((n+tH,H)\), \(t>0\). Consequently

\[
lH^2\le a,\qquad lnH\le0.
\]

The integer \(lnH\) must be zero. Otherwise \(lnH\le-1\), and

\[
\mu_{\alpha_\varepsilon}(L)
=lnH+\varepsilon lH^2
\le-1+\varepsilon a
<\frac{\varepsilon a}{2}
=\mu_{\alpha_\varepsilon}(V_P),
\]

contradicting destabilization. It follows that

\[
lnH=0,\qquad lH^2>\frac a2>0.
\tag{6}
\]

Thus \(\operatorname{Hom}(L,\mathcal O_X)=H^0(X,L^{-1})=0\). The composite \(L\to V_P\to I_PN\) is nonzero, giving a section

\[
s_D\in H^0(X,I_P\otimes N\otimes L^{-1}).
\tag{7}
\]

Its divisor \(D\) contains \(P\) scheme-theoretically and is nonempty because \(P\ne\varnothing\). Moreover

\[
[D]=n-l,\qquad nDH=0,\qquad
0<DH^2=a-lH^2<\frac a2.
\tag{8}
\]

The Serre section therefore turns a destabilizing line into an actual divisor containing the selected singular curve.

## Nullity and degree cost

Write \(D=\sum m_iD_i\) with \(D_i\) prime. Nefness and \(nDH=0\) give \(nD_iH=0\) for each component. On a resolution of the normalization of \(D_i\), the pullback of \(N\) is nef and orthogonal to the big and nef pullback of \(H|_{D_i}\). The surface Hodge-index theorem forces that pullback of \(N\) to be numerically trivial. Thus \(nD_i\equiv0\), and \(nD\equiv0\).

The Hodge-index form \(Q_H(A,B)=ABH\) is negative semidefinite on \(n^\perp\), with kernel \(\mathbf Rn\). Hence \(D^2H\le0\). Equality would give \(D\equiv tn\), with \(t>0\) rational. After clearing denominators, numerical and linear equivalence agree in the simply connected setting, so effective \(D\) would make a positive power of \(N\) effective. This contradicts nonabundance. Therefore \(D^2H<0\), proving (3).

Write the rank-one quotient as

\[
V_P/L\simeq I_\Gamma\otimes\mathcal O_X(D).
\]

Its depth is at least two at every closed point, by the depth lemma applied to the locally free \(L\) and reflexive \(V_P\). Thus \(\Gamma\) is empty or pure Cohen–Macaulay of dimension one. Chern classes give

\[
[P]=lD+[\Gamma]=(n-D)D+[\Gamma],
\]

and consequently

\[
\boxed{H[P]=-D^2H+H[\Gamma],\qquad n[\Gamma]=0.}
\tag{9}
\]

The first summand is a positive integer. If \(Q_P\ne0\), then \(\Gamma\ne\varnothing\): otherwise (1)'s target \(V_P\) would also be an extension of two line bundles through the destabilizing sequence, hence locally free. Formula (9) isolates the negative self-intersection cost of target instability; it does not compare the two punctual defects.

## Primitive-ray section

One also has

\[
H^0(X,V_P\otimes M^{-j})=0\quad(j>0),
\qquad h^0(X,V_P)=1.
\tag{10}
\]

To prove the first claim, twist (1) by \(M^{-j}\). The left term has no sections. The right term is \(I_P\otimes M^{k-j}\), which has none if \(k-j\ne0\), by nefness and nonabundance. When \(j=k\), it is \(I_P\), which has no section because \(P\ne\varnothing\). The second claim follows from (1) and \(H^0(X,N)=0\).

Every destabilizing line thus lies off the primitive \(M\)-ray. The divisor \(D\) measures this departure geometrically. This is compatible with the target being semistable and the Atiyah morphism having nonzero point cokernel.

## Remaining issue

The alternative proved here is target semistability or a null divisor containing the persistent curve. Neither alternative makes (4) surjective. A positive-slope semistable target can receive a map from the slope-zero Atiyah bundle with finite cokernel; slopes alone do not detect that cokernel.

No invariance assertion is made for \(D\). Preservation of the destabilizing line by the partial Bott connection would require further input. Likewise, the rank-two Picard conclusion does not supply discriminant equality for an ample polarization. The global punctual comparison and the nonfree Euler sign remain open.
