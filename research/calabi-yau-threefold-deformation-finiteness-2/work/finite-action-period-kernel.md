# Finite free action and the middle-cohomology period

Date: 2026-10-28. Status: uniform counting refinement of an inherited transfer argument, with a free-kernel representation restriction. The new deductions await independent review. No uniform invariant-polarization bound is obtained.

## Result

Let \(Y\) belong to the exact strict projective CY threefold class \(\mathcal C\) in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). For a finite subgroup \(G\le\operatorname{Aut}(Y)\) acting freely, write \(X=Y/G\). The [free-quotient lemma](finite-cover-descent.md#free-quotient) ensures \(X\in\mathcal C\).

The old unit's [free reflection action note](../../calabi-yau-threefold-deformation-finiteness/work/quotient-reflection-action.md), including its extension to all finite free groups at input version \(8fd695b\), already proves finite quotient-period data for a fixed source with finite fundamental group. Its [Hodge-isometry note](../../calabi-yau-threefold-deformation-finiteness/work/quotient-hodge-isometry.md) already supplies the finite middle-cohomology image and the local deformation comparison. The Euler-zero character identity and equality of the free-action kernels on \(H^2\) and \(H^3\) are retained from [quotient Lorentz Hodge](../../calabi-yau-threefold-deformation-finiteness/work/quotient-lorentz-hodge.md). The present refinements are uniform numerical counts from a source \(\eta\)-bound, removal of the finite-fundamental-group hypothesis in the cover-count argument, and the regular-representation correction for arbitrary Euler characteristic.

**Theorem A.** The free quotients of one fixed \(Y\) have only finitely many integral polarized weight-three Hodge structures

\[
\left(H^3(X,\mathbb Z)/\operatorname{torsion},Q_X,F_X^\bullet\right).
\tag{1}
\]

More uniformly, for every \(\kappa\) there is a finite \(S(\kappa)\) bounding the number of structures (1) among the free quotients of each individual source \(Y\) with \(\eta(Y)\le\kappa\). The structures themselves may vary continuously as the source varies; the assertion is a uniform bound on their number for each source.

Combined with [period fiber and birational selection, Theorem A](birational-period-selection.md), this gives

\[
\#\{Y/G\text{ up to ordinary isomorphism}:G\text{ finite free},\ \eta(Y/G)\le v\}
\le S(\kappa)B(v)
\tag{2}
\]

whenever \(\eta(Y)\le\kappa\), where \(B(v)\) is the retained uniform period-fiber bound. In particular, infinitely many pairwise nonisomorphic free quotients of a fixed source would have \(\eta\to\infty\), with an infinite subsequence contained in one fixed period fiber.

The same bounded-height statement holds for conjugacy classes of the finite free subgroups themselves, with an additional uniform finite factor described below. It uses finite generation of fundamental groups of compact manifolds, without requiring those groups to be finite.

A separate Lefschetz calculation controls the kernel of a free action on \(H^3\). If \(K\ne1\) is finite and free and acts trivially on \(H^3(Y,\mathbb Q)\), then, writing \(a=h^{1,1}(Y)\), \(b=h^{2,1}(Y)\), and \(n=|K|\),

\[
H^2(Y,\mathbb C)\simeq
\mathbf 1^{\oplus b}\oplus
\mathbb C[K]^{\oplus (a-b)/n},
\qquad (a-b)/n\in\mathbb Z_{\ge0}.
\tag{3}
\]

Thus negative Euler characteristic makes every finite free action faithful on \(H^3\). At Euler characteristic zero, its \(H^3\)-kernel acts trivially on the free numerical divisor lattice and is removed by the existing numerical-kernel quotient reduction.

More generally, holomorphic Lefschetz gives \([H^2(Y,\mathbb C)]-[H^{2,1}(Y)]=((a-b)/|G|)[\mathbb C[G]]\) for every finite free \(G\). When \(a<b\), the deformation tangent representation therefore contains \((b-a)/|G|\) copies of the regular representation. Its fixed subspace has codimension at least \(((b-a)/|G|)(|G|-1)\).

## Finite image of the actual automorphism group

Put

\[
\Lambda=H^3(Y,\mathbb Z)/\operatorname{torsion},\qquad
\rho_3:\operatorname{Aut}(Y)\longrightarrow\operatorname{GL}(\Lambda),\qquad
F_Y=\operatorname{im}(\rho_3).
\tag{4}
\]

Use \(\rho_3(g)=(g^{-1})^*\) if a left-action convention is required; its image and invariant lattices are the same as for pullback.

The whole middle cohomology is primitive: \(H^5(Y,\mathbb C)=0\), since \(H^1(Y,\mathbb C)=0\). Its integral Poincaré pairing \(Q_Y\) is therefore a polarization of the weight-three Hodge structure, independent of an ample class. This is the same polarization used in [Szendrői's period construction, Section 3](https://arxiv.org/pdf/alg-geom/9708011v3).

Every actual automorphism preserves \(Q_Y\) and the Hodge decomposition. It consequently preserves the associated positive-definite Hodge metric on \(\Lambda_{\mathbb R}\). The intersection of its compact orthogonal group with the discrete group \(\operatorname{GL}(\Lambda)\) is finite. Hence

\[
|F_Y|<\infty.
\tag{5}
\]

This does not assert that \(\operatorname{Aut}(Y)\) itself is finite: the kernel of (4) may be infinite.

There is also a rank-only upper bound. The principal congruence subgroup modulo three is torsion-free, so reduction modulo three is injective on the finite group \(F_Y\). For \(r=b_3(Y)\),

\[
|F_Y|\le |\operatorname{GL}_r(\mathbb F_3)|\le3^{r^2}.
\tag{6}
\]

The congruence fact is explicitly stated as Serre's lemma in Szendrői, Lemma 2.4. No arithmeticity of the full actual automorphism group is being assumed.

## The transfer sandwich

Fix a finite free action, let \(p:Y\to X=Y/G\), put \(n=|G|\), and let \(Q=\rho_3(G)\le F_Y\). Define the invariant lattice and quotient pullback lattice by

\[
\Lambda_Q=\Lambda^Q,\qquad
M=p^*\left(H^3(X,\mathbb Z)/\operatorname{torsion}\right)\subseteq\Lambda.
\tag{7}
\]

The integral cohomological transfer satisfies

\[
p_*p^*=n,\qquad
p^*p_*=\sum_{g\in G}g^*.
\tag{8}
\]

These identities come from the lift-of-simplex construction; see [Hatcher, *Algebraic Topology*, Section 3.G, printed pp. 321–322](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf). In particular, pullback is injective on free cohomology. Applying the second identity to a lift of an invariant free class gives

\[
\boxed{n\Lambda_Q\subseteq M\subseteq\Lambda_Q.}
\tag{9}
\]

An invariant free class need not have an invariant integral representative before removing torsion. This causes no problem in (9): the sum in (8) represents \(n\) times that class after passing to the free quotient.

Over \(\mathbb Q\), transfer identifies \(H^3(X,\mathbb Q)\) with \(\Lambda_Q\otimes\mathbb Q\). The quotient Hodge filtration therefore becomes

\[
F_X^j=p^{*-1}\left(F_Y^j\cap(\Lambda_Q\otimes\mathbb C)\right).
\tag{10}
\]

The degree formula for integration gives

\[
Q_Y(p^*u,p^*v)=nQ_X(u,v).
\tag{11}
\]

Thus the integral polarized quotient structure is represented exactly by

\[
\left(M,\frac1nQ_Y|_M,
F_Y^\bullet\cap(\Lambda_Q\otimes\mathbb C)\right).
\tag{12}
\]

The factor \(1/n\) in the pairing is essential. Merely choosing the invariant lattice with its unscaled source pairing would generally give the wrong integral polarization. Only those intermediate lattices in (9) for which (12) has the required integral unimodular form can occur; retaining all intermediate lattices nevertheless gives a valid finite upper bound.

## Proof of finite quotient-period count

For fixed \(Y\), the finite-group-order bound in [finite-cover descent, Proposition 2](finite-cover-descent.md#uniform-finite-group-bound) applies to the singleton bounded collection \(\{Y\}\). Let \(D_Y\) bound every finite subgroup order.

There are finitely many subgroups \(Q\le F_Y\), finitely many integers \(1\le n\le D_Y\), and, for each pair \((Q,n)\), finitely many intermediate lattices in (9). Indeed, those lattices correspond to subgroups of

\[
\Lambda_Q/n\Lambda_Q\simeq(\mathbb Z/n\mathbb Z)^{r_Q},
\qquad r_Q=\operatorname{rk}\Lambda_Q.
\tag{13}
\]

For each such lattice, the source Hodge structure determines the filtration in (12). This proves Theorem A for fixed \(Y\).

For uniformity assume \(\eta(Y)\le\kappa\). Boundedness supplies a common upper bound \(r(\kappa)\) on \(b_3(Y)\), and the retained finite-group theorem supplies a common \(D(\kappa)\). Abbreviate these by \(r,D\). The number of subgroups of \(F_Y\) is at most \(2^{3^{r^2}}\), by (6). A deliberately crude bound for the number of subgroups of (13) is \(2^{n^r}\), obtained by counting all its subsets. Hence one may take

\[
S(\kappa)=2^{3^{r(\kappa)^2}}
\sum_{n=1}^{D(\kappa)}2^{n^{r(\kappa)}}.
\tag{14}
\]

The formula is intended only to make the dependence explicit; it is far from sharp, and \(r(\kappa),D(\kappa)\) have not been made effective here. Applying the retained bound \(B(v)\) separately to the at most \(S(\kappa)\) quotient periods proves (2).

The theorem counts the free integral middle-cohomology Hodge structure. It does not silently identify torsion cohomology, the full integral cohomology ring, or the deformation class from that structure.

## Counting actual free actions at bounded quotient height

Let \(r_0(Y)\) be a number of generators of \(\pi_1(Y)\), which is finite because \(Y\) is a compact manifold. Suppose all finite subgroups of \(\operatorname{Aut}(Y)\) have order at most \(D\). For any free quotient \(X=Y/G\), the covering extension

\[
1\longrightarrow\pi_1(Y)\longrightarrow\pi_1(X)
\longrightarrow G\longrightarrow1
\tag{A1}
\]

shows that \(\pi_1(X)\) is generated by at most \(r_0(Y)+\lfloor\log_2D\rfloor\) elements. Indeed, lift a generating set of \(G\) and add generators of the kernel; a finite group of order at most \(D\) has a generating set of size at most \(\lfloor\log_2D\rfloor\).

Fix one ordinary quotient isomorphism class \(X\). Connected étale covers of degree \(n\) are classified by conjugacy classes of index-\(n\) subgroups of \(\pi_1(X)\), equivalently transitive permutation representations up to relabeling. Their number is at most

\[
\bigl|\operatorname{Hom}(\pi_1(X),\mathfrak S_n)\bigr|
\le (n!)^{r_0(Y)+\lfloor\log_2D\rfloor}.
\tag{A2}
\]

If two quotient maps from \(Y\) define isomorphic covers over \(X\), the covering isomorphism is holomorphic and algebraic and conjugates their full deck subgroups in \(\operatorname{Aut}(Y)\). Thus (A2), summed over \(n\le D\), bounds the number of free subgroup conjugacy classes giving this fixed quotient. The classification used here is the ordinary covering-space classification, [Hatcher, Section 1.3](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf); finite holomorphic étale covers inherit their complex structures uniquely from the base.

For sources with \(\eta(Y)\le\kappa\), bounded smooth families give finitely many differentiable topological types and hence a common generator bound \(r_0(\kappa)\). With \(D=D(\kappa)\), set

\[
C_{\mathrm{cov}}(\kappa)
=\sum_{n=1}^{D(\kappa)}
(n!)^{r_0(\kappa)+\lfloor\log_2D(\kappa)\rfloor}.
\tag{A3}
\]

Equations (2) and (A2) now yield the uniform actual-action count

\[
\boxed{
\#\left(\{G\le\operatorname{Aut}(Y):G\text{ finite free},\ \eta(Y/G)\le v\}/\operatorname{Aut}(Y)\right)
\le C_{\mathrm{cov}}(\kappa)S(\kappa)B(v).
}
\tag{A4}
\]

The bound is for subgroups, without a labeling by an abstract group. Consequently an infinite sequence of pairwise nonconjugate finite free actions on a fixed source forces the quotient minimum nef-big cubes to escape every finite cutoff. This refines the inherited finiteness equivalence by a uniform two-height bound, and includes sources with infinite fundamental group. It still supplies no upper bound for those quotient heights.

## Regular-representation correction

Let \(G\) be any finite free group on \(Y\), put \(n=|G|\), and retain \(a=h^{1,1}(Y)\), \(b=h^{2,1}(Y)\). For \(g\ne1\), apply the holomorphic Lefschetz theorem to the naturally linearized bundle \(\Omega_Y^1\). Its alternating cohomological trace is zero because there are no fixed points. This is the fixed-point-free case of the elliptic-complex formula in [Atiyah–Bott, *A Lefschetz fixed point formula for elliptic differential operators*, Bull. Amer. Math. Soc. 72 (1966), Theorem 1](https://projecteuclid.org/journals/bulletin-of-the-american-mathematical-society/volume-72/issue-2/A-Lefschetz-fixed-point-formula-for-elliptic-differential-operators/bams/1183527784.pdf), applied to the Dolbeault complex with coefficients in \(\Omega_Y^1\).

Here \(H^0(\Omega_Y^1)=H^3(\Omega_Y^1)=0\), so

\[
\operatorname{tr}(g^*|H^{1,2}(Y))
=\operatorname{tr}(g^*|H^{1,1}(Y)).
\tag{H1}
\]

The trace on \(H^{1,1}=H^2(Y,\mathbb C)\) is real, since this representation comes from integral cohomology. Complex conjugation therefore gives the same identity with \(H^{2,1}\). The character difference vanishes away from the identity and has value \(a-b\) at it. Consequently, in the complex representation ring,

\[
\boxed{[H^2(Y,\mathbb C)]-[H^{2,1}(Y)]
=t[\mathbb C[G]],\qquad t=\frac{a-b}{n}\in\mathbb Z.}
\tag{H2}
\]

Integrality of \(t\) follows by taking the multiplicity of the trivial representation. It also agrees with \(t=h^{1,1}(Y/G)-h^{2,1}(Y/G)\).

The free-action lemma gives invariance of the holomorphic volume form. Contraction with it is thus \(G\)-equivariant and identifies \(H^1(Y,T_Y)\) with \(H^{2,1}(Y)\). Complete reducibility turns (H2) into actual decompositions:

\[
\begin{cases}
H^2(Y,\mathbb C)\simeq H^1(Y,T_Y)\oplus\mathbb C[G]^{\oplus t},&t\ge0,\\
H^1(Y,T_Y)\simeq H^2(Y,\mathbb C)\oplus\mathbb C[G]^{\oplus(-t)},&t\le0.
\end{cases}
\tag{H3}
\]

These are abstract \(G\)-module decompositions, not identifications of the distinct Hodge subspaces inside a single cohomology group. In particular, if \(\chi_{\mathrm{top}}(Y)<0\), then \(-t\ge1\), and the deformation tangent representation is faithful. Its fixed-space codimension is

\[
\operatorname{codim}H^1(Y,T_Y)^G
=a-\dim H^2(Y,\mathbb C)^G+(-t)(n-1)
\ge(-t)(n-1).
\tag{H4}
\]

Finite-group linearization on the smooth full Kuranishi germ identifies this with the codimension of its fixed-deformation germ; the local-deformation setup is recorded in [finite-action positioning](finite-action-position.md). No global continuation of that action is inferred.

For \(t=0\), (H3) recovers the inherited Euler-zero equality. Since \(H^{2,1}\) then has the same character as the real representation \(H^2\),

\[
H^3(Y,\mathbb C)\simeq\mathbb C^{\oplus2}\oplus
H^2(Y,\mathbb C)^{\oplus2},
\tag{H5}
\]

and the free-action kernels on \(H^2\) and \(H^3\) coincide. The regular summands in (H3) specify how this equality changes when the Euler characteristic is nonzero.

## The free middle-cohomology kernel

Let \(K\le\operatorname{Aut}(Y)\) be finite and free, assume \(\rho_3(K)=1\), and put \(n=|K|>1\). For \(g\ne1\), the topological Lefschetz number is zero because \(g\) has no fixed point; [Hatcher, Theorem 2C.3, printed p. 179](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf), gives the required fixed-point implication.

The only nonzero cohomology degrees are \(0,2,3,4,6\). By Poincaré duality the trace on \(H^4\) equals the trace of \(g^{-1}\) on \(H^2\). Since the latter is a real finite-order representation, this equals the trace of \(g\). Writing \(a=h^{1,1}(Y)\) and \(b=h^{2,1}(Y)\), one obtains

\[
0=2+2\operatorname{tr}(g^*|H^2(Y,\mathbb C))-(2b+2),
\]

\[
\operatorname{tr}(g^*|H^2(Y,\mathbb C))=b
\qquad(g\ne1).
\tag{15}
\]

The character has value \(a\) at the identity, so it is

\[
\chi_{H^2}=b\mathbf1+\frac{a-b}{n}\chi_{\mathrm{reg}}.
\tag{16}
\]

The multiplicity of the trivial representation equals \(b+(a-b)/n\), so \((a-b)/n\) is an integer. A nontrivial finite group has a nontrivial irreducible representation; its multiplicity in (16) is that integer times its dimension. Hence the integer is nonnegative. Complete reducibility proves (3).

There are three consequences.

* If \(\chi_{\mathrm{top}}(Y)=2(a-b)<0\), no such nontrivial \(K\) exists. Therefore every finite free group on \(Y\) embeds into the finite polarized Hodge image \(F_Y\).
* If \(\chi_{\mathrm{top}}(Y)=0\), equation (3) is a trivial representation, and the stronger inherited equality (H5) identifies the two kernels. After passing to the bounded quotient by the numerical kernel as in [finite-cover descent](finite-cover-descent.md#trivial-divisor-action), the remaining faithful numerical action is also faithful on \(H^3\).
* If \(\chi_{\mathrm{top}}(Y)>0\), then a nontrivial \(H^3\)-trivial free subgroup has \(n\mid(a-b)\) and \(n\le a-b\), and its quotient has

\[
h^{2,1}(Y/K)=b,\qquad
h^{1,1}(Y/K)=b+\frac{a-b}{n}.
\tag{17}
\]

The divisibility in the last case is also compatible with the usual Euler-characteristic divisibility for a free cover; the stronger content here is the full representation (3). For a rigid source, (17) says that every free quotient remains rigid and its Picard number is divided by the group order.

When the action on all of \(H^3\) is trivial, the lattice index in (9) is more precise. Put \(r=b_3(Y)=2b+2\). Both source and quotient pairings are unimodular, and (11) gives

\[
[\Lambda:M]^2=n^r,
\qquad [\Lambda:M]=n^{b+1}.
\tag{18}
\]

Thus even an entirely middle-cohomology-invisible free action changes the integral placement of the quotient period lattice in a controlled finite manner.

## What the finite period reduction does not settle

The finite image \(F_Y\) need not determine the conjugacy class of a finite subgroup of \(\operatorname{Aut}(Y)\). In the faithful case, fix an image \(Q\le F_Y\) and one lift isomorphic to \(Q\). Other lifts differ by nonabelian cocycles with values in \(\ker\rho_3\), and conjugation by that kernel identifies cohomologous cocycles. Neither the finiteness of \(F_Y\) nor (9) bounds these actual lifts.

The complementary [finite-action positioning note](finite-action-position.md) treats the local deformation action and its factorization through middle-cohomology data. The present theorem requires no global extension of these local group actions and no identification of their ample cones.

An unbounded family of ordinary quotients from one fixed source, if it exists, would consequently have finite middle-period data and unbounded minimum nef-big cube. This is an actual geometric reduction of the obstruction, but proving that the minimum cubes cannot escape remains the missing step. No cone conjecture, global Torelli assertion, or arithmeticity of the actual automorphism group has been used.
