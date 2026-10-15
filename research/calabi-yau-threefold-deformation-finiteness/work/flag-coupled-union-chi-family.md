# An exact positive-E extension and a second local merger

Date: 2026-10-16. Status: an exact flat family over \(\mathbf Q[r,s,t,\rho,\chi]\), extending the accepted [four-parameter family](flag-coupled-union-r0-family.md). Its new tangent has nonzero intrinsic local deformation class on the generic four-parameter fiber and merges two of its three branches on the \(B\)-invertible zero-endpoint chart. The generic projective fiber still has at least seven irreducible components and is singular. Seven is a lower bound, not its complete component count.

## Exact new tails

Keep all accepted four-parameter equations. Add the following tails, where each displayed term is additive:

\[
\begin{aligned}
\Delta(xz_{n+1})&=(-1)^n r^ns^n\chi Ez_0
&&0\le n\le17,\\
\Delta(xz_j)&=(-1)^{n-1}r^{n-1}s^n\chi Ez_{j-n}
&&1\le n\le17,\quad n+1\le j\le18,\\
\Delta(vz_{18})&=st\chi Ev,\\
\Delta(bz_{18})&=st\chi Eb,\\
\Delta(xz_{18})&=st\chi Ex.
\end{aligned}
\tag{1}
\]

Terms with the same head are summed. There are 174 new scalar tail terms, supported on 36 parameter monomials and twenty heads. Their largest total parameter degree is 35. There are no corrections involving \(\rho\), no higher powers of \(\chi\) in the equations, and no base relations. The first-order direction is the accepted positive-\(E\) class

\[
\chi:\quad xz_1\longmapsto Ez_0,
\qquad\operatorname{wt}(\chi)=(17,1,-16,-1,-1).
\]

The [new certificate](flag-coupled-union-chi-family-calculation.py) establishes compatibility with the actual full departure family, including all repeated powers of \(r,s,t\). Compatibility only with the old endpoint family would not imply this result.

## New compatibility calculations

The old [endpoint calculation](flag-coupled-endpoint-sector.md) already gives zero mixed remainder for \(\chi r_0\), with a six-column full-rank companion system. The old [chi–beta family](flag-coupled-chi-beta-cubic.md), specialized to \(\zeta_W=\beta_A+\beta_y/2\), gives zero companion for \(\chi\zeta_W\). These are accepted inputs and were not recomputed.

Only two new quadratic systems are needed:

| Product | Character | Raw remainder coefficients | Companion slots | Rank |
| --- | --- | ---: | ---: | ---: |
| \(\chi\kappa_A\) | \((34,1,-32,-2,-1)\) | 0 | 2 | 2 |
| \(\chi\eta\) | \((-1,1,1,0,-1)\) | 34 | 45 | 45 |

The second system has the unique companion

\[
s\chi:\qquad xz_j\longmapsto Ez_{j-1},\qquad2\le j\le18.
\tag{2}
\]

The first two lines of (1) extend this diagonal pattern. Their exact first-order response over \(\mathbf Q[r,s,t,\rho]\), computed only on 766 dependency-selected critical pairs, has three nonzero coefficients: one at \(st\chi\) and two at \(rst\chi\). The full ambient companion system at \(st\chi\) has character \((0,1,0,-1,0)\), 96 columns, and rank 94. The last three lines of (1) are one solution. Their exact linear response, on 127 selected pairs, cancels all three residual coefficients. Thus the chosen section is compatible to first order in \(\chi\) without truncating any old parameter. The two-dimensional homogeneous companion freedom at this intermediate character is not classified here; uniqueness of the five-parameter extension is not asserted.

First-order compatibility alone is insufficient. The accepted positive order extends by assigning parameter weights

\[
(\operatorname{wt}r,\operatorname{wt}s,\operatorname{wt}t,
\operatorname{wt}\rho,\operatorname{wt}\chi)=(1,1,1,62,31).
\tag{3}
\]

For the accepted variable weights \(31+\langle(0,0,-2,33,30),\deg(v)\rangle\), every new head minus its tail has exactly the parameter weight prescribed by (3). The accepted central order resolves equal variable weights. This proves termination without truncation.

