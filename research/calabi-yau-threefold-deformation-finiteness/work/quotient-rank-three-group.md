# A rank-three group criterion

Date: 2026-10-12. Status: a derived numerical extension with a complete proof; subject to independent review.

The rank-three conclusion extends from geometric automorphisms to the full integral stabilizer of the cubic and Chern form. The relevant geometric input is only that the cubic has a nonsingular Hessian somewhere and that the Chern form is nonzero. Consequently the generic-cone stabilizer has finitely many conjugacy classes of finite subgroups, without an additional cone or semiampleness hypothesis.

## Numerical theorem

Let \(\Lambda\) be a rank-three lattice, let \(V=\Lambda_{\mathbb R}\), let \(F\) be a real homogeneous cubic on \(V\), and let \(0\ne c\in V^*\). Assume that
\[
\det\operatorname{Hess}F(a)\ne0
\quad\text{for at least one }a\in V.
\tag{1}
\]
Then every subgroup
\[
\Gamma\subseteq
\{g\in\operatorname{GL}(\Lambda):F\circ g=F,\ c\circ g=c\}
\tag{2}
\]
is finite or virtually infinite cyclic. In particular, this applies to a subgroup additionally preserving any specified cone.

Here “virtually infinite cyclic” means that \(\Gamma\) contains an infinite cyclic subgroup of finite index.

**Proof.** Consider the real algebraic group
\[
G=\{g\in\operatorname{GL}(V):F\circ g=F,\ c\circ g=c\}.
\]
Choose real coordinates \(x,y,z\) with \(c=z\), and put \(f(x,y)=F(x,y,1)\). If \(f\) were constant, homogeneity would give \(F=Az^3\), contradicting (1).

An element of the Lie algebra of \(G\) has last row zero. On the affine plane \(z=1\), it is therefore an affine vector field
\[
U=P(x,y)\partial_x+Q(x,y)\partial_y,\qquad
\deg P,\deg Q\le1,\qquad U(f)=0.
\tag{3}
\]
This correspondence is injective.

Suppose that the Lie algebra contained two linearly independent fields \(U=(P,Q)\) and \(T=(R,S)\). On the nonempty open set where \(df\ne0\), both are tangent to its one-dimensional kernel. Polynomial continuation gives
\[
PS-QR=0.
\tag{4}
\]
Write \((P,Q)=d(P_0,Q_0)\), with \(P_0,Q_0\) relatively prime in \(\mathbb R[x,y]\). Equation (4) and unique factorization give
\[
(R,S)=h(P_0,Q_0).
\]
If either \(P_0\) or \(Q_0\) has degree one, the degree bounds force both \(d\) and \(h\) to be constant, contradicting linear independence. Otherwise \(v=(P_0,Q_0)\) is a nonzero constant vector. Then \(U(f)=d\,\partial_vf=0\) forces \(\partial_vf=0\). Homogenizing shows
\[
\partial_{(v,0)}F=0.
\]
Differentiation makes \((v,0)\) a nonzero kernel vector of \(\operatorname{Hess}F\) at every point, again contradicting (1). Thus \(\dim G\le1\).

The real algebraic group \(G(\mathbb R)\) has finitely many connected components. Its identity component is a connected Lie group of dimension at most one, hence is trivial, a circle, or isomorphic to \((\mathbb R,+)\). The subgroup
\[
\Gamma_0=\Gamma\cap G(\mathbb R)^\circ
\]
has finite index in \(\Gamma\) and is closed and discrete, since \(\Gamma\subseteq\operatorname{GL}(\Lambda)\). In the compact cases \(\Gamma_0\) is finite; in the additive case it is trivial or infinite cyclic. This proves the theorem. \(\square\)

The algebraic group in this proof is the full stabilizer of \(F,c\). No algebraicity assumption is made about the cone stabilizer.

## Finite subgroup conjugacy

**Lemma.** A finite or virtually infinite cyclic group has finitely many conjugacy classes of finite subgroups.

**Proof.** Only the infinite case needs discussion. The intersection of the finitely many conjugates of a cyclic subgroup of finite index is a normal infinite cyclic subgroup \(A\), and \(Q=\Gamma/A\) is finite. Every finite subgroup \(H\subseteq\Gamma\) intersects \(A\) trivially, so its image is a subgroup \(S\subseteq Q\), and \(H\) is the image of a splitting of the extension over \(S\).

There are finitely many possibilities for \(S\). If one splitting exists, the splittings modulo conjugation by \(A\) are parametrized by \(H^1(S,A)\). This set is finite: the action of \(S\) on \(A\simeq\mathbb Z\) is either trivial, giving \(\operatorname{Hom}(S,\mathbb Z)=0\), or is a sign action. In the latter case a cocycle vanishes on the kernel of the sign character, has one integer value on its other coset, and coboundaries change that value by an even integer. Thus there are at most two classes. Passing from \(A\)-conjugacy to \(\Gamma\)-conjugacy can only identify classes. \(\square\)

## Covering-class consequence

Fix a smooth deformation class of simply connected projective strict Calabi–Yau threefolds with Picard number three. Let \(\Lambda=H^2(Y,\mathbb Z)\), \(F(v)=v^3\), and \(c(v)=c_2(Y)\cdot v\), with the parallel-transport convention of [quotient-cone-criterion.md](quotient-cone-criterion.md).

For an ample class \(a\), the Hessian of \(F\) is six times the bilinear intersection form
\[
(u,v)\longmapsto a\cdot u\cdot v.
\]
The Hodge index theorem gives signature \((1,2)\), so (1) holds. The form \(c\) is nonzero: vanishing of \(c_2\) against an ample class would force a Ricci-flat metric to be flat, incompatible with a compact simply connected Calabi–Yau threefold.

The numerical theorem therefore applies both to the full topological stabilizer and to its subgroup
\[
\Gamma(C,F,c)=
\{g\in\operatorname{GL}(\Lambda):
g(C)=C,\ F\circ g=F,\ c\circ g=c\},
\]
where \(C\) is the full very-general nef cone. The finite-subgroup lemma and the chamber-folding criterion in [quotient-cone-criterion.md](quotient-cone-criterion.md#the-criterion-supplied-by-chamber-folding) give:

**Corollary.** All members of a fixed simply connected strict Calabi–Yau covering deformation class with Picard number three, together with all their finite free strict Calabi–Yau quotients, are algebraically bounded.

The passage to the subgroup preserving \(C\) causes no problem here, because every subgroup of a virtually cyclic group is again finite or virtually cyclic. This is stronger than transferring finite-subgroup conjugacy from an arbitrary arithmetic group to a subgroup, which would not be valid.

The corollary does not prove that there are finitely many simply connected covering deformation classes of Picard number three. It closes the quotient step once such a covering class is fixed.

## Relation to the primary result

[Lazić–Oguiso–Peternell, *Automorphisms of Calabi–Yau threefolds with Picard number three*, Theorem 1.1 and §§2–4](https://arxiv.org/html/1310.8151) prove the finite-or-almost-abelian-rank-one conclusion for geometric automorphisms. Their argument uses a nonzero \(c_2\), separates expanding and unipotent elements, and obtains restrictions from the intersection cubic. The numerical theorem above is a derived extension, not a theorem stated in that paper. Its affine Lie-algebra proof replaces the two case analyses and shows directly that no realization of an element of (2) as an automorphism is needed.

Published reference: [*Advanced Studies in Pure Mathematics* 74 (2017), 279–290](https://doi.org/10.2969/aspm/07410279).
