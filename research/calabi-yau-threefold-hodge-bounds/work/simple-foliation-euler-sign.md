# The Euler sign for a simple foliation

## Result

Let \(X\) be a smooth projective complex threefold, and let \(\mathcal F\) be a codimension-one foliation with simple singularities at every point. Write \(N=N_{\mathcal F}\), \(K_{\mathcal F}=K_X+N\), and let \(C\) be the full singular scheme. The local scheme computation in [Simple foliation multiple curve](simple-foliation-multiple-curve.md) shows that \(C\) is a pure Cohen–Macaulay curve and \(T_{\mathcal F}\) is locally free.

Use the notation \(R,A_m,B_{M,N}\) for the three dimension-three normal-form kinds in that note, and define

\[
s(\mathcal F)
=\#\{R\text{ point}\}
+\sum_{p\text{ of kind }A_m}m
+\#\{B\text{ point}\}.
\tag{1}
\]

The \(N\) in the subscript \(B_{M,N}\) is an integer multiplicity, distinct from the normal line bundle. Then there is an exact global identity

\[
\boxed{
2\chi(\mathcal O_C)
=-K_{\mathcal F}[C]-s(\mathcal F).
}
\tag{2}
\]

Here \([C]\) includes every generic scheme multiplicity. No nefness or Calabi–Yau assumption is required for (2).

In particular, in the Calabi–Yau residual setting, where

\[
K_X\simeq\mathcal O_X,\qquad
N[C]=0,\qquad
e(X)=-2\chi(\mathcal O_C)-\lambda,
\]

simplicity gives \(\lambda=0\), and therefore

\[
\boxed{
e(X)=s(\mathcal F)\ge0,
\qquad
h^{2,1}(X)\le h^{1,1}(X).
}
\tag{3}
\]

This closes the Euler-sign question for the everywhere-simple branch, including the generically trace-zero reduced components. The preceding bound \(\chi(\mathcal O_C)\le r\) left their contribution untreated. The new input is the determinant of the transverse linearization; it remains nonzero when the trace is identically zero.

The derivation below is complete, pending independent review. General canonical singularities are not known to be simple, and resolving them changes \(K_{\mathcal F}\) and the ambient threefold. Equation (3) is not asserted after an arbitrary resolution of the general residual case.

## The determinant section

Separate the branches of \(C\) at every dimension-three point, retaining the complete primary thickness of each branch. As in the preceding note, write the resulting components as \(C_i\), their smooth compact reduced supports as \(B_i\), their generic multiplicities as \(m_i\), and their genera as \(g_i\). The map

\[
\nu_i:B_i\longrightarrow X
\]

is an immersion, including at the separated preimages of a dimension-three point: in the formal normal forms each branch is a coordinate axis. Thus its normal bundle \(Q_i\) has rank two and

\[
0\longrightarrow T_{B_i}
\longrightarrow\nu_i^*T_X
\longrightarrow Q_i
\longrightarrow0,
\qquad
\det Q_i\simeq K_{B_i}\otimes\nu_i^*K_X^{-1}.
\tag{4}
\]

For the moment suppose \(m_i=1\). The generic transverse singularity is nondegenerate. Differentiate the defining twisted one-form \(\omega\) along \(B_i\). Its derivative is intrinsic because \(\omega\) itself vanishes there. It annihilates the tangent direction in both slots on the dense dimension-two locus, by the formal product normal form, hence everywhere. Consequently it defines

\[
A_i:Q_i\longrightarrow Q_i^*\otimes\nu_i^*N.
\]

For a rank-two bundle, identify \(Q_i^*\simeq Q_i\otimes(\det Q_i)^{-1}\). This turns \(A_i\), up to a fixed sign convention, into

\[
J_i:Q_i\longrightarrow Q_i\otimes P_i,
\qquad
P_i=(\det Q_i)^{-1}\otimes\nu_i^*N
\simeq K_{B_i}^{-1}\otimes\nu_i^*K_{\mathcal F}.
\tag{5}
\]

The determinant is therefore a holomorphic section

\[
\det J_i\in H^0(B_i,P_i^{\otimes2}).
\tag{6}
\]

