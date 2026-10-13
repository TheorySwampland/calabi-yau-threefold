# A zero-outer root must have an invariant vector

Date: 2026-10-14. This closes the zero-outer, no-invariant alternative for the root of any stable cut of the fixed six-puncture representation, including arbitrary internal braids. If the semisimplification of an exact root restriction admits a polarized real CY-type variation with zero outer Higgs arrow, then the exact root has a nonzero invariant vector. In particular the mixed puncture loses its rank-one unipotent part in that semisimplification.

The argument is algebraic after the Hodge splitting and the standard parabolic-cohomology formula. It does not exclude roots with invariant vectors, classify their collar gluing, or bound the original ten-puncture parameter.

## Setup

Use the fixed representation

\[
(W,D,S,U,V,Q),\qquad Q=(WDSUV)^{-1},
\]

from the [constant crossing construction](period-crossing-building.md). Its image \(H\) is absolutely irreducible and Zariski dense in \(\operatorname{Sp}_4\). The first five punctures are positive integral transvections, and

\[
\chi_Q(X)=(X-1)^2\Phi_6(X),\qquad
\operatorname{rank}(Q-I)=3.
\tag{1}
\]

Apply any internal change of marking and cut along any stable collection of disjoint essential circles. The root is the component containing the original \(Q\)-puncture. Collapse each connected branch away from it. Let \(t\) count the original conifolds retained on the root, and let \(k_i\) count the original conifolds in its branches. Then

\[
t+\sum_i k_i=5,\qquad 2\le k_i\le4.
\tag{2}
\]

All representations in the proof are first considered in the common fiber of this exact cut. In particular, a branch node is a product of the positive transported transvections belonging to that branch. This is distinct from gluing independently normalized component limits.

Let \(V_0\) be the exact root representation and suppose its semisimplification \(V_0^{\mathrm{ss}}\) underlies a polarized real weight-three variation with Hodge numbers \((1,1,1,1)\). The assertion is

\[
\boxed{\alpha=0\quad\Longrightarrow\quad
H^0(V_0)\ne0.}
\tag{3}
\]

