# The Hodge kernel in the rank-four Lorentz case

Date: 2026-10-12. Status: an explicit geometric obstruction to one proposed shortcut, together with a reduction of the remaining free-involution problem. The calculations below are derived; independent review remains pending.

The condition that an automorphism acts trivially on \(H^3\) does not force its action on \(H^2\) to be virtually solvable, even for a projective Calabi–Yau threefold with \(h^{1,1}=h^{2,1}=4\) and precisely the residual intersection form from [quotient-rank-four-group.md](quotient-rank-four-group.md). A known type-K example proves this. Its infinite fundamental group is essential to the scope of this warning: it does not furnish a counterexample in the simply connected covering branch.

For Euler characteristic zero, freeness nevertheless gives a useful converse to the kernel calculation in [quotient-kernel.md](quotient-kernel.md). A finite free automorphism trivial on \(H^3\) is also trivial on \(H^2\). In the unresolved rank-four reflection case, the action on the deformation space is therefore a nontrivial complex reflection. The remaining issue is controlling its lifts through the possibly infinite \(H^3\)-kernel, rather than controlling the possible \(H^3\)-isometries themselves.

## Finite Hodge image

Let \(X\) be a smooth projective threefold with trivial canonical bundle and \(H^1(X,\mathbb Q)=0\). Put

\[
V=H^3(X,\mathbb Z)/\mathrm{torsion},\qquad
K_3(X)=\ker\bigl(\operatorname{Aut}(X)\longrightarrow\operatorname{GL}(V)\bigr).
\]

The image of this representation is finite. Indeed, Poincaré duality gives \(H^5(X,\mathbb Q)=0\), so all of \(H^3\) is primitive. Its cup-product pairing is a polarization, independent of any choice of ample divisor. An automorphism preserves this pairing and the Hodge decomposition, and hence preserves the associated positive definite Hodge metric. Its action on \(V\) therefore belongs to the intersection of a compact real group with an integral matrix group, which is finite.

This proves that \(K_3(X)\) has finite index in the full automorphism group. It does not bound \(K_3(X)\). In particular, a theorem controlling Hodge isometries alone cannot establish virtual solvability of that kernel.

## A type-K example

Take a generic member

\[
X=(S\times E)/G,\qquad G\simeq D_8,
\tag{1}
\]

of the type-K family, where \(S\) is a K3 surface and \(E\) is an elliptic curve. Here \(D_8\) has order eight and the displayed quotient is étale. Hashimoto–Kanazawa show that the generic K3 model has a subgroup

\[
\mathcal W\simeq C_2*C_2*C_2\subset\operatorname{Aut}(S)
\tag{2}
\]

