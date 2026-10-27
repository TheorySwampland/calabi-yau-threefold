# Finite polyhedral grid for a marked singular K3 link

Date: 2026-10-27. Status: derived structural and fixed-data finiteness result, pending mathematical review. The result includes polyhedral vertices whose associated divisors disappear on the actual link. Promotion from fixed marked data to one finite-type family as the K3 and curve data vary is kept separate below.

## Setting

Let \((V,D_0+D_\infty)\) be a normal projective canonical plt threefold pair with disjoint \(\mathbb Q\)-Cartier Du Val K3 boundaries, zero differents, and

\[
K_V+D_0+D_\infty\sim0.
\]

Use the effective \(T=\mathbb G_m\)-action, ruled function field, and whole end cells established in [dlt-k3-link-canonical-place.md](dlt-k3-link-canonical-place.md) and [dlt-k3-link-root-defect.md](dlt-k3-link-root-defect.md). Thus

\[
\mathbb C(V)=\mathbb C(S)(u_0),
\qquad
\eta=\beta\wedge\frac{du_0}{u_0},
\qquad
\operatorname{div}_V(\eta)=-D_0-D_\infty,
\tag{1}
\]

where \(S\) is the common smooth minimal K3 surface and \(u_0\) has torus weight one. The action fixes both boundaries pointwise, with generic normal weights \(+1,-1\).

Write \(\pi_i:S\to D_i\), and let \(q_i\) be the \(\mathbb Q\)-Cartier pullbacks of chosen Weil divisors representing the actual reflexive normals. Choose the opposite fiber coordinate so that

\[
u_0u_\infty=f\in\mathbb C(S)^*,
\qquad
E=-q_0-q_\infty-\operatorname{div}(f)\ge0.
\tag{2}
\]

For each prime curve \(C\subset S\), put

\[
I_C=[\ell_C,r_C]
=\bigl[\operatorname{ord}_C(f)+q_{\infty,C},-q_{0,C}\bigr],
\qquad |I_C|=E_C.
\tag{3}
\]

Let \(\Sigma\) be the union of \(\operatorname{Supp}E\) and the exceptional curves of the two \(\pi_i\). In an actual chain with distinguished initial ample class, all these curves belong to the bounded total defect support from the root-defect note.

“Fixed marked data” below means fixed \(S\), the actual two end cells and their identification in \(\mathbb C(S)(u_0)\), and the effective divisor \(E\). Changes of a rational frame change all displayed coordinates together and do not create additional models.

## Theorem

The following statements hold.

* Every GIT quotient for a rational parameter strictly between the two extremal boundary weights is a Du Val K3 surface obtained by contracting an ADE subset of \(\Sigma\) on \(S\). This includes wall quotients.
* The Altmann–Hausen descriptions of an invariant affine cover can be pulled back to open subsets of \(S\). No additional blowup of a point of \(S\) is required as a common quotient base.
* Every nonfixed orbit in \(V\) has finite stabilizer of order at most twenty. The order divides the order of the abelianization of an ADE local fundamental group of rank at most nineteen.
* Every polyhedral vertex over \(C\), including one whose vertical divisor is contracted on \(V\), belongs to \(I_C\) and has denominator at most twenty.
* For fixed marked data, only finitely many separated projective equivariant completions \(V\) occur, up to the identity on their marked function field. In particular, invisible small geometry cannot generate an infinite collection of polyhedral chambers while these data stay fixed.

The conclusion concerns the actual equivariant link. It does not infer finiteness of arbitrary birational models from a bounded extraction master.

## Interior GIT quotient

Choose an ample \(T\)-linearized line bundle on \(V\), taking a power if necessary. Let \(w_0<w_\infty\) be its weights on the two extremal fixed boundaries, with a consistent sign convention. These are the global extremal weights: the generic orbit closure joins \(D_0\) to \(D_\infty\), and the two whole end cells are the open source and sink neighborhoods. The Hilbert–Mumford criterion identifies these limits with the extremal weights.

For \(w_0<\lambda<w_\infty\), let

\[
U_\lambda=V^{ss}(\lambda),
\qquad
q_\lambda:U_\lambda\longrightarrow B_\lambda.
\tag{4}
\]

