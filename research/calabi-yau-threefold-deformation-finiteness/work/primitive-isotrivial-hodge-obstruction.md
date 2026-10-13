# A Hodge obstruction to an isotrivial elliptic cover

Author: Lacia. Date: 2026-10-14. Status: a conditional theorem with a complete argument below; not independently reviewed.

Further continuation: the [cyclic complete-intersection web](primitive-isotrivial-cyclic-web.md) is an actual smooth simply connected Picard-one example with a non-Galois elliptic product cover. It demonstrates that the full symplectic Mumford–Tate hypothesis in this note cannot be inferred from those two geometric assumptions.

Later development: the [Galois obstruction](primitive-isotrivial-galois-obstruction.md) requires no Mumford–Tate hypothesis. For a smooth Picard-one threefold with trivial canonical bundle and finite fundamental group, every irregular Galois rational cover is of general type. Any product cover \(E\times S\dashrightarrow X\) is therefore non-Galois of degree at least three, and its Galois closure is of general type. General non-Galois product covers remain outside that obstruction.

## Result

Let \(X\) be a smooth projective complex threefold with \(h^{3,0}(X)=1\). Let

\[
V\subset H^3(X,\mathbf Q)
\]

be the simple rational Hodge summand containing \(H^{3,0}(X)\). Such a summand exists by semisimplicity of polarizable rational Hodge structures. Suppose that

\[
\dim_{\mathbf Q}V=2n\geq4,
\qquad
\operatorname{MT}(V)^{\mathrm{der}}=
\operatorname{Sp}(V,\psi)
\tag{1}
\]

in its standard representation, for a polarization \(\psi\) of \(V\).

**Proposition.** Under (1), there is no dominant rational map

\[
E\times S\dashrightarrow X
\tag{2}
\]

from the product of any elliptic curve \(E\) and any smooth projective surface \(S\).

Consequently, \(X\) admits no algebraic isotrivial covering family of elliptic curves. This includes a covering family obtained by algebraically continuing embedded local charts \(E\times B^2\), provided those charts actually exist on \(X\).

The proposition is a condition on one fixed threefold. Neither Picard number one nor finite fundamental group is used in its proof, and those two properties do not establish (1). The statement therefore does not exclude isotrivial elliptic covers on every Picard-rank-one Calabi–Yau threefold. It does not apply to rigid threefolds, where \(\dim V=2\), or to special Hodge structures whose derived Mumford–Tate group has \(\mathrm{SL}_2\)-type instead of the full symplectic group required in (1).

## Reduction to a Hodge inclusion

Assume (2). Resolve its indeterminacy by a sequence of blowups with smooth centers:

\[
\begin{array}{ccc}
Z&\xrightarrow{\ g\ }&X\\
{\scriptstyle p}\downarrow&&\\
E\times S.&&
\end{array}
\]

The morphism \(g\) is generically finite. Its pullback on \(H^3\) is injective because \(g_*g^*=(\deg g)\operatorname{id}\). In particular, it is nonzero on the holomorphic three-form.

For a blowup of a smooth threefold along a smooth curve \(C\), the new summand of \(H^3\) is \(H^1(C,\mathbf Q)(-1)\), with Hodge types \((2,1)\) and \((1,2)\). Blowing up a point contributes nothing to \(H^3\). Thus the blowup decomposition has the form

\[
H^3(Z,\mathbf Q)
\simeq
p^*H^3(E\times S,\mathbf Q)
\oplus\bigoplus_iH^1(C_i,\mathbf Q)(-1).
\tag{3}
\]

Every extra summand has zero \((3,0)\)-part. Projecting \(g^*|_V\) onto the first summand in (3) therefore gives a nonzero morphism of rational Hodge structures

\[
V\longrightarrow H^3(E\times S,\mathbf Q).
\]

It is injective because \(V\) is simple. The Künneth decomposition is

