# Zero-wall descent for a reflexive sheaf

Date: 2026-10-27. Status: an exact descent characterization of zero second-Chern-character cost across a directed smooth flop, a categorical consequence, and a conditional bound on positive-cost steps. The proof combines the completed [reflexive compensation theorem](general-reflexive-flop-compensation.md) with the established descent theorem of Greb–Kebekus–Peternell–Taji. It does not provide a lower bound for every directed history or control the number of zero-cost chambers. The new deductions await independent mathematical review.

## Result

Let
\[
f:X\longrightarrow Y,
\qquad f^+:X^+\longrightarrow Y
\]
be the common small contractions of a directed flop between smooth projective threefolds. Assume the common target \(Y\) is klt. Let \(P,P^+\) be corresponding rational classes with \(-P\) relatively ample for \(f\) and \(P^+\) relatively ample for \(f^+\). Let \(\mathcal F,\mathcal F^+\) be corresponding rank-\(r\) reflexive sheaves. Their common reflexive pushforward is
\[
\mathcal G=(f_*\mathcal F)^{**}
\simeq(f^+_*\mathcal F^+)^{**}.
\tag{ZW1}
\]
Write \(Z\subset Y\) for the finite set of contraction points, and define
\[
\varepsilon(\mathcal F)
=-\operatorname{ch}_2(\mathcal F)P
+\operatorname{ch}_2(\mathcal F^+)P^+\ge0.
\tag{ZW2}
\]
Then
\[
\boxed{
\varepsilon(\mathcal F)=0
\iff
\mathcal G\text{ is locally free near }Z.
}
\tag{ZW3}
\]
Equivalently, zero cost holds precisely when, on a neighborhood \(U\) of \(Z\), there is a vector bundle \(\mathcal G_U\) with
\[
\mathcal F|_{f^{-1}(U)}\simeq f^*\mathcal G_U,
\qquad
\mathcal F^+|_{(f^+)^{-1}(U)}\simeq(f^+)^*\mathcal G_U.
\tag{ZW4}
\]
The descended bundle is unique and equals \(\mathcal G|_U\). Thus strict positivity detects failure of local freeness of the common reflexive pushforward at at least one contraction point.

The criterion is independent of which class is chosen inside the directed relative ample chamber: if the cost vanishes for one such class, it vanishes for every one of them. It is also symmetric in the two smooth models, after reversing the direction of the auxiliary class.

## From surface equality to numerical flatness

