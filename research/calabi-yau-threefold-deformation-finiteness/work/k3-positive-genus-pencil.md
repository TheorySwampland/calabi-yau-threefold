# A positive-genus center defining a del Pezzo pencil

Date: 2026-10-14. Status: new geometry and approach-rate estimates for the positive-square-heavy parameter-zero boundaries. These boundaries matter when both Fano blocks have higher-genus centers. The estimates are complete; this note does not classify every parameter-positive boundary at normal square \(-2\).

## Numerical ray and geometric realization

Let \(V\) be a smooth Picard-rank-one Fano threefold with \(-K_V=iH\), and let \(S\in|-K_V|\) be smooth. On \(S\), let \(C\) be a smooth connected curve with \(c=C^2>0\), disjoint from smooth rational centers \(R_j\). Write

\[
J=iH|_S,\quad h=J^2,\quad d=JC,\quad r_j=JR_j,
\quad d+\sum_jr_j<h.
\]

The last inequality and the Hodge inequality imply \(c<d\). For a numerical limit of actual ample divisors

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal R_j,
\quad f=D|_S,\quad f^2=0,
\]

suppose \(D^2=0\) and \(b>0\). The exceptional equations and the one-positive-direction property of \(Q_D(U,W)=DUW\) force

\[
b=\frac{2d}{d+c},\qquad a_j=0,
\qquad h=\frac{4d^3}{(d+c)^2}.
\tag{1}
\]

