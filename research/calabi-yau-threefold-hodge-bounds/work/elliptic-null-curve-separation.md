# Elliptic null curves and separation from singular points

Research date: 2026-10-16. Status: new geometric deductions from the completed mixed acyclicity theorem, pending separate independent review. This note does not reopen the module or null-prime elimination arguments.

## Setting and result

Keep the canonical residual setting of [Radical twist acyclicity](radical-twist-acyclicity.md). In particular, $Y$ is a normal projective klt threefold with $K_Y\sim0$, and $D$ is a nef Cartier divisor that is cohomologically $1$-ample. Set

$$
F=\Omega_Y^{[1]}.
$$

The accepted inputs used here are

$$
H^1(Y,F\otimes\mathcal O_Y(mD))=0
\qquad(m\gg0),
\tag{1}
$$

and, for every one-dimensional closed subscheme $Z\subset Y$ whose fundamental cycle is $D$-null,

$$
\chi(\mathcal O_Z)\ge0.
\tag{2}
$$

The second statement is proved in [Actual null curves and the Hessian radical](actual-null-curve-constraints.md). Neither the new maximal Cohen–Macaulay theorem nor negative cotangent twists are needed for the following conclusions.

Every integral curve $C\subset Y$ with $DC=0$ satisfies:

* $C$ is a smooth elliptic curve.
* $\mathcal O_C(D)$ is nontorsion in $\operatorname{Pic}^0(C)$.
* The reflexive differential restriction $F|_C\to\Omega_C^1$ is surjective.
* Either $C\subset Y_{\mathrm{sing}}$ or $C\subset Y_{\mathrm{reg}}$. A null curve cannot meet the singular locus in only finitely many points.

Distinct integral $D$-null curves are disjoint. Thus every reduced null curve is a disjoint union of smooth elliptic curves. In particular, there are no rational $D$-null curves, whether in the smooth locus, meeting the singular locus, or contained in it.

For a curve lying in $Y_{\mathrm{reg}}$, both $N_{C/Y}$ and $\Omega_Y^1|_C$ are semistable of degree zero. These conclusions concern actual curves; they do not identify the full closed null face of the cone of curves.

## Restriction of cotangent vanishing

Let $C\subset Y$ be any integral $D$-null curve, let $i:C\hookrightarrow Y$ be its inclusion, and let

$$
\nu:\widetilde C\longrightarrow C,
\qquad f=i\circ\nu,
\qquad L=f^*\mathcal O_Y(D)
$$

be its normalization and the resulting degree-zero line bundle. Put $G=i^*F$. The natural quotient $F\to i_*G$ has a coherent kernel $K$. Twisting by $mD$ gives

$$
H^1(Y,F(mD))\longrightarrow
H^1(C,G\otimes\mathcal O_C(mD))
\longrightarrow H^2(Y,K(mD)).
$$

The first term vanishes by (1), and the last by $1$-ampleness. Consequently

$$
H^1(C,G\otimes\mathcal O_C(mD))=0
\qquad(m\gg0).
\tag{3}
$$

The natural map $G\to\nu_*\nu^*G$ is an isomorphism at the generic point of $C$. Its kernel and cokernel therefore have finite support, even if $G$ has torsion. Splitting this map into two short exact sequences shows that its map on first cohomology is surjective: finite-support sheaves have no positive cohomology, and a coherent sheaf on a curve has no second cohomology. Projection formula and finiteness of $\nu$ then give

$$
\boxed{H^1(\widetilde C,f^*F\otimes L^m)=0
\qquad(m\gg0).}
\tag{4}
$$

The same conclusion holds after quotienting $f^*F$ by its torsion subsheaf, and for every quotient of $f^*F$: the kernel of a quotient has no second cohomology on $\widetilde C$.

## Reflexive pullback excludes rational curves

