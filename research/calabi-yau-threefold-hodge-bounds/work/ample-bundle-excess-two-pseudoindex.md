# Pseudoindex in the excess-two branch

## Scope

Retain the ample-pair setting

$$
\dim Y=n=r+3\ge11,\qquad \rho(Y)=1,\qquad
\operatorname{rank}E=r,\qquad \det E\simeq-K_Y.
$$

Write $-K_Y=iH$ for the primitive ample generator $H$ of $\operatorname{Pic}(Y)$. Assume the minimal anticanonical degree of a free rational curve is

$$
\ell=n-1=r+2,
$$

and a curve realizing it has $H$-degree $d>1$. Thus

$$
id=n-1,\qquad i\le\frac{n-1}{2}.
$$

Here $i$ is the Fano index. The pseudoindex $\iota$ is the minimum anticanonical degree of **all** rational curves, including non-free curves. This note records arithmetic and locus restrictions; it does not identify $i$, $\iota$, and $\ell$ with each other. The new deductions are elementary but remain internal results pending independent review.

## Arithmetic restriction

For the normalization $f:\mathbf P^1\to C\subset Y$ of any rational curve, ampleness gives

$$
f^*E\simeq\bigoplus_{j=1}^r\mathcal O(a_j),
\qquad a_j\ge1.
$$

Consequently $-K_Y\cdot C\ge r=n-3$. The free curve realizing $\ell$ gives the upper bound, so

$$
n-3\le\iota\le n-1.
\tag{1}
$$

Both $\iota$ and $n-1$ are divisible by $i$. Hence the possibilities satisfy the following exact restrictions.

| Pseudoindex $\iota$ | Necessary index restriction | Consequence for $d$ when the pseudoindex is lower than $\ell$ |
| --- | --- | --- |
| $n-1$ | $i\mid n-1$ | No further restriction from (1) |
| $n-2$ | $i=1$ | $d=n-1$ |
| $n-3$ | $i\mid\gcd(n-3,2)$ | $d=n-1$, or $i=2$ and $d=(n-1)/2$ |

Indeed, for the middle row, $i$ divides two consecutive integers. For the final row, it divides both $n-3$ and $n-1$. The possibility $i=2$ in the final row requires $n$ odd.

In particular,

$$
i\ge3\quad\Longrightarrow\quad\iota=\ell=n-1.
\tag{2}
$$

More generally, if $i\ge3$, **every** rational curve has anticanonical degree at least $n-1$: an integer multiple of $i$ in $[n-3,n-2]$ would differ from $n-1$ by one or two, which is impossible. For the possible conic branch $d=2$, one has $i=(n-1)/2\ge5$, so (2) applies automatically. This still leaves $i<\iota$.

## Lower-degree family

Let $W$ be a family of deformations of a rational curve of anticanonical degree

$$
a\in\{n-3,n-2\}.
$$

The family is unsplit. Otherwise a degeneration into a rational cycle with total multiplicity at least two would have degree at least $2\iota\ge2(n-3)>a$. It is not dominating: a dominating family contains a free curve, contrary to $a<\ell$.

Let $S=\operatorname{Locus}(W)$ and $s=\dim S<n$. For general $x\in S$, the standard unsplit-family locus inequality is

$$
\dim\operatorname{Locus}(W_x)
\ge a+\operatorname{codim}_Y S-1
=a+n-s-1.
$$

Since the left side is at most $s$, one obtains

$$
2s\ge a+n-1.
\tag{3}
$$

Thus

* If $a=n-2$, then $S$ is a divisor, and $\dim\operatorname{Locus}(W_x)\ge n-2$.
* If $a=n-3$, then $S$ has codimension at most two. If its codimension is two, (3) forces $\operatorname{Locus}(W_x)$ to have the same dimension as $S$.

The bundle splitting along such a curve is also forced:

$$
a=n-3:\quad f^*E\simeq\mathcal O(1)^r,
$$

$$
a=n-2:\quad f^*E\simeq\mathcal O(2)\oplus\mathcal O(1)^{r-1}.
$$

For the precise curve-theoretic inputs, see [Watanabe, *Fano varieties with large pseudoindex and non-free rational curves*, §2.3, Lemma 2.10 and Proposition 2.11](https://arxiv.org/pdf/2309.03438). That section also records that a family is dominating exactly when it contains a free member. Its invariant called the “free index” is the minimum degree of a **non-free** rational curve and is a different invariant from $\ell$ used here.

These conclusions place the lower-degree curves in large proper loci. They do not prove that these loci are normal or smooth, and they do not by themselves rule out their existence.

## Classification boundary

Large pseudoindex does not currently supply a verified conversion to large index in this setting. The introduction of [Watanabe's published 2026 paper](https://doi.org/10.1017/nmj.2026.10125) explicitly distinguishes the classified high-index case from the unclassified pseudoindex-$n-1$ and pseudoindex-$n-2$ cases. Its classification theorem imposes Picard number greater than one. Likewise, the introduction of [*Smooth Fano varieties with pseudoindex equal to half of their dimension*](https://www.mathsoc.jp/publication/JMSJ/pdf/JMSJ9569.pdf), dated November 7, 2025, explicitly states that these two pseudoindex cases remain unresolved when the Picard number is one.

Accordingly, (2) moves the index-$i\ge3$ branch into the unresolved pseudoindex-$n-1$, Picard-rank-one setting. It does not place $Y$ in Fujita's del Pezzo classification, which requires **index** $n-1$. An argument forcing $d=1$ must use additional geometry of $E$ or its projective bundle, or supply a theorem genuinely covering the residual low-index case. No general high-pseudoindex classification sufficient for that step has been verified here.
