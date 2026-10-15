# Rank retention on a small conifold branch

Date: 2026-10-14. This note classifies the span dimensions of a branch containing two, three, or four original conifolds in the constant six-puncture representation. It proves that every dependent triple is an undecomposable rank-one anchor, even after arbitrary internal changes of marking. For a four-conifold branch it identifies the exact rank-two node and the radical position that permits its complete disappearance under semisimplification. That last position is a remaining alternative. A separate [exact braid certificate](period-null-radical-braid.md) realizes it as a topological cut; neither note asserts an actual polarized degeneration.

Continuation, 2026-10-16: [the two-cusp anchor](period-two-cusp-disk-anchor.md) controls a terminal semidefinite pair branch, while [the Eisenstein construction](period-mum-eisenstein-leaf.md) realizes the exact terminal MUM triple with all three original cusps infinite and arbitrary finite collar length. The latter is a local polarized model; [full-tree gluing](period-contact-gluing-scope.md) remains unproved.

Throughout, the five original conifolds are positive primitive unit transvections

\[
\tau_v=I+N_v,\qquad N_v=vv^tJ,
\]

and the polarization is \(S=-J\). A branch product \(P\) is oriented toward the component containing the distinguished puncture \(Q\); the branch itself sees \(P^{-1}\). A retained rank-one unipotent at the branch endpoint is called an anchor here. For a node with a finite part, an anchor after a finite cover is stated explicitly.

## Exact span restriction

