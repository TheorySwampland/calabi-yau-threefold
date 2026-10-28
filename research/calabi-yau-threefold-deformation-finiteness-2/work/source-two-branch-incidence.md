# Two fixed node branches trivialize the conormal kernel

Date: 2026-10-28. Status: new actual-incidence theorem, awaiting independent review. The full support may be reducible or nonreduced, and the residual scheme may be arbitrary. Earlier packets remain unchanged.

## Result

Retain the actual ideal-kernel family. At a noncommon source point \(x\), let \(S\subset Y\) be the full effective Cartier divisorial fiber, let \(C\) be its residual lci curve, and write

\[
T=\omega_S\otimes\lambda^{-1},
\qquad
\mathcal A=T^\vee=\lambda\otimes\omega_S^{-1}.
\tag{T1}
\]

The line \(\mathcal A\) exists before a regular actual tangent section is chosen. Let \(R\subset S_{\mathrm{red}}\) be a reduced integral projective curve satisfying the following hypotheses:

* \(R\not\subset C\);
* every actual source tangent section restricts to zero on \(R\);
* over the general point of \(R\), both branches of the original node at \(x\) belong to the source nonflat locus \(\Sigma\).

Then the scheme \(D_R=C\cap R\) is an effective Cartier divisor on \(R\), possibly empty, and

\[
\boxed{
\lambda|_R\simeq\mathcal O_R,\qquad
\mathcal A|_R\simeq\mathcal O_R(D_R),\qquad
\mathcal O_R(S+D_R)\simeq\mathcal O_R.
}
\tag{T2}
\]

In particular, if a regular actual tangent section has zero curve \(A\), so that \(\mathcal A=\mathcal O_S(A)\), then

\[
\boxed{AR=\operatorname{length}D_R\ge0,\qquad
SR=-\operatorname{length}D_R\le0.}
\tag{T3}
\]

No hypothesis is made on the multiplicity of \(R\) in \(A\), the multiplicities of the components of \(S\), normality, or Cartierness of \(R\) on \(S\). No regular tangent section is needed for the line-bundle conclusion (T2).

The proof uses the two actual node branches simultaneously. It does not require the horizontal divisors transported along those branches to cover \(S\), or even to remain disjoint from the generic residual curves.

## The two source germs are fixed

There are finitely many curve components of \(\Sigma\) and finitely many branches of those curves at \(x\). Thus, on a dense open of the integral parameter curve \(R\), the unordered pair of node branches is one fixed pair of source germs \(\Gamma_1,\Gamma_2\). The germs may be two branches of one irreducible source curve.

Each germ is smooth at \(x\) and immersed in \(X\), because it is a branch of an ordinary node in an embedded reduced curve. Their tangent lines

\[
U_1=T_x\Gamma_1,\qquad U_2=T_x\Gamma_2
\quad\subset W=T_xX
\tag{T4}
\]

are distinct. Scheme-theoretic closedness of the original incidence gives the product inclusions

\[
\Gamma_i\times R\subset\mathcal Z,\qquad i=1,2.
\tag{T5}
\]

It suffices to take the germs in these inclusions. Their reduced products are integral; the incidence equations vanish on a dense subset and hence vanish identically.

Consequently the same two constant tangent directions occur in every original fiber over \(R\). Put

\[
P=U_1\oplus U_2\subset W.
\tag{T6}
\]

The argument below in fact requires only two fixed transverse source branch germs satisfying (T5). Membership in \(\Sigma\) supplies those fixed germs in the present application.

## The source-gradient image is a constant line

Let

\[
\mathcal E=(I_{\mathcal Z}/I_{\mathcal Z}^2)|_{\{x\}\times R}
\tag{T7}
\]

be the rank-two conormal bundle of the actual lci incidence. Source differentiation gives

\[
G:\mathcal E\longrightarrow W^\vee\otimes\mathcal O_R.
\tag{T8}
\]

The original fiber has a node at the general point of \(R\), so \(G\) has generic rank one. The rank-at-most-one condition is closed on \(R\). Every original fiber is a reduced nodal curve; at an embedded smooth point its source-gradient rank is two, and at an embedded node it is one. Rank zero is therefore excluded. It follows that \(G\) has rank exactly one at every point of \(R\), including points of \(C\cap R\).

Thus

\[
\mathcal K=\ker G,\qquad \mathcal Q=\operatorname{im}G
\tag{T9}
\]

are line bundles, and \(\mathcal Q\) is a line subbundle of the trivial rank-three bundle. The tangent plane of the node is the annihilator of \(\mathcal Q\). By (T5), it contains both \(U_1\) and \(U_2\), hence equals their fixed span \(P\). Therefore

\[
\mathcal Q=P^\perp\otimes\mathcal O_R
\quad\text{and in particular}\quad
\mathcal Q\simeq\mathcal O_R.
\tag{T10}
\]

This constancy uses the two branches. With only one fixed branch, the node plane may still vary through the planes containing its tangent line.

