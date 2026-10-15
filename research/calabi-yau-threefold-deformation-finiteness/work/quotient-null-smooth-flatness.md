# Finite-volume dynamics forces smooth pencil flatness

Date: 2026-10-16. Status: direct consequence of the accepted smooth connection equation, its Bianchi identity, the actual unitary-phase covariance, and two-sided finite-measure recurrence. This note accepts [the curvature calculation](quotient-null-pencil-curvature.md) and [the invariant transverse tensor](quotient-null-transverse-metric.md). It neither establishes a smooth carrier nor extends any tensor across its complement.

The new conclusion is conditional but stronger than a tensor-weight calculation alone: every invariant smooth nondegenerate carrier with full-support finite invariant measure and the stated Lyapunov splitting has flat connection. The possible nonzero torsion is confined almost everywhere to the common zero-exponent direction; that component remains precisely the obstruction to holomorphicity of the null line.

## Setup

On a smooth open set let \(\alpha,\beta\) be independent \((1,0)\)-forms with the accepted unique connection
\[
d\alpha=\eta\wedge\alpha+\zeta\wedge\bar\alpha,
\qquad
d\beta=\eta\wedge\beta+\zeta\wedge\bar\beta,
\qquad
\bar\eta=-\eta,\quad \zeta\in\Omega^{1,0}.
\tag{1}
\]
Put
\[
\begin{gathered}
K^{1,0}=\ker\alpha\cap\ker\beta,
\qquad A=\alpha\wedge\beta,
\qquad W=\alpha\wedge\bar\beta-\beta\wedge\bar\alpha,\\
F=d\eta-\zeta\wedge\bar\zeta,
\qquad G=d\zeta-2\eta\wedge\zeta.
\end{gathered}
\tag{2}
\]
The accepted algebraic curvature formula is
\[
F=aA-\bar a\bar A+ibW,
\qquad
G=ibA-\bar aW,
\qquad a\in\mathbb C,\quad b\in\mathbb R.
\tag{3}
\]
The accepted holomorphicity criterion is
\[
K^{1,0}\text{ is holomorphic}
\quad\Longleftrightarrow\quad
\zeta|_{K^{1,0}}=0.
\tag{4}
\]
All these statements are local, so a global choice of \(\alpha,\beta\) is unnecessary.

## Exact covariance

Suppose an acting automorphism satisfies
\[
g^*\binom\alpha\beta
=e^{i\theta_g}S_g\binom\alpha\beta,
\qquad S_g\in SL_2(\mathbb R)\text{ constant}.
\tag{5}
\]
The phase is smooth locally wherever both coframes are smooth; its local real lift need not exist globally. Differentiating (5) and invoking uniqueness in (1) gives
\[
\boxed{
g^*\eta=\eta+i\,d\theta_g,
\qquad
g^*\zeta=e^{2i\theta_g}\zeta.
}
\tag{6}
\]
Consequently
\[
\boxed{
g^*F=F,
\qquad
g^*G=e^{2i\theta_g}G.
}
\tag{7}
\]
Indeed, the derivatives of the phase in \(g^*G\) cancel exactly. Moreover
\[
g^*A=e^{2i\theta_g}A,
\qquad g^*W=W,
\qquad
a\circ g=e^{-2i\theta_g}a,
\qquad b\circ g=b.
\tag{8}
\]
These formulas also describe a change of local coframe. Thus \(\zeta\) and \(G\) are tensors valued in the same Hermitian line bundle, with unitary transition and action factors. Their pointwise norms with respect to a fixed background metric are well defined. The connection form \(\eta\) has an inhomogeneous transformation law and is not such a tensor.

## Recurrence without bounded coefficients

**Lemma.** Let \(f\) preserve a finite measure \(\mu\), let its derivative have a two-sided Oseledets splitting, and let \(T\) be a finite measurable covariant tensor valued in a line bundle whose action on the fibers is unitary. Assume \(f^*T=T\) in this bundle sense. Then, almost everywhere, \(T\) vanishes on every tuple of Lyapunov vectors whose exponents have nonzero sum.

