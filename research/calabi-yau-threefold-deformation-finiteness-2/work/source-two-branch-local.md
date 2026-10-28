# The remaining one-branch tangent degree

Date: 2026-10-28. Status: exact local reductions and an additional intrinsic-kernel criterion in the actual ideal-kernel sector, awaiting independent review. The full support may be reducible, nonreduced, or nonnormal. No factorization of that support by two transported branch divisors is assumed.

## Result and scope

Retain the actual proper nodal correspondence and the full ideal-kernel equivalence. At a noncommon source point \(x\), let \(S\) be the full effective Cartier divisorial fiber, \(C\) its full residual lci curve, and

\[
\mathcal A=\lambda\otimes\mathcal O_S(-S).
\tag{T1}
\]

Let \(R\subset S\) be a reduced integral fixed prime of the actual tangent system, with \(R\not\subset C\). The original fiber has a node at \(x\) for every parameter on \(R\), and the retained node identity gives \(\deg_R\lambda=0\). Write \(a_R=\deg_R\mathcal A\); when a regular actual tangent divisor \(A\) on the full \(S\) is chosen, \(a_R=AR=-SR\).

The [two-fixed-branch theorem](source-two-branch-incidence.md) already handles two source branches in \(\Sigma\). This note treats the remaining local interface when exactly one branch is a fixed source branch in \(\Sigma\) and the other is ordinary generically.

On the normalization \(\nu:\overline R\to R\), let \(\tau_R\) record the tangent of the ordinary branch modulo the fixed branch tangent. It is a genuine morphism to a fixed projective line. There is an effective divisor \(D_R\), the pulled-back residual contact, such that

\[
\boxed{\deg\tau_R^*\mathcal O_{\mathbf P^1}(1)
=\deg D_R-a_R.}
\tag{T2}
\]

The full residual-degree theorem and the Cohen–Macaulay separation estimate give \(\deg D_R\le K^2HR\). Thus the missing lower bound for \(AR\) is precisely an upper bound for this actual marked tangent degree. The transported residual jet bounds the horizontal divisor class, but its first special jet annihilates the node-gradient kernel; it does not supply the required upper bound in (T2).

A separate new criterion does bound that kernel. If two bounded regular actual tangent curves have different full primary ideals at the generic point of \(R\), a bounded saturated jet of their conormal comparison identifies \(\mathcal O_R(-S)\) intrinsically. This controls \(AR\), regardless of the support singularity or tangent multiplicity. The remaining interface can therefore be restricted to primes whose entire transverse primary ideal is the same for every general actual tangent curve. This criterion is automatic neither on a regular component nor at a crossing.

## The node kernel and the ordinary tangent

Set \(W=T_xX\), and pull all the following bundles to \(\overline R\). The actual incidence conormal bundle is \(E\), of rank two, with

\[
\det E=\nu^*\lambda^{-1},
\qquad \deg E=0.
\tag{T3}
\]

Its source gradient has constant rank one along the fixed node:

\[
E\longrightarrow W^*\otimes\mathcal O_{\overline R}.
\tag{T4}
\]

Let \(K_R\) be its kernel and \(G_R\) its image. Both are line subbundles, because every original fiber is reduced nodal. Let \(P_R\subset W\otimes\mathcal O_{\overline R}\) be the annihilator of \(G_R\), the rank-two node plane.

The intrinsic torsion column, restricted from the full support, is a generically nonzero map

\[
\nu^*\mathcal A^{-1}\longrightarrow E.
\tag{T5}
\]

It lands in \(K_R\). Locally write the special incidence as \((ha,hc)\), where \(h\) defines \(S\) and \((a,c)\) is the residual pair. The column is \((-c,a)\). A local generator of \(K_R\) is primitive in \(E\), so the scalar zero ideal of (T5) is exactly \((a,c)\mathcal O_R\). In particular, \(C\cap R\) is an effective Cartier zero scheme on the integral curve \(R\). Pulling it to the normalization gives \(D_R\), and

\[
\boxed{K_R\simeq\nu^*\mathcal A^{-1}(D_R).}
\tag{T6}
\]

The equality of its degree with the length of \(C\cap R\) follows from invariance of line-bundle degree under normalization. No smoothness of \(R\) is used.

Let \(U\subset W\) be the tangent line of the fixed source branch in \(\Sigma\). It is constant and lies in \(P_R\) everywhere. The node Hessian is the everywhere nondegenerate pairing

\[
P_R\otimes P_R\longrightarrow K_R^{-1}.
\tag{T7}
\]

