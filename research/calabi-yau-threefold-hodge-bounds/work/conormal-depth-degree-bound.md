# Conormal depth and degree bound

Date: 2026-10-23. Status: new conditional bound with complete proof, pending separate mathematical review. A projectively normal smooth strict Calabi–Yau threefold whose conormal module is Cohen–Macaulay has degree at most $228$. Thus the strongest depth hypothesis in [primitive-conormal-syzygy-criterion.md](primitive-conormal-syzygy-criterion.md) already defines a class of bounded degree. This does not prove the weaker conormal syzygy condition used there.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be very ample. Embed $X\subset\mathbf P^N$ by the complete linear system $|H|$, and assume this embedding is projectively normal. Put

$$
S=\mathbf C[z_0,\ldots,z_N],\qquad
R=S/I=\bigoplus_{m\ge0}H^0(X,mH),\qquad
M=I/I^2,
$$

$$
a=N-3,\qquad V=H^3,\qquad c=c_2(X)H.
\tag{1}
$$

If $M$ is a Cohen–Macaulay $S$-module, then

$$
\boxed{\frac{(a+2)(a+3)}6\le V\le6a+24,\qquad a\le34,\qquad V\le228.}
\tag{2}
$$

No assumption on Picard rank, primitivity, the minimum movable volume, or the existence of a negative-weight deformation class is needed.

The case $a=0$ cannot occur: a closed three-dimensional subvariety of $\mathbf P^3$ is all of $\mathbf P^3$, whose canonical bundle is nontrivial. Hence $a\ge1$ throughout the proof.

## Artinian reduction of the conormal module

Strictness, Kodaira vanishing, and Serre duality give

$$
H^1(X,mH)=H^2(X,mH)=0\qquad(m\in\mathbf Z).
\tag{3}
$$

Together with projective normality, this says that $R$ is Cohen–Macaulay of dimension four. Its multiplicity is $e(R)=V$. Since the generic point of $X$ is a regular embedding of codimension $a$, the $R$-module $M$ has generic rank $a$. Consequently

$$
e(M)=a\,e(R)=aV.
\tag{4}
$$

Choose four general independent linear forms $\ell_1,\ldots,\ell_4$ that form a common homogeneous system of parameters for $R$ and $M$. Both modules are Cohen–Macaulay, so this sequence is regular on both. Write

$$
S'=S/(\ell_1,\ldots,\ell_4)\simeq\mathbf C[y_1,\ldots,y_a],
\qquad
A=R/(\ell_1,\ldots,\ell_4)R=S'/J.
\tag{5}
$$

Regularity of the linear sequence and (4) give

$$
\operatorname{length}A=V,
\qquad
\operatorname{length}\bigl(M/(\ell_1,\ldots,\ell_4)M\bigr)=aV.
\tag{6}
$$

The conormal module commutes with this quotient:

$$
M/(\ell_1,\ldots,\ell_4)M\simeq J/J^2.
\tag{7}
$$

For clarity, this identification does not assume that reduction commutes with a free resolution without a Tor check. At any one step, let $T$ be the current polynomial ring, let $K\subset T$ be the current ideal, and let $\ell$ be regular on $T/K$. Then

$$
\operatorname{Tor}_1^T(T/K,T/(\ell))=0,
\qquad K\cap(\ell)=\ell K.
\tag{8}
$$

If $K'$ is the image of $K$ in $T/(\ell)$, the inverse image in $K$ of $(K')^2$ is $K^2+\ell K$. Thus

$$
K'/(K')^2\simeq K/(K^2+\ell K)
\simeq (K/K^2)/\ell(K/K^2).
\tag{9}
$$

Iterating (9) proves (7). Applying (6) to

$$
0\longrightarrow J/J^2\longrightarrow S'/J^2\longrightarrow S'/J\longrightarrow0
\tag{10}
$$

therefore yields the exact length identity

