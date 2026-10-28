# A positive-canonical curve centre after point packing

Date: 2026-10-28. Scope: continuation of the frozen [adjoint minimum](adjoint-minimum-production.md), for the next natural research batch. Status: new one-step gap bounds and geometric nef obstructions, with proofs below; pending separate mathematical review. No admissible centre in the surviving singular-image class is produced, and that class is not excluded.

## Result

Let $X$ be the smooth strict Calabi–Yau source of the first packing construction, with actual minimum selector $H$ and $V=H^3\ge27^4$. Put

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad a:T=\operatorname{Bl}_{\{q_1,\ldots,q_N\}}X\longrightarrow X.
$$

Write $\bar H=a^*H$ and let $E_i\simeq\mathbf P^2$ be the exceptional planes. The frozen construction supplies the actual nef-big pair

$$
L=\bar H-(m-2)\sum_iE_i,\qquad
A=L-K_T=\bar H-m\sum_iE_i,\qquad
K_T^\Omega=2\sum_iE_i.
\tag{1}
$$

Its gap and adjoint cube are

$$
\delta_0=L^3-A^3=N(6m^2-12m+8),\qquad
\omega=A^3=V-Nm^3.
\tag{2}
$$

Let $C\subset T$ be a smooth connected curve with $K_TC>0$, and blow it up by $\pi:T_C\to T$, with exceptional divisor $F$. For an integer $b\ge1$, consider

$$
L_b=\pi^*L-bF,\qquad
A_b=L_b-K_{T_C}=\pi^*A-(b+1)F.
\tag{3}
$$

The operation is called admissible only when both divisors in (3) are nef and $A_b^3>0$. Thus both entire-curve Seshadri tests are required:

$$
\epsilon(L;C)\ge b,\qquad \epsilon(A;C)\ge b+1.
\tag{4}
$$

Write $\delta_b=L_b^3-A_b^3$, $s=\sum_iE_iC>0$, and $q=AC\ge0$. Then:

* Every admissible single curve operation satisfies

    $$
    \boxed{\delta_b\ge N(12m-16)+\left(3-\frac2{b+1}\right)q>0.}
    \tag{5}
    $$

    The remaining lower scale in (5) is of order $V^{1/2}$.

* If the original image $C_0=a(C)$ is smooth, the very-general points can be chosen simultaneously so that every such admissible centre satisfies

    $$
    \boxed{\delta_b\ge\delta_0-24m^{7/3}.}
    \tag{6}
    $$

    In particular, for $m\ge64$,

    $$
    \boxed{L_b^3>\delta_b>2V^{3/4}.}
    \tag{7}
    $$

* A smooth scheme-theoretic complete intersection $C=D_1\cap D_2$, where $D_j$ are strict transforms of divisors numerically equivalent to $p_jH$ with positive integers $p_j$, never passes the adjoint nef test in (4).
* Suppose $C_0$ lies on a smooth surface $S_0\in|pH|$, $p\ge1$, and its strict transform is smooth. If $C_0^2\ge0$ on $S_0$, the operation is not admissible. This includes moving curves on a fixed smooth $S_0$, even when they are not complete intersections and have planar singularities resolved by the first point blowups.

The assertions concern one operation on the actual pair (1). They do not iterate automatically after another curve blowup, when the old exceptional surfaces and canonical coefficients change.

## The necessary curve data

A curve contained in an old exceptional plane has negative canonical degree, since $K_T|_{E_i}=\mathcal O_{\mathbf P^2}(-2)$. Hence a positive-canonical-degree centre is not contained in any $E_i$. Set

$$
s_i=E_iC\in\mathbf Z_{\ge0},\qquad s=\sum_i s_i>0,\qquad
h=H\cdot C_0=\bar HC.
$$

Then

$$
K_TC=2s,\qquad q=AC=h-ms,\qquad LC=q+2s,
\qquad n:=\deg N_{C/T}=2g(C)-2-2s.
\tag{8}
$$

The exact curve-blowup formula in the frozen note becomes

$$
\boxed{
\delta_b-\delta_0
=3(2b+1)q+(6b+2)s
-2(3b^2+3b+1)(g(C)-1).
}
\tag{9}
$$

In particular genus zero and genus one cannot reduce the gap. The new exceptional surface gives the necessary nef inequality

$$
A_b^2F=(b+1)\bigl(2q-(b+1)n\bigr)\ge0,
\qquad
g(C)-1\le s+\frac q{b+1}.
\tag{10}
$$

Substitution in (9) gives the useful estimate

$$
\boxed{\delta_b-\delta_0\ge c_bq-6b^2s,
\qquad c_b=3-\frac2{b+1}>0.}
\tag{11}
$$

Thus a gap decrease requires

$$
ms\le h<\left(m+\frac{6b^2}{c_b}\right)s.
\tag{12}
$$

For weight one this is the narrow interval $ms\le h<(m+3)s$. It is a necessary condition, not an existence assertion for curves near the multipoint Seshadri threshold.

## The old plane supplies a one-step floor

