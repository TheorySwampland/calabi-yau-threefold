# Free reflection actions on a fixed cover

Date: 2026-10-12. Status: two derived actual-geometry reductions with proofs; neither proves finiteness of all free reflection actions. Independent review remains pending.

For a fixed strict Calabi–Yau threefold with finite fundamental group, finiteness of free-involution conjugacy classes is equivalent to finiteness of their quotient deformation classes. Thus infinitely many free conjugacy classes on one fixed cover would already contradict the original deformation-finiteness assertion. In the rank-four reflection case, each individual involution has a virtually cyclic centralizer; that stabilizer bound does not count its possible conjugacy classes.

## A fixed-cover equivalence

Fix a smooth projective strict Calabi–Yau threefold \(Y\) with finite fundamental group. Consider any collection \(\mathcal I\) of free involutions whose quotients are strict Calabi–Yau threefolds, closed under conjugation in \(\operatorname{Aut}(Y)\). For \(s\in\mathcal I\), write
\[
X_s=Y/\langle s\rangle,
\qquad
\mu(X_s)=\min\{A^3:A\text{ is an ample line bundle on }X_s\}.
\tag{1}
\]
The minimum exists because the set is a nonempty set of positive integers.

**Theorem.** The following are equivalent:

1. \(\mathcal I\) has finitely many \(\operatorname{Aut}(Y)\)-conjugacy classes.
2. The varieties \(X_s\) have finitely many isomorphism classes.
3. The varieties \(X_s\) have finitely many smooth deformation classes in the relation of the input problem.
4. The integers \(\mu(X_s)\) are bounded.

