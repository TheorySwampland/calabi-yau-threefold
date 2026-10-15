# A global rank budget for a three-conifold MUM branch

Date: 2026-10-16. Batch 33. Status: an exact small-branch calculation and a necessary reduction for arbitrary stable degenerations of the [ten-puncture family](period-mum-content-counterfamily.md) with \(n\to\infty\). No fixed crossing decomposition or distinguished mixed node is assumed.

Suppose a branch contains the original MUM marking \(T\) and exactly three original conifolds. Its complement contains **six** original conifolds. If this branch carries positive outer energy, that energy occurs on its boundary component. This component must have exactly three special points: one retained conifold, a child branch containing \(T\) and two conifolds, and the external attachment node. Their displacement ranks are respectively \(1,3,4\), and the rank-three node is positive MUM. In particular, the component is absolutely irreducible and has zero standard parabolic first cohomology.

This is a necessary residual configuration, not its exclusion. Zero standard parabolic cohomology is not interpreted as character rigidity.

## A short MUM-conifold product

Use \(J=\left(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\right)\), polarization \(S=-J\), and \(\tau_v=I+vv^tJ\). After an integral symplectic transport, put the MUM marking in its original form

\[
T=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix}.
\tag{1}
\]

Write a transported primitive conifold vector as \(v=(x,y,z,t)^t\). Direct multiplication gives

\[
\det(T\tau_v-I)=4n^2z^2.
\tag{2}
\]

For a shrinking curve the exact integral node monodromy is quasi-unipotent eventually. Its displacement determinant is at most \(16\), because all four eigenvalues have modulus one. Thus \(n\ge3\) forces \(z=0\). Under that condition,

\[
\chi_{T\tau_v}(X)
=(X-1)^2\bigl(X^2-(2+y^2)X+1\bigr).
\tag{3}
\]

The remaining reciprocal pair has unit modulus only if \(y=0\). Hence every such short pair satisfies

\[
\boxed{v=xe_1+tf_2,\qquad \gcd(x,t)=1,\qquad
\chi_{T\tau_v}(X)=(X-1)^4.}
\tag{4}
\]

Let \(B=T\tau_v\). Reversing the order gives a conjugate matrix. Its exact cubic is

\[
\boxed{(B-I)^3=4n^2(1-t^2)e_1e_1^tJ.}
\tag{5}
\]

For \(t\ne\pm1\), this is regular unipotent with cubic content at least \(4n^2\). For \(t=\pm1\), one instead has

\[
(B-I)^2=0,\qquad \operatorname{rank}(B-I)=2.
\tag{6}
\]

The primitive form in (6) is indefinite. Indeed, with \(N=\log B\), the symmetric matrix \(SN\) has a zero first row and column, while its remaining block is

\[
H=
\begin{pmatrix}
t^2-1&n(t^2+1)-tx&0\\
n(t^2+1)-tx&\frac23n^2(t^2-1)-2ntx+x^2&-2n\\
0&-2n&0
\end{pmatrix}.
\tag{7}
\]

