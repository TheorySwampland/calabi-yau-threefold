# Critical restriction at a degree-four del Pezzo surface

Date: 2026-10-14. Status: new deduction, pending independent review. The calculation isolates a nonvanishing obstruction; it does not resolve it.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(D\neq0\) be a nef rational Cartier divisor satisfying

\[
D^3=0,\qquad c_2(X)D=0.
\]

Suppose that \(F\subset X\) is a normal del Pezzo prime with at most Du Val singularities, \(K_F^2=4\), and one-dimensional ambient restriction image in \(N^1(F)\). Assume that \(D|_F\not\equiv0\). Then there is a rational number \(a>0\) such that

\[
D|_F\equiv-aK_F.
\]

Put \(L=D+aF\). For every positive integer \(m\) clearing the Cartier denominators of \(D,L\) and with \(r=ma\in\mathbf Z\), restriction gives a square linear map

\[
\operatorname{ev}_{m,r}:H^0(X,\mathcal O_X(mL))
\longrightarrow H^0(rF,\mathcal O_{rF}(mL))
\tag{1}
\]

between vector spaces of dimension

\[
N_r=\frac{2r^3+r}{3}.
\tag{2}
\]

Its kernel and cokernel are respectively

\[
\ker\operatorname{ev}_{m,r}=H^0(X,\mathcal O_X(mD)),
\qquad
\operatorname{coker}\operatorname{ev}_{m,r}=H^1(X,\mathcal O_X(mD)).
\tag{3}
\]

Moreover \(H^i(X,\mathcal O_X(mD))=0\) for \(i\geq2\). Thus nonvanishing is equivalent to singularity of one of the square maps (1); the dimension count supplies no surplus of sections.

This is the remaining positive-restriction case among the degree \(4,8,9\) surfaces produced by [normal star reduction](normal-star-reduction.md). Indeed the same nef correction below would have negative Chern pairing in degree eight or nine, contrary to Chern nonnegativity on nef divisors. The calculation needs no assertion about the full exceptional locus of the morphism associated with \(L\).

## Nef correction

Adjunction gives \(F|_F=K_F\). The one-dimensional restriction image contains an ample class and \(-K_F\), so the nonzero nef restriction of \(D\) is a positive rational multiple of \(-K_F\).

For a curve contained in \(F\), \(L\) has degree zero. For a curve not contained in \(F\), effectivity of the Cartier divisor \(F\) gives \(FC\geq0\), so \(LC\geq DC\geq0\). Consequently \(L\) is nef. The intersection identities are

\[
D^2F=4a^2,\qquad DF^2=-4a,\qquad F^3=4,
\]

and therefore

\[
L^3=4a^3>0.
\tag{4}
\]

In particular \(L\) is big, and \(D\) has numerical dimension two.

The Chern identity remains valid when \(F\) is singular. It follows from threefold Riemann–Roch and

\[
0\longrightarrow\mathcal O_X(-F)
\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_F
\longrightarrow0.
\]

Since a normal Du Val del Pezzo surface is rational with rational singularities, \(\chi(\mathcal O_F)=1\). Thus

\[
1=\frac{F^3}{6}+\frac{c_2(X)F}{12},
\qquad
c_2(X)F=4,
\qquad
c_2(X)L=4a.
\tag{5}
\]

