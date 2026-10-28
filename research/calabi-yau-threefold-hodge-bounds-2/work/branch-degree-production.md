# A fixed-field obstruction and an actual subfield escape

Date: 2026-10-28. Batch: continuation after `609cf17`. Status: a strict Calabi–Yau example with globally minimal positive extraction charge, a negative trace-boundary prime that no Cremona transformation contracts, and an actual replacement by an incomparable rational subfield. A separate abelian construction rules out using Kodaira dimension zero alone. Complete derivations follow; separate mathematical review remains pending.

This is a necessary test of the proposed fixed-field descent from [rational-map-selection.md](rational-map-selection.md), not a residual large-volume example or an obstruction to a uniform bound for $\beta_{\min}$. The original source below is a fixed smooth quintic. No general decreasing operation for the strict Calabi–Yau residual is produced.

## A genuinely minimal presentation with extraction

**Proposition.** A smooth quintic threefold $X$ has a rational subfield $K\subset F=\mathbf C(X)$ satisfying

$$
[F:K]=13377<29700,
\qquad
\boxed{\beta_{\min}(F/K)=53606>4[F:K]=53508.}
\tag{1}
$$

The minimizing branch pair $(\mathbf P^3,4\Delta/53606)$ is terminal. Its finite normalization is the smooth blowup of one point of $X$. Thus strictness and positive extraction charge do not force a maximal singularity of this normalized branch pair.

Let $p\in X$, and write

$$
\pi:W=\operatorname{Bl}_pX\longrightarrow X,
\qquad E\simeq\mathbf P^2,
\qquad H=\pi^*\mathcal O_X(1).
$$

Adjunction and the hypersurface sequence give $K_X\simeq\mathcal O_X$ and $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. Put

$$
M=2H-E,\qquad L=7M.
\tag{2}
$$

The blowup of $\mathbf P^4$ at $p$ is the graph of projection from $p$ in $\mathbf P^4\times\mathbf P^3$. Its Segre bundle restricts to $2H-E$, so $M$ is very ample on $W$. A general quadruple of sections of $L$ has no common zero and defines a finite surjective morphism

$$
g:W\longrightarrow\mathbf P^3,
\qquad g^*\mathcal O(1)=L.
\tag{3}
$$

Finiteness follows from ampleness: a positive-dimensional fibre would contain a curve of $L$-degree zero. The field in (1) is $K=g^*\mathbf C(\mathbf P^3)$. Since $W$ is normal and $g$ is finite, $W$ is precisely the finite normalization for this presentation.

The intersection calculation is

$$
H^3=5,\quad H^2E=HE^2=0,\quad E^3=1,
\quad K_W=2E,
$$

$$
M^3=39,\qquad EM^2=1,\qquad e=L^3=39\cdot7^3=13377.
\tag{4}
$$

Here $2E$ is the actual divisor of the source volume form.

## The multijet calculation

For distinct points $x_i\in W$ and positive integers $a_i$ with $\sum_i a_i\le8$, very ampleness of $M$ gives

$$
H^0(W,L)\twoheadrightarrow
\bigoplus_i L\otimes\mathcal O_{W,x_i}/\mathfrak m_{x_i}^{a_i}.
\tag{5}
$$

Indeed, to prescribe a jet at $x_i$, choose a hyperplane $\ell_{ij}$ of the $M$-embedding vanishing at $x_j$ but not at $x_i$, for every $j\ne i$. Their product $\prod_{j\ne i}\ell_{ij}^{a_j}$ is a unit at $x_i$ and vanishes to the required orders elsewhere. Affine linear coordinates of the embedding generate every jet at $x_i$ by polynomials of degree at most $a_i-1$. Multiply an appropriate such polynomial by the product, and homogenize to degree seven. The degree needed is at most $\sum_j a_j-1\le7$. Sum the constructions for the different points.

On a target affine chart, fix the denominator section of (3) and vary the other three sections. Equation (5) makes their map multijets arbitrary. Thus incidence codimensions below are actual codimensions in the parameter family of quadruples.

The locus of differential rank at most one has codimension four in the first-jet space for maps between smooth threefolds. A dimension count therefore excludes it everywhere for general $g$. At a critical point of rank two, local analytic coordinates put the germ in the form

$$
(u,v,t)\longmapsto(u,v,h(u,v,t)).
$$

Its local fibre algebra is $\mathbf C[t]/(t^{r+1})$ for a defect $r\ge1$. Requiring defect at least $r$ imposes $r$ conditions on the $r$-jet: one rank condition and the successive vanishing of the $t^2,\ldots,t^r$ coefficients after eliminating the first two coordinates. These conditions are independent on a chart where the chosen $2\times2$ differential minor is invertible.

For $s$ distinct critical points of lower defects $r_i$ sharing one target value, the codimension is

$$
\sum_i r_i+3(s-1).
\tag{6}
$$

The source configuration space has dimension $3s$. Each partition of total defect four therefore has incidence dimension at most one less than the parameter-space dimension:

