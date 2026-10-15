# The finite unrestricted cubic source

Date: 2026-10-16. Status: exact raw cubic coefficient maps, adjoint subtraction, and reduction to one cubic monomial on a normalized actual tangent section. This note computes the relative cubic source. The separate [third-order departure certificate](flag-coupled-union-cubic-departure.md) constructs a compatible Artin deformation on which that source survives.

## Result

Use the [cubic source convention](flag-coupled-union-cubic-source.md), with

\[
\mathcal F(a)=da+B(a,a)+C(a,a,a)+\cdots,
\qquad
U_3(a)=PC(a,a,a)-\lambda_aB(a,a).
\tag{1}
\]

The coefficient projections \(P_A,P_B,P_C\) are \(\tfrac12[u^2z_1]\), \(-[A^2z_1]\), and \(\tfrac12[uaz_1]\) on the detecting pair \((xz_1,xz_{18})\). Their negatives give the corresponding departure coordinates.

The [zero-head source calculation](flag-coupled-union-zero-head-source.md) gives an ambient-normalized tangent section in which every zero-head tangent \(a_0\) satisfies \(D_{a_0}(b)=0\) for all \(J\)-preserving companion cochains \(b\). Consequently the unrestricted source is a sum over the seven known detecting representatives \(h_j\):

\[
U_3(a)=\sum_{j=1}^7 t_j
\bigl(P\mathcal N_2(a,a)G(h_j)-\lambda_{h_j}B(a,a)\bigr),
\qquad
G(h)=z_1h_{xz_{18}}-z_{18}h_{xz_1}.
\tag{2}
\]

An exact finite coefficient calculation, followed by the accepted tangent normalization and the targeted projection of the remaining 70 coefficients, gives the representative

\[
\boxed{(U_A,U_B,U_C)=(0,k_A\eta\zeta_A,0).}
\tag{3}
\]

Here \(k_A\) is the parameter of the previously defined \(\kappa_A\) direction, of character \((17,0,-16,-1,0)\). The parameters \(\eta,\zeta_A\) correspond to the following actual global tangent representatives:

\[
\begin{aligned}
\eta:\quad &ac\longmapsto2uz_1,\qquad
z_0z_j\longmapsto z_{\lfloor j/2\rfloor}z_{\lceil j/2\rceil}
\quad(2\le j\le18),\\
\zeta_A:\quad &z_i z_{18}\longmapsto Az_{i+1}
\quad(1\le i\le16).
\end{aligned}
\tag{4}
\]

Their characters are \((-18,0,17,1,0)\) and \((1,0,-1,-1,1)\). The sum of the three characters is \(w_B=(0,0,0,-1,1)\), as required. All omitted tangent values in (4) vanish.

Equation (3) is a polynomial representative before ambient base-ideal reduction. In particular, a nonzero displayed monomial is not by itself an actual union departure. The invariant class lies in \(Q_0\otimes\operatorname{Sym}^3(T^\vee)/(T^\vee I_2)\), and an ambient third-order extension must satisfy its own cubic compatibility conditions. Those are separate from the coefficient calculation recorded here and are checked for an explicit mixed candidate in the linked departure certificate.

## Two-insertion formula

For a central polynomial \(f\), record its deterministic reduction in the form

\[
f=\operatorname{NF}_0(f)+\sum_{g,\ell}c_{g,\ell}\,\ell F_g.
\tag{5}
\]

Every multiplier \(\ell\) used below is a single variable, since the source polynomials have ordinary degree three. Write \(a_{g,m}\) for an arbitrary coefficient of the standard quadratic monomial \(m\) in the first-order tail at \(g\). Require only that \(m\in J\) when \(g\) contains a discarded variable; core heads may receive arbitrary standard tails. No tangent equation is imposed at this raw stage.

For each instruction \((g,\ell,c_{g,\ell})\), replace its head by a first tail \(m\), trace the central reduction of \(\ell m\), and make one further tail insertion. If the second trace has instruction \((h,v,d_{h,v})\), its contribution to a target monomial \(M\) is

