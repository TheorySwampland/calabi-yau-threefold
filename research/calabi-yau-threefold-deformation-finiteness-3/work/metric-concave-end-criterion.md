# A weaker positivity target for analytic completion

Date: 2026-11-01. Status: two sufficient completion criteria and an explicit boundary example, awaiting independent review. Neither criterion has been produced from general singular-link GH data.

## Result

The [smooth-link realization note](metric-smooth-link-realization.md) uses a cofinal strictly plurisubharmonic function on an actual punctured metric neighborhood. There are two useful ways to weaken the data that must be constructed.

* A proper radius whose cofinal level sets are strictly pseudoconvex suffices. Positivity in the complex normal direction and a uniform Levi lower bound are unnecessary: a scalar convex reparametrization supplies the missing positivity.
* A compatible normal 1-convex completion suffices if its Remmert reduction preserves the entire original puncture. Compact exceptional sets may be introduced in the added filling, but compact exceptional curves already inside the puncture cannot be silently contracted.

The first criterion isolates a pointwise tangential Levi estimate. The second isolates a relative analytic filling problem. They do not assert either estimate or filling from Ricci-flatness and noncollapse alone.

## Convex reparametrization

Let \(M\) be a connected smooth complex threefold and let

\[
\rho:M\longrightarrow(0,B)
\tag{1}
\]

be a proper smooth map, with \(d\rho\ne0\). Suppose the Levi form \(\mathcal L_\rho\) is positive definite on

\[
H_x=\ker\partial\rho_x\subset T_x^{1,0}M
\tag{2}
\]

at every point. Thus every level has its strict pseudoconvex orientation toward increasing \(\rho\). The smallest tangential eigenvalue may tend to zero arbitrarily fast at the inner end.