## The node Hessian trivializes the kernel

After eliminating the source coordinate with nonzero linear equation, the quadratic term of the remaining equation defines the intrinsic node Hessian

\[
q:\mathcal K\longrightarrow
\operatorname{Sym}^2(P^\vee)\otimes\mathcal O_R.
\tag{T11}
\]

Equivalently, it is a quadratic form on the constant plane \(P\), valued in \(\mathcal K^\vee\). Changes of the first equation or of the eliminated coordinate do not change its restriction to \(P\). The embedded node condition says that this binary quadratic form is nondegenerate at every point of \(R\).

Choose nonzero constant vectors \(u_i\in U_i\). The two fixed branches give

\[
q(u_1,u_1)=q(u_2,u_2)=0.
\tag{T12}
\]

For a nondegenerate binary form with these two distinct isotropic lines, the mixed coefficient \(q(u_1,u_2)\) is nonzero. It is therefore a nowhere-vanishing global section of \(\mathcal K^\vee\). Hence

\[
\boxed{\mathcal K\simeq\mathcal O_R.}
\tag{T13}
\]

Together with (T10), this trivializes \(\det\mathcal E\). Adjunction for the actual lci incidence in the Calabi–Yau source identifies \((\det\mathcal E)^\vee\) with the relative dualizing line \(\lambda|_R\). Thus

\[
\lambda|_R\simeq\mathcal O_R.
\tag{T14}
\]

Alternatively, for the numerical conclusion alone, the retained degree-zero identity \(\lambda R=0\), combined with (T10), gives \(\deg\mathcal K=0\). The Hessian supplies the stronger line-bundle statement without replacing \(\mathcal K\) by a merely degree-zero line.

## The residual contact is the whole zero divisor

Let \(\mathcal E_S\) be the actual incidence conormal bundle restricted to the full \(\{x\}\times S\); its restriction to \(R\) is \(\mathcal E\). The actual conormal sequence on \(S\) contains the canonical torsion-line map

\[
T\longrightarrow\mathcal E_S.
\tag{T15}
\]

Locally, if the fiber equations are \(ha,hb\), with \(S=(h)\) and \(I_C=(a,b)\), this map has column \((-b,a)\). Its composition with the source gradient is exactly the actual tangent determinant.

All tangent sections vanish on the reduced \(R\), so the restriction of (T15) factors through \(\mathcal K\). It is generically nonzero because \(R\not\subset C\). Since \(R\) is integral, it is an injection of line bundles

\[
T|_R\longrightarrow\mathcal K\simeq\mathcal O_R.
\tag{T16}
\]

Its zero scheme is exactly \(C\cap R\). To check the scheme structure, choose a local generator \(\kappa=(\kappa_1,\kappa_2)\) of the subbundle \(\mathcal K\subset\mathcal E\). Its two coordinates generate the unit ideal. Write

\[
(-b,a)|_R=d\,\kappa.
\tag{T17}
\]

Then

\[
(a,b)\mathcal O_R=(d).
\tag{T18}
\]

The element \(d\) is nonzero in the integral local ring of \(R\), so it is a nonzerodivisor. It defines the effective Cartier divisor \(D_R=C\cap R\). Equation (T16) consequently identifies

\[
T|_R\simeq\mathcal O_R(-D_R),
\qquad
\mathcal A|_R\simeq\mathcal O_R(D_R).
\tag{T19}
\]

The ambient Calabi–Yau adjunction \(\omega_S=\mathcal O_S(S)\), together with (T1) and (T14), gives the last isomorphism of (T2). Taking degree yields (T3). This proof works on the possibly singular curve \(R\) itself; normalization and a smooth-surface adjunction formula are unnecessary.

If \(C\cap S\) is zero-dimensional, then \(D_R\) is a quotient subscheme of \(C\cap S\). Thus the already established proper-residual length bound also bounds the exact nonnegative quantity \(AR=\operatorname{length}D_R\). The inequality \(AR\ge0\) does not require that stronger proper-intersection hypothesis.

## The remaining branch configuration

For a fixed prime outside \(C\), the present argument removes the case in which both original node branches lie generically in \(\Sigma\), for arbitrary full support. The retained stable-map comparison handles the case in which both branch components meet the ordinary source open.

The configuration not settled by these two arguments is exactly one fixed \(\Sigma\)-branch together with one branch whose component is ordinary generically. Its node plane may vary along \(R\). If the horizontal special divisor of the fixed branch covers the relevant support, the existing [partial transport and primary-subcurve bound](source-reducible-conormal.md) applies. The [residual-jet theorem](source-nonreduced-branch-jet.md) bounds that transported divisor even when the fixed curve becomes residual, but it does not identify the whole support class in the reducible case.

No claim is made that the two transported horizontal divisors satisfy \(S\le B_1+B_2\), or that both branches cannot acquire generic residual structure. Those coverage assertions are unnecessary for (T2): the constant source plane and node Hessian already control the full torsion line at the original source point.