It is not identically zero because the generic transverse linearization is invertible. Its divisor has degree

\[
\deg\operatorname{div}(\det J_i)
=4(1-g_i)+2K_{\mathcal F}\cdot B_i.
\tag{7}
\]

Multiplying a local defining form by a unit multiplies \(J_i\) by that unit and its determinant by its square, exactly the transition law in (6). Thus (6) does not require a global choice of transverse vector-field generator, a square root, or a nonzero trace.

The simple formal normal forms used here are [Cascini–Spicer, Definition 2.8](https://link.springer.com/article/10.1007/s00222-021-01037-1). Their Lemma 2.9 establishes that simple singularities are canonical; it does not establish the converse. Orders of a holomorphic section may be computed after completion, so convergence of these coordinates is unnecessary.

## Reduced-branch boundary degree

At every dimension-two point of a reduced branch, the determinant is a unit. Its zeros occur only at dimension-three incidences. The following direct computations give their orders.

At a point of kind \(R\), the leading logarithmic form is

\[
\omega=\lambda yz\,dx+\mu xz\,dy+\eta xy\,dz
\]

with nonzero coefficients. Along the \(x\)-axis, the transverse linearization has eigenvalues \(\eta x\) and \(-\mu x\); its determinant has order two. The same holds on the other two axes. Higher terms in the second simple normal form have no effect on these leading orders.

At a point of kind \(A_m\), use

\[
\omega=yz\,dx+x^m u(x)
\bigl(\lambda z\,dy+\mu y\,dz\bigr),
\qquad u(0)\lambda\mu\ne0.
\tag{8}
\]

Its reduced branch is the \(x\)-axis. There

\[
\det J=-\lambda\mu\,x^{2m}u(x)^2,
\]

up to a unit from the chosen determinant frame. Its order is \(2m\). This remains valid when \(\lambda=\mu\), in which case the transverse trace vanishes.

At a point of kind \(B_{M,N}\), write

\[
\omega=p_1yz\,dx+
\bigl(p_2+\lambda_2\psi(x^{p_1}y^{p_2})\bigr)xz\,dy
+\lambda_3\psi(x^{p_1}y^{p_2})xy\,dz,
\tag{9}
\]

where \(p_1,p_2>0\) and \(\psi(0)=0\). The reduced branch is the \(z\)-axis. The normal eigenvalues to first order are \(p_2z\) and \(-p_1z\), so the determinant has order two.

For a reduced branch \(B_i\), let \(r_i\) count incidences with kind \(R\), let \(b_i\) count incidences with kind \(B\), and sum the parameter \(m\) over its incidences with kind \(A_m\). Equations (7)–(9) yield

\[
\boxed{
2(1-g_i)+K_{\mathcal F}\cdot B_i
=r_i+b_i+\sum_{A_m\text{ incident to }i}m.
}
\tag{10}
\]

Every incidence is counted separately, including different branches of one global component passing through the same point.

Summing (10) over reduced branches gives

\[
\sum_{m_i=1}(1-g_i)
=\frac32\#R+\frac12\sum_{A_m}m+\frac12\#B
-\frac12\sum_{m_i=1}K_{\mathcal F}\cdot B_i.
\tag{11}
\]

The coefficient three at an \(R\) point is essential: all three of its branches are reduced.

## Fat-branch contribution

For clarity, retain the intrinsic primary branch \(C_i\) used in branch separation. Its nilpotent conormal line is

\[
L_i=J_i^{\mathrm{nil}}/(J_i^{\mathrm{nil}})^2,
\]

where \(J_i^{\mathrm{nil}}\) is the nilradical of \(\mathcal O_{C_i}\). This is not the restriction of the nilradical of the whole, unseparated curve at a crossing. The elementary filtration gives

\[
\chi(\mathcal O_{C_i})
=m_i(1-g_i)+\frac{m_i(m_i-1)}2\deg L_i.
\tag{12}
\]

The trace and finite weak-jet calculations from [Simple foliation multiple curve](simple-foliation-multiple-curve.md) remain valid on a general smooth ambient threefold, with one change of line-bundle notation: the trace lies in \(K_{B_i}^{-1}\otimes K_{\mathcal F}|_{B_i}\), as (5) shows. Thus for a fat branch

\[
2(1-g_i)+K_{\mathcal F}\cdot B_i=a_i+b_i,
\tag{13}
\]

\[
(m_i-1)\deg L_i
=\sum_{B\text{ incident to }i}(m_{\mathrm{other}}-1).
\tag{14}
\]

Here \(a_i,b_i\) count its incidences with kinds \(A,B\). The trace has one simple zero at each such incidence; the normalized weak jet is a unit at kind \(A\), and has order \(m_{\mathrm{other}}-1\) at kind \(B\). These are the same local computations as in the preceding note; (13) now retains the nonzero \(K_{\mathcal F}\)-degree.

Inserting (13)–(14) into (12), then subtracting the branch-separation lengths, gives

\[
\chi(\mathcal O_C)
=\sum_{m_i=1}(1-g_i)
-\sum_{A_m}m-\#B-2\#R
-\frac12\sum_{m_i>1}m_iK_{\mathcal F}\cdot B_i.
\tag{15}
\]

Indeed, at kind \(A_m\) the two fat branches contribute \(m\) before the separation length \(2m\) is removed. At kind \(B_{M,N}\) the fat contribution is \(MN\) and the separation length is \(MN+1\). At kind \(R\) the separation length is two. The only new term in (15) relative to the degree-zero calculation is the explicitly displayed canonical degree.

Substitute (11) in (15). Each \(R\), \(A_m\), and \(B\) point leaves respectively \(-1/2\), \(-m/2\), and \(-1/2\). The canonical-degree terms combine to

\[
-\frac12K_{\mathcal F}\sum_i m_i[B_i]
=-\frac12K_{\mathcal F}[C].
\]

This proves (2).

## Calabi–Yau consequence

Assume now \(K_X\simeq\mathcal O_X\) and \(N\cdot B_i=0\) on every singular branch. This includes the residual setting because \(N\) is nef and \(N[C]=0\). Formula (10) becomes

\[
2(1-g_i)
=r_i+b_i+\sum_{A_m\text{ incident to }i}m.
\tag{16}
\]

Every reduced branch consequently has genus at most one. A genus-one branch has no dimension-three incidence. A rational reduced branch has total weighted incidence two.

There is an additional exclusion: no point of kind \(A_m\) with \(m\ge3\) can occur anywhere on such a threefold. Its reduced branch would already contribute \(m>2\) to the right side of (16). Thus only \(A_2\) remains, and its reduced branch is rational with precisely that one dimension-three incidence. A reduced rational branch without an \(A_2\) point has precisely two incidences of kinds \(R\) or \(B\).

The locally free tangent sheaf and pure singular curve give \(\lambda=0\). The residual Chern identity in [Foliation Chern defect](foliation-chern-defect.md) now yields

\[
e(X)=s(\mathcal F)=\#R+2\#A_2+\#B.
\tag{17}
\]

In particular the number \(\#R+\#B\) is even. The equality \(e(X)=0\) forces the absence of all dimension-three points. Every separated singular component is then a compact genus-one curve, including the reduced trace-zero components. Statement (17) does not require algebraization of an individual separatrix or a bound for a weak-jet order.

## Resolution scope

Identity (2) remains valid on a smooth projective simple model \(Y\), but it reads

\[
2\chi(\mathcal O_{C_Y})
=-K_{\mathcal F_Y}[C_Y]-s(\mathcal F_Y).
\]

Even when the original foliation is canonical and

\[
K_{\mathcal F_Y}
=\pi^*K_{\mathcal F}+\sum a_EE,
\qquad a_E\ge0,
\]

effectivity of the discrepancy divisor does not imply nonnegative intersection with the singular curves contained in its support. The ambient canonical bundle also ceases to be trivial, and \(e(Y)\) differs from \(e(X)\). Thus simply resolving the general canonical residual does not turn (2) into (3).

The remaining Euler-sign case must contain a genuinely nonsimple canonical point. The determinant method identifies the precise missing global replacement: a boundary identity, including ramification and punctual corrections, whose total contribution is still nonnegative. The existing local counterexamples to a punctual-defect comparison prevent replacing that requirement by a pointwise bound.
