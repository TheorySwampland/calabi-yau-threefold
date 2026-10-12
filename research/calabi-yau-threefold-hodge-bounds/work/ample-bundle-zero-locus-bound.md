# Ample bundle presentation of bounded rank

Date: 2026-10-12. Status: complete standard-method deduction, pending independent review. The rank of the presenting bundle is an additional bounded parameter. This note supplies no such presentation for an arbitrary Calabi–Yau threefold.

## Statement

Fix an integer $R\ge1$. Consider smooth strict Calabi–Yau threefolds $X$ that are the entire zero scheme of a regular section of an ample vector bundle $E$ of rank $1\le r\le R$ on a smooth connected projective variety $Y$ of dimension $r+3$. No splitting, global generation, homogeneous ambient presentation, or initial Fano assumption is imposed.

This class is algebraically bounded and has uniformly bounded Hodge numbers. More precisely, let $V_n$ be a uniform upper bound for $(-K_Y)^n$ on canonical Gorenstein Fano $n$-folds. Then $Y$ is automatically smooth Fano, $\det E=-K_Y$, and the ample bundle

$$
A=(-K_Y)|_X
$$

satisfies

$$
0<A^3\le(-K_Y)^{r+3}\le V_{r+3}.
\tag{1}
$$

Consequently $X$ carries a very ample bundle $8A$ with cube at most $512V_{r+3}$. The previously established elementary bound gives, for example,

$$
h^{1,1}(X)+h^{2,1}(X)
\le19456\max_{4\le n\le R+3}V_n.
\tag{2}
$$

If $\operatorname{Pic}(X)=\mathbf ZL$ with $L$ primitive ample, then $\operatorname{Pic}(Y)=\mathbf ZB$, $B|_X=L$, and $-K_Y=iB$ for the Fano index $i$. Thus

$$
L^3\le V_{r+3}/i^3.
\tag{3}
$$

The numerical constants in (2) are deliberately coarse. Finite Hodge profiles, rather than this expression, are the useful conclusion.

## Ambient adjunction

The integral Lefschetz theorem for an ample bundle gives

$$
H^j(Y,\mathbf Z)\xrightarrow{\sim}H^j(X,\mathbf Z),
\qquad j<3.
\tag{4}
$$

Here is the topological argument in the present setting. Use the quotient convention for $p:\mathbf P_Y(E)\to Y$, with tautological line bundle $\xi=\mathcal O(1)$. The section of $E$ induces an ample divisor $Q\in|\xi|$. Its complement is an affine-space bundle of relative dimension $r-1$ over $Y\setminus X$, and hence has the same homotopy type. The complement is affine of complex dimension $\dim Y+r-1$. Its integral homology vanishes above that degree. Lefschetz duality therefore gives

$$
H^j(Y,X;\mathbf Z)=0\qquad(j\le3),
$$

which implies (4). This is the usual proof of Sommese's theorem; see [Lazarsfeld, *Positivity in Algebraic Geometry II*, Theorem 7.1.1](https://link.springer.com/book/10.1007/978-3-642-18810-7).

The isomorphisms respect Hodge structures. Since $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, the corresponding groups vanish on $Y$. The exponential sequences and (4) give

$$
\operatorname{Pic}(Y)\xrightarrow{\sim}\operatorname{Pic}(X).
\tag{5}
$$

Adjunction identifies $(K_Y\otimes\det E)|_X$ with $K_X\simeq\mathcal O_X$. Injectivity in (5) gives $K_Y\otimes\det E\simeq\mathcal O_Y$. The determinant of an ample vector bundle is ample, so $Y$ is Fano. This derives the ambient hypothesis from the actual zero locus.

For the rank-one assertion, an integral generator $B$ of $\operatorname{Pic}(Y)$ may be oriented so that $-K_Y=iB$, $i>0$. It is ample, its restriction is ample, and (5) makes that restriction the primitive generator $L$.

## Degree inequality

Write $D=c_1(E)=-K_Y$. Regularity of the section gives $[X]=c_r(E)$, so

$$
A^3=\int_Y D^3c_r(E).
\tag{6}
$$

In symmetric functions of the formal Chern roots, the Pieri expansion of $c_1^r$ is a sum of Schur polynomials with nonnegative integer coefficients. The term $c_r$ occurs with coefficient one. Thus $c_1^r-c_r$ is Schur-positive. Numerical positivity for ample vector bundles, applied on a smooth complete intersection of three sufficiently divisible members of $|mD|$, yields

$$
\int_Y D^3\bigl(c_1(E)^r-c_r(E)\bigr)\ge0.
\tag{7}
$$

This uses the positivity theorem of [Fulton–Lazarsfeld, *Positive polynomials for ample vector bundles*](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf). It is an intersection inequality, not a claim that the difference is represented by an effective cycle on $Y$.

