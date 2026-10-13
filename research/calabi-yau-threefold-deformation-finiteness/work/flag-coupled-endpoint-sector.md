# An exact endpoint sector beyond the branchwise weight criterion

Date: 2026-10-14. Status: exact flat projective family over an irreducible four-dimensional parameter space, together with a larger simultaneous endpoint family. The four-parameter family is exhaustive after ambient first-order normalization for the stated equivariant problem with its prescribed four tangent vectors. Its tangent characters admit no compatible local weight barrier, but its whole \(b\ne0\) affine chart is constant. No smoothing is obtained.

## Actual compatible cone conflict

Continue from [the transverse support calculation](flag-coupled-transverse-support.md), with \(z_j=b_{j+3}\), \(W=A-x+y/2\), and central fiber the integrated \(t=1\) projective ring. Let

\[
r_0:\ yB\mapsto Wz_0,\qquad
t_0:\ BE\mapsto Cz_0,
\]
\[
s_{18}:\ aE\mapsto uz_{18},\quad uE\mapsto cz_{18},
\qquad
\chi:\ xz_1\mapsto Ez_0.
\]

A table entry adds to the tail of the indicated quadratic equation. Over the polynomial ring \(\mathbf Q[\rho,\theta,\sigma,\tau]\), make exactly these changes:

\[
\begin{aligned}
\Delta(yB)&=\rho(A-x+y/2)z_0,\\
\Delta(BE)&=\theta Cz_0,\\
\Delta(aE)&=\sigma uz_{18},\\
\Delta(uE)&=\sigma cz_{18},\\
\Delta(xz_1)&=\tau Ez_0-\sigma\tau cz_{17}.
\end{aligned}
\tag{1}
\]

Every omitted equation is unchanged. This is an exact flat projective family, with no relation among its four parameters.

Its tangent characters are

\[
\begin{aligned}
\operatorname{wt}(r_0)&=(2,-1,1,0,-2),&
\operatorname{wt}(t_0)&=(1,-1,1,0,-1),\\
\operatorname{wt}(s_{18})&=(1,-1,0,1,-1),&
\operatorname{wt}(\chi)&=(17,1,-16,-1,-1).
\end{aligned}
\]

Every cocharacter retaining local weights \((0,0,1,0,0)\) is, after projective normalization and positive rescaling, \(\lambda=(0,1,a,b,0)\). Pairing the four characters with \(\lambda\) would require

\[
a\ge1,\qquad b\ge1,\qquad16a+b\le1,
\]

which is impossible. Thus a genuine compatible family on an irreducible parameter base can already have the cone conflict. The product obstruction previously found for \(s_0\chi\) does not imply that every actual branch admits a single weight barrier: \(r_0\) and \(t_0\) give different compatible directions with the same required inequality \(a\ge1\).

This is a limitation of the weight criterion. It does not give a smoothing, as the chart calculation below shows.

## Endpoint obstruction map

The full negative-\(E\) tangent space at \(z_0\) is

\[
\langle r_0,s_0,t_0\rangle,\qquad
s_0:\ aE\mapsto uz_0,\quad uE\mapsto cz_0.
\]

The bilinear quadratic obstruction against \(\chi\) has rank one:

\[
\operatorname{Ob}(\chi,r_0)=0,\qquad
\operatorname{Ob}(\chi,t_0)=0,\qquad
\operatorname{Ob}(\chi,s_0)\ne0.
\tag{2}
\]

The two zero entries are stronger than mere solvability: their mixed critical-pair residuals are identically zero, requiring no quadratic companion.

The \(r_0\chi\) character is \((19,0,-15,-1,-3)\); its six possible quadratic companion slots have full-rank compatibility matrix. The \(s_0\chi,t_0\chi\) character is \((18,0,-15,-1,-2)\); its 33 companion slots also have full rank. Appending the two mixed residual columns and reducing gives precisely the single compatibility row \((1,0)\). The first residual has 34 entries, while the second is zero. Hence no combination of \(s_0\) with \(t_0\) cancels the \(s_0\chi\) obstruction.

At \(z_{18}\), all three directions \(r_{18},s_{18},t_{18}\) coexist with \(\chi\). The \(r_{18}\chi\) and \(t_{18}\chi\) residuals are zero. Only \(s_{18}\chi\) needs a companion, namely

\[
xz_1\mapsto-cz_{17}.
\tag{3}
\]

The exact family below supplies all these compatibility assertions simultaneously, including their higher-order continuation.

## Simultaneous endpoint family

Introduce parameters \(R_0,S_0,T_0,R_{18},S_{18},T_{18},Q\), and set

\[
D=\frac{\mathbf Q[R_0,S_0,T_0,R_{18},S_{18},T_{18},Q]}{(S_0Q)}.
\]

There is an exact flat family over \(D\) with tails

