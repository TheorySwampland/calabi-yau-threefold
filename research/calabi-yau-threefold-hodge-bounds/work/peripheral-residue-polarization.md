# Peripheral residue constrains the actual polarization

Research date: 2026-10-12. This note gives a geometric restriction on the ordinary coefficient class used to polarize toric supported cohomology. A rational double surface with a toric link forces the normal-residue period of every global logarithmic degree-one class to vanish. When its intrinsic rank-two boundary monodromy has no eigenvalue one, the entire meridian period vanishes.

Combined with a global rank-two coefficient subsystem, this excludes every positive-genus member of [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md). The argument applies beyond the rigid pentagon calculation of [pentagon-polarization-obstruction.md](pentagon-polarization-obstruction.md): it does not require the surface logarithmic group itself to vanish. It also bounds, and in the cyclic finite case annihilates, the relevant toric contribution for other homology-solid-torus complements.

All geometric conclusions below assume an actual projective semistable degeneration and the stated comparison between the surface boundary and a loop in its actual toric complement. A boundary matrix of the right conjugacy type, without that comparison, is insufficient.

## Natural comparison

Use the setting and real period lattice of [toric-supported-real-lift.md](toric-supported-real-lift.md). Write

\[
E_X=\Omega^1_{\mathcal X/\Delta}(\log X)|_X,
\qquad X=Z\cup P,
\qquad I=\mathcal I_{P/X},
\]

and suppose the compact toric complement is an oriented three-manifold pair \((M,\partial M)\), with real rank-three period system \(L\). Put

\[
V=H^1(M,\partial M;L),\qquad
\eta:V\longrightarrow H^2(X_t;\mathbb R),
\qquad u=h^0(P,E_X|_P).
\tag{1}
\]

The established logarithmic comparison identifies \(\eta\) with the supported coherent map. Since \(H^0(X,E_X)=0\), localization gives \(\dim\ker\eta=u\).

Restriction of global coherent cohomology to the toric union defines a map \(\mathrm{res}_Z\). Under the cellular identifications, the following composition is the ordinary relative-to-absolute comparison:

\[
V\xrightarrow{\eta}H^1(X,E_X)
\xrightarrow{\mathrm{res}_Z}H^1(M;L)
=r: H^1(M,\partial M;L)\longrightarrow H^1(M;L).
\tag{2}
\]

Indeed, the retained normalization complex computing the supported group has one summand for every stratum with at least one toric vertex. Restriction to \(Z\) projects to the strata with all vertices toric. This is extension by zero followed by forgetting supports on \(K\setminus K_P\), and hence becomes \(r\) after passing to the compact complement.

In particular

\[
\boxed{\ker\eta\subseteq\ker r.}
\tag{3}
\]

For connected \(M\) with nonempty boundary, the pair sequence gives

\[
\delta:=\dim\ker r
=h^0(\partial M;L)-h^0(M;L).
\tag{4}
\]

For an actual ample class \(\kappa\), let \(q_\kappa\) be its pulled-back Hodge index form on \(V\). Every class in \(\ker r\) belongs to its radical. The established inequality \(\operatorname{nullity}(q_\kappa)\le u+1\), together with (3), therefore yields the useful constraint

\[
\boxed{\max(0,\delta-1)\le u\le\delta.}
\tag{5}
\]

Thus the peripheral invariant defect pins the supported kernel to at most two adjacent values. In particular, an injective relative-to-absolute comparison forces \(u=0\), independently of a proposed cup form.

There is also a charge-independent refinement of the existing cup-zero obstruction. For the real relative cup-zero index \(\nu(M,L)\) of [domination-cup-obstruction.md](domination-cup-obstruction.md), the real Hodge theorem gives \(\nu\le u+1\). Thus

\[
\boxed{\nu(M,L)\le\delta+1
=h^0(\partial M;L)-h^0(M;L)+1.}
\tag{5a}
\]

For a knot exterior with a rank-one transvection meridian, the peripheral invariant space has dimension at most two. Consequently \(\nu\le3-h^0(M;L)\). In the reducible square-knot family and its specified hyperbolic pullbacks, the peripheral defect is one and \(\nu\ge n\), so actual realization requires \(n\le2\). In the irreducible family of the domination note, the defect is two and \(\nu\ge n\), giving \(n\le3\). These conclusions are independent of the charge and of the number of connected positive pieces. They require the actual geometric coefficient system and supported comparison, but no affine-edge identification. They do not bound a large negative-definite contribution with cup-zero index zero.

