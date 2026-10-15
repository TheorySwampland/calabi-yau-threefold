# Rank-one ramification cohomology gap

## Status

New exploration result, 2026-10-16; pending human or separately commissioned review. The relative-cotangent interpretation makes the retained cohomology vanishings automatic from Picard rank one. The cusp and conductor line bundles are computed below; their positivity also supplies no degree obstruction in the five remaining branches. No degree bound or existence assertion is made.

## Relative-cotangent theorem

Let \(X\) be a smooth projective strict Calabi–Yau threefold, let \(H\) be very ample, and put \(v=h^0(X,H)\). Choose four basepoint-free sections defining a finite morphism

$$
f:X\longrightarrow\mathbf P^3,\qquad
f^*\mathcal O_{\mathbf P^3}(1)=H.
$$

Assume its ramification divisor \(i:D\hookrightarrow X\) is smooth and its differential has corank one everywhere on \(D\). Then

$$
\Omega_{X/\mathbf P^3}=i_*B
$$

for a line bundle \(B\) on \(D\), and

$$
\boxed{
\begin{aligned}
h^0(D,B)&=0,\\
h^1(D,B)&=h^{1,1}(X)-1,\\
h^2(D,B)&=h^{2,1}(X)+4v-1.
\end{aligned}
}
\tag{1}
$$

This theorem does not assume simple connectivity, primitivity, or an ambient determinantal presentation.

The differential is generically invertible, so its dual is injective and gives

$$
0\longrightarrow f^*\Omega^1_{\mathbf P^3}
\longrightarrow\Omega_X^1
\longrightarrow i_*B
\longrightarrow0.
\tag{2}
$$

The pullback Euler sequence is

$$
0\longrightarrow f^*\Omega^1_{\mathbf P^3}
\longrightarrow\mathcal O_X(-H)^{\oplus4}
\longrightarrow\mathcal O_X
\longrightarrow0.
\tag{3}
$$

Kodaira vanishing and Serre duality give

$$
h^1(f^*\Omega^1_{\mathbf P^3})=1,\qquad
h^2(f^*\Omega^1_{\mathbf P^3})=0,\qquad
h^3(f^*\Omega^1_{\mathbf P^3})=4v-1.
\tag{4}
$$

For the last identity, the dual of \(H^3(\mathcal O_X(-H)^{\oplus4})\to H^3(\mathcal O_X)\) is the injective map from constants to the chosen nonzero four-tuple of sections.

The map

$$
H^1(f^*\Omega^1_{\mathbf P^3})\longrightarrow H^1(\Omega_X^1)
$$

sends the Euler class to \(c_1(H)\), so is injective. Since \(H^0(\Omega_X^1)=H^3(\Omega_X^1)=0\), the long exact sequence of (2) gives the first two assertions of (1) and the short exact sequence

$$
0\longrightarrow H^2(\Omega_X^1)
\longrightarrow H^2(D,B)
\longrightarrow H^3(f^*\Omega^1_{\mathbf P^3})
\longrightarrow0.
$$

This proves (1).

## Determinant application

For the canonical determinant family in [Rank-one determinant Noether–Lefschetz gap](rank-one-determinant-noether-lefschetz-gap.md), set \(h=H|_D\). Its two globally generated line bundles satisfy

$$
A+L=4h,\qquad B=A-h.
\tag{5}
$$

Thus the conditions

$$
H^0(D,A-h)=H^1(D,A-h)=0
$$

are automatic when \(h^{1,1}(X)=1\). In particular, the second vanishing is exactly the Picard-rank-one condition in (1), rather than an additional restriction on the Chern ratios.

In the notation

$$
d=H^3,\qquad m=\frac{c_2(X)H}{d},\qquad
n=\frac{e(X)}{2d},
$$

formula (1) becomes

$$
h^2(D,A-h)=4v-nd
=\left(\frac{m+2}{3}-n\right)d.
\tag{6}
$$

This agrees with surface Riemann–Roch and is positive in all five retained cases \((m,n)=(1,-1),(1,-2),(2,-1),(2,-2),(2,-3)\).

## Cusp divisor

