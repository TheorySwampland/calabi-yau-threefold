# Extending the elliptic end quotient through the compact core

Date: 2026-10-16. Batch 33. New author theorem and application, awaiting independent review. This note uses the actual holomorphic end fibration obtained in [the analytic compactification](primitive-tale-end-compactification.md), through [analytic torus shadowing](primitive-tale-analytic-torus-shadowing.md). It does not assume that the finite cover of the end extends over the core.

## Extension theorem

Let \((M^3,\omega,g)\) be a connected complete noncompact Kähler threefold with uniformly bounded sectional curvature and a positive global injectivity-radius lower bound. Suppose that:

* Outside a compact subset, a connected end \(U\) has a proper holomorphic submersion

    \[
    q:U\longrightarrow B
    \tag{1}
    \]

    to a connected smooth complex surface, with connected elliptic fibers.

* \(H^2(B;\mathbb R)=0\).

* \(M\) contains no compact analytic divisor.

Then, after restricting (1) to a farther end if necessary, it extends to a proper holomorphic map

\[
f:M\longrightarrow S
\tag{2}
\]

to a normal complex surface, with connected fibers. In particular, no collection of global holomorphic coordinate functions on \(B\) is needed for the extension.

The same proof applies to compact connected curve fibers of any fixed genus. Elliptic fibers are the case required here.

## Fixed area and the end's uniqueness property

All fibers of (1) have the same positive area

\[
h=\int_{F_b}\omega.
\tag{3}
\]

Indeed, a proper submersion is locally a smooth fiber bundle, and \(d\omega=0\) makes the integral locally constant; the base is connected.

Fiber integration gives a smooth closed positive \((1,1)\)-form

\[
\chi=q_*(\omega^2)
\tag{4}
\]

on \(B\). Positivity follows by evaluating on a nonzero base complex tangent vector and integrating over a fiber: the Kähler form is positive both on the vertical complex line and on a complementary horizontal complex direction. Thus \(\chi\) is a Kähler form.

There is no compact complex curve in \(B\). Otherwise its \(\chi\)-area would be positive, whereas \(H^2(B;\mathbb R)=0\) makes \(\chi\) exact and its integral over that compact curve zero. Singular curves cause no difficulty, since the integration can be performed on their normalizations.

It follows that every connected compact analytic one-cycle supported entirely in \(U\) is supported in a single fiber of \(q\): the proper image of each irreducible component is either a point or a compact curve, and the latter has just been excluded; connectedness makes all the points coincide. If its \(\omega\)-area is \(h\), the cycle is exactly that smooth elliptic fiber with multiplicity one.

## The relevant cycle component

Let \(\mathcal C_1(M)\) be Barlet's space of compact analytic one-cycles. The fibers of (1) define a holomorphic map into this space. A fiber has trivial normal bundle \(\mathcal O_E^{\oplus2}\), and the given two-dimensional submersion family supplies all of its infinitesimal embedded deformations. Consequently its local cycle space is the smooth two-dimensional family of fibers. In particular, the connected family in (1) lies in one irreducible component, denoted by \(S_0\), and determines a nonempty open subset of it.

Take the normalization \(S\to S_0\), and pull back the universal compact-cycle family. Take the component dominating \(S\), with its reduced structure, and normalize it. Denote the resulting incidence space and maps by

\[
\begin{array}{ccc}
Z&\xrightarrow{e}&M\\
\pi\downarrow&&\\
S&&
\end{array}
\tag{5}
\]

The map \(\pi\) is proper: the universal family of compact cycles is proper over its parameter space, and normalization is finite. Its generic fiber is the smooth connected elliptic curve already present over the open end family. The universal incidence family is pure of relative dimension one. Its support is the closure of the generic incidence family; thus every component of a limiting cycle is represented in (5). These are the defining local continuity and incidence properties of compact analytic cycle families.

Since \(S\) is normal and irreducible, Stein factorization of \(\pi\) shows that all of its fibers are connected. The finite factor has generic degree one and hence is an isomorphism. The supports of all cycles parametrized by \(S\) are therefore connected as well. Equivalently, locally they are compact limits of the connected generic supports; connectedness is preserved in that limit.

