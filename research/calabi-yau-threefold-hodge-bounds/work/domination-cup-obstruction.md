# Domination and the exterior cup obstruction

Research date: 2026-10-12. This note extends the supported-class obstruction of [separating-surface-charge.md](separating-surface-charge.md) along maps of nonzero degree. The resulting necessary condition applies to actual toric complements whose topology need not display the decomposition used to construct the obstructing classes. In particular, it applies to suitable prime hyperbolic knot exteriors.

The geometric input remains the actual real supported-class map of [toric-supported-real-lift.md](toric-supported-real-lift.md). No arbitrary knot representation is asserted to come from a degeneration, and no standard integral-affine discriminant interpretation is assumed.

## Cup invariant

Let \(M\) be a compact oriented three-manifold with nonempty boundary and let \(L\) be a finite-dimensional real local system. Define

\[
\nu(M,L)=\max\left\{
\dim U:\ U\subset H^1(M,\partial M;L),\quad
\alpha\smile_{\wedge}\beta=0\text{ for all }\alpha,\beta\in U
\right\},
\tag{1}
\]

where the product takes values in

\[
H^2(M,\partial M;\textstyle\bigwedge^2L).
\]

Here \(\smile_{\wedge}\) denotes cup product followed by exterior multiplication in the coefficient system. It is symmetric on degree-one classes: the sign from exchanging the cohomological factors cancels the sign from exchanging the coefficient factors. Thus the requirement includes self-products and is not automatic for a one-dimensional subspace.

In the geometric setting of [separating-surface-charge.md](separating-surface-charge.md), let \(L\) be the actual real character local system and set

\[
u=h^0(P,E|_P),\qquad
E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X.
\]

The same real-lift and Hodge-index proof gives the formulation

\[
\boxed{\nu(M,L)\le u+1.}
\tag{2}
\]

Indeed the supported map \(\eta:H^1(M,\partial M;L)\to H^2(X_t,\mathbb R)\) has kernel of dimension \(u\); the image of any subspace in (1) is totally isotropic for an ample Hodge-index form of signature \((1,h^{1,1}-1)\), so has dimension at most one.

For the controlled modification of [subdivided-interface-bound.md](subdivided-interface-bound.md), [boundary-section-rank.md](boundary-section-rank.md) gives