The [parameter-zero arithmetic](k3-higher-genus-boundary.md#parameter-zero-classification), before its use of \(-s^2\ge4\), leaves precisely

| \(V\) | \(i\) | \(H^3\) | \(h\) | \(d\) | \(c\) | \(a\) |
| --- | --- | --- | --- | --- | --- | --- |
| Smooth quadric | 3 | 2 | 54 | 24 | 8 | 2 |
| \(\mathbf P^3\) | 4 | 1 | 64 | 36 | 18 | 3 |

The symbol \(a\) in this table is the degree of the pencil divisors, distinct from the vanished rational exceptional coefficients \(a_j\). In both rows,

\[
C=(aH)\cap(aH),\qquad
F=aH|_S-C,
\qquad f=\frac iaF.
\tag{2}
\]

The complete-intersection assertion follows from the numerical data and is not an additional assumption. Indeed,

\[
F^2=0,\qquad HF=a(i-a)H^3>0.
\]

K3 Riemann–Roch gives \(h^0(S,F)\ge2\). The restriction sequence

\[
0\longrightarrow\mathcal O_V((a-i)H)
\longrightarrow\mathcal I_C(aH)
\longrightarrow\mathcal O_S(F)\longrightarrow0
\]

and Kodaira vanishing, since \((a-i)H=K_V+aH\), lift two independent sections. No divisor of degree \(bH\), \(1\le b<a\), can contain \(C\): its restriction to \(S\) has \(H\)-degree \(ibH^3<a^2H^3=HC\) in both table rows. If the two lifted divisors shared a component, the irreducible curve \(C\) would either lie in that smaller component or in the intersection of two divisors of smaller degree. The first possibility was just excluded, and the second contradicts the degree \(HC=a^2H^3\). Thus their intersection has exactly the degree of \(C\), and their scheme-theoretic intersection is the smooth curve \(C\).

Blowing up \(C\) therefore resolves a base-point-free pencil of \(aH\)-divisors. Its general fiber \(B\) is smooth: Bertini applies away from \(C\), and the two local defining equations have independent differentials along the smooth complete intersection. Adjunction gives

\[
-K_B=(i-a)H|_B,
\qquad H|_B^2=aH^3.
\tag{3}
\]

Thus these are genuine del Pezzo pencils: degree-four del Pezzo surfaces on the quadric and cubic surfaces in projective space. The integral class \(F\) is nef on \(S\).

## Fiber estimate

Let \(s=J-C-\sum_jR_j\), set \(d_j=HR_j\), \(M=\sum_jd_j\), and consider an actual ample restriction

\[
\ell=\alpha J-\beta C-\sum_j\gamma_jR_j
=tF+yC-\sum_j\gamma_jR_j,
\quad t=\frac{i\alpha}{a},\quad y=t-\beta,
\quad \gamma_j>0.
\]

Put \(\tau=F\ell>0\), and write \(v_0=H^3\). Direct intersection gives

\[
FC=a^2(i-a)v_0=:q_0,
\quad FR_j=ad_j,
\quad c=(2a-i)a^2v_0,
\]

\[
\tau=q_0y-a\sum_jd_j\gamma_j,
\qquad
\ell^2=2t\tau+cy^2-2\sum_j\gamma_j^2,
\tag{4}
\]

\[
\kappa:=sF=a\bigl((i-a)^2v_0-M\bigr).
\tag{5}
\]

Each rational center maps to the pencil base with degree \(ad_j\); because it is disjoint from \(C\), a general pencil fiber meets it transversely in that many distinct points. On the unblown fiber, the exceptional divisor of \(C\) restricts to \(aH|_B\). Restricting the actual ample divisor to the blown-up fiber therefore gives

\[
y>0,\qquad a^2v_0y^2>\sum_jd_j\gamma_j^2.
\tag{6}
\]

If \(\kappa>0\), weighted Cauchy–Schwarz and (4) give

\[
\tau>
\bigl(q_0-a\sqrt{a^2v_0M}\bigr)y
=a^2\bigl((i-a)v_0-\sqrt{v_0M}\bigr)y.
\tag{7}
\]

The final coefficient is positive exactly when \(\kappa>0\). For fixed local data, it follows that

\[
y,\gamma_j=O(\tau).
\tag{8}
\]

The positive term \(cy^2\) in the norm equation causes no difficulty: it gives

\[
2t\tau\le\ell^2+2\sum_j\gamma_j^2.
\tag{9}
\]

Consequently bounded \(\ell^2\) and a positive lower bound for \(\tau\) bound \(t/\tau\), excluding approach to the ray \(F\).

## Critical normal pairing

Suppose \(\kappa=0\). With \(P=s\ell\), equations (4)–(5) give the exact identity

\[
\boxed{P=2\tau+\sum_j\bigl((2a-i)d_j-2\bigr)\gamma_j.}
\tag{10}
\]

On the quadric, \(M=2\). If there is a single conic center, the Gram matrix of \(H,C,R\) is

\[
\begin{pmatrix}6&8&2\\8&8&0\\2&0&-2\end{pmatrix},
\]

whose determinant is zero. This cannot be the Gram matrix of independent classes spanning a subspace containing an ample class. Center independence therefore excludes it. The remaining numerical possibility is two line centers. Then

\[
s^2=-2,\qquad
P=2\tau-\gamma_1-\gamma_2,
\qquad
\tau=8y-2\gamma_1-2\gamma_2.
\tag{11}
\]

In projective space, criticality gives \(M=1\), hence one line center. Its Gram matrix is

\[
\begin{pmatrix}4&9&1\\9&18&0\\1&0&-2\end{pmatrix},
\]

again degenerate. Thus it is also excluded by center independence.

Equations (11) provide all estimates needed for the remaining quadric numerical candidate. If \(P>0\), they give \(\gamma_1+\gamma_2<2\tau\) and \(y=O(\tau)\). Combining this with (9) gives the same bound for \(t/\tau\) as in the subcritical case. No existence assertion for two such disjoint line centers is needed for this estimate.

## Perpendicular approach rate

The critical candidate also satisfies the rate needed in the integral-projection argument. Normalize a sequence \(\ell_n\) of actual ample restrictions to approach a nonzero multiple \(t_0F\), \(t_0>0\). Let \(K=-s^2=2\), \(P=s\ell\), and set

\[
w=\ell+\frac P K s\in s^\perp,
\qquad
\delta=w^2=\ell^2+\frac{P^2}{K}.
\]

As the limit is perpendicular to \(s\), \(P,\tau\to0\). Equation (11), without assuming the sign of \(P\), gives

\[
\gamma_1+\gamma_2\le2\tau+|P|,
\qquad y=O(\tau+|P|).
\]

Equations (9) and \(P^2\le K\delta\) imply

\[
2t\tau\le C(\delta+\tau^2).
\]

Since \(t\to t_0>0\) and \(\tau\to0\), the quadratic term is absorbed, yielding

\[
\boxed{Fw=F\ell=\tau=O(\delta).}
\tag{12}
\]

This is precisely the approach rate required by [the one-sided integral-projection lemma](k3-one-sided-pencil-collision.md#one-classified-boundary-is-enough).

## Use for a growing opposite genus

When the opposite center has genus tending to infinity, its positive-square orthogonal estimate gives \(\ell^2<h\), \(P=s\ell\to\infty\), and \(F\ell\ge1/2\), exactly as in [the transferred-pencil estimate](k3-high-genus-elliptic-local-bound.md#lower-bound-for-a-transferred-pencil). That argument only requires \(F\) integral and nef and \(sF\ge0\); it does not require the center defining the pencil to have low genus. Equations (7)–(11) therefore exclude all the new positive-genus-heavy parameter-zero rays in such a genus-escape sequence.

The other perpendicular boundaries at normal square \(-2\) are excluded in [the parameter-positive boundary note](k3-negative-two-boundary.md). Combining that classification with the pencil estimates here and the positive-center isotropic estimate gives [the full disjoint-center Fano gluing theorem](k3-disjoint-center-finiteness.md). The standalone contribution of this note is the actual del Pezzo pencil geometry and its fiber and perpendicular approach estimates.
