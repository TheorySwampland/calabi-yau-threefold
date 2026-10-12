# Formal vanishing and a local contraction

Date: 2026-10-12. Status: a derived local counterexample and a global exclusion, with proof. Independent review remains pending. No projective contraction of the compact threefold is asserted.

The vanishing theorem in [quotient-null-thickening.md](quotient-null-thickening.md) does not, by itself, imply that an isolated \((1,-3)\) curve has a small analytic contraction. The Donovan–Wemyss example satisfies vanishing for **every** finite subscheme supported on its central curve and has trivial formal Picard kernel. Its obstruction is a family of smooth conics specializing to the doubled central curve. The stronger global fact that all null curves are isolated excludes this particular neighborhood.

## A vanishing lemma

Let \(f:U\to B\) be a proper morphism of noetherian schemes with fibers of dimension at most one, with \(B\) affine, and suppose
\[
R^1f_*\mathcal O_U=0.
\tag{1}
\]
Let \(T\subset U\) be any closed subscheme whose support lies in the fiber over a closed point \(b\in B\). Then
\[
H^1(T,\mathcal O_T)=0.
\tag{2}
\]
Indeed, the relative cohomological dimension bound gives \(R^2f_*\mathcal I_T=0\). Apply \(Rf_*\) to
\[
0\longrightarrow\mathcal I_T\longrightarrow\mathcal O_U
\longrightarrow\mathcal O_T\longrightarrow0.
\]
The segment
\[
R^1f_*\mathcal O_U\longrightarrow R^1f_*\mathcal O_T
\longrightarrow R^2f_*\mathcal I_T
\]
gives \(R^1f_*\mathcal O_T=0\). Affineness of \(B\) now proves (2).

This argument allows embedded points, arbitrary nilpotents, and arbitrary scheme structures on the support. It does not require \(f\) to be small.

If the reduced fiber is \(C\simeq\mathbb P^1\), put \(C_n=V(\mathcal I_C^n)\). The additive and multiplicative exact sequences for the nilradical \(\mathcal J_n\subset\mathcal O_{C_n}\), with the finite logarithm in characteristic zero, give
\[
\ker\!\left(\operatorname{Pic}(C_n)\to\operatorname{Pic}(C)\right)
\simeq H^1(\mathcal J_n)
\simeq H^1(\mathcal O_{C_n})=0.
\tag{3}
\]
The map on Picard groups is surjective because \(H^2(\mathcal J_n)=0\). Thus a line bundle of degree zero on \(C\) is trivial on each \(C_n\), and it is formally trivial. Compatible trivializations can be chosen using the Mittag–Leffler property of the finite-dimensional spaces of nilpotent global sections. Consequently the formal Picard conclusion from the earlier note also holds in the following example.

## The local example

