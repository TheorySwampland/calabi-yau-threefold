# Final cap degree from bounded cap varieties

Date: 2026-10-27. Status: derived bridge from the established singular-cap boundedness to the numerical hypothesis in [dlt-k3-link-root-defect.md](dlt-k3-link-root-defect.md), pending mathematical review. No new boundedness theorem for singular small models or smoothing topology is asserted.

## Result

Consider the actual dlt chains in [dlt-k3-chain-reflexive-cap.md](dlt-k3-chain-reflexive-cap.md), with their distinguished initial ample class. Let \((Z,S)\) be a terminal cap. The existing cap lemma gives:

* \(Z\) belongs to a bounded family of normal projective canonical threefolds.
* \(S\) is a prime \(\mathbb Q\)-Cartier Du Val K3 divisor with \(S\sim-K_Z\).
* The actual chain identifies the positive normal class on the minimal K3 resolution with \(P=A+E\), where \(A\) is ample and \(E\) is an effective rational divisor.

Then there are an ample integral Cartier divisor \(H_S\) on each \(S\) and a uniform constant \(B_{\rm cap}\) such that, writing \(\pi:\widetilde S\to S\),

\[
H=\pi^*H_S,
\qquad
P=\pi^*[\mathcal N_{S/Z}],
\]

one has

\[
0<H\cdot P\le B_{\rm cap},
\qquad
0<H^2\le B_{\rm cap}.
\tag{1}
\]

The pullback defining \(P\) is the \(\mathbb Q\)-Cartier pullback of a divisor representing the reflexive normal, as in the root-defect note. The proof needs neither a uniform Cartier index for \(K_Z\) nor a previously established bounded family of pairs \((Z,S)\).

## Bounded polarization on the cap

The boundedness of \(Z\) is the conclusion already obtained from [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Corollary 1.4](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d9a01fe9-f588-4ed8-974c-a93ed02f56d2/content#page=3). The earlier cap argument supplies its \(1/2\)-lc big log Calabi–Yau boundary. No anticanonical MMP is needed for the present bridge.

Choose a finite-type projective family containing all these cap varieties. A sufficiently high power of a relative ample bundle, followed by a finite flattening stratification, supplies very ample Cartier divisors \(L\) on the fibers with only finitely many Hilbert polynomials

\[
Q_Z(m)=\chi(Z,\mathcal O_Z(mL)).
\]

Put

\[
d=L^3,
\qquad e=L^2\cdot S.
\tag{2}
\]

Both numbers are determined by the Hilbert polynomial. Here is an argument avoiding any singular Riemann–Roch correction.

Choose two general members \(T_1,T_2\in|L|\). The curve \(C=T_1\cap T_2\) is smooth and avoids \(\operatorname{Sing}Z\): normality gives \(\dim\operatorname{Sing}Z\le1\), and two general hyperplanes avoid this locus. The hyperplanes form a regular sequence, since a canonical variety is Cohen–Macaulay. Thus

\[
Q_C(m)=Q_Z(m)-2Q_Z(m-1)+Q_Z(m-2)
\]

determines \(d=\deg_L C\) and \(g(C)\). Adjunction on the smooth neighborhood of \(C\) gives

\[
2g(C)-2=(K_Z+2L)\cdot L^2,
\]

and therefore

\[
e=L^2\cdot(-K_Z)=2d+2-2g(C).
\tag{3}
\]

Since \(S\) is a nonzero effective prime divisor and \(L\) is very ample, \(e\) is a positive integer. The finite list of Hilbert polynomials gives a finite list of positive pairs \((d,e)\).

## Normal degree

Set \(H_S=L|_S\), which is ample and Cartier even when \(S\) is not Cartier on \(Z\). Then

\[
H^2=e.
\tag{4}
\]

The actual normal has the expected \(\mathbb Q\)-restriction class. Indeed, if \(rS\) is Cartier, then

\[
\mathcal N_{S/Z}^{[r]}
\simeq\mathcal O_Z(rS)|_S.
\]

The two reflexive sheaves agree on the smooth Cartier locus of the boundary, whose complement is finite, and hence agree everywhere. Consequently intersection theory gives

\[
H\cdot P=L\cdot S^2.
\tag{5}
\]

Take a general normal surface \(T\in|L|\), and a smooth projective resolution \(\rho:\widehat T\to T\). Pull back the ample class \(L|_T\) and the \(\mathbb Q\)-Cartier class \(S|_T\). The Hodge index theorem on \(\widehat T\) yields

\[
(L\cdot S^2)(L^3)
\le(L^2\cdot S)^2.
\]

Using (2) and (5),

\[
H\cdot P\le\frac{e^2}{d}.
\tag{6}
\]

This upper bound is valid regardless of the Cartier index of \(S\). Positivity uses the actual chain: its established matching identity \(P=A+E\), with \(A\) ample and \(E\ge0\), gives

\[
H\cdot P=H\cdot A+H\cdot E>0
\]

because \(H\) is nef and big. Choose

\[
B_{\rm cap}
=\max_{(d,e)}\left\{e,\frac{e^2}{d}\right\},
\tag{7}
\]

over the finite list above. Equations (4), (6), and (7) prove (1).

## Pair boundedness as a consequence

The same argument also bounds the pairs \((Z,S)\). Since \(S\) has Du Val singularities and K3 minimal resolution, rationality of its singularities and surface Riemann–Roch give

\[
\chi(S,\mathcal O_S(mH_S))
=\frac e2m^2+2.
\tag{8}
\]

Only finitely many values of \(e\) occur. Relative Hilbert schemes with the finitely many polynomials (8), over the bounded polarized cap families, parameterize a finite-type family containing every pair \((Z,S)\). This consequence is not required for the inequality (6).

## Consequence and remaining scope

The explicit degree input in the exceptional-root theorem now follows from the inherited cap boundedness. Its ADE coefficient bound, bounded ample replacement on \(\widetilde S\), bounded nonzero-defect count, and bounded canonical divisorial weights therefore apply to the stated actual dlt chains without an additional cap-degree hypothesis.

This establishes the numerical bridge only. The remaining singular-link issue concerns small birational models and nearby-cycle contributions. The standard \(\mathbb Q\)-projective-line description of a zero-defect component identifies that component but does not, by itself, prove cancellation in a degeneration with singular total space.