## Normal residue at a toric link

Let \(S\) be a smooth connected double surface with triple boundary \(C=C_1+\cdots+C_r\), a nodal cycle of rational curves. Assume

\[
H^1(S,\mathcal O_S)=0.
\tag{6}
\]

This holds for every double surface in the original toric boundary-curve blowup class. Its inherited logarithmic bundle has the normal-residue sequence

\[
0\longrightarrow A:=\Omega_S^1(\log C)
\longrightarrow E_S:=E_X|_S
\xrightarrow{\operatorname{res}_N}\mathcal O_S
\longrightarrow0.
\tag{7}
\]

Require the following explicit toric-link comparison. Every \(C_i\) lies in an additional toric component \(W_i\), and the successive nodes lie in the corresponding intersections \(W_i\cap W_{i+1}\). The resulting circle in the toric dual complex represents a specified loop \(\mu\) in \(M\). All comparisons use the actual restriction maps of \(E_X\).

Since \(E_X|_{W_i}\) is trivial, \(E_S|_{C_i}\simeq\mathcal O_{\mathbb P^1}^{\oplus3}\). Its quotient onto \(\mathcal O_{C_i}\) in (7) is a constant surjection, so \(A|_{C_i}\simeq\mathcal O_{\mathbb P^1}^{\oplus2}\). Normalization of the nodal curve identifies the restricted sequence with a sequence of local systems on its dual circle:

\[
0\longrightarrow L_T\longrightarrow L|_\mu
\longrightarrow\mathbb R\longrightarrow0,
\tag{8}
\]

where \(T\) is the intrinsic rank-two boundary transport of \((S,C)\). The period normalization is the same as for the toric complement; the residue quotient is a constant real line.

For every global class \(a\in H^1(X,E_X)\), its restriction \(a_M\) satisfies

\[
\boxed{
\operatorname{res}_N(a_M|_\mu)=0
\quad\text{in }H^1(S^1;\mathbb R).
}
\tag{9}
\]

To prove this, restrict first to \(H^1(S,E_S)\), apply (7), and then restrict to \(C\). The normal-residue image vanishes already in \(H^1(S,\mathcal O_S)\) by (6). Normalization identifies the resulting map on \(C\) with the normal-residue map in (8), compatibly with restriction from the toric union. This proves (9) without requiring \(H^1(S,A)=0\).

If

\[
\det(T-I)\ne0,
\tag{10}
\]

then \(H^0(S^1;L_T)=H^1(S^1;L_T)=0\). Sequence (8) consequently identifies \(H^1(S^1;L|_\mu)\) with \(H^1(S^1;\mathbb R)\). Hence

\[
\boxed{a_M|_\mu=0\quad\text{for every }a\in H^1(X,E_X).}
\tag{11}
\]

This applies to elliptic finite-order rank-two monodromy, including the order-six pentagon. It also applies to hyperbolic rank-two monodromy with no eigenvalue one. No affine developing map or standard focus-focus model is used.

## Homology solid torus

Suppose now that \(M\) is a rational homology solid torus and that \([\mu]\) generates \(H_1(M;\mathbb R)\). Assume a global sequence of real local systems

\[
0\longrightarrow E\longrightarrow L\xrightarrow{\ell}\mathbb R
\longrightarrow0,
\qquad\operatorname{rank}E=2,
\tag{12}
\]

whose restriction to \(\mu\) has no eigenvalue one on \(E\). The intrinsic plane in (8) and \(E|_\mu\) then agree: both equal the image of the rank-three operator \(\rho(\mu)-I\). Their one-dimensional quotient maps differ only by a nonzero scalar.

Equation (9) therefore forces \(\ell(a_M)|_\mu=0\). Since restriction to \(\mu\) is injective on ordinary scalar \(H^1(M;\mathbb R)\), every \(a_M\) lifts to \(H^1(M;E)\). In particular the restriction \(\kappa_M\) of the actual ample class has such a lift.

