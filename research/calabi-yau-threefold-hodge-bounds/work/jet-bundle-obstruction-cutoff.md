# Jet bundle cutoff for extension obstruction

Date: 2026-10-14. Status: a uniform cohomological cutoff and its consequence for the accepted negative-weight integration criterion; pending independent review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $H$ be an ample line bundle. Write $d=H^3$. Then

$$
H^q(X,\Omega_X^1(kH))=0
\qquad(q>0,\ k\ge40).
\tag{1}
$$

If $d>1$, the cutoff improves to $k\ge30$. If $H$ itself is very ample, then

$$
H^1(X,\Omega_X^1(kH))=0\qquad(k\ge5).
\tag{2}
$$

For a very ample $H$ with $h^0(X,H)\ge7$, (2) holds for every $q>0$. For any very ample $H$, all higher cohomology vanishes for $k\ge6$. These statements require neither Picard number one nor a primitive polarization.

Consequently, the infinitely stated vanishing hypothesis in [negative-weight-extension-integration.md](negative-weight-extension-integration.md) has the following uniform finite replacement:

| Polarization | Twists requiring a check |
| --- | --- |
| $H$ ample | $2\le k\le39$ |
| $H$ ample and $H^3>1$ | $2\le k\le29$ |
| $H$ very ample | $k=2,3,4$ |

In each row, vanishing at the listed twists together with $H^1(X,T_X(-H))\ne0$ produces a normal canonical Gorenstein Fano fourfold containing $X$ as an ample anticanonical Cartier divisor with normal bundle $H$.

## Jet extension

For a line bundle $L$, its first jet bundle fits into

$$
0\longrightarrow\Omega_X^1\otimes L
\longrightarrow J^1(L)\longrightarrow L\longrightarrow0.
\tag{3}
$$

Tensoring by $L^{-1}$ identifies its extension class with $c_1(L)\in H^1(X,\Omega_X^1)$. Hence, for positive integers $a,k$, the extensions defining $J^1(aH)((k-a)H)$ and $J^1(kH)$ differ by the nonzero scalar $k/a$ on the kernel. In particular there is an isomorphism of vector bundles

$$
J^1(aH)((k-a)H)\simeq J^1(kH).
\tag{4}
$$

This isomorphism is not an identification of differential operators. It follows directly by multiplying the kernel of the extension by $k/a$: in local transition matrices, the off-diagonal logarithmic differential for $aH$ is $a\,d\log g_{ij}$, while that for $kH$ is $k\,d\log g_{ij}$.

Every section of $kH$ has a global first jet, so the map

$$
H^0(X,J^1(kH))\longrightarrow H^0(X,kH)
$$

is surjective. Its section as a map of complex vector spaces is $s\mapsto j^1s$; no splitting of (3) as a sequence of $\mathcal O_X$-modules is being asserted. Kodaira vanishing for $kH$ and the long exact sequence of (3) now give

$$
H^q(X,\Omega_X^1(kH))\simeq H^q(X,J^1(kH))
\qquad(q>0,\ k>0).
\tag{5}
$$

## Positivity and vanishing

Suppose $A=aH$ is very ample and its complete linear series embeds $X$ in $\mathbf P^N$ with $N\ge6$. Put $E=J^1(A)$. The embedding separates first jets, so $E$ is globally generated, hence nef. Its rank is four, and (3) gives

$$
\det E\simeq\mathcal O_X(4A).
\tag{6}
$$

Use the quotient convention $\pi:\mathbf P(E)\to X$ and write $\xi=c_1(\mathcal O_{\mathbf P(E)}(1))$. The evaluation map realizes this projective bundle as the tangent incidence, mapping to the tangent variety of the embedding. For a smooth nondegenerate threefold in $\mathbf P^N$ with $N\ge6$, that tangent variety has dimension six. Thus $\xi$ is nef and big. Equivalently,

$$
\int_{\mathbf P(E)}\xi^6
=20A^3-6c_2(X)A-c_3(X)>0.
\tag{7}
$$

