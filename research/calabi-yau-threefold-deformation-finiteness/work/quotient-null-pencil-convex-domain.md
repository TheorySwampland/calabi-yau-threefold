# Convex calibration on the full pencil cone

Date: 2026-10-16. Status: an unconditional variational formulation for the actual \(L^1\) coefficient pencil. Its finite determinant energy is calibrated by an extended-valued convex function. The interior of this function's domain contains every nondegenerate pencil, and the calibration can be made smooth and strongly convex near any one such value. This does not give a regularity theorem: the domain is a genuine constraint, and normalized energy can still concentrate. The precise concentration obstruction is recorded in [the defect note](quotient-null-pencil-defect.md).

## Input

Let \(V\) be the real space of triples of real \((1,1)\)-forms on \(\mathbf C^3\), and let
\[
\overline{\mathcal M}=\{P_A:A\in\operatorname{Mat}_{3\times2}(\mathbf C)\}
\]
be the full closed congruence cone, including its rank-one and zero values. Its nondegenerate part is \(\mathcal M\). Use the quadratic form \(q=q_K\), \(K>3/2\), of the [null-Lagrangian note](quotient-null-pencil-null-lagrangian.md), with symmetric polarization \(B\):
\[
q(H)=B(H,H),\qquad Dq(H)\cdot Z=2B(H,Z).
\]
The relevant established properties are
\[
\begin{gathered}
q(P-Q)\ge0\qquad(P,Q\in\overline{\mathcal M}),\\
q(P-Q)=0,\ Q\in\mathcal M\quad\Longrightarrow\quad P=Q,\\
q|_{T_Q\mathcal M}>0\qquad(Q\in\mathcal M),
\end{gathered}
\tag{1}
\]
and, for every fixed \(Q\in\mathcal M\),
\[
q(P-Q)\ge c_Q\min\{|P-Q|^2,|P-Q|\}
\quad(P\in\overline{\mathcal M}).
\tag{2}
\]
The latter estimate is locally uniform as \(Q\) varies in a compact nondegenerate set. In particular, if \(R\ne0\) is degenerate, then
\[
q(R)=0,\qquad B(Q,R)<0\quad(Q\in\mathcal M).
\tag{3}
\]

The actual field satisfies
\[
P\in L^1_{\mathrm{loc}},\qquad dP=0,\qquad
P(x)\in\mathcal M\cup\{0\}\text{ a.e.},\qquad q(P)\in L^1_{\mathrm{loc}}.
\tag{4}
\]
The last statement is determinant integrability, not integrability of every squared coefficient. The same note proves that this determinant density is precisely the trace of the common Bedford–Taylor pencil square.

## The supporting envelope and its domain

Define
\[
\boxed{\displaystyle
F_0(X)=\sup_{P\in\overline{\mathcal M}}
\{q(P)+Dq(P)\cdot(X-P)\}
=\sup_{P\in\overline{\mathcal M}}
\{2B(P,X)-q(P)\}.}
\tag{5}
\]
The value \(+\infty\) is allowed. Let \(\mathcal R\) be the compact normalized degenerate link
\[
\mathcal R=
\{R\in\overline{\mathcal M}:q(R)=0,
\ \operatorname{tr}R(I)=1\}.
\]
Set
\[
\mathcal D=\{X\in V:B(X,R)<0\text{ for every }R\in\mathcal R\}.
\tag{6}
\]

**Proposition.** The function \(F_0\) is proper, nonnegative, lower semicontinuous, and convex. It satisfies
\[
F_0(P)=q(P),\qquad Dq(P)\in\partial F_0(P)
\quad(P\in\overline{\mathcal M}).
\tag{7}
\]
Moreover,
\[
\boxed{\operatorname{int}(\operatorname{dom}F_0)=\mathcal D,
\qquad \mathcal M\subset\mathcal D.}
\tag{8}
\]
In particular, \(F_0\) is finite on an open convex neighborhood of every nondegenerate pencil.

**Proof.** A supremum of affine functions is convex and lower semicontinuous. The value \(P=0\) in (5) gives nonnegativity. For \(Q\in\overline{\mathcal M}\), the identity
\[
q(Q)-\{2B(P,Q)-q(P)\}=q(P-Q)\ge0
\]
shows \(F_0(Q)\le q(Q)\). Equality follows by choosing \(P=Q\). Its supporting affine function remains below \(F_0\) everywhere, proving the subgradient assertion. Thus \(F_0\) is proper.