At \(t=\pm1\), the lower-right two-by-two principal minor has determinant \(-4n^2\), and the full rank is two. Its nonzero inertia is \((1,1)\). A limit under real symplectic conjugacy cannot acquire two negative directions. The [CY nilpotent criterion](period-node-sign.md#nilpotent-criterion) consequently permits displacement rank at most one in any pure polarized component limit of (6).

When the \(TC\) pair is a child branch, its parent component sees the product \(B\), and the child sees \(B^{-1}\).

## The content argument for a new MUM node

The [isotropic orbit theorem](period-finite-cluster-escape.md#isotropic-orbit-theorem) only uses bounded normalized generators and an exact identity

\[
(U_j-I)^3=q_j u_ju_j^tJ,
\qquad u_j\in\mathbf Z^4\text{ primitive},\qquad |q_j|\longrightarrow\infty.
\tag{8}
\]

Its proof does not require \(U_j\) to be the original MUM puncture or require \(q_j>0\). Boundedness of the finitely many traces

\[
\operatorname{tr}\bigl((U_j-I)^3g_j^{-1}h_j\bigr)
=q_j\,\omega(g_ju_j,h_ju_j)
\tag{9}
\]

forces every integral pairing on the right to vanish, for generator words \(g,h\) of length at most three. The orbit span of \(u_j\) is an invariant isotropic line or Lagrangian plane. In the line case integral primitivity makes its character a sign character, and a cover of degree at most two supplies a fixed vector. In the plane case the [real Lagrangian obstruction](period-real-lagrangian-constant.md) applies after passing to a limiting plane. Both alternatives give zero outer energy.

Thus a positive-outer component cannot carry a bounded regular-unipotent peripheral satisfying (8). Applied to (5), this excludes a \(TC\) child node whenever \(t\ne\pm1\), without an irreducibility assumption or a claim that the original MUM remains on the component.

## Boundary rank budget

Let \(Y\) be the boundary component of a \(TC^3\) branch. Every proper child contains either at most three conifolds or the MUM and at most two conifolds. The [small-branch arguments](period-exterior-away-carrier.md#a-universal-small-mum-branch-congruence) apply independently of the former exterior decomposition: every component inside such a child has zero outer energy. Any positive outer energy in the \(TC^3\) branch therefore occurs on \(Y\).

Let \(D\) be the ordered product of the six complementary original conifolds. The external node on \(Y\) is \(D\); the product of the original markings inside the \(TC^3\) branch is \(D^{-1}\). The external displacement rank is at most four. No sharper bound follows merely from the six-conifold count.

A semisimple rank-four component with positive outer energy has no invariant vector. Its parabolic Euler inequality is

\[
\sum_{p\in Y}\operatorname{rank}(M_p-I)\ge8.
\tag{10}
\]

The original MUM cannot remain on \(Y\), by (8) with \(q_j=4n_j^2\). Stability therefore places it in a child containing either one or two conifolds.

If that child is \(TC\), the two remaining conifolds contribute total displacement rank at most two, whether retained separately or grouped in a further child. Together with the external bound four, (10) requires the \(TC\) node to retain rank at least two. For \(t=\pm1\), (6)–(7) prohibit that rank in a pure polarized limit. For \(t\ne\pm1\), (5), (8)–(9) force zero outer energy. This excludes the \(TC\) child.

The only remaining child is \(TC^2\). The last conifold stays on \(Y\), since a stable child cannot contain a single original marking. The \(TC^2\) node has displacement determinant divisible by \(2n\), by the all-word congruence \(T\equiv\tau_{f_2}^{-1}\pmod{2n}\). Quasi-unipotence bounds this determinant by \(16\), so it is eventually zero and the node rank is at most three. Thus

\[
\underbrace{3}_{TC^2\text{ node}}
+\underbrace{1}_{\text{retained conifold}}
+\underbrace{4}_{\text{external node}}
=8
\tag{11}
\]

is the full rank budget. Equality is forced everywhere. The retained rank-one transvection excludes the zero-middle-arrow splitting \(W\oplus W^\vee\), whose peripheral displacement ranks are even. The [Higgs-chain dichotomy](period-reducible-energy-stratum.md#reducibility-dichotomy) makes \(Y\) absolutely irreducible. Equality in (10) gives \(H^1_{\mathrm{par}}(Y,V)=0\).

The residual \(TC^2\) child, its rank-three node, and the six-conifold complementary product remain to be controlled. This does not bound the original parameter or classify every positive-outer carrier in the ten-point tree.

## The remaining node is positive MUM

There is a useful further local implication. If the semisimple character on the top Hodge line at the rank-three \(TC^2\) node is one, then this node must be a positive regular MUM node.

To see this, pass to a cover killing the semisimple part and use the [nilpotent classification](period-node-sign.md#nilpotent-criterion). A semisimple symplectic matrix has even displacement rank, so its nilpotent part cannot vanish. A length-two pair has conjugate primitive types \((3,1),(1,3)\); the eigenvalue one either occurs on both chains or neither, giving displacement rank two or four. For a single length-two block, rank three requires that block to have eigenvalue one and that the residual symplectic plane have no eigenvalue one. That residual plane carries the outer Hodge pair, contradicting top character one. The remaining partition is a single length-four block. Rank three makes its semisimple part the identity, and polarization fixes the positive MUM sign.

All components of the \(TC^2\) branch have zero outer arrow, so their top Hodge lines are flat unitary lines. The top characters at all three original unipotent markings are one. On each component the product of its peripheral top holonomies is one. Multiply these relations over the branch: the [collar Chern identity and vanishing collar energy](period-node-hodge-holonomy.md#degenerating-variation) cancel the two top holonomies at every internal node. The sole boundary top holonomy on the branch side is therefore one.

For completeness, this conclusion uses only flat unitary top lines on the small branch; no general mixed-Hodge cusp-character formula is needed there. Across the final collar it also makes the top Chern holonomy on \(Y\) equal to one. If its rank-three node were not MUM, the preceding classification would make it rank-one quasi-unipotent with a nontrivial finite outer character. The [rank-one cusp Chern calculation](period-exterior-tc3-complement-exclusion.md#chern-holonomy-at-a-rank-one-quasi-unipotent-cusp) identifies its top holonomy with the inverse of that nontrivial character, a contradiction. Thus the remaining node is positive MUM.

## Why the signed residue does not bound cubic content

Even if the remaining node \(B=T\tau_v\tau_w\) is positive MUM, its cubic content is not controlled by the congruence \(T\equiv\tau_{f_2}^{-1}\pmod{2n}\) alone. A product of one negative and two positive transvections can be regular unipotent with cubic content one. For example, take

\[
u=e_1,\qquad v=e_2+f_1,\qquad w=f_1+2f_2.
\]

Their pairings are \(\omega(u,v)=1\), \(\omega(v,w)=2\), and \(\omega(u,w)=1\). The product is

\[
M=\tau_u^{-1}\tau_v\tau_w=
\begin{pmatrix}
5&6&-1&-1\\
-3&-3&0&1\\
-4&-6&1&1\\
-2&-4&0&1
\end{pmatrix}.
\tag{12}
\]

It satisfies

\[
\chi_M(X)=(X-1)^4,\qquad
(M-I)^3=-kk^tJ,\qquad
k=(2,-1,0,2)^t.
\tag{13}
\]

Since \(k\) is primitive, its cubic content is one. This example remains valid modulo every \(2n\). Its MUM sign is negative; it is not asserted to be an actual positive \(TC^2\) node of the original family. It shows precisely that unipotence and the signed-three-transvection residue do not themselves force a growing divisor of the cubic matrix. A proof using the exact original \(T\), positivity, or attainable transported vectors would need additional information. The positive-MUM residual's cubic content remains unknown here.

## New calculation

The new [certificate](period-global-tc3-budget.py) checks (2)–(3), (5)–(7), the inertia witness, and (12)–(13). It does not rerun earlier certificates or sample stable degenerations.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-global-tc3-budget.py
```
