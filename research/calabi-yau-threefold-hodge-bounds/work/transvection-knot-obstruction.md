# Transvection knot obstruction

Research date: 2026-10-12. This note gives a topological obstruction to bounding the remaining toric local-system term using only the size of the positive graph and its peripheral monodromy matrices. It constructs actual knot exteriors and integral local systems, not Calabi–Yau degenerations. The later affine and polarized geometric restrictions are recorded at the end: these split representations fail the standard affine-edge model, and their unbounded realization at fixed charge is excluded in the controlled component class.

The examples have fixed monodromy image, a fixed primitive integral transvection around the meridian, and identity monodromy around the preferred longitude. Both rank-three exterior-power terms relevant to logarithmic Hodge localization nevertheless grow without bound.

## Result

For every integer \(n\ge1\), let \(J_n\subset S^3\) be the connected sum of \(n\) square knots, and let

\[
M_n=S^3\setminus\operatorname{int}\nu(J_n)
\]

be its compact exterior. There is a rank-three integral local system \(L_n\) with monodromy in \(\operatorname{SL}_3(\mathbf Z)\) such that

\[
\boxed{
\begin{aligned}
\rho_n(\mu)&=
\begin{pmatrix}
1&1&0\\0&1&0\\0&0&1
\end{pmatrix},\\
\rho_n(\lambda)&=I_3,\\
h^2(M_n,L_n)&=h^2(M_n,\bigwedge^2L_n)=2n-1.
\end{aligned}}
\tag{1}
\]

Here \(\mu,\lambda\) are a meridian and the preferred zero-framed longitude. The image of every \(\rho_n\) is the same embedded copy of \(\operatorname{SL}_2(\mathbf Z)\). Each meridian is conjugate to the displayed primitive rank-one unipotent matrix. Moreover

\[
L_n=V_n\oplus\mathbf Z,\qquad
\bigwedge^2L_n\simeq L_n
\tag{2}
\]

as integral local systems, where \(V_n\) has rank two and preserves its standard unimodular alternating form.

Thus fixing the rank, integral volume form, monodromy image, peripheral matrices, and a split trivial quotient does not bound either of the two degree-two local-system groups in the degeneration problem.

## Knot presentation

