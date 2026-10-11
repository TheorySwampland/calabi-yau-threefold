# Current research result

Date: 2026-10-12. Status: the unrestricted proposition is **unresolved**. Two exploration batches have produced reductions and construction obstructions, not a proof of the proposition or its negation. The arguments are research deductions from the cited sources and have not received a separate independent review.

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

The canonical weak Fano volume bound $(-K_Z)^3\le72$ therefore gives $n\le17$. An unchanged Bini–Favale component with $n\ge18$ has no such complement. This excludes the unbounded tail in this two-component projective semistable construction; it does not exclude arbitrary multicomponent or nonsemistable degenerations.

See [the complete obstruction](../work/log-gluing.md), [the boundary calculation](../work/log-gluing-normal.md), and [the separate projectivity condition](../work/log-gluing-projectivity.md).

## Remaining obstruction

The identity

\[
s=2\rho-\frac{e(X)}2
\]

separates two necessary controls: Picard rank above and Euler characteristic below. Even a theorem forcing fibrations at large Picard rank would leave complex-moduli growth at bounded Picard rank, especially rank one, untreated.

The nef-divisor result sharpens the residual problem: at bounded Picard rank, a hypothetical unbounded sequence outside $\mathcal F^*$ must have no rational nef divisor of numerical dimension two on any smooth deformation or smooth Calabi–Yau birational model. The obstruction has shifted from exceptional-surface irregularity to existence of such a divisor. Numerical dimension one with $c_2\cdot D=0$, irrational nef boundaries, and rank one remain untreated.

The construction route now needs a substantive change to escape the two-component gluing obstruction: modified normal classes, genuinely different multicomponent geometry, or a different source of projective smoothings. No such construction is available. The [continuation record](../work/continuation.md) gives the next research actions. The original research goal remains active.