\[
c_{g,\ell}d_{h,v}
[M]\operatorname{NF}_0(vn)\;
a_{g,m}a_{h,n}.
\tag{6}
\]

The prescribed normalization of \(P\) multiplies (6). Ordered insertion paths are summed and then collected into commutative coefficient monomials. This accounts for mixed multiplicities without a separate polarization convention.

The final central factor is strongly restricted. Residual-degree matching first requires \(\deg(vn)=\deg(M)\); exact central reduction leaves only the fourteen channels below. Each retained coefficient is one.

| Target monomial | Multiplier \(v\) and terminal tail \(n\) |
| --- | --- |
| \(u^2z_1\) | \((u,uz_1),(a,cz_1),(c,az_1),(z_0,uz_2),(z_1,u^2),(z_2,uz_0),(z_3,z_0^2)\) |
| \(A^2z_1\) | \((A,Az_1),(z_1,A^2)\) |
| \(uaz_1\) | \((u,az_1),(a,uz_1),(z_0,az_2),(z_1,ua),(z_2,az_0)\) |

This backward filter permits a finite raw calculation without enumerating global tangent spaces. The seven accepted central source traces require 1,696 intermediate central cubic traces. The resulting direct maps have the following numbers of nonzero commutative quadratic coefficient monomials:

| Detecting seed | Target \(A\) | Target \(B\) | Target \(C\) |
| --- | ---: | ---: | ---: |
| \(\chi_B\) | 107 | 18 | 71 |
| \(\chi_C\) | 104 | 18 | 71 |
| \(\chi_E\) | 104 | 18 | 71 |
| Coupled \(B\) | 32 | 0 | 20 |
| Coupled \(C\) | 30 | 0 | 20 |
| \(\kappa_y\) | 437 | 35 | 363 |
| \(\kappa_A\) | 630 | 207 | 512 |

The total is 2,868. These are maps on arbitrary preserving cochains, so their large raw support is not evidence for many actual deformation directions.

## Adjoint contribution

For a witness pair \((f,g)\), let its unreduced central S-polynomial be \(S_0\), and let its first-order tail part be

\[
S_1(a)=-\ell_f a_f+\ell_g a_g.
\]

The quadratic remainder is

\[
B_{(f,g)}(a,a)=\mathcal N_2(a,a)S_0+\mathcal N_1(a)S_1(a).
\tag{7}
\]

Both terms are included. Computationally, add the two direct instructions \((f,\ell_f,-1)\) and \((g,\ell_g,1)\) to the central trace of \(S_0\), then apply the same two-insertion formula (6). The five accepted adjoints use seven distinct pair-output rows, each with only two to five combined first-insertion instructions.

Subtraction of these adjoints does not simplify the arbitrary-cochain maps by itself. For example, the three \(\kappa_A\) maps grow to 863, 404, and 975 monomials. Their simplification requires the actual first-order compatibility and gauge normalization; omitting (7) because its raw support grows would give the wrong cubic source.

## Actual tangent normalization

The first normalization uses the seven accepted detecting-head representatives and the complete negative-\(E\) quotient basis \(r_i,s_i,t_i\), \(0\le i\le18\). Coefficients of negative-\(E\) cochains are replaced by these explicit actual representatives; no negative-character system is recomputed. Every other non-head coefficient initially remains an arbitrary full coefficient of \(a\).

The second step explicitly decomposes those full coefficients as

\[
a_{g,m}=\sum_{j=1}^7t_j(h_j)_{g,m}+(a_0)_{g,m}.
\tag{8}
\]

This includes the non-head scroll corrections of \(\kappa_A\) and the \(bz_{18},vz_{18}\) corrections of the two coupled vectors. They cannot be omitted when a zero-head quotient basis is substituted.

