# Boundary rank in a nonprimitive point transition

Date: 2026-10-25. Status: new deduction from Mayer–Vietoris and the accepted local smoothing results, pending separate mathematical review. The contraction has one exceptional divisor over one isolated point, but its relative Picard rank need not be one. The main consequence is Hodge-sum nondecrease for every actual smoothing of a singular normal degree-seven exceptional surface and of the nonnormal degree-seven surface with normalization $\mathbf F_5$. The note also gives the exact relation space governing the remaining degree-six and nonnormal $\mathbf F_3$ cases. It does not construct a smoothing.

## Result

Let

$$
g:X\longrightarrow Z\rightsquigarrow T
\tag{1}
$$

be an actual projective transition between smooth strict Calabi–Yau threefolds. Suppose $g$ is crepant, its entire exceptional locus is one integral divisor $E$, and $g(E)$ is one isolated singular point. Assume

$$
b_0(E)=b_4(E)=1,\qquad b_1(E)=b_3(E)=0,\qquad E^3>0.
\tag{2}
$$

These topological hypotheses hold for the normal rational and nonnormal exceptional del Pezzo surfaces discussed below. Let $V$ be a compact resolved Milnor neighborhood, let $L=\partial V$, let $F$ be the Milnor fiber of the chosen smoothing, and let $A$ be the common compact exterior. Assume the usual resolved-neighborhood retraction $V\simeq E$ and the standard isolated-normal-singularity facts $b_1(F)=0$ and $H_i(F,\mathbf Q)=0$ for $i>3$. All homology in this note has rational coefficients.

Set

$$
a=b_2(E)-1,\qquad b=b_2(F),\qquad \eta=a-b,
\qquad
2j=\operatorname{rank}\bigl(H_3(F)\longrightarrow H_3(F,L)\bigr),
\tag{3}
$$

and define the boundary relation space

$$
K=\ker\bigl(H_2(L)\longrightarrow H_2(F)\bigr),\qquad
R=\ker\bigl(H_2(L)\longrightarrow H_2(A)\bigr),\qquad
k=\dim(K\cap R).
\tag{4}
$$

Then $\eta,j\ge0$, $\dim K=\eta$, and

$$
\boxed{
\begin{aligned}
\delta&:=h^{1,1}(X)-h^{1,1}(T)=1+\eta-k,\\
G&:=h^{2,1}(T)-h^{2,1}(X)=j+k,\\
S(T)-S(X)&=j-\eta-1+2k,
\qquad S=h^{1,1}+h^{2,1}.
\end{aligned}}
\tag{5}
$$

In particular $\delta\ge1$ and $G\ge0$. Neither $\delta=\rho(X/Z)$ nor $\delta=1$ is assumed. The formula distinguishes the local kernel $K$ from its part that already bounds in the global exterior.

Two all-component consequences are

$$
\boxed{
E\text{ singular normal},\ K_E^2=7
\quad\Longrightarrow\quad
(\Delta h^{1,1},\Delta h^{2,1},\Delta S)=(-1,1,0),
}
\tag{6}
$$

and

$$
\boxed{
E\text{ nonnormal of degree }7,\ E^\nu\simeq\mathbf F_5
\quad\Longrightarrow\quad
(\Delta h^{1,1},\Delta h^{2,1},\Delta S)=(-1,1,0).
}
\tag{7}
$$

Here (7) uses the standard $\mathbf F_5$ conductor surface and its local contraction germ in [nonnormal-seven-type-ii-miniversal.md](nonnormal-seven-type-ii-miniversal.md). For a nonprimitive contraction the assertion applies whenever its resolved local neighborhood is this classified neighborhood; an arbitrary nonnormal surface with the same degree or normalization is not being substituted for it.

## Boundary and exterior calculation

The topology of $V$ and the normal class of its exceptional divisor give

$$
b_2(L)=b_3(L)=a,\qquad H_1(L)=0,
\tag{8}
$$

and $H_2(L)\to H_2(V)$ is injective. Indeed, the maps

