# Reducible monodromy and the two Higgs-energy axes

Date: 2026-10-14. Status: a new limitation of the component-energy method, together with two additional arithmetic character targets. Absolute reducibility allows either of two different surviving Higgs arrows. A residual reducibility condition therefore does not by itself reproduce the fixed-vector argument. Principal symmetric-cube character congruence is more rigid: it imposes one energy ratio on every component and gives the conditional level bound stated below.

The analytic input is the independently normalized component convergence and conservation of every arrow energy in [period-component-energy.md](period-component-energy.md). This note does not construct a degeneration with reducible component monodromy. In particular, the numerical compatibility below is a limitation of a proposed obstruction, not an existence assertion for an escaping family.

## Energy coordinate

Let \(\mathbb V\) be a polarized real weight-three VHS of Hodge numbers \((1,1,1,1)\) over an algebraic curve. Write its Higgs chain as

\[
E^{3,0}\xrightarrow{\alpha}E^{2,1}\otimes K_{\log},
\qquad
E^{2,1}\xrightarrow{\beta}E^{1,2}\otimes K_{\log},
\qquad
E^{1,2}\xrightarrow{\alpha^\vee}E^{0,3}\otimes K_{\log}.
\]

Use the same Chern–Weil normalization for each arrow, and put

\[
A=\int\mu_\alpha=\operatorname{pardeg}E^{3,0},
\qquad
B=\int\mu_\beta=\operatorname{pardeg}E^{3,0}+\operatorname{pardeg}E^{2,1}.
\tag{1}
\]

Thus \(A,B\ge0\), and the three arrow energies are \(A,B,A\). With unipotent boundary monodromy, the parabolic degrees in (1) are ordinary degrees of the canonical extensions and are integers. The individual Chern–Weil identities are

\[
\operatorname{pardeg}E^{3,0}=A,
\qquad
\operatorname{pardeg}E^{2,1}=B-A.
\]

An arrow has zero energy exactly when it vanishes identically. Consequently the coordinate axes have different meanings.

* If \(A=0\), the real outer pair \(E^{3,0}\oplus E^{0,3}\) is a unitary rank-two subsystem. The middle pair is a real rank-two weight-one variation with a Tate twist and can have positive energy \(B\). The outer unitary monodromy need not be trivial or finite.
* If \(B=0\), the complex flat bundle splits into the two chains \(E^{3,0}\oplus E^{2,1}\) and \(E^{1,2}\oplus E^{0,3}\). They are conjugate isotropic subsystems. When \(A>0\), each is an irreducible complex rank-two variation. The monodromy is contained in a real form \(\mathrm U(1,1)\) of the complex Lagrangian Levi.

These assertions follow directly because both the Higgs field and its Hodge-metric adjoint preserve the indicated summands. Their sum with the Chern connection is the flat connection.

## Reducibility dichotomy

If the complex local system is reducible, then

\[
\boxed{A=0\quad\text{or}\quad B=0.}
\tag{2}
\]

Conversely either vanishing gives a complex flat splitting, so (2) is an equivalence between absolute reducibility and vanishing of at least one arrow.

For the nontrivial direction, suppose \(\alpha\) and \(\beta\) are both nonzero. At a generic point, evaluate the Higgs field on a nonzero tangent vector. In the four Hodge lines the resulting nilpotent endomorphism \(N\) has one Jordan block of size four. The centralizer of such an \(N\) is \(\mathbf C[N]\), which has no idempotents other than zero and one. On the other hand, a reducible complex local system underlying a polarized VHS on an algebraic curve has a nontrivial decomposition into complex sub-VHS, after choosing a Hodge decomposition in each constant multiplicity space. Its projection gives a nontrivial idempotent commuting with \(N\), a contradiction.

