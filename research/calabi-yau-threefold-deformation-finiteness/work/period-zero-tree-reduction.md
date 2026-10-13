# A single residual root for a zero-outer constant tree

Date: 2026-10-14. This classifies the root of every zero-outer stable tree of the fixed constant-side representation, allowing arbitrary internal braids. The two configurations with a dependent triple are excluded by their unavoidable rank-one anchor. The only remaining root has one retained conifold and a four-conifold branch; its exact tuple is, up to the stated marking and conjugation, \((Q,W,DR^{-1})\). Its attachment node is an indefinite square-zero unipotent. Further subdivision of that branch remains a separate issue.

## Root statement

Use the fixed six-puncture representation
\[
(W,D,S,U,V,Q),\qquad Q=R(WD)^{-1},\qquad R=(SUV)^{-1},
\]
and the integral symplectic basis
\[
(p,r,w,d),\qquad
p=e_1+3f_2,\quad r=f_1,\quad w=e_2+3f_1,\quad d=f_2.
\]
Thus \(\omega(p,r)=\omega(w,d)=1\), and
\[
Q=
\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\oplus
\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\qquad
R=\tau_r,\quad W=\tau_w,\quad D=\tau_d.
\tag{1}
\]

Consider a stable degeneration of actual polarized CY-type variations in which this constant-side restriction is further cut along arbitrary internally marked curves. Suppose its \(Q\)-component has zero outer Higgs arrow. All other constant-side components already have zero outer arrow by the [congruence theorem](period-crossing-congruence.md).

**Theorem.** After a choice of root marking fixing the distinguished \(Q\)-boundary generator and simultaneous conjugation by a power of \(Q\), the exact root tuple is
\[
\boxed{(Q,W,P),\qquad
P=DR^{-1}=I+N_d-N_r.}
\tag{2}
\]
The root retains one original conifold, and its unique branch contains the other four. Their vectors span a three-dimensional coisotropic space. The node in (2) has partition \([2,2]\) and indefinite primitive form
\[
S(x,(P-I)x)=\omega(d,x)^2-\omega(r,x)^2,
\qquad S=-J.
\tag{3}
\]

This is a restriction on an actual zero-outer degeneration. It does not assert that the resulting tree exists. The [indefinite collar theorem](period-indefinite-collar.md) additionally excludes the unsplit two-component pattern; further internal branch edges are therefore necessary.

## Three possible invariant roots

The [zero-root theorem](period-root-zero-exclusion.md) proves that the exact root has invariant dimension one and its semisimplification has fixed dimension two. The exact fixed line is
\[
\ker(Q-I)=\mathbf Rr.
\]
The limiting \(Q_0\) is finite of order six. Its one-eigenvalue plane is exactly the fixed plane of the semisimple root, and its other real symplectic plane carries the nontrivial rank-two constituent.

For a collapsed branch let \(l\) be its original conifold count and \(s\) the dimension of its vanishing-vector span. The [tree-index formula](period-tree-parabolic-index.md) gives
\[
\operatorname{rank}(P_l-I)=2s-l,\qquad
\sum_{\text{branches}}(l-s)=1.
\tag{4}
\]
A two-conifold branch is independent: if its vectors were proportional, its product would be a nonidentity positive transvection, whereas (4) would give rank zero. A four-conifold branch has \(s\le3\) by the congruence obstruction; \(s=2\) would make its product the identity, impossible because its complementary root has only \(Q\) and one conifold.

Consequently the complete list before collar compatibility is
\[
\begin{array}{c|c|c}
\text{Branch size}&\text{Retained conifold count}&\text{Dependent branch}\\ \hline
(3)&2&\text{Triple of span two}\\
(2,3)&0&\text{Triple of span two}\\
(4)&1&\text{Four vectors of span three}.
\end{array}
\tag{5}
\]
The case with no cut is excluded by the already established obstruction to the whole six-puncture representation.

## The dependent triple cannot subdivide