$$
H_4(V)\longrightarrow H_4(V,L),\qquad
H_2(V)\longrightarrow H_2(V,L)
$$

are dual and have rank one. The first maps $[E]$ to the class of its normal bundle, which is nonzero since its restriction has square $E^3>0$. The boundary sequence, $H_3(V)=0$, and $H_1(V)=0$ now give (8) and the injection. This is the boundary argument in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md#boundary-calculation); its use here does not require primitivity. The neighborhood retraction and the dimension-three CW bound are the local inputs in [Rossi, Proposition 2.7 and Theorem 2.5](https://arxiv.org/pdf/1001.0457#page=9).

Poincaré–Lefschetz duality and the CW bound give the exact sequence

$$
0\longrightarrow H^2(F)\longrightarrow H_3(L)
\longrightarrow H_3(F)\longrightarrow H^3(F)
\longrightarrow H_2(L)\longrightarrow H_2(F)\longrightarrow0.
\tag{9}
$$

Thus $H_2(L)\to H_2(F)$ is surjective, $b\le a$, and $\dim K=a-b=\eta$. The middle intersection form is alternating, so its rank is $2j$ for an integer $j\ge0$. If $\mu=b_3(F)$, exactness gives

$$
\mu=\eta+2j.
\tag{10}
$$

Now apply Mayer–Vietoris to

$$
X=A\cup_L V,\qquad T=A\cup_L F.
$$

The $H_2(L)$ map for $X$ is injective because its $V$ component is injective. Since $H_1(L)=0$,

$$
b_2(X)=b_2(A)+b_2(E)-a=b_2(A)+1.
\tag{11}
$$

For $T$, the kernel of $H_2(L)\to H_2(A)\oplus H_2(F)$ is exactly $K\cap R$. Hence

$$
b_2(T)=b_2(A)+b-a+k.
\tag{12}
$$

Subtracting proves the first equality in (5). The local Euler defect is

$$
\begin{aligned}
e(X)-e(T)
&=e(E)-e(F)\\
&=(a+3)-(1+b-\mu)\\
&=2+\eta+\mu=2(1+\eta+j).
\end{aligned}
\tag{13}
$$

The strict Calabi–Yau identity $e=2(h^{1,1}-h^{2,1})$ then proves the remaining equalities in (5). In particular, the nonnegative complex-moduli gain follows directly without imposing a rank-one contraction or invoking a primitive transition theorem.

A useful consequence for a branch whose local Euler defect is $2(1+\gamma)$ is

$$
\eta+j=\gamma,\qquad
0\le\eta\le\min\{a,\gamma\},\qquad
\delta\le1+\min\{a,\gamma\}.
\tag{14}
$$

The local Euler defect alone does not determine $\delta$: one still needs $\eta$ and the exterior relation rank $k$.

## Singular normal degree seven

The exceptional surface has one $A_1$ point, so $b_2(E)=2$ and $a=1$. The accepted all-component local calculation gives

$$
b_2(F)=1,\qquad b_3(F)=2,\qquad e(E)-e(F)=4
\tag{15}
$$

