# The normalized closed form and the strong–weak holonomy comparison

## Result

An everywhere-Kupka elliptic saddle-node analytically equivalent to the zero-residue normal form has a canonical closed meromorphic defining form on a whole neighborhood of its compact singular curve. Normalizing its residue on the weak surface to one removes the scalar ambiguity. The form compares the parabolic flow times of the strong elliptic family with the linear holonomy of the weak elliptic family.

The comparison gives a new restriction on the surviving rational strong-pencil branch of elliptic monodromy order \(3,4,6\): its algebraic weak surface cannot have rational normalization. Consequently the two algebraic surfaces are distinct even when the distinguished normal torsion order is one. Under the uniruled-normalization input, the weak normalization must be irrational ruled and its positive restricted normal class carries the isotrivial pencil constructed in [the weak-pencil note](zero-residue-weak-pencil.md).

These are derived statements with proofs below, pending independent review. A separate residue calculation explains why the canonical form does not automatically extend over the projective threefold with only its two local polar surfaces. No global meromorphic extension, abundance, or Euler sign is asserted.

## Hypothesis

Let \(C\) be a compact smooth elliptic everywhere-Kupka curve of a codimension-one holomorphic foliation \(\mathcal F\) on a smooth complex threefold \(X\). Suppose the transverse foliation is analytically orbitally equivalent to

\[
\omega_0=x\,dy-y^{k+1}\,dx,
\qquad k\ge1.
\tag{1}
\]

Write \(S=(y=0)\) and \(W=(x=0)\) for the strong and weak surface germs along \(C\). They are smooth, distinct, and meet transversely along \(C\). Their eventual global algebraic closures are allowed to coincide; this does not identify the two local branches.

For the holonomy comparison, assume that each surface germ contains a proper local genus-one family whose central fiber is supported on \(C\), and whose nearby fibers lie in the regular foliation locus. On the strong family, suppose the fiber holonomy is contained in a nontrivial analytic flow and that its strong meridian is a nonzero time of that flow. These hypotheses hold in the surviving order-\(3,4,6\) rational strong-pencil branch by [the flow reduction](isotrivial-holonomy-flow.md), [weak algebraization](isotrivial-weak-algebraization.md), and [the weak-pencil construction](zero-residue-weak-pencil.md), subject to that construction's uniruled-normalization hypothesis.

The distinction between an everywhere-Kupka curve and a generically Kupka curve is essential: all local constructions below take place on a neighborhood of the entire compact curve.

## Canonical form

In a Kupka product chart with curve coordinate \(z\), put

\[
\eta=\frac{dx}{x}-\frac{dy}{y^{k+1}}.
\tag{2}
\]

It is closed, defines \(\mathcal F\), and has polar divisor

\[
(\eta)_\infty=W+(k+1)S.
\tag{3}
\]

Its residues on \(W\) and \(S\) are respectively one and zero.

**Uniqueness.** Every meromorphic first integral of (1), including its product with the \(z\)-disc, is constant. Indeed, such an integral \(h\) is independent of \(z\) and satisfies

\[
x\,\partial_xh+y^{k+1}\,\partial_yh=0.
\]

Expand its meromorphic germ in the iterated Laurent field \(\mathbf C((y))((x))\):

\[
h=\sum_{n\ge n_0}h_n(y)x^n.
\]

Then \(n h_n+y^{k+1}h_n'=0\). If \(n\ne0\) and \(h_n\ne0\), the first term has strictly smaller \(y\)-valuation than the second, which is impossible. Thus only \(h_0\) remains, and \(h_0'=0\).

Two closed meromorphic defining forms are related by a meromorphic multiplier \(a\). Closedness gives \(da\wedge\eta=0\), so \(a\) is a first integral and is constant. If both forms have residue one on the weak branch, that constant is one.

Choose a finite Kupka-chart cover along \(C\), and shrink its overlaps around the corresponding open subsets of \(C\). The normalized forms (2) therefore agree on overlaps. They glue to a unique closed meromorphic one-form, still denoted \(\eta\), on a neighborhood \(U\) of \(C\), with (3). This argument allows the product coordinates to depend on the curve coordinate on overlaps; it does not assume a simultaneous global product trivialization.

Multiplying (2) by \(xy^{k+1}\) gives a saturated holomorphic defining form, whose zero set has codimension two. Consequently

\[
N_{\mathcal F}|_U\simeq\mathcal O_U\bigl(W+(k+1)S\bigr).
\tag{4}
\]

