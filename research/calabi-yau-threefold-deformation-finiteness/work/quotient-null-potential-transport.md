# A closed energy current and transport of potential laws

Date: 2026-10-14. Status: new derived identities in the accepted residual setting. The Dirichlet energy of a bounded null-potential difference is itself a positive closed second-Chern current. For two positive representatives of the same interior class, its mass is exactly a one-dimensional Wasserstein distance between their potential laws. The resulting law map is injective, with quantitative stability. This is uniqueness within a fixed class; cross-class canonical-square independence and Green coverage remain open.

## Setting

Work in the residual projective Calabi–Yau threefold of [canonical current](quotient-null-canonical.md). Let \(W=\ker(c_2(X)\cdot-)\), let \(D\in\mathscr K_b^\circ=\operatorname{int}_W\mathscr K_b\) be an interior bounded-positive null class, and write

\[
D^2=q(D)c_2(X),\qquad
q(D)>0,\qquad
a=D^2H,
\tag{1}
\]

where \(h\in H\) is a Kähler form. Products and gradient energies below use bounded-potential Bedford–Taylor calculus. In particular, the integration-by-parts and chain-rule identities are those already used in [interior rigidity](quotient-null-interior-rigidity.md#a-compact-dirichlet-principle) and [fixed-metric coercivity](quotient-null-hessian-coercivity.md#the-energy-estimate).

The accepted positive curve-current face has the following consequence. If \(S\) is positive and closed with class on the positive \(c_2(X)\) ray, then every bounded null-potential difference \(v\) satisfies

\[
d\bigl(F(v)S\bigr)=0
\tag{2}
\]

for every bounded Borel function \(F\). Every such weighted current has class on the Chern line, and on its positive ray when \(F\ge0\). Positive bounded null products, including mixed products, belong to this face. Class absorption permits all differences from the universal [potential space](quotient-null-potential-algebra.md#class-absorption-on-the-open-cone) \(\mathcal V\) to be used in (2).

## The energy is a closed current

Let \(A\in W\) admit bounded positive currents \(P_A,Q_A\), and write

\[
Q_A-P_A=dd^cv,\qquad v\in L^\infty(X,\mathbf R).
\]

Let \(T\) be any bounded positive null current. Its class need not equal \(A\).

**Theorem.** The energy current

\[
\boxed{\mathcal E(v;T)=dv\wedge d^cv\wedge T}
\tag{3}
\]

is a positive closed curve current, and

\[
[\mathcal E(v;T)]\in\mathbf R_{\ge0}c_2(X).
\tag{4}
\]

**Proof.** The bounded-potential chain rule gives the identity of currents

\[
\mathcal E(v;T)
=\frac12dd^c(v^2T)-v(Q_A\wedge T-P_A\wedge T).
\tag{5}
\]

The left side is the well-defined positive gradient-energy current. The first term on the right is closed and exact. Both mixed products in the second term are positive closed curve currents on the Chern ray; (2) makes their products with \(v\) closed. Thus (5) proves closedness without differentiating a discontinuous potential outside the bounded-potential calculus.

The classes of the two weighted mixed products lie in \(\mathbf R c_2(X)\), so (5) places the class of the energy on the same line. Its coefficient is nonnegative because the current is positive and \(c_2(X)H>0\). This proves (4). \(\square\)

In particular, this energy is more than a nonnegative scalar depending on a background metric. It is an actual global current in the Chern face. Its mass against any Kähler form is determined by its class. The same compact truncation argument also makes \(F(w)\mathcal E(v;T)\) closed for every bounded null-potential difference \(w\) and bounded Borel \(F\).

## A Green carrier for the energy

There is an actual carrier statement when the factor \(T\) is a Green current. Let \(U\) be one of the actual orbit Green currents, and let \(P,Q\in D\) be bounded and positive, with \(Q-P=dd^cv\). Set

\[
M=\max\{1,\|v\|_\infty\},\qquad
\varepsilon=\frac1{4M},\qquad
\chi(s)=\frac s2+\frac{\varepsilon s^2}{2}.
\]

On the range of \(v\), one has \(1/4\le\chi'\le3/4\) and \(\chi''=\varepsilon\). The bounded-potential chain rule gives the positive current

\[
S=P+dd^c\chi(v)
=(1-\chi'(v))P+\chi'(v)Q
+\varepsilon\,dv\wedge d^cv\ge0.
\]

Its class is \(D\), and its potentials are bounded. Positivity can also be seen directly: if \(P=dd^cp\) and \(Q=dd^cq\), then \(p+\chi(q-p)\) is a convex function of \((p,q)\), nondecreasing in each variable on the relevant range, so it is plurisubharmonic. Wedging the chain-rule identity with \(U\) gives

\[
\boxed{
0\le\mathcal E(v;U)\le4M\,U\wedge S.
}
\tag{6}
\]

The [mixed-carrier theorem](quotient-null-mixed-carrier.md) therefore puts a supported \(U\)-hypersurface through almost every point of the energy current. The [mixed-lamination theorem](quotient-null-mixed-lamination.md) makes its dominating current \(U\wedge S\) laminar. Domination also makes the almost-everywhere tangent direction of the energy agree with that of this compatible curve family: in the positive tangent-matrix description, a positive matrix dominated by a rank-one matrix is a nonnegative multiple of it.

Thus this particular Chern current does have Green coverage. This conclusion uses the explicit domination (6); no hereditary assertion for arbitrary subcurrents of a woven current is involved. For a prescribed countable family of differences \(v\), the corresponding dominating mixed currents can be chosen in the common compatible family supplied by the mixed-lamination theorem. The statement does not compare the canonical square with any of these energy currents.

## The displacement law

Now take bounded positive currents \(P,Q\in D\), and write

\[
Q-P=dd^cv,\qquad
\sigma_P=\frac{P^2\wedge h}{a},\qquad
\sigma_Q=\frac{Q^2\wedge h}{a}.
\tag{7}
\]

Both trace measures are probabilities. Define their scalar displacement laws and the energy law by

\[
\nu_P=v_*\sigma_P,\qquad
\nu_Q=v_*\sigma_Q,
\tag{8}
\]

\[
\kappa_v=\frac1a v_*\bigl(\mathcal E(v;P+Q)\wedge h\bigr).
\tag{9}
\]

All three measures have compact support in a bounded interval containing the range of \(v\). Constants added to \(v\) merely translate them.

**Theorem.** For every smooth real function \(F\) near that interval,

\[
\boxed{
\int_{\mathbf R}F\,d(\nu_Q-\nu_P)
=-\int_{\mathbf R}F'\,d\kappa_v.
}
\tag{10}
\]

Consequently, putting

\[
k_v(s)=\nu_Q(({-\infty},s])-\nu_P(({-\infty},s]),
\tag{11}
\]

one has

\[
\boxed{\kappa_v=k_v(s)\,ds,\qquad k_v(s)\ge0.}
\tag{12}
\]

Thus \(\nu_Q\) is below \(\nu_P\) in first-order stochastic order. If \(W_1\) is the usual transport distance on \(\mathbf R\) with cost \(|s-t|\), then

\[
\boxed{
\begin{aligned}
aW_1(\nu_P,\nu_Q)
&=\int_X\mathcal E(v;P+Q)\wedge h\\
&=\int_Xv(P^2-Q^2)\wedge h,
\end{aligned}
}
\tag{13}
\]

and the energy current itself satisfies

\[
\boxed{
[\mathcal E(v;P+Q)]
=q(D)W_1(\nu_P,\nu_Q)c_2(X).
}
\tag{14}
\]

**Proof.** Since \(Q^2-P^2=dd^cv\wedge(P+Q)\), bounded-potential integration by parts and the chain rule give

\[
\begin{aligned}
\int_XF(v)(Q^2-P^2)\wedge h
&=-\int_Xd(F(v))\wedge d^cv\wedge(P+Q)\wedge h\\
&=-\int_XF'(v)\mathcal E(v;P+Q)\wedge h.
\end{aligned}
\tag{15}
\]

This is (10). In one-dimensional distribution notation, it says

\[
D\kappa_v=\nu_Q-\nu_P.
\]

The distributional derivative of the locally integrable cumulative difference \(k_v\) in (11) is the same signed measure. Therefore \(\kappa_v-k_v(s)ds\) has zero derivative, so it is a constant multiple of Lebesgue measure. Both terms have compact support, because the two probability measures have equal total mass. That constant is zero. Positivity of \(\kappa_v\) yields \(k_v\ge0\) almost everywhere; right continuity of the cumulative functions gives it at every \(s\). This proves (12).

The inequality between cumulative distributions implies that their quantile functions satisfy \(q_Q(r)\le q_P(r)\) for almost every \(r\in(0,1)\). Their quantile coupling therefore has transport cost equal to the difference of their means. Every coupling has cost at least that difference by \(|s-t|\ge s-t\). Hence

\[
W_1(\nu_P,\nu_Q)
=\int s\,d\nu_P(s)-\int s\,d\nu_Q(s)
=\kappa_v(\mathbf R),
\]

where the final equality also follows by taking \(F(s)=s\) in (10). This proves (13). Equation (14) follows from the closed-current theorem and the mass normalization \(a=q(D)c_2(X)H\). \(\square\)

The energy gives zero mass to every individual displacement level:

\[
\mathbf1_{\{v=s\}}\mathcal E(v;P+Q)=0
\qquad(s\in\mathbf R).
\tag{16}
\]

Indeed (12) makes its trace pushforward atomless, and positivity turns zero trace mass into the asserted zero current. When the energy is nonzero, the conditional-current construction applied to it therefore provides an atomless family of Chern currents on displacement levels. No continuity of \(v\) is required for (10)–(16).

## A potential law determines the current in a fixed class

Let \(\mathcal S=\sigma(\mathcal V)\) be the intrinsic potential sigma-algebra. For a bounded positive \(P\in D\), define

\[
\Lambda_D(P)=\sigma_P|_{\mathcal S}.
\tag{17}
\]

This probability law is independent of the Kähler form \(h\). To see this, the closed-weight argument (2), iterated over finite coordinate cylinders and then extended by a monotone-class argument, makes \(\mathbf1_B P^2\) closed for every \(B\in\mathcal S\). Its class is \(b_Bc_2(X)\). Consequently

\[
\sigma_P(B)
=\frac{b_Bc_2(X)H}{q(D)c_2(X)H}
=\frac{b_B}{q(D)},
\tag{18}
\]

which does not depend on \(h\).

**Corollary.** The map \(P\mapsto\Lambda_D(P)\) is injective on bounded positive representatives of the fixed class \(D\).

**Proof.** For \(P,Q\in D\), their displacement \(v\) belongs to \(\mathcal V\). If their laws (17) agree, then \(\nu_P=\nu_Q\). Equations (13) and (5) of [fixed-metric coercivity](quotient-null-hessian-coercivity.md#result) give

\[
\int_Xdv\wedge d^cv\wedge\sigma=0
\]

for the strictly positive smooth complementary form \(\sigma\) constructed there. Thus \(v\) is constant and \(P=Q\). The potential bound needed by coercivity is finite for this fixed pair. \(\square\)

In fact, the full law is more information than is needed for a given pair: equality of the means of their own displacement already makes the nonnegative quantity in (13) zero.

There is a quantitative version. Suppose the normalized potentials of \(P,Q\) range over a set of uniformly bounded oscillation. Put

\[
\delta(P,Q)
=\sup_{B\in\mathcal S}
|\Lambda_D(P)(B)-\Lambda_D(Q)(B)|.
\tag{19}
\]

After centering \(v\) by its mean against a fixed smooth volume, (13), the layer-cake estimate for a bounded function, and fixed-metric coercivity give

\[
I_h(P,Q)
\le a\operatorname{osc}(v)\delta(P,Q),
\tag{20}
\]

\[
\boxed{
\|v\|_{W^{1,2}}^2
\le C\bigl(\delta(P,Q)+\sqrt{\delta(P,Q)}\bigr).
}
\tag{21}
\]

The constant depends on the fixed class, background, and potential bound. Thus convergence of these intrinsic laws in total variation, with that bound, forces strong ambient \(W^{1,2}\) convergence of the potentials. The statement is stronger than uniqueness of an already specified disintegration: the law of the square alone recovers the bounded positive current within its class.

## Canonical certification and its scope

Let \(P=\mathsf P_D\) be canonical and \(Q\in D\) be any bounded positive candidate. The [actual defect-annihilation law](quotient-null-potential-algebra.md#joint-laws-rather-than-only-first-moments) says

\[
\Lambda_D(\mathsf P_D)=\mu|_{\mathcal S},\qquad
\nu_P=v_*\mu.
\tag{22}
\]

The preceding theorem therefore yields the exact identity

\[
\boxed{
aW_1\!\left(v_*\mu,
v_*\frac{Q^2\wedge h}{a}\right)
=I_h(\mathsf P_D,Q).
}
\tag{23}
\]

It follows that the following conditions are equivalent:

* \(Q=\mathsf P_D\).
* \(\Lambda_D(Q)=\mu|_{\mathcal S}\).
* The two scalar laws in (23) agree.
* Their means agree.

The last two tests use the displacement from the canonical current itself; they are a mathematical uniqueness criterion, not a procedure that reconstructs an unknown canonical potential without further input. For a positive Green sum in class \(D\), the criterion reduces canonical identification to its intrinsic potential law. No equality of that law with \(\mu\) is asserted here.

If \(P,Q\) both have continuous potentials, their displacement descends to the compact [continuous potential quotient](quotient-null-potential-quotient.md#the-compact-quotient). Equality of their square pushforwards to that quotient is then enough for the same injectivity conclusion. When the canonical potential is merely bounded, its displacement need not descend to the continuous quotient; the theorem uses \(\mathcal S\), and does not bridge that regularity distinction.

Finally, \(\mathsf P_D\) and \(\mathsf P_E\) for different classes have the same canonical law in (22), while the injectivity theorem holds in one fixed class. It therefore does not identify their normalized squares or their conditional currents within one potential fiber. Nor does (21), which controls potentials and distributional square convergence, transfer full mass to a Green carrier. The separate [coverage obstruction](quotient-null-canonical-coverage-obstruction.md) shows why actual canonicity and local lamination alone cannot justify such a transfer.
