# Integral node gluing modulo branch marking

Date: 2026-10-14. This removes an exact integral gluing ambiguity adjacent to a positive constant-side root. For its original mixed node, and for each of its three admissible three-conifold nodes, fixed integral component representations have only finitely many integral gluing classes after the permitted changes of marking. A noncompact real node centralizer need not give infinitely many such classes. The result does not identify independently normalized real component limits with integral component representations, and does not bound the ten-puncture parameter.

## Exact gluing problem

Fix a unimodular symplectic lattice \(L\) of rank four. Suppose two fixed integral component representations have opposite node matrices \(P\) and \(P^{-1}\) in specified integral frames. Their integral gluing maps form

\[
C_L(P)=\{g\in\operatorname{Sp}(L):gP=Pg\}.
\tag{1}
\]

Changing a branch frame by an automorphism of its entire representation does not change the glued representation. A Dehn twist at the separating node changes the gluing by a power of \(P\). An internal branch braid is also an allowed change of marking; when an integral matrix realizes its action on the branch tuple, that matrix gives a further identification among the gluing maps in (1). Requiring each original label to be fixed only replaces the braid group by a subgroup of finite index.

The [positive-root compactness theorem](period-constant-root-compactness.md) supplies finitely many integral root representations modulo marking. The issue here is the remaining group (1), with the component representations fixed. This is distinct from bounding their real centralizers or proving that an adjacent component has a fixed integral limit.

## Original mixed node

In the integral symplectic basis \((p,r,w,d)\) of [the mixed-root calculation](period-root-two-transvection.md),

\[
Q=R\oplus F,\qquad
R=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
F=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\tag{2}
\]

The two rational primary planes are integral direct summands. A commuting matrix must preserve them, and direct two-dimensional calculation gives

\[
C_L(Q)=\{\epsilon R^k:\epsilon\in\{1,-1\},\ k\in\mathbf Z\}
\times\langle F\rangle,\qquad F^6=I.
\tag{3}
\]

For example, a matrix commuting with \(F\) has the form

\[
\begin{pmatrix}c&d\\-d&c+d\end{pmatrix},\qquad
c^2+cd+d^2=1.
\]

The six integral solutions are exactly the powers of \(F\). It follows that

\[
\boxed{C_L(Q)/\langle Q\rangle\cong C_2\times C_6.}
\tag{4}
\]

Thus there are exactly twelve centralizer classes before allowing any additional component automorphisms. The unbounded real shear in the one-eigenvalue plane has no independent integral parameter after node twists.

More generally, suppose

\[
\chi_P(X)=(X-1)^2\Phi_m(X),\qquad m\in\{3,4,6\},
\tag{5}
\]

with a nontrivial unipotent block on the one-eigenvalue plane and a semisimple finite block on the other plane. Then \(C_L(P)/\langle P\rangle\) is finite for every fixed invariant lattice \(L\). Indeed, its restrictions preserve the lattices obtained by intersecting \(L\) with the two rational primary planes. The integral elliptic-plane centralizer is finite, since it is discrete in a compact circle. On the unipotent plane, the shear parameter belongs to a discrete rational subgroup, and the nonzero shear supplied by \(P^m\) generates a subgroup of finite index. Possible signs contribute only a finite factor. This covers the admissible order-four branch node without requiring the rational primary planes to split \(L\) integrally.

## Framed positive carrier

Equation (4) strengthens the finite positive-root list in precisely the boundary frame needed for gluing. Choose based markings fixing the \(Q\)-boundary generator, and select one representative with that matrix equal to the fixed \(Q\) for each integral root class. Such markings can be made on the punctured disk obtained by replacing the \(Q\)-puncture by a boundary circle. They extend over the complementary branch as in the root compactness argument.

An integral symplectic intertwiner between any further root and its chosen representative must now commute with \(Q\). By (4) it is \(Q^k h\), where \(h\) belongs to one fixed set of twelve representatives. Conjugation of the entire constant-side group by \(Q^k\) is the action of a Dehn twist at its boundary, up to the irrelevant choice of sign for the twist convention. Consequently the positive carriers have finitely many boundary-framed integral matrix representations after internal root marking and boundary twists. No additional unbounded integral \(Q\)-frame remains hidden by the ordinary conjugacy statement of the compactness theorem.

