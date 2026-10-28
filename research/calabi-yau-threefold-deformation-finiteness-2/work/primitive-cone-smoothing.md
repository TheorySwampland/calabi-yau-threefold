# Primitive cone smoothing and intrinsic degree

## Result

There is no uniform bound on the number of vertices, tetrahedra, or homogeneous coordinates of a smoothable projectively Gorenstein Stanley–Reisner scheme of a simplicial three-sphere. The statement remains false when the inherited polarization on its smooth fiber is required to be primitive. A general toric-boundary construction gives arbitrarily large such presentations of the single bicubic Calabi–Yau deformation class, with primitive polarization and a uniformly available ample class of cube \(18\).

This does not settle unrestricted deformation finiteness. It identifies a necessary correction to a proposed cone-smoothing bound: the invariant to bound must be intrinsic, or the smooth fiber must have Picard rank one and the inherited polarization must generate its free divisor lattice. The rank-one primitive problem survives both constructions below.

The construction, its compact algebraic smoothing, and the numerical calculations have complete arguments below and in the delegated [source note](primitive-cone-smoothing-source.md). They await any separately commissioned review. No sphere catalogue, formal Gorenstein construction alone, or topological smoothing is used.

## Universal numerical calculation

Let \(K\) be a simplicial three-sphere, put

\[
Z_K=\operatorname{Proj}\mathbb C[K],\qquad
n=f_0(K),\qquad t=f_3(K),
\]

and suppose \(Z_K\) has a flat projective smoothing with inherited hyperplane class \(L\) on a smooth fiber \(X\). Incidence and Euler identities give

\[
f_2=2t,\qquad f_1=n+t.
\]

Thus the \(h\)-vector and Hilbert polynomial are

\[
h(K)=(1,n-4,t-2n+6,n-4,1),
\]

\[
P_{Z_K}(k)=\frac{t}{6}k^3+
\left(n-\frac t6\right)k.
\tag{1}
\]

