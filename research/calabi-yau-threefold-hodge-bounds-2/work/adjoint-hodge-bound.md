# A linear Hodge bound from an actual point-adjoint objective

Date: 2026-10-28. Assigned baseline: `bd9e8da`. Status: new weighted application of the accepted surface argument and the actual point-capacity inequality; pending separate mathematical review. It bounds the full source Hodge sum directly by the supplied point-adjoint cube. It does not assert that an arbitrary adjoint minimum has this point presentation.

## Result and exact scope

Let $(X,H)$ be the actual residual nef minimum on a smooth strict projective Calabi–Yau threefold. Retain its small ample presentation

$$
f:X\longrightarrow Y,\qquad H=f^*A_0,
\tag{1}
$$

where $f$ is projective, small and crepant, $Y$ has isolated terminal Gorenstein singularities and trivial canonical bundle, and $A_0$ is ample Cartier. The case in which $f$ is an isomorphism is included. In the established residual class, (1) is supplied for $V=H^3\ge168^4$ outside the inherited Hodge-sum-$42$ alternative. No assertion that every nef polarization has presentation (1) is made here.

Suppose an **actual** blowup of distinct points

$$
\pi:T\longrightarrow X
$$

carries the integral pair

$$
A_T=\pi^*H-\sum_i r_iE_i,
\qquad
L_T=A_T+K_T=\pi^*H-\sum_i(r_i-2)E_i,
\tag{2}
$$

where $r_i\ge2$ and both divisors are nef and big. Put

$$
\nu=L_T^3,\qquad c=c_2(X)H,
\qquad s(X)=h^{1,1}(X)+h^{2,1}(X).
$$

Discard every weight-two centre as described below, and let $N$ denote the number of remaining centres. Retain the labels $r_i\ge3$ for those centres, and set

$$
Q=\sum_{i=1}^N(r_i-2)^2,\qquad q=1536.
$$

**Theorem.** The original source satisfies

$$
\boxed{
s(X)\le q^3\nu+2q^2Q+(q+48)c-2N-2
\le3\,624\,680\,928\,\nu+57\,022-2N.
}
\tag{3}
$$

In particular,

$$
\boxed{s(X)\le3\,624\,680\,928\,\nu+57\,022.}
\tag{4}
$$

The right side depends on the actual point-adjoint objective $\nu$, not on the possibly larger source cube $V$. If the supplied pair attains $\mu_{\rm adj}(X)$, one may substitute $\nu=\mu_{\rm adj}(X)$ in (3)–(4). The existence of such a point-form minimizer is an additional hypothesis, not a conclusion.

No generic-point condition beyond the actual nefness in (2) is needed. The theorem includes all source degree-two cohomology, with no torsion-freeness assumption and no loss of the class-group contribution on the small target.

## Removing weight-two centres preserves the objective

Let $I_2$ be the set of indices with $r_i=2$. Blow up only the remaining points, obtaining $\pi_0:T_0\to X$, and let $b:T\to T_0$ forget the exceptional planes with indices in $I_2$. Then

$$
L_T=b^*L_0,
\qquad
L_0=\pi_0^*H-\sum_{r_i\ge3}(r_i-2)E_i,
$$

and

$$
A_T=b^*A_0^{\rm pt}-2\sum_{i\in I_2}E_i,
\qquad
A_0^{\rm pt}=\pi_0^*H-\sum_{r_i\ge3}r_iE_i.
$$

Forgetting point conditions preserves nefness: on the strict transform of a curve its degree increases by the omitted nonnegative weighted multiplicities, and on every retained exceptional plane the required weight is unchanged. Thus both new divisors are nef. Their cubes satisfy

$$
\boxed{
L_0^3=\nu,\qquad
(A_0^{\rm pt})^3=A_T^3+8|I_2|>0.
}
\tag{5}
$$

They are big. All subsequent notation refers to this normalized pair; in particular $N$ excludes the discarded centres. It is permitted that $N=0$.

## The point centres lie in the isomorphism locus

Every point of the exceptional locus of the small morphism $f$ lies on an $H$-null curve. If an original point centre lay on such a curve $C$, then its strict transform in the point blowup would have

$$
A_T\cdot\widetilde C
=H\cdot C-\sum_i r_i\operatorname{mult}_{p_i}C<0,
$$

contrary to (2). Therefore all the point centres lie where $f$ is an isomorphism. The normalized point blowups consequently form the actual diagram

$$
\begin{array}{ccc}
T_0&\xrightarrow{h}&Z=\operatorname{Bl}_{f(Q)}Y\\
\pi_0\downarrow&&\downarrow\beta\\
X&\xrightarrow{f}&Y.
\end{array}
\tag{6}
$$

Here $h$ is small and crepant, and $Z$ is terminal Gorenstein with isolated singularities. Put

$$
A_Z=\beta^*A_0-\sum_i r_iE_i,
\qquad
L_Z=\beta^*A_0-\sum_i(r_i-2)E_i.
\tag{7}
$$

These Cartier divisors pull back to the normalized pair. Hence they are nef and big, and

$$
K_Z=2\sum_iE_i,\qquad L_Z-K_Z=A_Z.
\tag{8}
$$

## Ampleness with unequal weights

