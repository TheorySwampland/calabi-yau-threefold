# Canonical extension and geometric realization

## Result

This exploration reaches the actual geometric realization question without replacing it by an abstract lattice. It establishes a finite necessary test on the primitive root section ring, an actual smooth family of surfaces whose unique canonical extensions change from smooth to nodal, and exact identities for the Hodge variation of a genuine canonical-section family.

None gives a uniform upper bound on primitive degree. The available global Gaussian nonextension estimates have an impossible numerical hypothesis at the canonical polarization. The actual Hodge family is far from the equality case of the Arakelov inequality, even though the extension direction is unique. The nodal example shows that root cohomology, the forced Hilbert function, \(N_2\), and the one-dimensional extension space do not together decide smoothness.

The [syzygy note](canonical-extension-syzygy.md) supplies the precise extendability sources and the singular-extension example. The [period note](canonical-extension-period.md) derives the actual Gauss–Manin and Hodge-bundle formulas. The earlier [fixed-index extension calculation](fixed-index-extension.md) is used as an input, without a new audit.

## Intrinsic candidate

The candidate data are a smooth regular projective surface \(S\) and an ample primitive line bundle \(A\), with

\[
\rho(S)=1,\qquad K_S=121A,\qquad
K_S^2=121^3d,\qquad c_2(S)-K_S^2=121c,
\]

such that the canonical embedding satisfies \(N_2\) and

\[
\beta(S)=h^1(S,T_S(-K_S))=1.
\tag{1}
\]

For every strict smooth projective Calabi–Yau threefold \(X\) of Picard rank one, the inherited construction produces such a surface in \(|121H|\), with \(H\) the primitive positive divisor class and \(d=H^3\). Conversely, an actual smooth canonical hyperplane extension has the required strict Calabi–Yau and rank-one properties by the previous canonical-section reduction.

The remaining question is therefore whether a surface satisfying the intrinsic conditions can have an everywhere-smooth nonconical extension when \(d\) is arbitrarily large. The finite quadratic and cubic compatibility conditions already distinguish integrability of the extension direction. They leave its smoothness as an additional geometric condition.

## Primitive-root test

A smooth extension forces information in the root grading that the canonical grading alone does not provide.

**Proposition.** If \(S\) admits a smooth canonical Calabi–Yau extension \(X\), then the root \(A\) extends to a primitive ample line bundle \(H\) on \(X\), with \(S\in|121H|\). Moreover,

\[
H^1(S,jA)=0\quad(j\in\mathbb Z)
\tag{2}
\]

and

\[
h^0(S,jA)=\frac{j^3d}{6}+\frac{jc}{12}
\qquad(1\leq j\leq120).
\tag{3}
\]

**Proof.** Integral weak Lefschetz makes the restriction lattice saturated. Since \(121c_1(A)\) extends, \(c_1(A)\) extends integrally. The exponential sequence on the strict Calabi–Yau identifies this integral class with a line bundle; restriction injectivity gives the claimed equality of its \(121\)-st power with \(\mathcal O_X(S)\). Its power is ample and its restriction is primitive, proving ampleness and primitivity of \(H\).

Kodaira vanishing, duality and strictness give \(H^1(X,jH)=H^2(X,jH)=0\) for every integer \(j\). The exact sequence

\[
0\longrightarrow\mathcal O_X((j-121)H)
\longrightarrow\mathcal O_X(jH)
\longrightarrow\mathcal O_S(jA)\longrightarrow0
\]

proves (2). For the range in (3), the first term has no section, so threefold Riemann–Roch computes the root sections. ∎

For an intrinsic surface, (2) requires only the sixty checks

\[
H^1(S,jA)=0,\qquad 1\leq j\leq60.
\tag{4}
\]

Duality pairs \(j\) with \(121-j\); regularity and Kodaira vanishing cover the remaining values. Equivalently the full section ring \(R(S,A)\) must be Cohen–Macaulay, with no assumption that this root ring is generated in degree one.

The numerical equations in (3) likewise reduce to the first sixty values once (2) is known. Surface Riemann–Roch and duality give

\[
h^0(S,jA)+h^0(S,(121-j)A)
=\chi(S,jA),
\]

