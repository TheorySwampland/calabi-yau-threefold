# Rational inertia weight obstruction

Date: 2026-10-25. Status: a strict cubic/Chern condition on actual fixed weights, exclusion of a single smooth rational conic fixed component, an exact exceptional-cohomology calculation, and a conditional fundamental-group criterion. These are new deductions awaiting independent review. The general weighted sign and unrestricted deformation finiteness remain unresolved.

## Setup and result

Retain the conditional same-target [rational quotient endpoint](general-rational-inertia-graph.md#setup-and-result): a projective crepant resolution \(q:X\to Y\) from a smooth strict Calabi–Yau threefold, a Gorenstein quotient target with trivial canonical bundle, all tangent-representation Euler indices zero, and rational compact exceptional-component covers. The established conclusion is a graph of rational transverse \(A_1\)-curves and \(V_4\)-enhancements, with

\[
\sum_i d_i=4r=3v,\qquad e(X)=2r.
\tag{WI1}
\]

No individual valence bound is assumed. The Chern-null geometry additionally carries a nonzero nef class \(\beta\) downstairs, no fully \(\beta\)-null prime, and \(c_2(X)q^*\beta=0\). Those assumptions do not by themselves establish the fundamental-group premise below.

**Fixed-weight theorem.** Let \(X\) be a smooth projective Calabi–Yau threefold and let

\[
L=P+N,\qquad N=N_\sigma(L)\ne0,
\qquad L^3=c_2(X)L=0,
\qquad L|_{\operatorname{Supp}N}\equiv0
\tag{WI2}
\]

be a rational divisorial Zariski decomposition. Suppose \(P\) admits a finite directed sequence of smooth projective extremal flops ending nef. Retain the exact negative part under strict transform and the usual fixed-part orthogonality at that endpoint. Then

\[
\boxed{B:=-\frac12c_2(X)N>0,\qquad N^3<B^3.}
\tag{WI3}
\]

In particular, the negative part in (WI2) cannot be supported on a single smooth rational conic bundle. The theorem uses the cubic-zero hypothesis and the specified smooth-flop history. It does not establish existence of such a history in an unresolved moving-part attainment problem.

**Exceptional-cohomology theorem.** For a semismall crepant resolution of a quotient target, and compact component covers \(\nu_i:C_i\to Y\), there is a derived coherent decomposition

\[
Rq_*T_X\simeq T_Y\oplus\bigoplus_i\nu_{i*}\omega_{C_i}[-1].
\tag{WI4}
\]

At the rational endpoint, every line bundle \(A\) numerically trivial on the singular curves therefore satisfies

\[
H^2(X,T_X\otimes q^*A)
\simeq H^2(Y,T_Y\otimes A)\oplus\mathbb C^r.
\tag{WI5}
\]

The source Euler index \(\chi(T_X)=r\) is fully absorbed by these persistent exceptional classes. Its nonvanishing alone cannot replace the vanished orbifold index in the selection argument.

**Fundamental-group criterion.** Let \(\mathcal C_i\) be the full inertia curve stack associated to the nonidentity generic \(C_2\)-element, and let \(\mathcal Y\) be the canonical orbifold. If every evaluation map

\[
\pi_1(\mathcal C_i)\longrightarrow\pi_1(\mathcal Y)
\tag{WI6}
\]

has finite kernel and the singular graph is nonempty, then every \(d_i=4\) and \(\widetilde q(Y)>0\). The missing finite-kernel statement is stronger than developability. Neither it nor developability is deduced from the Chern-null hypotheses here.

## The strict cubic/Chern condition

Use the unaggregated local curve terms in the smooth-flop formulas. Write \(m_a\in\mathbb Z_{>0}\) for their multiplicities, \(\gamma_a\) for the corresponding effective local class, and

\[
u_a=-P_a\gamma_a>0,\qquad
S=\sum_a m_au_a,\qquad Q=\sum_a m_au_a^3.
\tag{WI7}
\]

The notation \(P_a\) denotes the current transform at the relevant step; different positive multiples of one local curve class remain separate terms. The cubic and Chern formulas are [Wilson, Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008#page=3), with the local-class convention of [canonical compensation](general-canonical-compensation-selection.md#local-cost-with-several-curve-components).

The null-support assumption gives \(L^2N=LN^2=0\), hence \(P^3=-N^3\). If \(P_s\) is the final nef transform, telescoping gives

\[
c_2(X_s)P_s=2(B-S),\qquad
P_s^3=-N^3+Q.
\tag{WI8}
\]

Miyaoka positivity and nefness imply

\[
N^3\le Q\le S^3\le B^3.
\tag{WI9}
\]

The middle inequality follows by expanding the cube of the sum of all positive terms, repeating each \(u_a\) exactly \(m_a\) times. In particular \(B\ge0\). If \(B=0\), the history is empty and \(P\) is already nef. A curve in the fixed support has zero \(L\)-degree; any other curve has nonnegative degree against both \(P\) and \(N\). Thus \(L\) is nef, contrary to \(N_\sigma(L)\ne0\). This proves \(B>0\).

Suppose equality \(N^3=B^3\) holds. Equality throughout (WI9) forces

\[
S=B,\qquad Q=S^3,\qquad
c_2(X_s)P_s=P_s^3=0,
\tag{WI10}
\]

and exactly one local term of multiplicity one. Each actual exceptional component supplies a positive local curve invariant by [Nabijou–Wemyss, Theorem 1.2](https://arxiv.org/pdf/2109.13289#page=3). Thus the history consists of one exceptional curve, whose degree-one invariant is one. The Hilbert-scheme multiplicity description in [Toda, Definition 2.4](https://arxiv.org/pdf/1411.1505#page=7) makes its local Hilbert scheme have length one. Consequently \(H^0(N_{C/X})=0\); adjunction and splitting on \(\mathbb P^1\) give \(N_{C/X}=\mathcal O(-1)^{\oplus2}\). The single step is an ordinary Atiyah flop, with \(PC=-B\).

At the nef endpoint, exact fixed-part orthogonality gives

\[
P_s^2N_s=0.
\tag{WI11}
\]

This is the orthogonality input used in [canonical compensation](general-canonical-compensation-selection.md#why-several-fixed-planes-require-a-new-estimate); alternatively the [shared exceptional endpoint](general-shared-exceptional-selection.md#contracting-every-fixed-component) contracts the fixed components through a \(P_s\)-trivial birational program. For \(\nu(P_s)\le1\), (WI11) holds directly. Polarizing the single-flop cubic formula yields

\[
0=P_s^2N_s=N^3-B^2(NC),
\qquad NC=B,\qquad LC=0.
\tag{WI12}
\]

On the common blowup, the pullbacks of \(L\) and its transform \(L_s\) now coincide numerically. Restricting to the strict transforms of fixed primes shows \(L_s|_{\operatorname{Supp}N_s}\equiv0\). Since \(P_s\) is nef, the same curve argument as before shows \(L_s=P_s+N_s\) is nef. Equality of the common pullbacks then gives nefness of \(L\), contradicting its nonzero exact negative part. Equality in (WI9) is therefore impossible, proving (WI3).

## Consequence for an actual graph weight

For a smooth rational conic component \(E_i\) with \(d_i\) reducible fibers,

\[
E_i^3=8-d_i,\qquad c_2(X)E_i=2d_i-4.
\tag{WI13}
\]

If \(N=nE_i\), then \(B=n(2-d_i)\). For \(d_i\ge2\), positivity of \(B\) fails. For \(d_i=1\), \(N^3=7n^3>B^3=n^3\). For \(d_i=0\), \(N^3=8n^3=B^3\), the excluded equality case. Thus no single smooth rational conic component can be the whole negative part in (WI2). This does not exclude the surface itself or a configuration with several fixed components.

There is also a support restriction independent of the cubic-zero condition. Suppose \(L\) is numerically trivial on every exceptional prime and \(P=L-N\) is in the closed movable cone. If \(E_i\) is absent from \(N\) but meets a component of \(N\), then

\[
P|_{E_i}=-\sum_jn_j(E_j|_{E_i})
\tag{WI14}
\]

is nonzero anti-effective. Restriction of a closed movable class to a fixed prime is pseudoeffective: approximate by movable classes, choose effective representatives avoiding that prime, restrict, and pass to the limit. An ample class on a resolution of \(E_i\) has negative pairing with the right-hand side of (WI14), a contradiction. Hence the fixed support is a union of connected components of the divisor-incidence graph.

For explicit weight calculations, assume the smooth SNC local Hilbert-resolution model of the [logarithmic defect computation](general-rational-inertia-graph.md#the-logarithmic-defect-of-a-rational-component). At an enhancement with three distinct incident primes and weights \(a_p,b_p,c_p\), the pairwise double curves have canonical degree \(-1\) on each incident surface and the triple intersection is one. Expansion gives

\[
\boxed{
N^3=8\sum_i n_i^3-
\sum_p\left[(a_p+b_p+c_p)^3-12a_pb_pc_p\right],
}
\tag{WI15}
\]

and

\[
\boxed{
B=2\sum_i n_i-\sum_p(a_p+b_p+c_p)
=\sum_i n_i(2-d_i).
}
\tag{WI16}
\]

Zero weights are allowed in these formulas. For actual nonzero negative parts in the cubic-zero setup, (WI15) must be strictly less than the cube of the positive quantity (WI16). This supplies a constraint on the actual coefficients, beyond the unweighted average valence. It does not prove the required sign for \(\sum_i n_i(4-d_i)\) in general.

## The exceptional cohomology behind the Euler index

This section only assumes a projective semismall crepant resolution of a Gorenstein quotient threefold with trivial canonical bundle. Let \(\nu_i:C_i\to Y\) be the compact exceptional-component covers, including any ramification and normalization maps.

The semismall decomposition in polarizable Hodge modules is

\[
q_*\mathbb Q_X^H[3]
\simeq \operatorname{IC}_Y^H
\oplus\bigoplus_i\nu_{i*}\mathbb Q_{C_i}^H[1](-1).
\tag{WI17}
\]

There is no point-supported summand: point strata would require two-dimensional fibers. Over a singular curve the relevant variation is the permutation representation of the exceptional components, and its middle extension is supplied by these finite compact covers. A quotient variety is a rational homology manifold, so \(\operatorname{IC}_Y^H=\mathbb Q_Y^H[3]\).

For clarity, the coherent consequence uses more than a decomposition of global Hodge numbers. The strict projective direct-image theorem and compatibility with graded de Rham complexes are [Saito, Theorem 5.3.1, Remark 5.3.12, and §2.3.7](https://ems.press/content/serial-article-files/42460#page=129). Locally on a finite quotient chart, the invariant summand of the finite pushforward of the smooth constant Hodge module is \(\operatorname{IC}_Y^H\). Applying the same graded direct-image compatibility and averaging identifies its graded de Rham piece with \(\Omega_Y^{[p]}[3-p]\). This also shows why ordinary reflexive forms, rather than an unspecified singular de Rham complex, occur here.

Take the degree-two Hodge graded piece of (WI17), with its shift. The Tate twist changes the curve piece to its one-form sheaf, and one obtains

\[
Rq_*\Omega_X^2
\simeq\Omega_Y^{[2]}\oplus
\bigoplus_i\nu_{i*}\omega_{C_i}[-1].
\tag{WI18}
\]

The volume form identifies this with (WI4). Likewise,

\[
Rq_*\Omega_X^1
\simeq\Omega_Y^{[1]}\oplus
\bigoplus_i\nu_{i*}\mathcal O_{C_i}[-1].
\tag{WI19}
\]

These are derived splittings; no canonical choice of all splitting maps is needed. For any line bundle \(A\) on \(Y\), projection formula gives

\[
H^k(X,T_X\otimes q^*A)
\simeq H^k(Y,T_Y\otimes A)
\oplus\bigoplus_iH^{k-1}(C_i,\omega_{C_i}\otimes\nu_i^*A).
\tag{WI20}
\]

At the rational endpoint, if \(A\) has degree zero on every singular curve, then \(\nu_i^*A\simeq\mathcal O_{\mathbb P^1}\). Thus the exceptional summand is zero for \(k=1\), is \(\mathbb C^r\) for \(k=2\), and is zero in the other degrees. In particular,

\[
\chi(X,T_X\otimes q^*A)
=\chi(Y,T_Y\otimes A)+r.
\tag{WI21}
\]

For the cotangent sheaf the correction instead occurs in \(H^1\), with Euler correction \(-r\). Line bundles in the rational envelope annihilate the singular curves because those are actual \(\beta\)-null curves. These corrections therefore persist along all integral approximation sequences used for rational selection. Even when the downstairs argument kills higher cohomology, the source tangent bundle retains the summand (WI5). The smooth source Euler characteristic supplies no new unbalanced index in this situation.

## A finite-kernel criterion for the inertia curve

At the rational \(A_1/V_4\) endpoint, the full inertia component \(\mathcal C_i\) has a generic central \(\mu_2\)-stabilizer. Its rigidification is the orbicurve

\[
B_i=\mathbb P^1(\underbrace{2,\ldots,2}_{d_i}),
\qquad \mathcal C_i\longrightarrow B_i\text{ a }\mu_2\text{-gerbe}.
\tag{WI22}
\]

The finite-kernel condition concerns the evaluation of \(\mathcal C_i\), which maps to \(\mathcal Y\). No map from its rigidification to \(\mathcal Y\) is presumed. The homotopy sequence of the fiber \(B\mu_2\) gives

\[
\mu_2\longrightarrow\pi_1(\mathcal C_i)
\longrightarrow\pi_1(B_i)\longrightarrow1.
\tag{WI23}
\]

The first arrow need not inject.

The compact Calabi–Yau orbifold has virtually abelian fundamental group by [Campana, Corollary 6.2](https://arxiv.org/pdf/math/0402243#page=6). If (WI6) has finite kernel, \(\pi_1(\mathcal C_i)\) is itself virtually abelian: it is a finite extension of a virtually abelian image. Its quotient \(\pi_1(B_i)\) must be virtually abelian as well. For \(d_i\ge5\), the orbicurve has negative orbifold Euler characteristic and its group has a finite-index surface subgroup of genus at least two. This is impossible. Hence \(d_i\le4\) for every \(i\), and the established average (WI1) forces every \(d_i=4\).

The orbicurve \(\mathbb P^1(2,2,2,2)\) has virtually \(\mathbb Z^2\) fundamental group. Equations (WI6) and (WI23) then give an infinite subgroup of \(\pi_1(\mathcal Y)\). [Campana, Corollary 6.3(2)](https://arxiv.org/pdf/math/0402243#page=6) supplies a finite orbifold product cover with a positive-dimensional complex torus factor. Its coarse map is quasi-étale by the local subgroup model in his Definition 5.1. Thus \(\widetilde q(Y)>0\), proving the criterion. The empty graph has no such implication.

The [compact Schoen/V4 example](general-tangent-tensor-rigidity.md#compact-rational-inertia-counterexample) makes the finite-kernel gap concrete: it is developable, has twelve rational inertia curves with four markings each, has all tangent-representation Euler indices zero, and has finite orbifold fundamental group \(V_4\) and \(\widetilde q=0\). Its inertia-curve evaluation maps therefore have infinite kernels. The same construction has [strictly positive ordinary Chern degree](general-tangent-tensor-rigidity.md#ordinary-chern-pairing) on every nonzero nef class downstairs, so it is not an example of the Chern-null residual.

## A low-valence local boundary

Developability alone is weaker than the finite-kernel criterion. It excludes \(d=1\): for the one-marked orbicurve \(B=\mathbb P^1(2)\), \(\pi_1(B)=1\), so (WI23) gives \(|\pi_1(\mathcal C)|\le2\). The full local \(V_4\) at its marking evaluates to the ambient local \(V_4\). Its map to \(\pi_1(\mathcal Y)\) therefore factors through a group of order at most two and cannot inject. This contradicts the local-inertia criterion for developability in [Campana, Definition 5.3 and the following paragraph](https://arxiv.org/pdf/math/0402243#page=5). No trivialization of the gerbe is used in this argument. Developability does not exclude \(d=0\).

Without developability, even a rigid compact low-valence curve has a local Calabi–Yau model. Put

\[
B=\sqrt[2]{(\mathbb P^1,p)},\qquad
M=\mathcal O_B(p/2),\qquad
\mathcal C=B\times B\mu_2,
\tag{WI24}
\]

and let

\[
\mathcal W=\operatorname{Tot}_{\mathcal C}
\bigl((M^{-1}\oplus M^{-2})\otimes\mathrm{sign}\bigr).
\tag{WI25}
\]

Since \(K_B=M^{-3}\) equals the determinant of the rank-two bundle, \(K_{\mathcal W}\) is trivial. At the marked point the two involutions act by

\[
(1,-1,-1),\qquad(-1,-1,1),
\tag{WI26}
\]

giving exactly \(V_4\subset\mathrm{SL}_3\). The compact coarse zero curve has generic transverse \(A_1\) and one enhancement. The other two local singular branches are noncompact.

The total space retracts to \(\mathcal C\), whose fundamental group is \(\mu_2\); the marked involution dies globally. A double cover of coarse \(\mathbb P^1\), branched at \(p\) and one other point, lifts to \(B\). Trivializing the generic gerbe gives a finite branched cover of the coarse total space by \(\operatorname{Tot}(\mathcal O(-1)\oplus\mathcal O(-2))\). Any compact curve in this cover projects finitely to \(\mathbb P^1\), and its two negative-degree normal sections vanish. Consequently the zero curve is the only compact curve in the coarse total space. Local rigidity and determinant-one quotient data therefore do not force a lower-valence bound. This is a noncompact boundary example, without the global nef Chern-null package.

## Remaining implication

The weight theorem supplies a new necessary inequality and removes single smooth rational conic negative parts in the cubic-zero setup. It leaves multiple fixed components and histories outside its hypotheses. The exceptional-cohomology theorem explains exactly why positive source Euler number supplies no automatic selector. The topology theorem isolates a sufficient finite-kernel input, but the Chern-null assumptions have not proved it. A successful global argument must constrain the actual weights or the inertia evaluation maps; none of the three results alone establishes unrestricted deformation finiteness.

Continuation (2026-10-27): the [invariant-selection theorem](general-initial-log-defect-selection.md) removes the weighted-sign obstruction on this conic-resolution sector. Use Ψ_E=c₂(X)+E²/2−Z_E, whose cost is nonnegative across every smooth flop and strictly positive whenever a contracted curve leaves the support. The [normalization calculation](general-conic-resolution-boundary.md) gives a nonnegative initial pairing for any selected exceptional support, including self-incidences; rational bases give the stronger bound c₂L≥4Σnᵢ/5. Rational effective movable target classes annihilating the singular curves therefore satisfy Chern nonnegativity and equality-to-nef, without the earlier cubic-zero or individual-valence restriction.
