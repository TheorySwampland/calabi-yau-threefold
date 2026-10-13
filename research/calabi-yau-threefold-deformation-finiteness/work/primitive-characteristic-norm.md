# A norm bound for a finite characteristic scheme

Date: 2026-10-14. Status: a determinant estimate with a complete argument below. It permits arbitrary generic nilpotents and removes vertical components by schematic closure. The estimate applies to a fixed finite generic symbol scheme; its use in an iteration of differential equations is a separate step.

Application (2026-10-14): [primitive-characteristic-termination.md](primitive-characteristic-termination.md) now proves the required equality of generic symbol spaces between bounded-order cuts, controls cone-vertex torsion, and iterates this norm estimate to a uniform primitive-degree bound in the finite-characteristic branch.

## Statement

Let \(X\) be a smooth projective threefold, let \(H\) be ample, and assume

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H].
\]

Set \(E=\Omega_X^1\). Assume that every \(\operatorname{Sym}^jE\), for \(j\ge1\), is slope-stable of slope zero with respect to \(H\). This holds when the Ricci-flat restricted holonomy is \(\operatorname{SU}(3)\): symmetric powers of its standard representation are irreducible, and the induced Hermitian–Einstein connections yield stable bundles. The relation between Calabi–Yau holonomy and symmetric-power stability is also described in [Balaji–Kollár, Proposition 5 and Proposition 10](https://arxiv.org/html/math/0601120).

Use the convention that \(\mathbf P(E)\) parametrizes lines in \(E\), with tautological subbundle \(\mathcal O_{\mathbf P(E)}(-1)\subset\pi^*E\). Write \(K=\mathbf C(X)\). Let

\[
Z_\eta\subset\mathbf P(E_K)
\]

be any zero-dimensional scheme of length \(N\ge1\), possibly nonreduced. Let \(I_\eta\subset\operatorname{Sym}E_K^*\) be its saturated homogeneous ideal. For every \(j\ge0\), let

\[
G_j\subset\operatorname{Sym}^jE
\]

be the saturated subsheaf whose generic fiber is the annihilator of \((I_\eta)_j\). This is the unique saturated extension of that generic subspace.

Put \(j_0=N-1\). There is an integer \(\beta\ge1\) such that, for every \(j\ge j_0\),

\[
\boxed{
c_1(G_j)=c_1(G_{j_0})-(j-j_0)\beta H
\quad\text{numerically}.
}
\tag{1}
\]

Moreover \(G_j\) has rank \(N\) in this range and \(c_1(G_{j_0})\equiv-\gamma H\) for an integer \(\gamma\ge0\). Consequently

\[
\boxed{
c_1(G_j)\equiv-\bigl(\gamma+(j-N+1)\beta\bigr)H,
\qquad
c_1(G_j)\le-(j-N+1)H.
}
\tag{2}
\]

Here inequalities between numerical divisor classes compare their coefficients of \(H\). For all \(j\ge0\), including \(j<j_0\), semistability gives \(c_1(G_j)\le0\).

The constants in (2) do not depend on the branch locus, defining-equation twists, normalization, or singularities of the horizontal closure.

## A finite flat model in codimension one

Let \(Z\subset\mathbf P(E)\) be the schematic closure of \(Z_\eta\). On an affine chart over an affine integral open subset of \(X\), its ideal is the contraction of the generic ideal after localization by all nonzero base functions. Thus its coordinate algebra has no torsion with respect to nonzero base functions. In particular all associated primes dominate \(X\): a prime lying over a proper closed subset would contain a nonzero base function annihilating some nonzero element.

The support of \(Z\) is the union of the closures of the finitely many generic points of \(Z_\eta\). Every such component has dimension three and dominates \(X\). The morphism \(\pi:Z\to X\) is projective.

Let \(D\subset X\) be a prime divisor. The fiber over its generic point is zero-dimensional. Otherwise the closure of a positive-dimensional fiber component would have dimension at least

\[
\dim D+1=3
\]

inside the proper closed subset \(\pi^{-1}(D)\) of a three-dimensional component of \(Z\), which is impossible. Nilpotents do not change this dimension argument.

The locus of positive-dimensional fibers is closed because \(\pi\) is proper, and the preceding argument shows that it has codimension at least two in \(X\). Remove this locus. The resulting morphism is proper and quasi-finite, hence finite.

At every codimension-one point of \(X\), its direct-image algebra is a finite torsion-free module over a discrete valuation ring, so it is free. Its generic rank is \(N\). Removing the remaining nonflat locus, which again has codimension at least two, produces a big open subset

\[
U\subset X,\qquad \operatorname{codim}(X\setminus U)\ge2,
\]

on which

\[
\pi:Z_U\longrightarrow U
\]

is finite flat of rank \(N\). This construction retains the generic nilpotents and discards vertical components of any initially chosen global defining scheme.

## A uniform evaluation degree

For every length-\(N\) subscheme \(W\) of a projective plane over an infinite field, the restriction map

\[
\operatorname{Sym}^jE^*\longrightarrow H^0(W,\mathcal O_W(j))
\]

is surjective for \(j\ge N-1\). An elementary argument supplies the precise bound. Choose a linear form nonzero at every point of the finite support and dehomogenize by it. The coordinate algebra \(A\) of \(W\) has dimension \(N\) and is generated by the two affine coordinates. Let \(A_{\le j}\) be the span of polynomials of degree at most \(j\). It starts with dimension one. If \(A_{\le j}=A_{\le j+1}\), it is stable under both coordinate multiplications and therefore equals \(A\). Until it equals \(A\), its dimension increases by at least one at each step. Hence \(A_{\le N-1}=A\). This argument also applies to nonreduced \(W\).

Apply this to every fiber of \(Z_U/U\). Since the morphism is finite flat and \(\mathcal O_{Z_U}(j)\) is invertible, its direct image is locally free of rank \(N\) and commutes with base change. Fiberwise surjectivity and Nakayama's lemma give

\[
\operatorname{Sym}^j E^*|_U
\twoheadrightarrow \pi_*\mathcal O_{Z_U}(j)
\qquad(j\ge N-1).
\tag{3}
\]

Dualizing (3) gives a subbundle of \(\operatorname{Sym}^jE|_U\) with the prescribed generic fiber. It is therefore exactly the restriction of the saturated sheaf \(G_j\):

\[
\boxed{
G_j|_U=
\bigl(\pi_*\mathcal O_{Z_U}(j)\bigr)^*,
\qquad j\ge N-1.
}
\tag{4}
\]

In particular its rank is \(N\). All first Chern classes can be computed on \(U\).

## The norm tensor

Write

\[
\mathcal L=\mathcal O_{Z_U}(-1)\subset\pi^*E|_U,
\qquad
\mathcal N=\operatorname{Nm}_{Z_U/U}(\mathcal L).
\]

For a finite flat morphism, the norm of an invertible sheaf is

\[
\operatorname{Nm}_{Z_U/U}(\mathcal L)
=\det(\pi_*\mathcal L)\otimes\det(\pi_*\mathcal O_{Z_U})^{-1}.
\tag{5}
\]

It is multiplicative under tensor product, even when the finite algebra is nonreduced. Locally over \(U\), this follows by writing a transition function \(g\) for \(\mathcal L\): the transition function for its norm is the determinant of multiplication by \(g\) on the finite free algebra.

There is a natural nonzero morphism

\[
\boxed{\mathcal N\longrightarrow\operatorname{Sym}^N E|_U.}
\tag{6}
\]

To construct it, work locally with a finite free algebra \(B/A\) of rank \(N\), a generator \(\ell\) of \(\mathcal L\), and a frame of \(E\). Write the image of \(\ell\) in \(B^3\) as \((v_1,v_2,v_3)\). Define the homogeneous degree-\(N\) polynomial

\[
\operatorname{Nm}_{B/A}(v_1x_1+v_2x_2+v_3x_3)
=\det\!\left(
\text{multiplication by }v_1x_1+v_2x_2+v_3x_3
\right).
\tag{7}
\]

Its coefficients lie in \(A\). Changing \(\ell\) to \(g\ell\) multiplies (7) by \(\operatorname{Nm}_{B/A}(g)\), exactly the transition of \(\mathcal N\). A change of the frame of \(E\) has the expected symmetric-power transformation. The construction therefore glues to (6).

At the generic point, after extending the field algebraically, the norm polynomial is the product of the linear forms associated with the geometric points of \(Z_\eta\), each raised to its scheme length. Every linear form is nonzero because \(\mathcal L\) is the tautological line subbundle. Hence their product is nonzero. This verifies nonvanishing of (6) without any reducedness assumption.

Since \(X\) is smooth and \(X\setminus U\) has codimension at least two, \(\mathcal N\) extends uniquely to a line bundle \(\overline{\mathcal N}\) on \(X\), and (6) extends to

\[
\overline{\mathcal N}\longrightarrow\operatorname{Sym}^N E.
\tag{8}
\]

The target is stable of slope zero and has rank greater than one. Its nonzero rank-one subsheaf (8) has strictly negative degree. The primitive Picard hypothesis therefore gives

\[
\boxed{c_1(\overline{\mathcal N})\equiv-\beta H,\qquad\beta\in\mathbf Z_{\ge1}.}
\tag{9}
\]

This is the strict negative leading coefficient. No stability assertion for a ramified pullback is required.

## Determinant growth

The definition and multiplicativity of the norm imply

\[
\det\bigl(\pi_*\mathcal O_{Z_U}(j)\bigr)
=\operatorname{Nm}_{Z_U/U}(\mathcal L)^{-j}
\otimes\det(\pi_*\mathcal O_{Z_U}).
\]

Combining this identity with (4) yields

\[
c_1(G_j)
=j\,c_1(\overline{\mathcal N})-c_1(\pi_*\mathcal O_{Z_U})
\qquad(j\ge N-1),
\tag{10}
\]

where the last determinant is extended from \(U\) to \(X\). Subtracting the formula at \(j_0=N-1\), and using (9), proves (1).

Finally \(G_{j_0}\subset\operatorname{Sym}^{j_0}E\). For \(j_0>0\), slope semistability of the ambient symmetric power gives \(c_1(G_{j_0})H^2\le0\). For \(j_0=0\), necessarily \(N=1\), and \(G_0=\mathcal O_X\). In either case the primitive Picard hypothesis gives \(c_1(G_{j_0})\equiv-\gamma H\) with an integer \(\gamma\ge0\). This proves (2).

## Use for a jet filtration

Let \(F_j\subset\operatorname{Sym}^jE\otimes H\) be a torsion-free sheaf whose generic fiber equals that of \(G_j\otimes H\). Then saturation places \(F_j\) inside \(G_j\otimes H\), and their equal rank implies

\[
c_1(F_j)\le c_1(G_j)+\operatorname{rank}(G_j)H.
\tag{11}
\]

For \(j\ge N-1\), this gives

\[
\boxed{c_1(F_j)\le\bigl(N-(j-N+1)\bigr)H.}
\tag{12}
\]

Such inequalities can be summed along a finite jet filtration whose successive generic symbol spaces agree with \(Z_\eta\). The equality of the generic symbol spaces is an explicit hypothesis in this application. A determinant estimate for \(G_j\) alone is not a bound on the slope of every lower-rank subsheaf of \(G_j\); if new symbols change the generic rank, their new finite scheme must be used.