For this use of the cycle-family formalism, [Barlet, *Note on rational 1-dimensional compact cycles*, Lemma 0.0.4, pp. 2–3](https://arxiv.org/pdf/1606.08987), explicitly treats Stein factorization over a normal irreducible base. The proof of Corollary 0.0.6 on p. 5 also records that the tautological family obtained by closing a family of irreducible cycles has connected fibers. Only these general cycle-family facts are used here, not the note's separate rationality conclusions.

The area function on the compact-cycle space of a Kähler manifold is locally constant, including multiplicities. Hence every cycle in this connected component has area \(h\). For the precise source used here, see [Napier–Ramachandran, Proposition 5.1 and Lemma 5.2, printed p. 1592](https://www.numdam.org/item/10.5802/aif.1866.pdf): Lemma 5.2 records Stoll's fiber-integral constancy, and the accompanying proof states the Bishop compactness criterion of bounded volume and support in one compact set. The cycle component \(S_0\) is closed in \(\mathcal C_1(M)\), so compact-cycle limits of its points stay in the same component; normalization does not lose compactness because it is finite.

## A uniform diameter bound and proper evaluation

Bounded geometry gives numbers \(\rho>0\) and \(c>0\), independent of the point, such that every compact analytic one-cycle \(C\), at every point \(x\) of its support, satisfies the local monotonicity lower bound

\[
\operatorname{Area}_g(C\cap B_g(x,\rho))\geq c\rho^2.
\tag{6}
\]

This is the usual minimal-surface monotonicity estimate: complex curves are calibrated by \(\omega\); a fixed small radius works globally because of the curvature and injectivity-radius bounds. The estimate remains valid for singular curves and cycles with multiplicities, using their associated integral currents.

If a compact connected support has diameter \(L\), the distance from a point near one end of that diameter takes all intermediate values on the support. Selecting points whose distances differ by more than \(2\rho\) produces at least a fixed multiple of \(L/\rho\) disjoint radius-\(\rho\) balls, apart from a bounded endpoint error. Applying (6) and the common area bound gives

\[
\operatorname{diam}_g|C|\leq D(h,g)<\infty
\tag{7}
\]

for every cycle parametrized by \(S\).

Now fix a compact set \(K\subset M\). Every cycle meeting \(K\) is supported in its closed \(D\)-neighborhood, which is compact by completeness. Its area is \(h\). Bishop compactness therefore makes the set of such cycle parameters compact in \(S_0\); its inverse image in \(S\) is compact. The incidence relation is closed, and the fibers of its normalization are finite. Hence

\[
e^{-1}(K)\quad\text{is compact}.
\tag{8}
\]

Thus evaluation \(e\) is proper. Its image is a closed analytic subset by the proper mapping theorem. Since it contains the nonempty open end covered by the given fibers, it equals the connected manifold \(M\).

For a point sufficiently far from the compact complement of \(U\), any cycle through it has its entire support in \(U\), by (7). The uniqueness property proved after (4) then says that this cycle is precisely its fiber of \(q\). Near these smooth fibers the parameter and universal spaces are already smooth, so normalization introduces no extra points. Consequently

\[
e\text{ is an isomorphism over a sufficiently far end of }M.
\tag{9}
\]

In particular it is bimeromorphic, with degree one. This uses the specific end fibration and its fixed area, rather than a general extension assertion for arbitrary covering webs.

## Positive-dimensional evaluation fibers would produce a compact divisor

Suppose that \(e^{-1}(x)\) has positive dimension for some \(x\in M\). It is compact by properness. Its image in \(S\) is a compact analytic parameter set of positive dimension: for any fixed cycle parameter, normalization of the incidence relation has only finitely many points over the chosen support point \(x\). Thus a positive-dimensional evaluation fiber cannot arise solely from the normalization over one fixed cycle.

Choose an irreducible positive-dimensional compact parameter subset \(T\subset S\) so obtained. Its image in the original cycle space is still positive-dimensional, since \(S\to S_0\) is finite. The cycles are distinct, all pass through \(x\), and their universal supports form a proper family. The union of their supports is therefore a compact analytic subset \(A\subset M\).

The set \(A\) has complex dimension at least two. If it had dimension one, it would have only finitely many compact irreducible curve components. Each cycle supported there is a sum of those components with nonnegative integral multiplicities. The area bound allows only finitely many such sums, contradicting a positive-dimensional family of distinct cycles. The set \(A\) cannot have dimension three, because a three-dimensional analytic subset of connected \(M\) is all of \(M\), which is noncompact. Hence \(A\) contains a compact analytic divisor. This contradicts the hypothesis.

All evaluation fibers are therefore zero-dimensional. A proper holomorphic map with zero-dimensional fibers is finite. The map \(e:Z\to M\) is finite and bimeromorphic, and \(M\) is normal, so

\[
e:Z\xrightarrow{\sim}M.
\tag{10}
\]

The proper map \(\pi\) in (5), transported by this isomorphism, is the map (2). It has connected fibers and agrees with the original quotient on a farther end. This proves the extension theorem.

## Application to primitive quartic TALE threefolds

Assume now that \((M^6,g,J,\Omega)\) is complete Ricci-flat Kähler, has a global parallel holomorphic volume form, has a full TALE end of tangent-cone dimension four, and satisfies the primitive support condition on the original manifold

\[
j:H_c^2(M;\mathbb R)\longrightarrow H^2(M;\mathbb R),
\qquad j=0.
\tag{11}
\]

The retained [fundamental-group theorem](primitive-tale-fundamental-group.md) gives \(H_4(M;\mathbb Z)=0\) in the nonflat case under (11). Thus \(M\) has no compact analytic divisor: such a divisor would define a compact four-cycle of positive \(\omega^2\)-integral. Its vanishing homology class would force that integral to vanish.

The full TALE coordinate estimates give a positive uniform lower bound for fixed-radius ball volumes on the end, since the limiting torus has fixed positive size. Curvature is bounded there and on the compact core. The usual bounded-curvature injectivity estimate then gives the global bounded geometry used in (6).

In the unresolved case the finite ALE base group is nontrivial; [the complex-end calculation](primitive-tale-complex-end.md) identifies a complex limiting vertical plane. The batch 33 chain now gives an actual holomorphic elliptic fibration on the original end:

* [The block decay](primitive-tale-complex-block-decay.md) meets Chi Li's local compactification hypotheses.
* [The nonlinear obstruction system](primitive-tale-end-obstruction-system.md) supplies approximate tori whose Cauchy–Riemann defect decays faster than every power.
* [Analytic torus shadowing](primitive-tale-analytic-torus-shadowing.md) turns those approximate tori into a genuine local elliptic fibration near the attached divisor.
* [Finite descent](primitive-tale-end-compactification.md) gives the fibration on the original end. Its base is diffeomorphic to a sufficiently far ALE base end, so its real second cohomology is zero.

The extension theorem therefore produces a proper holomorphic map from the original \(M\) to a normal complex surface, agreeing with the elliptic end quotient. The retained [holomorphic quotient-filling criterion](primitive-tale-holomorphic-quotient-filling.md) applies to precisely this situation. It forces the finite linear torus monodromy to extend across the core and yields

\[
\pi_1(M)\text{ is virtually }\mathbb Z^2.
\tag{12}
\]

The trivial-base-group case already has that conclusion by the retained fundamental-group theorem; the flat case does as well. Thus the finite-fundamental-group alternative is excluded under the full hypotheses above. The support condition (11) has only been used on the original manifold.

Combining (12) with [the retained closed-quotient theorem](primitive-tale-closed-quotient.md) gives the previously isolated nonflat models \(U_m\), \(m=2,3,4,6\), under its stated primitive and parallel-volume-form hypotheses. This is a closure of the full-TALE classification branch, subject to review of the new batch 33 arguments. It is not an extraction theorem asserting that every primitive degeneration has full TALE asymptotics, and it does not settle the original compact threefold finiteness question.
