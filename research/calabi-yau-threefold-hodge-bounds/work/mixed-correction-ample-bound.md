# Mixed correction ample bound

Date: 2026-10-12. Status: a general ample-matching obstruction for the two mixed caps, derived below without an independent review. It applies to arbitrary smooth boundary-curve corrections and their distribution between the two caps. It does not assume or prove existence of a smoothing.

## Result

Use the mixed caps of [mixed-boundary-obstruction.md](mixed-boundary-obstruction.md), with common rational boundary

\[
S=\operatorname{Bl}_{15}\mathbf P^2,\qquad
T=3h-\sum_{k=1}^{15}e_k,\qquad T^2=-6.
\]

Let \(\theta\in\operatorname{Aut}(S,T)\) fix \(T\) pointwise, put \(v=\theta^*h\), and set \(d=h\cdot v\). Suppose the rational-interface normal class is corrected by successive blowups along smooth irreducible curves, all disjoint from \(T\), with total class

\[
\sum_{j=1}^{N}C_j=A_\theta=h+v+T.
\tag{1}
\]

The curves may be distributed arbitrarily between the two mixed caps and blown up in any order for which the indicated smooth centers exist. Repeated geometric centers are allowed. If the resulting simple normal crossing central space is projective, then

\[
\boxed{d<6,\qquad\text{hence}\qquad d\le5.}
\tag{2}
\]

In particular, all the actual automorphisms \(\theta_n\) constructed in [split-correction-chern-obstruction.md](split-correction-chern-obstruction.md) for positive odd \(n\) have \(d_n\ge27\) and fail this necessary condition. Their central fibers cannot become projective by changing the decomposition of \(A_{\theta_n}\), the allocation of the centers between the caps, or their order.

This strengthens the one-curve ample-matching obstruction. It does not exclude a projective nearby fiber in an analytic degeneration whose central fiber is nonprojective; the separate cubic/Chern obstruction in the cited split-correction note does exclude nearby Kähler fibers for its particular decomposition.

## Exceptional coefficient

Write an ample class on the two corrected caps and the unchanged cubic threefold in the total-transform exceptional basis as

\[
L_i=a_iH-b_iE_{\mathrm{old},i}
-\sum_{j\in I_i}c_jF_j,
\qquad L_3=tH.
\tag{3}
\]

The sets \(I_1,I_2\) partition the correction centers. Each \(F_j\) denotes the total transform of its exceptional divisor. The curves \(C_j\) in (1) have already been transported to the same copy of \(S\). Ampleness gives

\[
t>0,\qquad b_1,b_2>0,\qquad c_j>0.
\tag{4}
\]

For the old exceptional coefficient, use a general ruling fiber over the old quintic center, away from its finitely many intersections with \(S\). For a new center not repeated later, a ruling fiber over a general point avoids all later centers and has degree \(c_j\). If the same geometric curve is blown up repeatedly, the ruling over a general point becomes a chain. In chronological order its strict component degrees are successive differences of the corresponding total-transform coefficients, followed by the last coefficient. Positivity of those degrees implies positivity of every coefficient as well.

There is a stronger constraint coming from the fifteen old exceptional curves lying in the rational boundary. Denote these by \(e_{i,k}\), using \(h_1=h\), \(h_2=v\), and transporting the second set by \(\theta\). A blowup along a Cartier curve in \(S\) leaves the strict-transform surface isomorphic to \(S\), so each \(e_{i,k}\) remains a curve. The restrictions of the total exceptional transforms are exactly the corresponding \(C_j\). Consequently

\[
0<L_i\cdot e_{i,k}
=b_i-\sum_{j\in I_i}c_j(C_j\cdot e_{i,k}).
\tag{5}
\]

Every correction curve has positive plane degree for either plane model. Indeed, a curve contracted by \(h_i\) would be one of the fifteen \(e_{i,k}\), each of which meets \(T\), whereas the centers avoid \(T\). Also

\[
\sum_{k=1}^{15}C_j\cdot e_{i,k}
=3h_i\cdot C_j>0
\tag{6}
\]

by \(C_j\cdot T=0\). Each summand is a nonnegative integer, since \(C_j\) differs from every \(e_{i,k}\). Thus some summand is at least one. Equations (4)–(6) give the uniform strict estimate

\[
\boxed{0<c_j<b_i\qquad(j\in I_i).}
\tag{7}
\]

This estimate survives arbitrary intersections and successive blowups. Replacing it by positivity alone loses the essential obstruction.

