# Steiner higher-corank obstruction

Date: 2026-10-14. Status: pending independent review. This is a nonsplit corank-five construction in $\mathbf P^{13}$, separate from the signed split-matrix class and the codimension-three Tonoli construction. The elementary Chern-character and surface argument bounds the parameter; a Chern insertion calculation excludes every remaining positive parameter.

## Statement

Let $b\ge0$, and suppose that a matrix of linear forms gives a surjective bundle map on $\mathbf P^{13}$,

$$
0\longrightarrow E_b\longrightarrow
\mathcal O^{\oplus(3b+7)}
\xrightarrow{M}\mathcal O(1)^{\oplus b}
\longrightarrow0.
\tag{1}
$$

Thus $E_b$ is locally free of rank $2b+7$. Choose any section

$$
A\in H^0\bigl(\mathbf P^{13},\bigwedge^2E_b(1)\bigr)
$$

and let

$$
X=D_{2b+2}(A)
$$

be its entire corank-at-least-five Pfaffian scheme. Assume that $X$ is a smooth connected strict Calabi–Yau threefold of expected codimension ten.

**Theorem.** Such a presentation satisfies

$$
\boxed{b=0.}
\tag{2}
$$

Consequently $X$ is a smooth codimension-seven linear section of $\operatorname{Gr}(2,7)$. Without assuming linear normality or imposing any Picard-rank condition, one has

$$
\boxed{(H^3,h^{1,1},h^{2,1})=(42,1,50).}
\tag{3}
$$

Thus every positive Steiner parameter fails to produce a smooth strict Calabi–Yau member under these hypotheses. The proof below retains two independent preliminary obstructions: the elementary bound $b\le7$ for arbitrary Picard rank, and an exclusion of every positive parameter when $\rho(X)=1$ that does not use the Chern insertion formula.

## Local-freeness constraint

From (1),

$$
c(E_b)=(1+H)^{-b},
\qquad H=c_1(\mathcal O_{\mathbf P^{13}}(1)).
$$

For $b=1$, the rank is nine but $c_{10}(E_b)=H^{10}\ne0$. For $b=2$, the rank is eleven but $c_{12}(E_b)=13H^{12}\ne0$. Both contradict the vanishing of Chern classes above the rank. Hence no globally surjective map (1) exists for $b=1,2$.

This is a bundle obstruction, before any choice of alternating section. For $b\ge3$ this particular rank obstruction disappears. The later argument excludes a smooth strict Calabi–Yau expected-rank locus even when the bundle exists.

## Degree

Use the formal half twist

$$
V=E_b\otimes\mathcal O(1/2).
$$

This notation refers only to rational Chern roots; it does not assert the existence of a square root of $\mathcal O(1)$. It converts the form into the formally untwisted alternating map $V^*\to V$. From (1),

$$
c(V)=\frac{(1+H/2)^{3b+7}}{(1+3H/2)^b},
\qquad
\operatorname{ch}(V)=(3b+7)e^{H/2}-be^{3H/2}.
\tag{4}
$$

The skew-symmetric degeneracy-locus formula gives

$$
[X]=s_{(4,3,2,1)}(V).
\tag{5}
$$

