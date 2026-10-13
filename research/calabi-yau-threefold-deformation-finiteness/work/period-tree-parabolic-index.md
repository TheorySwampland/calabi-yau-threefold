# Parabolic index on a constant-side tree

Date: 2026-10-14. This note derives the exact cut-and-glue identity for the [six-puncture constant crossing representation](period-crossing-hodge-obstruction.md). Every exact cut component has zero standard parabolic cohomology. This assertion can fail after semisimplification; an explicit integral example below exhibits the failure. The component containing the distinguished mixed monodromy \(Q\) has a useful stronger dichotomy: its semisimplification either has invariant vectors, or still has zero parabolic cohomology and loses no peripheral rank.

No classification of polarized component variations, exclusion of every stable tree, or bound on the original parameter \(n\) is asserted.

## Exact gluing

Let \(X\) be an oriented punctured sphere carrying a real rank-\(r\) self-dual local system \(V\). In the application \(r=4\) and the duality is alternating. Cut \(X\) along disjoint essential circles whose dual graph is a tree. Write \(X_v\) for the resulting punctured components and \(T_e\) for the monodromy around an internal circle, with either orientation. Put

\[
d=\dim V^{\pi_1(X)},\qquad
d_v=\dim V^{\pi_1(X_v)},\qquad
k_e=\dim\ker(T_e-I),\qquad
h_v=\dim H^1_{\mathrm{par}}(X_v,V).
\]

All local systems in this section are exact restrictions in one common fiber. They need not be semisimple. The boundary monodromies of \(X_v\) include both original punctures and new cut boundaries.

The Euler formula on a sphere is

\[
\dim H^1_{\mathrm{par}}(X,V)
=\sum_{p}\operatorname{rank}(T_p-I)-2r+2d.
\tag{1}
\]

Indeed, for \(j:X\hookrightarrow\overline X\), the Euler characteristic of \(j_*V\) is \(2r-\sum_p\operatorname{rank}(T_p-I)\). Its zeroth and second cohomology have dimensions \(d\) and \(d\), using self-duality for the latter. This argument does not require complete reducibility.

The invariant-vector part of Mayer–Vietoris is

\[
0\longrightarrow V^{\pi_1(X)}
\longrightarrow \bigoplus_v V^{\pi_1(X_v)}
\xrightarrow{\Delta}\bigoplus_e\ker(T_e-I).
\tag{2}
\]

Here \(\Delta\) is the signed difference of the endpoint restrictions, after the chosen parallel transports. Let \(C=\operatorname{coker}\Delta\), so

\[
\dim C=\sum_e k_e-\sum_v d_v+d.
\tag{3}
\]

Summing (1) over the components, counting each internal boundary twice, and using \(|E|=|V|-1\) gives the exact identity

\[
\boxed{\dim H^1_{\mathrm{par}}(X,V)
=\sum_v h_v+2\dim C.}
\tag{4}
\]

There is also a cohomological description, so (4) does not merely compare Euler characteristics. Replace the punctures by boundary circles. Let \(P\) be the space of tuples of component cohomology classes whose restrictions to original boundary circles vanish and whose restrictions to the two sides of each internal circle agree. Mayer–Vietoris and the relative boundary sequence give

\[
0\longrightarrow C\longrightarrow H^1_{\mathrm{par}}(X,V)
\longrightarrow P\longrightarrow0,
\qquad
0\longrightarrow\bigoplus_v H^1_{\mathrm{par}}(X_v,V)
\longrightarrow P\longrightarrow C^*\longrightarrow0.
\tag{5}
\]

For the second sequence, the admissible common internal boundary classes form the kernel of the dual of \(\Delta\). This follows from Poincaré–Lefschetz duality: at a component the obstruction to extending boundary cohomology is its pairing with every invariant section. Consequently this kernel is \(C^*\). With alternating coefficients the parabolic pairing is symmetric; \(C\) is isotropic, its orthogonal quotient is the direct sum of the component pairings, and the remaining dimension is \(2\dim C\).

For the fixed six-puncture representation, the external ranks are \(1,1,1,1,1,3\), there are no global invariant vectors, and hence the left side of (4) is zero. Nonnegativity gives

\[
\boxed{H^1_{\mathrm{par}}(X_v,V)=0\text{ for every exact component},
\qquad
\Delta\text{ is an isomorphism}.}
\tag{6}
\]

In particular,

\[
\sum_v d_v=\sum_e k_e.
\tag{7}
\]

The same statement applies after collapsing any collection of internal edges. A connected union of cut components, regarded as one punctured subsurface, still has zero parabolic cohomology.

## Semisimplification defect

For an exact component representation \(V_v\), let \(V_v^{\mathrm{ss}}\) be its semisimplification. Write \(d_v^{\mathrm{ss}}=\dim H^0(X_v,V_v^{\mathrm{ss}})\), and for each of its boundary circles \(b\) write

\[
\delta_{v,b}
=\operatorname{rank}(T_{v,b}-I)
-\operatorname{rank}(T_{v,b}^{\mathrm{ss}}-I)\ge0.
\]

The inequality follows by a composition filtration: the kernel dimension of \(T-I\) is at most the sum of the kernel dimensions on its successive quotients. Subtracting (1) for the two representations and using (6) yields

\[
\boxed{h_v^{\mathrm{ss}}
=2(d_v^{\mathrm{ss}}-d_v)-\sum_b\delta_{v,b}.}
\tag{8}
\]

The sum includes original punctures as well as nodes. The two semisimplified sides of a node can have different ranks. They have the same characteristic polynomial, but independently normalized semisimple component limits are not equipped with the original common-fiber gluing in (2). Therefore (7) cannot be applied to those limits without an additional argument.

