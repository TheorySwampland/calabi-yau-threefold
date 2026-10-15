# The unsplit six-conifold carrier cannot attach

Date: 2026-10-16. Batch 34. The unsplit positive six-conifold component left open in the [preceding batch](period-six-constant-carrier.md) cannot occur along an unbounded-parameter polarized sequence of the actual ten-puncture family. Its complementary three-conifold–MUM side may subdivide arbitrarily. The proof allows its intermediate edges to have infinite-order monodromy and does not identify the limiting frames across those edges.

This excludes the unsplit seven-punctured carrier with Hodge degrees \((a,b)=(1,13/6)\). It does not yet classify further subdivisions of the six-conifold side itself, prove that the marked finite cut stays in the original MUM finite cluster, or reduce every arbitrary marked degeneration to the original five-conifold crossing.

## Statement and input

The actual cut has the constant side

\[
(W,D,R,S,U,V,F),\qquad
F=(WD)^{-1},\qquad RSUV=I.
\tag{1}
\]

Its complementary branch has the original MUM \(T_n\), three original positive conifolds, and finite external boundary

\[
K=F^{-1}=WD.
\]

Assume \(n\to\infty\), the constant side remains one component with a pure polarized limit, and that component has positive outer arrow. Its absolutely irreducible group is the fixed dense group \(H\). The [three-conifold MUM rank budget](period-global-tc3-budget.md) makes the entire complementary branch zero outer: its external displacement rank is two, whereas a positive complementary carrier would require rank four there.

Consequently the constant component carries all outer degree one. Its top character at \(F\) is one, and its necessary degrees are \(a=1,b=13/6\). The complementary branch has total middle degree \(5/6\). These are the exact starting data from the preceding batch, not a new existence assertion.

The proof uses three new inputs.