For completeness, distinct successive centers meeting at a point also produce a chain of exceptional ruling curves there. The consecutive coefficient differences must be positive. In particular, an earlier coefficient exceeds a later coefficient whenever the two centers meet on the same cap. At a point through several centers the chain imposes successive differences; it does not impose that the earliest coefficient exceed the sum of all later coefficients. These additional inequalities are unnecessary for (2).

## Matching calculation

The correction centers avoid the cubic interfaces. Matching on those interfaces therefore gives, as before,

\[
a_1-5b_1=a_2-5b_2=t.
\tag{8}
\]

Set

\[
P=2h+T,\qquad Q=2v+T,\qquad
B_i=\sum_{j\in I_i}c_jC_j.
\]

Matching on the rational interface is

\[
B_1-B_2=t(h-v)+b_1P-b_2Q.
\tag{9}
\]

The relevant intersections are

\[
P\cdot h=Q\cdot v=5,\qquad
P\cdot v=Q\cdot h=2d+3,
\qquad A_\theta\cdot h=A_\theta\cdot v=d+4.
\tag{10}
\]

Because \(h,v\) are nef and have strictly positive intersection with every correction curve, (1) and (7) imply

\[
(B_1-B_2)\cdot v
<b_1A_\theta\cdot v=b_1(d+4),
\]

including when one of the two index sets is empty. Pairing (9) with \(v\) and simplifying gives

\[
(t+b_1)(d-1)<5b_2.
\tag{11}
\]

Interchanging the caps and pairing with \(h\) similarly gives

\[
(t+b_2)(d-1)<5b_1.
\tag{12}
\]

For \(d=1\), (2) is immediate. For \(d>1\), multiply (11) and (12):

\[
(d-1)^2
<\frac{25b_1b_2}{(t+b_1)(t+b_2)}<25.
\tag{13}
\]

This proves \(d<6\). The proof uses neither linear independence of \(h,v,T\) nor a prescribed number or class of correction curves.

## Correction bound

For any projective central realization covered by the result,

\[
\sum_j h\cdot C_j=d+4\le9.
\tag{14}
\]

Every center has positive integer plane degree, so \(N\le9\). The total genus, counting repeated geometric centers with their multiplicities, satisfies the sharper bound

\[
\boxed{\sum_jg(C_j)\le d+5\le10.}
\tag{15}
\]

The reason is that an effective nef and big integral divisor \(A\) on a smooth projective surface is 1-connected: for every effective decomposition \(A=B+C\) into nonzero divisors one has \(B\cdot C\ge1\). Indeed, if \(B\cdot C\le0\), nefness gives \(B^2,C^2\ge-B\cdot C\ge0\). The Hodge index theorem excludes \(B\cdot C<0\) for two nonzero effective classes of nonnegative square. If \(B\cdot C=0\), the relation \(A^2>0\) makes at least one of \(B,C\) have positive square, and its orthogonal complement is negative definite, again a contradiction.

Apply this to \(A=A_\theta\), which is nef and big as proved in the preceding mixed-boundary note. Start with any one component copy in (1). For every proper partial divisor \(B\), 1-connectedness implies \(B\cdot(A-B)\ge1\), so some remaining component copy \(C_j\) has \(B\cdot C_j\ge1\). Append that copy and continue. This is an auxiliary ordering of divisor copies, not a requirement on the chronological blowups. The arithmetic-genus identity

\[
p_a(B+C_j)=p_a(B)+g(C_j)+B\cdot C_j-1
\]

then proves

\[
\sum_jg(C_j)\le p_a(A_\theta)
=1+\frac{A_\theta^2+A_\theta\cdot K_S}{2}
=d+5.
\]

These bounds close off growth of the correction topology within the centrally projective version of this fixed mixed-cap scheme.

## Fixed exceptional criterion

There is a useful obstruction independent of degree. Suppose \(h\ne v\) and there is a subset \(\mathcal F\) of the original exceptional curves such that

* \(\theta^*e=e\) for every \(e\in\mathcal F\).
* Every correction curve in (1) meets some \(e\in\mathcal F\).

For such an \(e\), one has \(h\cdot e=v\cdot e=0\), \(T\cdot e=1\), and \(A_\theta\cdot e=1\). The decomposition (1) therefore has exactly one center copy meeting \(e\), with intersection multiplicity one. If \(z_j=c_j\) on the first cap and \(z_j=-c_j\) on the second, pairing (9) with \(e\) gives \(z_j=b_1-b_2\). The second assumption makes this true for every center. Therefore

