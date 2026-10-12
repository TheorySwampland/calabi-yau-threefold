# Full separator images at the generic four-parameter fiber

## Result

At the generic fiber of the four-parameter family in [flag-ac-continuation.md](flag-ac-continuation.md), the full homogeneous first-order deformation images of the two remaining separator equations are
\[
\operatorname{im}\left(T^1_B(0)\longrightarrow(B/(u,v))_2\right)
=\operatorname{span}_{K}\{Tp,Tq\},
\tag{1}
\]
\[
\operatorname{im}\left(T^1_B(0)\longrightarrow(B/(p,q))_2\right)=0.
\tag{2}
\]
Here the coefficient field is \(K=\mathbf C(\eta)\), where \(\eta=\delta\rho\). Each map evaluates a deformation on the indicated relation, then removes the contribution of ambient linear coordinate changes.

The calculation permits arbitrary accompanying corrections to every equation, including all exterior equations. It is not restricted to the coefficient format used to construct the family. Statements (1)–(2) are first-order results over the generic parameter field; they do not prove persistence of either product equation in every formal deformation.

The exceptional fiber \(\eta=-1\) does admit an additional direction with \(uv=sT^2\) and \(pq=sT^2\). Its exact all-order integration is recorded separately in [flag-resonant-continuation.md](flag-resonant-continuation.md). Thus the generic exclusion of \(T^2\) has an actual geometric exception, rather than an untested candidate specialization.

## Parameter normalization

Keep the coordinates
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,
\quad c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
with preparation vertices \(p,q\) and final stellar vertex \(T\). Assume \(\delta,\sigma,\rho,\tau\) are nonzero. Diagonal coordinate scaling can normalize
\[
\delta=\sigma=\tau=1,\qquad \rho=\eta=\delta\rho.
\tag{3}
\]
The last equality on the right refers to the original parameters. Their product \(\delta\rho\) is unchanged by the diagonal scalings preserving the normalized coefficients of \(ab,dp,Tx,Ty\).

For an explicit scaling, put \(k=\delta\sigma\). Express the old coordinates as the following multiples of the normalized ones:
\[
u=kU,\quad b=kB,\quad x=kX,\quad
q=\tau kQ,\quad c=\tau\delta\sigma^2 C,
\]
and leave \(v,a,d,p,T,y\) unchanged. Substitution gives (3). Rename the normalized coordinates by their lower-case names.

The central and rolling equations are then
\[
\begin{array}{lll}
ac=-\eta u^2,&pc=-\eta ub,&ab=(u-v)p,\\
aq=ud,&pq=0,&pd=va,\\
cd=-(\eta u+v)q,&bq=vc,&bd=-v^2,
\end{array}
\tag{4}
\]
\[
Tx=up,\qquad Ty=va,\qquad uv=0.
\tag{5}
\]
Every other original quadratic nonface of \(\Delta_{30}\) remains zero. These equations have the original monic Gröbner basis and squarefree initial ideal, as established for the universal family in the preceding note.

## Meaning of the image

For a first-order equation \(F-\epsilon\theta(F)\), write \(\theta(F)\in B_2\) for its correction. A linear coordinate change modifies the correction to \(uv\) by
\[
u\ell_v+v\ell_u\in(u,v)_2,
\]
and similarly modifies the correction to \(pq\) by an element of \((p,q)_2\). Hence evaluation defines the maps in (1)–(2) on intrinsic cotangent cohomology.

The vanishing in (2) means that, for every homogeneous first-order deformation, a linear coordinate change can restore the equation \(pq=0\) to first order. It does not require the rest of the deformation to be trivial. Likewise, (1) only describes the two possible intrinsic contributions to the \(uv\) equation; it does not classify the kernel of this evaluation map.

## Complete bounded calculation

The exact calculation is [flag-post-merger-tangent-calculation.py](flag-post-merger-tangent-calculation.py). It performs linear algebra over \(\mathbf Q(\eta)\), with every coefficient retained as a rational function of \(\eta\). No numerical specialization is used to infer the generic ranks.

