# Twisted complement reduction

Research date: 2026-10-12. This note expresses the remaining toric local-system term through the group cohomology of a three-manifold exterior. It gives exact Fox-matrix and twisted Alexander-module formulas, and conditional bounds by fundamental-group rank or tunnel number. These are deductions here, without independent review. No bound for those knotting invariants in terms of the Calabi–Yau Chern charge is proved.

## Result

Let \(K\) be a closed connected orientable PL three-manifold, let \(A\subsetneq K\) be a nonempty finite subcomplex, and let

\[
M=K\setminus\operatorname{int}N(A)=\coprod_{a=1}^{k}M_a
\]

be the exterior of a closed regular neighborhood. Let \(L\) be a complex local system of rank \(r\) on \(M\), with representation \(\rho_a\) on each component. Write

\[
\nu(\rho_a)=\dim_{\mathbb C}Z^1\bigl(\pi_1(M_a),\mathbb C^r_{\rho_a}\bigr),
\]

where \(Z^1\) is the space of crossed homomorphisms, before quotienting by coboundaries. Then

\[
\boxed{
h^2(M,L)=\sum_{a=1}^{k}\nu(\rho_a)+r\bigl(\chi(A)-k\bigr).
}
\tag{1}
\]

The crossed-homomorphism dimension is exactly the nullity of the evaluated Fox relation matrix for any finite presentation of the complement group. Thus (1) is an exact representation invariant, not an estimate involving the number of simplices in an arbitrary triangulation.

Let \(d_a\) be the minimum number of generators of \(\pi_1(M_a)\). Evaluation on generators gives

\[
\boxed{
h^2(M,L)\le r\left(\sum_a d_a+\chi(A)-k\right).
}
\tag{2}
\]

If \(K=S^3\), or more generally an orientable rational homology three-sphere, Alexander duality rewrites these formulas as

\[
\boxed{
\begin{aligned}
h^2(M,L)&=\sum_a\nu(\rho_a)+r\bigl(b_0(A)-b_1(A)-1\bigr),\\
h^2(M,L)&\le r\left(\sum_a d_a+b_0(A)-b_1(A)-1\right).
\end{aligned}}
\tag{3}
\]

All Betti numbers in this note use complex coefficients. In particular the rational-homology-sphere version applies when \(K\) has finite fundamental group. The assumption that \(K\) is an orientable PL three-manifold remains necessary for this formulation; finite fundamental group of an arbitrary complex is not a substitute.

For a connected graph \(A\subset S^3\), let \(\beta=b_1(A)\), and let \(t(A)\) be its tunnel number, defined below. Its exterior is connected, and

\[
\boxed{
h^2(M,L)\le r\bigl(d(\pi_1M)-\beta\bigr)
\le r\,t(A).
}
\tag{4}
\]

The two local systems in the Calabi–Yau localization formula, \(L\) and \(\bigwedge^2L\), both have rank three. Hence each remaining correction is at most \(3t(A)\) in this graph case. The theorem does not bound \(t(A)\) from the abstract number of vertices or edges.

## Geometric reduction

Use the controlled semistable modification of [subdivided-interface-bound.md](subdivided-interface-bound.md). Let \(K\) be its full dual complex, let \(A=K_{P'}\) be the full subcomplex on non-toric vertices, and let \(K_{Z'}\) be the full subcomplex on the remaining toric vertices. Assume that the applicable dual-complex theorem identifies \(K\) with a closed orientable PL three-manifold, for example \(S^3\) in the simply connected maximal-degeneration setting.

There is a deformation retraction

