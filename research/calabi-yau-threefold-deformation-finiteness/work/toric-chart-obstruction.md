# A global obstruction to the chosen toric chart smoothing

Date: 2026-10-12. Status: a direct obstruction to gluing the particular affine torus families constructed in [the local calculation](section-ring-local.md). It is not an obstruction to every projective smoothing of the Stanley–Reisner scheme.

## Proposition

Let \(X\) be a smooth connected projective complex threefold with \(K_X\simeq\mathcal O_X\). Then \(X\) has no nonempty Zariski-open subset isomorphic to \((\mathbf C^*)^3\), or to any rational irreducible threefold.

**Proof.** Such an open subset is dense because \(X\) is irreducible. Its function field is \(\mathbf C(x_1,x_2,x_3)\), so \(X\) is rational. A common smooth projective resolution of a birational map between \(X\) and \(\mathbf P^3\) identifies their spaces of holomorphic top forms. To see the relevant invariance directly, a top form on a resolution descends over the open set where the birational morphism to a smooth variety is an isomorphism; the complement has codimension at least two, and the form extends across it because the canonical sheaf is locally free. Pullback gives the inverse identification.

But

\[
h^0(X,K_X)=1,
\qquad
h^0(\mathbf P^3,K_{\mathbf P^3})=0,
\]

which is impossible. \(\square\)

## Application to the local family

For each coordinate vertex chart of \(Z_r=\operatorname{Proj}\mathbf C[K_r]\), the [explicit toric algebra](section-ring-local.md#affine-smoothing) gives a finite-type flat family \(\mathcal U_v\to\mathbf A^1\) with

\[
(\mathcal U_v)_0\simeq\operatorname{Spec}\mathbf C[\operatorname{link}_{K_r}(v)],
\qquad
(\mathcal U_v)_t\simeq(\mathbf C^*)^3\quad(t\ne0).
\]

There cannot be a projective family \(\mathcal X\to T\), with a smooth connected \(K\)-trivial fibre at a nonzero parameter, whose restriction to a nonempty open chart is one of these entire toric smoothing families at that parameter. The corresponding open subset of the projective fibre would violate the proposition. This remains true after a base change: a nonzero complex fibre of the chart family is still a torus.

Thus the particular affine families already constructed cannot themselves be glued as Zariski-open families into a smooth projective Calabi–Yau smoothing. This is an explicit global compatibility obstruction, despite the success of every separate affine smoothing problem.

## Scope

The conclusion does not imply that \(Z_r\) is projectively nonsmoothable. A different affine deformation of the same singular chart may have nonrational smooth fibres and may occur in a projective smoothing. The first-order tangent space also need not distinguish that family from the toric construction. No uniqueness of an affine smoothing component or of its generic birational type has been established here.

The statement concerns whole algebraic Zariski-open charts. An isomorphism between small analytic neighborhoods, or between selected formal germs, does not give a rational function field and cannot be substituted into the argument.

A future global construction must consequently do more than choose one smooth affine fibre for each chart: the chosen affine families must be restrictions of the same nonrational projective fibre. The [higher-order global calculation](section-ring-global.md) addresses a different aspect of this requirement, namely which local deformation parameters can actually be induced by projective deformations.
