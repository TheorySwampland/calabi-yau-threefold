# Endpoint theta quadratic-hull closure

Date: 2026-10-25. Status: a new complete exclusion of the three remaining theta curve bands, pending separate mathematical review. This proof uses the doubled gonality series and the quadratic hull of the residual image. The companion Petri-quotient proof gives a shorter, independent exclusion using actual quadratic normal generation. Combined with the accepted final-band reduction, either proof closes the established theta endpoint through its entire rank-at-most-six family.

## Result

Suppose a smooth endpoint curve has

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
$$

Let $E$ be a gonality pencil and assume it lies in one of the remaining bands:

$$
k=\deg E=b+j,\qquad j\in\{2,3,4\},\qquad k\text{ even},
$$

$$
F=\operatorname{Fix}|A-E|=0,\qquad
\varepsilon=2h^0(A-E)+k-2b-4=0.
\tag{1}
$$

The accepted residual theorem makes $M=A-E$ globally generated and birational. Then **no such curve and pencil exist**.

Consequently, on the established nonfibred minimum-selector threefold endpoint, the entire theta family of every gonality pencil has rank at most six. The accepted [full-family Hodge closure](endpoint-theta-rank-six-closure.md#result) therefore applies.

This conclusion uses the hypotheses of the established endpoint and its earlier reductions. It does not assert freeness or this endpoint reduction for an arbitrary Calabi–Yau threefold.

## The complete residual image

Write $B=C_M\subset\mathbf P^r$ for the image of the complete residual series. Its normalization is $C$, and

$$
r=h^0(M)-1=\frac b2+1-\frac j2,\qquad
D=\deg B=3b+6-k=4r+j+2,
$$

$$
g(C)=6r+3j+1,\qquad
k=2r+2j-2,\qquad r\ge120.
\tag{2}
$$

The finite birational normalization map gives an injection

$$
H^0(B,\mathcal O_B(1))\hookrightarrow H^0(C,M).
$$

The $r+1$ ambient linear sections already give the whole target, because the map was defined by the complete series. Therefore $B$ is linearly normal, even if it is singular:

$$
h^0(B,\mathcal O_B(1))=r+1,\qquad
H^1(\mathbf P^r,\mathcal I_B(1))=0.
\tag{3}
$$

No quadratic-normality assumption on $M$ follows from (3), and none will be used.

The [doubled-pencil theorem](endpoint-theta-double-pencil-section-bound.md#double-pencil-theorem) gives

$$
q:=h^0(C,2E)\le\frac k2=r+j-1.
\tag{4}
$$

Its hypotheses hold because $k\ge244$ is even and $g(C)=3k+7-3j\ge3k-5$. Briefly, a larger section space would first force $|2E|$ to be birational, by excluding degrees two through four using gonality of its normalized image. A general projection to $\mathbf P^{k/2}$ would then have degree $2k$ and genus above the third higher-Castelnuovo threshold, forcing gonality at most sixteen. The cited note contains that argument and its source conditions.

Since $K_C-2M=2E$, Riemann–Roch and (2)–(4) give

$$
h^0(C,2M)=2D+1-g(C)+q
=2r-j+4+q\le3r+3.
\tag{5}
$$

This bounds the complete section space. The coordinate quadratic Hilbert function $h_B(2)$ is only its image subspace, so

$$
h_B(2)\le h^0(C,2M)\le3r+3.
\tag{6}
$$

## The general point section

Let $H\subset\mathbf P^r$ be a general hyperplane, and put $\Gamma=B\cap H$. It consists of $D$ distinct smooth points and is in symmetric position; see [Petrakiev, *A step in Castelnuovo theory via Gröbner bases*, §2.1](https://arxiv.org/pdf/math/0604517#page=4). In particular it is in uniform and linear general position.

The hyperplane restriction sequence and (3) give an isomorphism

$$
H^0(\mathbf P^r,\mathcal I_B(2))
\xrightarrow{\;\sim\;}
H^0(H,\mathcal I_{\Gamma,H}(2)).
\tag{7}
$$

Its kernel is $H^0(\mathcal I_B(1))=0$, and its cokernel vanishes by $H^1(\mathcal I_B(1))=0$. Thus the exact coordinate Hilbert relation is

$$
h_\Gamma(2)=h_B(2)-(r+1)\le2r+2.
\tag{8}
$$

The standard uniform-position lower bound is $h_\Gamma(2)\ge2r-1$. Hence there are four possibilities:

| $h_\Gamma(2)$ | Containing integral curve $\Delta_H\subset H$ | Source |
| --- | --- | --- |
| $2r-1$ | degree $r-1$ | Castelnuovo lemma |
| $2r$ | degree $r$ | Eisenbud–Harris lemma |
| $2r+1$ | degree at most $r+1$ | Petrakiev, Theorem 2.17(a) |
| $2r+2$ | degree at most $r+2$ | Petrakiev, Theorem 2.17(b) |

The statements appear together in [Petrakiev, Lemmas 2.3 and 2.6 and Theorem 2.17](https://arxiv.org/pdf/math/0604517#page=7). The required point-number thresholds all follow from

$$
D=4r+j+2\ge2r+7,\qquad r\ge120.
\tag{9}
$$

The point hypothesis for the last two cases is symmetric position, which was retained above. In each case the containing curve is an actual irreducible component of the common quadratic base locus, not merely a curve contained in it. This follows from [Petrakiev, Remark 2.11 and Corollary 3.12](https://arxiv.org/pdf/math/0604517#page=13), since

$$
\deg\Delta_H\le r+2<\frac D2.
\tag{10}
$$

Thus, for every sufficiently general $H$, the scheme cut out by all quadrics through $\Gamma$ has a one-dimensional irreducible component $\Delta_H$ containing all of $\Gamma$ and of degree at most $r+2$.

## The fixed quadratic hull supplies a global surface

Let

$$
\mathcal B=\operatorname{Bs}|\mathcal I_B(2)|\subset\mathbf P^r
\tag{11}
$$

be the fixed quadratic base scheme of the residual image. Equation (7) identifies its hyperplane section with the quadratic base scheme of the point section:

$$
\mathcal B\cap H=\operatorname{Bs}|\mathcal I_{\Gamma,H}(2)|.
\tag{12}
$$

We explain why this yields a global surface containing $B$. There are finitely many irreducible components of the underlying reduced scheme of $\mathcal B$. Choose $H$ generally enough for Bertini on all their positive-dimensional components. A curve that is an irreducible component of $\mathcal B\cap H$ must then be the general hyperplane section of a two-dimensional component of $\mathcal B$. A component of dimension one contributes only points, while the section of a higher-dimensional component cannot have that curve as a maximal irreducible component.

Therefore each $\Delta_H$ is $S_i\cap H$ for one of the finitely many integral surface components $S_i$ of $\mathcal B$, and

$$
\deg S_i=\deg\Delta_H\le r+2.
\tag{13}
$$

Suppose $B$ were contained in none of these surface components of degree at most $r+2$. Their union would meet the integral curve $B$ in a finite set. A further general choice of $H$ avoids that finite set. But then $\Gamma=B\cap H$ would be disjoint from every such $S_i$, contradicting $\Gamma\subset\Delta_H=S_i\cap H$.

Hence an integral surface $S$ exists with

$$
B\subset S\subset\mathbf P^r,\qquad
r-1\le\deg S\le r+2.
\tag{14}
$$

It is nondegenerate because it contains $B$. This is the component-lifting mechanism in [Petrakiev's proof of Theorem 2.16, p. 8](https://arxiv.org/pdf/math/0604517#page=8); the fixed-component argument above makes explicit why a single finite hyperplane section alone would not suffice.

## The gonality contradiction

The [sectional-genus-three extension of the ruling theorem](endpoint-theta-double-pencil-section-bound.md#one-higher-surface-degree) applies to (14), since $r\ge120$ and $D=4r+j+2\le4r+6$. It gives

$$
k=\operatorname{gon}(C)\le24.
\tag{15}
$$

That theorem permits nonnormal surfaces. A general section of $S$ has arithmetic genus at most three; its singular-point deficit bounds every one-dimensional singular locus component by degree three, so $B$ lifts birationally to a resolution. After contracting hyperplane-null $(-1)$-curves, adjunction gives a ruled surface whose hyperplane bundle has fibre degree one and whose base has genus at most three. The residual curve has ruling degree at most eight by adjunction and Riemann–Hurwitz, proving (15).

Equation (15) contradicts $k=b+j\ge244$. This excludes all three bands in (1).

## Exact endpoint consequence

The accepted [final-band theorem](endpoint-theta-final-gonality-band.md#result) applies to any gonality pencil of the endpoint curve. It says either that its entire lifted theta family has rank at most six, or that the pencil satisfies (1). The second alternative has now been excluded. Hence the first holds for every such pencil, and the accepted full-family Hodge closure applies.

The [Petri quadratic-quotient proof](endpoint-theta-petri-quadratic-closure.md) gives a shorter independent contradiction: the same doubled-pencil section count is at least $119$ from the residual quadratic Hilbert function, but at most $9$ from quadratic normal generation of $A$ and two pencil quotients. That proof uses actual section multiplication and does not require a selected relative-Hurwitz component.

Neither proof establishes the previously sought rank bound for arbitrary formal conormal pairs or arbitrary abstract Artinian modules. They instead exclude the remaining actual curve configurations, which is sufficient for the endpoint theorem.