The divisor $L_Z$ is strictly positive on every integral curve. On an exceptional plane $E_i$ its restriction is $\mathcal O_{\mathbf P^2}(r_i-2)$, which is ample. For a curve $C$ not contained in the exceptional planes, use

$$
L_Z\cdot C=A_Z\cdot C+2\sum_iE_i\cdot C.
$$

Both terms are nonnegative. If their sum vanished, every $E_i\cdot C$ would vanish and $A_Z\cdot C=0$. It would follow that $\beta^*A_0\cdot C=0$, contradicting ampleness of $A_0$ on the nonzero image curve $\beta(C)$.

Strict nefness alone is not used as an ampleness theorem. Instead apply the same [effective basepoint-free input](positive-hodge-production.md#a-generated-even-divisor-is-enough) as in the accepted surface construction: $(Z,0)$ is terminal, $L_Z$ is nef Cartier, and $L_Z-K_Z=A_Z$ is nef-big. It gives

$$
M_Z=qL_Z\quad\text{globally generated},\qquad q=1536.
$$

The corresponding morphism has no positive-dimensional fibre, since such a fibre would contain a curve of $L_Z$-degree zero. It is therefore finite. Its pullback of $\mathcal O(1)$ is ample, so

$$
\boxed{L_Z\text{ and }M_Z\text{ are ample}.}
\tag{9}
$$

This argument applies to unequal weights. It does not presume that they lie on one common scalar Seshadri ray.

## The weighted surface formula

Choose a general smooth $S_Z\in|M_Z|$ avoiding the finite singular locus, and identify it with its inverse image $S\subset T_0$. Its complement in $Z$ is affine. All hypotheses of [the accepted even-class restriction argument](positive-hodge-production.md#the-even-class-improvement-and-torsion-cancellation) now hold for the small $h$ in (6). Applying that argument, without repeating its cohomological proof, gives

$$
\boxed{h^{1,1}(X)+N\le\frac{e(S)-2}{2}.}
\tag{10}
$$

Write $M=h^*M_Z=qL_0$. The same point-blowup adjunction calculation, now with the actual unequal weights, gives

$$
\begin{aligned}
M^3&=q^3\nu,\\
K_{T_0}M^2&=2q^2\sum_i(r_i-2)^2=2q^2Q,\\
c_2(T_0)M&=qc.
\end{aligned}
$$

Thus

$$
\boxed{
2h^{1,1}(X)\le q^3\nu+2q^2Q+qc-2N-2.
}
\tag{11}
$$

The [intrinsic Chern theorem](small-model-chern-bound.md#result) applies to the original small Calabi–Yau presentation (1), with its original Cartier $A_0$, and gives $e(X)+96c\ge0$. It is applied to $X$, not to the point blowup, whose canonical divisor is nonzero. Therefore

$$
h^{2,1}(X)\le h^{1,1}(X)+48c.
$$

Combining this with (11) proves the first inequality of (3).

## The capacity budget converts every term to the objective

For the normalized point pair put

$$
\omega=(A_0^{\rm pt})^3>0,\qquad
J=\sum_i r_i^2,\qquad R=\sum_i r_i.
$$

The [actual point-capacity inequality](point-capacity-repair.md#the-residual-cube-also-controls-the-source-chern-pairing) applies to this pair and gives

$$
c\le6J+4R+10\omega+36.
\tag{12}
$$

The two actual cubes satisfy

$$
\nu=\omega+6J-12R+8N.
\tag{13}
$$

For every integer $r\ge2$, $54r^2-124r+80\ge0$. Hence

$$
10\nu-(6J+4R+10\omega)
=\sum_i(54r_i^2-124r_i+80)\ge0.
$$

Equations (12)–(13) give the first useful conversion:

$$
\boxed{c\le10\nu+36.}
\tag{14}
$$

For the second, write $w_i=r_i-2\ge1$. Then

$$
\nu=\omega+\sum_i(6w_i^2+12w_i+8),
$$

so

$$
\boxed{Q\le\frac\nu6.}
\tag{15}
$$

Substitute (14)–(15) into the first inequality of (3):

$$
s(X)\le
\left(q^3+\frac{q^2}{3}+10(q+48)\right)\nu
+36(q+48)-2N-2.
$$

For $q=1536$ the coefficient and constant are exactly

$$
q^3+\frac{q^2}{3}+10(q+48)=3\,624\,680\,928,
\qquad 36(q+48)-2=57\,022.
$$

This proves the remaining assertions of the theorem.

## Consequence and remaining model problem

Any uniformly bounded objective among actual point pairs satisfying the stated small-model hypotheses gives a uniform source Hodge bound by (4), even if the original minimum cube $V$ has not been bounded. The optimized point replacements and their high-weight complements can therefore be evaluated directly by their new objective, retaining the entire source cohomology.

For a balanced configuration with the recorded small residual cube $\omega=O(1)$ and common weight $M\to\infty$, the established relation $\nu\sim6V/M$ consequently gives a Hodge estimate of order $V/M$. This is a statement about supplied admissible configurations, not an assertion that they occur for an unbounded family.

The theorem does not construct an arbitrary adjoint minimizer as a blowup of distinct points, control a general curve or infinitely near centre, or replace the required small presentation of $H$. Those remain separate geometric requirements. No absolute bound for the actual point objectives or for the unrestricted Hodge sum is proved here.
