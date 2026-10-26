# Small-ray contribution to a Chern-null face

Date: 2026-10-14. Status: new deduction, pending independent review. The result measures the extra numerical directions supplied by active small contractions. It does not require exceptional divisors to be nonnegative on small rays and does not give an absolute Picard-rank bound without controlling a Chern pairing.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with rational polyhedral nef cone, and put $n=\rho(X)$. Let $D$ be a nonzero rational nef divisor which is not semiample and satisfies

$$
D^3=c_2(X)D=0.
\tag{1}
$$

Let $G$ be the minimal nef face containing $D$, so $D\in\operatorname{relint}G$, and put

$$
W=\operatorname{span}G,\qquad m=\dim W,\qquad
\gamma=\overline{\operatorname{NE}}(X)\cap D^\perp,\qquad k=\dim\gamma=n-m.
\tag{2}
$$

Assume every extremal ray of $\gamma$ defines an actual primitive divisorial or small contraction. Write $E_1,\ldots,E_p$ for its distinct divisorial exceptional primes, and let $b$ count the primes supporting two divisorial rays. Let $V_{\mathrm{div}}$ and $V_{\mathrm{sm}}$ be the spans of its divisorial and small rays, respectively, and define the relative small-ray contribution by

$$
t_\gamma=\dim\frac{V_{\mathrm{div}}+V_{\mathrm{sm}}}{V_{\mathrm{div}}}.
\tag{3}
$$

In particular, $t_\gamma$ is at most the dimension of the span of the active small rays, and at most their number. Let $r=\operatorname{rank}q_D$, where $q_D(A,B)=DAB$.

**Theorem.** The active configuration satisfies

$$
\boxed{
\begin{aligned}
r&\le k-p+1\le b+t_\gamma+1 &&\text{if }\nu(D)=2,\\
r&\le k-p\le b+t_\gamma &&\text{if }\nu(D)=1.
\end{aligned}}
\tag{4}
$$

In numerical dimension one, $G$ is necessarily a ray, so $m=1$. In numerical dimension two, the theorem applies to a nef face of any dimension. Since $r\ge2$ in numerical dimension two and $r\ge1$ in numerical dimension one, the absence of a paired prime forces at least one independent active small direction in either case.

If $D$ spans an extremal nef ray and $p>0$, let $H$ be an integral ample divisor and put $c=c_2(X)H$. Then

$$
\boxed{n\le2c+b+t_\gamma\le4c-1+t_\gamma.}
\tag{5}
$$

For very ample $H$, the stronger bound is

$$
\boxed{n\le2c+t_\gamma-b.}
\tag{6}
$$

When $p=0$, there are no divisorial rays in $\gamma$ and the exact replacement is $n=1+t_\gamma$. Thus (5)–(6) also hold in that case whenever $c\ge1$.

## Restriction and independence