\[
\boxed{\nu(M,L)\le2b_0(P')+1\le c+1,\qquad
c=c_2(X_t)\cdot H_t.}
\tag{3}
\]

If \(P'\) is connected, the upper bound is three. These assertions concern a connected exterior; for a disconnected exterior the global supported map gives the corresponding bound on any subspace of the direct sum.

## Degree transfer

**Lemma.** Let

\[
f:(N,\partial N)\longrightarrow(M,\partial M)
\]

be a continuous map between compact connected oriented \(d\)-manifolds, of degree \(a\ne0\). For every finite-dimensional real local system \(L\) on \(M\), pullback is injective both on ordinary cohomology and on relative cohomology:

\[
\begin{aligned}
f^*&:H^k(M;L)\lhook\joinrel\longrightarrow H^k(N;f^*L),\\
f^*&:H^k(M,\partial M;L)\lhook\joinrel\longrightarrow H^k(N,\partial N;f^*L).
\end{aligned}
\tag{4}
\]

**Proof.** Twisted Poincaré–Lefschetz duality gives a perfect pairing

\[
H^k(M,\partial M;L)\times H^{d-k}(M;L^\vee)
\longrightarrow\mathbb R,
\qquad
(\alpha,\beta)\longmapsto
\langle\operatorname{ev}(\alpha\smile\beta),[M,\partial M]\rangle.
\tag{5}
\]

Given \(\alpha\ne0\), choose \(\beta\) with nonzero pairing. Naturality of cup product, coefficient evaluation, and the relative fundamental class gives

\[
\begin{aligned}
&\langle\operatorname{ev}(f^*\alpha\smile f^*\beta),[N,\partial N]\rangle\\
&\hspace{2em}=a\,
\langle\operatorname{ev}(\alpha\smile\beta),[M,\partial M]\rangle\ne0.
\end{aligned}
\tag{6}
\]

Hence \(f^*\alpha\ne0\). Reversing the ordinary and relative factors proves the other assertion. No unitarity or semisimplicity of \(L\) is required. \(\square\)

For \(d=3\), pullback also respects the exterior coefficient product. Consequently,

\[
\boxed{\nu(N,f^*L)\ge\nu(M,L).}
\tag{7}
\]

In particular, suppose that \(N\) is an actual toric exterior in the geometric setting above and that its actual character local system is isomorphic to \(f^*L\). Equations (2) and (7) imply

\[
\boxed{\nu(M,L)\le u_N+1.}
\tag{8}
\]

With the controlled original component hypotheses, the right side is at most \(2b_0(P'_N)+1\le c_N+1\). Thus an actual complement inherits obstructions from every target it dominates with compatible coefficients, even when the target's decomposing surfaces are absent from the source's JSJ decomposition.

## Hyperbolic source

Let \(J_n\) be the connected sum of \(n\) square knots, and let \(M_n\) be its exterior. Use the integral rank-three system of [transvection-knot-obstruction.md](transvection-knot-obstruction.md), with realification

\[
L_n=V_2\oplus\mathbb R.
\]

Its meridian and preferred longitude act as

\[
\rho_n(\mu)=
\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix},
\qquad
\rho_n(\lambda)=I.
\tag{9}
\]

The \(n\) square-knot pieces each contribute one independent collar class. The proof in [separating-surface-charge.md](separating-surface-charge.md) gives an \(n\)-dimensional subspace with all products zero, and hence

\[
\nu(M_n,L_n)\ge n.
\tag{10}
\]

By [Silver–Whitten, *Hyperbolic covering knots*, Theorem 2.2](https://arxiv.org/pdf/math/0503152#page=3), every knot admits a hyperbolic knot whose group surjects onto its group while preserving a meridian and longitude exactly. The hyperbolic source can have arbitrarily large volume. The paper also explicitly uses the associated proper degree-one exterior map in the proof of Theorem 2.2(iii), [p.1463](https://arxiv.org/pdf/math/0503152#page=13).

For clarity, the passage from the peripheral group homomorphism to degree one is as follows. A nontrivial knot exterior is aspherical. Realize the homomorphism by a map of exteriors and homotope its boundary restriction to the torus homeomorphism carrying the chosen meridian-longitude basis to the target basis; the compatible peripheral homomorphism permits this homotopy. The resulting map of pairs induces degree one on the boundary torus. Naturality of the boundary map on the relative fundamental class then gives degree one on the exterior. Collars make the map proper in the manifold-with-boundary sense if necessary.

Applying the theorem to \(J_n\) yields a hyperbolic knot exterior \(N_n\) and a degree-one map

\[
f_n:(N_n,\partial N_n)\longrightarrow(M_n,\partial M_n).
\]

Set \(\widetilde L_n=f_n^*L_n\). Equations (7) and (10) give

\[
\boxed{\nu(N_n,\widetilde L_n)\ge n.}
\tag{11}
\]

The coefficient system is still integral of rank three; the meridian and longitude retain (9). Since the group map is surjective, its global invariant space still has dimension one, while the boundary invariant space has dimension two. Thus the visible boundary invariant defect remains one although the cup invariant in (11) grows.

There is also a lower bound for the full twisted cohomology. The calculation in [transvection-knot-obstruction.md](transvection-knot-obstruction.md) gives \(h^2(M_n,L_n)=2n-1\), so the ordinary-cohomology part of (4) yields

\[
h^2(N_n,\widetilde L_n)\ge2n-1.
\tag{12}
\]

These are prime hyperbolic exteriors and have no nonperipheral incompressible tori. In particular, the obstruction is not confined to knot exteriors displaying connected-sum pieces. Pullbacks of the target collar classes may still be represented using higher-genus separating surfaces; (11) does not assert their absence.

## Irreducible coefficient system

The preceding example has a global trivial summand. For every \(n\ge2\), a different gluing of the same individual block representations removes this feature while retaining the obstruction.

Write

\[
A=I+e_{12},\qquad B_1=I-e_{21},\qquad
g=\begin{pmatrix}1&0&1\\0&1&0\\0&1&1\end{pmatrix}.
\]

The matrix \(g\in\operatorname{SL}_3(\mathbb Z)\) commutes with \(A\). Its conjugate

\[
B_2=gB_1g^{-1}
=\begin{pmatrix}1&0&0\\-1&0&1\\-1&-1&2\end{pmatrix}
=I+(e_2+e_3)(-e_1^*-e_2^*+e_3^*)
\tag{13}
\]

is another integral transvection. Put the original square-knot representation on the first block, its conjugate by \(g\) on the second, and the original representation on every remaining block. Each block still sends its meridian to \(A\) and its preferred longitude to the identity. Consequently these representations glue over the connected-sum decomposition to a rank-three integral local system \(\widehat L_n\) on \(M_n\).

Its image is generated by \(A,B_1,B_2\), independently of \(n\). The common invariant vector space is zero: the equations from these three transvections are

\[
v_2=0,\qquad v_1=0,\qquad -v_1-v_2+v_3=0.
\]

The common invariant covector space is also zero, since the images of their nilpotent parts span

\[
\langle e_1,e_2,e_2+e_3\rangle=\mathbb R^3.
\]

Every invariant line for a group generated by unipotent matrices is pointwise fixed. Every invariant plane has a one-dimensional trivial quotient and hence gives a nonzero invariant covector. The two vanishings therefore show that \(\widehat L_n\) is irreducible over \(\mathbb R\); the same argument works over \(\mathbb C\).

On each individual square-knot piece, the invariant space still has dimension one; on its boundary torus it has dimension two. This holds for the dual system as well. The collar argument gives

\[
\boxed{\nu(M_n,\widehat L_n)\ge n,\qquad
\nu(M_n,\widehat L_n^\vee)\ge n.}
\tag{14}
\]

Pull back by the same degree-one map \(f_n\). Surjectivity of the group map preserves the image and hence irreducibility. Thus the prime hyperbolic exterior has an irreducible integral rank-three system \(f_n^*\widehat L_n\), with the same peripheral matrices (9), such that

\[
\boxed{\nu(N_n,f_n^*\widehat L_n)\ge n,\qquad
\nu(N_n,f_n^*\widehat L_n^\vee)\ge n.}
\tag{15}
\]

Twisted Poincaré–Lefschetz duality then gives

\[
h^2(N_n,f_n^*\widehat L_n)\ge n,
\qquad
h^2(N_n,f_n^*\widehat L_n^\vee)\ge n.
\tag{16}
\]

In this irreducible version the boundary invariant defect is two, independent of \(n\). Thus eliminating globally invariant vectors and covectors does not eliminate the family. The obstruction detects growing interior cohomology even with fixed integral image group and fixed peripheral conjugacy data.

## Geometric consequence

If either \((N_n,\widetilde L_n)\) or the irreducible version \((N_n,f_n^*\widehat L_n)\) is the actual toric exterior with its actual coefficient system of a projective semistable degeneration satisfying the real-lift hypotheses, then

\[
\boxed{n\le h^0(P,E|_P)+1.}
\tag{17}
\]

Under the controlled original component hypotheses this strengthens to

\[
\boxed{n\le2b_0(P')+1\le c+1.}
\tag{18}
\]

For connected \(P'\), no member with \(n\ge4\) can occur with either coefficient system. This is an actual geometric obstruction obtained from projective Hodge index, even though the source exterior is prime and hyperbolic and its coefficient system can be irreducible.

The later natural-comparison argument in [peripheral-residue-polarization.md](peripheral-residue-polarization.md) strengthens this without any charge or connectedness assumption on \(P\). It gives \(u\le\delta=h^0(\partial M,L)-h^0(M,L)\), hence \(\nu(M,L)\le\delta+1\). Here \(\delta=1\) for the reducible systems and \(\delta=2\) for the irreducible systems, including their surjective hyperbolic pullbacks. Actual realization therefore requires \(n\le2\) and \(n\le3\), respectively. The topological constructions and the domination theorem are unchanged.

The statement does not bound the volume of the source: for fixed \(n\), Silver–Whitten allows unbounded volume while (18) is unchanged. Nor does it bound arbitrary prime-knot coefficient cohomology. The remaining problem includes representations with large twisted cohomology and small \(\nu\), as well as proving that actual geometric complements admit sufficiently informative domination targets.
