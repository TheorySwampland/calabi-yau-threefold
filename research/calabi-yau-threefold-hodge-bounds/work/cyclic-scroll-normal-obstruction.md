# Cyclic scroll normal obstruction

Research date: 2026-10-12. This note proves an obstruction for actual projective semistable threefold data. A cycle of projective-line bundle components, glued through their two sections and surrounded otherwise by toric components, cannot occur. The proof propagates a boundary corner to a toric double surface and uses the semistable normal-bundle identity there. It requires neither a conjectural affine identification nor a restriction on an abstract representation.

The scroll structure is an explicit hypothesis. This note does not prove that every component incident to two non-toric double surfaces has such a structure.

## Configuration

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space and reduced simple normal crossing central fiber

\[
X=\bigcup_a V_a.
\]

For each component, let \(B_a\) be its full double-surface boundary. Suppose a collection of distinct components \(V_1,\ldots,V_m\) forms a cycle, with the following properties. Separate connected intersection strata are retained, so \(m=2\) is allowed when the two components meet along two disjoint surfaces.

1. Each component has a specified projective-line bundle structure
   \[
   \pi_i:V_i=\mathbb P_{S_i}(\mathcal O_{S_i}\oplus L_i)\longrightarrow S_i.
   \]
   Its full boundary is
   \[
   B_i=S_i^-+S_i^++\pi_i^{-1}C_i,
   \]
   where the two sections are disjoint and \(C_i\) is a simple normal crossing cycle of at least three smooth rational curves on \(S_i\).
2. The section \(S_i^+\) is glued to \(S_{i+1}^-\), cyclically, and these are the only double surfaces between the selected components. The induced isomorphisms of the section surfaces identify their boundary cycles.
3. Every other component meeting a selected \(V_i\) is a smooth projective toric threefold with its full toric boundary as its central-fiber boundary.

The notation labels \(S_i^+\) so that its normal bundle in \(V_i\) is \(L_i\); the other section has normal bundle \(L_i^{-1}\). If \(K_{V_i}+B_i\sim0\), adjunction gives \(K_{S_i}+C_i\sim0\). The main obstruction does not need this last linear equivalence separately.

## Theorem

The configuration above cannot occur.

More generally, consider two toric components \(V_a,V_b\) and a connected double surface \(T\subset V_a\cap V_b\). A closed cycle of boundary triple curves on \(T\) cannot have self-intersection zero in each of its two complementary double surfaces. Here a complementary double surface for \(\Gamma\subset V_i\cap V_a\cap V_b\) means the component of \(V_i\cap V_a\) or \(V_i\cap V_b\) containing \(\Gamma\).

In the more general statement, the closed cycle is required to follow both boundary nodes of each of its curves. In particular, it is a connected component of the full boundary of \(T\). This condition is automatic for the propagated projective-line fibers in the scroll configuration.

## Semistable normal identity

Let \(\Gamma\) be a smooth connected triple curve contained in three distinct central components \(V_i,V_a,V_b\), and suppose its quadruple-point divisor is \(Q_\Gamma\). Restricting the principal central-fiber divisor to \(\Gamma\) gives

\[
\mathcal O_{\mathcal X}(V_i)|_\Gamma\otimes
\mathcal O_{\mathcal X}(V_a)|_\Gamma\otimes
\mathcal O_{\mathcal X}(V_b)|_\Gamma
\simeq\mathcal O_\Gamma(-Q_\Gamma).
\tag{1}
\]

Indeed, every other central component meets \(\Gamma\) transversely in the corresponding quadruple points. Each of the three displayed line bundles is the normal bundle of \(\Gamma\) in the opposite double surface. Thus, writing

\[
D_{ia}\subset V_i\cap V_a,\quad
D_{ib}\subset V_i\cap V_b,\quad
T\subset V_a\cap V_b,
\]

for the connected surfaces containing \(\Gamma\), degree gives

\[
\boxed{
(\Gamma^2)_{D_{ia}}+(\Gamma^2)_{D_{ib}}+
(\Gamma^2)_T=-\deg Q_\Gamma.
}
\tag{2}
\]

In particular, when \(\Gamma\simeq\mathbb P^1\) has exactly two quadruple points and the first two self-intersections vanish,

\[
(\Gamma^2)_T=-2.
\tag{3}
\]

This uses actual normal bundles in the semistable total space; no intersection number has been assigned independently.

## Corner propagation

Choose a node \(p\) of \(C_1\), the intersection of two boundary curves of \(S_1\). Its fiber

\[
\Gamma_1=\pi_1^{-1}(p)\simeq\mathbb P^1
\]

is the intersection of two vertical boundary surfaces of \(V_1\). These surfaces belong to two distinct toric neighboring components, say \(V_a,V_b\). They cannot belong to the same component: distinct connected components of the smooth intersection \(V_1\cap V_a\) cannot meet.

The curve \(\Gamma_1\) meets the two section boundaries at its two endpoints. There are no other quadruple points on it, since exactly two components of \(C_1\) pass through \(p\). At the endpoint on \(S_1^+\), the four central components are

\[
V_1,\ V_2,\ V_a,\ V_b.
\]

The next curve obtained from the corresponding corner of \(C_2\) is therefore contained in the same double surface \(V_a\cap V_b\). Repeat this through the entire section-glued cycle. At every step, the two toric neighboring component labels stay \(a,b\), even if the boundary-curve labels on the various bases are permuted.

After one lap, the initial base surface is identified with itself by an automorphism of its pair \((S_1,C_1)\). This automorphism permutes the finite set of boundary nodes. After finitely many laps, the chosen node returns. The tracked fibers consequently form a closed boundary cycle

\[
\Gamma_1,\ldots,\Gamma_N
\]