Let a branch contain \(l\) conifolds, let \(W\) be the span of its transported vanishing vectors, and put \(s=\dim W\). The [exact parabolic index](period-tree-parabolic-index.md#root-invariant) gives

\[
\operatorname{rank}(P-I)=2s-l.
\tag{1}
\]

All node spectra in a stable polarized component limit have unit modulus after passing to a subsequence. This applies before normalization: bounded integral characteristic coefficients stabilize. The [constant-group congruence](period-crossing-congruence.md#unit-modulus-spectrum-forces-an-eigenvalue-one) excludes an independent four-vector branch in that situation.

The resulting possibilities are

| Conifold count \(l\) | Span dimension \(s\) | Exact node rank |
| ---: | ---: | ---: |
| \(2\) | \(2\) | \(2\) |
| \(3\) | \(2\) or \(3\) | \(1\) or \(3\) |
| \(4\) | \(3\) | \(2\) |

A pair with \(s=1\) cannot satisfy (1): two positive transvections on the same real line have a nonidentity positive product, whereas (1) would give rank zero. For \(l=4,s=2\), (1) would give \(P=I\). The complementary three-punctured root would then identify \(Q\), up to conjugacy and inversion, with a conifold, contradicting its mixed spectrum. Thus \(s=2\) is also impossible for a four-conifold branch.

These statements apply to each exact cut, and hence to arbitrary internal braids. They do not require a common frame for the independently normalized component limits.

## Pair

Write \(P=\tau_v\tau_w\) and \(m=\omega(v,w)\). The nontrivial reciprocal pair of eigenvalues has trace \(2-m^2\). Unit spectrum therefore gives \(|m|\le2\).

| Pairing | Exact pair representation | Boundary behavior in the pure leaf limit |
| --- | --- | --- |
| \(m=0\) | Commuting unipotent group on an isotropic plane | The semisimplification is trivial; no node anchor is forced |
| \(|m|=1\) | Irreducible on a symplectic plane, trivial on its complement | The node has finite order six; its two original conifolds survive |
| \(|m|=2\) | Irreducible on a symplectic plane, trivial on its complement | The node retains a rank-one unipotent part after a double cover |

In the last row, with \(u=v+(m/2)w\),

\[
P^2=I-2N_u.
\tag{2}
\]

Thus the branch orientation \(P^{-2}\) is positive. There is no further stable splitting of the three-punctured pair leaf. Its irreducible rank-two factor makes retention in the last two rows a full-character statement, not a conclusion from the node characteristic polynomial alone.

## Dependent triple

Suppose \(l=3,s=2\). The plane \(W\) is nondegenerate. Indeed, on an isotropic plane the three transvections commute and their product displacement is a positive sum of rank-one forms of rank two, contradicting (1).

Consequently the exact triple representation is the direct sum of an irreducible symplectic rank-two system on \(W\) and a trivial system on \(W^\perp\). Its product \(P\) has rank-one displacement and is nonidentity unipotent. Write

\[
a=\omega(u,v),\qquad b=\omega(v,w),\qquad c=\omega(u,w).
\]

The triple-product trace formula gives

\[
a^2+b^2+c^2+abc=0.
\tag{3}
\]

Every absolute pairing is at least three. If one pairing is zero, (3) forces all three to vanish, contradicting nondegeneracy. If \(|a|=1\), the remaining equation has the form \(b^2+c^2\pm bc=-1\), which is impossible. If \(|a|=2\), it has the form \((b\pm c)^2=-4\), which is also impossible. The same argument applies cyclically.

The orientation is determined algebraically. Direct multiplication gives, at the value (3),

\[
S(u,Pu)=-b^2<0.
\tag{4}
\]

Since \(P\) is a nonidentity rank-one unipotent, (4) says that its primitive form is negative. Thus \(P^{-1}\), the branch boundary, is a positive conifold.

Any further stable degeneration of this four-punctured branch would cut off two of its three original conifolds. In any internal marking, that pair would have product trace

\[
2-m^2\le-7,
\tag{5}
\]

whereas the new node must have unit-modulus spectrum. This is impossible. Internal braid complexity does not change the argument: the new geometric peripheral tuple still has the same two-dimensional span and still satisfies (3).

Therefore a dependent triple has no further stable degeneration compatible with the stated polarized component compactness. Its semisimple pure leaf limit retains the nonzero rank-one boundary. It supplies exactly the far-end anchor needed by the [rank-one collar argument](period-constant-zero-outer-exclusion.md#the-contact-estimate-retains-the-direction).

An independent triple has \(s=3\) and exact rank three instead. Its possible signed nodes are analyzed in the [positive-triple note](period-three-positive-node-sign.md); the anchor theorem just proved must not be applied to that case.

## Four-conifold node

Use the original vectors

\[
r=(0,0,1,0)^t,\qquad w=(0,1,3,0)^t,\qquad d=(0,0,0,1)^t,
\]

and write

\[
A=\tau_w\tau_d,\qquad Q=A^{-1}\tau_r.
\]

The finite plane \(F=\langle w,d\rangle\) is symplectic and orthogonal to \(r\). The exact complementary root has a one-dimensional invariant space, necessarily \(\mathbf Rr=\ker(Q-I)\). Its retained conifold vector therefore has the form

\[
v=q r+yw+td.
\tag{6}
\]

The characteristic polynomial of \(Q\tau_v\) has two roots equal to one and

\[
\operatorname{tr}(Q\tau_v)=3+y^2-yt+t^2.
\tag{7}
\]

Unit spectrum forces the Eisenstein norm in (7) to be zero or one. Norm zero gives \(v=\pm r\) by primitivity; then \(Q\tau_v=A^{-1}\tau_r^2\) has displacement rank three, contradicting (1). Hence

\[
y^2-yt+t^2=1.
\tag{8}
\]

The six solutions of (8) are permuted by \(A\), which fixes \(r\) and commutes with \(Q\). After such a conjugation and changing the sign of \(v\), reduce to \(v=d+q r\). Choose

\[
p=(-1,0,0,-3)^t.
\]

The ordered basis \((r,p,w,d)\) is unimodular symplectic, and in that basis

\[
Q=\operatorname{diag}\left(
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\begin{pmatrix}1&-1\\1&0\end{pmatrix}
\right).
\]

For \(T=Q\tau_{d+qr}\), direct multiplication gives

\[
(T-I)^3=q^2E_{12}.
\tag{9}
\]

If \(q\ne0\), this unipotent matrix has a block of size four and rank-three displacement. Thus \(q=0\). In particular, the retained conifold lies exactly in \(F\), among the six vectors in (8).

The four-conifold product consequently has the form

\[
\boxed{\ P=I+N_e-N_r,\qquad \omega(e,r)=0,\ }
\tag{10}
\]

where \(e\) is a primitive unit vector of \(F\); for the normalization \(v=d\), one has \(e=w+d\). Its displacement is square zero of rank two, with primitive signature \((1,1)\). This is an exact restriction on every admissible four-conifold cut, not only on the displayed original cut.

## Four-conifold radical

Let \(k\) generate the radical of the three-dimensional branch span \(W\). Since \(W=k^\perp\), the branch semisimplification is

\[
\mathbf1^2\oplus\sigma,
\qquad \sigma\text{ on }W/\mathbf Rk.
\tag{11}
\]

The rank-two factor is irreducible: the projected positive transvection vectors span its nondegenerate plane. The exact cut-and-glue invariant-space isomorphism gives

\[
\ker(P-I)=\mathbf Rr\oplus\mathbf Rk.
\]

Together with (10), this yields

\[
k=a r+b e,\qquad b\ne0.
\tag{12}
\]

The real pair \((a,b)\) is defined up to common nonzero scaling. It can be chosen to be coprime integral.

On the quotient in (11), the node has the following exact behavior:

| Radical position | Quotient node \(\sigma(P)\) |
| --- | --- |
| \(|a|<|b|\) | Nonidentity negative rank-one unipotent |
| \(|a|>|b|\) | Nonidentity positive rank-one unipotent |
| \(a=\pm b\) | Identity |

For example, when \(a\ne0\), the relations on \(W\) and on its quotient are

\[
a\omega(r,x)+b\omega(e,x)=0,
\qquad r\equiv-(b/a)e.
\]

Substitution in (10) gives the coefficient \((a^2-b^2)/a^2\) multiplying the positive rank-one form induced by \(e\). The case \(a=0\) gives the negative row directly, or by continuity.

For an unsplit polarized pure branch limit, the positive row cannot occur, since its inverse has the wrong conifold sign. The negative row retains a positive branch boundary. The zero row permits the node to disappear completely. In primitive integral normalization that remaining position is

\[
\boxed{\ k=r+e\quad\text{or}\quad k=r-e.\ }
\tag{13}
\]

The [150-move braid certificate](period-null-radical-braid.md) realizes the position (13) in the Hurwitz orbit of the fixed representation. This supplies an actual topological cut, not an actual polarized degeneration.

## Further splitting with nonzero quotient node

Suppose \(a^2\ne b^2\), so that \(\sigma(P)\ne I\). Root a further stable tree inside the four-conifold branch at its attachment puncture. If the pure limit of that attachment component loses the unipotent part of \(P\), its exact projected rank-two component representation must be reducible after character stabilization. Otherwise its irreducible character would retain the full Jordan form of \(P\). This reducible representation preserves the unique real fixed line of \(\sigma(P)\).

There are only three possible nonempty lists of proper child-branch sizes: \((2)\), \((3)\), and \((2,2)\). Their consequences are as follows.

* For \((2)\), the attachment component also retains two original conifolds. A pair with \(|m|=1\) has no real invariant line. A pair with \(|m|=2\) has scalar semisimple part \(-I\), which cannot balance the other unipotent boundaries on this component. For \(m=0\), all projected pair vectors and both retained vectors would lie on the same line; then the full branch quotient would be reducible, a contradiction. Thus this list cannot kill \(P\).
* For \((3)\), the attachment component retains one original conifold \(\tau_v\). Its projected vector lies on the fixed line of \(\sigma(P)\), or its projection is zero. In either case \(v\in\ker(P-I)=\langle r,e\rangle\). Therefore \(\tau_v\) commutes with \(P\), and the exact triple product \(P\tau_v^{-1}\), with the harmless order determined by marking, has square-zero displacement of rank at most two. Formula (1) forces that triple to have \(s=2\) and rank one. It is the undecomposable anchor proved above.
* For \((2,2)\), each pair must have \(m=0\) or \(|m|=2\). Exactly one pair of the latter type would again give an unmatched scalar part \(-I\). If both have \(m=0\), their projected vanishing vectors all lie on the same fixed line, contradicting irreducibility of the full branch quotient. Hence both pairs have \(|m|=2\). Each is a terminal leaf retaining a rank-one unipotent boundary after a double cover, by (2).

Thus a four-conifold branch with nonzero quotient node either retains that node on its attachment component, or contains a terminal dependent-triple anchor, or contains two terminal pair anchors after double covers. This assertion concerns retained Jordan directions. It does not turn the original exact rank-two edge (10) into a rank-one edge, and by itself it does not supply a collar theorem for that edge.

## Every internal edge of the four-conifold branch

There is a stronger restriction on a three-conifold child that does not assume the attachment component loses \(P\). Its complementary original conifold inside the four-conifold branch has transported vector \(x\in W\). With an appropriate peripheral order, the child product is \(C=\tau_x^{-1}P\), or a conjugate with the same spectrum and rank. Put

\[
u=\omega(r,x),\qquad v=\omega(e,x).
\]

Using (10) gives

\[
\operatorname{tr}(C)=4-u^2+v^2,
\qquad
\chi_C(X)=(X-1)^2\bigl(X^2-(2-D)X+1\bigr),
\qquad D=u^2-v^2.
\tag{15}
\]

The invariant lattice of the constant group is

\[
\Lambda=3\mathbf Zp+\mathbf Zr+\mathbf Zw+\mathbf Zd.
\]

All transported original vanishing vectors belong to \(\Lambda\). Hence \(u\in3\mathbf Z\), while \(v\in\mathbf Z\). Unit spectrum requires \(D\in\{0,1,2,3,4\}\). The only possible value is

\[
D=0.
\tag{16}
\]

Indeed, \(u^2-v^2=1\) forces \(|u|=1\); the value two is not a difference of integral squares; the value three forces \((|u|,|v|)=(2,1)\); and the value four forces \((|u|,|v|)=(2,0)\). Each positive possibility contradicts \(3\mid u\).

If \(a^2\ne b^2\), the further relation \(x\in k^\perp\) is \(au+bv=0\). Together with \(u^2=v^2\), it gives \(u=v=0\). Thus \(x\in\ker(P-I)\); the commuting calculation in the preceding section forces the child to be a dependent triple. Therefore **every three-conifold child of a nonnull four-conifold branch is an undecomposable rank-one anchor**, regardless of what happens to the attachment node in the normalized limit.

In the null case \(k=r\pm e\), the relation is instead \(v=\mp u\), and nonzero \(u\in3\mathbf Z\) is possible. More precisely, put \(v=\varepsilon u\) and normalize \(k=r-\varepsilon e\), where \(\varepsilon\in\{1,-1\}\). Direct multiplication gives

\[
(C-I)^3=u^2N_k.
\tag{17}
\]

If \(u=0\), the commuting argument again gives a dependent rank-one child. If \(u\ne0\), (17) forces a length-four unipotent block: the child is independent and its product is a positive MUM node. The integral cubic coefficient satisfies \(u^2\ge9\). This is the residual MUM possibility; it is not merely a failure to prove rank retention.

The null case admits no two-conifold internal edge. To prove this, complete \((r,e)\) to an integral symplectic basis. Every vector of \(W\cap\Lambda\) has its two dual coordinates divisible by three, since \(v=\mp u\). Hence every pairing of two transported branch vectors is divisible by three. A pair edge with unit spectrum would have \(m=0\). Its two projected vectors in \(W/\mathbf Rk\) are collinear, and at least one is nonzero, because the exact pair vectors are independent. Their product is therefore a nonidentity positive unipotent on that rank-two quotient.

The complementary pair has inverse product on the quotient, since \(\sigma(P)=I\). Its product consequently also has trace two, forcing its two vectors to have zero pairing; it too is a nonidentity positive unipotent. Two such products cannot be inverses. This contradiction excludes the pair edge.

The exhaustive list of possible internal edge types is thus

| Four-branch radical | Two-conifold child | Three-conifold child |
| --- | --- | --- |
| \(a^2\ne b^2\) | \(m=0\), \(|m|=1\), or \(|m|=2\), with the pair behavior above | Dependent rank-one anchor only |
| \(a=\pm b\) | Impossible | Dependent rank-one anchor or independent positive MUM node |

In particular, a null four-conifold branch can only split as one terminal three-conifold child and one original conifold on its attachment component. The triple cannot have a further pair edge, because that would also be a pair edge in the four-conifold branch. The independent MUM alternative in the second row remains open here; the difference-of-squares argument must not be used to turn it into a dependent triple.

## The terminal MUM leaf

In the independent MUM case of (17), the three child vectors span the same coisotropic space \(W=k^\perp\) as the four-conifold branch. Its semisimplification is

\[
\mathbf1^2\oplus\sigma_C,
\qquad \sigma_C\text{ on }W/\mathbf Rk.
\tag{19}
\]

The rank-two constituent is irreducible because the three projected vectors span this nondegenerate plane and the corresponding transvections have no common invariant line. The null four-branch node acts trivially on this quotient. Hence the child product \(C=\tau_x^{-1}P\) satisfies

\[
\sigma_C(C)=\tau_{\bar x}^{-1},
\qquad
\sigma_C(C^{-1})=\tau_{\bar x},
\qquad \bar x\ne0.
\tag{20}
\]

Nonvanishing follows from \(u=\omega(r,x)\ne0\), whereas every vector of the radical line has \(u=0\). Thus **the semisimplified MUM leaf retains a positive rank-one boundary** in its branch orientation. This is compatible with a nonconstant middle rank-two Hodge factor and trivial outer plane.

The leaf cannot split further. Its three pairings satisfy the same equation (3), since its rank-two quotient product is unipotent, and the projected representation is irreducible. Consequently each absolute pairing is at least three in every internal marking; a pair edge would have trace at most \(-7\). This also follows from the no-pair-edge result for the containing null branch.

Nevertheless its exact rank-four boundary remains **regular MUM**, with \((C-I)^3\ne0\). Equation (20) describes the Jordan form after semisimplification; it does not replace the exact collar monodromy by a rank-one transvection. The [rank-one collar theorem](period-rank-one-collar.md) therefore does not settle this last edge. A regular MUM collar estimate, or another argument controlling its extension data, is still needed.

## Original four-conifold example

For the original branch \((D,S,U,V)\), with vanishing vectors \((d,s,s+r,s+2r)\), one has

\[
P=DR^{-1}=I+N_d-N_r,
\qquad k=r+3d.
\]

This is the negative row of the radical table, with \((a,b)=(1,3)\). In \(W/\mathbf Rk\), the projected tuple is

\[
\bigl(\tau_d,\tau_s,\tau_{s-3d},\tau_{s-6d}\bigr),
\qquad P=\tau_d^{-8}.
\tag{18}
\]

The branch boundary is therefore \(\tau_d^8\), a retained positive rank-one unipotent. Its actual further split into the dependent triple \((S,U,V)\) and the single conifold \(D\) is the triple-anchor alternative above. This example is consistent with the previously constructed componentwise zero-outer tree; its simultaneous realization by actual period maps is excluded by the separate [collar argument](period-constant-zero-outer-exclusion.md).

The remaining new issue is the exact rank-two attachment edge, especially the null radical position (13). Neither an arbitrary rank-two collar extension nor an exclusion of that position is claimed here.