The tangent-dimension statement and the identity are [Kanazawa, Lemma 2.2 and equation (14)](https://arxiv.org/html/2609.17513v2#S2). The former follows from Fulton–Hansen and Zak's secant-defect bound, and does not require projective normality.

[Lazić–Oguiso–Peternell, Lemma 2.11](https://arxiv.org/html/1601.01273#S2.SS3) applies to a nef and big bundle $E$ and a nef line bundle $M$. With $K_X\simeq\mathcal O_X$, it gives

$$
H^q(X,E\otimes\det E\otimes M)=0\qquad(q>0).
\tag{8}
$$

Take $M=(k-5a)H$ when $k\ge5a$. Equations (4) and (6) identify the bundle in (8) with

$$
J^1(aH)((k-a)H)\simeq J^1(kH).
$$

Using (5) proves the general cutoff

$$
H^q(X,\Omega_X^1(kH))=0
\qquad(q>0,\ k\ge5a),
\tag{9}
$$

whenever $aH$ is very ample and $h^0(X,aH)\ge7$.

For clarity, the vanishing in (8) comes from Kawamata–Viehweg on $\mathbf P(E)$: its relevant positive bundle is $\mathcal O_{\mathbf P(E)}(5)\otimes\pi^*M$, since $K_{\mathbf P(E)}=\pi^*(\det E)\otimes\mathcal O_{\mathbf P(E)}(-4)$. If $M$ is ample, the same proof works for $E$ nef without assuming $E$ big. Indeed, $5\xi+\pi^*c_1(M)$ is nef and big: its sixth power has a positive term proportional to $\xi^3\pi^*c_1(M)^3$. Taking $a=1$ therefore proves all-degree vanishing for every very ample $H$ and $k\ge6$.

## Uniform very ample power

[Gallego–Purnaprajna, Part 2, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036#page=38), proves that $8H$ is very ample, and that $6H$ is very ample if $H^3>1$. Their statement also gives projective normality, which is unnecessary for (9).

Both embeddings have ambient dimension at least six. Indeed, Riemann–Roch, Kodaira vanishing, and $c_2(X)H\ge0$ give

$$
h^0(X,aH)=\frac{a^3d}{6}+\frac{a\,c_2(X)H}{12},
$$

which is greater than seven for $a=8$, and for $a=6$ with $d>1$. Apply (9) with these values of $a$ to obtain (1) and its cutoff-$30$ improvement.

It remains to justify (2) when the very ample embedding has $N\le5$. These are the complete intersections $X_5\subset\mathbf P^4$ and $X_{2,4},X_{3,3}\subset\mathbf P^5$, by [Livorni–Sommese, Corollary (0.7.5), pp. 544–545](https://numdam.org/item/ASNSP_1986_4_13_4_537_0.pdf#page=9). The codimension-two input is also explicitly proved in [Ballico–Chiantini, §3, Remark 8, pp. 113–114](https://link.springer.com/content/pdf/10.1007/BF01781064.pdf#page=15): a smooth subcanonical threefold in $\mathbf P^5$ with $\omega_X=\mathcal O_X(e)$ and $e\le0$ is a complete intersection. Their conormal bundle is a sum of line bundles. Projective normality and the restricted Euler sequence give $H^1(X,\Omega_{\mathbf P^N}^1|_X(kH))=0$ for $k\ge1$. Every line-bundle twist on a strict Calabi–Yau threefold has vanishing intermediate cohomology, so the conormal sequence gives

$$
H^1(X,\Omega_X^1(kH))=0\qquad(k\ge1)
$$

for these complete intersections.

The same low-dimensional argument does not give all-degree vanishing at $k=5$. A quintic has

$$
h^2(X,\Omega_X^1(5H))=h^1(X,T_X(-5H))=1.
\tag{10}
$$

The twisted normal sequence proves this from $N_{X/\mathbf P^4}(-5H)\simeq\mathcal O_X$ and the restricted Euler sequence. This explains the distinction between (2) and the all-degree cutoff six.

## Negative tangent consequence

Apply the accepted integration theorem to the polarization $L=mH$. No weighted compactification is needed for this step. If $H$ is very ample and $m\ge3$, then every required obstruction twist $kmH$, $k\ge2$, lies beyond (2). Therefore

$$
H^1(X,T_X(-mH))\ne0
\quad\Longrightarrow\quad
X\subset Y\text{ is a canonical Gorenstein Fano extension with normal bundle }mH.
\tag{11}
$$

For arbitrary ample $H$, the same conclusion holds for $m\ge20$, or for $m\ge15$ if $d>1$. These follow from (1) and (9), respectively.

Now assume $\rho(X)=1$. The explicit result in [rank-one-ample-extension-degree.md](rank-one-ample-extension-degree.md), using [Bie–Yu, Theorem 1.3](https://arxiv.org/pdf/2610.09419v1#page=2), gives $(mH)^3\le1024$ for each extension in (11). Since $d\ge1$, the two ample cases just described are impossible. Consequently

$$
H^1(X,T_X(-mH))=0\quad(m\ge20),
\tag{12}
$$

and, if $d>1$, already for $m\ge15$. By Serre duality these improve the $H^2(\Omega_X^1(kH))$ cutoff in Picard rank one. They do not improve the $H^1(\Omega_X^1(kH))$ obstruction cutoff.

If $H$ is also primitive and very ample, the index-specific bounds in the same note sharpen (11):

$$
H^1(X,T_X(-3H))\ne0\ \Longrightarrow\ d\le29,
\qquad
H^1(X,T_X(-4H))\ne0\ \Longrightarrow\ d\le16.
\tag{13}
$$

In particular, for $d\ge30$ the only possible negative tangent weights are $-1$ and $-2$. To see this, weights $-3,-4$ are excluded by (13), and all weights $-m$ with $m\ge5$ vanish by (9); the low-dimensional complete intersections have $d\le9$, so cannot occur here. For weight $-2$, the single remaining obstruction condition is $H^1(X,\Omega_X^1(4H))=0$. If it holds and $H^1(X,T_X(-2H))\ne0$, the normal-multiplicity-two bound gives $d\le128$.

## Scope

The jet argument supplies an actual uniform cutoff, improving the pair-dependent appeal to Serre vanishing. It also makes the three degree strands $-2,-3,-4$ in the conormal calculation of [primitive-conormal-syzygy-criterion.md](primitive-conormal-syzygy-criterion.md) an exact finite test in the projectively normal very ample case.

The argument does not force a negative tangent class in degree $-1$ or $-2$, and does not remove the finitely many remaining obstruction groups. Thus it restricts the unresolved primitive Picard-one branch without proving the universal extension or Hodge bound.