The Chern-localization proof in [chern-null-active-facet.md](chern-null-active-facet.md#chern-localization-on-a-nef-pullback) applies separately to every active divisorial contraction. It uses neither the absence of small rays nor extremality of $D$. It gives

$$
D|_{E_i}\equiv0,\qquad
U:=\operatorname{span}\{E_1,\ldots,E_p\}\subseteq\operatorname{rad}q_D.
\tag{7}
$$

For type II this follows directly from contraction to a point. For type III it is the positive codimension-two orbifold Chern correction at the centre curve. In particular, both divisorial rulings of a paired prime annihilate $D$ and are active.

Fix an ample $H$ and put $Q_H(A,B)=HAB$. The Hodge index theorem gives signature $(1,n-1)$ for $Q_H$. The exceptional-prime independence argument in [chern-null-active-facet.md](chern-null-active-facet.md#independent-exceptional-prime) consequently remains valid:

$$
\dim U=p;
\qquad D\notin U\quad\text{if }\nu(D)=1.
\tag{8}
$$

For completeness, in numerical dimension two, $Q_H$ is negative definite on $D^\perp$, which contains the $E_i$. Splitting a rational dependence into effective divisors $A,B$ with disjoint support would give $A^2H=ABH\ge0$, a contradiction. In numerical dimension one, the same space is negative semidefinite with radical $\mathbf RD$. A dependence among $D,E_1,\ldots,E_p$ would give a nonzero effective rational divisor numerically proportional to $D$. On a strict Calabi–Yau threefold, numerically trivial line bundles are torsion, so a multiple of $D$ would be linearly effective. Threefold log abundance would then make $D$ semiample, contrary to the hypothesis. This is an application of abundance to an effective boundary, not an assumption of nef abundance.

## Transversality to the nef face

The additional observation needed for a positive-dimensional nef face is

$$
\boxed{U\cap W=\{0\}.}
\tag{9}
$$

Indeed, take $A\in U\cap W$. Since $D$ lies in the relative interior of $G$, the classes $D\pm\varepsilon A$ are nef for sufficiently small $\varepsilon>0$. Restricting them to an active exceptional prime and using (7) shows that both $A|_{E_i}$ and $-A|_{E_i}$ are nef. Thus $A|_{E_i}\equiv0$ for every $i$. It follows that

$$
HAE_i=0\quad\text{for every }i,\qquad HA^2=0,\qquad HDA=0.
\tag{10}
$$

When $\nu(D)=2$, negative definiteness of $Q_H$ on $D^\perp$ gives $A=0$. When $\nu(D)=1$, its equality case gives $A\in\mathbf RD$, and (8) again gives $A=0$. No intersection sign on a small curve enters this argument.

Every class in $G$ is nonbig. To see this, for $L\in G$ choose a small $\varepsilon>0$ with $D-\varepsilon L\in G$. All these classes are nef, so $D^3\ge\varepsilon^3L^3\ge0$, and (1) gives $L^3=0$. Since a polynomial vanishing on the relative interior of $G$ vanishes on its linear span, the cubic vanishes identically on $W$. Its polarization gives

$$
q_D(W,W)=0.
\tag{11}
$$

If $\nu(D)=1$, the minimal face is a ray. Otherwise choose two nonproportional nonzero nef classes $L,M$ with $D=L+M$. The equality $HD^2=0$ and nonnegativity of each mixed nef intersection force $HL^2=HLM=HM^2=0$. The equality case in the Lorentzian Hodge index theorem then makes $L,M$ proportional, a contradiction.

## Hessian rank

The form $q_D$ has at most one positive eigenvalue, by taking the limit of the Hodge index forms associated with $D+\varepsilon H$. Since $q_D(H,H)=DH^2>0$, its nondegenerate quotient has signature $(1,r-1)$. A totally isotropic subspace of that quotient has dimension at most one.

Suppose first that $\nu(D)=2$. The image of $W$ in this quotient is nonzero: it contains $D$, and $q_D(D,H)=D^2H>0$. Equation (11) therefore implies

$$
\dim(W\cap\operatorname{rad}q_D)=m-1.
$$

By (7) and (9), this radical also contains an independent $p$-dimensional subspace $U$. Consequently

$$
n-r\ge p+m-1,\qquad r\le k-p+1.
\tag{12}
$$

If $\nu(D)=1$, then $m=1$, $W=\mathbf RD\subseteq\operatorname{rad}q_D$, and (8) gives

$$
n-r\ge p+1,\qquad r\le n-p-1=k-p.
\tag{13}
$$

A primitive type-II prime supports one divisorial ray, and a type-III prime supports at most two. This is the ambient curve-angle calculation of [Nikulin–Shokurov, Lemmas 1.2.3–1.2.4, p. 6](https://arxiv.org/pdf/alg-geom/9401010v2#page=6). As noted after (7), every divisorial ray supported by an active prime is active. Hence there are exactly $p+b$ active divisorial rays, and

$$
k=\dim V_{\mathrm{div}}+t_\gamma\le p+b+t_\gamma.
\tag{14}
$$

Combining (12)–(14) proves (4). The lower bounds on $r$ follow from $DH^2>0$ and, in numerical dimension two, the negative determinant of $q_D$ on $\langle D,H\rangle$.

## Fixed-Chern estimate

Now assume $D$ is extremal, so $k=n-1$. The estimate for intersecting null divisors in [intersecting-null-divisor-budget.md](intersecting-null-divisor-budget.md) applies to the primes in (7), regardless of the small rays. For $p>0$, it gives positive integral weights

$$
w_i=-HE_i^2,\qquad \mathcal W=\sum_iw_i<2c.
\tag{15}
$$

With only ampleness, $p\le\mathcal W\le2c-1$. Equations (14) and $b\le p$ then give

$$
n\le p+b+t_\gamma+1\le2c+b+t_\gamma\le4c-1+t_\gamma,
$$

which is (5).

If $H$ is very ample, every paired prime contributes weight at least three, while every other prime contributes at least one. The paired prime is an integral Gorenstein del Pezzo surface, and the weight estimate in [reduced-type-ii-budget.md](reduced-type-ii-budget.md#very-ample-weight) applies without normality. This is the scope needed after the 2026-10-27 correction to the active-facet normality claim. Therefore

$$
\mathcal W\ge p+2b\ge n-1-t_\gamma+b.
$$

Together with the strict integral inequality in (15), this proves (6). In particular, the very ample bound is $n\le2c+t_\gamma$ when $b=0$, and $n\le2c+t_\gamma-1$ when at least one paired prime occurs.

The strict Euler estimate $e(X)>-6c$ in [fixed-chern.md](fixed-chern.md), together with integrality of $e(X)/2$, also yields

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le7c+2t_\gamma-2b-1.}
\tag{16}
$$

For example, at very ample Chern degree $c=12$, these give $\rho\le24+t_\gamma$ and $h^{1,1}+h^{2,1}\le83+2t_\gamma$ when $b=0$. The presence of a paired prime improves the respective constants to $23$ and $81$.

## Small-ray obstruction

An effective sum of the active primes can be negative on a small ray only if a curve of that ray lies in one of those primes. Equation (7) then makes the small ray active. This localizes the failure of the earlier Perron–Frobenius nef construction, but does not remove it.

The separate incidence theorem in [small-ray-pf-incidence.md](small-ray-pf-incidence.md) proves that a small-negative exceptional prime must be an unpaired type-III prime of positive cube, and is disjoint from every paired prime. For a matrix indexed by globally unique exceptional primes, the number of irreducible Perron–Frobenius blocks obstructed by small rays is at most the dimension of the active small-ray span. That dimension can be larger than the relative contribution $t_\gamma$ in (3); the two bounds should not be conflated.

The present rank estimate does not run a divisor-directed minimal model program, whose effective divisor might be contracted entirely. It also does not replace $c_2(X)H$ by an absolute constant. What is established is a sign-independent quantitative extension of the active-face rank and fixed-Chern bounds, with the independent small directions displayed explicitly.