The staircase Schur-class formula is stated in [Promtapan–Rimányi, §1.1](https://arxiv.org/pdf/1908.07373#page=1); the twisting convention follows by replacing each Chern root by its half-twist. It applies here because smoothness and expected codimension give transversality to the rank-$2b+2$ stratum, and lower rank would make all first derivatives of the defining Pfaffians vanish.

For an explicit polynomial evaluation, write $c_i(V)=C_iH^i$, with $C_0=1$ and $C_i=0$ for $i<0$. Put

$$
p_j=\frac{3b+7-3^jb}{2^j},
\qquad
iC_i=\sum_{j=1}^i(-1)^{j-1}p_jC_{i-j}.
$$

Then (5) is the determinant

$$
d(b):=H^3|_X=
\det\begin{pmatrix}
C_4&C_5&C_6&C_7\\
C_2&C_3&C_4&C_5\\
1&C_1&C_2&C_3\\
0&0&1&C_1
\end{pmatrix}
=\boxed{\frac{(b+2)(7b^2+17b+42)}2}.
\tag{6}
$$

In particular,

$$
\begin{array}{c|rrrrrrrrr}
b&0&1&2&3&4&5&6&7&8\\
\hline
d(b)&42&99&208&390&666&1057&1584&2268&3130.
\end{array}
$$

Formula (6), including its positive cubic growth, is a consequence of an actual expected-rank locus, not a formal Calabi–Yau degree assignment.

## Normal-bundle identity

The matrix has rank exactly $2b+2$ along $X$. Let $F$ be the dual of the rank-five kernel of the formal map $V^*|_X\to V|_X$. Its quotient has a nondegenerate alternating form, hence is formally self-dual. In rational $K$-theory this gives

$$
\operatorname{ch}_{2j+1}(F)=\operatorname{ch}_{2j+1}(V|_X).
$$

In particular, (4) yields

$$
c_1(F)=\frac72H,
\qquad
\operatorname{ch}_3(F)=\frac{7-24b}{48}H^3.
\tag{7}
$$

The Schur-complement description of a smooth alternating rank locus identifies

$$
N_{X/\mathbf P^{13}}\simeq\bigwedge^2F.
$$

Although $F$ uses formal half twists, $\bigwedge^2F$ is the actual normal bundle: for the untwisted kernel $K\subset E_b^*$ it is $\bigwedge^2K^*(1)$. For a rank-five bundle the exterior-square Chern-character identities are

$$
\begin{aligned}
\operatorname{ch}_2(\bigwedge^2F)
&=3\operatorname{ch}_2(F)+\frac12c_1(F)^2,\\
\operatorname{ch}_3(\bigwedge^2F)
&=\operatorname{ch}_3(F)+c_1(F)\operatorname{ch}_2(F).
\end{aligned}
\tag{8}
$$

Since $c_1(X)=0$, the tangent-normal sequence and the Euler sequence give

$$
\operatorname{ch}_2(N)=7H^2+c_2(X),
\qquad
\operatorname{ch}_3(N)=\frac73H^3-\frac12c_3(X).
$$

Combining these identities with (7)–(8) gives

$$
\operatorname{ch}_2(F)=\frac7{24}H^2+\frac13c_2(X),
\qquad
\boxed{e(X)=\frac{(7+3b)d-7c_2(X)H}{3}.}
\tag{9}
$$

Write $\ell=h^0(X,\mathcal O_X(1))$, allowing $\ell>14$. Kodaira vanishing and Riemann–Roch give

$$
12\ell=2d+c_2(X)H.
$$

Thus (9) becomes the key identity

$$
\boxed{e(X)=(b+7)d-28\ell.}
\tag{10}
$$

No arithmetically Cohen–Macaulay or linear-normality hypothesis has entered this calculation.

## Canonical-surface constraint

Let $S\in|H|$ be a smooth hyperplane section. Adjunction gives $K_S=H|_S$, so its complete canonical system is very ample. The restriction sequence and the strict Calabi–Yau vanishings give

$$
p_g(S)=\ell-1,
\qquad q(S)=0,
\qquad \chi(\mathcal O_S)=\ell,
\qquad K_S^2=d.
$$

Castelnuovo's inequality for a surface with birational canonical map therefore gives

$$
\boxed{d\ge3\ell-10.}
\tag{11}
$$

The precise hypothesis and inequality $K_S^2\ge3p_g(S)-7$ are recalled in [Bauer–Catanese, Introduction](https://ems.press/content/serial-article-files/43159?nt=1). Here the canonical map is an embedding, so no birationality condition is missing.

Noether's formula and Hodge decomposition on $S$ give

$$
h^{1,1}(S)=10\ell-d.
$$

Weak Lefschetz injects $H^2(X,\mathbf C)$ into $H^2(S,\mathbf C)$ compatibly with Hodge structures. Hence

$$
h^{1,1}(X)\le10\ell-d,
\qquad
e(X)=2(h^{1,1}(X)-h^{2,1}(X))\le20\ell-2d.
$$

Using (10) and then (11),

$$
(b+9)d\le48\ell\le16d+160,
\qquad
\boxed{(b-7)d\le160.}
\tag{12}
$$

The degree polynomial (6) is increasing for $b\ge0$. At $b=8$ it is already $3130$, so (12) excludes every $b\ge8$. Together with the local-freeness obstruction, this proves the preliminary restriction

$$
b\in\{0,3,4,5,6,7\}.
$$

This restriction is independent of the Chern insertion calculation below.

For bounded $b$, both $M$ and $A$ range over finite-type parameter spaces. Concretely, $A$ maps to a skew matrix $P$ of linear forms in $\bigwedge^2\mathcal O^{3b+7}(1)$, and membership in $\bigwedge^2E_b(1)$ is the polynomial condition $MP=0$. The surjectivity of $M$ and the smooth expected-dimension condition define open conditions after the usual flattening stratification. The resulting projective families are bounded. In particular only finitely many Hodge diamonds occur.

## Picard-rank-one consequence

This section proves the Picard-rank-one case without using the Chern insertion calculation.

If $\rho(X)=h^{1,1}(X)=1$, then $e(X)\le2$. Equations (10)–(11) give the stronger inequality

$$
(b+7)d-\frac{28(d+10)}3\le2,
\qquad
\boxed{(3b-7)d\le286.}
\tag{13}
$$

Every $b\ge3$ has $3b-7\ge2$ and $d\ge390$, contradicting (13). The parameters $b=1,2$ do not give a bundle. Therefore $b=0$.

Now $E_0=\mathcal O^7$, and $A$ is a $7\times7$ alternating matrix of linear forms. Its common zero would be a rank-zero singular point of $X$, so its entries define a linear embedding $\mathbf P^{13}\hookrightarrow\mathbf P(\bigwedge^2\mathbf C^7)=\mathbf P^{20}$. The rank-at-most-two locus is $\operatorname{Gr}(2,7)$ in its Plücker embedding. Thus $X$ is its codimension-seven linear section. Lefschetz and the standard Chern computation give $h^{1,1}=1$ and $e=-98$, hence $h^{2,1}=50$; the computation is also recorded in [nonnegative-matrix-bound.md](nonnegative-matrix-bound.md).

## Chern insertion

We now exclude the remaining parameters without assuming $\rho(X)=1$. The additional input is [Pragacz, *Enumerative geometry of degeneracy loci*, Proposition 7.8(ii), p. 445](https://www.numdam.org/article/ASENS_1988_4_21_3_413_0.pdf#page=34). For an untwisted alternating map $V^*\to V$ with constant rank $r$ along its smooth expected-rank locus $i:X\hookrightarrow Y$, put $q=\operatorname{rk}V-r$ and let $C$ be its rank-$q$ cokernel. The proposition gives

$$
i_*\bigl(s_I(C)\,i^*\alpha\bigr)
=P_{\rho_{q-1}+I}(V)\,\alpha,
\qquad \rho_{q-1}=(q-1,q-2,\ldots,1),
\tag{14}
$$

for partitions $I$ with length at most $q$ and weight at most $\dim X$, and for an ambient class $\alpha$ of the complementary degree. Here $P_\lambda$ denotes a Schur $P$-polynomial, not an ordinary Schur polynomial.

There are two hypothesis points in applying (14). First, the source assumes transversality to all rank strata and absence of lower-rank points. Our smooth expected-codimension hypothesis gives absence of rank below $r=2b+2$ and transversality along $X$. In local Schur-complement coordinates near $X$, the ten entries of the residual alternating $5\times5$ matrix form a submersion. Thus the map is transverse to the nearby higher-rank strata as well. Transversality at higher-rank points farther from $X$ is unnecessary for the resulting identity: equivalently, one can make a sufficiently small smooth alternating perturbation supported outside a neighborhood of the compact set $X$. Relative transversality makes the map transverse to the remaining strata. The positive distance from the rank-at-most-$r$ locus on the compact complement ensures that no new points of $X$ appear. The bundle, $X$, and its cokernel are unchanged, so the source's proposition applies. This is also the local regular-section hypothesis used by its Grassmann-bundle proof.

Second, $V=E_b(1/2)$ is a formal half twist. Formula (14) is a universal rational characteristic-class identity, whose twisted version replaces each root of $E_b$ with that root plus $H/2$. There is an explicit reduction to actual bundles here. Choose projective coordinates generally so that $X$ is transverse to every coordinate-hyperplane stratum, and let $f:\mathbf P^{13}\to\mathbf P^{13}$ square those coordinates. This finite flat map has $f^*\mathcal O(1)=\mathcal O(2)$, its inverse image $X'$ is smooth, and the pulled-back formal bundles $V'=f^*E_b\otimes\mathcal O(1)$ and $F'=f^*K^*\otimes\mathcal O(1)$ are actual bundles. Apply the untwisted identity to $X'$. Flat base change for the pushforward and injectivity of $f^*$ on rational cohomology descend the result to (14) with the formal half twist. Thus no square root line bundle on the original $\mathbf P^{13}$ is assumed.

The cokernel convention agrees with the bundle $F$ in (7). In actual bundles, write $K=\ker(E_b^*|_X\to E_b(1)|_X)$. Skew symmetry identifies the cokernel of this map with $K^*(1)$. After the formal twist by $-1/2$, the cokernel of $V^*|_X\to V|_X$ is therefore

$$
C=K^*(1/2)=F.
$$

In particular, the insertion uses the cokernel itself, which is the dual of the formal kernel.

Since $q=5$ and $p_2(F)=s_{(2)}(F)-s_{(1,1)}(F)$, formula (14), with $\alpha=H$, gives

$$
\int_X H\,p_2(F)
=\int_{\mathbf P^{13}}H\left(
P_{(6,3,2,1)}(V)-P_{(5,4,2,1)}(V)
\right).
\tag{15}
$$

Here $p_2(F)=2\operatorname{ch}_2(F)$, and both Schur $P$-classes on the right have codimension twelve.

For a reproducible evaluation, suppress the powers of $H$ and use the power-sum coefficients already defined after (5):

$$
p_j=\frac{3b+7-3^jb}{2^j}.
$$

Define $q_0=1$ and, for $n\ge1$,

$$
\sum_{n\ge0}q_nz^n
=\exp\left(2\sum_{\substack{j\ge1\\j\text{ odd}}}
\frac{p_jz^j}{j}\right),
\qquad
nq_n=2\sum_{\substack{1\le j\le n\\j\text{ odd}}}p_jq_{n-j}.
\tag{16}
$$

For $r>s\ge0$ set

$$
q_{r,s}=q_rq_s+2\sum_{j=1}^s(-1)^j q_{r+j}q_{s-j}.
$$

For a strict partition of length four, its Schur $P$-polynomial is

$$
P_{(r,s,t,u)}
=\frac{q_{r,s}q_{t,u}-q_{r,t}q_{s,u}+q_{r,u}q_{s,t}}{16}.
\tag{17}
$$

These are the Schur $Q$-Pfaffian definition and the normalization $P_\lambda=2^{-\ell(\lambda)}Q_\lambda$ from the same source, Section 1. Computing (16) only through $q_9$ suffices for both terms in (15). It gives

$$
\begin{aligned}
P_{(6,3,2,1)}(V)/H^{12}
&=-\frac{(b+2)(8b^3-723b^2-1325b-3570)}{24},\\
P_{(5,4,2,1)}(V)/H^{12}
&=\frac{(b+2)(4b^3+153b^2+587b+1302)}{12}.
\end{aligned}
$$

Consequently

$$
\int_X H\,p_2(F)
=-\frac{(b+2)(16b^3-417b^2-151b-966)}{24}.
\tag{18}
$$

Equation (9) can be rewritten as $c_2(X)=\tfrac32p_2(F)-\tfrac78H^2$. Combining (6), (18), and Riemann–Roch determines both previously unknown numbers:

$$
\boxed{c_2(X)H=-(b+2)(b^3-23b^2-2b-42),}
\tag{19}
$$

$$
\boxed{\ell=h^0(X,H)
=-\frac{(b+2)(b^3-30b^2-19b-84)}{12}.}
\tag{20}
$$

Kodaira vanishing is what identifies the Riemann–Roch value with $h^0(X,H)$. Thus (20) computes the complete linear system even when the displayed embedding has only fourteen coordinate sections.

The elementary obstruction has already reduced the positive parameters to $3\le b\le7$. For each of them, (20) contradicts the canonical-surface inequality (11):

| $b$ | $d$ | $\ell$ from (20) | Castelnuovo upper bound $\lfloor(d+10)/3\rfloor$ |
| --- | --- | --- | --- |
| 3 | 390 | 160 | 133 |
| 4 | 666 | 288 | 225 |
| 5 | 1057 | 469 | 355 |
| 6 | 1584 | 708 | 531 |
| 7 | 2268 | 1008 | 759 |

Equivalently, the difference that must be nonnegative in (11) factors as

$$
d+10-3\ell
=10+\frac{b(b+2)(b-1)(b-15)}4.
\tag{21}
$$

It is negative for every $2\le b\le7$. Therefore no positive $b$ survives. This proves (2) for every Picard rank. The identification of the $b=0$ locus as a Grassmannian linear section above then gives (3). As a numerical check on the insertion formula, $b=0$ gives $c_2(X)H=84$ and $\ell=14$, the values for that section.

## Scope

This theorem treats a precise higher-corank analogue of Tonoli's negative Steiner kernel. It assumes a locally free kernel on all of $\mathbf P^{13}$ and the entire smooth expected-rank locus. Every positive parameter is excluded under those hypotheses, and the unique surviving format is the Grassmannian linear section.

The unrestricted nonsplit problem still allows other resolutions of the presenting bundle and unbounded degree-one normality defect. The more general conditional reduction is in [nonsplit-pfaffian-cohomology-bound.md](nonsplit-pfaffian-cohomology-bound.md). In the present format, the Chern insertion computes the defect rather than assuming a bound: the forced value of $h^0(X,H)$ is incompatible with a smooth canonical hyperplane section for each remaining positive parameter.
