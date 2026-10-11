# Current research result

Date: 2026-10-12. Status: the unrestricted proposition is **unresolved**. The exploration has produced reductions and construction obstructions, not a proof of the proposition or its negation. The arguments are research deductions from the cited sources and have not received a separate independent review.

## Proposition

The target is whether there is a single integer $B\ge0$ such that

\[
h^{1,1}(X)+h^{2,1}(X)\le B
\]

for every smooth connected complex projective threefold $X$ with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No degree, polarization, fibration, or fundamental-group bound is an input.

The current literature input remains consistent with the supplied open status. [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2/8.3](https://arxiv.org/html/2507.00973v1) bounds the fibered class. [Filipazzi–Xu, §1.1.1](https://arxiv.org/html/2607.27048v1) explicitly identifies dimension-three middle-Betti boundedness as open. Neither statement settles the global quantifier above.

## Geometric reduction

Write $s=h^{1,1}+h^{2,1}$ and $\rho=h^{1,1}$.

The full question is equivalent to the question for **simply connected** threefolds in the same class. Finite étale pullback injects every Hodge group, independently of the covering degree. A finite universal cover is again in the target class. If the fundamental group is infinite, the Beauville–Bogomolov product cover gives $s\le42$ directly; the classification of type K and type A quotients sharpens this to $s\le22$.

Let $\mathcal F^*$ be the class generated from fibered target threefolds by connected smooth deformations and smooth Calabi–Yau birational equivalences. Both operations preserve the relevant Hodge numbers. Thus one constant $B_{\mathrm{fib}}$ bounds $s$ on all of $\mathcal F^*$.

Any failure of the target can consequently be witnessed by a sequence of simply connected threefolds outside $\mathcal F^*$, with $s\to\infty$. This residual class is nonempty: Picard-rank-one threefolds cannot admit a fibration on any of these deformation or birational models. A smooth quintic is an example, not a counterexample sequence.

The full proof and source scope are in [the geometric reduction](../work/geometric-reduction.md).

## Nef divisor consequence

The second batch derives a sharper result from the generic-deformation description of exceptional surfaces and the Liu–Svaldi semiampleness criterion. If $X$ is simply connected and $D$ is a rational nef divisor with numerical dimension two, then

\[
\boxed{D\text{ is semiample}\quad\text{or}\quad
2\le h^{2,1}(X)\le h^{1,1}(X).}
\]

In particular, negative Euler characteristic forces such a divisor to define a fibration. At Picard rank at most $R$, this entire nef-divisor subclass satisfies

\[
s(X)\le\max\{B_{\mathrm{fib}},2R\}.
\]

The argument preserves the nef divisor on a very general deformation and removes exceptional surfaces of resolution irregularity greater than one. It uses neither an arbitrary-contraction monotonicity assertion nor an uncorrected older claim that all orthogonal surfaces are rational. The detailed proof also distinguishes ordinary from reflexive differentials along a singular curve, a relevant issue in the older argument.

This is a derived result recorded for subsequent independent review, not a claimed new theorem of the cited authors. Its substantial limitation is the existence of $D$: Picard-rank-one threefolds have no such class. See [the full argument and exact literature dependencies](../work/exceptional-surface.md).

The numerical-dimension-one case has now been narrowed as well. A nonsemiample rational nef divisor with $\nu(D)=1$ must have **nef dimension** $n(D)=3$. Its orthogonal prime surfaces number at most $\rho-2$, and their resolution irregularities are at most one on suitable general moduli. Nevertheless, the residual formula is

\[
\frac{e(X)}2
=h^1\bigl(\Omega_X^1(mD)\bigr)-h^2\bigl(\Omega_X^1(mD)\bigr)
\qquad(|m|\gg0).
\]

Negative Euler characteristic can therefore remain in the higher cohomology; the numerical-dimension-two Euler formula cannot be reused. Equivalently, semiampleness would follow from a positive current in $c_1(D)$ with one positive Lelong number, while nonsemiampleness forces all these numbers to vanish. See [the derived restrictions and exact missing implication](../work/nef-dimension-one.md).

The natural cotangent-positivity shortcut is unavailable: for every twist by $D$, a mixed Segre intersection shows that $\Omega_X^1(mD)$ is not nef. Restriction to an ample surface instead gives an exact criterion involving a surface cohomology group and a conormal connecting map; genericity alone establishes neither required condition. See [the calculation and surface criterion](../work/cotangent-obstruction.md).

## A direct numerical estimate

For any very ample $H$ on a target threefold,

\[
\boxed{h^{1,1}(X)+h^{2,1}(X)\le38H^3.}
\]

This follows directly from the weak Lefschetz theorem for a hyperplane surface and Schur nonnegativity for the globally generated first-jet bundle. It is a standard-method deduction, with no novelty claim.

Combining Proposition 5.5 with Theorem 5.6 of the cited September polarized preprint gives the sharper, still degree-dependent estimate

\[
h^{1,1}(X)+h^{2,1}(X)
\le \frac{26H^3+434}{3}.
\]

Thus the cited polarized work can control the sum as well as the difference, once its separate Picard estimate is included. The unresolved input is a uniform geometric bound that removes $H^3$. In particular, defining $d_{\min}(X)$ as the least very ample degree, any hypothetical sequence with unbounded Hodge sum must have $d_{\min}(X)\to\infty$ after taking a subsequence. Large degrees obtained by replacing $H$ with a multiple do not address this issue.

See [the complete derivation](../work/polarized-bound.md).

## Transition mechanism

For a projective conifold transition $X_i\to Z_i\rightsquigarrow X_{i+1}$, let $N_i$ count the nodes and $k_i$ be the rank of the span of its exceptional curve classes. Then

\[
s(X_0)=s(X_m)+\sum_{i=0}^{m-1}(2k_i-N_i).
\]

A uniform bound on the terminal class and on the cumulative positive loss $\sum_i\max(0,2k_i-N_i)$ would bound the starting class. Primitive conifold transitions have $k_i=1$ and $N_i\ge2$, so no loss occurs; chain length need not be bounded separately. Several smooth divisorial cases also have no loss.

This reduction cannot silently replace arbitrary transitions with primitive ones. The known transition from Hodge pair $(101,1)$ to $(86,2)$ loses fourteen in the sum. Moreover, Picard-rank-one members admit no nontrivial projective contraction or flop; they remain a terminal problem.

See [the transition formula, example, and exact divisorial scope](../work/birational-route.md).

The sign-controlled class now extends substantially beyond nodal and smooth-divisor examples:

* Every smoothable primitive small contraction has a nondecreasing Hodge sum, including nonnodal targets.
* For type II with a normal divisor of degree at most four, every smoothing is nondecreasing. For smoothable high-degree contractions, Gross's local construction supplies a compatible branch with the smooth-del-Pezzo Hodge change. The nonnormal degree-seven case has exactly $(\Delta h^{1,1},\Delta h^{2,1})=(-1,1)$.
* For rational type III with $d=E^3\le6$, an intrinsic cotangent calculation, including the nonnormal case by deformation, gives $e(X)-e(Y)=28-4d$ for every smoothing. The Picard lower bound gives $\Delta s\ge12-2d\ge0$.
* Positive-genus type III admits a compatible nondecreasing branch by deformation to a primitive small contraction or an isomorphism.

Rational type III of degree seven or eight remains a sign-and-smoothability gap. Arbitrary high-degree type-II branches are also unclassified, although the existence of a chosen nondecreasing branch suffices for a directed-path argument. Endpoint coverage remains independent of these sign statements. See [the proof and exact component scope](../work/primitive-transition.md).

## Construction obstruction

The following proposed parameter increases fail for explicit geometric reasons.

| Construction | Restriction established |
| --- | --- |
| Semistable Schoen fiber product after common base change | The canonical bundle has base degree $2g(C')-2+2d$; only $g(C')=0,d=1$ can be Calabi–Yau. |
| Smooth cyclic cover of $\mathbb P^3$ | The canonical condition is $(m-1)\ell=4$, allowing only cover degrees $2,3,5$. |
| Arbitrary blowup in a double cover | Crepancy requires $\lfloor\mu/2\rfloor=\operatorname{codim}(C)-1$ for branch multiplicity $\mu$. |
| Crepant componentwise quotient of a product of curves | Removing factorwise ramification first forces the remaining curve factors to be elliptic; the resulting resolution is fibered. |
| Double cover of $\mathbb P_{\mathbb P^2}(\mathcal O\oplus\mathcal O(n))$ | $n>6$ forces a square branch factor; normalization leaves negative canonical class and no pluricanonical sections. |
| Smooth quartic in a normalized split rank-four scroll over $\mathbb P^1$ | Exactly nine smooth twist vectors survive; arbitrary twisting cannot stay smooth. |

The scroll analysis also retains canonical hypersurfaces with nonisolated singularities: $(0,2,2,2)$ has an admissible transverse $A_1$ curve. Excluding that case would improperly shrink the original class. The nearby Bini–Favale family with unbounded Euler characteristic is log Calabi–Yau with nonzero boundary, so it is not itself a counterexample.

See [the construction calculation](../work/construction-route.md) and [the scroll calculation](../work/scroll-obstruction.md).

## Log gluing obstruction

The log family was also tested as a component of a genuine Calabi–Yau smoothing. Its anticanonical K3 boundary has normal bundle $L_n^{-1}$, where $L_n$ is ample and $L_n^2=4n+2$. Two such components cannot be glued semistably under any K3 identification: their normal bundles have the same negative sign. Ordinary boundary curve blowups cannot repair this.

A smooth projective complementary component $Z$, with one anticanonical K3 boundary and the required inverse normal $L_n$, must be weak Fano. Indeed, $-K_Z$ is the effective boundary, is nef because its restriction to the boundary is ample, and has positive cube

\[
(-K_Z)^3=4n+2.
\]

The canonical weak Fano volume bound $(-K_Z)^3\le72$ therefore gives $n\le17$. An unchanged Bini–Favale component with $n\ge18$ has no such two-component complement.

See [the complete obstruction](../work/log-gluing.md), [the boundary calculation](../work/log-gluing-normal.md), and [the separate projectivity condition](../work/log-gluing-projectivity.md).

The cap argument now also allows a non-nef normal bundle of the form $A+E$, where $A$ is ample and globally generated and $E$ is effective. A derived reduction to a canonical weak Fano model gives

\[
A^2\le\operatorname{vol}(-K_Z)\le72,
\qquad h^0(D,A)+1\le h^0(Z,-K_Z)\le39.
\]

The smooth irreducible anticanonical boundary controls discrepancies in this reduction; bigness alone would not suffice. For $A=L_n$ this again forces $n\le17$, regardless of the effective correction. See [the complete cap proof](../work/big-cap-obstruction.md).

These arguments extend to **every finite semistable gluing in the smooth disjoint-K3-boundary class**. Assume smooth projective components, K3 double surfaces, no triple intersections, trivial dualizing sheaf, and matching inverse normal bundles. Connectedness forces the dual graph containing the Bini–Favale component to be a chain. Each internal component is birationally linked over a K3 surface. Its two normal bundles need not be inverse, but a restriction-of-sections argument transports the same globally generated ample summand $L_n$ across every link. The final cap must consequently have normal $L_n+E$ with $E\ge0$, so the cap bound again yields

\[
\boxed{n\le17.}
\]

Ordinary smooth boundary-curve blowups of the initial Bini–Favale component do not evade the result. No bound is asserted here for singular components, non-K3 double surfaces, triple intersections, or all topological modifications at a fixed $n$. See [the full multicomponent theorem](../work/multicomponent-gluing.md) and [the section-transport lemma](../work/multicomponent-link.md).

The original smooth caps themselves form a bounded family. Indeed, bigness and two smooth anticanonical members $D,D_1$ give the uniformly $1/2$-lc log Calabi–Yau pair $(Z,(D+D_1)/2)$ with big boundary, to which Birkar's boundedness theorem applies. Their Hodge numbers and raw anticanonical cubics therefore range over finite sets. This also excludes unbounded repetition of the explicit rational-curve correction $L_n+mR$: its raw square is $4n+2+4nm-2m^2$, which tends to minus infinity for fixed $n$. This is a qualitative bound on $m$, not a numerical maximum or a bound on all internal chains. See [the bounded-cap deduction](../work/cap-boundedness.md).

## Remaining obstruction

The identity

\[
s=2\rho-\frac{e(X)}2
\]

separates two necessary controls: Picard rank above and Euler characteristic below. Even a theorem forcing fibrations at large Picard rank would leave complex-moduli growth at bounded Picard rank, especially rank one, untreated.

Nikulin–Shokurov's exact large-rank result says that $\rho>40$ forces a small extremal ray or a nonzero **real** nef class of cube zero. It supplies no automatic rationality, semiampleness, or smoothing. Consequently a hypothetical unbounded sequence has a subsequence in one of three cases: bounded rank with $e\to-\infty$; unbounded rank with a small contraction; or unbounded rank with a real cubic-zero nef boundary and no small contraction. See [the precise escape alternative](../work/high-picard.md).

The nef-divisor result sharpens the first case: at bounded Picard rank, a hypothetical unbounded sequence outside $\mathcal F^*$ must have no rational nef divisor of numerical dimension two on any smooth deformation or smooth Calabi–Yau birational model, after discarding finitely many terms. The obstruction has shifted from exceptional-surface irregularity to existence of such a divisor. Numerical dimension one remains unresolved, now with its specific higher-cohomology and positive-current obstruction isolated.

The construction route now needs to leave the smooth disjoint-K3-boundary class to use the unbounded Bini–Favale parameter. Adding links or ordinary boundary-curve blowups does not suffice. A separate unresolved possibility is unbounded topology in arbitrary internal chains at a fixed allowed $n$; cap boundedness also eliminates the explicit repeated fixed-rational-curve correction, but does not yet control every such chain. The [continuation record](../work/continuation.md) gives the next research actions. The original research goal remains active.
