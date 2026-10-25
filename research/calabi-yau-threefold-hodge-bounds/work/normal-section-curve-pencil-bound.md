# Normal-section curve pencil bound

Date: 2026-10-25. Status: a new extension of the surface pencil argument, pending separate mathematical review. A pencil on a smooth curve in a multiple of the carried polarization on a resolution of a normal section gives a volume bound for the original polarization. The argument uses the Lazarsfeld–Mukai kernel directly, so no residual-section or irregularity hypothesis is needed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ be integral, nef and big, and let $S\in|H|$ be integral and normal. For a smooth resolution $\pi:T\to S$, put

$$
P=\pi^*(H|_S),\qquad P^2=V=H^3.
\tag{1}
$$

Suppose $C\in|mP|$ is a smooth integral curve, where $m\ge1$, and $E$ is a basepoint-free pencil of degree $k$ on $C$. Then

$$
\boxed{V\le\left(\left\lfloor\frac{k}{m}\right\rfloor+1\right)^2.}
\tag{2}
$$

The minimum-selector property of $H$ is not needed for this implication. In particular, no minimum property is assigned to $mH$. Normality is used only at the final passage from a pencil on $T$ to a nonbig movable divisor on $X$.

For the actual near-high-Chern source, a general $S\in|H|$ is Du Val and $|2H|$ is free by [near-high-Chern quadratic freeness](near-high-chern-quadratic-freeness.md). Its minimal resolution has $P=K_T$. A general $C\in|2P|$ is smooth and integral, and (2) gives

$$
\boxed{V\le\left(\left\lfloor\frac{\operatorname{gon}(C)}2\right\rfloor+1\right)^2.}
\tag{3}
$$

This applies to the nonfree degree-one system, including positive-dimensional degree-one base. It does not establish a uniform gonality bound for this bicanonical curve.

## The kernel supplies the moving pencil

Choose the two-dimensional generating space $W\subset H^0(C,E)$ and let $i:C\hookrightarrow T$. The kernel sequence is

$$
0\longrightarrow\mathcal F\longrightarrow W\otimes\mathcal O_T
\longrightarrow i_*E\longrightarrow0.
\tag{4}
$$

The smooth Cartier curve and the generating pencil make $\mathcal F$ locally free of rank two. Its Chern classes are

$$
c_1(\mathcal F)=-mP,\qquad c_2(\mathcal F)=k.
\tag{5}
$$

Set $q=\lfloor k/m\rfloor$ and suppose, contrary to (2), that $V>(q+1)^2$. Since $k\le m(q+1)-1$,

$$
m^2(q+1)^2-4k\ge\bigl(m(q+1)-2\bigr)^2\ge0.
$$

Thus $m^2V-4k>0$. [Paoletti, *Free pencils on divisors*, Corollary 2.2](https://arxiv.org/pdf/alg-geom/9303005#page=5) gives a saturated line subbundle $\mathcal O_T(-N)\subset\mathcal F$ with $mP-2N$ in the positive cone. The nef-big class $P$ lies in the same component of that cone, so

$$
e:=PN<\frac{mV}{2}.
\tag{6}
$$

Composing this line subbundle with (4) gives two sections of $\mathcal O_T(N)$. They have no common prime divisor. Outside $C$, this follows from saturation because $\mathcal F=\mathcal O_T^2$ there. A common divisor supported on the integral curve $C$ would allow division by its equation, making $N-C$ effective. Nefness of $P$ would then give $e\ge mV$, contrary to (6).

The two sections are independent. Otherwise their absence of a common divisor would make $\mathcal O_T(N)$ trivial, and a constant nonzero vector in $W$ would lie in the kernel of the generating pencil on $C$, which is impossible. Consequently $N$ has a moving pencil with no fixed component. On a smooth surface this makes $N$ nef, with $N^2\ge0$. Moreover $e>0$: if $PN=0$, Hodge index and $N^2\ge0$ would make $N$ numerically trivial, contrary to its nonzero effective moving representative.

This argument does not dualize (4) or lift residual sections. In particular, it does not require $h^0(C,\mathcal O_C(C)\otimes E^{-1})>0$ or $q(T)=0$.

## The numerical bound

The rank-one quotient has the form $\mathcal I_Z(N-mP)$ for a finite scheme $Z$. Its Chern identity and Hodge index give

$$
k=m e-N^2+\operatorname{length}Z
\ge m e-N^2
\ge m e-\frac{e^2}{V},
\qquad 0<e<\frac{mV}{2}.
\tag{7}
$$

The last expression is increasing on this interval. If the integer $e$ were at least $q+1$, then

$$
k\ge m(q+1)-\frac{(q+1)^2}{V}
>m(q+1)-1\ge k,
$$

a contradiction. Hence $e\le q$. Hodge index now gives

$$
0\le N^2\le\frac{q^2}{V}<1,
$$

so $N^2=0$. The two moving divisors have intersection zero and no common component; therefore their pencil has no base point and defines a nonconstant morphism $T\to\mathbf P^1$ with fibre class $N$. Its carried degree satisfies

$$
PN=e\le q<\sqrt V-1.
\tag{8}
$$

Apply the accepted [normalization pencil criterion](reflexive-normalization-pencil-criterion.md#result) to the actual divisor $S\in|H|$. Since $S$ is normal, its normalization-defect degree is zero. Equation (8) produces a nonzero integral movable divisor on $X$ of volume zero, and the accepted movable-realization and semiampleness inputs give a fibred smooth birational model. This contradicts the hypothesis and proves (2).

The pencil need not descend through $T\to S$. The normalization criterion is already formulated for a pencil on a resolution.

## The available bicanonical curve

In the near-high-Chern source, let $S\in|H|$ be a general Du Val member. Restriction is surjective in degree two because $H^1(X,H)=0$, so $|2P|$ is free on its resolution. A general member avoids the exceptional curves over the finitely many Du Val points. It is smooth by Bertini and connected by nef-big vanishing, hence integral.

Writing $A=P|_C$ and $r=h^0(X,H)$ gives the useful curve data

$$
\deg A=2V,\qquad K_C=3A,\qquad g(C)=3V+1,
$$

$$
h^0(C,A)=r-1,\qquad h^0(C,2A)=V+r-1.
\tag{9}
$$

These follow from the complete-intersection restriction sequences and nef-big vanishing on $X$. The system $|2A|$ is free; $|A|$ need not be free. Thus the curve is not a theta curve with $K_C=2A$, and the established theta multiplication argument cannot be transferred without a new curve-theoretic input.

Equation (3) supplies the exact volume-transfer step once this curve's gonality is bounded. It does not prove that bound or close all nonfree rows.
