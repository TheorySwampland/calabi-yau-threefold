# A mapping torus with large negative cup index

Research date: 2026-10-12. This note realizes the large negative-definite residual in [polarized-cup-rank.md](polarized-cup-rank.md) as the actual twisted cup product of compact oriented three-manifolds. The local system is integral of rank three, has fixed finite image, and has fixed peripheral conjugacy data. Its relative cup invariant is zero, while its negative index is arbitrarily large.

The class used in the cup form is an explicitly specified ordinary cohomology class. The separate [cremona-pentagon-interface.md](cremona-pentagon-interface.md) realizes the same order-six boundary type in an actual projective local interface, including normal matching and a common ample class. The later [pentagon-polarization-obstruction.md](pentagon-polarization-obstruction.md) excludes every member with \(n\ge1\) whenever that pentagon's toric link is the actual exterior meridian. No global degeneration identifying these two constructions is asserted.

## Mapping torus

Put

\[
T=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{1}
\]

Then \(T^3=-I\), \(T^6=I\), \(T^{\mathsf T}JT=J\), and \(\det(T-I)=1\).

Let \(F_n\) be an oriented genus-\(n\) surface with one boundary component. Choose a boundary-fixing diffeomorphism such that the monodromy of the degree-one relative cohomology of its mapping torus is

\[
P_n=\bigoplus_{i=1}^n T^{-1}
\quad\text{on}\quad
H^1(F_n,\partial F_n;\mathbb Z).
\tag{2}
\]