Equations (6)–(7) prove $A^3\le D^{r+3}$. Smooth Fano boundedness in fixed dimension bounds the right side; it is also a special case of [Birkar's boundedness theorem](https://arxiv.org/abs/1609.05543). This proves (1).

The very-ampleness multiplier and Hodge estimate used in (2) are recorded in [rank-one-energy.md](rank-one-energy.md) and [polarized-bound.md](polarized-bound.md). The multiplier $8$ applies to an ample Cartier bundle on a smooth strict Calabi–Yau threefold and does not require Picard rank one. Alternatively, the bounded-volume criterion in [crepant-bounded-family.md](crepant-bounded-family.md) gives the qualitative Hodge conclusion without choosing this numerical bound.

For actual algebraic boundedness put $H=8A$, $d=H^3$, and $c=c_2(X)H$. The first-jet inequality in [polarized-bound.md](polarized-bound.md) gives $c\le10d$. Kodaira vanishing and Riemann–Roch give $h^0(H)=d/6+c/12\ge0$, hence $c\ge-2d$. Bounded $d$ therefore leaves finitely many Hilbert polynomials $\chi(\mathcal O_X(mH))=dm^3/6+cm/12$ and finitely many embedding dimensions. The corresponding finite union of Hilbert schemes contains every member of the class.

## Cayley interpretation

For $r\ge2$, the divisor $Q$ above is smooth. Away from $X$, its fiber equation is a nonzero linear form; over $X$, regularity of the section makes its differential nonzero for every nonzero quotient coordinate. The canonical formula is

$$
K_Q=p^*(K_Y+\det E)|_Q-(r-1)\xi|_Q
=-(r-1)\xi|_Q.
$$

Thus $Q$ is a smooth Fano variety of dimension $2r+1$. This is the established Cayley construction; see [Kiem–Kim–Lee–Lee, Lemma 3.1 and Proposition 4.2](https://arxiv.org/abs/1503.00125).

An elementary motivic calculation keeps the Hodge comparison explicit. Over $Y\setminus X$, $Q$ is a projective bundle with fiber $\mathbf P^{r-2}$; over $X$, its fiber is $\mathbf P^{r-1}$. Additivity and multiplicativity of the Hodge–Deligne polynomial give

$$
E(Q;u,v)=\left(\sum_{j=0}^{r-2}(uv)^j\right)E(Y;u,v)
+(uv)^{r-1}E(X;u,v).
\tag{8}
$$

All three varieties are smooth projective. Comparing coefficients, whose parity signs agree after an equal shift in both indices, gives

$$
h^{1,1}(X)\le h^{r,r}(Q),\qquad
h^{2,1}(X)\le h^{r+1,r}(Q).
\tag{9}
$$

Fano boundedness in dimensions at most $2R+1$ is therefore an independent way to obtain the Hodge conclusion. The degree proof uses ambient dimension at most $R+3$ and additionally controls primitive volume in rank one.

## Nef bundle variant

The degree argument also has a variant where the Fano condition is supplied initially. Let $Y$ be a canonical Gorenstein Fano $(r+3)$-fold, let $E$ be a nef vector bundle of rank $r\le R$ with $\det E\simeq\mathcal O_Y(-K_Y)$, and let its section have a zero scheme of pure expected dimension three. Suppose a connected component $X$ of this scheme is a smooth strict Calabi–Yau threefold. Then this class of $X$ is again algebraically bounded.

Indeed, $Y$ is Cohen–Macaulay, so the expected-codimension section is regular and its fundamental cycle is $c_r(E)\cap[Y]$. It is effective, and the smooth component $X$ occurs with multiplicity one. With $D=-K_Y$,

$$
0<(D|_X)^3\le\int_Y D^3c_r(E)
\le\int_Y D^{r+3}\le V_{r+3}.
$$

For the second inequality, pull back $E,D$ to a resolution of $Y$ and use nef Schur nonnegativity, obtained by approximation from ample bundles, together with the projection formula. The rest of the Hilbert-polynomial proof is unchanged. This variant allows singular ambient varieties and nonsplit nef bundles, but the global determinant identity and canonical Gorenstein Fano ambient hypotheses are explicit. They are not inferred from a merely nef zero-locus presentation.

## Scope

The theorem includes nonsplit ample bundles of bounded rank. Its proof is a combination of classical Lefschetz, Schur positivity, and Fano boundedness; no novelty claim is made for these ingredients or the Cayley construction.

It does not cover a general embedding with ample normal bundle: that normal bundle is defined only on $X$, whereas the proof needs a globally defined ample bundle on $Y$ and an actual regular section. A conormal resolution, formal Chern roots, or a smoothable arithmetically Gorenstein presentation does not supply one.

The rank bound also remains essential to this argument. The constants $V_{r+3}$ and the dimensions of the Cayley hosts grow with $r$. The general pair $(Y,E)$ here has Mukai corank $\dim Y+1-\operatorname{rank}E=4$; the cited classification of corank three does not apply. No general corank-four splitting or bounded-rank reduction is established here. The separate Borisov–Li theorem handles arbitrary rank for its split base-point-free complete-intersection class, as recorded in [nef-big-fourfold-extension.md](nef-big-fourfold-extension.md).

Consequently a hypothetical Hodge-unbounded sequence must eventually leave every fixed-rank ample-bundle zero-locus class, even if nonsplit presentations are allowed. This narrows a presentation mechanism; it does not settle the unrestricted proposition.
