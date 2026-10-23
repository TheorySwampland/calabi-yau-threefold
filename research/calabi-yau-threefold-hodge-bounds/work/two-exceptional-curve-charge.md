# Two-exceptional curve charge

Date: 2026-10-23. Status: new deduction from the reduced-support Weil-pullback reduction, pending separate mathematical review. Nonzero generic curve corrections with two exceptional primes have only the split $A_1$ or $A_2$ forms. If both centres are curves, the integralizing multiplier is two or three. For a regular $A_2$ ruled configuration, effectivity controls the apparently unbounded twisting term and gives an explicit volume bound in terms of the degree on the contracted base curve. Singular special fibres and point-centred corrections remain outside that bound.

## Result

Retain the reduced three-prime branch of [sequential-weil-pullback-fixed-support.md](sequential-weil-pullback-fixed-support.md). On a smooth strict projective Calabi–Yau source $Z$, let

$$
g:Z\longrightarrow Y,\qquad
P=g^*D=F+C,\qquad
C=a_1E_1+a_2E_2,\qquad 0\le a_i<1,
\tag{1}
$$

where $F$ is an effective surviving prime, $E_1,E_2$ are all the exceptional prime divisors, and $D$ is an integral nef big Weil divisor. These data arise from a big reduced divisor of degree below the actual minimum movable volume $V$; in particular every multiple of $F$ is fixed. On the sequential source, $F$ has one section and no higher line-bundle cohomology.

For a curve centre $\Gamma\subset Y$, put $u_\Gamma=D\cdot\Gamma\ge0$. The nonzero generic possibilities are exactly

| Transverse configuration | Coefficient of $C$ | Contribution to $-PC^2$ |
| --- | --- | --- |
| $A_1$ | $1/2$ | $u_\Gamma/2$ |
| $A_2$ with trivial diagram monodromy | $(1/3,2/3)$ or $(2/3,1/3)$ | $2u_\Gamma/3$ |

Every nontrivial diagram-monodromy configuration with at most two orbits forces the coefficient of $C$ over that centre to be zero. If both exceptional primes have curve centres, then

$$
\boxed{qP\text{ is integral nef and big for }q=2\text{ or }3,
\qquad V\le q^3P^3.}
\tag{2}
$$

This replaces the general multiplier $34992$ in that subcase. A common curve centre must have the nonzero split $A_2$ form. For distinct curve centres, the nonzero corrections are halves and $q=2$.

There is a further geometric result when $E_1,E_2$ are smooth $\mathbf P^1$-bundles over the same smooth curve $\Gamma$, and their scheme-theoretic intersection is a smooth common section $T$, transverse in $Z$. Label them so that $(a_1,a_2)=(1/3,2/3)$, and put

$$
u=D\cdot\Gamma,\qquad h=g(\Gamma),\qquad k=F\cdot T.
\tag{3}
$$

Then $F|_{E_1}$ is a vertical effective divisor, $k$ is a nonnegative integer, and

$$
\boxed{
\frac{P^3}{6}+\frac{c_2(Z)P}{12}
=\frac{10-h+4u-k}{9},\qquad
V\le18(10-h+4u-k)\le180+72u.
}
\tag{4}
$$

Thus an unbounded-volume family in this regular $A_2$ branch must have unbounded actual degree $D\cdot\Gamma$. The twisting of the two ruled surfaces cannot independently support unbounded volume while $u$ stays bounded. Positivity also gives $h+k<10+4u$.

For $r\in\{1,2\}$ disjoint smooth ruled exceptional divisors with nonzero coefficient $1/2$, let $U$ be the sum of the degrees on their bases. The all-multiples-fixed property of $F$ gives the sharper companion bound

$$
\boxed{V\le12U+8(r-1).}
\tag{5}
$$

The base curves in (4) and (5) may have any genus. These are conditional regular-configuration bounds, not a claim that every two-exceptional contraction has that regularity.

## The Cartan equation