The retained zero-head normalization gives complete quotient bases in 113 relevant zero-\(E\) characters: thirty vectors in fifteen characters, and zero normalized quotient elsewhere. Their source functionals vanish. A separate already accepted positive-\(E\) character has zero Hom. Applying these records kills every \(\chi\) and coupled-seed contribution. The remaining expression contains only \(\kappa_y,\kappa_A\) and zero-\(E\) factors.

The intermediate term counts are:

| Stage | \(A\) | \(B\) | \(C\) |
| --- | ---: | ---: | ---: |
| Detecting-head and negative-\(E\) substitution, after summing seeds | 1309 | 419 | 1589 |
| Complete zero-head cache substitution using (8) | 781 | 212 | 974 |
| Accepted zero-tangent exclusions | 4 | 51 | 2 |
| Remaining actual feature projection | 0 | 1 | 0 |

The third row uses 63 previously accepted zero-dimensional global tangent characters and the fact that the two \(\kappa\) classes are exhausted by their two-dimensional detecting image. Thus their zero-head quotient is zero, while their already included head contributions remain. No old tangent system is rerun.

At that point there are seventy remaining coefficient features in exactly 48 zero-\(E\) characters. The separate targeted feature calculation projects precisely this list. Its 48 full character systems contain 3,743 possible coefficients in total; only two feature-image classes survive modulo the compatible ambient gauge. Their complete representatives are retained in \(\texttt{coupled-union-cubic-feature-image.json}\). Substituting the resulting seventy linear expressions gives exactly (3).

For scale, the four raw \(A\)-terms already factor as

\[
\frac{k_A-2k_y}{4}
\left(
[qz_{17}\mapsto az_0]a_0\,[aA\mapsto cz_2]a_0
+[qz_{17}\mapsto az_2]a_0\,[aA\mapsto cz_0]a_0
\right),
\tag{9}
\]

and the two raw \(C\)-terms factor as

\[
\frac{k_A(k_A-2k_y)}4[Tz_{16}\mapsto z_1^2]a_0.
\tag{10}
\]

The actual feature projection kills both expressions. The surviving \(B\)-term comes from \([z_0z_2\mapsto z_1^2]\eta=1\) together with the \(A\)-valued long-scroll vector \(\zeta_A\).

## Scope and next compatibility condition

The finite reduction accounts for every direct insertion into the three detecting outputs and every accepted adjoint contribution. The source-free normalization of the zero-head tangent is essential for reducing the unrestricted formula to the seven seeds in (2). The feature projection uses actual full global compatibility, rather than projected virtual classes.

The polynomial (3) is the resulting normalized source representative. Its compatibility with ambient base equations is addressed in the [ambient comparison](flag-coupled-union-cubic-ambient-comparison.md) and the [actual third-order departure](flag-coupled-union-cubic-departure.md). The latter uses \(\kappa_A,\eta,\zeta_A+\zeta_y/2\) and supplies the full truncated compatibility check. These finite-order results do not establish an all-order smoothing.

## Certificate

The [durable driver](flag-coupled-union-cubic-direct-calculation.py) has four stages:

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-direct-calculation.py --stage direct
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-direct-calculation.py --stage adjoint
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-direct-calculation.py --stage normalize
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-direct-calculation.py --stage project
~~~

The default \(\texttt{--stage all}\) runs these in order. Inputs are the accepted source trace, five adjoint records, complete negative support, zero-head quotient records, and the separately computed 48-character feature image. The driver performs no Hom solve and executes no previous family certificate.

Each stage was executed in its constituent calculation. The resulting direct, adjoint-subtracted, normalized, cache-reduced, and pruned maps are retained as \(\texttt{temp/section-ring/coupled-union-cubic-*.json}\); the targeted feature substitution is retained in \(\texttt{coupled-union-cubic-feature-remainder.json}\). Feature identifiers distinguish detecting parameters, normalized quotient-basis parameters, and residual cochain coefficients. Each cochain identifier includes its exact residual character and its coefficient index in the corresponding full quadratic-slot system.

The promoted driver received a syntax check. Its unchanged numerical stages were not repeated merely for promotion. Ambient base-ideal reduction is intentionally outside this driver.
