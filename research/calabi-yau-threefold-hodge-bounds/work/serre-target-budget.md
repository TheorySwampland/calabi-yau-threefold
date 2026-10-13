# Serre target budget

## Result

In the full canonical residual setting of [Persistent curve decomposition](persistent-curve-decomposition.md), assume that the polarization \(H\) is very ample and set \(c=c_2(X)H\). Let \(P\ne\varnothing\) be the Cohen–Macaulay subcurve selected by the persistent class, and retain the decomposition and notation

\[
C=P\cup R,\qquad W=P\cap R,\qquad
w=\operatorname{length}W,\qquad
q=\operatorname{length}Q_P.
\]

Write \(d=H[P]\). Then

\[
\boxed{d\ge3,\qquad 0\le q\le d(d-3).}
\tag{1}
\]

These inequalities include nonreduced \(P\). They do not require every generic component of the full singular curve \(C\) to be Kupka. Consequently

\[
\boxed{\chi(\mathcal O_C)\le c-3,\qquad
h^{2,1}(X)-h^{1,1}(X)\le c-3+\frac\lambda2.}
\tag{2}
\]

If the punctual defect \(\lambda\) is positive, the strict curve budget improves these to

\[
\boxed{\chi(\mathcal O_C)\le c-4,\qquad
h^{2,1}(X)-h^{1,1}(X)\le c-4+\frac\lambda2.}
\tag{3}
\]

In particular, the residual case requires \(c\ge3\), and a positive point defect requires \(c\ge4\). Combining the full-curve genus bound with the known global Euler lower bound also gives

\[
\boxed{0\le\lambda\le c^2+c+2.}
\]

Thus the punctual defect is bounded at fixed very ample Chern pairing. An analogous bound below applies to a merely ample Cartier divisor. These are derived statements, pending independent review. The defect estimate uses an existing global Euler inequality; it does not independently prove that inequality or bound both Hodge numbers.

## Reflexive Serre target

The selected curve carries the exact sequence

\[
0\longrightarrow\mathcal O_P
\xrightarrow{\sigma_P}\omega_P\otimes N^{-1}|_P
\longrightarrow Q_P\longrightarrow0,
\qquad N[P]=0.
\tag{4}
\]

The section is a generator at every generic point of \(P\). All-power acyclicity of \(N\), proved in [Negative twist and Bott obstruction](nef-extension-bott.md), gives

\[
\operatorname{Ext}^1_X(I_PN,\mathcal O_X)
\simeq H^0(P,\omega_P\otimes N^{-1}|_P).
\]

Thus \(\sigma_P\) determines an extension

\[
0\longrightarrow\mathcal O_X
\longrightarrow V_P
\longrightarrow I_PN\longrightarrow0.
\tag{5}
\]

The same depth and generic-generation argument as in [Derived defect comparison](derived-defect-comparison.md) makes \(V_P\) reflexive: it is free at every generic point of the curve, and has depth at least two at closed points. Dualizing (5) and using (4) gives

\[
\mathcal E xt^1(V_P,\mathcal O_X)\simeq Q_P,
\qquad
c_1(V_P)=n:=c_1(N),\quad
c_2(V_P)=[P],\quad c_3(V_P)=q.
\tag{6}
\]

The displayed section has the pure curve \(P\) as its Serre zero scheme. No stability assertion is needed here.

## Degree bound