[Kebekus, Theorem 1.3, Theorem 5.2, and Corollary 5.10](https://arxiv.org/pdf/1210.3255#page=3) give a functorial sheaf morphism

$$
d_{\mathrm{refl}}f:f^*F\longrightarrow\Omega_{\widetilde C}^1.
\tag{5}
$$

It exists even when $C$ is contained in $Y_{\mathrm{sing}}$. The morphism is not zero. Indeed, choose a regular function $h$ on an affine open subset of $Y$ whose restriction to $C$ is nonconstant. Functoriality applied to the map $h:Y\supset U\to\mathbf A^1$ identifies the pullback of $dh$ with $d(h\circ f)$, which is nonzero in characteristic zero. Compatibility with exterior differentiation is also stated in [Kebekus, Proposition 5.13](https://arxiv.org/pdf/1210.3255#page=21).

Since $\widetilde C$ is smooth, the image of (5) has the form

$$
J=\omega_{\widetilde C}(-A)
$$

for an effective divisor $A$ on $\widetilde C$. Applying (4) to this quotient and using curve Serre duality gives

$$
0=H^1(\widetilde C,J\otimes L^m)
\simeq H^0(\widetilde C,\mathcal O_{\widetilde C}(A)\otimes L^{-m})^*
\qquad(m\gg0).
\tag{6}
$$

If $\widetilde C\simeq\mathbf P^1$, then $L\simeq\mathcal O_{\mathbf P^1}$ because it has degree zero. The right side of (6) is nonzero, since $A$ is effective. Hence $C$ cannot be rational.

More generally, (6) proves that $L$ is nontorsion: if it had finite order, infinitely many sufficiently large $m$ would make $L^m$ trivial, again contradicting effectivity of $A$. If $g=g(\widetilde C)$, Riemann–Roch applied to the line bundle in (6) also gives

$$
\deg A\le g-1.
\tag{7}
$$

These deductions use only (1), $1$-ampleness, and $DC=0$; the genus bound (2) has not yet been used.

## Ellipticity and disjointness

Equation (2) gives $p_a(C)\le1$. Normalization gives

$$
p_a(C)=g(\widetilde C)+\operatorname{length}(\nu_*\mathcal O_{\widetilde C}/\mathcal O_C).
$$

The exclusion of rational curves gives $g(\widetilde C)\ge1$. Thus both genera are one and the normalization defect is zero. The curve $C$ is normal, hence smooth, and elliptic. Equation (7) now forces $A=0$, so (5) is surjective everywhere.

Let $C_1,C_2$ be distinct integral null curves. If they meet, their scheme-theoretic intersection $Z$ is nonempty and has finite positive length. For the reduced union $C_1\cup C_2$, the standard exact sequence gives

$$
\chi(\mathcal O_{C_1\cup C_2})
=\chi(\mathcal O_{C_1})+\chi(\mathcal O_{C_2})-\operatorname{length}Z
=-\operatorname{length}Z<0.
$$

This contradicts (2). Therefore the curves are disjoint.

## A curve meeting the smooth locus avoids every singular point

Suppose $C$ meets $Y_{\mathrm{reg}}$. It is already a smooth elliptic curve, so write $i:C\hookrightarrow Y$ and set

$$
V=i^*F/\operatorname{torsion}.
$$

This is a vector bundle of rank three. Because $\det F\simeq\mathcal O_Y$, the determinant evaluation $\bigwedge^3F\to\mathcal O_Y$ restricts to a generically nonzero map

$$
\det V\longrightarrow\mathcal O_C.
$$

It factors through the torsion quotient because the target is torsion-free. Write its zero divisor as $A_{\det}$ and put $\delta=\deg A_{\det}\ge0$. Then

$$
\deg V=-\delta.
$$

Equation (4), unchanged by the torsion quotient, gives $H^1(C,V\otimes L^m)=0$ for large $m$. Since $C$ is elliptic and $\deg L=0$, Riemann–Roch yields

$$
0\le h^0(C,V\otimes L^m)
=\chi(C,V\otimes L^m)
=-\delta.
$$

Consequently $\delta=0$: determinant evaluation is surjective along $C$.

Here is the local freeness consequence without any assumption that $i^*F$ was initially locally free. At a point $p\in C$, let $\mathfrak a\subset\mathcal O_{Y,p}$ be the image ideal of $\bigwedge^3F_p\to\mathcal O_{Y,p}$. Surjectivity after restriction to $C$ implies $\mathfrak a\mathcal O_{C,p}=\mathcal O_{C,p}$, hence $\mathfrak a=\mathcal O_{Y,p}$. Some three local sections therefore have unit determinant. The map $\mathcal O_{Y,p}^{\oplus3}\to F_p$ they define has an inverse given by determinant cofactors; the identities hold generically and extend because $F_p$ is torsion-free. Thus $F$ is locally free at $p$.

Its dual $T_Y$ is consequently locally free in a neighborhood of $C$. The klt Lipman–Zariski theorem, [Greb–Kebekus–Kovács–Peternell, Theorem 6.1](https://sites.math.washington.edu/~kovacs/current/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf#page=17), makes that neighborhood smooth. Hence

$$
\boxed{C\cap Y_{\mathrm{reg}}\ne\varnothing
\quad\Longrightarrow\quad C\subset Y_{\mathrm{reg}}.}
\tag{8}
$$

The rank-three determinant argument does not apply to a curve contained in $Y_{\mathrm{sing}}$: its torsion-free restricted cotangent sheaf can have generic rank larger than three. No exclusion of this case is asserted.

In the full crepant residual setting, every curve component of $Y_{\mathrm{sing}}$ is $D$-null by the accepted [canonical Chern-localization argument](canonical-null-restriction.md#localization-for-the-composite-morphism). The theorem therefore describes the reduced singular locus: its positive-dimensional components are pairwise disjoint smooth elliptic curves, and its remaining components are isolated points. It does not say that the transverse analytic singularity type is constant along an elliptic component; special points on that component remain possible.

## Normal bundle and endpoint consequence

For $C\subset Y_{\mathrm{reg}}$, adjunction gives $\deg N_{C/Y}=0$. The accepted double-structure argument in [Actual null curves, normal bundles](actual-null-curve-constraints.md#normal-bundles-of-smooth-null-curves), which applies (2) to every ribbon quotient of $N_{C/Y}^*$, says every quotient line bundle of $N_{C/Y}^*$ has nonnegative degree. Therefore $N_{C/Y}$ and its dual are semistable of degree zero. The exact sequence

$$
0\longrightarrow N_{C/Y}^*
\longrightarrow\Omega_Y^1|_C
\longrightarrow\mathcal O_C
\longrightarrow0
$$

makes $\Omega_Y^1|_C$ semistable of degree zero as well.

At the [square-null-prime elimination endpoint](null-prime-wall-elimination.md#endpoint-null-curves), every prime surface contains only finitely many null curves. Combining that result with the present theorem, the remaining actual null curves form a pairwise disjoint collection of smooth elliptic curves, isolated in the reduced Chow space and finite in each bounded ample degree. If there are infinitely many, their degrees are unbounded and their union is Zariski dense. This does not assert infinitesimal rigidity, finiteness of the full collection, or the existence of any null curve.

The closed null curve face remains a separate obstruction. It contains $D^2\ne0$ and can contain limits of positive-$D$-degree curves even if there are no actual null curves. The theorem supplies no absolute bound on the remaining Hessian radical and no abundance conclusion.