Suppose \(\varepsilon(\mathcal F)=0\). The equality statement of the [general compensation proof](general-reflexive-flop-compensation.md#the-second-chern-character-and-its-equality-case) supplies two facts:

* \(\mathcal F\) is locally free along the entire old exceptional locus.
* For every old contracted irreducible curve \(C\), a smooth rational curve \(\Gamma\) on the surface graph resolution maps onto \(C\), and the pullback of \(\mathcal F\) to \(\Gamma\) is trivial.

Let \(\nu:C^\nu\to C\) be the normalization. The nonconstant map \(\Gamma\simeq\mathbb P^1\to C\) factors through a finite map \(\varphi:\mathbb P^1\to C^\nu\), so \(C^\nu\simeq\mathbb P^1\). Write the splitting
\[
\nu^*(\mathcal F|_C)
\simeq\bigoplus_{j=1}^r\mathcal O_{\mathbb P^1}(b_j).
\]
If \(e=\deg\varphi>0\), its pullback splits with degrees \(eb_j\). Triviality on \(\Gamma\) therefore gives
\[
\nu^*(\mathcal F|_C)
\simeq\mathcal O_{\mathbb P^1}^{\oplus r}
\quad\text{for every contracted }C.
\tag{ZW5}
\]
This includes reducible or nonreduced contraction fibers: the assertion concerns the normalization of each reduced irreducible curve.

Remove from \(Y\) the images of the finite nonfree locus of \(\mathcal F\) outside the exceptional locus. After shrinking to a Zariski neighborhood \(U\supset Z\), the sheaf \(\mathcal F\) is a vector bundle on all of \(f^{-1}(U)\). Equation (ZW5) says this bundle and its dual are \(f\)-nef. Indeed, any curve in its projectivization contracted to \(Y\) either lies in a projective-space fiber over a point of \(X\), or projects onto one of the curves in (ZW5); after normalizing that curve the projective bundle is a product with \(\mathbb P^{r-1}\), whose tautological line bundle has nonnegative degree. Hence \(\mathcal F|_{f^{-1}(U)}\) is \(f\)-numerically flat.

## The descent input and localization

The required input is [Greb–Kebekus–Peternell–Taji, *Nonabelian Hodge theory for klt spaces and descent theorems for vector bundles*, Theorem 5.1.1](https://arxiv.org/pdf/1711.08159#page=14): for a projective birational morphism of normal quasi-projective varieties with klt target, a relatively numerically flat vector bundle is the pullback of a vector bundle on the target. Relative numerical flatness means that the bundle and its dual are relatively nef; see their [Definition 2.11](https://arxiv.org/pdf/1711.08159#page=5).

The theorem does not require the two varieties themselves to be projective. It therefore applies directly to
\[
f^{-1}(U)\longrightarrow U.
\]
This morphism remains projective after restricting the base, the varieties remain normal and quasi-projective, and the target remains klt. All local-freeness hypotheses have been supplied by the equality theorem and the removal of the other finitely many nonfree points. No unsupported passage from triviality on reduced fibers to formal triviality is being made; the cited theorem handles that descent.

It produces a vector bundle \(\mathcal G_U\) satisfying the first isomorphism in (ZW4). Since \(f_*\mathcal O_X=\mathcal O_Y\), projection identifies it with \(f_*\mathcal F|_U\), hence with the reflexive sheaf \(\mathcal G|_U\). On the new model, \((f^+)^*\mathcal G_U\) and \(\mathcal F^+\) are reflexive and agree off the exceptional curves. Their complements have codimension at least two, so reflexive extension gives the second isomorphism in (ZW4).

Conversely, if \(\mathcal G\) is locally free near \(Z\), its pullbacks are vector bundles and agree with \(\mathcal F,\mathcal F^+\) off the exceptional loci. Reflexive uniqueness gives (ZW4). Trivialize \(\mathcal G\) near each contraction point. Both sheaves are then trivial near the corresponding exceptional fibers, so the local Chern-character change is zero. Equivalently, their pullbacks agree on the surface graph resolution with no finite defect, curve torsion or exceptional determinant contribution. This proves (ZW3).

For crepant small contractions from smooth threefolds, the common target is terminal and therefore klt. The explicit klt hypothesis is retained in the theorem so that the precise descent input is visible.

## Categorical interpretation

Near a fixed contraction fiber, the vector bundles satisfying zero cost are exactly the pullbacks of vector bundles on the base. Pullback is fully faithful: projection and \(f_*\mathcal O_X=\mathcal O_Y\) identify morphisms between two pullback bundles with morphisms downstairs. The theorem gives essential surjectivity onto this zero-cost category.

Consequently zero cost is preserved by direct sums, duals, tensor products, exterior powers, Schur functors and direct summands. These operations are performed on the descended bundles and then pulled back. Any Higgs field on such a bundle also descends by [the same paper, Theorem 5.1.2](https://arxiv.org/pdf/1711.08159#page=14).

In particular, if a canonical tensor generator has zero cost at a wall, every object obtained from it by these tensor operations has zero cost at that wall. Enlarging the family by higher representations does not distinguish that wall: the whole generated tensor category already comes from the common contraction. This conclusion concerns tensor operations and direct summands, not arbitrary coherent kernels or quotients of vector bundles, which can cease to be locally free.

For a finite collection \(\mathcal F_1,\ldots,\mathcal F_s\), additivity of the second Chern character gives
\[
\varepsilon\!\left(\bigoplus_{i=1}^s\mathcal F_i\right)
=\sum_{i=1}^s\varepsilon(\mathcal F_i).
\tag{ZW6}
\]
Thus the joint zero locus is precisely the set of walls where all the corresponding reflexive pushforwards are locally free.

## A conditional bound for positive steps

Consider any directed history of smooth flops with transported rational class \(P_j\) and corresponding reflexive sheaves \(\mathcal F_j\). Fix \(m>0\) such that \(mP_0\) is integral Cartier. Strict transform on smooth models keeps \(mP_j\) integral Cartier. Put
\[
H_j=-\operatorname{ch}_2(\mathcal F_j)P_j.
\tag{ZW7}
\]
The Chern classes of a reflexive sheaf on a smooth variety are integral, and
\[
-\operatorname{ch}_2(\mathcal F_j)
=c_2(\mathcal F_j)-\frac12c_1(\mathcal F_j)^2.
\]
It follows that
\[
H_j\in\frac1{2m}\mathbb Z,
\qquad H_j-H_{j+1}\ge0.
\tag{ZW8}
\]
Every strictly positive step therefore costs at least \(1/(2m)\). If a common lower bound \(H_j\ge B\) is independently known throughout the history, then
\[
\boxed{
\#\{j:H_j>H_{j+1}\}
\le \left\lfloor2m(H_0-B)\right\rfloor.
}
\tag{ZW9}
\]
By (ZW3), these are exactly the steps where the common reflexive pushforward is nonfree at some contraction point. For an infinite history satisfying the lower bound, all sufficiently late steps would belong to the descent category described above.

The lower bound is an actual additional hypothesis. Rationality and monotonicity alone permit the values in (ZW8) to decrease without bound. Even with a lower bound, (ZW9) controls only positive steps; it does not bound a chain of zero-cost flops. If every step is independently known to have a nonfree common pushforward, then the same assumptions do imply termination.

## An obstruction to model selection by descended bundles

Let \(g_i:X_i\to Y\) be smooth crepant models over a fixed base, and let \(\mathcal V\) be any vector bundle on \(Y\). The bundles \(g_i^*\mathcal V\) have zero Chern-character cost across every flop over \(Y\): for each common intermediate contraction, they are pullbacks of the vector bundle obtained from \(\mathcal V\) on that contraction. All their tensor constructions have the same property.

This obstruction already occurs for the ordinary node
\[
Y=\{uz=vw\}\subset\mathbb A^4.
\]
Its two smooth small resolutions, obtained by choosing the two rulings of the exceptional quadric in the common blow-up, are different models over \(Y\). Taking \(\mathcal V=\mathcal O_Y^{\oplus r}\) makes both sheaves trivial, so the nontrivial flop has zero cost and the entire generated tensor category is unchanged. This is an actual local pair of crepant models, not a formal numerical example.

Consequently a sheaf that already descends as a vector bundle cannot by itself select one crepant chamber or bound how many models occur over the base. This does not assert infinitely many unmarked models over a fixed target, and it does not assert that a particular singular canonical cotangent sheaf descends. The exact useful alternative is (ZW3): a chosen canonical sheaf detects a wall precisely through nonfreeness of its reflexive pushforward there.