\[
|K|\setminus|A|\simeq |K_{Z'}|.
\tag{5}
\]

On each simplex, a point outside \(A\) has positive total barycentric weight on the toric vertices. Renormalize those weights and decrease all non-toric weights to zero. These maps agree on common faces and give (5), including when connected intersection strata are counted as distinct cells. The exterior of a regular neighborhood of \(A\) has the same homotopy type. Thus the local system on \(K_{Z'}\) transfers to \(M\), and its cohomology is exactly the cohomology considered in (1).

If \(A\) is empty or all of \(K\), this exterior formulation is unnecessary and should be treated separately. The claims below concern the stated nonempty proper case.

## Euler identity

Every component \(M_a\) has nonempty boundary. Poincaré–Lefschetz duality with local coefficients implies \(H^3(M_a,L)=0\): the corresponding relative degree-zero homology vanishes because the boundary meets the connected component. The duality and local-coefficient conventions are standard; see [Hatcher, *Algebraic Topology*, Sections 3.3 and 3.H](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf).

Cellular cochains with a rank-\(r\) local system have dimension \(r\) times the number of cells. Therefore

\[
h^0(M_a,L)-h^1(M_a,L)+h^2(M_a,L)=r\chi(M_a).
\tag{6}
\]

The neighborhood \(N(A)\) retracts onto \(A\). Doubling a compact orientable three-manifold shows that \(\chi(\partial N(A))=2\chi(N(A))\). Since \(\chi(K)=0\), additivity across the common boundary gives

\[
\chi(M)=\chi(N(A))=\chi(A).
\tag{7}
\]

No assumption on \(\pi_1(K)\) is needed in (6)–(7).

For a rational homology three-sphere, Alexander duality gives \(k=b_2(A)+1\). Also \(b_3(A)=0\), since \(A\) is a proper subcomplex of the connected closed three-manifold. Consequently

\[
\chi(A)-k=b_0(A)-b_1(A)-1,
\]

which accounts for the cancellation of \(b_2(A)\) in (3).

## Fox nullity

Fix one connected component and write \(G=\pi_1(M_a)\), \(V=\mathbb C^r\), and

\[
G=\langle x_1,\ldots,x_n\mid R_1,\ldots,R_m\rangle.
\]

Use the left-module convention, so a crossed homomorphism satisfies

\[
z(gh)=z(g)+\rho(g)z(h).
\]

It is determined by \(u_i=z(x_i)\). The relations impose exactly the linear equations

\[
\sum_{i=1}^{n}
\rho\!\left(\frac{\partial R_j}{\partial x_i}\right)u_i=0,
\qquad 1\le j\le m.
\tag{8}
\]

Here the representation is extended linearly to the group ring. The Fox derivative rule and its fundamental identity are given in [Wada, *Twisted Alexander polynomial for finitely presentable groups*, Section 2, pp.242–243](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wada.pdf#page=2). Applying the crossed-homomorphism identity inductively to a word proves (8) directly.

Let \(J_\rho:V^n\to V^m\) be the block matrix in (8). Then

\[
\nu(\rho)=\dim\ker J_\rho.
\tag{9}
\]

Principal crossed homomorphisms are \(z_v(g)=(\rho(g)-I)v\). Their space has dimension \(r-h^0(M_a,L)\). Degree-one cohomology depends only on the fundamental group and its module, regardless of whether \(M_a\) is aspherical. Hence

\[
h^1(M_a,L)=\nu(\rho)-r+h^0(M_a,L).
\tag{10}
\]

Substitution in (6), followed by summing over components, proves (1). This also shows why the invariant-section term cancels: it occurs once in principal crossed homomorphisms and once in the twisted Euler identity.

Although the size of \(J_\rho\) depends on the presentation, its nullity in (9) does not. Adding generators and relations may enlarge the matrix without changing the vector space of crossed homomorphisms. Thus controlling the nullity is weaker than controlling the size of a particular knot diagram or group presentation.

Evaluation of a crossed homomorphism on any generating set of size \(d_a\) is injective into \(V^{d_a}\). This proves \(\nu(\rho_a)\le rd_a\), hence (2). Neither relation lengths nor matrix entries are needed for that bound.

For a spatial graph one may replace \(d_a\) by the minimum number of meridians that generate the complement group, when using such a presentation. This means generation as a group, not normal generation. In particular, the fact that one knot meridian normally generates a knot group does not supply a one-generator bound in (2).

## Heegaard bound

Choose a Heegaard splitting of each \(M_a\) in which all boundary components lie on one compression-body side and the other side is a handlebody of genus \(g_a\). Spherical boundary components can first be capped by balls and then restored; this does not change the fundamental group or the required genus. For a closed capped manifold, use its ordinary Heegaard splitting.

The inclusion of the genus-\(g_a\) handlebody induces a surjection on fundamental groups: attaching the opposite compression body, read from its positive boundary, adds only relations and three-handles. Thus \(d_a\le g_a\), and (2) gives

\[
\boxed{
h^2(M,L)\le r\left(\sum_a g_a+\chi(A)-k\right).
}
\tag{11}
\]

When there are several nonspherical boundary components, \(g_a\) here is the genus with the stated placement of all boundary on one side, rather than a minimum over arbitrary boundary partitions. This avoids conflating two different Heegaard conventions. Compression bodies and boundary partitions are described in [Kobayashi–Rieck, *On the growth rate of tunnel number of knots*, Section 2.1](https://arxiv.org/html/math/0402025#S2.SS1).

For a connected graph \(A\subset S^3\), its regular neighborhood is a handlebody of genus \(\beta=b_1(A)\). Define \(t(A)\) as the minimum number of disjoint properly embedded arcs in its exterior that must be added to this neighborhood to make the new exterior a handlebody. A system of \(t\) such arcs gives a Heegaard splitting of the original exterior of genus \(\beta+t\). Conversely, the one-handles of a compression body with negative boundary of genus \(\beta\) and positive boundary of genus \(g\) give \(g-\beta\) such arcs. Therefore

\[
t(A)=g(M)-\beta.
\tag{12}
\]

Its boundary is connected, so no boundary-partition ambiguity arises. In the knot case \(\beta=1\), this is the usual identity \(t(K)=g(E(K))-1\); see [Kobayashi–Rieck, Section 2.2](https://arxiv.org/html/math/0402025#S2.SS2). Combining (3), \(d(\pi_1M)\le g(M)\), and (12) proves (4).

## Alexander module

There is a finer specialization when \(M\) is a knot exterior and \(\epsilon:\pi_1M\to\mathbb Z\) is its abelianization. Put \(R=\mathbb C[t,t^{-1}]\). Form the homological twisted Alexander module

\[
\mathcal A_i=
H_i\left(M;R\otimes_{\mathbb C}V_{\rho^\vee}\right),
\]

using the coefficient action \(g\mapsto t^{\epsilon(g)}\rho^\vee(g)\). The dual representation is included because finite-dimensional homology with dual coefficients is dual to cohomology with the original coefficients. Twisted Alexander modules and their group-ring matrices are the homological version of the construction in [Wada, Section 3](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wada.pdf#page=3).

Let \(f\) be the free \(R\)-rank of \(\mathcal A_1\). Write its torsion part in primary cyclic form, and let \(z\) be the number of its nonzero \((t-1)\)-primary summands, counting each summand once regardless of its exponent. Then

\[
\boxed{h^2(M,L_\rho)=f+z.}
\tag{13}
\]

To prove this, use a finite two-dimensional spine of the compact knot exterior. Its twisted chain complex consists of free \(R\)-modules. The module \(\mathcal A_2\) is a submodule of a free module, hence is free. Over \(\mathbb C(t)\), degree-zero homology vanishes because \(t\rho^\vee(\mu)-I\) is invertible for a meridian \(\mu\). The Euler characteristic is zero, so \(\operatorname{rank}_R\mathcal A_2=\operatorname{rank}_R\mathcal A_1=f\). The universal-coefficient exact sequence for specialization at \(t=1\) is

\[
0\longrightarrow\mathcal A_2\otimes_R R/(t-1)
\longrightarrow H_2(M,V_{\rho^\vee})
\longrightarrow
\operatorname{Tor}_1^R(\mathcal A_1,R/(t-1))
\longrightarrow0.
\]

The outer dimensions are \(f\) and \(z\), proving (13). In particular, if \(\mathcal A_1\) is torsion with nonzero order polynomial \(\Delta_1\), then

\[
h^2(M,L_\rho)=z
\le\operatorname{ord}_{t=1}\Delta_1.
\tag{14}
\]

If \(\Delta_1(1)\ne0\), the correction vanishes. The order in (14) is the order of the first homological module. A torsion quotient that divides by a degree-zero Alexander factor may cancel zeros at \(t=1\), so such a quotient cannot be substituted without separately restoring that factor. If \(\mathcal A_1\) has a free part, (13) remains valid while the torsion-polynomial criterion alone does not apply.

## Calabi–Yau consequence

Retain all geometric and polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md), and assume its full dual complex is the PL three-manifold used above. Put

\[
\begin{aligned}
M(c)&=4c+\binom{4c}{2}+\tfrac14\binom{4c}{3},\\
C_1(c)&=3c+3M(c),\\
C_2(c)&=\tfrac12(c^2+9c)+3M(c).
\end{aligned}
\]

The established interface bound and toric localization give

\[
\begin{aligned}
h^{1,1}(X_t)&\le C_1(c)+h^2(M,\bigwedge^2L),\\
h^{2,1}(X_t)&\le C_2(c)+h^2(M,L).
\end{aligned}
\tag{15}
\]

Here \(M\) denotes the exterior, while \(M(c)\) is the polynomial retained from the subdivision note. Each local system in (15) has rank three, so (2), (3), or (11) applies to it independently; no self-duality assumption is needed.

For instance, when the positive subcomplex is a connected graph in \(S^3\),

\[
\boxed{
h^{1,1}(X_t)\le C_1(c)+3t(A),\qquad
h^{2,1}(X_t)\le C_2(c)+3t(A).
}
\tag{16}
\]

More generally, a bound for the sum of complement-group generator ranks supplies a bound through (3). Since the modified positive complex has at most \(3c\) vertices, the nonnegative term \(b_0(A)\) in that formula is already bounded by \(3c\); the negative \(b_1(A)\) term only improves the estimate. An alternative, weaker geometric requirement is to bound the two actual Fox nullities in (1), rather than all representations or the size of a group presentation.

These reductions are independent of the original toric fans. They do not bound the complement-group rank, tunnel number, or relevant Alexander nullity by the charge. Finite fundamental group of the full dual complex also does not imply finite fundamental group of its exterior. However, [localization-rank-obstruction.md](localization-rank-obstruction.md), sharpened by [boundary-section-rank.md](boundary-section-rank.md), rules out unrestricted cancellation by the interface maps in this component class: writing \(T_1=h^2(M,\bigwedge^2L)\) and \(T_2=h^2(M,L)\), it proves \(T_p-c\le h^{p,1}(X_t)\le T_p+C_p(c)\). The first connecting map has rank \(h^0(P',F_p|_{P'})\le2b_0(P')\le c\), and the second acts on the positive-union contribution. Thus an actual unbounded twisted contribution at fixed charge would force unbounded Hodge numbers; geometric control of the actual complement data remains necessary.

The companion [transvection-knot-obstruction.md](transvection-knot-obstruction.md) shows why peripheral monodromy data alone are insufficient: its connected sums of \(n\) square knots have fixed rank-three integral representation image, fixed primitive unipotent meridian, and identity longitude, while both relevant degree-two groups have dimension \(2n-1\). Those topological calculations remain valid. The split representations fail the additional longitudinal translation condition for a closed standard affine edge by [affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md); applying that exclusion requires identifying the positive circle with that specific affine local model.

There is also a restriction that does not require the standard-edge identification. The rational supported-class and cup comparison in [toric-supported-real-lift.md](toric-supported-real-lift.md), applied to the separating tori in [separating-surface-charge.md](separating-surface-charge.md), implies \(n\le2b_0(P')+1\le c+1\) if those square-knot exteriors with exactly those local systems are the actual toric complement data in the controlled component class. More generally, the same bound holds for the sum of peripheral invariant-section defects over the specified disjoint interior pieces. If \(P'\) is connected, then \(n\le3\). This excludes their unbounded realization at fixed charge, while leaving (1)–(16) unchanged as topological formulas and conditional upper bounds. It does not provide a general bound for the Fox nullity or tunnel number.