Since $C$ is not contained in $E_i$, its strict transform on $T_C$ is the effective divisor $E_i'=\pi^*E_i$. The blowup identities give

$$
L_b^2E_i'=(m-2)^2-b^2s_i,\qquad
A_b^2E_i'=m^2-(b+1)^2s_i.
\tag{13}
$$

Both expressions are nonnegative for an admissible pair. These are necessary restrictions of the two actual nef divisors; no assumption about general position of the intersection points on $E_i$ is used. They remain valid for tangential intersections and singular original curve images.

Summing the first inequality gives

$$
b^2s\le N(m-2)^2.
\tag{14}
$$

Combining (2), (11) and (14) proves

$$
\begin{aligned}
\delta_b
&\ge N(6m^2-12m+8)-6N(m-2)^2+c_bq\\
&=N(12m-16)+c_bq,
\end{aligned}
$$

which is (5). Since $N\ge m-3$, its positive term is at least $(m-3)(12m-16)$.

The two restrictions in (13) alone do not imply global nefness. For example, when $m$ is even and $b=(m-2)/2$, four general intersection points on an old plane make both restricted classes positive multiples of the actual nef conic-pencil class $2\ell-e_1-\cdots-e_4$. This only exhibits compatible restrictions on that surface. It does not construct a global curve or verify (4).

## A smooth source image retains the earlier scale

Here the original very-general tuple is chosen outside an additional countable exceptional union, compatible with the positivity choice already made in (1).

**Incidence lemma.** If a smooth embedded curve $C_0\subset X$ passes through $s$ distinct points of this tuple, then

$$
\boxed{g(C_0)\ge2s-1.}
\tag{15}
$$

To prove the uniform assertion, fix a Hilbert polynomial and form the finite-type incidence of smooth connected embedded curves with $s$ ordered distinct marked points. Stratify its reduced space into finitely many smooth locally closed strata on which evaluation to $X^s$ has constant differential rank. Every stratum of rank less than $3s$ has nondense image in characteristic zero. Exclude the closures of those images, for every Hilbert polynomial and every subset of the original tuple. There are only countably many exclusions. Above a remaining tuple, every incidence point lies on a stratum with surjective evaluation differential. Thus the argument includes special curves in a Hilbert component, not only a general curve of a dominating family.

Projecting the differential at the marked points modulo their curve tangent lines gives a surjection

$$
H^0(C_0,N_{C_0/X})\longrightarrow
\bigoplus_{i=1}^sN_{C_0/X}|_{q_i}.
\tag{16}
$$

Consequently the rank-two normal bundle $N_{C_0/X}$ is generically generated and has at least $2s$ sections. Adjunction gives $\det N_{C_0/X}=K_{C_0}$. Saturating any nonzero section gives an exact sequence

$$
0\longrightarrow M\longrightarrow N_{C_0/X}
\longrightarrow K_{C_0}\otimes M^{-1}\longrightarrow0,
$$

where both line bundles have nonzero sections. Their multiplication into $H^0(K_{C_0})$ has image dimension at least $h^0(M)+h^0(K_{C_0}M^{-1})-1$: choose bases with distinct vanishing orders at one point and use that two finite sets of integers have a sumset of cardinality at least the sum of their cardinalities minus one. It follows that

$$
2s\le h^0(N_{C_0/X})
\le h^0(M)+h^0(K_{C_0}M^{-1})\le g(C_0)+1.
$$

This proves (15).

For a smooth source image, $C\simeq C_0$ and each nonzero $s_i$ equals one, so $s\le N$. Equations (8), (10), and (15) imply

$$
n\ge2s-4,\qquad q\ge(b+1)(s-2).
\tag{17}
$$

The positive adjoint cube gives a further restriction:

$$
0<A_b^3=\omega-3(b+1)^2q+(b+1)^3n
\le\omega-(b+1)^2q.
$$

For $s\ge3$, therefore,

$$
\boxed{\omega>(b+1)^3(s-2).}
\tag{18}
$$

The packing parameters satisfy

$$
m-3\le N\le m+1,\qquad
\omega<4m^3+8m^2+4m+12<5m^3.
\tag{19}
$$

Indeed the remainder $V-Nm(m+1)(m+2)$ lies in $[12,m(m+1)(m+2)+12)$. For $3\le s\le N$, the function $s/(s-2)^{2/3}$ has its maximum at $s=N$ when $N\ge24$: it decreases up to six and then increases, and its value at $N\ge24$ exceeds its value at three. Hence (18) gives

$$
6b^2s
<6\omega^{2/3}\frac{N}{(N-2)^{2/3}}
<24m^{7/3}\qquad(m\ge27).
\tag{20}
$$

For the last elementary estimate use (19) and $25(m+1)^3\le64m(m-5)^2$, valid for $m\ge27$. If $s\le2$, the first inequality of (13) gives $b\le m-2$, so $6b^2s\le12(m-2)^2<24m^{7/3}$ as well. Equation (11) proves (6).

