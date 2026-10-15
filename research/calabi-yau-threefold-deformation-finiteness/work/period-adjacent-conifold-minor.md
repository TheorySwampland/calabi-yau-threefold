# An adjacent conifold minor excludes the null MUM tree

Date: 2026-10-16. This excludes the remaining null-radical tree with a regular MUM child, assuming the accepted root and branch classification. The new input uses one original conifold on each side of the indefinite attachment collar. Their two-by-two symplectic minor is a nonzero integer. Both peripheral loops can be reached without crossing the MUM collar, so the minor gives a polynomial lower bound in the attachment length alone. The accepted exponential estimate on that same collar then gives a contradiction.

This is an exclusion of the classified tree, including arbitrary compatible markings. It does not claim a general obstruction to regular MUM collars or complete the other residual tree cases.

## A local integral test

Consider a sequence of polarized horizontal CY-type period maps on degenerating pointed curves. Let an edge have exact monodromy
\[
P=I+N,\qquad N^2=0,\qquad \operatorname{rank}N=2,
\]
with indefinite primitive form. Denote its conformal collar length by \(L\). Suppose each of its two adjacent stable components retains an original conifold, with based monodromies
\[
T_w=I+N_w,\qquad T_x=I+N_x,\qquad
N_v=v\,Q(v,{\cdot}),
\]
where \(w,x\) are integral vectors in the common flat lattice. Choose compatible geometric paths from the collar center to these two conifolds, crossing only the corresponding half-collar and a bounded component core.

Define the symmetric form
\[
B(u,v)=Q(u,Nv).
\tag{1}
\]
It is symmetric because \(N\) is infinitesimally symplectic. Suppose
\[
\Delta(w,x;N)
=\det
\begin{pmatrix}
B(w,w)&B(w,x)\\
B(x,w)&B(x,x)
\end{pmatrix}
\ne0.
\tag{2}
\]
All entries are integral, so \(|\Delta|\ge1\).

At the collar center, use the Hodge metric \(h\). Compatibility of \(h\) with the polarization gives an induced exterior-pairing inequality
\[
\begin{aligned}
|\Delta|
&=\left|
Q_{\wedge^2}\bigl(w\wedge x,(\wedge^2N)(w\wedge x)\bigr)
\right|\\
&\le \|\wedge^2N\|_h\,\|w\wedge x\|_h^2\\
&\le \|\wedge^2N\|_h\,\|w\|_h^2\|x\|_h^2.
\end{aligned}
\tag{3}
\]
The square in the middle line is the square of the wedge norm, not its fourth power.

Each chosen peripheral loop has hyperbolic length
\[
O\bigl(1+\log(1+L)\bigr).
\tag{4}
\]
Indeed a half-collar from its center to a fixed end cutoff has that length. The remaining core path and a loop at a fixed cutoff of the original cusp have uniformly bounded length. Collars beyond the adjacent component are never entered.

