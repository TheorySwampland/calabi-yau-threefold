# Local charge and deformation deficit for a simple flop

Date: 2026-10-26. Status: a sharp local Chern–cubic comparison derived from the new classification of smooth simple flops, and a global deformation deficit forced by large pagoda width. The deductions await independent mathematical review. They do not bound curve degree, establish local finiteness of small walls, or settle deformation finiteness.

## Result

Let \(f:X\to Y\) be a projective flopping contraction from a smooth threefold, with reduced exceptional locus one smooth rational curve \(C\). Let \(\ell\) be its scheme-theoretic length and \(n_d\) its local genus-zero GV multiplicities in the actual classes \(d[C]\). Define

\[
N=\sum_{d=1}^{\ell}n_d,\qquad
S=\sum_{d=1}^{\ell}d\,n_d,\qquad
A=\sum_{d=1}^{\ell}d^2n_d,\qquad
T=\sum_{d=1}^{\ell}d^3n_d.
\tag{LC1}
\]

Then

\[
\boxed{S\le T\le\frac{410}{29}S.}
\tag{LC2}
\]

The upper constant is attained precisely at length six. At lengths at most three one has the stronger strict inequality \(T<4S\).

For a smooth projective Calabi–Yau source and its flop \(X^+\), write \(D^+\) for the strict transform of a real divisor class \(D\). Then

\[
\boxed{
\bigl|(D^+)^3-D^3\bigr|
\le\frac{205}{29}(D C)^2
\bigl|c_2(X^+)D^+-c_2(X)D\bigr|.
}
\tag{LC3}
\]

For the separate global deformation statement, let a smooth strict projective Calabi–Yau threefold contain finitely many pairwise disjoint pagoda neighborhoods \(V_i\), with widths \(w_i\). Put

\[
\lambda:H^1(X,T_X)\longrightarrow
\bigoplus_{i=1}^{s}H^1(V_i,T_{V_i}),\qquad
e_\lambda=\dim_{\mathbb C}\operatorname{coker}\lambda.
\tag{LC4}
\]

These may be neighborhoods of the fibers of one small contraction, or disjoint neighborhoods belonging to different contractions. One has

\[
\boxed{
e_\lambda\ge
\max\left\{0,\ \sum_{i=1}^{s}(w_i-1)-h^{2,1}(X)\right\}.
}
\tag{LC5}
\]

Thus unbounded excess width on a fixed source forces an unbounded failure of independent global realization of local deformations. If \(\lambda\) is surjective, then

\[
\sum_i(w_i-1)\le h^{2,1}(X).
\tag{LC6}
\]

In the Euler-zero residual, \(h^{2,1}(X)=h^{1,1}(X)=\rho(X)\).

## Local spectrum

