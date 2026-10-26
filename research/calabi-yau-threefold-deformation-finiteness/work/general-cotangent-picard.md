# Cotangent depth and local Q-factoriality

Date: 2026-10-27. Status: a complete deduction from reflexive Poincaré exactness in degree two, subject to independent mathematical review. It proves local analytic Q-factoriality for a klt threefold germ whose reflexive cotangent module is MCM, including a nonisolated germ. It removes the Q-factoriality premise from the isolated-germ residual-group reduction. It does not prove termination of the cotangent tower or unrestricted deformation finiteness.

## Result

Let \((X,p)\) be an isolated rational complex analytic singularity of dimension \(d\geq3\), and put \(E=\Omega_X^{[1]}\). If

\[
\operatorname{depth}_p E\geq3,
\tag{CP1}
\]

then the germ is analytically Q-factorial. More precisely, every holomorphic line bundle on a sufficiently small punctured neighborhood becomes torsion after possibly shrinking the neighborhood.

In particular, for an isolated canonical threefold germ, the MCM property of the first cotangent tensor already implies analytic Q-factoriality. No hypothesis on higher Schur powers is needed for this conclusion.

The same proof applies to an isolated locally algebraic klt germ. The input in that case is [Jörder, Lemma 4.25](https://arxiv.org/pdf/1401.7495#page=32): the reflexive de Rham complex is exact in degrees one and two. For isolated rational singularities, the degree-two assertion is Campana–Flenner, *Contact singularities*, Proposition 2.5, recorded explicitly in [Jörder, Introduction](https://arxiv.org/pdf/1401.7495#page=2). Exactness in degree three or above is neither asserted nor used.

## Proof

Choose a sufficiently small Stein representative \(V\) of the germ and write \(U=V\setminus\{p\}\). Both \(\mathcal O_V\) and \(E\) have depth at least three at \(p\): rational singularities are Cohen–Macaulay, and (CP1) supplies the second assertion. The local-cohomology sequence and Stein vanishing give

\[
H^1(U,\mathcal O_U)=0,
\qquad
H^1(U,\Omega_U^1)=0.
\tag{CP2}
\]

Let \(L\) be a holomorphic line bundle on \(U\). Its Atiyah class belongs to \(H^1(U,\Omega_U^1)\), so the second vanishing in (CP2) gives a holomorphic connection \(\nabla\) on \(L\). Its curvature is a closed holomorphic two-form

\[
F_\nabla\in H^0(U,\Omega_U^2),
\qquad dF_\nabla=0.
\tag{CP3}
\]

By the definition of reflexive differential forms, \(F_\nabla\) extends to a reflexive two-form on \(V\). Its reflexive exterior derivative vanishes, because it vanishes on the smooth dense open set \(U\). Degree-two reflexive Poincaré exactness, applied at \(p\), therefore gives a reflexive one-form \(\beta\) on a smaller representative such that

\[
F_\nabla=d\beta.
\tag{CP4}
\]

For a line bundle there is no quadratic curvature term. Consequently

\[
\nabla^\flat=\nabla-\beta\operatorname{id}_L
\tag{CP5}
\]

is a flat holomorphic connection after restriction to the smaller punctured neighborhood. This is a modification of the line connection only; it does not assert that an arbitrary vector-bundle connection can be made flat by the same operation.

A flat line bundle has zero Chern class in \(H^2(U,\mathbf C)\). A sufficiently small punctured analytic neighborhood has the homotopy type of its compact link, which is a finite CW complex. Hence \(H^2(U,\mathbf Z)\) is finitely generated and

\[
c_1(L)\in H^2(U,\mathbf Z)
\quad\text{is torsion}.
\tag{CP6}
\]

The exponential sequence and the first vanishing in (CP2) give an injection

\[
\operatorname{Pic}(U)\hookrightarrow H^2(U,\mathbf Z).
\tag{CP7}
\]

Choose \(N>0\) killing \(c_1(L)\). Injectivity in (CP7) gives \(L^{\otimes N}\simeq\mathcal O_U\). Applied to the line bundle determined by any analytic Weil divisor, reflexive extension across \(p\) shows that a positive multiple of that divisor is Cartier. This proves analytic Q-factoriality.

In the klt case one may alternatively use the finite local fundamental group: the flat connection in (CP5) has finite monodromy, which directly makes \(L\) torsion. The Chern-class proof above avoids that additional theorem and retains the isolated rational scope.

## Algebraic scope

For an algebraic complex germ, analytic Q-factoriality implies Q-factoriality of the algebraic local ring. Indeed, if a reflexive power of a rank-one algebraic module becomes invertible after analytification, faithful flatness of the map of local rings descends invertibility. Over the local ring an invertible module is free.

The statement and proof are formulated for the analytic germ, which is already henselian and is an allowed base for the [residual cotangent tensor category](general-cotangent-symmetric-signature.md#tensor-reduction). Thus the deduction does not require replacing the analytic class group by the class group of the formal completion. No unproved identification of these two class groups is being used.

## Nonisolated threefold

The isolatedness assumption can be removed in dimension three for a locally algebraic klt germ. The conclusion is

\[
\boxed{\quad
\Omega_X^{[1]}\text{ MCM at }p
\quad\Longrightarrow\quad
(X,p)\text{ analytically Q-factorial}.
\quad}
\tag{CP10}
\]

Here is a proof that does not require a stack. Choose a small Stein representative \(V\), put \(U=V\setminus\{p\}\), and let \(M\) be any rank-one reflexive sheaf defined near \(p\). Klt spaces have quotient singularities away from a closed set of codimension at least three, by [Greb–Kebekus–Kovács–Peternell, Proposition 9.4](https://arxiv.org/pdf/1003.2913#page=21). In dimension three we may therefore shrink so that \(U\) has quotient singularities, hence is locally analytically Q-factorial. For this fixed \(M\), choose \(a>0\) such that

\[
L=M^{[a]}|_U
\tag{CP11}
\]

is a line bundle on \(U\). The existence of one common exponent follows by taking a common multiple of the Cartier indices at the finitely many codimension-two singular germs; equivalently, use a finite open cover of the punctured spectrum of the Noetherian local ring. The resulting nonfree locus has germ contained in \(\{p\}\), so a smaller analytic representative realizes (CP11).

Depth three still gives

\[
H^1(U,E|_U)=0.
\tag{CP12}
\]

Although \(U\) need not be smooth, the transition functions \(g_{ij}\) of \(L\) define a cocycle

\[
d\log g_{ij}\in E(U_i\cap U_j).
\tag{CP13}
\]

Its class vanishes by (CP12). Consequently there are local reflexive one-forms \(\alpha_i\), after refining the cover if necessary, with

\[
\alpha_j-\alpha_i=d\log g_{ij}.
\tag{CP14}
\]

These are connection forms with values in the reflexive cotangent sheaf. On \(V_{\mathrm{reg}}\) they define an ordinary holomorphic connection on \(L|_{V_{\mathrm{reg}}}\). The reflexive two-forms \(d\alpha_i\) glue, because \(d(d\log g_{ij})=0\), and give a section of \(\Omega_U^{[2]}\). This section extends reflexively across \(p\) and is closed. Jörder's Lemma 4.25 again supplies a local primitive \(\beta\). Replacing each \(\alpha_i\) by \(\alpha_i-\beta\) makes the connection on \(V_{\mathrm{reg}}\) flat.

By [Braun, Theorem 1](https://arxiv.org/pdf/2004.00522), the regional fundamental group \(\pi_1(V_{\mathrm{reg}})\) is finite for a sufficiently small klt representative. The flat line bundle therefore has finite monodromy: for some \(b>0\),

\[
M^{[ab]}|_{V_{\mathrm{reg}}}\simeq
\mathcal O_{V_{\mathrm{reg}}}.
\tag{CP15}
\]

Both sides extend reflexively across a subset of codimension at least two, giving \(M^{[ab]}\simeq\mathcal O_V\). Since \(M\) was arbitrary, this proves (CP10).

The connection in this proof is first built using reflexive one-forms on the coarse puncture. No equality with the ordinary Kähler cotangent sheaf at a singular point of \(U\) is asserted. Flatness and monodromy are used only on the ordinary smooth locus. The proof therefore avoids both a stack Atiyah-class comparison and a stack fundamental-group comparison.

## Residual-group consequence

Let the germ now be isolated, Gorenstein, and canonical of dimension three, and assume its reflexive cotangent Schur tensors are MCM. Work over the analytic local ring. For the residual reductive group

\[
H\subseteq\mathrm{SL}(V),\qquad \dim V=3,
\tag{CP16}
\]

constructed from the actual cotangent tensor category, a one-dimensional representation corresponds, by lifting idempotents, to a rank-one reflexive tensor object. The preceding result makes every such object torsion under reflexive tensor product. Reflection of isomorphisms in the residual quotient then makes the corresponding character finite. Characters of \(H^0\) need not extend to \(H\), so this statement alone does not eliminate the connected center.

The geometric route avoids that issue. The tensor section applied to the finite component quotient \(H/H^0\) gives a finite quasi-étale cover \(q:Y\to X\), with the associated reduction of structure group to \(H^0\). If \(V|_{H^0}\) is reducible, complete reducibility and dimension three give a one-dimensional summand. The reduction therefore gives an actual rank-one reflexive direct summand \(L\) of \(\Omega_Y^{[1]}\).

The cotangent module upstairs is MCM: its finite pushforward is

\[
q_*\Omega_Y^{[1]}
\simeq\bigl(E\otimes q_*\mathcal O_Y\bigr)^{**},
\]

a tensor object of the original all-Schur-MCM category, and depth is unchanged under the corresponding finite local extension. Q-factoriality on \(Y\) now makes \(L\) torsion. A finite cyclic quasi-étale cover trivializes \(L\), so its reflexive cotangent module has a free summand. By the separate absence-of-free-cotangent-summands lemma for an isolated singular klt germ, this last cover is smooth. Hence \(X\) is a quotient germ, contrary to the nonquotient branch.

Thus \(H^0\) acts irreducibly in that branch. A connected reductive subgroup of \(\mathrm{SL}_3\) with irreducible three-dimensional representation is semisimple; the possibilities are

\[
H^0\simeq\mathrm{SL}_3
\quad\text{or}\quad
H^0\simeq\mathrm{SO}_3
\tag{CP17}
\]

for a positive-dimensional residual group of an isolated nonquotient germ. The exclusion of these two remaining possibilities is not supplied here. This reasoning uses the geometric structure-group reduction, not an asserted equivalence between the full residual tensor categories before and after base change. The proof of the finite-cover construction and the absence-of-free-summand argument belongs to the complementary residual-group analysis; the new input of this note is the Q-factoriality implication (CP1), strengthened to (CP10).

## Boundary

The isolated rational statement works in every dimension at least three. The nonisolated argument above is stated for locally algebraic klt threefold germs: it uses Q-factoriality on the puncture, degree-two reflexive Poincaré exactness, and finite regional fundamental group. It does not assert the same implication for an arbitrary nonisolated rational singularity or in higher dimension without the punctured Q-factoriality condition.

This argument does not rely on finiteness of all rank-one MCM modules. That general finiteness route meets the conjectures discussed by [Dao–Kurano, §4](https://arxiv.org/pdf/1412.2182). Cotangent depth supplies the additional geometric input here through the Atiyah obstruction and degree-two reflexive Poincaré exactness.