The square knot is the connected sum of a right-handed and a left-handed trefoil. The trefoil group and the meridian-longitude formulas used below are recorded in [Tuffley, *Generalised knot groups distinguish the square and granny knots*, §2.2, pp. 4–5](https://arxiv.org/pdf/0706.1807#page=4). In that presentation the square-knot group is

\[
\langle a,b_1,b_2
\mid ab_1a=b_1ab_1,\ ab_2a=b_2ab_2\rangle,
\]

with meridian \(a\) and zero-framed longitude

\[
(b_1a)^3(b_2a)^{-3}.
\]

Connected sum amalgamates the meridians, and its preferred longitude is the product of the factor longitudes. Therefore

\[
\pi_1(M_n)=
\left\langle a,b_1,\ldots,b_{2n}
\ \middle|\
ab_ia=b_iab_i\quad(1\le i\le2n)
\right\rangle,
\tag{3}
\]

and one may take

\[
\mu=a,\qquad
\lambda=\prod_{j=1}^n
(b_{2j-1}a)^3(b_{2j}a)^{-3}.
\tag{4}
\]

The opposite chiralities are useful here: they cancel the longitude matrices exactly, rather than merely making those matrices unipotent.

## Fixed representation

Put

\[
A=
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
B=
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\tag{5}
\]

They satisfy

\[
ABA=BAB=
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

Consequently

\[
\sigma_n(a)=A,\qquad \sigma_n(b_i)=B
\tag{6}
\]

defines a representation of (3) into \(\operatorname{SL}_2(\mathbf Z)\). The two elementary matrices \(A,B\) generate \(\operatorname{SL}_2(\mathbf Z)\), so the image is independent of \(n\).

Since the two matrices assigned to \(b_{2j-1}\) and \(b_{2j}\) are identical, each factor of the longitude in (4) has image

\[
(BA)^3(BA)^{-3}=I_2.
\]

Define

\[
\rho_n=\sigma_n\oplus1.
\tag{7}
\]

This proves the peripheral assertions in (1). In particular \(\rho_n(\mu)-I_3\) has rank one, square zero, and primitive integral entries. All oriented meridians of a knot are conjugate in its knot group, so this condition holds along the entire knot.

The standard alternating form identifies the rank-two representation with its dual, and \(\bigwedge^2V_n\simeq\mathbf Z\). Expanding the exterior square of (7) proves (2).

## Cohomology calculation

Work over \(\mathbf C\). Degree-one cohomology of a connected space with local coefficients depends only on its fundamental group and is the space of crossed homomorphisms modulo principal crossed homomorphisms. This permits a direct computation from (3), without assuming that a chosen presentation complex is a model of the whole knot exterior.

Let \(z\) be a crossed homomorphism for \(\sigma_n\), using

\[
z(gh)=z(g)+\sigma_n(g)z(h).
\]

Write

\[
u=z(a)=\binom{x}{y},\qquad
v_i=z(b_i)=\binom{s_i}{t_i}.
\]

The relation \(ab_ia=b_iab_i\) imposes

\[
(I+AB-B)u+(A-I-BA)v_i=0.
\tag{8}
\]

The two coefficient matrices are

\[
I+AB-B=
\begin{pmatrix}0&1\\0&1\end{pmatrix},
\qquad
A-I-BA=
\begin{pmatrix}-1&0\\1&0\end{pmatrix}.
\]

Thus (8) is equivalent to

\[
y-s_i=0,\qquad y+s_i=0,
\]

or \(y=s_i=0\). The variables \(x,t_1,\ldots,t_{2n}\) are free. Hence

\[
\dim Z^1(\pi_1M_n,V_n)=2n+1.
\tag{9}
\]

The fixed spaces of \(A\) and \(B\) are distinct lines, so their common fixed space is zero. Principal crossed homomorphisms therefore have dimension two, and

\[
h^0(M_n,V_n)=0,\qquad
h^1(M_n,V_n)=2n-1.
\tag{10}
\]

A knot exterior has Euler characteristic zero. For any rank-\(r\) local system on a finite cell complex, its Euler characteristic is \(r\) times the ordinary Euler characteristic. Also \(H^3(M_n,V_n)=0\): by Poincaré–Lefschetz duality it is dual to \(H^0(M_n,\partial M_n;V_n^\vee)\), whose locally constant sections vanish because the boundary is nonempty and \(M_n\) is connected. Equations (10) therefore give

\[
h^2(M_n,V_n)=2n-1.
\tag{11}
\]

Ordinary knot-exterior cohomology has dimensions \(1,1,0,0\) in degrees \(0,1,2,3\). Adding the trivial summand yields

\[
\bigl(h^0,h^1,h^2,h^3\bigr)(M_n,L_n)
=(1,2n,2n-1,0).
\tag{12}
\]

Together with (2), this proves the remaining assertions of (1).

For the rank-three coefficient system, the crossed-homomorphism nullity is \(2n+2\): it is the value in (9) plus the one-dimensional ordinary character space. Accordingly \(h^2=(2n+2)-3\), which is exactly the graph-complement formula when the positive graph is one circle.

## Meaning for the degeneration route

The full ambient space in this example is \(S^3\), so its fundamental group is trivial. The removed locus is always an embedded circle, with one connected component and one cycle. Its regular neighborhood is always a solid torus. The growing datum is the embedding of that circle together with the resulting representation cohomology of its complement.

This can also be phrased with a bounded triangulation of the removed subcomplex. Fix a triangulated solid torus with its core as a fixed finite subcomplex. For each knot exterior, choose a triangulation extending the boundary triangulation under the gluing map, and glue in that solid torus. This gives a PL triangulation of \(S^3\) containing the core with the same finite triangulation for every \(n\). The complexity is carried by the exterior; the number of cells in the core is fixed.

Thus the following topological inputs, even together, do not suffice to bound the toric correction:

* A simply connected full dual space homeomorphic to \(S^3\).
* A bounded positive graph and a bounded number of meridian conjugacy classes.
* Integral determinant-one monodromy with primitive meridian transvections.
* A fixed monodromy image, a split trivial quotient, and fixed longitude monodromy.

The examples do not supply the remaining geometric inputs. In fact, [affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md) proves that these particular split representations cannot be the holonomy of a closed standard focus–focus affine edge: their preferred longitude has zero translational image in the required edge-tangent quotient. This exclusion assumes identification with that affine local model; a coarse positive circle in a degeneration is not automatically such an edge.

A second obstruction uses the projective smooth fibre directly. [Toric-supported-real-lift.md](toric-supported-real-lift.md) identifies the supported logarithmic classes with rational nearby-cycle classes and proves cup compatibility. Applying the Hodge index theorem to the separating-torus classes in [separating-surface-charge.md](separating-surface-charge.md) gives

\[
n\le h^0(P,E|_P)+1.
\]

Under the original component and polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md), [boundary-section-rank.md](boundary-section-rank.md) sharpens this after the controlled modification to \(n\le2b_0(P')+1\le c+1\). If \(P'\) is connected, then \(n\le3\). This conclusion applies if the exterior and local system in (1) are the actual toric complement data; it needs no standard affine-edge identification. It excludes an unbounded sequence of these geometric realizations at fixed \(c\), rather than asserting that each individual representation is unrealizable.

Finally, [localization-rank-obstruction.md](localization-rank-obstruction.md) proves that the first localization connecting map has rank at most \(2b_0(P')\le c\), and gives \(T_p-c\le h^{p,1}\le T_p+C_p(c)\) for the two twisted contributions. Thus cancellation by interface maps cannot dispose of an actually realized unbounded twisted group at fixed charge. The topological formulas (1)–(12) remain valid; they demonstrate the insufficiency of the listed local data, while the later restrictions show how additional global geometry constrains this family. No unbounded Calabi–Yau Hodge sequence is constructed.