The generic ruled orbit is stable, and neither boundary is semistable. Hence \(B_\lambda\) is a normal projective surface with function field \(\mathbb C(S)\). These are the usual projective torus GIT quotients; the wall and chamber construction is treated in [Thaddeus, *Geometric invariant theory and flips*](https://arxiv.org/pdf/alg-geom/9405004).

Let \(C_B\) be a prime divisor of \(B_\lambda\). A prime component \(F\) of \(q_\lambda^{-1}(C_B)\) dominating \(C_B\) is a \(T\)-invariant prime divisor of \(V\), distinct from the two boundaries. Such a component exists by the dimension theorem applied near the generic point of \(C_B\). Its valuation restricts to

\[
v_F|_{\mathbb C(S)}=e\,\operatorname{ord}_{C_B}
\quad\text{for some }e>0.
\tag{5}
\]

The canonical-place classification gives a much stronger description of this restriction. If \(F\) is exceptional over a split bundle over \(S\), it has boundary-curve weights \((a,1)\). If it is already a prime divisor of that bundle, invariance and the fact that it is not a boundary make it vertical. In either case,

\[
v_F|_{\mathbb C(S)}=\operatorname{ord}_C
\tag{6}
\]

for a prime curve \(C\subset S\). Thus \(e=1\), and every prime divisor of \(B_\lambda\) is already a prime divisorial valuation on \(S\). The quotient extracts no divisor over \(S\).

Resolve the birational map \(S\dashrightarrow B_\lambda\) by \(p:W\to S\), \(q:W\to B_\lambda\). Every \(p\)-exceptional curve is also \(q\)-exceptional, by the preceding no-extraction statement. Each connected fiber of \(p\) is therefore mapped by \(q\) to one point. Descent through the normal surface \(S\) gives a morphism

\[
\rho_\lambda:S\longrightarrow B_\lambda.
\tag{7}
\]

The two-form \(\beta\) has zero divisor on \(B_\lambda\): all its prime divisors are visible on \(S\), where \(\beta\) is nowhere zero. Consequently \(K_{B_\lambda}=0\) is Cartier for this choice of canonical divisor, and

\[
K_S=\rho_\lambda^*K_{B_\lambda}=0.
\]

Thus \(B_\lambda\) is canonical, hence Du Val, and its minimal resolution is \(S\). Its exceptional configuration has total rank at most nineteen.

## Support of the quotient contraction

On \(S\setminus\Sigma\), both boundary contractions are isomorphisms and the defect vanishes. The two end cells glue there by \(u_0u_\infty=f\) to an actual open split projective-line bundle in \(V\). This assertion uses the whole end cells: the two maps from the common punctured line bundle agree on a dense open set and hence everywhere by separatedness.

Every nonfixed orbit in this bundle has limits on \(D_0,D_\infty\). It is stable for every interior parameter \(\lambda\). Its geometric quotient is the original base \(S\setminus\Sigma\), an open subset of \(B_\lambda\). In particular, a curve not contained in \(\Sigma\) cannot be contracted by (7), since its generic family of distinct stable ruling orbits still has a curve as quotient.

Therefore

\[
\operatorname{Exc}(\rho_\lambda)\subset\Sigma.
\tag{8}
\]

For fixed \(S\) and \(\Sigma\), only finitely many quotient surfaces \(B_\lambda\) are possible: an ADE subset determines its contraction uniquely.

## Finite stabilizer and the transverse form

Let \(x\in V\) be nonfixed. Choose a parameter strictly between the two weights of the limits of its orbit, and away from the other wall weights. Then \(T\cdot x\) is a closed orbit in an affine saturated neighborhood inside the corresponding stable locus. Its stabilizer is a finite cyclic group \(\mu_r\).

[Luna's étale slice theorem](https://www.numdam.org/item/MSMF_1973__33__81_0.pdf) supplies a two-dimensional slice \(W\) at \(x\) and an étale neighborhood modeled on

\[
T\times^{\mu_r}W,
\qquad
W/\mu_r\longrightarrow B_\lambda\text{ étale near }q_\lambda(x).
\tag{9}
\]

The finite map \(T\times W\to T\times^{\mu_r}W\) is étale, because the diagonal action is free on its torus factor. Outside the two boundaries the canonical divisor of \(V\) is Cartier and is trivialized by \(\eta\). Canonicity is preserved by these étale maps and by taking the smooth torus factor. Hence \(W\) is a canonical Gorenstein surface germ, so it is smooth or Du Val.

The form \(\eta\) has torus character zero. This follows directly from (1); alternatively, its nonzero residue on the pointwise fixed K3 boundary forces that character to be zero. Contract its pullback with the nonvanishing orbit vector field and restrict to the slice. One obtains a nowhere-vanishing transverse canonical form

\[
\beta_W\in H^0(W,\omega_W),
\qquad \mu_r^*\beta_W=\beta_W.
\tag{10}
\]

It descends on the free locus to the same rational form \(\beta\) that trivializes \(K_{B_\lambda}\). Both divisors are zero. The finite canonical-divisor formula therefore has zero ramification divisor. Thus

\[
W\longrightarrow W/\mu_r
\quad\text{is quasi-étale}.
\tag{11}
\]

This use of the invariant form is essential. Merely knowing that the source and target are Du Val would not exclude a cyclic pseudo-reflection quotient of a smooth surface.

The slice action is faithful. An element acting trivially on \(W\) acts trivially on the whole étale tube in (9), hence on a nonempty open subset of the integral variety \(V\), contradicting effectiveness of the global torus action. Consequently \(\mu_r\) is a cyclic quotient of the local fundamental group of the Du Val quotient germ. The standard finite subgroups of \(\mathrm{SL}_2\) give the following possible maximal cyclic quotient orders:

| Du Val type | Bound on the cyclic quotient order |
| --- | --- |
| \(A_s\) | \(s+1\) |
| \(D_s\) | \(4\) |
| \(E_6\) | \(3\) |
| \(E_7\) | \(2\) |
| \(E_8\) | \(1\) |

The ADE description is recalled in [Reid, *The Du Val singularities*](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf). Since the quotient is a contraction of a projective K3 surface, \(s\le19\). Therefore

\[
r\le20.
\tag{12}
\]

There is also no nontrivial stabilizer along the generic point of a vertical divisor over a curve that survives on the quotient, by (5)–(6).

## Common Altmann–Hausen base

Take an affine open \(B^a\subset B_\lambda\), and let \(U=q_\lambda^{-1}(B^a)\), an invariant affine open subset of \(V\). Its weight cone is the whole character line: its generic fiber over \(B^a\) is the closed generic \(T\)-orbit.

The minimal Altmann–Hausen base of \(U\) is the normalization of the dominant component of the inverse limit of its character-GIT quotients. This construction and invariance under projective birational pullback of the polyhedral divisor are [Altmann–Hausen, *Polyhedral divisors and algebraic torus actions*, §6 and Theorem 8.8](https://arxiv.org/pdf/math/0306285).

For a rank-one torus, the nonzero character directions are just the positive and negative directions. On a saturated affine neighborhood of \(U_\lambda\), their semistable loci are the restrictions of the adjacent projective GIT parameters \(\lambda\pm\epsilon\), for sufficiently small \(\epsilon\). This can also be checked directly from the two orbit-limit weights: a limit remains inside \(U\) exactly when its weight equals \(\lambda\). Thus their quotient bases are open subsets of the adjacent Du Val quotients, with the wall quotient as their common target.

All these quotients are dominated by \(S\). Their inverse-limit main component is consequently dominated by

\[
S^a=\rho_\lambda^{-1}(B^a),
\]

with a projective birational map. Pull back the minimal polyhedral divisor to \(S^a\). This still describes the same affine variety \(U\).

The same argument applies to the source and sink charts. On overlaps of charts with distinct parameters, the orbits are stable for an intermediate parameter; their quotient is an open subset of its Du Val K3 quotient. Hence the common base \(S\) also dominates the overlap bases. The pullbacks fit into a divisorial fan by the gluing construction in [Altmann–Hausen–Süss, *Gluing affine torus actions via divisorial fans*, Proposition 4.3 and Theorem 5.6](https://arxiv.org/pdf/math/0606772).

This is why an arbitrary resolution of a new quotient-base point is unnecessary here. It is a consequence of the actual canonical-place restriction, not a general assertion for complexity-two torus actions.

## Vertex invisible on the link

Let \(a\in\mathbb Q\) be a vertex of a polyhedral coefficient over a prime curve \(C\subset S\), and write \(\mu(a)\) for its denominator in lowest terms. In the relative-spectrum model of the polyhedral divisor it gives a vertical prime divisor with valuation

\[
v_{C,a}(g u_0^n)
=\mu(a)\bigl(\operatorname{ord}_C(g)+na\bigr).
\tag{13}
\]

Its generic orbit is one-dimensional, with stabilizer \(\mu_{\mu(a)}\). This follows either from the toric calculation over the generic discrete valuation ring of \(C\), or from the orbit-lattice description in Altmann–Hausen, Corollary 7.11.

The vertical divisor may be contracted in the map from the relative spectrum to \(U\). Nevertheless, Altmann–Hausen, Theorem 10.1, preserves the orbit cone and orbit lattice under that contraction; the map of individual orbit closures is their normalization. In particular, its generic orbit still maps to a nonfixed orbit with the same finite stabilizer. Equation (12) therefore gives

\[
\mu(a)\le20
\tag{14}
\]

for these hidden vertices as well as for the visible ones.

The center of the valuation (13) on \(V\) is not contained in either boundary, since both boundaries are fixed pointwise. Apply the exact end-cell criterion from the root-defect note, dividing (13) by \(\mu(a)\):

\[
\begin{aligned}
v_{C,a}\text{ centers on }D_0
&\iff a+q_{0,C}>0,\\
v_{C,a}\text{ centers on }D_\infty
&\iff \operatorname{ord}_C(f)-a+q_{\infty,C}>0.
\end{aligned}
\]

Both strict inequalities must fail. Consequently

\[
a\in I_C.
\tag{15}
\]

This is the actual normal-defect interval. It is not the interval of an auxiliary extraction model.

With \(\Lambda=\operatorname{lcm}(1,\ldots,20)\), all vertices belong to the finite grid

\[
\Gamma_C=I_C\cap\frac1\Lambda\mathbb Z.
\tag{16}
\]

After translating by the integral source normal \(\lfloor q_{0,C}\rfloor\), the interval is contained in \([-E_C-1,0]\). Thus the number of possible vertex positions is bounded by the established coefficient budget. If \(E_C=0\), the interval is a single point and admits no extra subdivision.

## Finiteness for fixed marked data

There are finitely many quotient surfaces \(B\), by (8). Choose a finite affine cover of each one. These choices are made from the fixed marked data, independently of the ample linearization on a completion.

For every quotient chart, the preceding construction uses the fixed base \(S^a\), the fixed rational character \(u_0\), and a rank-one polyhedral divisor with tail zero. Each coefficient is an interval or a point. Its endpoints lie in (16). Outside \(\Sigma\), its coefficient is forced by the single-point interval (3); the chosen rational frame has only finitely many nonzero divisor coefficients there. Hence only finitely many polyhedral divisors can occur on this fixed chart base.

Each candidate determines its affine coordinate algebra, including its multiplication, as

\[
R(\mathfrak D)
=\bigoplus_{n\in\mathbb Z}
H^0\!\left(S^a,\mathcal O_{S^a}(\lfloor\mathfrak D(n)\rfloor)\right)u_0^n
\subset\mathbb C(S)(u_0).
\tag{17}
\]

No extra point ideal or deformation parameter can be inserted into (17) while keeping the same polyhedral divisor and the same marked function field. Such phenomena in a general torus action are handled by changing its quotient base; that possibility has been excluded here by (7) and the common-base argument.

Add finite affine covers of the two fixed end cells. This gives a finite universe of invariant affine charts containing the charts of every completion. Every point of a completion lies in an end cell or in some interior semistable locus: a fixed point uses its own weight, and a nonfixed point uses a parameter between its two orbit-limit weights.

A chart with its specified embedding of function fields can occur at most once inside a separated completion. Moreover, the overlap of two such charts is forced to be the maximal common open set on which the identity of the function field is an isomorphism. Indeed, the two maps from that common open set to the separated completion agree on a dense open subset and therefore agree everywhere. Conversely, an actual overlap is an isomorphism locus of the identity map.

Thus a completion is determined by a subset of the finite chart universe; only those subsets satisfying the gluing and properness conditions are realized. This proves the fixed-marked-data finiteness statement. It also bounds the number of distinct small-model states for those data, without assuming that a generic Calabi–Yau cone theorem applies.

## Family promotion still required

Fixed-data finiteness is not automatically a finite-type bounding family when \(S\), the marked curves, and the line bundles vary. The finite grid removes the possibility of unbounded hidden vertex denominators or arbitrarily long subdivisions. The remaining promotion must construct the graded algebras (17), their overlap maps, and their proper gluings uniformly over the bounded marked-data families.

There is a concrete route to that promotion. In rank one, only the two evaluations \(\mathfrak D(1)\) and \(\mathfrak D(-1)\) are needed. They are semiample relative to the affine Du Val quotient chart. After clearing the bounded denominator, each integral evaluation is nef on the contracted ADE curves. Contract its zero-degree ADE subset; the resulting divisor descends and is relatively ample over the original quotient. For each of the finitely many residue classes modulo the denominator, the remaining sheaf is a coherent module over this relative section ring. Relative Serre arguments can then be applied to those finitely many sheaves.

Alternatively, a bounded pullback of an ample class from the quotient can be added to make each relative-nef evaluation globally nef and big on \(S\); on an affine chart where that pullback is trivial, this changes neither the local section algebra nor its finite generation. This requires an explicit uniform globalization estimate and a family base-change argument. Neither uniform family construction is claimed completed in this note.

If such a finite-type proper marked-component family is obtained, the central-fiber route may use it directly: the end cells already supply bounded boundary data, and \(H^2(\mathcal O)=0\) on the shortened central fiber can supply projective charts after gluing. There is no need to assert that intersection cohomology alone controls smoothing vanishing cycles. The separate small-klt-map lemma in [movable-k3-cap-betti-bound.md](movable-k3-cap-betti-bound.md) remains compatible with this approach but does not replace that final family construction.