| Defect partition | Jet order | Sum of exponents in (5) |
| --- | --- | ---: |
| $4$ | $4$ | $5$ |
| $3+1$ | $3,1$ | $6$ |
| $2+2$ | $2,2$ | $6$ |
| $2+1+1$ | $2,1,1$ | $7$ |
| $1+1+1+1$ | $1,1,1,1$ | $8$ |

All these multijets are separated by (5). Avoiding the closures of their images in the parameter space gives

$$
\boxed{\sum_{x\in g^{-1}(y)}(m_x-1)\le3
\quad\text{for every }y\in\mathbf P^3,}
\tag{7}
$$

where $m_x$ is the local fibre length. Any violation contains one of the five listed lower-defect configurations. This argument does not assume that the projection from the smaller system $|M|$ is stable. For the usual complex contact-type terminology and the corresponding $3\to3$ list, see [Ohmoto, §6.3, p. 52](https://arxiv.org/pdf/1309.0661#page=52); the explicit jet conditions above are the input used here.

Let $R_g$ be the ramification divisor and $\Delta=g_*R_g$. A general line through $y$ has tangent direction outside the finitely many rank-two image planes at critical preimages. Its pullback is smooth near those preimages, and each resulting curve map has local degree $m_x$ and different exponent $m_x-1$. The finite map between the smooth threefolds is flat, and its discriminant commutes with this base change. A line also general for the tangent cone of $\Delta$ computes its multiplicity. Hence

$$
\operatorname{mult}_y\Delta
=\sum_{x\in g^{-1}(y)}(m_x-1)\le3.
\tag{8}
$$

The same incidence calculation with total defect two gives a target locus of dimension at most one. Thus every branch component has one simple ramification point over its generic point, and $\Delta$ is reduced.

Riemann–Hurwitz now gives

$$
\boxed{
\beta=(K_W+4L)L^2
=4e+2EL^2
=156\cdot343+98
=53606.
}
\tag{9}
$$

## Why every coordinate change fails to decrease the degree

An effective divisor germ of multiplicity $m$ on a smooth complex variety has log canonical threshold at least $1/m$. For completeness, write a Weierstrass polynomial as a product of $m$ linear factors in one variable and apply Hölder: the reciprocal power is locally integrable for every exponent below $1/m$, uniformly in the remaining variables. Equation (8) therefore makes $(\mathbf P^3,\Delta/3)$ log canonical.

For an exceptional divisorial valuation $v$ over $\mathbf P^3$, write $A(v)=a(v)+1\ge2$. With $c=4/53606<1/6$,

$$
\begin{aligned}
a(v;\mathbf P^3,c\Delta)
&=A(v)-1-c\operatorname{ord}_v\Delta\\
&\ge(1-3c)A(v)-1\\
&\ge1-6c>0.
\end{aligned}
\tag{10}
$$

The pair is terminal and $K_{\mathbf P^3}+c\Delta\sim_{\mathbf Q}0$.

For an arbitrary Cremona map $\chi:\mathbf P^3\dashrightarrow\mathbf P^{3\prime}$, take a common resolution $p:Z\to\mathbf P^3$, $q:Z\to\mathbf P^{3\prime}$ and the strict transform $\widetilde\Delta$. Then

$$
K_Z+c\widetilde\Delta
\sim_{\mathbf Q}\sum_{p\text{-exceptional }E_j}\alpha_jE_j,
\qquad \alpha_j>0.
\tag{11}
$$

Push by $q$ and take degree. The right side is effective, so $\deg(q_*\widetilde\Delta)\ge4/c=\beta$. The new actual branch divisor contains $q_*\widetilde\Delta$, since surviving divisorial valuations retain their ramification weights and new target primes add nonnegative weights. Thus $\beta'\ge53606$, proving (1).

The exact corrected exceptional coefficient is also positive:

$$
a(v)-c\bigl(\operatorname{ord}_v\Delta-b(v)\bigr)
=a(v;\mathbf P^3,c\Delta)+cb(v)>0.
\tag{12}
$$

Consequently the ramification correction does not produce a hidden maximal singularity in this example.

## The negative trace prime is not Cremona-contractible

Restriction gives $M|_E=\mathcal O_{\mathbf P^2}(1)$ with its complete section space. Products of these sections show that

$$
H^0(W,L)\twoheadrightarrow H^0(E,\mathcal O_E(7)).
$$

The map $g|_E$ is therefore a general projection of the seventh Veronese surface, birational onto a rational surface $B$ of degree $49$. The general-projection theorem gives only ordinary double-curve, triple-point and pinch-point singularities. Their displayed local equations have multiplicity at most three; see [Ciliberto–Flamini, Definition 2.1 and Theorem 2.5, pp. 2–3](https://arxiv.org/pdf/0811.0467#page=2).

The generic point of $E$ is unramified. Nor does another ramification sheet lie over the generic point of $B$: the incidence of $x\in E$, $z\in W\setminus E$, with $g(x)=g(z)$ and $z$ critical has dimension at most $2+3-3-1=1$, by (5). The analogous incidence with both points on $E$ is smaller. Therefore $b(B)=0$, and the actual canonical trace and boundary are

$$
g_*K_W=2B,
\qquad
\Lambda=\frac1e\Delta-\frac2eB,
\qquad
K_{\mathbf P^3}+\Lambda\sim_{\mathbf Q}0.
\tag{13}
$$

Since $4/49<1/6$, the proof of (10) also makes $(\mathbf P^3,4B/49)$ terminal. Applying (11) to $B$ gives $\deg(\chi_*B)\ge49$ for every Cremona map. In particular, no such map contracts $B$.

The valuation of $B$ consequently remains a prime in every $\mathbf P^3$ presentation of this fixed $K$, with ramification weight zero and canonical trace coefficient two. Its boundary coefficient stays $-2/e$. Thus no coordinate change of this field makes the trace boundary effective. This does not exclude a different rational target model that is not $\mathbf P^3$.

## An actual incomparable replacement field

The same original quintic has a finite linear projection

$$
f_0:X\longrightarrow\mathbf P^3
$$

from a point outside $X$. It has degree $5$, and $K_X=0$ gives weighted branch degree $20$. Put $K_0=f_0^*\mathbf C(\mathbf P^3)\subset F$. Then

$$
[F:K_0]=5,
\qquad \beta_{\min}(F/K_0)=20.
\tag{14}
$$

The two subfields are incomparable: $K\subset K_0$ would force $5\mid13377$, while $K_0\subset K$ would force $13377\mid5$. The improvement from (1) to (14) is an actual replacement of the embedded rational field, not a reparametrization of its target. Its construction uses the known quintic embedding; it is not a construction of a uniformly bounded polarization for an arbitrary strict Calabi–Yau threefold.

## Kodaira dimension zero alone cannot supply a branch bound

There is a stronger obstruction outside the strict class. For each $d\ge1$, choose an abelian surface $A_d$ with

$$
\operatorname{NS}(A_d)=\mathbf Z[L_d],
\qquad L_d^2=2d.
$$

[Chen, Theorem 1.1](https://arxiv.org/pdf/1902.05645#page=1) gives an actual rational map $A_d\dashrightarrow\mathbf P^2$ of degree at most four. Fix an elliptic curve $C$ with a degree-two map to $\mathbf P^1$. The abelian threefolds

$$
Z_d=A_d\times C
$$

therefore admit rational maps of degree at most eight to $\mathbf P^2\times\mathbf P^1$, hence to $\mathbf P^3$.

They are not birationally bounded. Rank one makes $A_d$ simple: an elliptic subcurve would have square zero, impossible in $\mathbf Z[L_d]$. Thus $\operatorname{Hom}(A_d,C)=0$. The see-saw description of a line bundle on a product gives

$$
\operatorname{NS}(Z_d)
=\mathbf Z[\operatorname{pr}_A^*L_d]
\oplus\mathbf Z[\operatorname{pr}_C^*P],
$$

where $P$ has degree one on $C$. Indeed, after removing the restrictions to both factors, a remaining line bundle would define a homomorphism $A_d\to\operatorname{Pic}^0(C)$, which vanishes. Every ample class has positive integral coefficients $a,b$, so

$$
\boxed{\operatorname{vol}(a\operatorname{pr}_A^*L_d+b\operatorname{pr}_C^*P)
=6da^2b\ge6d.}
\tag{15}
$$

For clarity, birational boundedness cannot evade (15) by choosing nonminimal models. Resolve a hypothetical finite-type bounding family over finitely many strata. The resulting smooth projective families have smooth proper relative Picard identity components of finite type; see [Kleiman, Proposition 5.20 and Remark 5.21](https://arxiv.org/pdf/math/0504020#page=47). After further finite stratification, generic polarizations spread to relatively ample line bundles. Taking their dual abelian schemes gives the Albanese families; relative projective duality is described in Remark 5.24 of the same source. Generic polarizations on these dual families spread in the same way, giving a uniform ample-volume bound. Albanese is a smooth birational invariant, and $\operatorname{Alb}(Z_d)=Z_d$. This contradicts (15).

Now fix any $D\ge8$ and any $B$. If every sufficiently large $Z_d$ admitted even one rational subfield of index at most $D$ with weighted branch degree at most $B$, the [bounded-cover proposition](rational-map-selection.md#bounded-branch-degree-is-sufficient) would make those $Z_d$ birationally bounded, a contradiction. More strongly, for fixed $D,B$, only bounded $d$ can admit such a presentation. Thus bounded degree and $K\sim0$ alone cannot force bounded optimized branch degree, even when the rational subfield may change within any fixed degree bound.

These $Z_d$ have $h^1(\mathcal O)=3$ and are outside the strict Calabi–Yau problem; their Hodge numbers are constant. This is a countermechanism to a Kodaira-dimension-only branch-selection argument, not to Hodge boundedness. For the strict residual, the sought uniform bound on selected branch degree remains open. The example (1) shows that neither descent to $4e$, ordinary maximal-singularity extraction, nor contraction of every negative trace prime within $\mathbf P^3$ is a universal intermediate step.