Finally, the first packing has $\delta_0\ge4m^3$. For $m\ge64$, (6) gives $\delta_b\ge(5/2)m^3>2(m+1)^3>2V^{3/4}$, proving (7). This stronger obstruction requires a smooth original image. It is not applied to the normalization of a singular space curve.

## A complete intersection fails the adjoint test

Suppose $C=D_1\cap D_2$ is a smooth scheme-theoretic complete intersection on $T$, where neither defining divisor has an old exceptional plane as a component and

$$
D_j\equiv p_j\bar H-\sum_i t_{ji}E_i,
\qquad p_j\in\mathbf Z_{>0}.
\tag{21}
$$

The strict transform $D_1'$ under $\pi$ is isomorphic to $D_1$: its centre $C$ is a Cartier divisor on $D_1$. The restriction of the new exceptional divisor is $F|_{D_1'}=C=D_2|_{D_1}$. Consequently

$$
A_b|_{D_1'}=(A-(b+1)D_2)|_{D_1}.
$$

If $A_b$ were nef, its intersection with the nef class $\bar H|_{D_1}$ would be nonnegative. Instead, all mixed point-exceptional terms vanish and give

$$
\boxed{
(A-(b+1)D_2)D_1\bar H
=p_1\bigl(1-(b+1)p_2\bigr)V<0.
}
\tag{22}
$$

Thus the adjoint entire-curve Seshadri test fails. Arbitrary multiplicities at the original points do not repair it. In Picard rank one with primitive $H$, (21) covers every such complete intersection of nonexceptional defining divisors. In higher rank it covers the complete intersections in positive multiples of this original $H$.

This is distinct from the [simultaneous disjoint-centre nonminimality theorem](adjoint-small-volume.md#the-disjoint-centre-exclusion), which begins directly on a smooth Calabi–Yau model and permits a trace $tH_0$. Here the points have already been packed, the curve meets their exceptional divisors, and the candidate fails nefness before a minimum comparison is needed.

## A moving curve on a smooth source surface also fails

Let $S_0\in|pH|$ be smooth, $p\ge1$, and let $C_0\subset S_0$ be a reduced integral curve whose strict transform $C$ is smooth on the strict transform $S$ of $S_0$ in $T$. Put

$$
r_i=\operatorname{mult}_{q_i}C_0,\qquad
h=HC_0,\qquad u=C_0^2\text{ on }S_0.
$$

Only points on $C_0$ contribute; they have $r_i\ge1$. The surface $S$ is the point blowup of $S_0$. Its old exceptional curve $e_i$ has $Ce_i=r_i$, and its strict transform under $\pi$ is still a curve on the isomorphic surface $S$. The two nef tests yield the exact line inequalities

$$
\boxed{br_i\le m-2,\qquad (b+1)r_i\le m.}
\tag{23}
$$

No transverse-branch assumption is needed. Adjunction on the smooth surface $S$ gives

$$
2g(C)-2=ph+u-\sum_i r_i(r_i-1),
\qquad
n=ph+u-\sum_i r_i(r_i+1).
\tag{24}
$$

Here $AC=h-m\sum_i r_i$. Insert (24) into the exceptional nef inequality $(b+1)n\le2AC$. One obtains

$$
\boxed{
\bigl((b+1)p-2\bigr)h+(b+1)u
+\sum_i r_i\bigl(2m-(b+1)(r_i+1)\bigr)\le0.
}
\tag{25}
$$

The coefficient of $h$ is nonnegative. By (23), every summand with $r_i>0$ satisfies

$$
2m-(b+1)(r_i+1)\ge m-b-1\ge1.
$$

The last inequality uses $b\le m-2$, supplied by the first test in (23). Since the positive-canonical hypothesis ensures that some $r_i>0$, (25) is impossible when $u\ge0$.

In fact every admissible centre in this surface setting must satisfy the quantitative negative-square condition

$$
u\le-\left(p-\frac2{b+1}\right)h
-\frac1{b+1}\sum_i r_i\bigl(2m-(b+1)(r_i+1)\bigr)<0.
\tag{26}
$$

Such an integral curve cannot move through distinct curves in its numerical class on the fixed $S_0$, since two distinct effective integral curves have nonnegative intersection. The result therefore excludes the moving surface-curve construction, while leaving negative curves on varying surfaces and nonplanar singular source images open.

## Remaining centre

A gap-reducing centre must have positive old exceptional intersection, genus at least two, source degree in the interval (12), and both global nef tests (4). The universal bound (5) prevents one operation from erasing the gap. A smooth original image retains the stronger scale (7); same-polarization complete intersections fail outright; and centres moving on a fixed smooth source surface fail by (25).

The surviving singular-image and negative surface-curve centres have not been constructed or excluded. Restrictions that happen to be nef on the old exceptional planes are insufficient to prove global nefness. Subsequent overlapping curve operations change the geometry used in these proofs and require fresh estimates. Thus this note supplies geometric obstructions and a sharper necessary form for a successful centre, not a bound for the attained adjoint minimum or the unrestricted Hodge problem.