\[
B_1-B_2=(b_1-b_2)A_\theta,
\]

and (9) reduces to

\[
(t+b_1+b_2)(h-v)=0,
\tag{16}
\]

which contradicts ampleness. Hence the central space is not projective.

One sufficient geometric condition for the second assumption is that contracting the curves in \(\mathcal F\) yields a surface with ample anticanonical class. A curve avoiding all of \(\mathcal F\) would descend to a nonzero effective curve of anticanonical degree zero, contradicting ampleness. The next paragraph verifies the needed condition directly for the cubic involutions, without requiring a classification of other automorphisms.

## Cubic involution

The individual cubic involutions on the actual fifteen-point surface are excluded as well, although their degree \(d=3\) passes (2). Use the surface of [split-correction-chern-obstruction.md](split-correction-chern-obstruction.md), and take \(\theta=\sigma_a\) for one of its three chosen nonflex points \(a\). Its active block consists of \(a,a_1,\ldots,a_4\), where

\[
2a_j+a\sim h|_{T_0},\qquad
\sum_{j=1}^4a_j\sim2h|_{T_0}-2a.
\tag{17}
\]

The remaining ten exceptional classes are fixed by \(\sigma_a\). For each such class \(e\),

\[
h\cdot e=v\cdot e=0,\qquad
T\cdot e=1,\qquad A_\theta\cdot e=1.
\tag{18}
\]

Every correction curve meets at least one of these ten outside exceptional curves. Here is a direct proof. The five active points have no three collinear. A line through \(a,a_j,a_k\) with \(j\ne k\), combined with the first relation in (17), would give \(a_j=a_k\). A line through three distinct tangent points, combined with both relations in (17) and the relation for the fourth tangent point, would give \(3a\sim h|_{T_0}\), contrary to the nonflex assumption.

Consequently the unique conic through the five active points is smooth and irreducible. Any irreducible plane curve of degree \(q\) other than that conic has sum of multiplicities at the active points at most \(2q\), by Bézout. The conic itself has anticanonical degree \(6-5=1\) on the surface obtained by blowing up only those five points. Thus no nonexceptional curve on that five-point surface has anticanonical degree zero. A correction curve avoiding all ten outside exceptionals would descend to precisely such a curve of anticanonical degree zero, because \(T\cdot C_j=0\). This is impossible.

The fixed exceptional criterion applies. Thus no decomposition or distribution of the correction produces a projective central fiber for an individual cubic involution.

## Generated subgroup

Together, the degree bound and the cubic-involution obstruction exclude every nonidentity word in the three explicit involutions \(\sigma_p,\sigma_q,\sigma_r\). Here is an elementary degree estimate, avoiding any additional claim about the full automorphism group of \(S\).

Use the classes \(f_a=2e_a+\sum_{j=1}^4e_{a_j}\), as in the split-correction note. Applying a reduced word to \(h\) gives a class of the form

\[
v=dh-\sum_{a=p,q,r}k_af_a,
\qquad d=2\sum_a k_a+1.
\tag{19}
\]

Applying the next involution \(\sigma_a^*\) changes only

\[
d'=3d-8k_a,\qquad k'_a=d-3k_a,
\tag{20}
\]

and leaves the other \(k\)'s unchanged. After one letter, the selected coefficient is one and the other two vanish; the degree is three. Inductively, the coefficient belonging to the last applied letter is strictly greater than the sum of the other coefficients, and all coefficients are nonnegative. To verify preservation, let the next letter be \(a\), different from the previous last letter \(b\), and set \(K=\sum_{c\ne a}k_c\). The induction hypothesis gives \(K\ge k_a+1\). Consequently

\[
k'_a=2K-k_a+1>K,
\qquad
d'-d=4(K-k_a)+2\ge6.
\tag{21}
\]

Thus every reduced word of length \(\ell\ge2\) has

\[
d\ge3+6(\ell-1)\ge9,
\]

and fails (2). A word of length one is excluded by the preceding cubic-involution argument. Cancellation of adjacent equal involutions reduces any word to one of these cases or to the identity. Therefore this entire explicit subgroup supplies no centrally projective twisted example under arbitrary permitted correction.

The unresolved distinction is between a projective central realization and a merely analytic semistable realization with projective nearby fibers. Automorphisms outside this explicitly generated subgroup are not classified by these arguments.