Equation (4) is a neighborhood identity, not a global divisor identity on \(X\).

## Period and peripheral loop

On \(U\setminus(S\cup W)\), the period of \(\eta\) around a positive meridian of \(W\) is \(2\pi i\), whereas its period around a meridian of \(S\) is zero. In particular, changing a longitudinal lift of a cycle of \(C\) changes its period by an integral multiple of \(2\pi i\).

Here is the topology needed for this assertion and for comparing the two families. A sufficiently small normal-crossing tubular neighborhood of \(C\) retracts onto \(C\), and its complement of the two transverse surface branches has normal fiber \((\Delta^*)^2\). The kernel of the map on first homology to \(H_1(C,\mathbf Z)\) is generated by the two normal meridians. The possible normal line-bundle twisting does not add another generator. Equivalently, the homology exact sequence of this torus bundle has the asserted description in degree one. In the present situation both normal lines have degree zero, so even the corresponding topological Chern classes vanish.

For each of the two proper local genus-one families, a sufficiently close smooth fiber maps under the tubular retraction to \(C\) with finite nonzero degree. The local multiple-fiber description makes this map an unramified covering up to isotopy. Thus its first-homology image is a subgroup of finite index in \(H_1(C,\mathbf Z)\). This uses only the local covering description already established in [the multiple-fiber note](kupka-multiple-fiber-descent.md); no global cyclic base change or volume argument is repeated here.

Intersect the two finite-index images. On that common subgroup, loops in the strong and weak fibers admit pushed-off representatives in \(U\setminus(S\cup W)\) which differ in homology only by the two meridians. Their \(\eta\)-periods are therefore equal modulo \(2\pi i\mathbf Z\).

## Strong time and weak multiplier

Normalize the analytic strong flow by requiring that the positive strong meridian, namely a loop around \(C\) inside \(S\), have time \(2\pi i\). In the coordinates (1), this is precisely the flow of \(y^{k+1}\partial_y\). Set

\[
Q(y)=-\frac{1}{k y^k},
\qquad dQ=\frac{dy}{y^{k+1}},
\qquad \eta=d\log x-dQ.
\tag{5}
\]

Let \(\tau(v)\) denote the flow time of a strong-fiber loop. Lift the loop to a nearby leaf starting on a small transverse disc. Along the lifted path \(\eta=0\). Its endpoint is the holonomy image, on which \(Q\) has increased by \(\tau(v)\). Close the path by a transverse arc from the endpoint to the starting point. On that arc, \(\eta=-dQ\), so the period of the resulting closed pushed-off loop is \(\tau(v)\). Changes of the longitudinal representative can add \(2\pi i\mathbf Z\), as above.