Here the bases on each genus-one summand are symplectic, with intersection matrix \(J\). Such a diffeomorphism is obtained by taking products of two Dehn twists on the individual punctured-torus summands and extending over their boundary connected sum. The genus-one Dehn-twist generators and their boundary relation are recorded in [Baldwin, §2.1](https://arxiv.org/pdf/math/0604580#page=4). Equation (2) specifies the cohomology monodromy convention, avoiding a possible inverse arising from conventions for the geometric return map.

Write

\[
p:M_n\longrightarrow S^1
\]

for this mapping torus. Its boundary is a torus. Since \(P_n-I\) is an integral automorphism, the ordinary Wang sequence gives

\[
H^1(M_n;\mathbb Z)=\mathbb Z[p^*dt],
\qquad H^2(M_n;\mathbb Z)=0.
\tag{3}
\]

Thus \(M_n\) is an integral homology solid torus. The calculation below requires only this explicit mapping-torus construction; no covering-knot or domination theorem is used.

Let \(E_{\mathbb Z}\) be the rank-two local system pulled back from \(S^1\) with monodromy \(T\), and set

\[
L_{\mathbb Z}=E_{\mathbb Z}\oplus\mathbb Z e_3.
\tag{4}
\]

Its image is the same cyclic group of order six for every \(n\). On the boundary, the base circle acts by \(T\oplus1\) and the fibre-boundary circle acts trivially. Both the global and boundary invariant spaces of \(L\) have dimension one. In particular their invariant-space defect is zero.

Use the symplectic form \(J\) on \(E\) and the vector \(e_3\) to orient \(\det L\). Define

\[
\kappa_M=p^*[dt]\otimes e_3\in H^1(M_n;L).
\tag{5}
\]

## Relative cohomology

The relative Wang sequence has no contribution from \(H^0(F_n,\partial F_n;E)\). Restriction to a fibre therefore identifies

\[
H^1(M_n,\partial M_n;E)
\simeq
\ker(P_n\otimes T-I).
\tag{6}
\]

On the other hand, (3) and Poincaré–Lefschetz duality give

\[
H^1(M_n,\partial M_n;\mathbb R)=0.
\]

Hence

\[
V_n:=H^1(M_n,\partial M_n;L)
=H^1(M_n,\partial M_n;E).
\tag{7}
\]

For one genus-one summand, the invariant lattice of \(T^{-1}\otimes T\) has the following basis in the order \(a\otimes e_1,a\otimes e_2,b\otimes e_1,b\otimes e_2\):

\[
v=(-1,1,1,0),\qquad w=(-1,0,0,1).
\tag{8}
\]

Direct multiplication verifies invariance, and solving the two independent linear equations shows that these vectors form the full integral invariant lattice. Consequently

\[
\boxed{\dim V_n=2n.}
\tag{9}
\]

Since \(T-I\) is invertible over \(\mathbb Z\), the boundary torus is acyclic with coefficients in \(E_{\mathbb Z}\). Thus relative-to-ordinary comparison is an isomorphism in every degree for \(E\). The system is self-dual by \(J\), so duality gives

\[
h^2(M_n;L)=h^2(M_n;\wedge^2L)=2n.
\tag{10}
\]

## Cup form

Orient the mapping torus by the fibre orientation followed by the positive base direction. Consider the actual relative/ordinary cup pairing

\[
q(a,b)=
\left\langle a\smile r(b)\smile\kappa_M,
[M_n,\partial M_n]\right\rangle_{\det L},
\qquad a,b\in V_n.
\tag{11}
\]

Integration over the base, or the projection formula for its Poincaré-dual fibre, identifies (11) with the fibre intersection pairing followed by the coefficient symplectic pairing. Thus, on (6), its matrix is the restriction of

\[
\left(\bigoplus_{i=1}^nJ\right)\otimes J.
\tag{12}
\]

Both factors are alternating, so their tensor product is symmetric. Distinct genus-one summands are orthogonal. On the basis (8) a direct calculation gives

\[
q(v,v)=-2,\qquad q(v,w)=-1,\qquad q(w,w)=-2.
\]

Therefore

\[
\boxed{
q\simeq\bigoplus_{i=1}^n
\begin{pmatrix}-2&-1\\-1&-2\end{pmatrix}.
}
\tag{13}
\]

Each block has eigenvalues \(-1,-3\). In particular

\[
\boxed{n_-(q)=2n,\qquad n_+(q)=0,\qquad\operatorname{nullity}(q)=0.}
\tag{14}
\]

The basis and block calculation can be checked entirely over the integers; no numerical signature approximation is involved.

Let \(\nu(M,L)\) denote the maximal dimension of a real subspace of relative degree-one cohomology with all exterior coefficient cup products zero, as in [domination-cup-obstruction.md](domination-cup-obstruction.md). If a nonzero \(a\in V_n\) had zero self-product, pairing with \(\kappa_M\) would give \(q(a,a)=0\), contrary to (13). Hence

\[
\boxed{\nu(M_n,L)=0.}
\tag{15}
\]

Moreover the operator

\[
D_{\kappa_M}:V_n\longrightarrow H^2(M_n;\wedge^2L),
\qquad b\longmapsto r(b)\smile\kappa_M
\]

is an isomorphism by perfect duality and (13). This is a realization of the high-rank residual operator itself, rather than just a sequence of vector spaces with assigned symmetric forms.

## Necessary condition and limit

The family satisfies the cup-zero and Lorentz signature tests with a zero-dimensional realization kernel: a negative-definite \(V_n\) embeds as the negative hyperplane of a Lorentz space of dimension \(2n+1\). A nonzero linear Chern functional can annihilate this hyperplane and remain positive on a complementary positive vector. Thus the annihilator conclusion of [toric-supported-chern-annihilator.md](toric-supported-chern-annihilator.md), considered as a linear condition, does not exclude the family either.

The qualification about the kernel matters. If this precise cup form were realized by the actual supported map of a degeneration, its nondegeneracy would force

\[
u=h^0(P,E_{\mathrm{loc}}|_P)=0.
\tag{16}
\]

Any proposed completion with \(u>0\) is therefore excluded. Neither the mapping-torus construction nor the local interface below establishes (16) for an actual global positive union.

The finite-image representation preserves a positive-definite quadratic form, but this does not make its representation-scheme point unobstructed. Here \(D_{\kappa_M}\ne0\), so the ordinary coefficient cup product is nonzero. The sufficient second-order lifting condition in [polarized-cup-rank.md](polarized-cup-rank.md) consequently fails. Likewise the compact-rotation criterion in [reducible-holonomy-cup.md](reducible-holonomy-cup.md) requires semidefiniteness, which (13) satisfies; it does not bound its rank.

The meridian is finite of order six and is not a rank-one unipotent shear. Thus the standard affine-edge hypotheses of the earlier knot exclusions are absent. This is not merely an arbitrary peripheral matrix: [cremona-pentagon-interface.md](cremona-pentagon-interface.md) constructs a projective local pair with this meridian type, distinct internal toric blowdowns, matched normals, and a common ample class. That pair is not a complete semistable fibre and is not identified with the exterior \(M_n\).

The later [peripheral-residue-polarization.md](peripheral-residue-polarization.md) identifies the missing geometric restriction. A rational double surface with the stated toric meridian link forces the actual polarization's scalar meridian period to vanish. All remaining coefficient factors then lie in rank two, so the polarized form is zero. Relative-to-ordinary injectivity also forces the supported kernel to be zero, and Hodge index contradicts \(\dim V_n=2n\ge2\). Thus the candidate is excluded under this visible-meridian hypothesis; any modified completion must change the exterior comparison or another hypothesis. The construction here remains a proof that the relative cup and signature tests alone, without the actual polarization restriction, do not bound negative rank.