The input is [Brown–Wemyss, *The classification of smooth 3-fold flops*, Corollary 9.11, arXiv:2610.31073v1](https://arxiv.org/html/2610.31073v1#S9.SS3). The following is the numerical portion needed here; the classification parameters in the length-two rows satisfy \(2n-1\ge m\ge2\), and the last two length-two cases have identical spectra.

| Length and case | \((n_1,\ldots,n_\ell)\) | \(S\) | \(T\) |
| --- | --- | --- | --- |
| \(1\), width \(w\ge1\) | \((w)\) | \(w\) | \(w\) |
| \(2\), \(\varepsilon=1,\ n\ge m\) | \((2m,n-1)\) | \(2m+2n-2\) | \(2m+8n-8\) |
| \(2\), \(\varepsilon=0\), or \(\varepsilon=1,\ n<m\) | \((2n+1,n-1)\) | \(4n-1\) | \(10n-7\) |
| \(3\), \(n=4\) | \((6,3,1)\) | \(15\) | \(57\) |
| \(3\), \(n>4\) | \((7,n-1,1)\) | \(2n+8\) | \(8n+26\) |
| \(4\) | \((6,5,2,1)\) | \(26\) | \(164\) |
| \(5\) | \((8,6,4,2,1)\) | \(45\) | \(417\) |
| \(6\) | \((6,6,4,3,2,1)\) | \(58\) | \(820\) |

In particular, the exact ratios in the last three rows are

\[
\frac{T}{S}=\frac{82}{13},\quad
\frac{139}{15},\quad
\frac{410}{29}.
\tag{LC7}
\]

**Proof of (LC2).** The lower bound follows termwise from \(d^3\ge d\). For length one the ratio is one. For length two, \(4S-T=3n_1>0\). At length three, the table gives \(4S-T=3\) in the first case and \(4S-T=6\) in the second. The remaining ratios are (LC7), whose maximum is \(410/29\). This also proves the equality assertion. \(\square\)

[Toda, Theorem 1.1 and §2.4](https://arxiv.org/pdf/1411.1505) identify \(A\) with the contraction-algebra dimension and \(N\) with the number of ordinary curves in a generic local splitting. At lengths four, five and six,

\[
(N,A)=(14,60),\quad(21,125),\quad(22,200).
\tag{LC8}
\]

Consequently, unbounded multiplicity for a single smooth exceptional curve can occur only in lengths one, two or three. This is a local statement: neither the number of distinct contracted fibers nor their classes in a global lattice is bounded. Moreover, the higher-length germs still have analytic moduli, as [Brown–Wemyss, §10](https://arxiv.org/html/2610.31073v1#S10) shows; fixed numerical spectra do not mean a finite list of analytic germs.

## Chern and cubic correction

Put \(q=D C\). The standard transformation laws, in the source orientation used in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §2](https://arxiv.org/pdf/alg-geom/9707008), are

\[
(D^+)^3-D^3=-Tq^3,\qquad
c_2(X^+)D^+-c_2(X)D=2Sq.
\tag{LC9}
\]

When \(q\ne0\), their absolute-value ratio is \(Tq^2/(2S)\). Equation (LC2) proves (LC3); when \(q=0\), both differences vanish. For \(q\ne0\), equality in (LC3) occurs exactly at length six.

The normalization is essential. If \(\eta\) is the primitive positive global lattice generator and

\[
[C]=a\eta,\qquad a\in\mathbb Z_{>0},
\tag{LC10}
\]

then the coefficients measured against \(D\eta\) are

\[
S_\eta=aS,\qquad T_\eta=a^3T,
\qquad
\boxed{T_\eta\le\frac{410}{29}a^2S_\eta.}
\tag{LC11}
\]

Thus the new constant improves the bound obtained from \(\ell\le6\), but it does not remove the global divisibility factor or the polarization degree.

For a contraction whose fibers are disjoint single smooth curves \(C_i=a_i\eta\), the local corrections add. The same calculation gives

\[
\sum_i a_i^3T_i
\le\frac{410}{29}\left(\max_i a_i\right)^2
\sum_i a_iS_i.
\tag{LC12}
\]

No version of this argument identifies an arbitrary primitive contraction with a single smooth exceptional curve. A connected reducible fiber is outside the simple-flop classification used here.

## Global deformation deficit

For a pagoda of width \(w\), the local target has equation

\[
x^2+y^2+z^2+t^{2w}=0.
\tag{LC13}
\]

Its small resolution \(V\) satisfies

\[
\boxed{h^1(V,T_V)=w-1.}
\tag{LC14}
\]

This is [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, Example 5.17](https://arxiv.org/pdf/2203.11738#page=28); the equality follows from the stated dimension of \(H^0(R^1f_*T_V)\) because the target neighborhood is Stein. Width one is the ordinary node and has zero local source-deformation dimension.

For pairwise disjoint neighborhoods, (LC14) gives

\[
\dim\bigoplus_i H^1(V_i,T_{V_i})=\sum_i(w_i-1).
\]

Since \(K_X\simeq\mathcal O_X\), contraction with a holomorphic volume form identifies \(T_X\simeq\Omega_X^2\), so \(h^1(T_X)=h^{2,1}(X)\). Therefore

\[
e_\lambda
=\sum_i(w_i-1)-\operatorname{rank}\lambda
\ge\sum_i(w_i-1)-h^{2,1}(X),
\]

which proves (LC5) and (LC6).

There is also a qualitative version beyond pagodas. For every connected nonnodal small exceptional fiber, [Friedman–Laza, Theorem 5.10](https://arxiv.org/pdf/2203.11738#page=26) gives \(h^1(V,T_V)\ge1\). Consequently a surjective simultaneous localization map permits at most \(h^{2,1}(X)\) such fibers. Ordinary nodes cost zero in this estimate.

Surjectivity is an additional geometric hypothesis. The [small-contraction deformation note](general-small-contraction-deformation.md) supplies both its positive consequence for global nodal splitting and an actual projective example where all local source-deformation directions are absent from the global image. A large cokernel therefore measures missing local directions; it does not prove that every local splitting arc is absent, and a small cokernel does not prove surjectivity.

## Remaining boundary

Equations (LC2) and (LC5) constrain two different quantities: the local moment ratio and the capacity of global deformations to realize local ones. Neither controls the degree \(H C\) on a fixed polarized threefold. The [fixed-source single-Atiyah-flop example](general-high-degree-flop.md#arbitrarily-high-degree-projective-single-flops) already has unbounded degree with \(S=T=1\), and every corresponding local source-deformation space is zero.

Thus small-wall accumulation may still be carried by curves of bounded local complexity and increasing degree. In a width-escape scenario, (LC5) instead forces an increasing localization deficit. Removing either possibility in the prime-free proportional-square residual requires further global geometry.