on a single connected surface \(T\subset V_a\cap V_b\). Consecutive curves lie on the same connected component because they meet at a quadruple point. Until the return, the curves are distinct; equivalently one can stop at the first return in this finite boundary walk.

The surface \(T\) is a smooth projective toric surface, and its boundary induced from all remaining central components is its full toric boundary. At each tracked curve, both boundary nodes have already been used by the preceding and following tracked curves. Hence the tracked cycle is a connected component of this full boundary. The toric boundary is connected, so it is the whole boundary of \(T\).

For each tracked \(\Gamma_\nu\), its two complementary double surfaces are vertical ruled surfaces of one of the scrolls. In each, \(\Gamma_\nu\) is a projective-line fiber and has self-intersection zero. Equation (3) therefore gives

\[
\Gamma_\nu^2=-2\quad\text{in }T
\quad(1\le\nu\le N).
\tag{4}
\]

## Toric contradiction

Put \(D_T=\sum_\nu\Gamma_\nu\), now the full toric boundary. Each curve meets its two neighbors once, so (4) gives

\[
D_T\cdot\Gamma_\nu=0
\quad\text{for every }\nu.
\tag{5}
\]

Boundary divisor classes generate \(\operatorname{Pic}(T)\): the restriction of a line bundle to the dense torus is trivial, since the torus has trivial Picard group, so a rational trivializing section has divisor supported on the boundary. In particular, an ample divisor class is a linear combination of the \([\Gamma_\nu]\). Equation (5) would imply

\[
H_T\cdot D_T=0
\]

for an ample \(H_T\), contradicting that \(D_T\) is a nonzero effective divisor. This proves both the general triple-curve obstruction and the cyclic-scroll theorem.

There is an equivalent logarithmic-cotangent formulation. Boundary transport on a surface with every boundary self-intersection \(-2\) has rank-two step matrix

\[
A=\begin{pmatrix}0&1\\-1&2\end{pmatrix},
\qquad
A^N=I+N(A-I)\ne I.
\tag{6}
\]

But \(\Omega_T^1(\log D_T)\) is a trivial bundle generated by toric character differentials, whose boundary transport is the identity. Thus the contradiction can also be read directly in the actual logarithmic cotangent sheaf. Formula (6) is the surface transport calculation used in [log-meridian-normal-monodromy.md](log-meridian-normal-monodromy.md).

## Matching without toric neighbor

There is a separate necessary condition which only uses the cyclic scrolls and their section gluings, without hypothesis 3. It explains how actual global matching constrains the local normal-residue extensions.

Let

\[
\phi_i:(S_i,C_i)\longrightarrow(S_{i+1},C_{i+1})
\]

be the section gluing isomorphisms. Normal matching along this double surface gives

\[
L_i\otimes\phi_i^*L_{i+1}^{-1}
\simeq\mathcal O_{S_i}(-C_i),
\quad\text{hence}\quad
\phi_i^*L_{i+1}\simeq L_i(C_i).
\tag{7}
\]

If \(g=\phi_m\circ\cdots\circ\phi_1\) is the composite automorphism of \((S_1,C_1)\), iteration gives

\[
g^*L_1\simeq L_1(mC_1).
\tag{8}
\]

Some positive power \(g^q\) fixes every irreducible component \(C_{1,j}\). Since it preserves \(C_1\), equation (8) iterates to

\[
(g^q)^*L_1\simeq L_1(qmC_1).
\]

Intersecting with each fixed \(C_{1,j}\) yields

\[
0=qm\,C_1\cdot C_{1,j},
\qquad\text{so}\qquad C_{1,j}^2=-2.
\tag{9}
\]

In particular, the boundary intersection matrix is negative semidefinite. Its span cannot contain a class of positive square. Thus positive-square boundary span already excludes a cyclic scroll configuration before the toric neighbors are considered.

Moreover, \(C_1^2=0\), and preservation of the square of \(L_1\) in (8) gives

\[
0=(L_1+mC_1)^2-L_1^2=2m\,L_1\cdot C_1.
\tag{10}
\]

Thus \(L_1\cdot C_1=0\), and the same holds on every scroll. For the \((-2)\)-cycle intersection matrix \(Q\), its kernel is generated by \(\mathbf1\). The local splitting criterion \(\ell\in\operatorname{im}Q\), with \(\ell_j=L_1\cdot C_{1,j}\), now follows from \(\sum_j\ell_j=0\). Therefore actual cyclic normal matching forces the meridian residue quotient to split over \(\mathbb C\), and the rank-three meridian is a transvection up to conjugacy. The regular rank-three unipotent behavior permitted by an isolated local pair cannot occur in this section-glued cyclic configuration.

This conclusion concerns meridians. It does not supply a globally invariant flag on the whole toric complement. With toric neighboring components, the stronger corner-propagation argument above rules out the configuration altogether.

## Scope for the Hodge route

Suppose every non-toric component has the displayed scroll structure and every vertical boundary surface is attached to a toric component. If its base pair were toric, the projective bundle with its two sections and full vertical boundary would itself be a toric pair. Thus the two section pairs of every non-toric component are non-toric, and neither can be attached to a toric component. Each non-toric vertex consequently has exactly two non-toric section incidences. A finite nonempty graph of this type is a union of cycles, all excluded by the theorem.

Therefore a central fiber with a nonempty non-toric part cannot consist entirely of these scrolls surrounded vertically by toric components. At least one vertical neighbor must also be non-toric, or a component must depart from the displayed scroll structure. This is a geometric obstruction to closing the proposed cycle, rather than a new nonempty forest degeneration family.

The argument does not identify arbitrary components in the original toric boundary-curve blowup class with scrolls. Birational modifications can change the complementary normal degrees in (2), and those changes must be computed before applying the theorem.