A recursive calculation follows every possible reduction branch, including indirect encounters with a new rule. Exactly 850 of the 6821 overlapping critical pairs can encounter \(\chi\); 5971 retain their accepted reductions. Of the 850 selected pairs, 801 can insert \(\chi\) at most once and 49 can insert it twice. No branch can insert it three times. The new calculation of the \(\chi^2\)-coefficients on those 49 pairs gives zero in every case.

Together with the accepted \(\chi^0\) family and the new exact \(\chi^1\) calculation, this proves that all critical remainders vanish over the polynomial ring \(\mathbf Q[r,s,t,\rho,\chi]\). The same monic leading terms and standard monomials therefore give a free basis in every graded piece. Consequently (1) defines a flat projective family with the unchanged Hilbert function.

## A nonzero local deformation on the generic four-parameter fiber

Work over \(k=\mathbf Q(r,s,t,\rho,\chi)\), set \(z_0=1\), and write

\[
w=z_1/r,\qquad W=w-1,\qquad D=B-\rho/2.
\]

On \(B\ne0\), the unchanged equations eliminate

\[
u=a=c=b=v=d=p=q=T=0,\qquad E=C^2/B.
\]

The new \(xz_1\) equation gives

\[
A=xw-\frac{\chi}{r}E.
\tag{4}
\]

Since the \(yB\) and \(yC\) tails receive no new correction, the exact local ideal becomes

\[
\boxed{\quad
\left(yD-\rho xW+\frac{\rho\chi}{rB}C^2,\ yC\right),
\qquad B=D+\rho/2\text{ invertible}.
\quad}
\tag{5}
\]

The new chart calculation checks all 329 equations of the five-parameter family after triangular substitution, and checks equality of their image with (5). Thus (5) is an exact chart presentation, not merely a restriction of two selected equations. One useful triangular formula is

\[
z_{18}=r(w-1)hw\bigl(h(w-1)\bigr)^{16}
       +rst\bigl((w-1)A+wy/2\bigr),\qquad h=rs,
\]

with (4); the earlier formulas for \(z_2,\ldots,z_{17}\) remain valid after setting \(u=0\).

This produces a nonzero intrinsic local first-order class at \(\chi=0\). For

\[
q=yD-\rho xW,\qquad g=yC,
\]

the tail convention gives the class represented by

\[
-\frac{\rho}{rB}C^2 e_q.
\tag{6}
\]

Here \(e_q,e_g\) denote the two equation directions in the complete-intersection presentation of local \(T^1\). Modulo \((x,W,y,D)\), its Jacobian cokernel is

\[
k_0[C]e_q\oplus k_0e_g,\qquad k_0=\mathbf Q(r,s,t,\rho).
\tag{7}
\]

Indeed, the only surviving Jacobian entry is \(C e_g\). Since \(B=\rho/2\) in this quotient, (6) maps to \(-2C^2e_q/r\ne0\). Hence the global-to-local tangent map for the generic accepted four-parameter fiber is definitely nonzero. This result concerns a quadratic local coefficient; it does not settle the distinct constant or linear opening questions discussed in [the generic-opening calculation](flag-coupled-union-generic-opening.md).

## Two branches on this open set

Put \(q_\chi=yD-\rho xW+(\rho\chi/rB)C^2\). The exact decomposition is

\[
(q_\chi,yC)
=(C,yD-\rho xW)
\cap\left(y,BxW-\frac{\chi}{r}C^2\right).
\tag{8}
\]

Both factors are prime of dimension three. For the first, the nonzero equation is the nondegenerate determinant \(yD-\rho xW\). For the second, the invertible coordinate change \(X=Bx\) gives \(XW-(\chi/r)C^2\), the irreducible quadric surface cone times the remaining \(B\)-coordinate. In the hypersurface ring defined by \(q_\chi\), the ideal \((C)\) is prime and does not contain \(y\), so \((C)\cap(y)=(yC)\), proving the equality. The new Macaulay2 calculation also verifies (8) and both dimensions.