Now take a sufficiently general linear projection. The required transversality for its successive ramification strata is the algebraic generic-projection theorem; see [Alzati–Ballico–Ottaviani, Theorem 1.1](https://people.dimai.unifi.it/ottaviani/pubblic/singmather.pdf), which states the smooth-projective version of Mather's theorem. The following calculation also applies to any finite map with these ordinary strata.

The kernel of \(df|_D\) is \(B^{-1}\). Composing its inclusion into \(T_X|_D\) with the normal quotient \(T_X|_D\to\mathcal O_D(4h)\) gives a section of \(B+4h\). Its zero divisor is the cusp curve \(C\), so

$$
C=A+3h.
\tag{7}
$$

Along \(C\), the kernel direction is tangent to \(D\). Its normal component to \(C\subset D\) is a section of

$$
B+C=2A+2h
$$

restricted to \(C\). Its zeros are the next ramification stratum, the ordinary \(A_3\) points. Consequently,

$$
\deg Z=(2A+2h)(A+3h)
=(144-20m-4n)d.
\tag{8}
$$

Here we used the established intersections

$$
h^2=4d,\qquad Ah=(10-m)d,\qquad
A^2=(20-6m-2n)d.
$$

The coefficient in (8) is respectively \(128,132,108,112,116\) in the five branches. As an independent normalization of the singularity convention, [Rimányi, *Thom polynomials, symmetries and incidences of singularities*, Theorem 5.1](https://rimanyi.web.unc.edu/wp-content/uploads/sites/9870/2018/07/nagy.pdf) gives \(c_1^3+3c_1c_2+2c_3\) for \(A_3\), with the relative tangent Chern classes; substitution gives (8).

Because \(A\) is globally generated and \(h\) is very ample, both \(A+3h\) and \(2A+2h\) are very ample. Thus these divisor and zero-cycle effectivity requirements do not become restrictive when \(d\) grows.

## Conductor divisor

For the conductor calculation, use ordinary generic branch behaviour: the reduced branch surface \(\Sigma\subset\mathbf P^3\) has normalization \(\nu=f|_D:D\to\Sigma\), and its codimension-one singularities are transverse double branches and cuspidal edges. These are the usual generic-projection strata; the underlying multi-jet theorem is [Mather, *Generic projections*](https://annals.math.princeton.edu/1973/98-2/p03). The calculation below applies whenever these stated conditions hold. The branch degree is

$$
\deg\Sigma=D\,H^2=4d.
$$

Since \(\Sigma\) is a hypersurface, \(\omega_\Sigma=\mathcal O_\Sigma(4d-4)\). Finite duality identifies the conductor ideal on \(D\) with \(\omega_D\otimes\nu^*\omega_\Sigma^{-1}\). Indeed, \(\mathcal Hom_{\mathcal O_\Sigma}(\nu_*\mathcal O_D,\mathcal O_\Sigma)\) is the conductor, and the relative dualizing sheaf has this description; see [Stacks Project, Tag 0FKW](https://stacks.math.columbia.edu/tag/0FKW). Since \(K_D=4h\), the conductor divisor is

$$
\Gamma_{\mathrm{cond}}=(4d-8)h.
\tag{9}
$$

Along a transverse double branch its coefficient on each normalization branch is one. Along a cuspidal edge it is two, as follows from the normalization \(\mathbf C[t^2,t^3]\subset\mathbf C[t]\), whose conductor is \((t^2)\). Therefore, if \(T\) denotes the residual double-curve divisor on \(D\),

$$
\Gamma_{\mathrm{cond}}=T+2C,
$$

and (5), (7), and (9) give the actual line-bundle identity

$$
\boxed{
T=(4d-14)h-2A=(4d-22)h+2L.
}
\tag{10}
$$

For \(d\ge6\), the last expression is very ample because \(L\) is globally generated. Thus effectivity, global generation, or ampleness of the conductor's residual divisor gives no upper bound in the range \(d>40\) under consideration.

## Scope of the limitation

The cohomology condition is already forced by the existing Hodge hypothesis, and the natural cusp, higher-ramification, and conductor classes all retain positive line-bundle descriptions as the degree grows. These facts dispose of those specific proposed obstructions.

They do not construct the five branches, or show that arbitrary sections of these line bundles come from projections. A further obstruction would have to use additional geometry, such as the global identification of the two branches along the double curve, rather than only the vanishings (1) or positivity of (7)–(10).
