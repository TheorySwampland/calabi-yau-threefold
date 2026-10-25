# Endpoint theta Petri quadratic closure

Date: 2026-10-25. Status: new closure of the remaining rank-eight endpoint branch, pending separate mathematical review. Actual quadratic normal generation of the theta characteristic gives $h^0(2E)\le9$ in each surviving gonality band. Uniform position for the birational residual image gives $h^0(2E)\ge119$. The contradiction excludes all three bands and places the entire theta family in the previously established rank-at-most-six closure.

## Result

Work in the established free birational nonfibred minimum-selector endpoint. Its smooth general double-hyperplane curve satisfies

$$
K_C=2A,\qquad d=\deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{1}
$$

The [endpoint projective-normality theorem](free-endpoint-projective-normality.md#result) gives the actual surjection

$$
\operatorname{Sym}^2H^0(A)\longrightarrow H^0(K_C).
\tag{2}
$$

For a gonality pencil $E$ of degree $k$, the [final gonality-band theorem](endpoint-theta-final-gonality-band.md#result) says that either its entire lifted theta family has rank at most six, or

$$
F=0,\qquad \varepsilon=0,\qquad
k=b+j\quad\text{with }j\in\{2,3,4\},\qquad k\text{ even}.
\tag{3}
$$

The second alternative is impossible. Consequently, for every gonality pencil, all lifted theta determinants have rank at most six. The accepted [full theta-family closure](endpoint-theta-rank-six-closure.md#result) therefore places this endpoint in a uniformly Hodge-bounded case.

The argument does not assume that the residual series is quadratically normal, that the gonality pencil is unique, or that any theta projection is an embedding. It uses the full-family conclusion in the cited closure theorem, rather than a single isolated low-rank relation.

## The small theta quotient

Suppose (3) holds. Put

$$
M=A-E,\qquad T=H^0(M),\qquad
n=h^0(M)=b+2-\frac k2,\qquad r=h^0(A-2E).
\tag{4}
$$

The [residual-birationality theorem](endpoint-theta-residual-birationality.md#result) makes $M$ basepoint-free and birational. Choose generators $f,g$ of $E$ and define

$$
Q_A=\frac{H^0(A)}{fT+gT}.
\tag{5}
$$

The basepoint-free pencil trick identifies the kernel of $H^0(E)\otimes T\to H^0(A)$ with $H^0(A-2E)$. Thus

$$
\dim Q_A=(b+2)-2n+r=j-2+r.
\tag{6}
$$

Gonality alone bounds $r$. Indeed,

$$
\deg(A-2E)=d-2k=k-3(j-2).
\tag{7}
$$

When $j=2$, this degree is $k$, so $r\le2$: three sections would leave a pencil of degree at most $k-1$ after subtracting one point. When $j=3$ or $4$, the degree is smaller than $k$, so $r\le1$. Therefore

| $j$ | Bound on $r$ | Bound on $\dim Q_A$ |
| --- | --- | --- |
| $2$ | $2$ | $2$ |
| $3$ | $1$ | $2$ |
| $4$ | $1$ | $3$ |

## The canonical pencil quotient

Write $t=h^0(2E)$ and consider the actual canonical multiplication quotient

$$
Q_K=
\frac{H^0(K_C)}{fH^0(K_C-E)+gH^0(K_C-E)}.
\tag{8}
$$

Riemann–Roch and $h^0(E)=2$ give

$$
h^0(K_C-E)=g-k+1,\qquad
h^0(K_C-2E)=g-1-2k+t.
$$

The pencil trick identifies the kernel of the multiplication defining (8) with $H^0(K_C-2E)$. Its image therefore has dimension $g+3-t$, and

$$
\dim Q_K=t-3.
\tag{9}
$$

Surjection (2) descends to a surjection

$$
\operatorname{Sym}^2Q_A\longrightarrow Q_K.
\tag{10}
$$

To check descent, multiply $ft\in fT$ by $a\in H^0(A)$. The result is $f(ta)$, and $ta\in H^0(A+M)=H^0(K_C-E)$, so its image in $Q_K$ is zero. The same holds with $g$. Thus the entire kernel of the quotient $\operatorname{Sym}^2H^0(A)\to\operatorname{Sym}^2Q_A$ maps to zero in $Q_K$, while surjectivity follows from (2).

Combining (6), (9), and (10) proves

$$
\boxed{h^0(2E)=t\le3+\binom{\dim Q_A+1}{2}\le9.}
\tag{11}
$$

For $j=2,3$ the sharper upper bound is six. No Petri tangent-space theorem or deformation argument is needed: (10) is a quotient of multiplication in the actual section ring of $C$.

## The residual quadratic lower bound

Let $B\subset\mathbf P^R$ be the integral residual image, where

$$
R=n-1=b+1-\frac k2,\qquad
D=\deg B=\deg M=3b+6-k.
\tag{12}
$$

The degree equality uses birationality of $M$. The curve is nondegenerate, and a general hyperplane section $\Gamma\subset\mathbf P^{R-1}$ consists of $D$ distinct points in linear general position. This is the characteristic-zero general-hyperplane uniform-position theorem, as used in [the general-star argument](endpoint-theta-general-star-rank-gap.md#common-zeros-of-a-general-residual-section); a primary reference is [Petrakiev, §2.1](https://arxiv.org/pdf/math/0604517#page=4).

Here $D-(2R-1)=b+5>0$, so

$$
h_\Gamma(2)\ge2R-1.
\tag{13}
$$

For an elementary verification, choose $2R-1$ of the points. For each selected point, partition the other $2R-2$ points into two sets of $R-1$ points. Linear general position provides a hyperplane through each set and avoiding the selected point. Their product is a quadric vanishing on every other selected point. Hence these points impose independent quadratic conditions.

Let $R_B$ be the homogeneous coordinate ring of $B$. Multiplication by a general hyperplane equation is injective. Its quotient surjects onto the saturated coordinate ring of $\Gamma$, so

$$
\dim(R_B)_2\ge\dim(R_B)_1+h_\Gamma(2)
\ge(R+1)+(2R-1)=3R.
\tag{14}
$$

Pullback of coordinate quadrics gives a subspace of $H^0(C,2M)$. Therefore $h^0(2M)\ge3R$. This inequality does not require quadratic normality or arithmetic Cohen–Macaulayness of the residual image.

Since $K_C-2M=2E$, Riemann–Roch now gives

$$
h^0(2M)-h^0(2E)=d-2k=2R+4-j.
\tag{15}
$$

Using (12) and (14) in (15), we obtain

$$
\boxed{h^0(2E)\ge R+j-4=\frac k2-3\ge119.}
\tag{16}
$$

The last inequality follows from $k\ge b+2\ge244$. It contradicts (11), excluding every value in (3).

## Full-family consequence

Fix any gonality pencil in the endpoint. If one of its lifted theta determinants had rank eight, the final gonality-band theorem would force (3), which has just been contradicted. Hence that pencil has no rank-eight determinant.

For each fixed nonzero first theta section, the accepted [rank-six-or-eight dichotomy](endpoint-theta-rank-eight-charge.md#rank-seven-charge-and-the-generic-rank-dichotomy) says that the maximal rank in its star is six or eight. With rank eight excluded, every member of every star has rank at most six. Thus the entire alternating theta family satisfies the hypothesis of the full-family closure theorem.

This conclusion does not require the extra selection of a general point in a dominating relative pencil component: the multiplication contradiction applies to every pencil in the proposed remaining band. It consequently preserves, and strengthens beyond, the conditional moving-gonality route. In particular, the large cokernel computed at the two-dimensional Artinian middle-piece boundary is not contradicted as a conditional calculation; the actual projectively normal endpoint curve cannot realize that boundary together with the remaining-band hypotheses.

The new result closes the rank-eight alternative in the stated endpoint by combining the existing band reduction with (11) and (16). It makes no independent claim that all earlier inputs to the global Hodge-bound program have been separately reviewed.
