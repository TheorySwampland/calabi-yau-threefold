# Anticanonical filtration and bounded volume

Date: 2026-10-16. Status: a complete fixed-threefold volume bound when the negative of the anticanonical normal class is not pseudoeffective. Combined with the fixed-fiber transfer, it forces the remaining gluing escape into an effective root configuration; the separate Mori argument excludes that configuration.

## Result

Let \(X\) be a smooth connected projective complex threefold and let \(S\in |-K_X|\) be a smooth K3 surface. Put \(n=S|_S\in\operatorname{Pic}(S)\). Fix integers \(g>0\) and \(B\).

**Proposition.** If \(-n\) is not pseudoeffective on \(S\), then the cubic volumes \(L^3\) are bounded as \(L\) ranges over ample Cartier divisors on \(X\) such that

\[
H=L|_S,\qquad H^2=g,\qquad H\cdot n=B.
\]

The same conclusion holds for ample rational divisor classes \(T\) with a common Cartier denominator and with \(T|_S\) integral, of fixed square and fixed intersection with \(n\).

Consequently, the fixed-threefold gluing escape with ample rational lifts \(T_H\), a common denominator, fixed \(H^2\) and \(Hn\), and \(T_H^3\longrightarrow\infty\) forces

\[
-n\in\overline{\operatorname{Eff}}(S).
\]

This conclusion does not require a nef limit, irrationality, a sign for \(c_2(X)\), or a Picard-rank assumption on \(S\).

## Finite orbit

The input is finiteness of ample polarizations of fixed degree on a fixed complex K3 surface up to automorphism. One primary source is Daniel Huybrechts, *Finiteness of polarized K3 surfaces and hyperkähler manifolds*, Annales Henri Lebesgue **1** (2018), 227–246, Theorem 0.1; the introduction explains its earlier deduction from Sterk's theorem. See the [article and full text](https://ahl.centre-mersenne.org/item/AHL_2018__1__227_0/) and [PDF](https://ahl.centre-mersenne.org/item/10.5802/ahl.6.pdf).

There are finitely many orbits of the set

\[
\mathcal H=\{H\in\operatorname{Pic}(S):H\text{ ample},\ H^2=g,\ Hn=B\}
\]

under the subgroup

\[
G_n=\{\varphi\in\operatorname{Aut}(S):\varphi^*n=n\}.
\]

To see this, first move \(H\) by an automorphism to one of finitely many fixed ample representatives \(A_j\) with \(A_j^2=g\). The corresponding image \(n'\) of \(n\) satisfies

\[
A_jn'=B,\qquad (n')^2=n^2.
\]