This conclusion concerns the carrier in the original integral local system. It does not say that a real frame chosen by period-map normalization is an integral frame.

## MUM branch

Let

\[
P=\tau_u\tau_v\tau_w,\qquad
\tau_x=I+xx^tJ,\qquad N=\log P,
\tag{6}
\]

where \(u,v,w\in L\) are independent and \(P\) is regular unipotent. The [triple-product identity](period-three-positive-node-sign.md#product-formula) gives

\[
W=\langle u,v,w\rangle_{\mathbf Q}
=\operatorname{im}(P-I)
=\ker N^3.
\tag{7}
\]

Every rational symplectic matrix commuting with a regular nilpotent \(N\) is of the form

\[
\epsilon\exp(aN+bN^3),\qquad
\epsilon\in\{1,-1\},\quad a,b\in\mathbf Q.
\tag{8}
\]

To check this, the full commuting algebra is \(\mathbf Q[N]\). If \(g=c_0+c_1N+c_2N^2+c_3N^3\), symplecticity is \(g(-N)g(N)=I\), giving \(c_0^2=1\) and \(2c_0c_2=c_1^2\). These are exactly (8).

For integral \(g\), the coefficient \(a\) belongs to \(d^{-1}\mathbf Z\) for a fixed positive integer \(d\): extracting the coefficient of \(N\) in the fixed rational basis \(I,N,N^2,N^3\) is a rational linear functional of the integral entries of \(g\). Multiplication by the sign \(\epsilon\) does not change the denominator bound. Modulo the harmless central sign, \(a\) is additive under multiplication. The node twist \(P\) has \(a=1\).

The entire kernel \(a=0\) is already a branch automorphism. Indeed, \(N^3\) annihilates all three vectors by (7), so \(I+bN^3\) fixes them and centralizes each of their transvections. Therefore

\[
\boxed{
C_L(P)\big/\bigl(\langle P\rangle\,
C_L(\tau_u,\tau_v,\tau_w)\bigr)
\text{ is finite}.}
\tag{9}
\]

The centralizer modulo node powers alone is infinite: a suitable nonzero integral multiple of \(N^3\) gives an additional infinite cyclic subgroup. Equation (7) explains exactly why that parameter has no effect on gluing this branch. The argument uses the complete three-transvection branch representation, not just the Jordan type of its boundary.

## Negative-one plane

The last admissible case has

\[
\chi_P(X)=(X-1)^2(X+1)^2,\qquad
P^2-I\text{ of rank one}.
\tag{10}
\]

The signed triple classification forces, after changing the signs of the vanishing vectors,

\[
\omega(u,v)=\omega(v,w)=2,\qquad \omega(u,w)=-2.
\]

Set

\[
h=u+v+w,\qquad f=u-h,\qquad g=v+h.
\tag{11}
\]

Then \(\omega(f,g)=2\), and the symplectic plane \(F_-=\langle f,g\rangle\) is the negative-one eigenspace of \(P\). Its complement \(E=F_-^\perp\) contains \(h\), and

\[
P|_{F_-}=-I,\qquad P|_E=\tau_h|_E,
\]

\[
u=f+h,\qquad v=g-h,\qquad w=-f-g+h.
\tag{12}
\]

The centralizer on \(F_-\) is now the full symplectic group of that plane, so its integral part is infinite even modulo node twists. Internal branch markings remove this freedom. Use the Hurwitz convention

\[
H_i:(X,Y)\longmapsto(Y,Y^{-1}XY).
\]

The first move, with a harmless sign change in its first vanishing vector, sends

\[
(u,v,w)\longmapsto(-v,u+2v,w).
\]

It fixes \(h\) and changes \((f,g)\) to \((-g,f+2g)\). The second move, with a sign change in its second vector, sends

\[
(u,v,w)\longmapsto(u,-w,v+2w),
\]

and changes \((f,g)\) to \((f,f+g)\). Their matrices on \(F_-\) are

\[
M_1=\begin{pmatrix}0&1\\-1&2\end{pmatrix},\qquad
M_2=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\tag{13}
\]

These generate \(\mathrm{SL}_2(\mathbf Z)\) in the lattice \(\mathbf Zf+\mathbf Zg\): \(M_2=T\) and \(M_1T^2=S^{-1}\), with the usual modular generators. Extending them by the identity on \(E\) gives rational symplectic matrices commuting with \(P\) and realizing the two branch braids on all three transvections.

Only the integral lifts are used for integral gluing. They still give a subgroup of finite index in the integral centralizer acting on \(F_-\). Here is the lattice detail. Choose a full lattice \(L'\subset E\) and put
\[
L_{\mathrm{ref}}=L'\oplus(\mathbf Zf+\mathbf Zg).
\]
Choose an integer \(d\ge1\) such that
\[
dL_{\mathrm{ref}}\subset L\subset d^{-1}L_{\mathrm{ref}}.
\]
If a planar matrix is congruent to the identity modulo \(d^2\) in the basis \((f,g)\), its extension by the identity on \(E\) satisfies
\[
(g-I)L\subset dL_{\mathrm{ref}}\subset L.
\]
Its inverse has the same property, so this rational braid lift preserves \(L\). This gives a congruence subgroup of finite index in \(\mathrm{SL}_2(\mathbf Zf+\mathbf Zg)\). It is commensurable with \(\mathrm{SL}_2(L\cap F_-)\): for any two commensurable planar lattices, clearing their mutual denominators in the same manner gives congruence subgroups preserving both. The integral centralizer projects into \(\mathrm{SL}_2(L\cap F_-)\). Hence its projected braid subgroup has finite index.

The kernel of restriction to \(F_-\), up to a possible sign on \(E\), consists of shears fixing \(h\); by (12) they centralize the whole branch representation. Thus the integral centralizer has only finitely many gluing classes modulo branch automorphisms and branch braid markings. Passing to pure braids preserves finiteness, because their index in the three-strand braid group is finite.

## Consequence and surviving escape

For every locally admissible three-conifold node adjacent to the positive root, exact integral gluing of two fixed component representations has finitely many classes modulo node twists, branch automorphisms, and internal orientation-preserving branch marking. The original \(Q\)-node has the explicit finite quotient (4), without using a three-conifold branch on its other side. These conclusions hold even though the relevant real centralizers are noncompact.

Two further steps would be needed to turn this into global finiteness: integral finiteness of the complementary component representations, and an identification of the independently normalized component limits with those integral frames. Neither follows from finiteness of the positive carrier. In particular, no bounded real transition across a contracting unipotent node is asserted here.

The prescribed ten-puncture family gives an exact way to locate the remaining arithmetic variation. In [the fixed crossing decomposition](period-crossing-building.md#hurwitz-construction), the constant side has the same tuple \((W,D,S,U,V,Q)\) for every \(n\), while the other side has

\[
\bigl(K^{-1}T_nK,\ K^{-1}A_nK,\ L_0^{-1}C_nL_0,
L_0^{-1}E_nL_0,\ R,\ Q^{-1}\bigr),
\tag{14}
\]

with \(K=WDSUV\) and \(L_0=DSUV\) fixed. The two sides are already glued in the same fixed integral lattice, using the identity transition. Nevertheless the unique original MUM peripheral on the varying side has

\[
\mu(K^{-1}T_nK)=4n^2.
\]

Its integral component representation therefore varies through infinitely many classes, even allowing orientation-preserving changes of marking. Any one fixed cut inside the constant side is present for every \(n\). Thus the unbounded arithmetic family is not produced by an unremoved integral \(Q\)-gluing parameter: it changes the complementary representation itself. This is a statement about exact integral local systems, with no claimed Hodge realizations of those varying components or of the full family.

The [new exact certificate](period-integral-node-twist.py) checks the twelve-class calculation, the MUM branch's invisible cubic direction, and the negative-one-plane Hurwitz matrices and their rational symplectic lifts. The finite-index lattice arguments are proved above and do not rely on a bounded search.