for every smoothing; see [degree-seven-type-ii-miniversal.md](degree-seven-type-ii-miniversal.md#result). Thus $\eta=0$, $j=1$ and $K=0$. Formula (5) proves (6).

The local analytic identification in that note applies without relative Picard rank one: it compares embeddings of this fixed normal del Pezzo surface into smooth threefolds with normal bundle $\omega_E$. Adjunction supplies that normal bundle here. The analytic-neighborhood comparison, and hence the contracted germ and its Milnor fibers, does not involve which local divisor classes extend to the compact threefold. The underlying comparison is [Tamás, Corollary 5.3, Theorem 5.4, and Corollary 5.8](https://arxiv.org/pdf/math/0204015#page=13).

Numerically, every contracted curve lies in $E$, so $\rho(X/Z)\le b_2(E)=2$. If a rank-two contraction in this class actually smooths, (6) still gives Picard drop one. Thus the extra relative numerical direction cannot be counted as another lost smoothing class. This is a genuine distinction between relative Picard rank and the topology of an actual smoothing; it is not an existence assertion for a rank-two compact example.

## Nonnormal degree seven

For the classified $\mathbf F_5$ surface, $b_2(E)=1$ and the accepted local theorem gives $b_2(F)=0$, $b_3(F)=2$. Thus $a=\eta=0$, $j=1$, and (7) follows. The rank estimate $\rho(X/Z)\le b_2(E)=1$ also shows that no extra relative numerical direction can occur when this is the entire exceptional locus.

For the classified $\mathbf F_3$ surface, the accepted results give

$$
b_2(E)=2,\qquad e(F)=0,\qquad
(b_2(F),b_3(F))\in\{(1,2),(0,1)\}.
\tag{16}
$$

The two possibilities have sharply different consequences under (5).

| Local Milnor data | $(\eta,j)$ | Possible $(\delta,G,\Delta S)$ |
| --- | --- | --- |
| $(b_2(F),b_3(F))=(1,2)$ | $(0,1)$ | $(1,1,0)$ |
| $(b_2(F),b_3(F))=(0,1)$ | $(1,0)$ | $(1,1,0)$ if $k=1$; $(2,0,-2)$ if $k=0$ |

Thus a negative Hodge-sum change in this remaining nonnormal point case would require both the second local topology in (16) and a boundary class which does not bound in the exterior. No such actual projective transition is constructed here. The unique reduced local smoothing component does not by itself determine which topology in (16) occurs. The topological input and the all-component Euler defect are in [nonnormal-seven-type-ii-miniversal.md](nonnormal-seven-type-ii-miniversal.md#every-smoothing-has-gain-one); its primitive Hodge change is not imported into the nonprimitive argument.

## Singular normal degree six

Let $n$ be the total ADE rank of $E$, so $a=3-n$. The accepted local classification has two smoothing components with Euler defects $4$ and $6$, corresponding to $\gamma=1$ and $\gamma=2$ in (14); see [degree-six-type-ii-miniversal.md](degree-six-type-ii-miniversal.md#result). Its normal-neighborhood comparison has the same independence from global relative Picard rank as above.

For every actual smoothing, (5) and (14) give the following bounds. The final column is a lower bound, not an assertion that a negative value is realized.

| ADE rank $n$ | Euler defect | Maximum Picard drop $\delta$ | Minimum $\Delta S$ supplied here |
| --- | --- | --- | --- |
| $1$ | $4$ | $2$ | $-2$ |
| $1$ | $6$ | $3$ | $-3$ |
| $2$ | $4$ | $2$ | $-2$ |
| $2$ | $6$ | $2$ | $-1$ |
| $3$ | $4$ | $1$ | $0$ |
| $3$ | $6$ | $1$ | $1$ |

In the maximal-ADE case $A_2+A_1$, $b_2(E)=1$ makes the contraction automatically rank one, and every smoothing has nonnegative Hodge-sum change. For the other singular degree-six surfaces the exact remaining issue is the map of the local kernel $K$ into the exterior. In particular, on the defect-four component, $\eta\le1$ rules out Picard drop three even when the exceptional surface has $b_2(E)=3$.

## Scope for a finite transition program

The equalities (5) apply to actual smoothings with the stated single-point exceptional locus, including a nonprimitive contraction. They do not assume that every local smoothing component globalizes. Conversely, the local Milnor data do not prove global smoothability, produce the contraction, or control the number of null divisors after the transition.

These point-centred contractions are excluded from the actual high-volume minimum-selector full-ring model by the accepted cDV criterion. Equations (6)–(7) are therefore results for a broader transition program; they do not remove any of that model's residual null primes. They also do not address simultaneous curve strata, additional isolated exceptional curves outside $E$, or reducible exceptional divisors. The normal-conic problem has a different boundary geometry and is treated separately in [nonprimitive-conic-smoothing-hodge-cost.md](nonprimitive-conic-smoothing-hodge-cost.md).