In particular, invariant-vector growth can produce positive parabolic cohomology. Here is an explicit example with positive integral transvections. In the basis \((e_1,e_2,f_1,f_2)\), let

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},\qquad
\tau_v=I+vv^tJ,\qquad
v_1=e_1,\quad v_2=f_1,\quad v_3=e_1+e_2+f_1.
\]

Their product is

\[
P=\tau_{v_1}\tau_{v_2}\tau_{v_3}
=\begin{pmatrix}
-1&0&2&1\\
-1&1&1&1\\
-1&0&1&0\\
0&0&0&1
\end{pmatrix},
\qquad
\chi_P(x)=(x-1)^2(x^2+1).
\]

One has

\[
\operatorname{rank}(P-I)=3,\qquad
P^4=I+2e_2e_2^tJ,\qquad
V^{\langle\tau_{v_1},\tau_{v_2},\tau_{v_3}\rangle}=\mathbf R e_2.
\]

Thus the four-puncture tuple \((\tau_{v_1},\tau_{v_2},\tau_{v_3},P^{-1})\) has \(h_{\mathrm{par}}=3+3-8+2=0\). The span of its vanishing vectors has radical \(\mathbf R e_2\). The semisimplification is \(\mathbf 1^2\oplus W\), where \(W\) is the rank-two symplectic quotient. All three transvections remain nontrivial on \(W\), while the node becomes finite order four and its rank drops from three to two. Therefore

\[
h_{\mathrm{par}}^{\mathrm{ss}}=3+2-8+4=1.
\tag{9}
\]

The matrices, characteristic polynomial, invariant space and fourth-power identity were checked directly by a fresh exact SymPy calculation. No Hodge realization of the original nonsplit tuple is claimed. This example shows that positive conifold punctures and a quasi-unipotent node alone do not justify preserving (6) under semisimplification.

## Root invariant

Root the tree at the component containing \(Q\), and collapse every connected branch away from that root. A branch with \(l_i\) original conifold punctures is generated by their transported transvections. Let \(S_i\subset V\) be the span of the corresponding vanishing vectors and let \(s_i=\dim S_i\). Its invariant space is exactly \(S_i^\perp\), of dimension \(4-s_i\). Applying (6) to the collapsed branch gives

\[
0=l_i+\operatorname{rank}(T_i-I)-8+2(4-s_i),
\qquad
\operatorname{rank}(T_i-I)=2s_i-l_i.
\tag{10}
\]

Apply (7) to the resulting star. The exact root invariant dimension is

\[
\boxed{d_{\mathrm{root}}
=\sum_i\bigl(l_i-s_i\bigr).}
\tag{11}
\]

Thus a linear dependence among the transported vanishing vectors in any branch forces an invariant vector on the root. If every branch collection is linearly independent, the exact root has no invariant vector. This is a dimension statement and does not assume semisimplicity, positivity beyond the rank-one transvection description, or restrictions on the allowed branch sizes.

## Mixed-spectrum lemma

Let \(M\) be a real four-dimensional symplectic representation containing an element with spectrum

\[
\{1,1,\lambda,\overline\lambda\},\qquad \lambda\notin\mathbf R.
\tag{12}
\]

If \(M\) has no invariant vector, its semisimplification has no trivial constituent.

To prove this, choose a nonzero simple submodule \(A\subset M\). If \(\dim A=1\), its character \(\chi\) is nontrivial. The symplectic filtration \(A\subset A^\perp\subset M\) has successive factors \(\chi\), a symplectic plane, and \(\chi^{-1}\). At the element in (12), both real character values must be \(1\); the middle plane has spectrum \(\lambda,\overline\lambda\), so it has no trivial composition factor. Neither outer character is trivial globally.

If \(\dim A=2\), the restricted alternating form is either nondegenerate or zero. In the first case \(M=A\oplus A^\perp\). A symplectic plane with a trivial composition factor has a trivial submodule, so the complementary plane cannot contribute one. In the second case \(A=A^\perp\), and the only factors are the nontrivial simple modules \(A\) and \(A^*\). A three-dimensional simple submodule is impossible because the radical of its restricted alternating form would be a nonzero proper invariant subspace. Finally a four-dimensional simple module has no proper constituent. These cases prove the lemma.

Apply the lemma to the exact root, using \(\lambda=\zeta_6\) for its original \(Q\)-puncture. If the exact root has no invariant vector, then \(d_{\mathrm{root}}^{\mathrm{ss}}=0\). Formula (8) becomes

\[
0\le h_{\mathrm{root}}^{\mathrm{ss}}
=-\sum_b\delta_{\mathrm{root},b}\le0.
\]

Hence

\[
\boxed{h_{\mathrm{root}}^{\mathrm{ss}}=0,
\qquad\delta_{\mathrm{root},b}=0\text{ at every boundary}.}
\tag{13}
\]

In particular the rank-three mixed Jordan type at \(Q\) survives. If the exact root instead has an invariant vector, its semisimplification retains a trivial constituent. Combining the two alternatives gives the promised dichotomy:

* The semisimple root has a nonzero invariant subspace.
* The semisimple root has no invariant vectors, has zero parabolic cohomology, and preserves every peripheral rank of the exact root.

This conclusion also applies to independently normalized component limits whenever integral-character stabilization identifies a limit with the semisimplification of an exact root restriction. Mapping-class changes do not affect the argument: (6) holds for every exact cut, the distinguished \(Q\)-spectrum remains (12), and the dichotomy is applied after the character has stabilized. No claim that boundary traces alone determine a component character is needed.

The remaining Hodge question lies in the second alternative. It requires analyzing which node types can occur in a pure polarized CY-type variation with zero parabolic cohomology. The unrestricted claim that every semisimple component has zero parabolic cohomology is false by (9).