A general transverse surface through a general point of a curve centre has a Du Val singularity. Its pullback is the minimal resolution. This local description and the intersection formula for pullbacks are recorded in [Jiang–Liu, *A canonical Fano threefold has Fano index $\le66$*, arXiv:2508.16364v2, Definition 2.2 and Lemma 2.4](https://arxiv.org/html/2508.16364v2#S2.SS3).

Let $\ell_j$ be the geometric exceptional curves on this surface and let $\mathbf a=(a_j)$ be the coefficients of $C$ there. Since $F$ is effective and no generic exceptional fibre is contained in $F$, the intersections

$$
m_j=F\cdot\ell_j\in\mathbf Z_{\ge0}
\tag{6}
$$

are nonnegative integers. Numerical triviality of $P$ on the exceptional fibres gives

$$
\boxed{A_{\mathrm{ADE}}\mathbf a=\mathbf m,
\qquad 0\le a_j<1.}
\tag{7}
$$

The coefficient vector is constant on monodromy orbits. Each orbit gives an exceptional prime over the generic point of the centre, so there are at most two orbits. This is where the global count of two primes enters; the geometric number of fibre components is not assumed to be two.

With trivial monodromy only $A_1$ and $A_2$ remain. For $A_1$, $2a=m$ gives $a=0$ or $1/2$. For $A_2$,

$$
a=\frac{2m+n}{3},\qquad b=\frac{m+2n}{3},
\qquad m,n\in\mathbf Z_{\ge0},
\tag{8}
$$

so the strict upper bounds leave $(a,b)=(0,0),(2/3,1/3),(1/3,2/3)$.

The nontrivial-monodromy list with at most two orbits is folded $A_2,A_3,A_4$, together with $D_4$ whose three outer vertices form one orbit. Indeed, reversal on $A_n$ has $\lceil n/2\rceil$ orbits. The nontrivial automorphism of $D_n$ for $n>4$ leaves at least $n-1$ orbits; the $E_6$ involution leaves four, while $E_7,E_8$ have no nontrivial diagram automorphism.

The folded equations exclude every nonzero vector directly.

* For folded $A_2$, the common coefficient satisfies $m=a$, so $a=0$.
* For folded $A_3$, let $x$ be the outer coefficient and $y$ the central coefficient. Then $m=2x-y$ and $n=2y-2x$, so $y=m+n$ is an integer in $[0,1)$. Thus $m=n=x=y=0$.
* For folded $A_4$, the outer and inner coefficients satisfy $m=2x-y$, $n=y-x$. Hence $x=m+n$ and $y=m+2n$, forcing zero.
* For transitive $D_4$ outer monodromy, $m=2x-y$ and $n=2y-3x$. Hence $x=2m+n$ and $y=3m+2n$, again forcing zero.

This proves the coefficient table without imposing smoothness of the special fibres.

## Mixed charge and the denominator

On a split $A_1$ curve centre, $PE^2=-2u_\Gamma$. The coefficient $1/2$ contributes

$$
-P(E/2)^2=u_\Gamma/2.
\tag{9}
$$

For split $A_2$, the mixed intersection matrix is $u_\Gamma$ times the negative Cartan matrix. Consequently

$$
-P\left(\frac{E_1+2E_2}{3}\right)^2
=\frac{2u_\Gamma}{3}.
\tag{10}
$$

If two exceptional divisors have different curve centres, their intersection maps to finitely many points, so its pairing with $P$ is zero. The same holds for every mixed curve involving a point-centred exceptional divisor. Thus special fibres do not add an independent term to $PC^2$; their remaining contribution occurs in $C^3$ and $c_2(Z)C$.

If both exceptional primes have curve centres, their coefficients are determined by the preceding generic calculation. If both coefficients vanished, $P=F$ would be integral nef and big. Its integral movable trace on the original model has $L^2$-degree at most $L^2B<V$, contradicting the minimum-selector mixed-intersection inequality. Thus a nonzero coefficient occurs.

For a common centre, the zero folded cases are excluded and the nonzero split $A_2$ coefficient gives $3P$ integral. For distinct centres, every nonzero coefficient is $1/2$, so $2P$ is integral. Smoothness of $Z$ then makes these divisors Cartier. This proves (2). If one exceptional prime has a point centre, its coefficient is not constrained by this generic argument, and the multiplier conclusion is not asserted.

## A regular $A_2$ configuration

Assume the additional ruled-surface and transverse-section hypotheses of (3). Write

$$
x=E_1^2E_2=K_{E_1}\cdot T,
\qquad y=E_1E_2^2=K_{E_2}\cdot T.
\tag{11}
$$

Adjunction on either ruled surface gives

$$
x+y=2h-2.
\tag{12}
$$

The two restrictions of $P$ come from the same rational line-bundle class of degree $u$ on $\Gamma$, since they agree on the common section. The standard ruled-surface identities are

$$
PE_i^2=-2u,\quad PE_1E_2=u,\quad
E_i^3=8(1-h),\quad c_2(Z)E_i=4(h-1).
\tag{13}
$$

With $C=(E_1+2E_2)/3$, they imply

$$
PC^2=-\frac{2u}{3},\qquad
C^3=\frac{20(1-h)+2y}{9},\qquad
c_2(Z)C=4(h-1).
\tag{14}
$$

There is also a geometric sign restriction on the otherwise unrestricted ruled-surface twist. Equation (7) says that $F$ has degree zero on the fibres of $E_1\to\Gamma$ and degree one on the fibres of $E_2\to\Gamma$. Its effective restriction to $E_1$ therefore consists of fibres, with multiplicity. It cannot contain the section $T$. Hence

$$
k=F\cdot T\in\mathbf Z_{\ge0},\qquad
k=u-\frac{x+2y}{3},\qquad
y=3u-3k-2h+2.
\tag{15}
$$

In particular this is a proper intersection with $T$; nonnegativity is not being inferred for an arbitrary triple intersection of effective divisors. The restriction $F|_{E_2}$ has one horizontal section, with multiplicity one, and possibly vertical fibres.

Use the exact sequential Riemann–Roch identity already proved in the preceding note:

$$
1=\frac{P^3}{6}+\frac{c_2(Z)P}{12}
+\frac{PC^2}{2}-\frac{C^3}{6}-\frac{c_2(Z)C}{12}.
\tag{16}
$$

Substituting (14) first gives

$$
\frac{P^3}{6}+\frac{c_2(Z)P}{12}
=1+\frac u3+\frac{1-h+y}{27}.
\tag{17}
$$

Then (15) gives the equality in (4). Since $P$ is nef, $c_2(Z)P\ge0$. Since $3P$ is integral nef and big, $V\le27P^3$. These two inequalities give the full bound (4).

If this regular configuration is exposed on a smooth crepant source other than the chosen sequential source, the same cohomology identity still holds. Indeed $\lceil P\rceil=F+E_1+E_2$ has one section and no higher cohomology by the klt simple-normal-crossing rounding pair. Its restriction to $E_1$ has fibre degree $-1$, and after removing $E_1$ the restriction to $E_2$ also has fibre degree $-1$. Both restrictions are acyclic on their ruled surfaces, so $F$ is acyclic on that source too. This justifies using (16) without assuming that the extraction order itself exhibits the two smooth bundles.

## Disjoint $A_1$ configuration

Suppose the nonzero correction is

$$
C=\frac12\sum_{i=1}^{r}E_i,\qquad r\in\{1,2\},
\tag{18}
$$

where the $E_i$ are disjoint smooth $\mathbf P^1$-bundles over smooth curves $\Gamma_i$. Put $u_i=D\cdot\Gamma_i$, $h_i=g(\Gamma_i)$, $U=\sum u_i$, and $H=\sum h_i$. The same acyclic fibre-degree-minus-one restriction, or the sequential source, gives $\chi(Z,F)=1$. Hence

$$
c_2(Z)F=12-2F^3.
\tag{19}
$$

The disjoint ruled-surface formulas give

$$
P^3=F^3+\frac32U+r-H,
\qquad c_2(Z)P=12-2F^3-2r+2H.
\tag{20}
$$

Since $2P=2F+\sum E_i$ is integral nef and big, vanishing and Riemann–Roch yield

$$
h^0(Z,2P)=F^3+2U+2+r-H.
\tag{21}
$$

Use the actual fixedness $h^0(Z,2F)=1$. The quotient in the divisor sequence for $\sum E_i$ is the direct sum of line bundles pulled back from $\Gamma_i$, of degrees $2u_i\in\mathbf Z_{\ge0}$. On any smooth curve a line bundle of nonnegative degree $d$ has at most $d+1$ sections. Consequently

$$
h^0(Z,2P)\le1+\sum_i(2u_i+1)=1+2U+r.
\tag{22}
$$

Equations (21) and (22) imply $F^3\le H-1$. Substitution in (20) gives $P^3\le3U/2+r-1$, and $V\le8P^3$ proves (5). Thus the rational-base hypothesis is unnecessary for this degree estimate. The case $r=1$ recovers and extends the coefficient-one calculation in [ruled-rounding-normality-obstruction.md](ruled-rounding-normality-obstruction.md#a-negative-cube-in-the-coefficient-one-case).

## Remaining issue

The generic two-prime data are now finite even when geometric fibres have monodromy. With curve centres only, the denominator is at most three and the mixed correction is a specified positive multiple of actual base degree. In the regular $A_2$ case, effectivity also removes the independent twisting parameter from the upper volume estimate. In the disjoint regular $A_1$ case, fixedness of $2F$ gives (5).

These arguments do not control nonregular special fibres, intersections of distinct curve centres, or a point-centred exceptional prime. The generic Cartan calculation still applies there, but the cubic and Chern correction can carry additional special-fibre geometry. Nor is an upper bound for $u_\Gamma$ obtained in the regular cases. The next task is to control that base degree or the remaining special-fibre correction, rather than the already resolved rounding vanishing or a large generic ADE denominator.
