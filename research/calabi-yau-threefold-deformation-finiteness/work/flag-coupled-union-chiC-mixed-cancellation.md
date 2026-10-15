# A failed mixed cancellation for the yC opening

Date: 2026-10-16. Status: one new exact mixed quadratic system. It rules out a specific proposed cancellation using \(\chi_C r_0\) against the accepted \(\chi_E s_0\) obstruction. It does not exclude other deformations of the actual generic five-parameter fiber.

## The finite candidate

The actual [five-parameter family](flag-coupled-union-chi-family.md) has, on its \(B\)-invertible zero-endpoint chart,

\[
\left(yD-\rho xW+\frac{\rho\chi}{rB}C^2,\ yC\right),
\qquad B=D+\rho/2.
\]

Its last equation must change to remove this particular component splitting. The local source \((F,G)=(C,x)\) suggests two homogeneous target heads: \(xz_1\mapsto Cz_0\), which contributes a \(C\)-linear first-equation source, and \(yC\mapsto xz_0\), which contributes the desired second-equation source. These observations identify target coefficients; they are not assertions of full-family compatibility.

Use the accepted central directions

\[
\begin{aligned}
r_0 &: yB\longmapsto(A-x+y/2)z_0,\\
s_0 &: aE\longmapsto uz_0,\quad uE\longmapsto cz_0,\\
\chi_E &: xz_1\longmapsto Ez_0,\\
\chi_C &: xz_1\longmapsto Cz_0.
\end{aligned}
\]

The proposed \(yC\mapsto xz_0\) slot has the same residual character as \(s_0\), namely \((1,-1,1,0,-1)\). The retained central negative-\(E\) basis at this character contains \(s_0\) and \(t_0:BE\mapsto Cz_0\), rather than the desired isolated \(yC\) correction. Thus the isolated target slot cannot simply be treated as an already accepted tangent direction.

There is nevertheless a specific possible mixed cancellation to test, because

\[
\begin{aligned}
\operatorname{wt}(\chi_C)+\operatorname{wt}(r_0)
&=(16,1,-16,-1,0)+(2,-1,1,0,-2)\\
&=(18,0,-15,-1,-2)\\
&=\operatorname{wt}(\chi_E)+\operatorname{wt}(s_0).
\end{aligned}
\tag{1}
\]

If the two obstruction columns were nonzero proportional classes, one could attempt to offset an \(s_0\) perturbation by a \(\chi_C\) coefficient proportional to \(\chi/\rho\) on the \(\rho\)-invertible base. The new calculation tests exactly the missing \(\chi_C r_0\) column before pursuing that Laurent-parameter construction.

## Exact result

The [new helper](flag-coupled-union-chiC-mixed-cancellation-calculation.py) computes the mixed remainder over \(\mathbf Q[e,f]/(e^2,f^2)\), using the accepted integrated central equations. It then allows every ambient quadratic companion slot in character (1).

| Quantity | Result |
| --- | ---: |
| Raw mixed remainder coefficients | 0 |
| Ambient companion coefficients | 33 |
| Compatibility matrix rank | 33 |
| Homogeneous companion freedom | 0 |

Consequently

\[
\operatorname{Ob}(\chi_C,r_0)=0,
\qquad\text{and its unique quadratic companion is zero.}
\tag{2}
\]

The accepted [endpoint obstruction calculation](flag-coupled-endpoint-sector.md) already proves

\[
\operatorname{Ob}(\chi_E,s_0)\ne0.
\tag{3}
\]

Its raw mixed remainder has 34 coefficients and is outside the image of the same full-rank 33-column companion matrix. That old system was not recomputed.

Give \(\chi_C,s_0\) prospective parameters \(\beta,\sigma\), while \(r_0,\chi_E\) have parameters \(\rho,\chi\). Within this proposed cancellation, the obstruction in character (1) is

\[
\rho\beta\,\operatorname{Ob}(\chi_C,r_0)
+\chi\sigma\,\operatorname{Ob}(\chi_E,s_0)
=\chi\sigma\,\operatorname{Ob}(\chi_E,s_0).
\]

Thus adjusting \(\beta\), including the proposed proportionality \(\beta\sim\chi\sigma/\rho\), supplies no cancellation at the mixed quadratic order under examination. There is no hidden homogeneous companion freedom in (2) that could change this conclusion.

## Boundary of the result

The naive \(\chi_C\) head restriction alone gives

\[
F=-\frac{\rho}{r}C,\qquad G=0.
\]

It does not provide the needed change of \(yC\). No extension of \(\chi_C\) across the full current \(r,s,t,\rho,\chi\) family is established here, and no separate exact family with \(G=0\) was pursued. The new result rejects only the particular mixed cancellation in (1). It is not a statement that every Laurent-parameter deformation, every generic-fiber tangent, or every global \(yC\) opening is obstructed. Other companion mechanisms and the entire generic global-to-local image remain outside this calculation.

The executed result is retained in `temp/section-ring/coupled-union-chiC-r0-35.json`. The promoted helper received a syntax check and was not rerun merely for promotion. No old critical-pair certificate, support scan, or sparse evaluation neighborhood was repeated.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-chiC-mixed-cancellation-calculation.py
~~~