$$
\boxed{\operatorname{length}(S'/J^2)=(a+1)V.}
\tag{11}
$$

## The length bound

The complete embedding is nondegenerate, so $I$ has no linear forms. The same is true of its image $J\subset S'$. Therefore $J^2$ has no homogeneous elements of degree less than four. All monomials of degrees zero through three survive in $S'/J^2$, giving

$$
\operatorname{length}(S'/J^2)
\ge\sum_{j=0}^3\binom{a+j-1}{j}
=\binom{a+3}{3}.
\tag{12}
$$

Combining (11) and (12), and dividing by $a+1$, proves

$$
V\ge\frac{(a+2)(a+3)}6.
\tag{13}
$$

This part of the argument is a general necessary condition for a nondegenerate arithmetically Cohen–Macaulay threefold with Cohen–Macaulay conormal module; the Calabi–Yau hypothesis enters the upper bound next.

## The Calabi–Yau upper bound

Kodaira vanishing and Calabi–Yau Riemann–Roch give

$$
a+4=N+1=h^0(X,H)=\frac V6+\frac c{12}.
\tag{14}
$$

Miyaoka's nef Chern inequality gives $c\ge0$, so

$$
V\le6a+24.
\tag{15}
$$

Equations (13) and (15) imply

$$
a^2-31a-138\le0.
\tag{16}
$$

The left side equals $12$ at $a=35$ and is strictly increasing for every integer $a\ge35$. Hence $a\le34$, and (15) then gives $V\le228$, completing (2).

## Relation to the syzygy criterion

There is also a quantitative statement without the Cohen–Macaulay hypothesis on $M$. Retain projective normality and choose four general linear parameters $\ell=(\ell_1,\ldots,\ell_4)$ regular on $R$. They still give the conormal base-change isomorphism (7), since its Tor argument uses regularity on $R$, not on $M$. Define the finite parameter-length defect

$$
\delta_{\mathrm{conf}}:=\operatorname{length}(M/\ell M)-aV.
\tag{17}
$$

The exact sequence (10) and the degree bound (12) now yield

$$
\begin{aligned}
\operatorname{length}(S'/J^2)&=(a+1)V+\delta_{\mathrm{conf}},\\
\delta_{\mathrm{conf}}
&\ge\binom{a+3}{3}-(a+1)V\\
&\ge\frac{(a+1)(a^2-31a-138)}6.
\end{aligned}
\tag{18}
$$

The last inequality uses the Calabi–Yau upper bound (15), which is independent of conormal depth. In particular $a\ge35$ forces a positive defect, with a cubic lower bound in $a$. This quantitatively records the failure of the parameter-length equality outside the bounded-depth class. It does not identify this defect with any single low-weight obstruction group.

The dimension-four module $M$ is Cohen–Macaulay precisely when $\operatorname{pd}_S M=N-3=a$. The sufficient condition $\operatorname{pd}_S M\le N-3$ in [the conormal syzygy criterion](primitive-conormal-syzygy-criterion.md) therefore falls under (2). The present argument supplies a degree bound from that condition even when the weight-minus-one tangent space vanishes, so no integration argument is needed for this conclusion.

The weaker condition in that note only removes selected degrees from the homological column $N-2$ of a conormal resolution. It can hold without $M$ being Cohen–Macaulay. In that situation four linear parameters need not form an $M$-regular sequence, and the length equality (6) is unavailable. Consequently (2) does not establish a degree bound from the weaker condition, from projective normality alone, or from the Hilbert series of $R$ alone.

In particular, any projectively normal Calabi–Yau threefold with $V>228$ necessarily has a conormal module of depth less than four. A proposed argument for an unbounded-volume residual class must therefore use the weaker graded vanishing, actual obstruction maps, or additional geometry; it cannot establish the full Cohen–Macaulay conormal condition in that class.

The follow-up [conormal torsion bound](conormal-torsion-degree-bound.md) weakens the depth hypothesis: for the homogeneous coordinate ring of any complete very ample embedding, without projective normality, $\operatorname{depth}(I/I^2)\ge1$ already forces $h^0(H)\le44$ and $V\le264$. Above that range it gives an explicit cubic lower bound for the vertex torsion $I^{(2)}/I^2$, whose degree-three part is exactly the space of cubic equations of the reduced secant variety. This torsion is not identified with a primary obstruction quotient, and the result does not supply an extension or make positive conormal depth automatic.