For fixed \(A_j\), these conditions admit only finitely many lattice classes \(n'\): the component

\[
n'-\frac{B}{g}A_j\in A_j^\perp
\]

has fixed norm \(n^2-B^2/g\), and \(A_j^\perp\) is negative definite. Thus there are only finitely many possible target pairs \((A_j,n')\). If two classes \(H,H'\) are carried to the same target pair by automorphisms \(\alpha,\beta\), then \(\beta^{-1}\alpha\), viewed as an action on the Picard lattice, fixes \(n\) and carries \(H\) to \(H'\). This gives the asserted \(G_n\)-finiteness. Choose representatives \(H_1,\ldots,H_r\) in \(\mathcal H\).

Because \(\operatorname{Pic}^0(S)=0\), equality of the divisor classes used here determines their line bundles, so these automorphisms preserve all the section dimensions below.

## Filtration

Fix a positive integer \(m\). The assumption that \(-n\) is not pseudoeffective implies that there is an integer \(k_m\) such that

\[
mH_j-kn\notin\overline{\operatorname{Eff}}(S)
\quad\text{for every }j\text{ and every }k\ge k_m.
\]

Indeed, if arbitrarily large \(k\) occurred for one representative, dividing the pseudoeffective classes \(mH_j-kn\) by \(k\) and using closedness would make \(-n\) pseudoeffective. The same \(k_m\) works for every \(H\in\mathcal H\), because \(G_n\) preserves the pseudoeffective cone.

For an ample Cartier \(L\) with restriction \(H\in\mathcal H\), use the exact sequences

\[
0\longrightarrow\mathcal O_X(mL-(k+1)S)
\longrightarrow\mathcal O_X(mL-kS)
\longrightarrow\mathcal O_S(mH-kn)
\longrightarrow0.
\]

For \(k\ge k_m\), the last term has no sections, so the spaces of sections of the first two terms have equal dimension. For each individual \(L\), the spaces on \(X\) eventually vanish as \(k\to\infty\): if \(A\) is a fixed ample divisor on \(X\), then

\[
(mL-kS)A^2<0
\]

for large \(k\), whereas an effective nonzero divisor has positive intersection with \(A^2\). Thus iteration gives

\[
h^0(X,mL)
\le\sum_{k=0}^{k_m-1}h^0(S,mH-kn)
\le M_m,
\]

where

\[
M_m=\max_{1\le j\le r}
\sum_{k=0}^{k_m-1}h^0(S,mH_j-kn)<\infty.
\]

The constants depend on the fixed surface, normal class, degree, mixed intersection, and \(m\), but not on \(L\).

## Riemann–Roch

For every positive integer \(m\), the sequence

\[
0\longrightarrow\mathcal O_X(K_X+mL)
\longrightarrow\mathcal O_X(mL)
\longrightarrow\mathcal O_S(mH)
\longrightarrow0
\]

and Kodaira vanishing on \(X\) and \(S\) give

\[
H^i(X,\mathcal O_X(mL))=0\qquad(i>0).
\]

Therefore threefold Riemann–Roch reads

\[
h^0(X,mL)
=\frac{m^3L^3}{6}
+\frac{m^2L^2S}{4}
+\frac{mL\cdot(S^2+c_2(X))}{12}
+\chi(\mathcal O_X).
\]

Also \(\chi(\mathcal O_X)=1\): taking Euler characteristics of \(0\to K_X\to\mathcal O_X\to\mathcal O_S\to0\), then applying Serre duality, gives \(2=\chi(\mathcal O_S)=2\chi(\mathcal O_X)\).

Subtracting twice the formula for \(m=1\) from the formula for \(m=2\) cancels the linear Chern term exactly:

\[
L^3=h^0(X,2L)-2h^0(X,L)-\frac{g}{2}+1
\le M_2-\frac{g}{2}+1.
\]

This proves the proposition. For rational \(T\) with a common Cartier denominator \(N\), apply the proposition to \(L=NT\); then \(L|_S=NH\), \(g\) is replaced by \(N^2g\), \(B\) by \(NB\), and \(T^3=N^{-3}L^3\).

## Remaining case

For the gluing escape, the nef irrational isotropic restriction \(f=D_0|_S\) satisfies \(fn=0\). The proposition forces \(-n\) to be pseudoeffective. Its surface Zariski decomposition then has zero positive part and has negative part supported on \(f\)-orthogonal \((-2)\)-curves.

Here is the reason this statement remains valid when the fixed fiber has extra Picard classes. Write the rational Zariski decomposition \(-n=P+N\). Since \(f\) is nef, \(fP,fN\ge0\) and their sum is zero. The nef classes \(P\) and \(f\) are orthogonal. Hodge index implies either \(P=0\) or \(P\in\mathbb R_{>0}f\). The latter is impossible because \(P\) is rational while the ray of \(f\) is irrational. Thus \(-n=N\), and every component of \(N\) is a negative-square irreducible curve on the K3 surface, hence a \((-2)\)-curve, orthogonal to \(f\). Their intersection matrix is negative definite.

If the full Picard lattice has rank three and its rational \(f\)-orthogonal subspace is exactly \(\mathbb Qn\), this specializes to \(-n\) being a positive rational multiple of a single effective \((-2)\)-curve. This specialization must not be used merely from the rank of the marked ambient divisor space: the selected fixed fiber may have additional Picard classes.

The argument does not exclude the remaining negative-definite root configuration. In that case, the filtration terms \(mH-kn\) can remain effective for arbitrarily large \(k\), because they add the effective divisor \(-kn\). Controlling that case requires another geometric input.

## Scope

This note supplies a reduction for the fixed-threefold escape hypothesis. Applying it to an original varying family uses the [countable-family transfer](k3-fixed-fiber-nef-limit.md) to place all denominator-cleared ample lifts on one fixed smooth threefold and K3 divisor. No semiampleness assertion is made for the irrational nef class, and no automorphism of \(S\) is assumed to extend to \(X\).