The sphere condition makes the Stanley–Reisner ring Cohen–Macaulay and Gorenstein with \(a=0\). Consequently \(Z_K\) has trivial dualizing sheaf and \(H^1(\mathcal O_{Z_K})=H^2(\mathcal O_{Z_K})=0\). These cohomology identifications are also given by Altmann–Christophersen, [Theorem 2.2](https://arxiv.org/pdf/0901.2502). A sufficiently nearby smooth fiber is a strict Calabi–Yau: semicontinuity gives the two vanishings; \(\chi(\mathcal O)=0\) gives \(h^3(\mathcal O)=1\); the relative dualizing line bundle and its section then trivialize near the central fiber. Here the Gorenstein locus is open in the flat family, and properness allows the neighborhood of the base to be shrunk.

Comparing (1) with Riemann–Roch on \(X\) yields the exact identities

\[
L^3=t,\qquad c_2(X)\cdot L=12n-2t.
\tag{2}
\]

In particular, nonnegativity of \(c_2(X)\cdot L\) gives \(t\leq6n\). It gives no bound on either integer. The \(h\)-vector contains no Picard-rank or polarization-saturation condition.

There is a small arithmetic check: if \(L=rA\) in the free numerical divisor lattice, then

\[
r^3\mid t,\qquad r\mid(12n-2t).
\tag{3}
\]

For example, cube-free \(t\) forces numerical primitivity. This check neither produces a smoothing nor establishes Picard rank one; it is only a necessary divisibility condition.

## Compatible smoothing transfer

The constructions below use an actual Gröbner degeneration after an embedded smoothing. This distinction makes the passage to one smoothing curve rigorous even if the intermediate singular scheme belongs to several Hilbert components.

**Lemma.** Let \(h(u)\) be an algebraic curve in a fixed Hilbert scheme, with \(h(0)=[D]\) and smooth general fiber. Suppose a diagonal one-parameter subgroup \(\lambda(t)\) gives a Gröbner limit

\[
\lim_{t\to0}\lambda(t)[D]=[Z].
\]

Then \(Z\) has a flat projective smoothing whose general fibers are projective transforms of fibers of \(h\).

**Proof.** Use an equivariant Plücker embedding of the Hilbert scheme. Near \(u=0\), choose homogeneous coordinate representatives \(p_i(u)\) regular at zero and not all zero there. Write \(w_i\) for their integer weights under \(\lambda\), and choose

\[
N>\max_iw_i-\min_iw_i.
\]

The coordinates of \(\lambda(t)h(t^N)\) are \(t^{w_i}p_i(t^N)\). Every term vanishing at \(u=0\) has at least \(N\) additional powers of \(t\), so it cannot alter the minimum-weight nonzero constant terms. Hence

\[
\lim_{t\to0}\lambda(t)h(t^N)=[Z].
\tag{4}
\]

This curve extends across zero in the projective Hilbert scheme. Pull back its universal family and remove other singular parameter values. The result is the required flat projective smoothing. For an arbitrary algebraic base curve, make the local-parameter base change and normalize; the same valuation argument applies. ∎

Thus the proof uses the diagonal orbit producing the second degeneration. It does not identify arbitrary deformation paths through \(D\), and it does not infer smoothability from a formal tangent vector.

## Unbounded size in Picard rank one

Brun–Römer's [edgewise-subdivision theorem](https://arxiv.org/pdf/math/0401292v3), Theorem 4.11 and Corollary 6.5, makes \(\mathbb C[\operatorname{esd}_rK]\) an initial algebra of the \(r\)-th Veronese ring of \(\mathbb C[K]\). Applying the lemma after taking the Veronese of a projective smoothing proves the following general preservation statement:

\[
Z_K\text{ smooths to }(X,L)
\quad\Longrightarrow\quad
Z_{\operatorname{esd}_rK}\text{ smooths to }(X',rL')
\]

for fibers \((X',L')\) in that original polarized family.

Take \(K=\partial\Delta^4\). Its projective scheme is the union of the five coordinate hyperplanes in \(\mathbb P^4\), smoothed by a general quintic pencil. The resulting smooth fibers are quintic threefolds. If \(H\) is their primitive hyperplane class, then

\[
\operatorname{Pic}(X)=\mathbb ZH,\qquad
H^3=5,\qquad c_2(X)H=50.
\]

For every \(r\geq1\), the subdivision therefore gives an actual compact smoothing with

\[
n_r=\frac{5r^3+25r}{6},\qquad
t_r=5r^3,\qquad L_r=rH.
\tag{5}
\]

The smooth fiber has Picard rank one, but the supplied polarization has divisibility \(r\). Its intrinsic primitive cube remains \(5\). This disproves a bound that assumes only Picard rank one and overlooks primitivity. It makes no assertion about other smoothing components of the same central scheme.

## Unbounded size with primitive polarization

There is also a global construction retaining primitivity, rather than scaling one class. Put

\[
V=\mathbb P^2\times\mathbb P^2,\qquad
D=\{x_0x_1x_2y_0y_1y_2=0\},\qquad
L_m=\mathcal O_V(m,1),\quad m\geq1.
\]

The toric boundary \(D\) is anticanonical. A general pencil through it smooths to a bicubic \(X\in|\mathcal O_V(3,3)|\). Adjunction and the divisor sequence show that \(X\) is a strict projective Calabi–Yau threefold. Künneth gives

\[
H^1(V,\mathcal O_V(km-3,k-3))=0
\]

for every \(k\), so restriction realizes the entire pencil by the section rings of \(L_m\) in one fixed projective space for each \(m\).

The polytope of \(L_m\) is \(P_m=m\Delta_2\times\Delta_2\). Its boundary section ring is exactly \(R(D,L_m)\): a monomial survives on \(D\) precisely when at least one of its six exponents is zero. Multiplication vanishes precisely when the sum enters the interior of the dilated polytope. This gives the toric face ring of \(\partial P_m\), with the correct multiplication.

In cumulative lattice coordinates, \(P_m\) has inequalities

\[
0\leq u_1\leq u_2\leq m,
\qquad 0\leq v_1\leq v_2\leq1.
\]

It is a type-A alcoved polytope. Lam–Postnikov's [regular unimodular alcove triangulation](https://arxiv.org/pdf/math/0501246v2), §2.3 and Theorem 3.1, restricts compatibly to its boundary. Let \(K_m\) denote that triangulated boundary, a simplicial three-sphere. Brun–Römer, Corollary 5.7, Theorem 5.11 and Proposition 5.13, give the exact squarefree initial algebra \(\mathbb C[K_m]\); unimodularity supplies the requisite saturated semigroups. The [source note](primitive-cone-smoothing-source.md#a-global-toric-boundary-mechanism-retains-primitivity) records the hypotheses in detail. Applying (4) to this initial degeneration and the embedded bicubic pencil supplies a single algebraic smoothing curve with central fiber \(Z_{K_m}\) and general fiber a smooth bicubic.

Let \(A,B\) be the restrictions of the two ambient hyperplane classes. The ample-divisor Lefschetz theorem gives

\[
\operatorname{Pic}(X)=\mathbb ZA\oplus\mathbb ZB.
\]

Thus \(H_m=mA+B\) is primitive for every \(m\). Using

\[
A^*(V)=\mathbb Z[A,B]/(A^3,B^3),\qquad [X]=3A+3B,
\]

one obtains

\[
\begin{aligned}
H_m^3&=9m(m+1),\\
c_2(X)\cdot H_m&=36(m+1),\\
f_0(K_m)&=3\binom{m+2}{2},\\
f_3(K_m)&=9m(m+1).
\end{aligned}
\tag{6}
\]

Every lattice point of \(P_m\) lies on its boundary, because the second simplex has only its three lattice vertices; this explains the vertex formula directly. Formula (2) independently gives the same Chern pairing.

All smooth fibers lie in the bicubic deformation class. The smooth locus in \(|\mathcal O_V(3,3)|\) is connected and carries the required smooth projective family. Moreover \(A+B\) is always very ample and

\[
(A+B)^3=18,
\qquad\eta(X)\leq18.
\tag{7}
\]

Thus (6) proves unbounded smoothable Stanley–Reisner size with a primitive supplied polarization, while (7) excludes intrinsic minimum-degree growth in this construction. The rays \(mA+B\) approach the nef boundary ray \(A\), with \(A^3=0\). Their growth comes from moving toward a fibration class inside one fixed divisor lattice.

## Integral specialization

The central scheme itself cannot certify either generic Picard rank or generic primitivity. There is a direct integral statement.

**Proposition.** For any simplicial three-sphere \(K\),

\[
H^2(Z_K,\mathbb Z)=\mathbb Z\,c_1(\mathcal O_{Z_K}(1)),
\qquad
\operatorname{Pic}(Z_K)=\mathbb Z[\mathcal O_{Z_K}(1)].
\tag{8}
\]

**Proof.** Cover \(Z_K\) by its closed coordinate components, one \(\mathbb P^3\) for each tetrahedron. Nonempty multiple intersections are coordinate projective spaces. The augmented intersection complex resolves the constant sheaf: at any stalk it is the augmented cochain complex of the simplex of components containing that point. Its spectral sequence has

\[
E_1^{p,q}=\bigoplus_{i_0<\cdots<i_p}
H^q(P_{i_0}\cap\cdots\cap P_{i_p},\mathbb Z).
\]

The \(q=0\) row is the cochain complex of the facet nerve. The nerve lemma identifies its homotopy type with \(K\simeq S^3\), so \(E_2^{2,0}=0\). All odd cohomology of the intersections vanishes. The kernel defining \(E_2^{0,2}\) consists of component degrees that agree whenever components meet in positive dimension. Connectivity through common triangular faces makes this kernel the diagonal \(\mathbb Z\). The actual class \(c_1(\mathcal O(1))\) maps to its generator, so the only possible outgoing differential, \(d_3\), vanishes. These are all terms of total degree two, proving the cohomology assertion. Finally \(H^1(\mathcal O)=H^2(\mathcal O)=0\), the analytic exponential sequence, and GAGA identify the Picard group with this integral cohomology group. ∎

In (5), specialization therefore sends the generator of (8) to \(rH\). Its image has index \(r\) in the smooth fiber's Picard lattice. In (6), it sends the generator to the primitive vector \(mA+B\), while the smooth fiber gains another independent divisor class. Both behaviors occur despite the identical rank-one central Picard group.

Equivalently, the specialization sequence detects unbounded integral information invisible to central primitivity. For the quintic construction, the nearby/vanishing-cycle triangle gives an injection

\[
\operatorname{coker}\!\left[
H^2(Z_{K_r},\mathbb Z)\longrightarrow H^2(X_r,\mathbb Z)
\right]
\simeq\mathbb Z/r
\ \hookrightarrow\
\mathbb H^2(Z_{K_r},R\Phi\mathbb Z).
\tag{9}
\]

The smooth deformation class is fixed while this torsion subgroup grows. Consequently central line-bundle primitivity, rational cohomology, or a fixed underlying smooth deformation class does not bound the integral saturation defect of a singular presentation. The local formal root-lifting statement in [fixed-index-extension](fixed-index-extension.md#root-and-affine-cover) concerns a different situation: a chosen central root must already exist.

## Scope of a uniform obstruction

There are genuine general exclusions. Altmann–Christophersen, [Corollary 5.8](https://arxiv.org/pdf/0901.2502), show that \(Z_K\) is rigid whenever \(K\) is a three-sphere and every edge has valency at least five. Their cotangent formulas explain this by the absence of degree-zero deformation terms. This is a uniform combinatorial condition; it does not bound smoothable size, as (5) and (6) show.

Likewise, vanishing of a cotangent obstruction module supplies a smooth deformation base but requires a smoothing direction and an actual nonsingular fiber. The [associahedral vanishing theorem](https://arxiv.org/pdf/1102.4521v2) does not yield a size-growing collection of three-spheres: its index also raises the sphere dimension. An affine stellar-subdivision deformation that changes a monomial \(x_b\) to \(x_b-tx_v\), as in Altmann–Christophersen's [early preprint, Theorem 4.4.1](https://arxiv.org/pdf/math/0006139v2), is generally nonhomogeneous in the standard grading; an affine smoothing obtained this way is not automatically a compact projective smoothing of the associated threefold.

The [fixed-index extension calculation](fixed-index-extension.md) already isolates the correct remaining issue for rank one: primitive degree can hypothetically grow while all obstruction equations have bounded order and their number grows. The present result supplies a complementary global failure mechanism. Even actual compact smoothability and a primitive hyperplane bundle do not control presentation size in higher Picard rank; even Picard rank one does not control it unless the generic bundle is primitive.

No primitive Picard-rank-one family with unbounded cube, no family with unbounded intrinsic deformation invariant, and no uniform obstruction to all large primitive rank-one smoothings is obtained here. A useful next theorem would have to address that specific smooth locus or select a small ample class intrinsically. Bounding every supplied primitive Stanley–Reisner presentation is a false intermediate target.

There is a separate coverage issue: no theorem used here says that every strict projective Calabi–Yau threefold has a Stanley–Reisner three-sphere degeneration preserving a chosen primitive polarization. The fixed-index canonical-surface presentation does not supply such a degeneration. Even a future size bound for the correct rank-one primitive Stanley–Reisner class would need a coverage argument before it could address all rank-one threefolds.