In degree \(d\), the middle expression is \(12-2d\); for \(d=8,9\), nefness of \(D+aF\) and \(c_2(X)D=0\) would therefore give the forbidden inequality \(c_2(X)(D+aF)<0\). This is the same correction principle used in the [type-II Chern budget](type-ii-chern-budget.md#positive-cost).

## Ambient section count

The divisor \(mL\) is Cartier, nef and big. Kawamata–Viehweg vanishing gives

\[
H^i(X,\mathcal O_X(mL))=0\quad(i>0).
\]

Here one may use [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 3.1](https://www.math.kyoto-u.ac.jp/~fujino/fundamental-rims-final.pdf), with zero boundary and \(K_X\sim0\).

Threefold Riemann–Roch and (4)–(5) give the exact count

\[
\begin{aligned}
h^0(X,\mathcal O_X(mL))
&=\chi(X,\mathcal O_X(mL))\\
&=\frac{m^3L^3}{6}+\frac{m\,c_2(X)L}{12}\\
&=\frac{2r^3+r}{3}.
\end{aligned}
\tag{6}
\]

## Thickened surface count

The numerically trivial line bundle \(\mathcal O_F(mL)\) is trivial. To see this without ignoring possible torsion, let \(\pi:\widetilde F\to F\) be the minimal resolution. The surface \(\widetilde F\) is smooth rational, so every numerically trivial line bundle on it is trivial. Pullback of \(\mathcal O_F(mL)\) is therefore trivial; \(\pi_*\mathcal O_{\widetilde F}=\mathcal O_F\) and the projection formula give triviality on \(F\).

Because \(F\) is Cartier, the ideal-adic filtration on \(\mathcal O_{rF}(mL)\) has successive quotients

\[
\mathcal O_F(mL-jF)\simeq\mathcal O_F(-jK_F),
\qquad 0\leq j\leq r-1.
\tag{7}
\]

For every \(j\geq0\),

\[
H^i(F,\mathcal O_F(-jK_F))=0\quad(i>0),
\qquad
h^0(F,\mathcal O_F(-jK_F))=1+2j(j+1).
\tag{8}
\]

For completeness, \(\pi\) is crepant and \(-K_{\widetilde F}\) is nef and big. Apply the same smooth Kawamata–Viehweg theorem to

\[
-jK_{\widetilde F}=K_{\widetilde F}-(j+1)K_{\widetilde F}.
\]

Rational singularities and the projection formula identify this cohomology with that on \(F\). Surface Riemann–Roch on \(\widetilde F\), with \(\chi(\mathcal O_{\widetilde F})=1\) and \(K_{\widetilde F}^2=4\), gives the formula in (8).

Induction along the filtration (7) gives vanishing of higher cohomology on the thickening and the exact sum

\[
\begin{aligned}
h^0(rF,\mathcal O_{rF}(mL))
&=\sum_{j=0}^{r-1}\bigl(1+2j(j+1)\bigr)\\
&=\frac{2r^3+r}{3}.
\end{aligned}
\tag{9}
\]

This calculation does not identify the formal neighbourhood of \(F\) with its normal bundle or with an anticanonical cone. The filtration suffices even when its extensions do not split.

## Exact obstruction

Since \(mD=mL-rF\), the divisor exact sequence is

\[
0\longrightarrow\mathcal O_X(mD)
\longrightarrow\mathcal O_X(mL)
\longrightarrow\mathcal O_{rF}(mL)
\longrightarrow0.
\tag{10}
\]

The vanishing statements above turn its cohomology sequence into

\[
0\longrightarrow H^0(X,mD)
\longrightarrow\mathbf C^{N_r}
\xrightarrow{\operatorname{ev}_{m,r}}\mathbf C^{N_r}
\longrightarrow H^1(X,mD)
\longrightarrow0,
\tag{11}
\]

with \(H^i(X,mD)=0\) for \(i\geq2\). The notation \(H^i(X,mD)\) abbreviates \(H^i(X,\mathcal O_X(mD))\).

The equality of the dimensions in (11) is compatible with, and ultimately reflects, \(\chi(X,mD)=0\). It does not show that the restriction map is singular. Nor does it show that it is invertible in any actual example. Either assertion needs further global information about the map.

If \(\operatorname{ev}_{m,r}\) is singular for some such \(m\), then \(mD\) is effective. The effective-nef threefold log-abundance argument already used in [Chern-null paired elimination](chern-null-paired-elimination.md#the-inherited-restriction) then makes \(D\) semiample, producing a fibration with two-dimensional image. Conversely, semiampleness supplies nonzero sections after taking suitable divisible multiples, so some maps (1) are singular. Proving singularity of at least one map is therefore the precise remaining step in this case.

The morphism from a sufficiently divisible multiple of \(L\) contracts \(F\), but can also contract further curves on which \(D\) has degree zero. No claim that its exceptional locus is exactly \(F\), that its target is smooth away from one point, or that (1) is an ordinary point-jet evaluation is made.