**Proof.** Choose a background tensor norm. The measurable sets \(B_m=\{|T|\leq m\}\), \(m\in\mathbb N\), cover the locus where \(T\) is finite. Almost every point of every \(B_m\) returns to \(B_m\) infinitely often in both time directions, by recurrence for \(f\) and \(f^{-1}\). Let \(v_j\) have exponents \(\lambda_j\), with \(\Lambda=\sum_j\lambda_j>0\), and use backward return times \(n_k\to\infty\). Unitarity and invariance give
\[
|T_x(v_1,\ldots,v_r)|
=|T_{f^{-n_k}x}(D f^{-n_k}v_1,\ldots,D f^{-n_k}v_r)|
\leq m\prod_j|D f^{-n_k}v_j|\longrightarrow0.
\tag{9}
\]
For \(\Lambda<0\), use forward return times instead. No integrability of \(\log^+|T|\), global coefficient bound, or bound for all iterates is used. \(\square\)

Assume now that the complex Lyapunov splitting on the smooth carrier is
\[
T^{1,0}X=E^+\oplus K^{1,0}\oplus E^-,
\qquad (\chi,0,-\chi),\quad \chi>0,
\tag{10}
\]
almost everywhere. Apply the lemma to (6). It gives the exact conclusion
\[
\boxed{\zeta(E^+)=\zeta(E^-)=0\quad\mu\text{-almost everywhere}.}
\tag{11}
\]
Thus \(\zeta\) belongs to the annihilator of \(E^+\oplus E^-\); writing it as a covector on \(K^{1,0}\) uses this measurable splitting. Formula (11) does not say that \(\zeta(K^{1,0})=0\). For a countable group, one may intersect the full-measure sets for all elements having splitting (10); \(\zeta\) then annihilates every nonzero-exponent direction of every such element. A vanishing conclusion for its remaining central component requires an additional geometric input.

For comparison, choose a real eigenbasis for the hyperbolic matrix \(S_f\). The two transverse complex covectors have exponents \(+\chi\) and \(-\chi\), and their conjugates have the same respective exponents. Each of
\[
A,\qquad\bar A,\qquad W
\tag{12}
\]
has total weight zero. Therefore direct recurrence applied to (7) does not eliminate any of the three real curvature parameters in (3). The stronger flatness statement below uses the differential identities as well.

## Local curvature obstruction

**Proposition.** Without any dynamical assumption, the connection is flat on the open set
\[
\{x:\zeta|_{K^{1,0}_x}\neq0\}.
\tag{13}
\]
Equivalently, the null line is holomorphic on the nonflat locus \(\{(a,b)\neq(0,0)\}\).

**Proof.** Define
\[
\mathcal B=\begin{pmatrix}\eta&\zeta\\\bar\zeta&-\eta\end{pmatrix},
\qquad
\mathcal R=d\mathcal B-\mathcal B\wedge\mathcal B
=\begin{pmatrix}F&G\\\bar G&-F\end{pmatrix}.
\]
The identity \(d\mathcal R=\mathcal B\wedge\mathcal R-\mathcal R\wedge\mathcal B\) reads
\[
dF=\zeta\wedge\bar G-\bar\zeta\wedge G,
\qquad
dG-2\eta\wedge G=-2\zeta\wedge F.
\tag{14}
\]
Equation (1) also gives
\[
dA=2\eta\wedge A+\zeta\wedge W,
\qquad
dW=2\zeta\wedge\bar A+2\bar\zeta\wedge A.
\tag{15}
\]
Write \(Da=da+2\eta a\) and \(D\bar a=d\bar a-2\eta\bar a=\overline{Da}\). Substituting (3) and (15) into (14) gives the exact identities
\[
\begin{aligned}
0={}&(Da+3ib\bar\zeta)\wedge A
 +(-D\bar a+3ib\zeta)\wedge\bar A\\
 &+(2a\zeta-2\bar a\bar\zeta+i\,db)\wedge W,
\end{aligned}
\tag{16}
\]
and
\[
\begin{aligned}
0={}&(i\,db-2\bar a\bar\zeta+2a\zeta)\wedge A
 -4\bar a\zeta\wedge\bar A\\
 &+(3ib\zeta-D\bar a)\wedge W.
\end{aligned}
\tag{17}
\]
For \(V\in K^{1,0}\), all three two-forms \(A,\bar A,W\) annihilate \(V\), and \(\bar\zeta(V)=0\). Contracting (17) with \(V\) and taking the \((0,2)\) component therefore gives
\[
\boxed{\bar a\,\zeta(V)=0.}
\tag{18}
\]
On the open set (13), this forces \(a=0\) identically, so \(D\bar a=0\) there. The \((1,1)\) component of the same contracted identity then gives \(3ib\zeta(V)W=0\), hence \(b=0\). Thus \(F=G=0\) there. Its contrapositive and (4) give the final assertion. \(\square\)