\[
H^3(E\times S,\mathbf Q)
\simeq
H^3(S,\mathbf Q)
\oplus\bigl(H^1(E,\mathbf Q)\otimes H^2(S,\mathbf Q)\bigr)
\oplus H^1(S,\mathbf Q)(-1).
\tag{4}
\]

The first and last summands in (4) also have zero \((3,0)\)-part. A second projection, followed by simplicity again, yields an injection

\[
\iota:V\hookrightarrow A\otimes W,
\qquad
A:=H^1(E,\mathbf Q),
\quad
W:=H^2(S,\mathbf Q).
\tag{5}
\]

This step handles indeterminacy; it does not require the rational map (2) to extend to a morphism. The same product-to-Hodge-inclusion mechanism appears in [Voisin, §3, Lemma 1 and equation (3.19), p. 652](https://numdam.org/item/ASNSP_2004_5_3_3_637_0.pdf). Voisin's stated geometric exclusion concerns a general Calabi–Yau hypersurface; that scope is not enlarged here without assumption (1).

## Ambient Mumford–Tate group

Put

\[
G:=\operatorname{MT}(A\oplus W),
\]

where \(A\oplus W\) is regarded as a direct sum of polarizable pure Hodge structures of weights one and two. The group \(G\) is connected and reductive. One can check reductivity directly from the pure case: the projections from \(G\) onto \(\operatorname{MT}(A)\) and \(\operatorname{MT}(W)\) are surjective, so its connected unipotent radical maps trivially to both reductive groups; their joint representation is faithful. The standard characterization of a Mumford–Tate group by the Hodge cocharacter and the reductivity theorem are [Deligne, *Hodge cycles on abelian varieties*, Proposition 3.4 and Proposition 3.6](https://jmilne.org/math/Documents/Deligne82_2003.pdf). Semisimplicity of the polarizable Hodge category follows as well from reductivity, or directly from the polarization and an orthogonal complement.

Through (5), \(V\) is a \(G\)-representation. Its image is exactly \(\operatorname{MT}(V)\): the image contains its Hodge cocharacter, and every rational tensor defining \(\operatorname{MT}(V)\) remains a Hodge tensor in the category generated by \(A\) and \(W\). Hence there is a surjection

\[
\pi:G\twoheadrightarrow\operatorname{MT}(V),
\qquad
\pi(G^{\mathrm{der}})=\operatorname{Sp}(V,\psi).
\tag{6}
\]

There is a connected normal \(\mathbf Q\)-subgroup

\[
K\triangleleft G^{\mathrm{der}}\triangleleft G
\]

whose map to \(\operatorname{Sp}(V,\psi)\) is a central isogeny. For completeness, decompose the semisimple rational Lie algebra of \(G^{\mathrm{der}}\) into its \(\mathbf Q\)-simple ideals. Its quotient \(\mathfrak{sp}(V,\psi)\) is absolutely simple. Exactly one ideal has nonzero image: two such images would both equal the simple target but would commute. That ideal maps isomorphically to the target Lie algebra; its connected normal algebraic subgroup is \(K\). Normality in \(G\) follows because conjugation by a connected group preserves each simple ideal. Thus this factor is defined over \(\mathbf Q\); no choice of one complex factor or of one Hodge embedding is involved.

The action of \(K\) on \(A\) is trivial. Indeed, a nonzero Lie algebra map

\[
\mathfrak{sp}_{2n}\longrightarrow\mathfrak{gl}(A)
\simeq\mathfrak{gl}_2
\]

would be injective by simplicity, whereas

\[
\dim\mathfrak{sp}_{2n}=n(2n+1)\geq10>4.
\]

Its differential is therefore zero, and connectedness of \(K\) makes the whole action trivial. Meanwhile, \(V|_K\) is the absolutely irreducible standard symplectic representation, so

\[
\operatorname{End}_K(V)=\mathbf Q.
\tag{7}
\]

## Multiplicity Hodge structure

Define the rational multiplicity space

\[
M:=\operatorname{Hom}_K(V,W)
\subset\operatorname{Hom}_{\mathbf Q}(V,W).
\tag{8}
\]

This is a Hodge substructure of pure weight \(2-3=-1\). To see the point that needs justification, the ambient Hodge action lies in \(G_{\mathbf R}\), and \(G\) normalizes \(K\). Consequently, the action

\[
\varphi\longmapsto h_W(s)\circ\varphi\circ h_V(s)^{-1}
\]

preserves \(K\)-equivariant homomorphisms for each element \(s\) of the Deligne torus. Thus (8) is a rational subspace stable under the Hodge decomposition, rather than merely a representation-theoretic multiplicity space.

The evaluation map

\[
\operatorname{ev}:V\otimes M\longrightarrow W,
\qquad v\otimes\varphi\longmapsto\varphi(v),
\tag{9}
\]

is a morphism of Hodge structures and is injective. Its image is the \(V|_K\)-isotypical component of \(W|_K\). Indeed, representations of the reductive group \(K\) are semisimple, and absolute irreducibility together with (7) identifies this isotypical component with \(V\otimes\operatorname{Hom}_K(V,W)\). Normality of \(K\) also makes this component stable under the ambient \(G\)-action.

Since \(K\) acts trivially on \(A\), applying \(\operatorname{Hom}_K(V,-)\) to (5) gives a nonzero Hodge tensor

\[
\mathbf Q(0)\longrightarrow A\otimes M.
\tag{10}
\]

Equivalently, (10) is a nonzero morphism of Hodge structures

\[
A^*\longrightarrow M.
\tag{11}
\]

The rational Hodge structure \(A=H^1(E,\mathbf Q)\) is simple, including when \(E\) has complex multiplication: a proper nonzero substructure would have rational dimension one, which is impossible in weight one because complex conjugation exchanges its distinct Hodge types. Thus (11) is injective. Combining it with (9) yields an injection

\[
V\otimes A^*\hookrightarrow W=H^2(S,\mathbf Q).
\tag{12}
\]

But

\[
V^{3,0}\otimes(A^*)^{0,-1}\neq0.
\]

The source of (12) therefore has a nonzero \((3,-1)\)-piece. The effective weight-two Hodge structure \(H^2(S,\mathbf Q)\) has only types \((2,0),(1,1),(0,2)\). This contradiction proves the proposition.

## Application to an actual isotrivial family

An algebraic covering family of genus-one curves with fixed modulus becomes generically a product after a finite extension of its parameter field. One first obtains a rational point on the generic genus-one curve by a finite extension, and then trivializes the constant elliptic form by a further finite extension. A projective resolution of the resulting parameter cover supplies a smooth projective surface \(S\), and the evaluation map supplies (2). For a parameter space of larger dimension, a suitable general surface section suffices.

For an embedded chart \(E\times B^2\subset X\), the fibers give a two-dimensional analytic open subset of the Hilbert component of \(E\), because \(N_{E/X}\simeq\mathcal O_E^{\oplus2}\). The component has dimension two near that point, and its universal family dominates \(X\). If the chart is an actual holomorphic product, the modulus is constant on that analytic open set, hence on the irreducible algebraic family. The preceding reduction then applies.

The proposition says nothing about whether a product chart persists under a deformation or follows from a local degeneration model. Its hypothesis is an existing isotrivial family on the smooth threefold under consideration.

## Boundary of the conclusion

The proof allows arbitrary indeterminacy and exceptional rational curves in (2). It thus supplies a conditional obstruction beyond the morphism-rigidity statement of [Hwang–Kebekus–Peternell, Corollary 1.5](https://arxiv.org/pdf/math/0307220), which concerns surjective morphisms from a compact normal source.

There is still no general exclusion here for a finite-fundamental-group, Picard-rank-one Calabi–Yau threefold with special \(H^3\). In particular, the argument does not assert (1) for every such threefold. The unresolved geometric bridge remains whether an actual isotrivial elliptic web in that special Hodge locus can exist, or whether a separate theorem forces a fibration or a forbidden divisor. The fixed-threefold Hodge criterion proved above can be used whenever (1) is independently established.