The implication from deformation finiteness uses the fixed-deformation-class boundedness theorem established in [quotient-cone-action.md](quotient-cone-action.md#result). No rank-four or Lorentz-form assumption is needed for this equivalence.

### Only finitely many integral periods occur

Put
\[
L=H^3(Y,\mathbb Z)/\mathrm{torsion},
\]
with its unimodular alternating cup-product form \(Q_Y\). The image of \(\operatorname{Aut}(Y)\) on \(L\) is finite: all of \(H^3\) is primitive because \(H^5(Y,\mathbb Q)=0\), so Hodge isometries preserve the positive definite Hodge metric and form a compact group; its intersection with an integral matrix group is finite. See the full argument in [quotient-lorentz-hodge.md](quotient-lorentz-hodge.md#finite-hodge-image).

There are consequently finitely many possible operators \(u=s^*|_L\). For a fixed \(u\), let
\[
\pi_s:Y\longrightarrow X_s,
\qquad
M_s=\pi_s^*\bigl(H^3(X_s,\mathbb Z)/\mathrm{torsion}\bigr)
\subseteq L^u.
\]
Transfer gives
\[
2L^u\subseteq M_s\subseteq L^u.
\tag{2}
\]
Indeed, pullback followed by transfer is multiplication by two downstairs, while transfer followed by pullback is \(1+u\) upstairs. These formulas remain valid after taking torsion-free quotients. The rational pullback is an isomorphism onto the invariant part.

The group \(L^u/2L^u\) is finite, so (2) leaves only finitely many intermediate lattices \(M_s\). Their Hodge filtrations are inherited from the fixed Hodge structure on \(L\), and the downstairs polarization is
\[
Q_{X_s}=\tfrac12Q_Y|_{M_s}.
\tag{3}
\]
Thus the quotients occupy finitely many integral polarized \(H^3\)-period points. In the reflection case \(h^{1,1}(Y)=h^{2,1}(Y)=4\), all have \(h^{1,1}(X_s)=h^{2,1}(X_s)=3\), so the relevant period lattices have rank eight.

### Counting covers over one quotient

Set \(N=|\pi_1(Y)|\). For each quotient \(X_s\), the covering exact sequence makes \(\pi_1(X_s)\) a finite group of order \(2N\).

Fix an isomorphism class \(X\) among these quotients. A quotient map from \(Y\) to \(X\) defines a connected étale double cover, classified by an index-two subgroup of \(\pi_1(X)\). There are finitely many such subgroups. Two quotient maps defining isomorphic covers over \(X\) have conjugate deck involutions on \(Y\). Therefore only finitely many conjugacy classes in \(\mathcal I\) can give that fixed quotient isomorphism class.

More explicitly, the number of index-two subgroups is
\[
2^{\dim_{\mathbb F_2}H^1(\pi_1(X),\mathbb F_2)}-1\le2N-1.
\tag{4}
\]
For simply connected \(Y\), there is exactly one such subgroup, so quotient isomorphism is equivalent to conjugacy of the involutions. The finite-fundamental-group version is sufficient for the intermediate covers used in [quotient-zero-period.md](quotient-zero-period.md#intermediate-cover-scope).

### Completing the equivalence

Conjugate involutions give isomorphic quotients, so (1) implies (2). Equation (4) gives the converse. Clearly (2) implies (3) and (4).

If (3) holds, the fixed-deformation-class boundedness theorem makes the finite union of those deformation classes algebraically bounded. Choose relative ample line bundles in the finitely many bounding families. Their top self-intersections have finitely many values, which proves (4).

Finally, assume (4). [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Theorem 4.2, pp. 696–697](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf), proves finiteness of polarized pairs at a fixed integral period point when the ample cube is bounded. His definition requires trivial canonical bundle and vanishing intermediate \(H^i(\mathcal O)\), not simple connectivity. Apply that theorem to the finitely many periods supplied by (2)–(3), choosing an ample line bundle of degree \(\mu(X_s)\) on each quotient. This gives (2), completing the proof. \(\square\)

In particular, infinitely many free reflection conjugacy classes on one of the fixed fibers selected in [quotient-zero-period.md](quotient-zero-period.md) cannot all be absorbed into finitely many quotient deformation classes. Their minimum ample cubes would have to be unbounded. Infinite nonabelian cohomology \(H^1(C_2,K_3(Y))\) alone still does not give this conclusion: infinitely many of its classes would have to be realized by free lifts.

### Extension to all finite free quotient groups

**Corollary.** The same four conditions are equivalent for any conjugacy-stable collection \(\mathcal G\) of finite subgroups \(G\le\operatorname{Aut}(Y)\) acting freely with strict Calabi–Yau quotients, with \(X_G=Y/G\) in place of \(X_s\). In particular, the group and its order need not be fixed.

**Proof.** The orders \(m=|G|\) are uniformly bounded. To include the possible torsion in \(H^2(Y,\mathbb Z)\), apply the [Euler-index and congruence bound](finite-quotient.md#order-bound-from-a-deformation-class) to the fixed simply connected universal cover \(\widetilde Y\): the composite \(\widetilde Y\to Y\to X_G\) is a free Galois cover with deck group of order \(Nm\), where \(N=|\pi_1(Y)|\). Thus
\[
Nm\mid\iota_\chi(\widetilde Y)^2
\bigl|\mathrm{GL}_{b_2(\widetilde Y)}(\mathbb F_3)\bigr|.
\]
The cover \(\widetilde Y\) is again a strict Calabi–Yau threefold.

Let \(P_G\) be the image of \(G\) on the fixed lattice \(L\). The finite image of \(\operatorname{Aut}(Y)\) on \(L\) gives only finitely many possibilities for \(P_G\). Transfer gives
\[
mL^{P_G}\subseteq
M_G:=\pi_G^*\bigl(H^3(X_G,\mathbb Z)/\mathrm{torsion}\bigr)
\subseteq L^{P_G},
\qquad
Q_{X_G}=\tfrac1m Q_Y|_{M_G}.
\]
The finitely many choices of \(m\) and \(P_G\) therefore give finitely many integral polarized periods, exactly as above.

For a fixed quotient isomorphism class \(X\), the finite group \(\pi_1(X)\) has only finitely many subgroups, hence only finitely many connected étale covers isomorphic to \(Y\). Isomorphisms of these covers conjugate their full deck subgroups in \(\operatorname{Aut}(Y)\). This proves equivalence of conjugacy and quotient-isomorphism finiteness. The deformation-boundedness and fixed-period arguments proving the other implications apply unchanged. \(\square\)

## The centralizer of one free reflection

Now assume \(\rho(Y)=4\), and let \(s\) be a free involution acting on \(H^2(Y,\mathbb Q)\) with eigenvalues \((1,1,1,-1)\). Put \(X=Y/\langle s\rangle\). Transfer gives \(\rho(X)=3\).

**Proposition.** The centralizer
\[
C_{\operatorname{Aut}(Y)}(s)
=N_{\operatorname{Aut}(Y)}(\langle s\rangle)
\]
is virtually cyclic, including the possibility that it is finite.

**Proof.** Let \(\operatorname{Aut}(X)_{\mathrm{lift}}\) be the subgroup of automorphisms which lift to the double cover \(Y\to X\). Descent and lifting give the exact sequence
\[
1\longrightarrow\langle s\rangle
\longrightarrow C_{\operatorname{Aut}(Y)}(s)
\longrightarrow\operatorname{Aut}(X)_{\mathrm{lift}}
\longrightarrow1.
\tag{5}
\]
The centralizer equals the normalizer because \(\langle s\rangle\) has order two. Every lift normalizes that deck group, so lies in the centralizer.

The lifting subgroup stabilizes the index-two subgroup of \(\pi_1(X)\) defining \(Y\). Since \(\pi_1(X)\) is finite, its orbit is finite; hence \(\operatorname{Aut}(X)_{\mathrm{lift}}\) has finite index in \(\operatorname{Aut}(X)\). If \(Y\) is simply connected, it is the universal cover and every automorphism of \(X\) lifts.

[Lazić–Oguiso–Peternell, *Automorphisms of Calabi–Yau threefolds with Picard number three*, Theorem 1.1](https://arxiv.org/pdf/1310.8151), says that \(\operatorname{Aut}(X)\) is finite or almost abelian of rank one, hence virtually cyclic. Their definition on p. 1 is \(K_X\sim0\) and \(h^1(\mathcal O_X)=0\), so it applies to this quotient with finite nontrivial fundamental group. A subgroup and a finite-kernel extension of a virtually cyclic group are virtually cyclic. Equation (5) proves the proposition. \(\square\)

This is an actual geometric restriction on each free involution, not an assumption on an abstract cone stabilizer. It controls the stabilizer of one conjugacy class. It does not bound the number of such classes.

## Current limit

No verified theorem found in this search proves finite generation of the full automorphism group, or finite conjugacy of all free involutions, for the fixed finite-fundamental-group rank-four Lorentz threefolds in question.

The closest general cohomological finiteness result checked is [Takamatsu, *On the finiteness of twists of irreducible symplectic varieties*, Proposition 2.2.2 and Corollary 2.2.5](https://link.springer.com/article/10.1007/s00208-025-03090-0). It establishes finite \(H^1\) for almost abelian groups of finite rank and applies that result to Calabi–Yau threefolds of geometric Picard rank at most three. Its stated Calabi–Yau application does not include the rank-four residual.

Also, passing to \(K_3(Y)\) does not make finite generation an easier abstract assertion: its finite index in \(\operatorname{Aut}(Y)\) makes the two finite-generation questions equivalent. The new results above identify precisely what an infinite family of free lifts would imply and bound each individual reflection's stabilizer; they leave the global count unresolved.