The horizontal Schwarz estimate bounds period-domain displacement by the length in (4). Projecting to the symmetric space and using the elementary transvection shear formula gives
\[
\|w\|_h,\ \|x\|_h\le C(1+L)^K.
\tag{5}
\]
The constants depend on the fixed Hodge type and bounded core geometry, not on the lengths of more distant collars. This is the same path-to-vector estimate used in the [integral collar argument](period-indefinite-collar.md#an-integral-minor-supplies-a-lower-bound), now applied to only two adjacent original cusps.

On the other hand, the [indefinite collar theorem](period-indefinite-collar.md#annulus-statement), evaluated at the center of this very collar, gives
\[
\|\wedge^2N\|_h\le C e^{-cL}.
\tag{6}
\]
Equations (2)–(6) imply
\[
\boxed{
1\le C(1+L)^{4K}e^{-cL}.
}
\tag{7}
\]
Thus \(L\) cannot tend to infinity.

**Local criterion.** An indefinite square-zero rank-two edge cannot degenerate if two original conifolds on its adjacent bounded cores have a nonzero minor (2) in a compatible geometric marking. No rate for the outer energy is required.

## The minor forced by a regular MUM attachment

The [zero-outer root classification](period-zero-tree-reduction.md) leaves the root tuple
\[
(Q_0,T_w,P),\qquad Q_0T_wP=I,
\]
where \(Q_0\) is conjugate to the fixed mixed monodromy \(Q\), so
\[
\operatorname{tr}Q_0=3.
\]
For the null MUM tree, the adjacent attachment is three-pointed: its boundaries are \(P^{-1}\), one original conifold \(T_x\), and a regular-unipotent child \(C\). According to the cyclic convention, take
\[
C=PT_x^{-1}
\quad\text{or}\quad
C=T_x^{-1}P.
\tag{8}
\]

These statements can be imposed directly on compatible short geometric loops. They do not require transporting the original long marked generators through the terminal subtree.

First, symplectic matrices satisfy \(\operatorname{tr}(g^{-1})=\operatorname{tr}g\). Therefore the root relation gives
\[
3=\operatorname{tr}(T_wP)=4+Q(w,Nw),
\qquad
\boxed{B(w,w)=-1.}
\tag{9}
\]
Second, regular unipotence gives \(\operatorname{tr}C=4\), whereas (8) gives
\[
\operatorname{tr}C=4-Q(x,Nx).
\]
Consequently
\[
\boxed{B(x,x)=0.}
\tag{10}
\]

Moreover \(Nx\ne0\). If \(Nx=0\), infinitesimal symplecticity also gives \(N_xN=0\), while \(NN_x=0\). Then
\[
(C-I)^2=(N-N_x)^2=0,
\]
contradicting regular unipotence. More precisely, under (10) there is the exact identity
\[
\boxed{(C-I)^3=N_{Nx},\qquad (C-I)^4=0,}
\tag{11}
\]
for either order in (8). To see this, put \(X=N_x\). The equations \(N^2=X^2=XNX=0\) give
\[
NXN=-N_{Nx}.
\]
Cubing \(N-X-NX\), or its reversed-order counterpart, yields (11).

The form \(B\) descends to a nondegenerate form of signature \((1,1)\) on \(V/\ker N\). By (9), the class of \(w\) is negative. By (10) and \(Nx\ne0\), the class of \(x\) is nonzero and null. The orthogonal complement of a negative vector in a two-dimensional form of signature \((1,1)\) is positive definite. Hence
\[
B(w,x)\ne0.
\]
Since this pairing is integral,
\[
\boxed{
\Delta(w,x;N)
=-B(w,x)^2\le-1.
}
\tag{12}
\]

The two probes in (12) lie precisely on the two components adjacent to \(P\). The local criterion therefore excludes a degenerating \(P\)-edge, independently of the length of \(C\).

## Coordinate form and the actual braid

The accepted root normalization has a symplectic basis \((p,r,w,d)\), with
\[
Q(p,r)=Q(w,d)=1,\qquad
P=I+N_d-N_r.
\]
For any adjacent original conifold vector
\[
x=(a,z,c,h)^t,
\]
not necessarily in a null-radical branch, direct substitution gives
\[
Nw=-d,\qquad Nx=ar-cd,
\]
and
\[
\bigl(B(u,v)\bigr)_{u,v=w,x}
=
\begin{pmatrix}
-1&-c\\
-c&a^2-c^2
\end{pmatrix}.
\]
Thus
\[
\boxed{\Delta(w,x;N)=-a^2.}
\tag{13}
\]

This gives a slightly more general adjacent-core test: any retained conifold with \(a\ne0\) already excludes degeneration of \(P\), regardless of deeper edges.

For a null radical \(k=r+\sigma d\), \(\sigma\in\{1,-1\}\), branch vectors satisfy \(x\in k^\perp\), so \(c=-\sigma a\). Then
\[
Nx=ak,\qquad
(C-I)^3=a^2N_k.
\tag{14}
\]
Regular MUM type forces \(a\ne0\), agreeing with the coordinate-free argument.

In the [actual 150-move null braid](period-null-radical-braid.md), the attachment conifold is
\[
x=t+2r=(-3,-1,3,2)^t,\qquad k=r+d.
\]
The new minor is explicitly
\[
\bigl(B(u,v)\bigr)_{u,v=w,x}
=
\begin{pmatrix}-1&-3\\-3&0\end{pmatrix},
\qquad \Delta=-9.
\tag{15}
\]
It yields the strengthened version
\[
9\le C(1+L_P)^{4K}e^{-cL_P},
\]
which is impossible as \(L_P\to\infty\).

## Why no MUM transport or uncontrolled marking enters

Use the center of the \(P\)-collar as base point. The root conifold \(W\) is reached through the root half of \(P\) and the root core. The attachment conifold \(X\) is reached through the other half of \(P\) and the attachment core. Both original ends remain genuine cusps, and fixed cusp cutoffs suffice to read their monodromy. The \(C\)-collar is another boundary of the attachment component; neither path crosses it.

The relevant root and attachment components are both three-pointed. Their stable cores therefore have the required bounded geometry. Any longer terminal collar, any deeper period normalization, and any behavior of the terminal model can affect neither the path bound (4) nor the fact that (12) is an integer.

Arbitrarily large twists at \(P\) also cause no loss. Since \(N^2=0\),
\[
B(P^mu,P^nv)=B(u,v)
\qquad(m,n\in\mathbf Z).
\tag{16}
\]
Thus replacing the two stems by bounded-angular ones can independently change the probes by \(P^m\) and \(P^n\) without changing their minor. A twist supported at \(C\) is disjoint from the chosen two peripheral paths. More intrinsically, the proof of (12) uses only the compatible short geometric pair-of-pants relations and the conjugacy types of \(Q_0,P,C,T_w,T_x\), so it does not rely on a bounded word relating them to the original fixed tuple.

## Consequence and remaining scope

Every classified null-radical tree with an independent regular MUM triple has this root–attachment arrangement. Its attachment length must tend to infinity in the stable degeneration, contradicting (7) and (12). Therefore
\[
\boxed{\text{The null-radical regular-MUM residual tree cannot occur.}}
\tag{17}
\]

This excludes arbitrary actual polarized maps with that stable tree. It does not require that they equal the explicit Eisenstein family on the MUM collar. The [terminal leaf construction](period-mum-eisenstein-leaf.md) and the [four-branch finite-boundary construction](period-four-branch-pole-model.md) remain valid on their stated subdomains: the former lacks the root-side conifold \(W\), while the latter has only one side of the \(P\)-boundary. Neither contains the two adjacent probes used in (12).

For a nonnull residual pattern, (13) supplies a new test whenever an adjacent retained original conifold has nonzero \(p\)-coordinate. Cases where every such probe has zero \(p\)-coordinate, or where the adjacent attachment retains no original conifold, are not settled here.

The [new certificate](period-adjacent-conifold-minor.py) checks the trace identities, the general coordinate minor, the null cubic identity, both product orders, the twist identity, and the actual value \(-9\). It checks only the algebra of this argument; the path localization and the use of the accepted collar estimate are proved above.