[Vermeire, Lemma 3, p. 171](https://people.se.cmich.edu/verme1pj/c3oncypublished.pdf#page=2), *An effective bound for reflexive sheaves on canonically trivial 3-folds*, Journal of Pure and Applied Algebra 219 (2015), 170–174, applies to a rank-two reflexive sheaf with a section whose zero scheme is a curve. It does not assume that the curve is reduced or smooth. Its proof uses the locally Cohen–Macaulay Serre zero scheme and the plane-degree upper bound on arithmetic genus.

Applied to (5), the numerical calculation is

\[
q=2p_a(P)-2-n[P]
=2p_a(P)-2
\le d(d-3).
\tag{7}
\]

Since \(q\ge0\) and \(d\) is a positive integer, (7) excludes \(d=1,2\), proving (1). Degree three forces \(q=0\); positive \(q\) requires \(d\ge4\). The existing curve budget gives \(d\le c\), and hence

\[
q\le c(c-3).
\]

If \(\lambda>0\), then \(d\le H[C]\le c-1\), and therefore

\[
q\le(c-1)(c-4).
\tag{8}
\]

The monotonicity used here is only on the integer range \(d\ge3\).

For the full singular curve, the decomposition identity gives the more precise estimate

\[
\begin{aligned}
\chi(\mathcal O_C)
&=\chi(\mathcal O_R)-w-\frac q2\\
&\le H[R]-w-\frac q2\\
&=H[C]-d-w-\frac q2.
\end{aligned}
\tag{9}
\]

Using \(d\ge3\) and the ordinary or strict curve budget proves (2) and (3). The Hodge inequality follows from

\[
h^{2,1}(X)-h^{1,1}(X)
=\chi(\mathcal O_C)+\frac\lambda2.
\]

The very ampleness requirement is essential to this use of the embedded curve-genus bound. The earlier bounds \(c-1\) and \(c-2\) continue to apply to a merely ample Cartier divisor.

## Full arithmetic contribution

The plane-degree genus bound used in the cited lemma also applies directly to the full pure Cohen–Macaulay curve \(C\). Set \(s=H[C]\); then \(3\le d\le s\le c\), and

\[
2p_a(C)-2\le s(s-3)\le c(c-3).
\]

Thus (2) fits into the two-sided bound

\[
-\frac{c(c-3)}2\le\chi(\mathcal O_C)\le c-3.
\tag{10}
\]

Equivalently, the curve term in the Euler identity satisfies

\[
\boxed{-2(c-3)\le e(X)+\lambda\le c(c-3).}
\tag{11}
\]

When \(\lambda>0\), the strict degree budget and (3) give

\[
-\frac{(c-1)(c-4)}2\le\chi(\mathcal O_C)\le c-4,
\qquad
\boxed{-2(c-4)\le e(X)+\lambda\le(c-1)(c-4).}
\tag{12}
\]

Consequently the entire arithmetic curve contribution, including its negative part, lies in an explicit interval depending only on \(c\).

## Punctual budget

The global input is [Kanazawa, Theorem 5.3, pp. 12–15](https://arxiv.org/pdf/2609.17513v2#page=12): for a smooth projective threefold with \(K_X\sim0\), very ample \(H\), and \(c=c_2(X)H>0\), one has

\[
e(X)>-6c.
\]

This is the same external lower Euler bound already used in [Fixed second-Chern pairing](fixed-chern.md). It holds without a bound on \(H^3\).

Combining it with (11) first gives \(\lambda<c(c+3)\). When \(\lambda>0\), use the stricter (12) instead:

\[
\lambda<(c-1)(c-4)+6c=c^2+c+4.
\]

The defect \(\lambda\) is even by the established foliation Riemann–Roch calculation, and \(c^2+c+4\) is an even integer. Hence

\[
\boxed{\lambda\le c^2+c+2.}
\]

The zero-defect case is immediate. No comparison of the punctual sheaves \(T\) and \(Q_P\) enters this argument.

The genus bound also yields

\[
e(X)\le c(c-3),
\qquad
\lambda>0\Longrightarrow e(X)\le(c-1)(c-4)-2.
\]

For example, at \(c=12\) these conclusions are \(0\le\lambda\le158\) and \(-70\le e(X)\le108\); positive defect improves the upper Euler endpoint to \(86\).

These bounds constrain the residual singularity data and the Hodge difference at fixed \(c\). They do not bound the Picard number, do not bound the least Chern pairing of a polarization across all Calabi–Yau threefolds, and do not settle unrestricted Hodge boundedness.

## Ample extension

Let \(A\) be an ample Cartier divisor and put \(c_0=c_2(X)A\). The very-ampleness theorem of [Gallego–Purnaprajna, Part 2, Corollary 1.10, PDF p. 38](https://arxiv.org/pdf/alg-geom/9703036#page=38) makes \(8A\) very ample. Its scope is already recorded in [Near-flat topology](near-flat-topology.md) and [Rank-one energy](rank-one-energy.md).

Direct substitution gives the coarse bound \(\lambda\le64c_0^2+8c_0+2\). For \(\lambda>0\), retain the stronger original ample curve budget \(A[C]\le c_0-1\). With \(s'=8A[C]\), the genus and Euler inequalities for \(8A\) give

\[
e(X)+\lambda\le s'(s'-3),\qquad
e(X)>-48c_0,\qquad
8\le s'\le8(c_0-1).
\]

Therefore

\[
\lambda<8(c_0-1)\bigl(8(c_0-1)-3\bigr)+48c_0
=64c_0^2-104c_0+88.
\]

Evenness gives the sharper result

\[
\boxed{\lambda\le64c_0^2-104c_0+86.}
\]

It also holds trivially when \(\lambda=0\). Here \(c_0\) is a positive even integer: positivity follows from the nonempty curve budget, and Riemann–Roch gives \(2A^3+c_0\in12\mathbf Z\). Thus \(c_0\ge2\), and the displayed right side is positive.

## Stability obstruction

Let \(E=\mathcal F^*\). It is generically nef, with

\[
c_1(E)=n,\qquad n^2=0,\qquad nc_2(E)=0,
\qquad c_3(E)=\lambda.
\]

Formal determinant normalization does not establish semistability. For every subsheaf \(G\subset E\), twisting both sheaves by \(N^{-1/2}\) leaves the difference \(\mu_H(G)-\mu_H(E)\) unchanged. Generic nefness only gives \(\mu_{H,\min}(E)\ge0\), whereas normalized generic nefness would require \(\mu_{H,\min}(E)\ge nH^2/2\).

Even on a hypothetical variety carrying the same nonabundant nef \(N\), the bundle \(\mathcal O_X\oplus N\) satisfies the displayed numerical null conditions and is generically nef, but its positive summand destabilizes it. Its formal normalization has summands \(N^{-1/2}\) and \(N^{1/2}\). This example tests the proposed positivity implication; it is not asserted to arise as the dual tangent sheaf of the residual foliation.

For the boundary curve class \(nH\), quotient positivity and \(n^2H=0\) do imply slope-zero semistability of \(E\). This boundary statement does not imply semistability for an ample polarization, and its discriminant inequality contains no third Chern term. Likewise, slope-zero semistability of the Atiyah extension does not make its positive-slope rank-two quotient semistable.

## Varying polarization

Even if the missing ample semistability were supplied, the known rank-two bound does not approach zero by adding large multiples of \(N\) to the polarization. Here is the specialization of the bound in [Vermeire, Theorem 10, p. 173](https://people.se.cmich.edu/verme1pj/c3oncypublished.pdf#page=4).

Assume \(H_t=H+tn\) is a very ample integral polarization to which the theorem applies, and put

\[
a=nH^2>0,\qquad v_t=H_t^3=H^3+3ta,\qquad
k=c_2(\mathcal F)H_t=c_2(\mathcal F)H.
\]

The normalized slope convention in that paper gives

\[
\mu(\mathcal F,H_t)=-\frac{a}{2v_t}.
\]

For large \(t\), this already lies in its normalized interval \(]-1,0]\). If the proof supplies a section of \(\mathcal F^*\otimes\mathcal O_X(rH_t)\), its bound specializes to

\[
\lambda\le D_t(D_t-3)
-\bigl(2rk+3r^2a+2r^3v_t\bigr),
\qquad
D_t=k+ra+r^2v_t.
\tag{13}
\]

For any fixed positive integer \(r\), the right side grows quadratically in \(v_t\). The section-production argument requires \(r>2+\mu(\mathcal F,H_t)\), hence \(r\ge2\) for large finite \(t\); subsequent vanishing bounds may require larger twists. In a genuine normalization with \(c_1=0\), the same calculation becomes

\[
\lambda\le(k+r^2v_t)(k+r^2v_t-3)
-2rk-2r^3v_t,
\]

and grows in the same way. Corollary 7 then requires \(r\ge3\). Thus this theorem supplies no limiting vanishing of \(\lambda\) along the ray.

The bound (1) controls the singularity length of \(V_P\). When \(P=C\), the lengths \(q\) and \(\lambda\) remain the distinct defects in the Atiyah diagram of [Derived defect comparison](derived-defect-comparison.md). The fixed-pairing bounds above instead use the full-curve genus inequality together with the external global Euler lower bound. They supply no local injection, no inequality \(\lambda\le q\), no proof of the Euler sign, and no new control of the Picard number.
