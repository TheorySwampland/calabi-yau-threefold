# A complete unwrapped limit with maximal isotropic symmetry is flat

Date: 2026-10-16. Batch 35 exploration. This note isolates a positive rigidity statement for a global symmetry of an unwrapped limit. It does not assume that a local nilpotent structure automatically extends to such a symmetry. The argument is a reduction to the primary affine Kähler theorem in Jia–Li's 2010 preprint and awaits independent review.

## Rigidity statement

Let \((Z^{2n},g,J,\omega)\) be a connected complete Ricci-flat Kähler manifold. Suppose a connected Lie group \(A\) of real dimension \(n\) acts freely and properly by holomorphic isometries, and every orbit is Lagrangian. The isotropy condition itself forces its infinitesimal action to be abelian. Then

\[
\operatorname{Rm}_g=0.
\tag{1}
\]

In particular, if \(\omega\) is exact and a torus \(T^n\) acts freely by holomorphic isometries, then \(g\) is flat. Compactness of the acting torus supplies properness, and exactness supplies the Lagrangian condition.

For the shrinking local-cover limits in [the period-transport note](primitive-unwrapped-period-transport.md), exactness of \(\omega\) is already available. Thus a nonflat complete six-dimensional limit cannot carry a global free holomorphic isometric \(T^3\)-action. A free proper \(\mathbb R^3\)-action is also excluded if its orbits are known to be Lagrangian. Exactness alone does not supply that extra condition for noncompact orbits.

No finite total curvature energy, volume-growth condition, or parallel holomorphic volume form is needed for (1).

## The commuting horizontal fields

Choose a basis of the Lie algebra of \(A\), with fundamental vector fields

\[
V_1,\ldots,V_n.
\]

The fields preserve \(g\), \(J\), and \(\omega\). For any two fundamental fields, Cartan's formula gives \(\iota_{[V_a,V_b]}\omega=d(\iota_{V_a}\iota_{V_b}\omega)\). The right side vanishes because the orbits are isotropic. Nondegeneracy of \(\omega\) therefore gives \([V_a,V_b]=0\); freeness identifies this with an abelian Lie algebra. Put \(X_a=-JV_a\). Holomorphicity and commutativity give

\[
[V_a,X_b]=0.
\]

The vanishing Nijenhuis tensor then gives

\[
[X_a,X_b]=0.
\tag{2}
\]

Because the orbits are Lagrangian, their tangent space \(\mathcal V\) and \(J\mathcal V\) are complementary orthogonal \(n\)-planes. Consequently the \(2n\) fields \(X_a,V_a\) are a local frame. Their commutation gives local coordinates \((s^a,t^a)\) with

\[
X_a=\partial_{s^a},\qquad V_a=\partial_{t^a},
\qquad J\partial_{s^a}=\partial_{t^a}.
\tag{3}
\]

Thus \(z^a=s^a+it^a\) are holomorphic coordinates.

The Lagrangian condition removes mixed metric terms, and the isometries remove dependence on \(t\). Hence

\[
g=h_{ab}(s)\bigl(ds^a ds^b+dt^a dt^b\bigr),
\qquad
\omega=h_{ab}(s)\,ds^a\wedge dt^b.
\tag{4}
\]

The matrix \(h\) is symmetric positive definite. Closedness of \(\omega\) yields

\[
\partial_c h_{ab}=\partial_a h_{cb}.
\]

Therefore locally

\[
h_{ab}=\partial_a\partial_b f
\tag{5}
\]

for a strictly convex potential \(f\).

## The quotient is complete affine Kähler

The free proper action gives a smooth quotient \(B=Z/A\). The invariant horizontal fields \(X_a\) descend to a global commuting frame on \(B\). Their dual coframe is closed, so the local coordinates \(s^a\) have translation transition functions. In particular, \(B\) is an oriented affine manifold and

\[
h=h_{ab}\,ds^a ds^b
\]

is a Hessian, or affine Kähler, metric by (5).

This quotient metric is complete. A finite-length base path has a horizontal lift with the same length. If its parameter approaches a finite endpoint, the lifted path is Cauchy in the complete total space and has a limit. The local submersion chart there extends the base path. Equivalently, the quotient of a complete Riemannian manifold by a proper isometric action is complete with its quotient metric.

In the holomorphic coordinates (3), Ricci-flatness of (4) reads

\[
\partial_a\partial_b\log\det(h_{cd})=0.
\tag{6}
\]

Thus \((B,h)\) is complete affine Kähler Ricci flat in the precise sense of [Jia–Li, *Complete Affine Kähler Manifolds*, Theorem 1](https://arxiv.org/pdf/1008.2604#page=2).

Their theorem and its proof through Lemma 1 show that every local Hessian potential is quadratic: the cubic tensor \(\partial_a h_{bc}\) vanishes. See [Lemma 1 and the proof of Theorem 1, pp. 7–8](https://arxiv.org/pdf/1008.2604#page=7). Consequently \(h_{ab}\) is constant in each affine chart. Formula (4) then makes \(g\) locally Euclidean, proving (1).

This conclusion uses completeness of the quotient metric. Applying a local semi-flat formula on an incomplete base would not justify the affine rigidity theorem.

## Why exactness handles compact torus orbits

Now suppose \(A=T^n\) acts freely and \(\omega=d\theta\). Choose the \(V_a\) to generate a lattice basis of the torus. Cartan's formula, preservation of \(\omega\), and commutativity show that

\[
d\bigl(\omega(V_a,V_b)\bigr)=0.
\tag{7}
\]

For each point, the two circle subgroups generated by \(V_a,V_b\) sweep out an embedded two-torus when \(a\neq b\). The restriction of \(\omega\) to this torus is translation invariant. Its integral is a fixed nonzero period-normalization factor times \(\omega(V_a,V_b)\). Exactness makes this integral zero. Hence

\[
\omega(V_a,V_b)=0
\qquad\text{for all }a,b.
\tag{8}
\]

The \(n\)-dimensional orbit is therefore Lagrangian, and the theorem applies.

For an \(\mathbb R^n\)-orbit there is no compact two-torus on which to perform this integral. Even a constant nonzero symplectic form on \(\mathbb R^n\) is exact. One must retain the isotropy hypothesis in that case.

## Scope in the extraction problem

The rank-three conclusion concerns a global, free, proper action by actual holomorphic isometries on one complete limit. A collapsing sequence may initially provide only local approximate symmetries, a local pseudogroup, or an action with orbit-dimension changes. None of these has been substituted for the theorem's hypotheses.

The proof shows that an everywhere isotropic symplectic action must have abelian infinitesimal action. A general connected nilpotent action need not be isotropic, and exact invariant two-forms on a nilpotent orbit need not vanish. The first injectivity-scale flat-soul bound in [the integral-collapse note](primitive-integral-scale-collapse.md) does not by itself establish a global abelian action at the curvature scale.

Finally, lower-dimensional symmetry is compatible with nonflat complete Ricci-flat Kähler geometry. For example, the [Stenzel comparison](primitive-unwrapped-stenzel-countermodel.md) has a free circle symmetry and no line. Thus (1) excludes the maximal isotropic abelian branch; it does not turn every unwrapped nonflat limit into a product, a finite-energy space, or a TALE space.
