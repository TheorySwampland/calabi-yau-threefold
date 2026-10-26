# Restriction index of a residual ruled divisor

Date: 2026-10-23. Scope corrected: 2026-10-27. Status: calculation of the actual integral restriction image in the normal rational degree-seven/eight case and the explicit semismooth nonnormal degree-seven conic case. The three models are not asserted to exhaust arbitrary vertically nonnormal type-III endpoints. Relative primitivity bounds the fibre-direction index, but does not identify the independent degree index along the rational centre. No bound for that second index or for the minimum volume is proved.

## Setup

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $g:X\to Z$ be a primitive type-III contraction with rational exceptional divisor $E$ and centre $C\simeq\mathbf P^1$. Assume $E^3=7$ or $8$. If $E$ is nonnormal, assume additionally the full semismooth smooth-centre double-cover conic geometry of [the conic setup](nonnormal-type-iii-budget.md#geometric-setup); in this case $E^3=7$. Let $H$ be a nef integral divisor pulled back from an ample model through which $g$ factors, with

$$
H|_E=p^*\mathcal O_C(a),\qquad a>0,
\tag{1}
$$

where $p=g|_E$. In the high-volume actual-minimum branch, the established restriction estimate additionally gives $a\ge h^0(X,H)-2$.

Write $R_E$ for the image of $\operatorname{Pic}(X)\to\operatorname{Pic}(E)$, or for its pullback to the normalization in the nonnormal case. Numerical and linear divisor equivalence agree on each smooth rational surface below. Adjunction puts $K_E$ in the restriction image, and (1) makes that image have rank two in all three cases.

The surface descriptions used here are recorded in [the normal degree-seven obstruction](degree-seven-type-iii-obstruction.md), [the finite smoothing reduction](finite-minimum-type-iii-smoothing.md), and [the nonnormal conductor calculation](nonnormal-type-iii-conductor.md). The latter description is used only under the extra conic hypothesis, not as an exhaustive nonnormal classification. The calculations below concern the integral image, rather than merely its rational span.

## Normal degree seven

Write $E=\operatorname{Bl}_q\mathbf F_n$. Use $s,f$ for the pullbacks of a minimal section and a fibre of $\mathbf F_n$, and $e$ for the exceptional curve of the blowup. Thus

$$
s^2=-n,\qquad sf=1,\qquad f^2=0,\qquad e^2=-1,
\qquad se=fe=0,
$$

$$
K_E=-2s-(n+2)f+e.
\tag{2}
$$

The unique reducible conic fibre has components $e$ and $f-e$. Both are contracted by the same primitive extremal ray. Their ambient numerical classes are equal: they are proportional by primitivity, and both have intersection $-1$ with $E$.

For an ambient integral divisor whose restriction is $\alpha s+\beta f+\gamma e$, equality of its degrees on these two components gives

$$
-\gamma=\alpha+\gamma,
\qquad \alpha=-2\gamma.
$$

Consequently the saturated integral restriction plane is

$$
M_E=\operatorname{Pic}(E)\cap\mathbf Q\{K_E,f\}
=\mathbf ZK_E\oplus\mathbf Zf,
\tag{3}
$$

and $R_E\subset M_E$. Since $K_E\in R_E$ and $af\in R_E$, there is a unique positive integer $t$ such that

$$
\boxed{R_E=\mathbf ZK_E\oplus\mathbf Z(tf),\qquad t\mid a.}
\tag{4}
$$

In particular $[M_E:R_E]=t$. The restriction plane is saturated in $\operatorname{Pic}(E)$ because it is the kernel of the primitive integral functional $\alpha+2\gamma$.

The kernel of the numerical curve pushforward $N_1(E)\to N_1(X)$ is generated integrally by $2e-f$. The image of $e$ is itself primitive in the ambient integral numerical curve lattice, since

$$
E\cdot e=-1,
\qquad [f]=2[e]\text{ in }N_1(X).
\tag{5}
$$

Thus a primitive minimal fibre-component class and an even whole-fibre class coexist with the independent index $t$ in (4).

## Normal degree eight

Here $E\simeq\mathbf F_n$, with $s^2=-n$, $sf=1$, and

$$
K_E=-2s-(n+2)f.
$$

The two restrictions $K_E$ and $af$ are independent, so $R_E$ has finite index in $\operatorname{Pic}(E)$. Let $\delta$ be the positive generator of the set of fibre degrees

$$
\{D\cdot f:D\in\operatorname{Pic}(X)\}\subset\mathbf Z,
$$

and let $t$ be the positive generator of the subgroup $R_E\cap\mathbf Zf$. Since $K_Ef=-2$, one has $\delta\mid2$. Choose a restriction with fibre degree $\delta$, and write it as $\delta s+bf$. Elementary lattice reduction then gives

$$
\boxed{
R_E=\mathbf Z(\delta s+bf)\oplus\mathbf Z(tf),\qquad
\delta\in\{1,2\},\qquad t\mid a,
\qquad [\operatorname{Pic}(E):R_E]=\delta t.
}
\tag{6}
$$

The condition $K_E\in R_E$ is exactly

$$
\boxed{t\mid\frac{2b}{\delta}-(n+2).}
\tag{7}
$$

These conclusions do not say $t\le2$. Only the fibre-degree generator $\delta$ is forced to divide two. For example, when $\delta=1$ and $n$ is odd, (7) forces $t$ to be odd, but gives no absolute upper bound.

The minimal section has

$$
H\cdot s=a>0,\qquad E\cdot s=n-2.
\tag{8}
$$

It therefore does not belong to the $H$-null curve cone. A possible global birational operation involving this section would leave the class of operations over the continued full-ring model; its existence and its effect cannot be inferred just from the ruling contraction.

## Nonnormal degree seven

Let $\nu:S\to E$ be the normalization. The conductor description under the explicit conic hypothesis gives

$$
S\simeq\mathbf F_3,\qquad B=s,
\qquad \nu^*K_E=K_S+B=-s-5f,
\tag{9}
$$

where the conductor section $B$ maps two-to-one to the smooth double curve $D\simeq\mathbf P^1$. The normalization ruling base also maps two-to-one to $C$, so

$$
\nu^*H=2af.
\tag{10}
$$

The conductor gluing square describes line bundles on $E$ by a line bundle on $S$, a line bundle on $D$, and an identification of their restrictions to $B$. Since $B\to D$ has degree two and both curves are rational, a class $\alpha s+\beta f$ on $S$ descends exactly when

$$
\deg((\alpha s+\beta f)|_B)=-3\alpha+\beta\equiv0\pmod2.
$$

There is no additional gluing parameter: the map of global unit groups in the conductor square is surjective. Hence the image of $\operatorname{Pic}(E)$ in $\operatorname{Pic}(S)$ is

$$
M_E=\mathbf Z(-s-5f)\oplus\mathbf Z(2f).
\tag{11}
$$

It has index two in $\operatorname{Pic}(S)$. As before the ambient image contains the first basis vector by adjunction, and contains $a$ times the second by (10). Therefore

$$
\boxed{
R_E=\mathbf Z(K_S+B)\oplus\mathbf Z(2tf),\qquad
t\mid a,\qquad [M_E:R_E]=t.
}
\tag{12}
$$

A fibre of $S\to\mathbf P^1$ maps to a line component $\ell$ of a general conic fibre. Equation (9) gives $E\ell=-1$, so $[\ell]$ is primitive in the ambient integral numerical curve lattice. The two general line components have the same ambient numerical class by primitivity, and the whole conic again has class $2[\ell]$. This does not remove $t$ from (12).

## Global issue left by the calculation

The integer $t$ in (4), (6), or (12) measures the smallest positive degree in the centre direction supplied by ambient line-bundle restriction. The actual minimum polarization has centre degree $a$ divisible by $t$.

An integral divisor witnessing $t$ need not be effective, movable or nef. Its existence therefore does not supply a smaller admissible polarization. Conversely, primitivity of the contraction concerns its relative ray and relative Picard number; the primitive fibre-component assertions (5) and (12) do not force the image of ambient line bundles in the independent centre direction to be saturated.

The [double-ruling theorem](chern-null-active-facet.md#double-ruling) also limits the alternate-ruling strategy. Its unrestricted degree list shows that a degree-seven prime cannot support two distinct primitive type-III rays. For a normal degree-eight prime, two such rays force $E\simeq\mathbf P^1\times\mathbf P^1$. The latter identification is not asserted for a vertical nonnormal prime outside the conic model. When a second ray actually exists, the numerical double-ruling theorem gives the nonprimitive contraction to a point; the existence of one ruling does not establish the second global extremal ray.

Thus the exact integral restriction calculation isolates a remaining global requirement: bound $t$, or show that an ambient class with controlled centre restriction can be chosen in an appropriate movable cone. Neither implication follows from relative primitivity or the surface ruling alone, and neither is proved here. No uniform volume or Hodge bound is claimed.