* The [carrier lattice lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) retains the exact ranks, Jordan blocks and symplectic signs of all bounded integral operators in the common frame of an absolutely irreducible carrier and its finite-edge cluster.
* The [canonical MUM quotient theorem](period-mum-canonical-quotient.md#limit-theorem) makes the original \(T_n\) tend to the identity on its own pure component. This uses its negative symplectic quotient on the canonical kernel line.
* The [two mixed-node ghost obstruction](period-two-mixed-ghost-exclusion.md#statement-and-orientation) excludes an exact positive regular MUM with two negative rank-one mixed nodes when its component group preserves the canonical line or canonical Lagrangian plane supplied by the MUM finite-cluster theorem.

The first input applies only across actual finite-order edges. The third applies to exact prelimit matrices on the component carrying \(T_n\); it does not require a common limiting frame with either neighboring component.

## Reduction of the complementary tree

Let \(C_0\) be the component on the complementary side incident to the finite \(K\)-edge. It is in the same finite cluster as the absolutely irreducible carrier in (1). The lattice lemma therefore applies to every peripheral operator of \(C_0\).

If \(C_0\) carries the original \(T_n\), this finite cluster contains both the MUM and the absolutely irreducible carrier. The accepted MUM finite-cluster theorem rules this out: every pure component of that cluster has zero outer arrow.

Otherwise consider the branch from \(C_0\) containing \(T_n\). It must contain at least one of the three conifolds, since a branch with only \(T_n\) and its attachment is unstable. It cannot contain all three, since the remaining root would have only \(K\) and one node. Thus it contains one or two conifolds.

A one-conifold MUM branch is impossible. Its actual quasi-unipotent node has unipotent displacement rank at least two for \(n\ge3\). This rank persists on \(C_0\), by the [finite-root retention argument](period-carrier-lattice-compactness.md#exclusion-of-a-one-conifold-mum-child-at-a-finite-root). But a pure zero-outer CY component has a unitary outer plane and a rank-two middle plane, so its unipotent peripheral displacement has rank at most one.

There remains exactly a two-conifold MUM branch. The third original conifold must lie on \(C_0\); a separate branch containing that single marking would be unstable. Hence

\[
C_0=(K,C,L),\qquad L=(KC)^{-1},
\tag{2}
\]

and the detached branch has the four markings \(T,C_1,C_2,L^{-1}\).

## Two exact triangle types

Use the integral symplectic splitting

\[
V=E\oplus F_0,\qquad
F_0=\langle w,d\rangle,\qquad
K|_E=I,\qquad
K|_{F_0}=
\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\tag{3}
\]

The outer plane of the pure root is \(E=\ker(K-I)\), since its top \(K\)-character is one. The original conifold acts trivially on this plane in the limit. The lattice lemma retains the vanishing integral operator

\[
(C-I)(K^2-K+I),
\]

so the actual conifold vector lies in \(F_0\), not merely in its limiting middle quotient. Write it as \(yw+td\). Its primitive integral norm

\[
q=y^2-yt+t^2
\]

is \(1\) or \(3\), by quasi-unipotence. Thus the [triangle classification](period-tc3-middle-triangle.md) gives the following two exact alternatives.

| Norm | Actual root node \(L|_{F_0}\) | Root middle degree | Detached \(TC^2\) degree |
| ---: | --- | ---: | ---: |
| \(1\) | Finite order four | \(1/12\) | \(3/4\) |
| \(3\) | \(-\tau_d^3\), after a constant symplectic change | \(1/3\) | \(1/2\) |

In both rows \(L\) is identity on \(E\). The full rank-four assertion uses lattice retention; the middle-quotient calculation by itself would permit an additional disappearing extension on \(E\).

## The finite-order-four alternative

If \(q=1\), the \(L\)-edge is actually finite. Hence the finite cluster containing the irreducible carrier extends to the boundary component of the remaining \(TC^2\) branch.

That branch has only four external markings. Its component adjacent to \(L\) either carries \(T\), or detaches \(T\) with exactly one conifold. The first case puts the carrier in the MUM finite cluster and is impossible. The second case is the one-conifold MUM child excluded by the retained-rank argument above.

This rules out the finite-order-four row. No comparison across an infinite-order edge is used.

## The infinite-order alternative and the only residual topology

If \(q=3\), the root node is

\[
L=I_E\oplus(-\tau_d^3).
\]

The opposite actual boundary of the remaining branch is

\[
B=L^{-1}=I_E\oplus(-\tau_d^{-3}).
\tag{4}
\]

Its square has a negative rank-one logarithm. The complementary branch is zero outer and its top boundary character is one. Thus the negative-eigenvalue plane is its middle plane. A polarized middle cusp cannot retain the negative logarithm in (4). Its node limit on that side is consequently \(I\oplus(-I)\).

The remaining \(TC^2\) branch has middle degree \(1/2\). The original \(T\) tends to identity on its own component by the canonical quotient theorem. The [four-point tree analysis](period-mum-canonical-quotient.md#consequence-for-a-residual-two-conifold-mum-branch) now gives precisely one remaining topology:

\[
\boxed{
\text{the triangle of degree }1/3
\;-\;
\text{a constant component carrying }T
\;-\;
\text{a two-conifold leaf of degree }1/2.
}
\tag{5}
\]

The two-conifold leaf has absolute vanishing pairing two. Its boundary has a positive nonzero logarithm on its negative-eigenvalue plane. Seen from the constant middle component, that boundary is its inverse, denoted \(X\), with negative rank-one logarithm.

It is essential to retain this topology rather than discard it by its limiting node values. On the middle component both nodes limit to \(I\oplus(-I)\), while each neighboring elliptic component retains a nonzero logarithm. Limiting finite monodromy at one end of an infinite collar does not imply finite monodromy at the other end. The degree distribution \((1/3,0,1/2)\) also sums to the required \(5/6\). Thus topology and energy alone leave (5).

## Exact exclusion of the constant middle component

On the actual middle component in (5), orient the peripheral relation as

\[
T_n B X=I.
\tag{6}
\]

Both \(B\) and \(X\) are identity on their two-dimensional positive-eigenvalue symplectic planes. On their negative-eigenvalue planes they are negative parabolic, with nonzero negative rank-one logarithm after squaring. For \(B\), this is (4). For \(X\), it follows from the exact product of the two positive conifolds of pairing two. These statements hold before taking a component limit.

The MUM finite-cluster theorem supplies an exact invariant canonical line

\[
\ell=\ker(T_n-I)
\]

or canonical Lagrangian plane

\[
P=\ker(T_n-I)^2
\]

for the group of this component. The [mixed-node ghost theorem](period-two-mixed-ghost-exclusion.md) excludes (6) in either case. Its mechanism is short enough to make the role of the exact flag explicit.

If \(\ell\) is preserved, \(B\) and \(X\) act on it with the same sign. If that sign is negative, both induced operators on \(\ell^\perp/\ell\) are identity, contradicting the nontrivial quotient of the regular MUM. If the sign is positive, the two quotient operators are negative parabolics with semisimple part \(-I\). Their product must be the inverse of the negative canonical MUM quotient, hence a positive unipotent. Trace two forces their vanishing lines to coincide; their negative widths then add, giving the opposite sign.

If only \(P\) is initially known to be invariant, each restriction \(B|_P,X|_P\) is an involution with one eigenvalue of each sign. Their product is the nontrivial unipotent \(T_n^{-1}|_P\). Each involution conjugates that product to its inverse and therefore preserves its unique eigenline, which is \(\ell\). This reduces to the preceding contradiction.

Thus the last infinite-order alternative is also impossible. The obstruction is a relation among exact matrices and their exact invariant flag, not a transfer of limiting identities across the two collars.

## Conclusion and scope

Both possible triangles attached to an unsplit positive carrier (1) are excluded. Therefore the actual six-conifold constant side cannot remain one positive-outer component in a stable degeneration of an unbounded sequence of the prescribed polarized representations.

The argument does not establish that the original finite cut is connected to the original MUM by finite edges. It proves that every possible complementary tree attaching to this particular unsplit carrier fails. It also does not exclude further subdivision of the six-conifold side, where its boundary component could cease to be the irreducible positive carrier needed to anchor the integral lattice in the same finite cluster.

The new exact calculations are recorded in [the middle-triangle certificate](period-tc3-middle-triangle.py), [the canonical-quotient certificate](period-mum-canonical-quotient.py), and the certificate accompanying the mixed-node ghost theorem. This note assembles those new results with the accepted finite-cluster and small-branch inputs. It introduces no new numerical inference and reruns no prior certificate.