For a weak-fiber loop, let \(h_w\) be its transverse holonomy in the normal coordinate \(x\), and put \(\chi_w=h_w'(0)\). Again lift the loop to a nearby leaf and close it transversely. On the weak transverse disc \(\eta=dx/x\). Taking the starting point to the origin gives

\[
\exp\!\left(-\int\eta\right)=\chi_w.
\]

Comparison on the common finite-index cycle subgroup therefore gives

\[
\boxed{\chi_w(v)=\exp\bigl(-\tau(v)\bigr).}
\tag{6}
\]

The matching is through the tubular retraction to \(C\), rather than an identification of the two full fiber lattices. This is why passage to finite-index subgroups is included.

For an arbitrary normalization \(\rho_s(v)=\exp(t(v)V)\) and \(h_s=\exp(t_sV)\), equation (6) becomes

\[
\chi_w(v)=
\exp\!\left(-2\pi i\,\frac{t(v)}{t_s}\right).
\tag{7}
\]

The possible replacement \(t(v)\mapsto t(v)+n t_s\) from a peripheral choice leaves (7) unchanged.

## Finite weak character excludes nonreal strong monodromy

Suppose the strong pencil is isotrivial with elliptic monodromy \(M\) of order \(d\in\{3,4,6\}\), and its nonzero time character obeys

\[
\tau(Mv)=\zeta\tau(v),
\tag{8}
\]

where \(\zeta\) is a primitive \(d\)-th root of unity. This is the eigencharacter relation in [the flow note](isotrivial-holonomy-flow.md).

If the weak linear holonomy has finite image, pass to its kernel inside the common finite-index subgroup in (6). Intersect the finitely many \(M\)-translates of this subgroup. The result is an \(M\)-stable finite-index subgroup \(\Lambda'\) of the strong fiber lattice satisfying

\[
\tau(\Lambda')\subset2\pi i\mathbf Z.
\tag{9}
\]

Both \(\tau(v)\) and \(\tau(Mv)=\zeta\tau(v)\) then lie in \(2\pi i\mathbf Z\). Since \(\zeta\) is nonreal, this forces \(\tau(v)=0\) for every \(v\in\Lambda'\). Additivity and finite index imply \(\tau=0\) on the full lattice, contrary to surviving fiber holonomy.

Thus nontrivial strong fiber holonomy in orders \(3,4,6\) requires infinite weak linear holonomy.

## Rational weak normalization is excluded

Now impose the residual projective Calabi–Yau hypotheses of [the weak-pencil note](zero-residue-weak-pencil.md). Its general weak fiber \(F_w\) is a regular embedded elliptic curve with

\[
N_{\mathcal F}|_{F_w}\simeq\mathcal O_{F_w}.
\]

If the weak normalization were rational, its genus-one pencil would have either nonisotrivial elliptic monodromy or nontrivial finite isotrivial elliptic monodromy. In the first case, the monodromy-invariance argument in [the nonisotrivial note](nonisotrivial-fiber-holonomy.md) makes its linear fiber character finite. In the second case, \(M-I\) has finite-index image and gives the same conclusion, as in [the isotrivial flow note](isotrivial-holonomy-flow.md). A finite character on a holomorphically trivial normal line of a compact elliptic curve is in fact trivial: after a finite étale cover, a nowhere-zero horizontal section is a holomorphic function in the global frame and therefore is constant.

The preceding comparison now contradicts surviving strong monodromy of order \(3,4,6\). Hence

\[
\boxed{\text{In that surviving branch, the weak normalization is not rational.}}
\tag{10}
\]

The uniruled-normalization input then makes it irrational ruled. By [the weak-pencil theorem](zero-residue-weak-pencil.md), its restricted normal class is positive and its genus-one pencil is isotrivial. Since the original strong normalization is rational, (10) also proves that the weak algebraic closure differs from the strong closure, including when the distinguished torsion order is one.

This does not eliminate the irrational weak case. Its ruling to an elliptic curve makes the linear monodromy of the weak genus-one pencil trivial: the finite-degree map from each fiber to the fixed ruling base injects its homology, and that injection is preserved by transport. Trivial elliptic monodromy gives no finite-image conclusion for the Bott character. Holomorphic triviality of the normal line alone allows a connection with periods of a nonzero holomorphic one-form and infinite multiplicative holonomy.

## Global extension obstruction

Suppose \(X\) is projective and \(A,B\) are distinct prime algebraic closures of \(S,W\). If the normalized form \(\eta\) extended to a global closed meromorphic defining form \(\widetilde\eta\) with no polar prime divisors other than \(A,B\), its residue divisor would be exactly \(B\). Weil's residue theorem would give

\[
c_1(B)=0\quad\text{in }H^2(X,\mathbf C).
\]

This is impossible: for an ample divisor \(H\), the effective nonzero divisor \(B\) has \(B\cdot H^2>0\). Therefore every global closed extension must have additional residue-bearing prime divisors \(D_j\), necessarily disjoint from a sufficiently small neighborhood of \(C\), with

\[
[B]+\sum_j\lambda_j[D_j]=0
\quad\text{in }H^2(X,\mathbf C).
\tag{11}
\]

The precise primary source is [Pereira, *Closed meromorphic 1-forms*, Theorem 3.1](https://arxiv.org/html/2206.09745#S3.SS1). Residue constancy on an irreducible polar divisor also shows that a returning global prime surface cannot carry a global closed extension having residue zero on its strong local branch and one on its weak local branch. In the order-\(3,4,6\) setting, (10) already excludes that returning case by a stronger holonomy argument.

This obstruction identifies a requirement for an extension theorem; it does not rule out extensions with extra poles. A transversely affine structure with a nontrivial rank-one twisting system is a further possibility and is not a global closed form of the kind considered in (11).

## Remaining gap

The higher-order branch has been reduced to a rational strong surface and a distinct irrational ruled weak surface, each carrying a genus-one pencil. The weak restricted normal class is positive, and its infinite linear character is the exponential of the strong parabolic time character through (6). Excluding that character by the global projective Calabi–Yau geometry, or extending the affine structure while controlling the extra divisors required by (11), remains open here.

The order-two Riccati alternative in [the order-two note](order-two-riccati-holonomy.md) remains separate. A merely generically Kupka curve and the earlier positive-normal irrational strong-surface branch are outside this note's hypotheses.