Let a dependent triple have nondegenerate span \(E\) of dimension two and product \(B\). Its exact representation is the direct sum of its irreducible rank-two transvection representation on \(E\) and the trivial plane \(E^\perp\). The span cannot be isotropic, since then three positive commuting logarithms would give rank two, contrary to (4). Its product has nonzero displacement rank one.

For its three pairings \(a,b,c\), the triple-product formula gives
\[
a^2+b^2+c^2+abc=0.
\tag{6}
\]
All three absolute values are at least three. A zero value would force all to vanish; a smallest value one or two makes the left side, after arranging the negative product, respectively positive or \(4+(|b|-|c|)^2\).

This remains true after every internal marking. Every possible further split of this four-punctured branch cuts off a pair, whose product would have trace
\[
2-m^2\le-7
\]
on \(E\). It cannot have unit-modulus spectrum. The branch therefore remains a single component. Its semisimple exact character retains its nonidentity rank-one boundary in every normalized pure limit. The [branch calculation](period-zero-outer-branch-rank.md) also proves that \(B\) is a negative transvection, so the branch sees the positive inverse. This is an unavoidable rank-one anchor.

## Both dependent-triple root patterns are impossible

Write \(B_j=I-c_jN_{v_j}\), \(c_j>0\), for this branch product in the common exact root frame. A pure CY-type root limit cannot retain its negative conifold sign. Therefore \(B_j\) converges to the identity after root normalization.

A useful exact observation identifies its disappearing direction. After integral-character stabilization, the root limit is the semisimplification of an exact root restriction. That restriction fixes \(r\), and its composition filtration is
\[
\mathbf Rr\subset r^\perp\subset V,
\]
with trivial first and last factors. Since \(B_j\) is the identity in the semisimplification, it acts trivially on \(r^\perp/\mathbf Rr\). It already fixes \(r\), so its vanishing vector lies in \(r^\perp\); a nonzero image modulo \(r\) would give a nontrivial quotient transvection. Thus
\[
\mathbf Rv_j=\mathbf Rr.
\tag{7}
\]

In the first row of (5), the root retains two original conifolds. Its semisimple relation consists of these two conifolds, the identity at the triple node, and the finite \(Q_0\). The nontrivial \(Q_0\)-plane must carry a nonidentity transvection: a product of identity matrices could not cancel \(Q_0\). This rank-two factor is nonconstant and must be the middle Hodge plane. The root outer plane is therefore
\[
E_{\mathrm{out}}=\ker(Q_0-I).
\tag{8}
\]

In the second row, the pair branch has a finite order-six node, because its root-side limit is \(Q_0^{-1}\). Its pairing has absolute value one. The pair leaf is semisimple and nonconstant on that finite plane, so its outer node character is one. The [finite Hodge-character matching theorem](period-node-hodge-holonomy.md) forces the same outer character on the root. This again gives (8).