If \(B(X,R)>0\) for a degenerate \(R\), the values at \(P=tR\) in (5) tend to infinity. Hence
\[
\operatorname{dom}F_0\subset
\{X:B(X,R)\le0\text{ for every }R\in\mathcal R\}.
\tag{9}
\]
Each functional \(B(\,\cdot,R)\) is nonzero. One way to check this is to note that the bilinear pairing \((H,J)\mapsto H\wedge J\wedge h_0\) on real \((1,1)\)-forms is nondegenerate, and the source coefficient matrix of \(-K(U^2+V^2)-C^2-UV\) is nondegenerate for \(K>1/2\). Thus equality in any one constraint in (9) excludes interior membership.

Conversely, fix \(X\in\mathcal D\). By compactness, \(B(X,R)\le-c<0\) on \(\mathcal R\), and this remains uniformly negative for normalized conic values near \(\mathcal R\) and for \(X'\) near \(X\). Write any nonzero conic value as \(tS\), with \(\operatorname{tr}S(I)=1\). Near the degenerate link,
\[
2tB(S,X')-t^2q(S)\le-ct.
\]
On the remaining compact part of the normalized link, \(q(S)\ge\delta>0\), so this expression is uniformly bounded above by the maximum of a scalar quadratic polynomial in \(t\). Therefore \(F_0\) is finite on a neighborhood of \(X\). This proves (8), using (3) for the inclusion of \(\mathcal M\). \(\square\)

## Local smoothness of the minimal envelope

**Proposition.** The function \(F_0\) is smooth on a neighborhood of every \(Q\in\mathcal M\), and
\[
F_0(Q)=q(Q),\qquad DF_0(Q)=Dq(Q).
\tag{10}
\]
Its Hessian at such a point is generally only semidefinite.

**Proof.** Uniformly for \(X\) near \(Q\), the preceding proof confines every positive maximizing value in (5) to a compact set of nondegenerate conic points: directions near the degenerate link have negative objective for \(t>0\), and the remaining large amplitudes have negative objective by their quadratic term. At \(X=Q\), strictness in (1) makes \(P=Q\) the unique maximizer. Therefore all maximizers for nearby \(X\) lie in a small smooth chart of \(\mathcal M\) around \(Q\).

In this chart, the objective \(2B(P,X)-q(P)\), viewed as a function of \(P\), has at \((P,X)=(Q,Q)\) a negative definite tangent Hessian \(-2B|_{T_Q\mathcal M}\). The implicit function theorem gives a unique smooth critical point, which is the global maximizer after shrinking the neighborhood. Substitution in (5) gives the assertion.

To make the Hessian explicit, represent \(q(X)=X^{\mathsf T}HX\), and let the columns of \(J\) form a basis of \(T_Q\mathcal M\). Then
\[
D^2F_0(Q)=2HJ(J^{\mathsf T}HJ)^{-1}J^{\mathsf T}H.
\tag{11}
\]
Its rank is \(\dim\mathcal M=11\), while \(\dim V=27\). \(\square\)

This degeneracy can occur on the wave cone of the closed-form operator. At the pencil with \(a=dz_1\), \(b=dz_2\), put
\[
h_1=i\,dz_1\wedge d\bar z_1,
\qquad \Psi=(-2Kh_1,h_1,0).
\]
It is a nonzero closed-form symbol value for \(\xi=dx_1\). For every tangent variation \(T=(\delta U,\delta V,\delta C)\),
\[
B(T,\Psi)\,dV_0
=(2K^2-\tfrac12)\,\delta U\wedge h_1\wedge h_0=0,
\]
since \(\delta U=i(\delta a\wedge d\bar z_1+dz_1\wedge\delta\bar a)\). Thus (11) vanishes on \(\Psi\). The minimal supporting envelope alone is not a strongly elliptic integrand even at this nondegenerate pencil.

## A locally strongly convex calibration

The preceding degeneracy is removable without imposing conditioning on the other conic values.

**Theorem.** For each \(Q\in\mathcal M\), there is a proper extended-valued convex function \(F_Q\ge F_0\) such that
\[
\begin{gathered}
F_Q(P)=q(P),\qquad Dq(P)\in\partial F_Q(P)
\quad(P\in\overline{\mathcal M}),\\
\operatorname{dom}F_Q=\operatorname{dom}F_0,
\end{gathered}
\tag{12}
\]
and \(F_Q\) is smooth and strongly convex on a full ambient ball around \(Q\).

**Proof.** In a tubular neighborhood of \(Q\), let \(\pi\) be smooth nearest-point projection to \(\mathcal M\). Set
\[
f(X)=q(X)+\Lambda|X-\pi(X)|^2.
\tag{13}
\]
Tangent positivity in (1) makes \(D^2f(Q)\) positive definite for sufficiently large \(\Lambda\); the positive normal block absorbs the bounded mixed block. Fix a ball \(B_R(Q)\) on which \(f\) is smooth and uniformly strongly convex. Along \(\mathcal M\) in this ball,
\[
f=q,\qquad Df=Dq.
\]

Prescribe the original jets \((q,Dq)\) on the entire conic set and the \((f,Df)\) jets on a small closed ball \(\overline B_r(Q)\). These two jet families satisfy every mutual supporting-plane inequality if \(r\) is sufficiently small. For conic points in \(B_R(Q)\), this follows from strong convexity of \(f\). For a conic point \(P\) with \(|P-Q|\ge R/2\), (2) gives
\[
q(P-Q)\ge c_R(1+|P-Q|).
\tag{14}
\]
Replacing \(Q\) and its jet by \(Y\in\overline B_r(Q)\) and \((f(Y),Df(Y))\) changes either oriented supporting-plane gap by at most
\[
C r(1+|P-Q|).
\]
Choose \(r\) so this is at most half of (14). Together with the original secant inequality for two conic points, this proves the claimed compatibility.

Now take the supremum of all affine supporting functions prescribed by these two jet families. The result is convex. Compatibility and the self-supporting plane give equality with \(q\) on the conic set and with \(f\) on \(\overline B_r(Q)\). The original conic planes remain supporting, so \(Dq(P)\) remains a subgradient at each conic value. The added local family has bounded values and gradients and hence has a finite supremum at every \(X\in V\); it does not alter the domain of (5). This proves (12). \(\square\)

## The actual field is a calibrated minimizer

**Corollary.** Let \(P\) satisfy (4), and let \(F\) be either \(F_0\) or any \(F_Q\). For every smooth compactly supported closed coefficient triple \(\psi\),
\[
\boxed{\displaystyle
\int\bigl[F(P+\psi)-F(P)\bigr]\ge0.}
\tag{15}
\]
The inequality is interpreted in the extended sense if the competitor has infinite energy.

**Proof.** The supporting plane at the conic value \(P(x)\) gives
\[
F(P+\psi)-F(P)\ge Dq(P)\cdot\psi.
\]
The right side is integrable since \(P\in L^1\) and \(\psi\) is smooth. Its integral is zero: the compactly supported closed two-form triple is exact on the coordinate ball, and the polarized exterior null-Lagrangian identity transfers its exterior derivative to the closed field \(P\). This argument uses only \(L^1\) coefficients against smooth forms. Since \(F(P)=q(P)\in L^1\), integration proves (15). \(\square\)

Thus the actual field is a local minimizer for an integrand that is smooth and strongly convex near any chosen nonzero Lebesgue value. There is no whole-ball rank-conditioning assumption in this statement.

## What the formulation does not supply

The constraint in (9) is essential. If the actual field approaches its boundary on arbitrarily small subsets of every ball, a small smooth closed variation can leave the finite domain there. Being small in coefficient norm does not ensure that such a variation is an admissible finite-energy competitor. The local strong convexity of \(F_Q\) therefore does not by itself supply the comparison construction required in an epsilon-regularity proof.

Nor is there a global upper linear-growth bound: along every nondegenerate ray, \(F(tP)=t^2q(P)\). A globally finite differentiable convex extension matching the original jets is already excluded by the [rank-one ray obstruction](quotient-null-pencil-calibration.md#why-the-full-cone-has-a-different-extension-problem). The extended-domain construction is compatible with that obstruction.

The [all-cone blowup analysis](quotient-null-pencil-defect.md) eliminates oscillation: the normalized fields converge in measure and in \(L^1\) to a smooth tangent solution. It leaves a positive closed \((2,2)\) concentration defect in the normalized quadratic energy. Neither (15) nor the local modification (13) has been shown to make that defect vanish. A usable next theorem would need either a finite-energy closed comparison that respects this domain, or an estimate excluding that actual concentration. Applying a regularity theorem that assumes a globally finite growth-controlled integrand would omit this remaining step.
