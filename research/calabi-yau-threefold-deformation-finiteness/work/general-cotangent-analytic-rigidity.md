# Cotangent rigidity and the orthogonal section obstruction

Date: 2026-10-27. Status: an exact quaternion-order and conic-cohomology reformulation of the actual orthogonal branch, together with an explicit obstruction to replacing a conic section by Brauer triviality. These deductions await independent mathematical review. No upgrade from residual formal curvature to an actual flat or locally symmetric connection is obtained.

This continues the [orthogonal residual analysis](general-cotangent-orthogonal-residual.md) and the [formal residual classification](general-cotangent-irreducible-residual.md). The new observations concern actual bundles on the quotient puncture. They do not identify a residual tensor fiber with an ordinary tangent space of the singularity.

## Setup

Let \((X,p)\) be a locally algebraic complex Gorenstein canonical threefold germ whose reflexive cotangent Schur tensors are all MCM. In the orthogonal branch, pass to the tensor-generated component cover as in the [component-cover argument](general-cotangent-differential-core.md#component-cover). Rename that cover \(X\). There is then an actual perfect symmetric isomorphism

\[
g:T_X\xrightarrow{\sim}\Omega_X^{[1]}.
\tag{AR1}
\]

Choose a sufficiently small Stein representative \(V\), put \(U=V\setminus\{p\}\), and let \(\mathcal U\to U\) be the canonical smooth stack of its quotient singularities. Write \(\mathcal T\) for the stack tangent bundle. The metric and a compatible volume form give an oriented \(\mathrm{SO}_3\)-bundle on \(\mathcal U\).

Let \(\mathcal M_j\) be the bundle associated with the irreducible representation of \(\mathrm{SO}_3\) of dimension \(2j+1\), and let \(M_j\) be its coarse reflexive extension to \(V\). Thus

\[
M_0=\mathcal O_V,\qquad M_1\simeq T_V\simeq\Omega_V^{[1]},
\qquad H^1(\mathcal U,\mathcal M_j)=0.
\tag{AR2}
\]

The last equality follows from the MCM property and exact coarse pushforward on the tame quotient stack.

## Quaternion order

The even Clifford algebra of the oriented rank-three metric is, as a vector bundle,

\[
\mathcal A=\operatorname{Cl}^{+}(\mathcal T,g)
\simeq\mathcal O_{\mathcal U}\oplus\bigwedge^2\mathcal T
\simeq\mathcal O_{\mathcal U}\oplus\mathcal T.
\tag{AR3}
\]

It is an Azumaya algebra of degree two on the smooth stack. This can be seen in an orthonormal frame, where it is the usual split complex quaternion algebra \(\operatorname{Mat}_2(\mathbf C)\). The transition action is the adjoint identification \(\mathrm{PGL}_2\simeq\mathrm{SO}_3\).

Its multiplication extends to the coherent reflexive module

\[
A=R\oplus T_R.
\tag{AR4}
\]

Indeed, the Clifford product is a combination of the metric pairing and the cross product defined by the metric and volume. These are maps between reflexive tensor objects and hence define ordinary bilinear maps into the reflexive target. Associativity and the unit identity hold on the smooth locus and consequently everywhere. The resulting algebra is module-finite over \(R\), has center \(R\), and is generically a central simple algebra of degree two.

The \(R\)-module \(A\) is MCM, and reduced trace identifies \(A\) with its \(R\)-dual. Moreover,

\[
\operatorname{End}_R(A)
\simeq R^{\oplus2}\oplus M_1^{\oplus3}\oplus M_2
\tag{AR5}
\]

is MCM. Formula (AR5) is the decomposition of \((\mathbf1\oplus V)^{\otimes2}\), using \(V\otimes V=\mathbf1\oplus V\oplus V_2\).

These are assertions about a reflexive quaternion order. Neither (AR3) nor trace self-duality makes \(A\) Azumaya at the marked point, or locally free over the singular coarse puncture. The coevaluation needed for an ordinary separability idempotent lies a priori in a reflexive tensor product. Thus (AR4) does not supply a noncommutative crepant resolution or a maximal modifying module.

## Conic cohomology

Let

\[
q:Q\longrightarrow\mathcal U
\tag{AR6}
\]

be the conic of isotropic lines in \(\mathcal T\), and put \(L=\mathcal O_Q(1)\), using its quadratic embedding in \(\mathbf P(\mathcal T)\). On every geometric fiber, \(L\) is \(\mathcal O_{\mathbf P^1}(2)\). Relative adjunction and \(\det\mathcal T\simeq\mathcal O\) give

\[
L\simeq\omega_{Q/\mathcal U}^{-1}.
\tag{AR7}
\]

Fiberwise polynomial functions on a ternary null cone are harmonic symmetric tensors. Consequently, for \(j\geq0\),

\[
q_*L^j\simeq\mathcal M_j,
\qquad R^1q_*L^j=0.
\tag{AR8}
\]

For \(m\geq1\), relative duality gives

\[
q_*L^{-m}=0,
\qquad R^1q_*L^{-m}
\simeq(q_*L^{m-1})^*
\simeq\mathcal M_{m-1}.
\tag{AR9}
\]

Leray and (AR2) therefore imply the concrete vanishings

\[
\boxed{
H^1(Q,L^j)=0\quad(j\geq0),
\qquad H^2(Q,L^{-m})=0\quad(m\geq1).
}
\tag{AR10}
\]

The complementary cohomology is not asserted to vanish. For example,

\[
H^1(Q,L^{-m})\simeq H^0(\mathcal U,\mathcal M_{m-1}),
\qquad
H^2(Q,L^j)\simeq H^2(\mathcal U,\mathcal M_j).
\tag{AR11}
\]

Thus the harmonic MCM tower has an exact interpretation on a single relatively anticanonical conic bundle. It does not yet prove finite generation of its extended section algebra \(\bigoplus_{j\geq0}M_j\), or the existence of a section of \(q\).

## Brauer class and section

The class of \(\mathcal A\) is a two-torsion Brauer class

\[
\beta\in\operatorname{Br}(\mathcal U)[2].
\tag{AR12}
\]

If \(\beta=0\), there is a rank-two vector bundle \(\mathcal F\) with

\[
\mathcal A\simeq\operatorname{End}(\mathcal F),
\qquad
\mathcal T\simeq\operatorname{End}_0(\mathcal F),
\qquad
Q\simeq\mathbf P(\mathcal F).
\tag{AR13}
\]

A section of \(Q\), however, requires a line subbundle or a line quotient of \(\mathcal F\). The existence of \(\mathcal F\) alone does not provide either. In the actual cotangent setting a conic section would produce an isotropic line subbundle of \(\mathcal T\), so the [isotropic-line theorem](general-cotangent-orthogonal-residual.md#isotropic-line) would force quotient uniformization. This is precisely why the section issue matters.

The following explicit bundle shows that Brauer triviality, trivial fundamental group, trivial Picard group, and vanishing ordinary Chern classes do not settle that issue, even over a punctured smooth threefold.

## Koszul example

Let \(B\) be a small ball about the origin in \(\mathbf C^3\), let \(U_0=B\setminus\{0\}\), and define

\[
0\longrightarrow\mathcal F
\longrightarrow\mathcal O_{U_0}^{\oplus3}
\xrightarrow{(z_1,z_2,z_3)}\mathcal O_{U_0}
\longrightarrow0.
\tag{AR14}
\]

The map is surjective on \(U_0\), so \(\mathcal F\) is a rank-two vector bundle with trivial determinant. Put

\[
\mathcal E=\operatorname{End}_0(\mathcal F).
\tag{AR15}
\]

The trace form is a nondegenerate symmetric form on \(\mathcal E\), and conjugation gives its oriented \(\mathrm{SO}_3\)-structure. Its null conic is \(\mathbf P(\mathcal F)\): a nonzero traceless nilpotent endomorphism has an image line equal to its kernel, and this identifies the two conics. Its Clifford Brauer class is zero because the degree-two Azumaya algebra is \(\operatorname{End}(\mathcal F)\).

The puncture retracts onto \(S^5\), so it is simply connected and \(H^2(U_0,\mathbf Z)=H^4(U_0,\mathbf Z)=0\). In particular all ordinary Chern classes of \(\mathcal F\) vanish. Depth three gives \(H^1(U_0,\mathcal O)=0\), and the exponential sequence then gives \(\operatorname{Pic}(U_0)=0\).

Nevertheless \(\mathbf P(\mathcal F)\) has no holomorphic section. Indeed, a section would supply a line subbundle \(\mathcal L\subset\mathcal F\). Its quotient is also a line bundle. Both are trivial by \(\operatorname{Pic}(U_0)=0\), and the extension would split because \(H^1(U_0,\mathcal O)=0\). This would make \(\mathcal F\simeq\mathcal O^{\oplus2}\). But taking cohomology in (AR14), and writing \(R=\mathbf C\{z_1,z_2,z_3\}\), gives

\[
H^1(U_0,\mathcal F)
\simeq R/(z_1,z_2,z_3)
\simeq\mathbf C,
\tag{AR16}
\]

which contradicts such a splitting.

The failure of the required MCM hypothesis is also explicit. Let \(K=\Gamma(U_0,\mathcal F)\). Its Koszul presentation has three minimal generators, so \(\dim_{\mathbf C}K/\mathfrak mK=3\). Tensor (AR14) with \(\mathcal F^*\simeq\mathcal F\). Since multiplication by every \(z_i\) annihilates (AR16), the cohomology sequence gives

\[
0\longrightarrow K/\mathfrak mK
\longrightarrow H^1(U_0,\operatorname{End}\mathcal F)
\longrightarrow\mathbf C^3
\longrightarrow0.
\tag{AR17}
\]

Trace splits \(\operatorname{End}\mathcal F=\mathcal O\oplus\mathcal E\), and hence

\[
\boxed{h^1(U_0,\mathcal E)=6.}
\tag{AR18}
\]

Its coherent reflexive extension therefore has depth two. This example is not a cotangent example and does not satisfy the all-Schur-MCM hypothesis. It locates the failure already in the first rank-three orthogonal bundle, rather than furnishing a counterexample to the desired quotient theorem.

## Rigidity boundary

For actual tensor bundles \(\mathcal M,\mathcal N\) in the cotangent category, all-Schur MCM does give

\[
H^1\bigl(\mathcal U,\mathcal H om(\mathcal M,\mathcal N)\bigr)=0.
\tag{AR19}
\]

Thus an extension of these two bundles splits, and each such bundle has trivial infinitesimal deformation theory over the fixed puncture. Induction over square-zero thickenings gives the corresponding formal rigidity of the underlying bundle. This does not construct a flat connection: curvature is an actual section of \(\Omega^2\otimes\operatorname{End}(\mathcal M)\), not a class in the group (AR19). Nor does (AR19) supply a missing line subbundle of the spinor bundle in (AR13).

The metric source [Druel, §7](https://arxiv.org/pdf/1606.09006#page=25) supplies the Levi-Civita connection and a compact-subvariety Chern consequence. It contains no local extension statement that removes these obstructions at the singular point.

The current analytic gap can therefore be stated without a formal-to-actual inference: prove that the actual cotangent origin, together with (AR10) and (AR19), forces a section of the null conic, finite generation of its extended harmonic algebra, or actual parallel curvature. None of these implications is established here. Finite quasi-étale ascent outside the already tensor-generated component cover also remains unproved.

Continuation on 2026-10-27: [the spinor-depth construction](general-cotangent-spinor-depth.md) gives an orthogonal example whose rank-three endomorphism summand is MCM although the spinor has depth two and the null conic has no section after any finite cover. Its next harmonic has defect 20, so it still fails the full tower. The [weighted-root criterion](general-crepant-stack-root.md) supplies an independent geometric route from the actual Atiyah identity to a weighted-projective stack cover.
