# Boundedness for ample bundle presentations of arbitrary rank

Date: 2026-10-14. Status: synthesis of the complete internal deductions linked below, pending independent review. The new step is the exclusion of the degree-two section-zero configuration. The resulting boundedness statement concerns the specified presentation class, not arbitrary Calabi–Yau threefolds.

## Statement

Consider smooth strict Calabi–Yau threefolds $X$ that are the entire zero scheme of a regular section of an ample vector bundle $E$ on a smooth connected complex projective variety $Y$, with

$$
\operatorname{rk}E=r\ge1,\qquad \dim Y=r+3.
$$

There is no bound on $r$, and no splitting or global-generation hypothesis. Combining the established branch reductions with the new singular-fiber exclusion proves that this class is algebraically bounded. In particular, only finitely many Hodge vectors occur.

Here is a uniform polarization formulation. For $4\le j\le24$, let $V_j$ be an upper bound for the anticanonical volume of a smooth Fano $j$-fold, and put

$$
C=\max\{124,V_4,V_5,\ldots,V_{24}\}.
\tag{1}
$$

Every such $X$ has an ample Cartier line bundle $L_X$ satisfying

$$
0<L_X^3\le C.
\tag{2}
$$

The previously established polarization criterion makes $8L_X$ very ample. Consequently one may use the coarse symbolic bound

$$
h^{1,1}(X)+h^{2,1}(X)\le19456C.
\tag{3}
$$