**Proposition 1.** There is a smooth strictly increasing convex function \(F:(0,B)\to(0,B')\), for some \(B'\le\infty\), with \(F(t)\to0\) as \(t\to0\), such that \(F\circ\rho\) is strictly psh and proper to \((0,B')\).

**Proof.** Fix a smooth Hermitian metric and choose a smooth complex normal \(N\) with \(\partial\rho(N)=1\). Relative to \(T^{1,0}M=H\oplus\mathbf C N\), write

\[
\mathcal L_\rho=
\begin{pmatrix}A&B_1\\B_1^*&c\end{pmatrix},
\qquad A>0.
\tag{3}
\]

Here \(B_1\) is the mixed block, not the endpoint in (1). The Levi form of a composition is

\[
\mathcal L_{F\circ\rho}
=F'(\rho)\mathcal L_\rho
+F''(\rho)\,\partial\rho\otimes\overline{\partial\rho}.
\tag{4}
\]

The Schur complement shows that (4) is positive definite whenever

\[
\frac{F''(t)}{F'(t)}>
\sup_{\rho=t}\bigl(B_1^*A^{-1}B_1-c\bigr).
\tag{5}
\]

Each level is compact. Properness makes the right side locally bounded on \((0,B)\), so choose a smooth positive majorant \(a(t)\). Fix \(t_*\in(0,B)\), and set

\[
F'(t)=\exp\left(\int_{t_*}^t a(s)\,ds\right),
\qquad
F(t)=\int_0^t F'(s)\,ds.
\tag{6}
\]

Since \(a>0\), one has \(0<F'(t)\le1\) for \(t\le t_*\). Thus the improper integral at zero is finite, \(F(t)\to0\), and \(F''/F'=a\) gives (5). At the upper endpoint define \(B'=\lim_{t\to B}F(t)\), allowing infinity. Strict monotonicity and the endpoint limits make \(F\) a homeomorphism of the two intervals, so properness is preserved. ∎

Now suppose \(M\) is the whole punctured neighborhood of an isolated metric point \(p\), and \(\rho\to0\) is equivalent to \(d(p,\cdot)\to0\). Suppose also that bounded holomorphic functions extend continuously across \(p\). Proposition 1 supplies exactly the exhaustion needed by the [Andreotti–Siu completion criterion](metric-smooth-link-realization.md#an-independent-completion-mechanism). Hence \(M\cup\{p\}\) has an actual normal analytic realization.

This is weaker than a positive full real Hessian. The radial Levi eigenvalue may be negative, and the mixed block may be large. What cannot be omitted is positivity on the complex tangent space (2), together with a proper cofinal foliation.

## Relative 1-convex completion

Here is a second sufficient package, stated with the required topology explicit. Let \(M\) be an actual punctured complex neighborhood of one metric point, with a cofinal radius \(\rho\). Suppose there is a connected normal 1-convex space \(W\) containing \(M\) openly, with compact complement \(K\), and that the sets

\[
K\cup\{\rho<d\}
\tag{7}
\]

form a neighborhood basis of \(K\) as \(d\downarrow0\), with compact closures for small \(d\). Thus \(W\) fills the inner end with its actual cofinal topology. Suppose its proper Remmert reduction

\[
r:W\longrightarrow Y
\tag{8}
\]

has normal Stein target and is an isomorphism over the entire puncture, in the precise sense

\[
r^{-1}(r(M))=M,
\qquad r|_M:M\xrightarrow{\sim}r(M).
\tag{9}
\]

The standard reduction input is [Andreotti–Siu, Proposition 1.1 and its normality clause, printed p. 233](https://www.numdam.org/article/ASNSP_1970_3_24_2_231_0.pdf#page=4); their “0-convex” convention is the modern 1-convex convention. Condition (9) is additional relative information, not a consequence of 1-convexity alone.

**Proposition 2.** Under this package, if bounded holomorphic functions on smaller metric punctures have a unique continuous value at the missing point, then \(Y\setminus r(M)\) is one point and \(Y\) supplies the actual local analytic realization.

**Proof.** Put \(A=r(K)\). Properness and (9) imply \(Y\setminus r(M)=A\); images of the compact inner cores are compact. Properness also transfers (7) to a neighborhood basis of \(A\).

For every \(f\in\mathcal O(Y)\), its restriction to a smaller puncture is bounded by compactness of that core, hence has one limiting value \(\ell_f\) at the metric point. Cofinality gives \(f=\ell_f\) on \(\partial A\). The maximum principle on compact \(A\) gives equality throughout \(A\): a positive maximum of \(|f-\ell_f|\) in its interior would force global constancy on connected normal \(Y\). Stein functions separate points, so \(A\) is a singleton. It is nonempty by compactness of the completed inner core and noncompactness of the original inner end. The transferred neighborhood basis identifies the analytic and metric one-point topologies. ∎

This criterion permits an exceptional curve or divisor wholly inside the added \(K\). If a compact exceptional curve lies in \(M\), contracting it violates (9), so it changes the given puncture. A finite collection of compact curves in \(M\) can be removed from consideration by shrinking toward the inner end; each has a positive minimum radius. Curves occurring in every cofinal inner neighborhood present a different problem and are not covered by that observation.

## Boundary of the weaker hypotheses

Two positive Levi eigenvalues in complex dimension three do not suffice. Let \(E\) be a flat elliptic curve and take

\[
M=E\times(B^2\setminus\{0\}),
\qquad \rho(e,z)=|z|^2.
\tag{10}
\]

The product metric is Ricci-flat and locally noncollapsed. The map \(\rho:M\to(0,1)\) is proper, and its Levi form is semipositive of constant rank two. Nevertheless every holomorphic function on \(M\) is constant on each compact \(E\)-fiber. Thus \(M\) cannot be an open subset of a Stein completion: restrictions of Stein functions would have to separate points of those fibers. Its natural completion \(E\times B^2\) has a proper reduction to \(B^2\), but that reduction contracts fibers already in \(M\) and fails (9).

In (10), the Levi-null direction \(TE\) lies in \(\ker\partial\rho\), so Proposition 1 does not apply. The metric completion adds \(E\), not one point; this is a counterexample to a general semipositive/rank-two replacement for the filling theorem, not a counterexample to the project's one-point GH realization problem.

There is another distinction when the metric singular set contains a curve through \(p\). On the regular locus, a radius comparable to \(d(p,\cdot)\) is not proper to an interval: regular points may approach another missing singular point at a fixed positive radius. An analytic filling of the generic curve points, or an appropriate normal end containing them, is needed before either criterion can be applied. Deleting the curve does not produce the required proper smooth end.

For an isolated metric point with singular tangent links, properness can hold, but the current Ricci-limit estimates do not supply (2). The smooth-link argument upgraded convergence on an entire annulus to a pointwise Hessian estimate. With singular directions only regular subsets have that smooth control. Integral Hessian convergence does not imply the sign in (2). Heat-flow preservation of plurisubharmonicity from the literature also uses additional curvature hypotheses: for example, [Ni–Tam, *Plurisubharmonic functions and the structure of complete Kähler manifolds with nonnegative curvature*, Theorem 3.1 and Lemma 4.1](https://www.emis.de/journals/NYJM/JDGonline/p/2003/64-3-3.pdf), assumes nonnegative holomorphic bisectional curvature. Ricci-flatness alone is not that hypothesis.

The remaining geometric target is therefore precise: construct a cofinal strictly pseudoconvex foliation of the actual isolated puncture, or construct a compatible relative completion satisfying (9). No such general construction is claimed here.