Poincaré–Lefschetz duality gives \(H^1(M,\partial M;\mathbb R)=0\). Thus every class of \(V\) lifts to \(H^1(M,\partial M;E)\) as well. All three factors in the polarized product can be represented with coefficients in \(E\), so

\[
q_\kappa(a,b)
=\int_M a\smile r(b)\smile\kappa_M=0
\qquad(a,b\in V),
\tag{13}
\]

because \(\bigwedge^3E=0\). Splitting (12) is unnecessary for this argument.

The real Hodge comparison therefore gives

\[
\boxed{\dim V\le u+1.}
\tag{14}
\]

If in addition \(r\) is injective, then (3) gives \(u=0\) and

\[
\boxed{\dim V\le1.}
\tag{15}
\]

For a split system \(L=E\oplus\mathbb R\) with \(E\) acyclic on the boundary torus, \(r\) is automatically injective: it is an isomorphism on the \(E\)-summand, and the relative scalar summand vanishes.

For the exact data \((M_n,L)\) of [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md), these hypotheses hold and \(\dim V=2n\). Thus a rational double surface supplying the specified toric meridian link excludes every \(n\ge1\). The topological construction and its negative-definite cup form remain correct, but its specified scalar class cannot be the restriction of an actual polarization; changing that class while keeping the geometric meridian does not repair the candidate.

## Finite order-six knot holonomy

There is a useful case in which the global plane in (12) need not be assumed separately.

**Lemma.** Let a group \(G\) be normally generated by \(\mu\). If \(\rho:G\to\operatorname{SL}_3(\mathbb Z)\) has finite image and \(\rho(\mu)\) has order six, then its image is cyclic of order six.

The list of finite subgroups of \(\operatorname{SL}_3(\mathbb Z)\) in [Donten, *On Kummer 3-folds*, Lemma 1.4](https://arxiv.org/pdf/0812.3758#page=2) contains only two isomorphism types with an element of order six: \(C_6\) and the dihedral group of order twelve. In the latter, every element of order six belongs to its normal cyclic rotation subgroup. The normal closure of such an element therefore cannot be the whole dihedral group. Normal generation proves the lemma.

In particular the lemma applies to a knot exterior in \(S^3\). Its finite coefficient system splits over \(\mathbb R\) as a trivial line and the plane of a primitive sixth-root rotation. The boundary plane is acyclic because the meridian minus identity is invertible. It has a commuting complex structure: if its meridian is \(T\), then

\[
J_E=\frac{2T-I}{\sqrt3},\qquad J_E^2=-I.
\tag{16}
\]

Thus \(V=H^1(M,\partial M;E)\) has even real dimension. Equation (15) forces

\[
\boxed{H^1(M,\partial M;L)=0.}
\tag{17}
\]

This conclusion assumes a rational double surface with the stated toric meridian comparison. It is not a claim that every finite-order boundary matrix has such a comparison after arbitrary attachments.

The finite representation preserves a positive-definite form, so \(L\simeq L^*\simeq\bigwedge^2L\) over \(\mathbb R\). Duality then makes both toric degree-two correction terms vanish:

\[
T_1=h^2(M;\bigwedge^2L)=0,
\qquad T_2=h^2(M;L)=0.
\tag{18}
\]

Under the controlled component and charge hypotheses, the remaining Hodge estimates are therefore exactly the established positive-interface bounds. This closes the finite order-six knot branch with a visible rational meridian surface; it supplies no bound for irreducible infinite holonomy or for a positive cluster whose boundary loop has lost the toric-link comparison.

## Attachment limit

The distinction in the final hypothesis is essential. Adding a curve centre inside an unused section of the Cremona component can kill its local logarithmic section while preserving the shared surface as an abstract log pair. However, the newly bad vertical surfaces force additional adjacent components to be positive. Some vertices of the old surface link then leave the toric subcomplex. Consequently neither the original loop nor its identification with a meridian of the new exterior is preserved automatically.

[Cremona-section-killing.md](cremona-section-killing.md) supplies the actual local section-killing construction and its projective polarization. The separate matching obstruction for its new vertical faces concerns possible semistable completion. The theorem here concerns the actual polarization whenever a meridian comparison survives or is established anew. Neither statement supplies a full Calabi–Yau smoothing.