and the two corresponding cubic expressions in (3) have exactly this sum. These are finite geometric tests at a fixed index, retaining the primitive polarization.

Regularity of \(S\) and Gorensteinness of the canonical ring do not imply the root-ring condition: Catanese's [*Subcanonical graded rings which are not Cohen–Macaulay*, Theorem 2](https://arxiv.org/pdf/1402.3815v1) gives actual regular root-divisible surfaces with intermediate cohomology. That source separates the conditions; its examples are not asserted to satisfy the full rank-one index-\(121\) problem.

## Smoothness calibration in an actual surface family

The following example shows that the primitive-root test cannot replace the smoothness test, even after all conditions in (1) are imposed.

Let \(X_0\subset\mathbb P^4\) be a factorial quintic with one ordinary double point. Take a very general degree-\(121\) hypersurface \(G\) and set

\[
S_0=X_0\cap G.
\]

Then \(S_0\) is smooth and misses the node. With \(A=\mathcal O_{S_0}(1)\),

\[
\operatorname{Pic}(S_0)=\mathbb ZA,\qquad
K_{S_0}=121A,\qquad d=5,\qquad c=50.
\tag{5}
\]

The [syzygy note](canonical-extension-syzygy.md#a-surface-with-a-unique-singular-extension-at-index-121) verifies the required hypotheses using Cheltsov's factoriality theorem, Ravindra–Srinivas's class-group Noether–Lefschetz theorem, and the Gallego–Purnaprajna syzygy bound for canonical Calabi–Yau singularities.

The root ring is the complete-intersection ring of degrees \(5,121\), so (2)–(4) hold. The normal sequence in \(\mathbb P^4\), twisted by \(-121A\), has normal term

\[
\mathcal O_{S_0}(-116A)\oplus\mathcal O_{S_0}.
\]

The Euler sequence and projective-normal multiplication give vanishing of \(H^0\) and \(H^1\) of the ambient twisted tangent term. Consequently \(\beta(S_0)=1\), and the constant in the final summand is the nonzero normal extension direction of \(S_0\subset X_0\). The canonical embedding satisfies \(N_2\).

Wahl's [universal-extension theorem, Theorem 2.8](https://arxiv.org/pdf/math/0104172v1), now identifies \(X_0\), embedded by \(121H\), as the unique nonconical one-step extension. It is nodal. The cone extension is also singular. Thus \(S_0\) satisfies all the displayed intrinsic conditions and root-ring tests but has no smooth canonical extension.

This can be placed in one actual smooth surface family. Smooth the nodal quintic by \(X_t\), keeping \(G\) fixed and sufficiently general. The intersections \(S_t=X_t\cap G\) remain smooth near \(t=0\). Their root Hilbert function, intermediate-cohomology vanishing, \(N_2\), and \(\beta=1\) persist. The central surface and very general nearby surfaces have Picard rank one. The unique extension is nodal at \(t=0\) and smooth for \(t\neq0\).

This is a fixed-degree calibration, not an unbounded-degree construction or an exclusion theorem for large \(d\). It shows concretely that actual smoothness changes while these intrinsic numerical and coarse syzygy conditions remain unchanged.

## Scope of Gaussian nonextension

There are general nonextension theorems, but their hypotheses do not close the canonical case.

Knutsen–Lopez–Muñoz, [*On the extendability of projective surfaces*, Corollary 3.3](https://arxiv.org/pdf/math/0605750v2), treats an embedding by \(qB+\Delta\) and requires, among other hypotheses,

\[
q>
\left\lceil
\frac{B K_S+2-B\Delta}{B^2}
\right\rceil+1.
\]

At the canonical polarization, \(\Delta=K_S-qB\), this becomes

\[
q>\left\lceil q+\frac{2}{B^2}\right\rceil+1,
\tag{6}
\]

which is impossible. Increasing primitive degree never repairs this hypothesis. In particular, the equation \(K_S=121A\) does not make the canonical embedding a \(121\)-pluricanonical embedding. The paper's underlying auxiliary-curve Gaussian criterion remains available only with additional surjectivity information.

Likewise the Zak–L'vovsky bound at extension dimension one excludes a second extension step, while allowing the first Calabi–Yau extension sought here. Wahl's theorem establishes universality from a supplied nonzero extension; it is not a general assertion that the resulting threefold is smooth.

Wahl also gives a genuinely global exclusion mechanism: a sufficiently positive smooth divisor on an additional ambient variety \(W\) cannot have a Calabi–Yau extension unless \(W\) is already Calabi–Yau, under his stated hypotheses. The application requires that extra ambient realization and its positivity assumptions. It does not construct such a \(W\) for every intrinsic candidate, or give a primitive-degree threshold uniform over all possible \(W\).

## Actual period constraint

The period route uses the genuine universal section family, rather than a formally admissible Hodge lattice. Let \(X\) now be smooth, set

\[
M=121H,\quad v=M^3,\quad C=c_2(X)M,\quad
p=p_g(S)=\frac v6+\frac C{12}-1,\quad h=h^{2,1}(X).
\]

The normal extension class \(\epsilon\in H^1(T_S(-K_S))\) controls moving-section Kodaira–Spencer classes. If \(s,t\in H^0(K_S)\), its Higgs map is

\[
\theta_s(t)=\delta(st),
\]

where \(\delta\) is the connecting map of

\[
0\longrightarrow\Omega_S^1
\longrightarrow T_X|_S\otimes K_S
\longrightarrow2K_S\longrightarrow0.
\]

The fixed-index vanishings and \(\rho(X)=1\) make \(\delta\) surjective onto primitive \(H^{1,1}(S)\); canonical projective normality then gives

\[
\operatorname{Sym}^2H^{2,0}(S)\twoheadrightarrow
H^{1,1}(S)_{\mathrm{prim}}.
\tag{7}
\]

Horizontality and polarization impose a symmetric four-tensor through the pairing of the images in (7). This is an actual Gauss–Manin integrability condition. It is stronger than specifying ranks, an abstract period point, or an arbitrary matrix.

There are also exact global identities. Over the full linear system \(\mathbb P=|M|\simeq\mathbb P^p\), universal adjunction identifies the top Hodge bundle with

\[
f_*\omega_{\mathcal S/\mathbb P}\simeq T_{\mathbb P}.
\tag{8}
\]

A Lefschetz pencil therefore has top Hodge degree \(p+1\). Its number of nodal critical values is

\[
N=4v+2C+2h-2=24(p+1)+2h-2.
\tag{9}
\]

The [period note](canonical-extension-period.md) derives (7)–(9), including the global bundle sequence and the discriminant Euler calculation.

The order-two local node monodromy is killed by a double cover of the pencil branched at its \(N\) critical values. The variation extends over that compact curve, with top Hodge degree \(2(p+1)\) and cotangent degree \(N-4\). Viehweg–Zuo's [weight-two Arakelov inequality, Lemma 4](https://arxiv.org/pdf/math/0504542) becomes exactly

\[
2(p+1)\leq p(N-4)
=p(24p+18+2h).
\tag{10}
\]

Its left-to-right ratio tends to zero as \(d\), hence \(p\), tends to infinity. Thus the strongest actual variation computed here is far from the maximal-Higgs equality regime. A one-dimensional extension space cannot supply the equality hypothesis required by the cited rigidity theorem.

## Remaining realization condition

The new tests are geometric and useful for a proposed actual surface: the primitive-root cohomology and section count can fail; the Gaussian maps require specific surjectivity; and an integrable unique extension can still be singular. The period calculation supplies additional identities on every actual smooth extension, but the standard global curvature estimate explicitly permits the hypothetical growth.

No actual sequence of canonically embedded rank-one surfaces with smooth strict Calabi–Yau extensions and unbounded primitive \(d\) is constructed. No uniform theorem forcing the smooth extension locus to be empty for large \(d\) is obtained.

The unresolved input is now specific: one needs geometric control of the smooth locus of the unique extension that is stronger than the root Hilbert package, \(N_2\), \(\beta=1\), and the actual Higgs and Hodge-bundle identities above. Those data are not being substituted for an algebraic realization, a horizontal period map, or a compact smooth threefold.