[Donovan–Wemyss, *Contractions and deformations*, Example 6.4, pp. 18–19](https://arxiv.org/pdf/1511.00406v2) starts with the crepant resolution \(A_4\text{-Hilb}(\mathbb A^3)\) and considers a local birational morphism containing its middle curve. It satisfies \(Rf_*\mathcal O=\mathcal O\), has one-dimensional fibers, and contracts a divisor. Its central reduced fiber is a rigid \((1,-3)\) curve. Its deformation algebra is
\[
A_{\mathrm{con}}=
\mathbb C\langle\!\langle u,v\rangle\!\rangle/
\overline{(u^2,v^2)},
\qquad
A_{\mathrm{con}}^{\mathrm{ab}}
=\mathbb C[[u,v]]/(u^2,v^2).
\tag{4}
\]
The first algebra is infinite-dimensional; the second has dimension four. [Hua–Keller, *Cluster categories and rational curves*, §6, p. 44](https://arxiv.org/pdf/1810.00749v6) explicitly identifies this as a rigid \((1,-3)\) curve which is not noncommutatively rigid.

The lemma applies after taking an affine neighborhood of the image point. Every finite subscheme \(T\) supported on \(C\) is contained in its inverse image, so (2) and (3) hold for all such \(T\), including all ordinary ideal-power thickenings \(C_n\).

The geometry can be made explicit. [Nolla de Celis–Sekiya, *Flops and mutations for crepant resolutions of polyhedral singularities*, Theorem 5.3(1), Figure 8, pp. 26–28](https://arxiv.org/pdf/1108.2352v3) provides charts
\[
U_1=\mathbb A^3_{x,y,z},\qquad U_2=\mathbb A^3_{x',y',z'}
\]
around the complete middle curve, where \((x,y,z)=(C_3,c_2,c_3)\) and \((x',y',z')=(B_3,b_2,b_3)\). Changing the displayed quiver basis gives
\[
z'=z^{-1},\qquad y'=-z^{-1}y,\qquad
x'=(1+z)y^2-z^3x.
\tag{5}
\]
For completeness, the change follows by writing \(c_1=y^2-z^2x\), \(A_1=c_1+zx\), and \(x'=c_1+zA_1\). Thus (5) is a direct calculation from the source matrices.

The Jacobian determinant of (5) is \(-1\), so the two affine volume forms patch after changing one sign. This is a smooth local Calabi–Yau model. Its central curve is \(x=y=0\), with \(z\) the affine coordinate on \(\mathbb P^1\). Linearizing (5) gives
\[
x'=-z^3x,\qquad y'=-z^{-1}y,
\]
and hence
\[
N_{C/U}\simeq\mathcal O_C(-3)\oplus\mathcal O_C(1).
\tag{6}
\]

## A moving double cycle

Consider the surface
\[
S\cap U_1:\quad y^2=x(z^2-z+1).
\tag{7}
\]
This equation is also recorded in the source's §7. Substitution into (5) gives
\[
x'=(1+z)x(z^2-z+1)-z^3x=x,\qquad
(y')^2=x\bigl((z')^2-z'+1\bigr).
\tag{8}
\]
Thus \(x\) is a global function on \(S\). With a sign change on the second affine \(y\)-coordinate, the map \(S\to\mathbb A^1_x\) is the projective conic family
\[
\mathscr C=
\left\{Y^2=x(Z^2-ZT+T^2)\right\}
\subset\mathbb A^1_x\times\mathbb P^2_{[Y:Z:T]}.
\tag{9}
\]
There is no point with \(Z=T=0\), so the two charts already contain every complete fiber.

The family is flat: all fibers are plane quadrics with the same Hilbert polynomial. For \(x\ne0\), its quadratic form is nonsingular and the fiber is a smooth rational curve. At \(x=0\), the fiber is the double line \(Y^2=0\), supported on \(C\). Hence the Chow cycles satisfy
\[
[\mathscr C_x]\ \longrightarrow\ 2[C].
\tag{10}
\]
Thus rigidity of the reduced curve does not imply rigidity of its double cycle.

The special fiber \(R\) is a ribbon with
\[
\ker(\mathcal O_R\to\mathcal O_C)\simeq\mathcal O_C(-1),
\tag{11}
\]
as follows either from a doubled line in \(\mathbb P^2\) or from \(y'=-y/z\). Consequently
\[
\chi(\mathcal O_R)=\chi(\mathcal O_C)+\chi(\mathcal O_C(-1))=1,
\qquad H^1(R,\mathcal O_R)=0.
\tag{12}
\]
The moving double cycle is fully compatible with the formal vanishing theorem.

Equation (9) proves directly that \(C\) has no small analytic contraction in this neighborhood. If a neighborhood of \(C\) mapped properly to a Stein germ with exceptional locus exactly \(C\), properness of the family (9) would put all sufficiently nearby compact fibers \(\mathscr C_x\) inside that neighborhood. A compact curve has constant image in a Stein space, so every \(\mathscr C_x\) would also be contracted. This contradicts the exceptional-locus condition.

This proof uses the conic family; it does not assume any conjectural converse involving the deformation algebra.

## The stronger global obstruction

Return to the projective setting of [quotient-null-curve.md](quotient-null-curve.md). Fix the nef divisor \(D\) used there and an ample divisor \(H\). For every integer \(d\), there are only finitely many integral curves \(B\subset Y\) satisfying
\[
D\cdot B=0,\qquad H\cdot B\le d.
\tag{13}
\]

**Proposition.** Every effective null cycle is an isolated point of the reduced Chow space of \(Y\). In particular, this holds for every positive multiple \(m[C]\) of a null curve.

**Proof.** In a connected family of effective one-cycles with fixed homology class, intersection with \(D\) and \(H\) is constant. If \(D\) has degree zero on the family, nefness implies that every irreducible component of every member is null. Its \(H\)-degree is bounded by the total degree \(d\). There are finitely many possible components by (13), and finitely many positive multiplicities because each component has positive integral \(H\)-degree. Thus only finitely many cycles occur, and a connected reduced family is constant. \(\square\)

If the neighborhood (5) occurred around a null curve in \(Y\), the proper conic family (9), composed with its neighborhood embedding into \(Y\), would give a nonconstant local analytic family in the projective Chow space. By (10),
\[
D\cdot\mathscr C_x=2D\cdot C=0,\qquad
H\cdot\mathscr C_x=2H\cdot C.
\]
This contradicts (13). The Donovan–Wemyss neighborhood is therefore excluded by global null-cycle isolation, although it is compatible with all the formal cohomology and formal Picard conclusions.

This proposition concerns the underlying cycle. It does not say that every supported scheme has a zero-dimensional Hilbert deformation space: embedded structure can vary while the cycle remains fixed.

## What an existing local morphism would imply

The following conditional consequence separates existence of a morphism from smallness.

**Proposition.** Suppose an analytic neighborhood \(U\subset Y\) of a finite connected null-curve union \(Z\) has a proper birational morphism
\[
f:U\longrightarrow B
\]
to a normal analytic germ \((B,b)\), with \(f^{-1}(b)_{\mathrm{red}}=Z\) and all fibers of dimension at most one. Then, after shrinking \(B\), \(f\) is a small contraction whose exceptional locus is \(Z\).

**Proof.** If the non-isomorphism locus had a positive-dimensional germ through \(b\), choose a curve through \(b\) in that locus and normalize it. Over its punctured smooth part, a component of the one-dimensional fibers gives a nonconstant family of compact effective curves. After a finite base change and taking a flat limit, this yields a family of cycles whose central member is supported on \(Z\). Properness keeps the limit inside \(f^{-1}(b)\). This construction can be made in the projective Chow space of the ambient \(Y\).

The degrees against \(D\) and \(H\) are constant. The central cycle is null, so every nearby component is null. The preceding proposition forces the cycle family to be constant, whereas different fibers have disjoint supports. Thus the non-isomorphism locus is isolated at \(b\). Since the fiber there is one-dimensional, the restriction is small. \(\square\)

This does not construct \(f\). The formal vanishing theorem has not supplied a proper local morphism, a finitely generated formal function algebra with the required map, or noncommutative rigidity. Excluding the explicit neighborhood above does not settle general \((1,-3)\) contractibility.

[Brown–Wemyss, *Derived deformation theory of crepant curves*, §1.5, p. 6](https://eprints.gla.ac.uk/334631/2/334631.pdf) formulates the noncommutative contraction implication as a conjecture and identifies \((1,-3)\) as the outstanding single-curve case. The remaining question here has a stronger hypothesis: does a rational formal neighborhood together with isolation of every effective Chow multiple force a proper local contraction in the residual projective Calabi–Yau setting? No proof or counterexample satisfying that full combination is established here.