The line \(U\otimes\mathcal O_{\overline R}\) is isotropic. In characteristic zero a nondegenerate binary quadratic form with one specified isotropic line has a unique other isotropic line \(U'_R\), and these two lines are complementary. The mixed Hessian pairing gives

\[
P_R=(U\otimes\mathcal O_{\overline R})\oplus U'_R,
\qquad U'_R\simeq K_R^{-1}.
\tag{T8}
\]

There is no branch permutation after the first branch has been fixed. Projection of \(U'_R\) to \(W/U\) is nowhere zero. It defines

\[
\tau_R:\overline R\longrightarrow\mathbf P(W/U),
\qquad
\tau_R^*\mathcal O(-1)\simeq U'_R\simeq K_R^{-1}.
\tag{T9}
\]

Equations (T6) and (T9) prove (T2). Equivalently, if \(\psi_{\mathrm{ord}}\) denotes the cotangent line of the ordinary branch in the actual marked prestable normalization, then

\[
\psi_{\mathrm{ord}}\simeq K_R,
\qquad
\nu^*\mathcal A\simeq\psi_{\mathrm{ord}}^{-1}(D_R).
\tag{T10}
\]

This identifies the line relevant to the global marked-curve argument. Replacing that actual cotangent line with a stabilized cotangent line requires a separate comparison of the contracted marked components.

## The residual contact is already bounded

The [full residual-degree theorem](source-nonreduced-passive-separation.md#the-passive-defect-bounds-its-own-coefficient) gives \(HC\le K\), with the complete residual scheme retained. Since \(C\) is lci and \(R\not\subset C\), the [Cohen–Macaulay separation lemma](source-reducible-tangent-factor.md#separating-a-proper-curve-intersection-using-only-cycle-degree) applies:

\[
\boxed{\deg D_R=\operatorname{length}(C\cap R)
\le (HC)^2HR\le K^2HR.}
\tag{T11}
\]

This bound needs no Hilbert-polynomial bound for \(C\). If \(C=\varnothing\), it reads \(D_R=0\).

If the ordinary tangent map \(\tau_R\) is constant, (T2) gives \(a_R=\deg D_R\ge0\). In particular, the two-fixed-branch case has no need for a coverage identity among horizontal special divisors. If \(\tau_R\) is nonconstant, put

\[
j_R=\deg\tau_R^*\mathcal O(1)>0.
\tag{T12}
\]

The node identities alone give \(a_R=\deg D_R-j_R\), without an upper bound for \(j_R\).

## What the transported residual jet controls

Transport the fixed \(\Sigma\)-branch through its node as in [source-nonreduced-branch-jet.md](source-nonreduced-branch-jet.md). Let \(B\le S\) be the special divisor of the horizontal closure of the full generic divisorial fiber. All coefficients are retained; put \(D=S-B\). The residual symbolic-jet theorem gives

\[
BR\le a\,HR.
\tag{T13}
\]

There is also the uniform lower bound

\[
BR\ge-qHR.
\tag{T14}
\]

Indeed, the universal full-support shift makes \(S_\eta+qH\) nef at the generic source point. The parameter threefold is constant along the source arc, so the fixed curve \(R\) has constant degree against the horizontal Cartier line. Thus \(BR=S_\eta R_K\ge-qHR\). This uses a constant target curve, rather than a general assertion that nefness survives specialization in a varying family.

For a regular actual \(A\), the term left over from this two-sided bound is exactly

\[
\boxed{DR=j_R-\deg D_R-BR.}
\tag{T15}
\]

Thus the omitted-component normal degree and the ordinary marked tangent degree are the same remaining quantity, up to already bounded terms.

The first special residual jet explains why (T13) does not directly estimate that quantity. Write locally

\[
h_S=b\,d,
\qquad (f_0,g_0)=bd(a,c).
\tag{T16}
\]

After division by the horizontal branch divisor, the specialized residual pair is \(d(a,c)\). Suppose \(R\subset D\), and let \(r\ge1\) be the first symbolic normal order of \(d\) at the generic point of \(R\). Its leading jet has the row

\[
(a,c)\,\operatorname{in}_r(d).
\tag{T17}
\]

The kernel is the span of \((-c,a)\), precisely the generic node-gradient kernel \(K_R\). With the actual line transitions retained, the map is from \(E\otimes\mathcal O_R(B)\); after saturation and removal of zero-dimensional torsion it factors through the gradient quotient \(G_R\otimes\mathcal O_R(B)\). Since \(\deg G_R=-j_R\), a bounded target jet can give an inequality of the form

\[
BR-j_R\le a_rHR.
\tag{T18}
\]

This has the wrong direction for the desired upper bound for \(j_R\). Later source-arc coefficients can involve the missing kernel, but they are not the same intrinsic first jet: changing a lift can add the already present gradient column. No nonzero map from \(K_R\) to a bounded target is inferred from (T17).

## Two different tangent primary ideals select the support line

Here assume that the actual tangent system has regular members on the full \(S\), so its actual curves belong to the retained bounded lci family. Choose two such curves \(A_0,A_1\), both containing \(R\). Suppose their full primary ideals differ at the generic point \(\eta_R\). After interchanging them if necessary, arrange

\[
I_{A_0,\eta_R}\not\subset I_{A_1,\eta_R}.
\tag{T19}
\]

Write \(I_{A_i}=(h,k_i)\) locally, with \(h\) the equation of the full \(S\). Condition (T19) says that \(k_0\) is nonzero modulo \(I_{A_1,\eta_R}\). If both sections are general and have the same generic multiplicity, distinct ideals automatically allow this orientation.

Let \(F_1\subset A_1\) retain the full primary component supported on \(R\). The [full-primary-subcurve theorem](source-reducible-tangent-factor.md#a-full-primary-subcurve-is-bounded) makes \(F_1\) a bounded pure Cohen–Macaulay curve. It does not replace \(F_1\) with the reduction \(R\), or with an arbitrary smaller thickening. Set

\[
\mathcal M=\mathcal O_{F_1},
\qquad
n=\operatorname{length}(\mathcal M_{\eta_R})\le K.
\tag{T20}
\]

To remove possible zero-dimensional errors before taking the first nonzero generic layer, use the saturated filtration

\[
\mathcal F^{[r]}\mathcal M
=\ker\!\left(
\mathcal M\longrightarrow
\frac{\mathcal M/I_R^r\mathcal M}
{T_0(\mathcal M/I_R^r\mathcal M)}
\right).
\tag{T21}
\]

Here \(T_0\) denotes the maximal subsheaf supported in dimension zero. Equivalently, (T21) consists of sections whose value at \(\eta_R\) belongs to the \(r\)-th maximal-ideal power of the Artin ring \(\mathcal M_{\eta_R}\). It is a coherent filtration, satisfies

\[
I_R\mathcal F^{[r]}\mathcal M
\subset\mathcal F^{[r+1]}\mathcal M,
\qquad
\mathcal F^{[n]}\mathcal M=0,
\tag{T22}
\]

and has torsion-free graded quotients as sheaves on the integral curve \(R\). For the last assertion, the quotient \(\mathcal M/\mathcal F^{[r+1]}\mathcal M\) is pure by construction, and its submodule \(\mathcal F^{[r]}\mathcal M/\mathcal F^{[r+1]}\mathcal M\) is therefore pure as well.

The image of \(I_{A_0}\to\mathcal M\) is generically generated by the nonzero class of \(k_0\). Let \(r\) be its first nonzero generic adic order. Then

\[
1\le r\le n-1\le K-1.
\tag{T23}
\]

Purity of the quotient in (T21) makes the image lie globally in \(\mathcal F^{[r]}\mathcal M\). Equations (T22) show that the leading map descends to

\[
\alpha_{01}:(I_{A_0}/I_{A_0}^2)|_R
\longrightarrow
\mathcal F^{[r]}\mathcal M/
\mathcal F^{[r+1]}\mathcal M.
\tag{T24}
\]

Indeed, multiplication by \(I_R\) lands in the next layer, and \(I_{A_0}^2\subset I_RI_{A_0}\). The map is generically nonzero. The \(h\)-column vanishes identically, since \(F_1\subset S\) scheme-theoretically. Because \(A_0\) is Cartier on \(S\), that column is the primitive subbundle \(\mathcal O_R(-S)\) of the rank-two source. Its line quotient maps nontrivially to a torsion-free module over the domain \(\mathcal O_R\), so it is injective. Consequently

\[
\boxed{\ker\alpha_{01}\simeq\mathcal O_R(-S).}
\tag{T25}
\]

This is an intrinsic bounded kernel. The flags \((A_0,F_1,R)\) are bounded. For each of the finitely many \(r\le K\), ordinary ideal powers and their products with \(\mathcal M\) are finite-presentation data. The zero-dimensional torsion quotients in (T21) belong to bounded relative Quot families: their lengths are bounded by the dimensions of global sections of a fixed ample twist of the bounded quotient sheaves. Flat stratification then bounds the nested kernels, the graded targets in (T24), and the kernels of the universal maps. Thus (T25) bounds \(SR\). For the fixed prime outside \(C\), \(\lambda R=0\) gives a two-sided bound for \(a_R=-SR\), and hence for \(j_R\) through (T2).

This criterion does not use a Cartier or normality hypothesis on the reduced curve \(R\subset S\). It also does not require the two parameter Hessian columns to have different first orders. The first difference between the two complete transverse primary ideals supplies the finite order (T23).

## The remaining common-primary case

If the criterion just proved does not apply, every general regular actual tangent curve has the same entire primary ideal at \(\eta_R\). This is stronger than constancy of its cycle multiplicity, but it is a real remaining case. When the full \(S\) is regular at \(\eta_R\), its local ring there is a discrete valuation ring. General tangent sections of fixed vanishing order \(n\) are a uniformizer to the power \(n\) times a unit, so all their ideals modulo the support equation are automatically the same. The new criterion therefore does not close the regular-component omitted-support case.

In this remaining case, the primary scheme is bounded but the actual support line can still be an unspecified primitive subline of its rank-two conormal bundle. This note does not identify that line as the kernel of another bounded map. The exact local target is the actual ordinary cotangent degree \(j_R\) in (T2), or an equivalent bound for the positive marked-component contribution in a global stabilization comparison. The transported class bounds (T13)–(T14) and the first special residual jet (T17) do not by themselves provide it.

All maps above are extracted from the retained actual correspondence, its actual tangent curves, and its actual source branch. No formal nodal control model is substituted for the full Fourier–Mukai hypotheses, and no example is claimed to realize the remaining configuration globally.