\[
\begin{aligned}
\Delta(yB)
 &=R_0(A-x+y/2)z_0+R_{18}(A+y/2)z_{18},\\
\Delta(aE)&=u(S_0z_0+S_{18}z_{18}),\\
\Delta(uE)&=c(S_0z_0+S_{18}z_{18}),\\
\Delta(BE)&=C(T_0z_0+T_{18}z_{18}),\\
\Delta(xz_1)&=QEz_0-S_{18}Qcz_{17}.
\end{aligned}
\tag{4}
\]

The missing \(-xz_{18}\) in the first row is its central monic normal form, since \(xz_{18}=0\) is an unchanged equation. Formula (1) is the specialization \(S_0=R_{18}=T_{18}=0\). In particular it lies on the six-dimensional irreducible branch \(S_0=0\) of (4).

To certify (4), add thirty times the residual \(E\)-cocharacter to the known positive monomial weights of the integrated fiber. Every new tail is then strictly smaller than its quadratic head. The [certificate](flag-coupled-endpoint-sector-calculation.py) reduces all 6821 shared-head S-pairs over the actual coefficient ring \(D\), with no parameter truncation. Every remainder is zero. The largest parameter degree encountered is two, but exact termination comes from the strict monomial order rather than a finite-order inference.

Coprime heads satisfy the monic product criterion. Thus the same quadratic heads form a monic Gröbner basis over \(D\), and their standard monomials are a free \(D\)-basis in every degree. This proves flatness, preservation of the Hilbert function, and projective flatness. Specialization proves all-order flatness of (1).

No exhaustion claim is made for the full seven-parameter endpoint family. The four-parameter specialization has the additional finite-character rigidity proved next.

## Exhaustive normalized four-parameter problem

Fix an equivariant complete noetherian base topologically generated by the four parameters \(R,T,S,Q\) for the prescribed tangent vectors \(r_0,t_0,s_{18},\chi\). This prescription matters: the full tangent spaces at the characters of \(t_0\) and \(s_{18}\) also contain other directions, which are not part of this four-vector problem.

The four tangent characters are linearly independent. For any quadratic tail character \(w=(w_u,w_E,w_0,w_{18},w_p)\), its only possible parameter exponent \((n_R,n_T,n_S,n_Q)\) is recovered by

\[
\begin{aligned}
A_0&=-w_E-w_{18},&
n_Q&=(A_0-w_0)/16,\\
n_S&=w_{18}+n_Q,&
n_R&=-w_p-A_0-n_S-n_Q,\\
n_T&=A_0-n_R.
\end{aligned}
\tag{5}
\]

A character is allowed only when all four exponents are nonnegative integers. Applying (5) to every possible quadratic correction slot gives exactly this list beyond first order:

| Parameter monomial | Possible quadratic coefficient | Hom dimension |
| --- | ---: | ---: |
| \(SQ\) | 6 | 0 |
| \(S^2\) | 1 | 0 |
| \(TQ\) | 33 | 0 |
| \(TS\) | 1 | 0 |
| \(T^2\) | 1 | 0 |
| \(RQ\) | 6 | 0 |
| \(RS\) | 1 | 0 |

There are 49 slots in total, all of parameter degree two. There is no quadratic tail of parameter degree three or higher in this cone. This is exhaustive enumeration by character inversion, not a cutoff in parameter degree.

The four one-slot rows have \(E\)-coordinate \(-2\) and zero Hom space, already included in the retained negative-support result. A nonzero linear compatibility equation on each single coefficient also certifies this directly. The full-rank \(RQ,TQ\) matrices were obtained in (2); the \(SQ\) matrix has six columns and rank six. Consequently every second-order companion is unique. All are zero except the \(SQ\) companion in (3).

After equivariant first-order ambient normalization, every flat homogeneous quadratic deformation with these prescribed four tangent vectors must therefore have exactly the tails (1). At second order, the difference from (1) would be a vector in one of the zero Hom spaces; at every later order there is no coefficient slot at all. The exact Gröbner certificate already proves compatibility of those unique equations at every order.

Thus the constant-chart conclusion applies to every family in this normalized four-generator equivariant problem and to arbitrary nonequivariant formal arcs obtained from it. It does not follow merely from prescribing the first derivative of an unrestricted family: a larger base can introduce additional characters.

## Constant affine chart

Every equation \(bz_j=0\), \(0\le j\le18\), is unchanged in (4). Therefore, on \(b\ne0\),

\[
z_0=\cdots=z_{18}=0.
\]

Every new tail in (4) contains at least one of these coordinates. Eliminating them removes every parameter from the remaining ideal. Hence the whole \(b\ne0\) affine chart is the product of the central chart with \(\operatorname{Spec}D\).

In particular the specified completed local ring remains

\[
D^{\wedge}[[c,W,E,v,x]]/(cW,E(W+vx)).
\]

The actual cone conflict in (1) therefore gives no local deformation. The mechanism is elimination of the exterior coordinates, which is stronger on this family than the sufficient single-weight test.

## Certificate

The portable certificate reconstructs the central integrated equations, forms the new endpoint obstruction matrix, and verifies the complete exact family (4). It does not rerun the old 369-character support scan, the 343-character local-image calculation, or an isolated previously certified subfamily.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-endpoint-sector-calculation.py
~~~