The root top Hodge line is flat because its outer arrow vanishes. The [anchored rank-one ghost theorem](period-constant-zero-outer-exclusion.md#a-surviving-rank-one-direction) says that every limiting unit vanishing direction at this edge must be orthogonal to that outer real plane. But (7) and \(Q_jr_j=r_j\) put every such direction in \(\ker(Q_0-I)=E_{\mathrm{out}}\). This plane is nondegenerate. A nonzero real vector in it cannot be orthogonal to it. The contradiction excludes both dependent-triple rows of (5), including arbitrary internal braids and varying exact root restrictions.

## The remaining retained vector is finite

Only the third row remains. Put its retained primitive vector in the coordinates of (1):
\[
a=(x,z,y,h)^t.
\]
The root fixes \(r\), so \(x=\omega(a,r)=0\). Its four-conifold branch node has rank two by (4). Since \(P=(Q\tau_a)^{-1}\), the direct trace formula is
\[
\operatorname{tr}(Q\tau_a)=3+E(y,h),
\qquad E(y,h)=y^2-yh+h^2.
\tag{9}
\]
The characteristic polynomial has a factor \((X-1)^2\). Unit-modulus spectrum and integrality force \(E(y,h)=0\) or \(1\).

If the norm is zero, \(a\) is a nonzero multiple of \(r\). The product \(Q\tau_a\) then has a nontrivial unipotent block on \(\langle p,r\rangle\) and the primitive-sixth-root block on \(\langle w,d\rangle\), giving rank three, a contradiction.

The six integral norm-one vectors form one orbit under the finite factor of \(Q\). Conjugating by a power of \(Q\), and changing the harmless sign of the transvection vector, reduces to
\[
a=zr+w.
\]
In the same ordered basis, direct multiplication gives
\[
(Q\tau_{zr+w}-I)^3=-z^2E_{21}.
\tag{10}
\]
Its characteristic polynomial is \((X-1)^4\). If \(z\ne0\), (10) forces a regular unipotent block and rank three. The required rank two therefore gives \(z=0\). Hence the retained conifold is \(W\), and
\[
P=(QW)^{-1}=DR^{-1},
\]
proving (2).

The root semisimplification is the nonconstant elliptic pair representation on \(\langle w,d\rangle\), with trivial outer plane \(\langle p,r\rangle\). For example, the symplectic normalization \(p\mapsto\epsilon^{-1}p\), \(r\mapsto\epsilon r\), fixing \(w,d\), sends the root tuple to \((Q_0,W,D)\). Its middle energy is \(1/6\), as for the earlier pair leaf.

## An integral restriction on the branch radical

Let \(S_B\) be the span of the four transported branch vectors. Its radical is a rational line \(\mathbf Qk=S_B^\perp\). Since \(P\) fixes that line,
\[
k=ar+bd,\qquad \gcd(a,b)=1.
\tag{11}
\]
Here \(a,b\) may be chosen integral. One has \(b\ne0\): if \(k=r\), all four branch generators and the retained \(W\) would fix \(r\), contrary to irreducibility of the whole constant representation.

There is a further finite denominator restriction. Hurwitz moves preserve the integral span of the full vanishing tuple, which is
\[
\Lambda=3\mathbf Zp+\mathbf Zr+\mathbf Zw+\mathbf Zd.
\]
If \(\Lambda_B\) is the branch vanishing lattice, then
\[
\Lambda=\mathbf Zw+\Lambda_B,\qquad
\Lambda_B=\Lambda\cap k^\perp.
\tag{12}
\]
Pairing the first equality with \(k\) gives
\[
|b|\mathbf Z
=\omega(k,\Lambda)
=\gcd(3a,b)\mathbf Z.
\]
Since \(a,b\) are coprime,
\[
\boxed{|b|\in\{1,3\}.}
\tag{13}
\]
Moreover
\[
[S_B\cap L:\Lambda_B]=3/|b|.
\tag{14}
\]
Indeed the respective images of \(L\) and \(\Lambda\) under the primitive functional \(\omega(k,-)\) have index \(|b|\), while \([L:\Lambda]=3\).

The [branch classification](period-zero-outer-branch-rank.md#every-internal-edge-of-the-four-conifold-branch) supplies the remaining internal topology. A nonnull radical \(a^2\ne b^2\) permits pair edges with pairing \(0,1,\) or \(2\) in absolute value, and only a dependent triple as a three-conifold child. A null radical is \(k=r\pm d\); it permits no pair edge and can have one dependent triple or one independent MUM triple. This last MUM possibility is not removed by the rank-one ghost theorem.

## The finite residual tree pattern

After excluding the unsplit four-conifold branch, the remaining internal combinatorial lists are finite:

| Four-branch radical | Proper child-branch size | Exact terminal edge |
| --- | --- | --- |
| \(a^2\ne b^2\) | \((2)\) | One pair node with \(\lvert m\rvert\le2\) |
| \(a^2\ne b^2\) | \((2,2)\) | Two pair nodes with \(\lvert m\rvert\le2\) |
| \(a^2\ne b^2\) | \((3)\) | One dependent-triple rank-one node |
| \(a=\pm b\) | \((3)\) | One dependent-triple rank-one node or one independent regular MUM node |

The table lists necessary residual patterns, not claimed realizations of every row. Pair leaves are already three-punctured; either kind of triple leaf has no further admissible pair cut. If a nonnull branch attachment loses its quotient node, the branch calculation further restricts the second row to two \(|m|=2\) leaves and excludes the first row in that situation.

For the regular MUM alternative, its rank-two semisimplification does retain a positive rank-one branch boundary. Indeed \(C=\tau_x^{-1}P\) and \(\sigma(P)=I\), so \(\sigma(C^{-1})=\tau_{\bar x}\ne I\). The exact rank-four collar is still regular MUM, with \((C-I)^3\ne0\); the rank-one collar estimate cannot be applied to that collar merely from the semisimplified boundary. See the [terminal MUM calculation](period-zero-outer-branch-rank.md#the-terminal-mum-leaf).

Every residual pattern retains the indefinite attachment edge (2). Its length must be at most logarithmic in the longest internal collar by the [indefinite estimate](period-indefinite-collar.md#scale-restriction-and-the-constant-side). This forces a scale hierarchy but does not exclude all rows of the table.

## A concrete null target

The null position is compatible with the currently used local arithmetic constraints. Set
\[
k=r+d,\qquad f=p-w,
\]
and take four primitive vectors
\[
v_1=3f+2k,\quad
v_2=-d,\quad
v_3=3f-d,\quad
v_4=6f-d-k.
\tag{15}
\]
They belong to \(\Lambda\), have \(q(v_i)=1\) for the invariant quadratic form, and satisfy
\[
\boxed{\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4}
=DR^{-1}.}
\tag{16}
\]
Their span is \(k^\perp\), and together with \(w\) they generate exactly \(\Lambda\). Cutting off the last three gives an independent positive MUM product \(C\) with
\[
(C-I)^3=9N_k.
\tag{17}
\]

Equations (15)–(17) are exact positive factorizations and lattice identities; they alone do not prove that the displayed abstract tuple belongs to the original Hurwitz orbit. A separate [150-move braid certificate](period-null-radical-braid.md) now realizes the same null-radical and nested-MUM pattern by a different tuple. In the split basis (1), put
\[
s=(-3,-3,1,9)^t,\qquad
t=WD^7s=(-3,-3,3,2)^t.
\]
The exact braid carries the original tuple to
\[
(w,d,t,t+r,t+2r),
\qquad
\tau_d\tau_t\tau_{t+r}\tau_{t+2r}=DR^{-1},
\]
whose four-branch radical is \(k=r+d\). The contiguous triple has product
\[
C=\tau_d\tau_t\tau_{t+r},\qquad
\operatorname{rank}(C-I)^j=(3,2,1,0)\quad(j=1,2,3,4),
\qquad (C-I)^3=9N_k.
\]
On \(k^\perp/k\), its branch boundary is the positive transvection
\[
\sigma(C^{-1})=\tau_{\overline{t-2d}}.
\]
Thus the null position and its terminal regular MUM edge are actual topological cuts of the fixed representation. This establishes neither a polarized variation on the full plumbing nor an actual polarized degeneration. The unresolved collar remains regular MUM, despite its positive rank-one semisimplified boundary.

For comparison, the standard actual four-branch radical is \(r+3d\). Its semisimple middle system is realized explicitly by the [elliptic surface with \(I_8+4I_1\) fibers](period-four-branch-elliptic.md). The unsplit simultaneous gluing is nevertheless excluded by the indefinite collar theorem. This separates componentwise Hodge feasibility from a smoothing of the full constant side.

The new [root and abstract-factorization certificate](period-zero-tree-reduction.py) checks (9), (10), the norm-one orbit, and the null factorization and lattice claim (15)–(17). The separate [braid certificate](period-null-radical-braid.py) checks the actual topological cut and its nested regular MUM edge. No old certificate is rerun. This finite list of tree types does not bound all transported branch tuples, all collar scales, or the global parameter \(n\).