The residual grading of (4)–(5) has \(\deg v=\deg u\). It admits independent degree coordinates after eliminating \(v,b,c,d,q,x,y\):
\[
\begin{aligned}
\deg b&=\deg u+\deg p-\deg a,\\
\deg c&=2\deg u-\deg a,\\
\deg d&=\deg u+\deg a-\deg p,\\
\deg q&=2\deg u-\deg p,\\
\deg x&=\deg u+\deg p-\deg T,\\
\deg y&=\deg u+\deg a-\deg T.
\end{aligned}
\tag{6}
\]
In particular, \(uv\) and \(pq\) have the same residual degree.

There are \(225\) quadratic basis elements in \(B/(u,v)\) and \(246\) in \(B/(p,q)\). Their union gives \(254\) relevant correction characters. For each character, the calculation includes every quadratic correction to every defining equation of that character. The largest linear system has \(84\) unknown coefficients; most have between four and sixteen.

The conditions are the full shared-factor syzygies obtained from the monic Gröbner basis. Pairs with relatively prime leading monomials can be lifted by Koszul relations, which already have zero image in \(B\). Polynomial normal forms retain both terms of the tails in \(ab\) and \(cd\). The quotient projections are also computed by exact row reduction, so a correction is reduced modulo the entire degree-two part of \((u,v)\) or \((p,q)\), not just by deleting visible factors.

Only two characters have a nonzero projected kernel: the character of \(Tp\) in the \(uv\) image and that of \(Tq\). Their full companion systems have \(17\) and \(43\) unknowns, with ranks \(15\) and \(38\), respectively. Their larger kernels include directions whose separator images vanish. No character has a nonzero \(pq\) image.

Because every degree-zero tangent vector splits into these characters, and every possible quotient target was included, this computes the full images in (1)–(2). A deformation need not preserve the residual grading. The grading organizes the calculation without restricting its companions.

## Explicit tangent representative

For clarity, let \(F_{ij}\) denote the normalized defining equation with leading monomial \(ij\); for example
\[
F_{ac}=ac+\eta u^2,\quad F_{aq}=aq-ud,
\quad F_{cd}=cd+(\eta u+v)q,
\quad F_{Ty}=Ty-va.
\]
Unlisted corrections below are zero.

A representative giving \(\theta_p(uv)=Tp\) is
\[
\begin{array}{c|c}
F&\theta_p(F)\\\hline
uy&ap\\
uv&Tp\\
F_{ac}&\eta Tp\\
F_{aq}&-aT\\
cy&\eta p(v-u)\\
F_{cd}&\eta T(v-u)\\
vx&p^2\\
F_{bd}&Tp\\
F_{bq}&\eta bT\\
dx&ap.
\end{array}
\tag{7}
\]
A representative giving \(\theta_q(uv)=Tq\) is
\[
\begin{array}{c|c}
F&\theta_q(F)\\\hline
uv&Tq\\
F_{ac}&-Tq\\
F_{ab}&-(\eta u+v)T\\
F_{pc}&\eta cT\\
F_{bd}&-\eta qT\\
F_{pd}&-dT\\
F_{Ty}&-dT.
\end{array}
\tag{8}
\]
The second table is obtained from a kernel vector of the exact solve by subtracting the ambient derivation \(d\,\partial/\partial y\), which removes its exterior corrections. Both representatives have \(\theta(pq)=0\). These tables certify first-order compatibility only; no integration of these particular generic directions is asserted here.

## Specialization boundary

The coefficient field \(\mathbf Q(\eta)\) describes the generic point of the parameter line. The theorem therefore holds on a nonempty Zariski-open set after specialization, but this calculation does not list the complete exceptional set or assert constant rank at every nonzero \(\eta\ne-1\). In particular one must not specialize a rational row reduction through a pole and retain its generic rank conclusion.

At \(\eta=-1\), the central equations become the \(2\times2\) minors of
\[
\begin{pmatrix}
u&a&p\\
c&u-v&b\\
q&d&v
\end{pmatrix}
\]
together with \(uv=0\). The actual family in [flag-resonant-continuation.md](flag-resonant-continuation.md) changes both products to \(sT^2\), with the necessary central and exterior corrections. Its all-order proof is separate from the generic tangent solve. The generic image restriction thus identifies a genuine distinction between the two parameter regimes, while leaving higher-order continuation of the generic fiber open.