In particular, pointwise algebraic allowance of three curvature parameters does not imply that nonzero curvature can coexist locally with a nonholomorphic common null line.

## Smooth flatness theorem

**Theorem.** Let \(O\) be an invariant smooth nondegenerate open carrier for the pencil. Assume the covariance (5), a finite invariant measure \(\mu\) whose restriction to \(O\) gives positive mass to every nonempty open subset of \(O\), and the almost-everywhere splitting (10) for one acting element. Then
\[
\boxed{F=G=0\quad\text{everywhere on }O.}
\tag{19}
\]

**Proof.** Let \(N\subset O\) be the open nonflat locus. The local proposition gives \(\zeta|_K=0\) everywhere on \(N\). Recurrence gives (11) almost everywhere on \(O\); together these imply \(\zeta=0\) almost everywhere on \(N\). Smoothness of \(\zeta\) and full support of \(\mu|_O\) imply \(\zeta=0\) identically on \(N\). Hence \(G=d\zeta-2\eta\wedge\zeta=0\) there. Formula (3), with its independent \((2,0)\) and \((1,1)\) components, forces \(b=a=0\) on \(N\), contradicting its definition unless \(N\) is empty. \(\square\)

This argument extends an almost-everywhere conclusion only for smooth tensors on open sets. It never assumes that the Oseledets subspaces extend continuously. Full support is essential for this particular extension step; finite measure alone does not justify it.

The theorem also applies to the invariant saturation
\[
O=\bigcup_{g\in\Gamma}gU
\tag{20}
\]
of any already existing smooth nondegenerate patch \(U\), provided the measure has full support on this saturation and the accepted splitting holds there almost everywhere. Smoothness and nondegeneracy propagate to every translate by the automorphism covariance. Overlaps have smooth phase changes, so (1)–(8) define the same local connection and curvature data. One restricts the finite invariant measure to \(O\) and applies the theorem. This construction does not assert that a nonempty such \(U\) exists.

## Remaining central obstruction

On any invariant open subset of \(O\), full support and recurrence yield the stronger equivalence
\[
\boxed{
K^{1,0}\text{ holomorphic}
\quad\Longleftrightarrow\quad\zeta=0.
}
\tag{21}
\]
The forward implication combines (4) and (11), followed by smooth extension from a full-measure set; the reverse implication is (4). If these conditions hold, (19) gives \(d\eta=0\). Locally write \(\eta=i\,d\varphi\) with \(\varphi\) real. Then
\[
d(e^{-i\varphi}\alpha)=d(e^{-i\varphi}\beta)=0,
\tag{22}
\]
and these are closed holomorphic \((1,0)\)-forms supplying the original pencil factors. Global continuation can still have flat unitary monodromy.

If instead \(\zeta|_K\neq0\), the theorem supplies a flat \(SU(1,1)\) connection, and its flat trivialization can mix \((1,0)\) and \((0,1)\) forms. Flatness therefore does not supply holomorphic factors. The already accepted local varying-period expression
\[
\eta=-\frac{i\,du}{2v},
\qquad \zeta=\frac{i\,d\tau}{2v},
\qquad F=G=0
\]
illustrates this exact local distinction; no finite invariant-volume realization of that expression is asserted here.

Thus the nonzero Lyapunov weights eliminate transverse torsion, and the Bianchi identity eliminates curvature. The surviving zero-weight quantity is \(\zeta|_K\). Neither this proof nor a direct recurrence argument makes it vanish, and no regularity or extension of the measurable pencil is obtained.