No numerical values of the Fano volume bounds $V_j$ are extracted here. Their finiteness follows from [Birkar's boundedness theorem, Theorem 1.1](https://arxiv.org/pdf/1609.05543), with dimension $j$, boundary zero, and $\epsilon=1$. The established sharp restriction $h^{1,1}(X)\le16$ remains available from [the Picard-bound note](ample-bundle-picard-bound.md).

## New exclusion

The previous [section-zero reduction](ample-bundle-excess-two-section-zero-residual.md) left exactly the following high-dimensional configuration in the higher-degree excess-two branch:

$$
\begin{gathered}
n=r+3\ge11\text{ odd},\qquad \operatorname{Pic}(Y)=\mathbf Z[H],\qquad
-K_Y=\frac{n-1}{2}H,\qquad \iota_Y=n-1,\\
H\cdot C=2,\qquad
E|_C=\mathcal O(2)^2\oplus\mathcal O(1)^{r-2}
\quad\text{for a general minimal free curve }C.
\end{gathered}
\tag{4}
$$

On $p:P=\mathbf P_Y(E)\to Y$, the semiample class $D=2\xi-p^*H$ supports a divisorial second contraction $\varphi$. Its prime exceptional divisor is

$$
A=(t=0)\in|\xi-p^*H|,\qquad
0\ne t\in H^0(Y,E(-H)),\qquad
3\le\dim Z(t)\le n-2.
\tag{5}
$$

The new argument eliminates (4)–(5), including singular exceptional fibers and nonreduced zero schemes. Its three steps are recorded in full in the linked proof notes.

* Let $F$ be a general fiber of $A\to B=\varphi(A)$, of dimension $m\in\{r,r+1,r+2\}$. A curve $\Gamma\subset Z(t)$ gives $\mathbf P_\Gamma(E|_\Gamma)\subset A$. Its normalized tautological divisor has

    $$
    \int_{\mathbf P_\Gamma(E|_\Gamma)}D^r=2^rH\cdot\Gamma>0.
    $$

    If $m=r+2$, the morphism would have image in $B$ of dimension $r-1$, forcing this intersection to vanish. Thus $m\le r+1$. At $m=r+1$, the same numerical-dimension argument over an $(r+1)$-dimensional component of $Z(t)$ contradicts the rank-$r$ Chern recurrence. Hence $\dim Z(t)\le r$, and the Cartier divisor $A$ is normal. These are the two propositions of [the zero-locus fiber bound](excess-two-zero-locus-fiber-bound.md).

* The remaining fiber is projective space when $m=r$, or a normal quadric when $m=r+1$. This can be obtained from the precise maximal-length and submaximal-length contraction theorems used in [the singular-fiber exclusion](excess-two-singular-fiber-exclusion.md). The alternative [fiber-polarization calculation](excess-two-divisorial-fiber-polarization.md) gives the same models from relative generation, adjunction, and a Hilbert-polynomial calculation. Its vanishing and dualizing inputs are the relative Kawamata–Viehweg and Grauert–Riemenschneider argument in [the normalization note](ample-bundle-del-pezzo-fiber-normalization.md); that argument uses $-K_P=r\xi$ and $-A\equiv_\varphi\xi$, and applies with either remaining value of $m$.

* On such a finite fiber model, the Euler sequence supplies a nef bundle $G$ of rank $r-1$ and first Chern class $2h$, together with a nonzero section of $G(-1)$. This extra section sharply filters [Ohno's smooth-quadric classification, Theorems 1.1 and 2.3](https://arxiv.org/pdf/2312.09470). The sole surviving mixed spinor types on $Q^3$ and $Q^4$ have second Chern class outside $hH^2(Q,\mathbf Z)$. A locally free extension over even a one-point cone would force its second Chern class into that subgroup, by the integral projective-bundle formula on the vertex blowup. The other surviving presentations lift through successive, possibly singular, quadric hyperplanes. Rank excludes the nonsplit presentation. For either resulting split bundle, the divisor induced by $t$ has a component on which the normalized tautological class is big, with dimension larger than $\dim B$. This contradicts its image lying in $B$. The complete source, lifting, and dimension arguments are in [the singular-fiber exclusion](excess-two-singular-fiber-exclusion.md).

Thus no general-fiber dimension is possible. This exclusion uses the actual locally free bundle on an exceptional fiber. It does not extend a vector-bundle quotient of $E$ across $Z(t)$, identify the Fano index with the pseudoindex, or require the zero scheme to be reduced.

The parallel [zero-scheme singularity restriction](ample-bundle-section-zero-singularity.md) and [local jumping-curve model](jumping-curve-local-nonreduced-model.md) are independent observations. They are not additional hypotheses needed for this closure.

## Exhaustion of the presentation class

The [ample-bundle adjunction and Lefschetz argument](ample-bundle-zero-locus-bound.md) first gives

$$
Y\text{ smooth Fano},\qquad \det E=-K_Y.
$$

If $n\le24$, then $r\le21$, and that same bounded-rank theorem gives (2) with $L_X=(-K_Y)|_X$ and $L_X^3\le V_n$.

Assume henceforth $n\ge25$. The [pseudoindex and Picard-number reduction](ample-bundle-picard-bound.md) gives $\rho(Y)=1$. Let $\ell$ be the minimum anticanonical degree of a free rational curve. The [minimal-length reduction](ample-bundle-minimal-length-reduction.md) gives

$$
r\le\ell\le n+1,
$$

and proves that $\ell\ge n$ forces $Y$ to be projective space or a smooth quadric. The [minimal-lift comparison](ample-bundle-minimal-lift-comparison.md) supplies the normalized nefness used in the other branches. The exhaustive possibilities are as follows.

| Branch | Established reduction | Ample polarization cube on the original $X$ |
| --- | --- | --- |
| $Y=\mathbf P^n$ | The bundle splits; linear equations remove the redundant ambient dimension, giving one of the five projective complete-intersection types. | $L_X^3\le16$. |
| $Y=Q^n$ | The normalized bundle is nef; its Chern class reduces to that of a bundle of rank at most three. | $L_X^3\le26$. |
| $\ell=r$ | $E=L^{\oplus r}$; the original zero locus is anticanonical in a smooth Fano fourfold. | $L_X^3\le V_4$. |
| $\ell=r+1$ | At $n\ge25$, the exceptional-degree argument forces $E=M^2\oplus M^{r-1}$; the Mukai reduction bounds every original zero locus. | $L_X^3\le V_4/8$. |
| $\ell=r+2$ | The higher-degree branch is excluded by the new argument above, so the primitive minimal-curve degree is one. The comparison therefore makes $E(-M)$ nef, with $-K_Y=(n-1)M$. | $L_X^3\le124$. |

The corresponding complete arguments are [projective splitting](projective-ample-bundle-splitting.md), [the quadric degree bound](quadric-ample-bundle-degree-bound.md), [the equality-length reduction](ample-bundle-minimal-length-reduction.md), [the excess-one polarized-plane reduction](ample-bundle-del-pezzo-plane.md) together with [the split Mukai volume bound](mukai-split-bundle-rank-reduction.md), and [the normalized del Pezzo bundle bound](del-pezzo-nef-excess-two-bound.md). The previously established fiber-type and small-contraction exclusions are included in the dependency chain of the section-zero reduction; the new argument closes its final divisorial alternative.

Every number in the last column is at most (1), proving (2). The argument bounds the original threefolds, not only specially chosen representatives with the same Hodge numbers.

## Algebraic boundedness and limit

Put $J=8L_X$ and $d=J^3\le512C$. The established very-ampleness and first-jet estimates in [the polarization bound](polarized-bound.md) give

$$
c_2(X)J\le10d.
$$

Kodaira vanishing and Riemann–Roch give

$$
h^0(X,J)=\frac d6+\frac{c_2(X)J}{12}\ge0,
$$

so also $c_2(X)J\ge-2d$. These integral bounds leave only finitely many Hilbert polynomials

$$
\chi(X,\mathcal O_X(aJ))=\frac d6a^3+\frac{c_2(X)J}{12}a
$$

and embedding dimensions. A finite union of Hilbert schemes therefore contains every $X$ embedded by $J$. This proves algebraic boundedness. The previously recorded estimate $h^{1,1}+h^{2,1}\le38J^3$ gives (3).

This theorem does not produce a uniform upper bound for the rank of every presenting bundle, nor does it classify all the high-rank bundles. It supplies a bounded polarization on the resulting threefold by different reductions in the five branches. It also supplies no ample-bundle presentation for an arbitrary strict Calabi–Yau threefold. The unrestricted research question remains outside this conclusion.