At \(\chi=0\), the second factor splits into the two former components \((y,x)\) and \((y,W)\). Thus the new parameter merges those two branches. The first component retains its ordinary double point at \(x=y=W=D=C=0\). The second has a surface-node singularity along its \(B\)-line. This is a genuine additional merger, with persistent singularities.

## The other endpoint remains constant

The equations \(bz_i=0\), \(0\le i\le17\), are unchanged. Therefore on \(b\ne0\) all those \(z_i\) vanish, and every new diagonal tail in (1) vanishes. The \(r_0\) tail also vanishes. The core equations remain the accepted central equations.

Write \(L=A-x+y/2\). The previous [b-chart trivialization](flag-coupled-union-departure-geometry.md) changes only by the graph term

\[
\boxed{\quad z_{18}=rst\frac{b-v}{b}L+st\chi E.\quad}
\tag{9}
\]

The only heads involving \(z_{18}\) and none of \(z_0,\ldots,z_{17}\) are \(vz_{18},bz_{18},xz_{18},pz_{18},Tz_{18}\). Inspection of all 174 new tail terms leaves precisely the three \(st\chi\) terms in (1). The \(v,x,b\) equations agree immediately with the extra graph term in (9); the remaining two equations agree because the unchanged central equations give \(pE=TE=0\). All other equations vanish exactly as in the accepted trivialization. Hence the whole b-chart is still a product, with its five distinct three-dimensional components and common singular section.

The two distinct algebraic open components in (8) have distinct global closures. The unchanged equation \(bz_0=0\) separates these from the five b-open components. Thus the generic projective fiber has **at least seven irreducible components**. No full global decomposition or exact component count is claimed. In particular, the old lower bound of thirteen and the new lower bound of seven do not establish an exact drop by six.

## Reproduction and scope

The [portable helper](flag-coupled-union-chi-family-calculation.py) has three modes:

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-chi-family-calculation.py --mixed-only
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-chi-family-calculation.py
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-chi-family-calculation.py --chart
M2 --script research/calabi-yau-threefold-deformation-finiteness/temp/section-ring/coupled-union-chi-chart34.m2
~~~

The executed first-order probe, its companion response, the branch bound, the 49-pair quadratic calculation, and the new chart check are retained in `temp/section-ring/coupled-union-chi-linear34-probe.json`, `coupled-union-chi-linear34-result.json`, `coupled-union-chi-bound34.json`, `coupled-union-chi-square34.json`, and `coupled-union-chi-chart34-result.txt`. The two small mixed systems were executed separately; their counts and unique companion are recorded above. The portable helper consolidates those constituent calculations, constructs the old family from its frozen closed-form definitions, and requires no temporary script as an input. Promotion received a syntax and input-construction check; passed compatibility calculations were not repeated merely for promotion.

No old 6821-pair certificate, old support scan, full new global decomposition, or further endpoint-direction search is part of this batch.

## Thirty-fifth-batch continuation

At nonzero chi, further chi variation is locally trivial in the exact T1 module, although the original direction is nontrivial at chi zero. [Explicit local openings](flag-coupled-union-chi-local-opening.md) smooth the affine germ. Full [attachment syzygies](flag-coupled-union-attachment-syzygies.md), with arbitrary other-head companions, force the xB and B-squared coefficients in the yC head to vanish. An AB opening escapes these two constraints and admits a [partial companion cochain](flag-coupled-union-chi-b-path.md), but no full global Hom class or smoothing has been constructed. The [mixed chi-C calculation](flag-coupled-union-chiC-mixed-cancellation.md) does not cancel the older chi-E obstruction.

## Thirty-sixth-batch continuation

The [full AB obstruction](flag-coupled-union-ab-obstruction36.md) now eliminates the previous partial companion candidate. Four polynomial syzygies over the entire five-parameter base force the AB coefficient of the yC head to vanish for every global Hom class, allowing all 266 quadratic companions and using no parameter division. Its localized value is intrinsic modulo ambient derivations, and the specified affine smoothing direction has nonzero value. Thus that first-order local opening does not extend globally. The full localized deformation image and unrestricted higher-order smoothing remain open.