commuting with \(G\). See [Part I, Proposition 5.5 and its proof, printed pp. 24–25](https://arxiv.org/pdf/1409.7601). The action of \(G\) on each factor \(S,E\) is faithful; see [Part II, §3.1](https://arxiv.org/pdf/1511.08778).

Consequently (2), acting trivially on \(E\), descends injectively to \(\operatorname{Aut}(X)\). To check injectivity, if \(w\times\mathrm{id}_E\) induces the identity on the quotient, it is a deck transformation \(g\in G\). Its restriction to \(E\) is the identity, and faithfulness of the \(G\)-action on \(E\) gives \(g=1\), hence \(w=1\).

The relevant numerical data are

\[
h^{1,1}(X)=h^{2,1}(X)=4,\qquad
M:=H^2(S,\mathbb Z)^G\simeq U(2)\oplus\langle-4\rangle.
\tag{3}
\]

These are recorded in [Part II, the introduction and Theorem 3.9](https://arxiv.org/pdf/1511.08778). In particular, \(M\) has signature \((1,2)\).

The cubic and Chern form can be calculated directly, without a lattice normalization convention for integral pullback. Write a rational divisor class \(v\in H^2(X,\mathbb Q)\) as

\[
\pi^*v=a+t\eta,\qquad
a\in M_{\mathbb Q},\quad
\eta=\operatorname{pr}_E^*[\mathrm{point}],
\tag{4}
\]

where \(\pi:S\times E\to X\) has degree eight. The product intersection and \(c_2(S)=24\) give

\[
F(v):=v^3=\frac{3}{8}t\,a^2,\qquad
c(v):=c_2(X)\cdot v=3t.
\tag{5}
\]

Thus

\[
F=cQ,\qquad Q(a,t)=\frac18 a^2,\qquad
\operatorname{signature}\bigl(Q|_{\ker c}\bigr)=(1,2).
\tag{6}
\]

This is exactly the Lorentz case left by the numerical stabilizer theorem.

The subgroup \(K_3(X)\cap\mathcal W\) has finite index in \(\mathcal W\), by the finite Hodge-image argument. It is not virtually solvable. For example, the homomorphism \(\mathcal W\to C_2\) taking all three free-product generators to the nonidentity element has a torsion-free index-two kernel, a free group of rank two. Its intersection with \(K_3(X)\) is again a finite-index nonabelian free group.

This subgroup also acts faithfully on \(H^2(X,\mathbb Z)/\mathrm{torsion}\). The kernel of the full \(H^2\)-representation is finite: an automorphism in that kernel preserves an ample numerical class, and hence, after killing the finite Picard torsion, an ample line bundle. Its stabilizer is a finite-type algebraic group with zero Lie algebra because \(H^0(X,T_X)=H^{2,0}(X)=0\), so it is finite. Its intersection with \(\mathcal W\) is a finite normal subgroup of \(\mathcal W\), necessarily trivial. The last assertion follows, for instance, from the free product's action on its Bass–Serre tree: a finite normal subgroup fixes a nonempty invariant subtree, hence the whole minimal tree, whose edge stabilizers are trivial.

We have therefore obtained an actual geometric example in which the \(H^3\)-kernel has a faithful, non-virtually-solvable action on the rank-four divisor lattice. Its finite étale cover \(S\times E\) has fundamental group \(\mathbb Z^2\), so \(\pi_1(X)\) is infinite. This is a failure of a proposed proof mechanism, not a failure of deformation finiteness: the type-K family itself is among the finitely many families classified by Hashimoto–Kanazawa.

## Freeness when the Euler characteristic vanishes

Let \(Y\) now be a projective strict Calabi–Yau threefold, put \(r=b_2(Y)\), and suppose \(e(Y)=0\). Then

\[
b_3(Y)=2+2r.
\tag{7}
\]

Let \(g\ne1\) be a finite-order automorphism with no fixed point. Since \(H^1=H^5=0\), its topological Lefschetz number is

\[
0=L(g)=2+
\operatorname{tr}(g^*|H^2)+
\operatorname{tr}(g^*|H^4)-
\operatorname{tr}(g^*|H^3).
\tag{8}
\]

The \(H^4\)-representation is dual to the \(H^2\)-representation. A finite-order real representation has equal traces for an element and its inverse, so (8) becomes

\[
\operatorname{tr}(g^*|H^3)
=2+2\operatorname{tr}(g^*|H^2).
\tag{9}
\]

If \(g^*|H^3=1\), equations (7)–(9) force \(\operatorname{tr}(g^*|H^2)=r\). Every eigenvalue has absolute value one, and equality with the dimension forces every eigenvalue to be one. Finite order makes the operator semisimple, so \(g^*|H^2=1\). The converse follows by the same argument, interchanging the two groups in (9).

**Lemma.** On a free finite group action on an Euler-zero strict Calabi–Yau threefold, the kernels of the rational \(H^2\)- and \(H^3\)-representations coincide. After removing that free kernel, the remaining deck group injects into both representations.

The statement concerns the finite free deck group. It does not say that the kernels of the two representations of the full, possibly infinite automorphism group coincide. The type-K example above demonstrates the danger of dropping this qualification.

More generally, (9) also holds at the identity when \(e(Y)=0\). Equality of characters gives an isomorphism of rational representations of a finite free deck group \(P\):

\[
H^3(Y,\mathbb Q)\simeq
\mathbb Q^{\oplus2}\oplus
H^2(Y,\mathbb Q)^{\oplus2}.
\tag{10}
\]

Here the dual \(H^2\)-representation can be replaced by \(H^2\): averaging any positive definite rational form makes every finite-group rational representation self-dual.

## The remaining reflection lift

Suppose \(r=4\), and a free involution \(\iota\) has \(H^2\)-eigenvalues

\[
1,1,1,-1.
\tag{11}
\]

This is the single Lorentz reflection whose quotient has Picard number three. Equation (9) gives trace six on the ten-dimensional \(H^3\), so its \(+1\)- and \(-1\)-eigenspaces have dimensions eight and two.

A finite-order free automorphism of a strict Calabi–Yau threefold fixes its holomorphic volume form: the holomorphic Lefschetz number on \(\mathcal O_Y\) is \(1-\operatorname{tr}(g^*|H^{0,3})=0\). Thus the two anti-invariant dimensions in \(H^3\) lie in \(H^{2,1}\oplus H^{1,2}\), one in each summand. Since \(h^{2,1}(Y)=4\), the action on \(H^{2,1}\) has eigenvalues \(1,1,1,-1\).

Contraction with the invariant volume form identifies this action with that on \(H^1(Y,T_Y)\). The smooth four-dimensional Kuranishi germ consequently has a three-dimensional fixed germ for \(\iota\), because a finite group action on a smooth complex germ is analytically linearizable. The quotient-deformation germ is this fixed germ. In particular, the reflection case is compatible with local deformation theory; there is no parity obstruction.

Fix the nontrivial Hodge involution \(u=\iota^*|H^3\) and set

\[
K=K_3(Y),\qquad
\alpha(k)=\iota k\iota^{-1}.
\]

Any other automorphism lifting \(u\) has the form \(k\iota\), with \(k\in K\). It is an involution exactly when

\[
k\alpha(k)=1.
\tag{12}
\]

Conjugation by \(h\in K\) changes \(k\) to \(h k\alpha(h)^{-1}\). Thus the possible involution lifts up to \(K\)-conjugacy form the nonabelian cohomology set \(H^1(C_2,K)\); the free lifts are a subset of this set.

The Hodge-isometry finiteness mechanism in [quotient-hodge-isometry.md](quotient-hodge-isometry.md) controls the available \(u\) and their algebraic Hodge loci in a bounded family. Without a further hypothesis, it does not control (12). The type-K example rules out deriving virtual solvability of \(K\) from Hodge triviality and the rank-four Lorentz form alone. Conversely, even an infinite cohomology set would not by itself prove infinitely many quotient deformation classes: different lift classes could still be connected by equivariant deformation.

The remaining finite-fundamental-group task is therefore geometric: control the free reflection lifts, or their equivariant deformation classes, using information absent from the Hodge representation. The Euler-nonzero semiampleness route is completed in [quotient-lorentz-transfer.md](quotient-lorentz-transfer.md).
