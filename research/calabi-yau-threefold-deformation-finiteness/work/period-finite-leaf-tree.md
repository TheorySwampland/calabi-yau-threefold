# The actual order-ten leaf admits no pure CY component tree

Date: 2026-10-14. This extends the [actual finite-leaf Hodge exclusion](period-actual-finite-cluster.md#hodge-exclusion) to every further stable degeneration of that leaf. The finite puncture has the actual signed real class of \(R=Q_n^{-1}\), four other punctures are positive primitive integral conifolds, and arbitrary changing markings inside the leaf are allowed. No stable tree obtained from these data can have a pure polarized real weight-three VHS of Hodge numbers \((1,1,1,1)\) on every normalized component.

The argument uses the distinguished root alone. It does not assume that positive outer energy must remain on this side of a degeneration. It also allows a two-conifold node's nontrivial Jordan block to disappear under independent normalization.

## Hypothesis and scope

The exact leaf representation is

\[
(\tau_{v_1},\tau_{v_2},\tau_{v_3},\tau_{v_4},R),
\qquad
\tau_v=I+vv^tJ,\qquad S=-J,
\qquad R=Q^{-1},\quad Q=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4}.
\tag{1}
\]

Its four vanishing vectors are an integral basis, \(\chi_R=\Phi_{10}\), and the signed real finite class is the one computed in [the actual block](period-actual-finite-cluster.md#signed-finite-class). With the period-action convention \(e^{+2\pi i a}\), a pure CY-type Hodge flag fixed by \(R\) has exactly the following top and middle weight pairs:

\[
(a_R,b_R)=\left(\frac3{10},\frac1{10}\right)
\quad\text{or}\quad
\left(\frac9{10},\frac7{10}\right).
\tag{2}
\]

A normalized component limit means that, after a change of marking and an independent real symplectic conjugation for each component, its generator matrices and period maps converge on compact subsets. The limit is assumed to be a pure polarized VHS of the same rank and Hodge numbers. Such component limits are supplied for degenerating sequences of polarized variations by [the component compactness argument](period-component-energy.md). No integral lattice for a limiting representation, and no common-fiber identification between distinct limiting components, is assumed here.

Finite monodromy cannot lose its signed class in these limits. The relation \(R^{10}=I\) and its characteristic polynomial persist; its four eigenvalues remain distinct. On every eigenline the nonzero Hermitian pairing \(iS(z,\bar z)\) therefore keeps its sign. Thus (2) still applies at the finite puncture on its root component.

Every node matrix in the exact nearby restrictions is integral. Convergence after conjugation makes its characteristic coefficients converge, and these integer coefficients eventually stabilize. Consequently each limiting node has an integral characteristic polynomial, even though the component representation need not preserve a lattice. Its polarized puncture monodromy has unit-modulus spectrum: arbitrarily short cusp loops and the period-map length bound force zero translation length, as in [the short-curve argument](period-unipotent-neck.md#a-short-curve-has-quasi-unipotent-monodromy). The integral characteristic polynomial then gives quasi-unipotence by Kronecker’s theorem.

## Root and rank

Root the stable tree at the component carrying \(R\). Let \(r\) be the number of original conifolds retained on this root, and let \(k_1,\ldots,k_b\) be the numbers of original conifolds in the branches attached to it. A stable branch attached at a single node has at least two original markings. Root stability and the total of four markings leave exactly

\[
\begin{array}{c|c|c|c}
(k_1,\ldots,k_b)&r&\text{number of root punctures}&d=\deg K_{\log}\\ \hline
(2)&2&4&2\\
(3)&1&3&1\\
(2,2)&0&3&1.
\end{array}
\tag{3}
\]

The case with no further node is already excluded in the linked finite-leaf note. A branch containing all four conifolds would leave only two special points on the root, so it does not define a stable root. Branches in (3) may themselves contain further nodes.

The exact whole leaf has no invariant vector, and its external displacement ranks are \(1,1,1,1,4\). Therefore

\[
\dim H^1_{\mathrm{par}}=1+1+1+1+4-8=0.
\tag{4}
\]

The [exact Mayer–Vietoris identity](period-tree-parabolic-index.md#exact-gluing) gives zero parabolic cohomology on every exact cut component. For a collapsed branch with \(k_i\) vanishing vectors spanning a space of dimension \(s_i\), that identity gives

\[
\operatorname{rank}(P_i-I)=2s_i-k_i,
\qquad
\dim V^{\pi_1(\text{root})}=\sum_i(k_i-s_i).
\tag{5}
\]

Here the root sees the ordered positive product \(P_i\), while the detached branch sees its inverse. Since \(R\) has no eigenvalue one, the root invariant dimension is zero. Hence every branch collection in (3) is independent, and its exact root node has rank \(k_i\).

Rank retention in the normalized root can also be proved directly, without transporting the common-fiber Mayer–Vietoris sequence to the independent limits. The root has no invariant vector because its \(R\)-puncture has none. Its limiting displacement ranks are at most four at \(R\), one at each retained conifold, and \(k_i\) at the branch nodes. Thus their sum is at most

\[
4+r+\sum_i k_i=8.
\]

The self-dual rank-four Euler formula on the root gives

\[
0\le\dim H^1_{\mathrm{par}}(\text{root})
=\sum_p\operatorname{rank}(T_p-I)-8\le0.
\tag{6}
\]

Every upper bound is therefore attained. In particular, all retained conifolds remain nontrivial, every two-conifold root node retains rank two, and a three-conifold root node retains rank three. Equation (6) does not assert preservation of a Jordan block at an eigenvalue other than one.

All off-root branches are generated by at most three transported transvections and hence have a common fixed vector. Their normalized component limits have zero outer arrow by [the fixed-vector lemma](period-component-energy.md#fixed-vector-lemma). The proof below does not require this energy observation: the root itself is impossible even if its outer arrow is initially allowed to vanish.

## Nonzero arrow

Write the root Hodge chain and its two independent arrows as

\[
E=L\oplus M\oplus M^{-1}\oplus L^{-1},
\qquad
\alpha:L\longrightarrow M K_{\log},
\qquad
\beta:M\longrightarrow M^{-1}K_{\log}.
\tag{7}
\]

The splitting statements used below are statements about the actual VHS, not merely a decomposition of its holomorphic bundle. Its flat connection has the form \(D=D_h+\theta+\theta^\dagger\), where \(D_h\) preserves the Hodge summands. If an arrow and its adjoint vanish between two orthogonal groups of Hodge summands, each group is preserved by \(D\). Equivalently, these are polystable Higgs direct summands under the tame correspondence.

First suppose there is one branch, so \(r=1\) or \(2\). If \(\alpha=0\), the top line \(L\) is consequently a flat unitary summand. All retained conifolds act trivially on it. The product-one relation forces the branch node to act on \(L\) by the inverse of its \(R\)-eigenvalue, which is a primitive tenth root. But this node has an integral degree-four characteristic polynomial and an eigenvalue one, since it is a product of at most three transvections. It cannot also have a primitive tenth root: divisibility by the irreducible degree-four polynomial \(\Phi_{10}\) would remove the eigenvalue one. Thus \(\alpha\ne0\). A retained nontrivial conifold has nonzero middle residue, so \(\beta\ne0\) as well.

Now suppose the branch list is \((2,2)\). For a positive integral pair, put \(m=\omega(v,w)\). Its characteristic polynomial is

\[
\chi_{\tau_v\tau_w}(x)
=(x-1)^2\bigl(x^2-(2-m^2)x+1\bigr).
\tag{8}
\]

Unit-modulus limiting spectrum and integrality force \(m^2\in\{0,1,4\}\). Every eigenvalue of either limiting pair node is therefore a sixth root of unity.

If \(\alpha=0\), the flat top-line character would express a primitive tenth root at \(R\) as a product of two sixth roots, which is impossible. If \(\beta=0\), the two rank-two bundles \(L\oplus M\) and \(M^{-1}\oplus L^{-1}\) are flat summands: the Hodge metric connection and both Higgs directions preserve them. On the first summand the determinant character at \(R\) is

\[
\exp\bigl(2\pi i(a_R+b_R)\bigr)
=\exp(2\pi i\cdot2/5)
\quad\text{or}\quad
\exp(2\pi i\cdot3/5).
\tag{9}
\]

It has order five. At each pair node the determinant is a sixth root, again contradicting the product-one relation. Thus both arrows in (7) are nonzero in every root configuration.

Put

\[
A=\operatorname{pardeg}L,\qquad B=\operatorname{pardeg}M.
\]

Parabolic Chern–Weil now gives \(A>0\), the positive outer-arrow energy. The two nonzero arrow divisors have parabolic degrees

\[
B-A+d,\qquad d-2B.
\tag{10}
\]

## Finite-point order

At a finite puncture with source weight \(a\) and target weight \(b\), a holomorphic arrow on the finite uniformizing chart has coarse logarithmic parabolic order at least the least strictly positive representative of \(b-a\) modulo one. To see this, write the arrow as \(u^jdu\) on the chart \(t=u^m\). Its order downstairs is \((j+1)/m>0\), while equivariance requires \(j+1\equiv m(b-a)\pmod m\). This is the local order calculation used in [the constant-root note](period-constant-root-pair.md#divisor-bound).

Applying it to (2) gives

\[
\operatorname{ord}_R\alpha\ge\frac45,
\qquad
\operatorname{ord}_R\beta\ge
\begin{cases}
4/5,&(a_R,b_R)=(3/10,1/10),\\
3/5,&(a_R,b_R)=(9/10,7/10).
\end{cases}
\tag{11}
\]

At every retained conifold the outer arrow has order at least one. At all other punctures the parabolic logarithmic orders are nonnegative. These statements impose lower bounds only; additional zeros are allowed.

For a single branch, (10)–(11) and \(d=r\) give

\[
B-A\ge\frac45,
\qquad
B\le\frac{r-3/5}{2}.
\tag{12}
\]

For \(r=2\), the right upper bound is \(7/10<4/5\); for \(r=1\), it is \(1/5<4/5\). Both contradict \(A>0\). This excludes the first two rows of (3), with no classification of the three-conifold node and no assumption that its nilpotent part survives on the detached branch.

## Two pair nodes

It remains to bound the outer order at each node in the last row of (3). The following argument explicitly permits loss of a nontrivial Jordan block at eigenvalue \(-1\).

If \(m=0\), the independent pair has

\[
P=I+N_v+N_w,\qquad (P-I)^2=0,
\qquad
S(x,(P-I)x)=\omega(v,x)^2+\omega(w,x)^2.
\tag{13}
\]

The nonzero primitive form is positive definite. Its positive semidefinite cone is preserved by real symplectic conjugation and by limits; rank two is retained by (6). The limiting node would therefore have partition \([2,2]\) with positive primitive form. A polarized CY-type nilpotent of this partition requires a negative-definite primitive form, by [the nilpotent classification](period-node-sign.md#nilpotent-criterion). This case is impossible.

If \(|m|=1\), then \(P\) is finite of order six and its moving symplectic plane has the positive-pair signed class. For \(m=1\), in the basis \((v,w)\),

\[
P=\begin{pmatrix}0&1\\-1&1\end{pmatrix},\qquad
z=(1,\lambda)^t,\quad\lambda=e^{i\theta},\qquad
iS(z,\bar z)=-2\sin\theta.
\tag{14}
\]

Replacing a vanishing vector by its negative reduces \(m=-1\) to the same calculation. This signed finite class persists in the limit. If the moving plane occupies the outer Hodge pair, its top weight is \(1/6\) and the middle weight is zero. If it occupies the middle pair, the top weight is zero and the middle weight is \(5/6\). In both cases the outer logarithmic order is at least \(5/6\).

If \(|m|=2\), set \(u=v+(m/2)w\). Then

\[
P^2=I-2N_u.
\tag{15}
\]

The quadratic form \(S(x,(P^2-I)x)\) is negative semidefinite. This remains so under the normalization and in the limit. If the limiting \(P^2-I\) were nonzero, it would be a rank-one negative conifold, forbidden by the same nilpotent classification. Thus any pure CY component limit in this case must satisfy \(P^2=I\). Its characteristic polynomial remains \((x-1)^2(x+1)^2\), so its two nontrivial eigenvalues are \(-1\), and it is finite of order two. The negative eigenspace must occupy exactly one of the two conjugate Hodge pairs. The top and middle weights are consequently \((1/2,0)\) or \((0,1/2)\), giving outer order at least \(1/2\).

Hence every permissible limiting pair node has outer order at least \(1/2\). With two such nodes, \(d=1\), and (11), formula (10) yields

\[
B-A+1\ge\frac45+\frac12+\frac12,
\qquad
1-2B\ge\frac35.
\tag{16}
\]

Thus \(B-A\ge4/5\) and \(B\le1/5\), contradicting \(A>0\). The last row of (3) is excluded.

## Consequence

Every further stable tree of the actual order-ten leaf is excluded under pure polarized component convergence. Together with the prior exclusion of the unsplit leaf, there is no normalized component tree of the required Hodge type on this entire side of the actual separating curve.

**Uniform exclusion.** Let \(\gamma\) be the separating curve enclosing positions two through five after the fixed three-move braid in [the actual-block construction](period-actual-finite-cluster.md#outer-braid). There is an \(\epsilon>0\) such that every hypothetical polarized CY-type Hodge realization of every ten-puncture representation \(\rho_n\), \(n\ge1\), satisfies

\[
\ell_{\mathrm{hyp}}(\gamma)\ge\epsilon.
\tag{17}
\]

Indeed, otherwise there would be a sequence of such realizations with \(\ell(\gamma)\to0\). Stable compactness of the marked curves, allowing changes of markings on each side and twists about \(\gamma\), produces a stable four-conifold side rooted at this node. The established component compactness supplies its normalized pure polarized VHS limits, contradicting the root argument above. The defining outer braid is independent of \(n\), and the proof needs only integral node characteristic polynomials and the constant signed class of \(R\). Thus it applies whether \(n\) stays fixed, stays bounded, or tends to infinity. The constant is non-effective.

This conclusion uses neither a lower bound for this side's share of the outer energy nor a smoothing theorem for the hypothetical real component pair.

The result excludes this particular actual mixed finite-node escape. It does not classify all transported four-conifold blocks, control arbitrary separating curves of the full ten-puncture sphere, or bound the parameter \(n\). The real order-ten construction with the opposite signed finite class remains unaffected.

No earlier algebraic certificate was rerun: the new proof uses the previously established actual finite class, the exact tree identity, and the positive-pair formulas, together with the new root-character and divisor arguments above.