For independently normalized component limits, this statement applies whenever integral-character stabilization identifies the limiting representation with the semisimplification of an exact root restriction, as in the [tree-index dichotomy](period-tree-parabolic-index.md#mixed-spectrum-lemma).

## No-invariant consequence

Suppose toward a contradiction that \(H^0(V_0)=0\) and \(\alpha=0\). The [tree-index theorem](period-tree-parabolic-index.md) gives

\[
H^0(V_0^{\mathrm{ss}})=0,\qquad
H^1_{\mathrm{par}}(V_0^{\mathrm{ss}})=0,
\tag{4}
\]

and says that every peripheral rank survives semisimplification. The vanishing vectors in each branch are independent, and its node has rank \(k_i\). Thus the root retains rank three at \(Q\), rank one at every original conifold, and rank \(k_i\) at its branch nodes.

A branch of size four is impossible. Its node belongs to \(H\), and its eigenvalues have absolute value one because it is a peripheral monodromy of the assumed variation. The [congruence theorem](period-crossing-congruence.md#unit-modulus-spectrum-forces-an-eigenvalue-one) forces an eigenvalue one, contrary to rank four. Therefore every branch has size two or three. Apart from the case with no cut, the possibilities are

\[
(t;(k_i))=(3;(2)),\ (2;(3)),\ (1;(2,2)),\ (0;(2,3)).
\tag{5}
\]

## The outer character

The zero-outer [Hodge splitting](period-reducible-energy-stratum.md#energy-coordinate) gives

\[
V_0^{\mathrm{ss}}=\mathcal U\oplus\mathcal M,
\tag{6}
\]

where \(\mathcal U\) is the real rank-two unitary subsystem of types \((3,0)+(0,3)\), and \(\mathcal M\) is the real rank-two middle subsystem. Both are nondegenerate symplectic summands. Since unitary monodromy is semisimple, the retained nontrivial unipotent block of \(Q\) lies in \(\mathcal M\). Consequently

\[
\operatorname{Spec}(Q|_{\mathcal U})=\{\zeta_6,\zeta_6^{-1}\},
\qquad
Q|_{\mathcal M}\text{ is a nontrivial unipotent.}
\tag{7}
\]

Both summands have no invariant vector by (4), and additivity of parabolic cohomology gives \(H^1_{\mathrm{par}}(\mathcal U)=0\). If \(m\) is the number of root punctures whose action on \(\mathcal U\) is nonidentity, the rank-two parabolic Euler formula gives

\[
0=\sum_p\operatorname{rank}(T_p|_{\mathcal U}-I)-4=2m-4.
\tag{8}
\]

Here every nonidentity action is a rotation and has displacement rank two. Thus exactly two root punctures act nontrivially on \(\mathcal U\). One is \(Q\). A retained conifold is unipotent and therefore acts trivially on the unitary summand. There is exactly one branch node acting nontrivially on \(\mathcal U\); call it the distinguished node.

The unitary rotations commute. The product relation on the root consequently gives

\[
P|_{\mathcal U}=(Q|_{\mathcal U})^{-1}
\tag{9}
\]

at this distinguished node, and every other branch node is the identity on \(\mathcal U\). In particular the outer character has image of order six. If there is no branch, (8) is already a contradiction.

## Recovering the exact splitting

The decomposition (6) also splits the exact root representation. This step is needed before reasoning about the individual branch transvections in the common fiber.

The real representation \(\mathcal U\) is irreducible because its \(Q\)-action has nonreal eigenvalues. The semisimple real representation \(\mathcal M\) is also irreducible: a direct sum of real one-dimensional characters would make its unipotent \(Q\)-action the identity. They are nonisomorphic, by (7), and both are self-dual.

Choose a simple nonzero submodule \(A\subset V_0\). Its dimension is two and its isomorphism type is either \(\mathcal U\) or \(\mathcal M\). If the alternating form vanished on \(A\), then \(A\) would be Lagrangian and the symplectic pairing would identify \(V_0/A\) with \(A^*\simeq A\). The semisimplification would consist of two isomorphic factors, contradicting (6). Thus \(A\) is nondegenerate and

\[
V_0=A\oplus A^\perp.
\]

The second summand is simple, so \(V_0\) is already semisimple. We can therefore write its exact orthogonal splitting as

\[
V_0=\mathcal U\oplus\mathcal M.
\tag{10}
\]

Every retained conifold acts trivially on \(\mathcal U\), so its vanishing vector lies in \(\mathcal M\).

## A two-conifold branch

Let the branch node be

\[
P=\tau_v\tau_w,
\qquad \tau_v=I+vv^tJ.
\]

The independent branch vectors have

\[
\operatorname{im}(P-I)=\langle v,w\rangle,
\qquad \operatorname{rank}(P-I)=2.
\tag{11}
\]

For example, if \(B=(v\ w)\) and \(a=\omega(v,w)\), then

\[
P-I=B
\begin{pmatrix}1&a\\0&1\end{pmatrix}
B^tJ,
\]

which proves (11) because \(B\) is injective and \(B^tJ\) is surjective.

At the distinguished node, its action on \(\mathcal U\) already has rank two, so its action on \(\mathcal M\) is the identity. Equation (11) then places both vectors in \(\mathcal U\). At every other two-conifold node, its action on \(\mathcal U\) is the identity, and (11) places both vectors in \(\mathcal M\). In either case, both individual transvections preserve (10).

This argument needs neither a separate finite-order classification for the pair nor a polarization-sign test at eigenvalue \(-1\).

## A three-conifold branch

A three-conifold node has rank three. It must therefore be the distinguished node, since a node acting trivially on \(\mathcal U\) has rank at most two. Equations (9) and (10) show that its action on \(\mathcal M\) has rank one and eigenvalues one, while its action on \(\mathcal U\) has primitive sixth-root eigenvalues. Hence

\[
\chi_P(X)=(X-1)^2\Phi_6(X).
\tag{12}
\]

Write \(P=\tau_u\tau_v\tau_w\), with independent integral vectors, and put

\[
a=\omega(u,v),\qquad b=\omega(v,w),\qquad c=\omega(u,w).
\]

The [positive-triple formula and integer descent](period-three-positive-node-sign.md#integral-small-trace) identify (12) with

\[
a^2+b^2+c^2+abc=1,
\qquad
\{|a|,|b|,|c|\}=\{1,0,0\}.
\tag{13}
\]

Thus two of the branch vectors span a nondegenerate symplectic plane \(E\), and the third lies in \(E^\perp\). Its transvection commutes with both of the first two. On \(E\), their product has primitive sixth-root eigenvalues; on \(E^\perp\), the remaining transvection is unipotent. Therefore \(E\) is exactly the canonical nonreal eigenspace of \(P\), which by (12) and (10) is \(\mathcal U\). The third vector lies in \(\mathcal M\). All three individual transvections preserve (10).

## Contradiction and consequence

Every retained conifold and every original generator in each collapsed branch now preserves the same proper symplectic splitting (10). Together these generate the full six-puncture image \(H\), after the chosen marking and common transports. This contradicts the absolute irreducibility of \(H\). It proves (3) for all patterns in (5), without enumerating braid words.

There are two further consequences.

* For any polarized root semisimplification, zero outer Higgs arrow is equivalent to existence of an invariant vector in the exact root. The reverse implication follows from persistence of invariant vectors under semisimplification and the [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma).
* In the zero-outer case, the exact root invariant space has dimension exactly one, since it lies in the one-dimensional kernel of \(Q-I\). Its polarized semisimplification has a two-dimensional fixed subspace: a nonzero fixed part is symplectic and hence even-dimensional, and (1) bounds it by two. The entire generalized \(1\)-eigenspace of \(Q\) is therefore fixed in the semisimplification. The mixed puncture becomes finite of order six, and its displacement rank drops from three to two.

The exact [root-invariant formula](period-tree-parabolic-index.md#root-invariant) additionally yields

\[
\sum_i(k_i-s_i)=1,
\qquad
s_i=\dim\langle\text{vanishing vectors in branch }i\rangle.
\tag{14}
\]

Thus exactly one collapsed branch has one linear dependence, and every other branch has independent vanishing vectors. This restricts the still-open invariant-root case; it does not supply its Hodge gluing or exclude its simultaneous realization with the other components.