The decomposition statement uses semisimplicity and the decomposition theorem for complex polarized VHS; it requires no integral structure. Suitable primary references are [Esnault–Kerz, Theorem 5.1(ii)–(iv)](https://page.mi.fu-berlin.de/esnault/preprints/helene/152_non_ab_Hodge.pdf) and [Landesman–Litt, Proposition 4.1.4](https://arxiv.org/pdf/2202.00039). The base being an algebraic curve is essential; no such assertion about an arbitrary punctured analytic disk is used.

The argument also applies after every finite étale cover. In particular, if both arrows are nonzero, the local system is absolutely irreducible on every such cover. A finite permutation of proper blocks cannot evade (2).

## Two realizable axes

Let \(\mathbb W\) be a nonconstant polarized real rank-two weight-one VHS, with \(d=\operatorname{pardeg}W^{1,0}>0\).

First, take the direct sum of \(\mathbb W(-1)\) with a constant polarized real Hodge structure of type \((3,0)+(0,3)\). This is CY type and has

\[
(A,B)=(0,d).
\tag{3}
\]

Second, let \(T\) be a constant polarized real rank-two Hodge structure of type \((2,0)+(0,2)\). Then

\[
\mathbb V=\mathbb W\otimes T
\]

has Hodge numbers \((1,1,1,1)\) and

\[
(A,B)=(d,0).
\tag{4}
\]

Indeed, its two nonzero Higgs arrows come from \(W^{1,0}\to W^{0,1}K_{\log}\), separately tensored with \(T^{2,0}\) and \(T^{0,2}\). Its underlying real local system is \(\mathbb W\oplus\mathbb W\), so (4) is a counterexample to the assertion that real reducibility forces the outer arrow to vanish. It also has no fixed vector when \(\mathbb W\) has none.

The sum of the two nonnegative axes is the entire nonnegative quadrant. Thus componentwise reducibility is compatible with conservation of any positive energy vector at the level of these two real coordinates: different components can carry the outer and middle energies. Additional restrictions on the source, node monodromy, degree, or subgroup type may still obstruct this. Equations (3)–(4) alone do not produce component representations that glue, or a degenerating global VHS.

## Subgroup consequence

The following distinctions prevent several false replacements of the fixed-vector criterion.

| Representation condition | Forced energy condition | Reason |
| --- | --- | --- |
| A nonzero fixed real vector | \(A=0\) | The fixed-part argument in the companion note. |
| Absolute reducibility | \(AB=0\) | The regular-nilpotent argument above. |
| Reducibility and a nontrivial rank-one transvection | \(A=0\) | In the \(B=0\) splitting, a unipotent element acts on two dual rank-two blocks; its nonzero rank is two, never one. |
| A flat complex Lagrangian, equivalently containment in a conjugate of the complex \(\mathrm{GL}_2\) Levi | \(B=0\) | The argument immediately below. |
| Containment in a block \(\mathrm{Sp}_2\times\mathrm{Sp}_2\) | Only \(AB=0\) without an extra hypothesis | The diagonal subgroup already realizes (4). |
| Finite monodromy | \(A=B=0\) | Pass to a finite cover and apply the fixed-part theorem. |
| Reducible monodromy after a finite cover | \(AB=0\) | Pullback preserves nonvanishing of each arrow. |

For the Levi assertion, absolute reducibility first gives (2). If \(A=0\) and \(B>0\), the middle real rank-two subsystem is nonunitary and complex irreducible. It occurs once, carries a nondegenerate alternating form, and is disjoint from the unitary outer summand. By semisimplicity there is no invariant complex Lagrangian in their direct sum: a rank-two invariant subspace projecting onto the middle summand must equal that summand, whereas a subspace projecting trivially lies in the nondegenerate outer summand. Both alternatives are nonisotropic. Hence \(B>0\) is impossible.

In particular, the complex Levi and the real Lagrangian Levi \(\mathrm{GL}_2(\mathbf R)\) should not be identified. The nonconstant example (4) has a definite real multiplicity form and no invariant real Lagrangian. The table only needs the complex Levi assertion and makes no exhaustive classification of proper real algebraic subgroups.

## Finite trace target for reducibility

There is an explicit integer character condition for the weaker target (2). Let \(\rho:\Gamma\to\mathrm{Sp}_4(\mathbf C)\) be semisimple, \(\chi=\operatorname{tr}\rho\), and let \(\mathcal A\subset M_4(\mathbf C)\) be the associative algebra spanned by its image. Then

\[
\rho\text{ absolutely reducible}
\quad\Longleftrightarrow\quad
\dim\mathcal A\le8
\quad\Longleftrightarrow\quad
\det\bigl(\chi(u_i v_j)\bigr)_{i,j=1}^{9}=0
\text{ for all }u_i,v_j\in\Gamma.
\tag{5}
\]

Irreducibility gives \(\mathcal A=M_4(\mathbf C)\) by Burnside's theorem. A reducible semisimple symplectic representation of dimension four has no irreducible constituent of dimension three: a self-dual odd-dimensional constituent cannot carry an alternating form with multiplicity one, and a non-self-dual one would require its dual as well. The largest possible image algebra therefore has dimension \(2^2+2^2=8\). The trace pairing \((x,y)\mapsto\operatorname{tr}(xy)\) on the semisimple image algebra is nondegenerate, so its rank equals \(\dim\mathcal A\), proving the last equivalence.

For a fixed generating set, words of length at most fifteen span \(\mathcal A\): the increasing spaces spanned by words of length at most \(k\) start with the identity, and equality of two consecutive spaces implies stabilization. The ambient dimension is sixteen. It suffices in (5) to use those finitely many words, with traces of products of length at most thirty. If the entries of one such integer matrix have absolute value at most \(H\), Hadamard's inequality gives

\[
\left|\det\bigl(\chi(u_i v_j)\bigr)\right|\le(3H)^9.
\tag{6}
\]

Thus divisibility of all these minors by an integer \(q>(3H)^9\) forces exact reducibility. Residual absolute reducibility at an odd prime supplies the vanishing minors after semisimplification. Along a normalized component limit, bounded integral character values and unbounded such primes therefore force reducibility of that component. This is an arithmetic criterion, but the two-axis phenomenon explains why it does not by itself give a global level bound from energy conservation.

## Principal character target

The principal embedding provides a different, useful target. For a free group \(F_r\), consider

\[
f_r:X_r(\mathrm{SL}_2)\longrightarrow X_r(\mathrm{Sp}_4),
\qquad
[\sigma]\longmapsto[\operatorname{Sym}^3\sigma].
\tag{7}
\]

This map is finite onto its image, and that image is closed. To see this, write \(t_w=\operatorname{tr}\sigma(w)\) and \(a_w=\operatorname{tr}\operatorname{Sym}^3\sigma(w)\). Then

\[
a_w=t_w^3-2t_w,
\qquad
t_w^3-2t_w-a_w=0.
\tag{8}
\]

The coordinate ring of \(X_r(\mathrm{SL}_2)\) is generated by finitely many word traces. Each is integral over the image of the target coordinate ring by (8), so the former is a finite module over the latter's image. The target \(\mathrm{Sp}_4\) character ring is also generated by word traces. References for these finite trace-generation inputs are [Sikora, Proposition 2, Theorem 5, and Corollary 7](https://arxiv.org/html/1106.4837v4#S2). Finiteness gives closedness and also ensures that every point of the image is an actual symmetric-cube character, rather than only a point in its closure.

This proof works over \(\mathbf Q\). Choose finitely many defining equations for the image and clear their denominators. They are integer polynomials in finitely many word traces. Their pullbacks along the integral symmetric-cube representation vanish universally on \(\mathrm{SL}_2^r\): the integral coordinate ring of \(\mathrm{SL}_2^r\) is torsion-free, so vanishing over \(\mathbf Q\) is enough. These equations consequently hold for symmetric-cube character tuples modulo every integer \(q\). This character formulation avoids a choice of integral symplectic basis for the symmetric-cube lattice at the prime three.

Suppose integral monodromy representations have, modulo \(q_j\to\infty\), the word traces of symmetric cubes of rank-two representations. Restrict to any component generating tuple after any marking change. Universal character identities are preserved under that restriction. In a normalized component limit every fixed word trace is bounded and converges. Each defining integer polynomial is therefore bounded, divisible by \(q_j\), and eventually zero. The limiting component character belongs to the closed image (7). Its semisimple rank-four representation is isomorphic over \(\mathbf C\) to a symmetric cube.

The hypothesis here concerns the full character image. A single equation for each individual element is not substituted for it.

## Principal energy ratio

Every real CY-type VHS whose complex character belongs to (7) satisfies

\[
\boxed{3B=4A.}
\tag{9}
\]

If the rank-two lift has Zariski-dense image in \(\mathrm{SL}_2(\mathbf C)\), its symmetric cube is irreducible with principal connected monodromy. The Hodge circle normalizes this group: invariant tensor spaces are Hodge-stable by the fixed-part theorem, so the circle normalizes their common pointwise stabilizer. The connected normalizer of the principal group in \(\mathrm{Sp}_4(\mathbf C)\) is the principal group itself. Its real four-dimensional form is the split one; the compact \(\mathrm{SU}_2\) symmetric cube is of quaternionic type and has no real four-dimensional form. The weights \(3,1,-1,-3\) then force the standard weight-one Hodge circle on the rank-two lift. Its top line is holomorphic because the holomorphic line \(E^{3,0}\) lies on the cubic Veronese curve and the inverse of that embedding recovers \(W^{1,0}\). Thus the VHS is \(\operatorname{Sym}^3\mathbb W\) for a polarized rank-two weight-one VHS.

If \(N=W^{1,0}\), this gives

\[
E^{3,0}=N^3,
\qquad
E^{2,1}=N,
\qquad
(A,B)=(3d,4d),
\quad d=\operatorname{pardeg}N.
\tag{10}
\]

Equivalently, in orthonormal symmetric-power frames the three arrows have coefficients \(\sqrt3\eta,2\eta,\sqrt3\eta\), so the ratio in (9) holds pointwise. This argument does not require integral structure in the limiting component.

For a semisimple rank-two lift with proper algebraic monodromy, its image is virtually contained in a torus or is finite. After a finite cover the symmetric cube is a direct sum of rank-one complex local systems. The canonical decomposition into polarized complex irreducible factors and constant Hodge multiplicity spaces then has only rank-one factors, each with zero Higgs field. Hence \(A=B=0\), which also satisfies (9). This deals with reducible and finite points of the character image.

## Principal congruence bound

Fix a hyperbolic source topological type and the CY Hodge type. Consider integral polarized VHS with energy coordinates satisfying

\[
3B-4A\ne0.
\tag{11}
\]

Then the moduli \(q\) for which their full characters are congruent to symmetric-cube characters are uniformly bounded, provided the component convergence and energy conservation of [period-component-energy.md](period-component-energy.md) apply to this class.

Indeed, suppose \(q_j\to\infty\). Pass to a stable source limit and independently normalize the component period maps. The preceding character argument puts every limiting component in (7), so every component satisfies (9). Conservation of \(A\) and \(B\) then gives

\[
\lim_j(3B_j-4A_j)=0.
\]

For integral rank-four monodromy, all boundary eigenvalue orders divide 120. The parabolic-weight argument in [period-determinant-bound.md](period-determinant-bound.md#a-uniform-positive-energy-gap) applies to both Hodge lines in (1), so

\[
A_j,B_j\in\tfrac1{120}\mathbf Z.
\]

Equation (11) makes \(|3B_j-4A_j|\ge1/120\), a contradiction. With unipotent boundary monodromy the stronger lower bound is one. More generally, a fixed positive lower bound for \(|3B_j-4A_j|\) suffices without integral structure.

This is a non-effective bound on a specified residual principal condition. It does not bound arbitrary monodromy height, does not address the energy line \(3B=4A\), and does not show that equality of energies forces principal monodromy. Its additional content is that the full principal character stratum constrains both surviving arrow energies on every component.

## Short principal trace test

For some applications it is useful to have a smaller necessary equation. For one element put

\[
a=\operatorname{tr}\rho(g),\qquad b=\operatorname{tr}\Lambda^2\rho(g).
\]

In the principal group, \(a=t^3-2t\) and \(b=t^4-3t^2+2\), whence

\[
F(a,b)=a^4-(b+1)a^2+2b^2-b^3=0.
\tag{12}
\]

This is a necessary character identity, not a characterization of the full image (7). It nevertheless excludes a rank-one transvection in any semisimple representation satisfying (12) for every word. If \(U=I+N\) has \(\operatorname{rank}N=1\) and \(N^2=0\), then for every image element \(h\), both \(a(U^nh)\) and \(b(U^nh)\) are affine in \(n\). For the latter assertion, every two-by-two minor of \(h+nNh\) is affine under this rank-one matrix update. The coefficient of \(n^4\) in \(F(a(U^nh),b(U^nh))\) is

\[
\operatorname{tr}(Nh)^4.
\]

It vanishes if (12) holds for every word and every integer \(n\). Since \(N=U-I\) belongs to the semisimple image algebra, nondegeneracy of its trace pairing now gives \(N=0\), a contradiction. This obstruction needs no classification of proper subgroups.
