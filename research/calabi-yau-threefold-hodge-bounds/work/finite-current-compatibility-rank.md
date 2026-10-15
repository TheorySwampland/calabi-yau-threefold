# Finite current compatibility bounds the Lorentz rank

Date: 2026-10-16, batch 30. Status: new analytic deductions from the accepted Lorentz-face and numerical-dimension-one current results, pending separate independent review. The earlier simultaneous smooth positive lift is not assumed. No arbitrary nef abundance theorem is used.

Batch-thirty-three update: [the minimal-current and essential-set obstruction](minimal-current-and-essential-set-obstruction.md) proves that nonrigidity persists even among currents with minimal singularities; the Lorentz interior has a continuum of independent zero-Lelong minimal currents when radical rank is at least four. Separately, two smooth semipositive representatives of a rational null class force a Zariski-dense Koike essential set at the noneffective endpoint. Neither premise supplies finite compatibility.

Batch-thirty-two update: [the harmonic representative obstruction](directional-chern-weil-and-harmonic-obstruction.md) proves that a nonzero square-zero semipositive harmonic form on a compact Ricci-flat Kähler manifold is parallel. Such a form is impossible on the simply connected source, so harmonic representatives cannot supply the boundary-positive compatibility used here. The conditional current theorem itself is unchanged.

## Result and exact hypothesis

Let $g:X\to Y$ be the smooth crepant source of the canonical endpoint. Identify the space $W$ of [The radical nef face is a Lorentz cone](lorentz-radical-nef-face.md) with its pullback to $H^{1,1}(X,\mathbf R)$. It has dimension $r+1$, a rational form $Q$ of signature $(1,r)$, and

$$
Q(D,D)=1,\qquad
\mathcal C=\{A:Q(A,A)\ge0,\ Q(D,A)\ge0\}.
$$

The accepted geometric inputs are that every class of $\mathcal C$ is nef, $D^2\ne0$, and every nonzero rational boundary class $L$ has numerical dimension one and is nonsemiample. Consequently every closed positive current in $L$ has zero Lelong numbers, by [Nef divisor of numerical dimension one](nef-dimension-one.md#current-and-cohomology), using [Lazić–Oguiso–Peternell, Theorem 3.8](https://arxiv.org/html/1601.01273#S3). Scaling a rational class to a Cartier class does not affect this conclusion.

The following statements hold.

1. A real-linear choice of closed current representatives on $W$ that is positive on the whole cone $\mathcal C$ forces $r\le3$. No smoothness, bounded potential, or a priori wedge product of the chosen currents is required.
2. In fact, it is enough to choose positive currents compatibly for a particular finite set of rational boundary classes. The necessary finite set and compatibility condition are specified below.
3. If a single class in the relative interior of $\mathcal C$ contains a unique closed positive current, then $r\le3$.
4. Therefore, if $r\ge4$, every interior class is nonrigid as a positive-current class. Moreover a fixed finite set of boundary classes has a uniform obstruction to simultaneous almost-positive smooth representatives, including harmonic representatives for any sequence of Ricci-flat metrics.

These conclusions replace smooth semipositivity by finite compatibility of positive currents, and then by uniqueness in one interior class. Neither finite compatibility nor uniqueness has been proved at the endpoint. The last statement is an unconditional consequence if a large radical exists, not an exclusion of that possibility.

## A finite set that detects the quadratic form

For the rank bound only $r\ge4$ needs to be excluded. In this case [the rational-boundary theorem](rational-boundary-rays-of-lorentz-face.md) supplies a dense set of rational isotropic rays. Normalize their vectors by

$$
\ell(L):=Q(D,L)=1.
$$

Choose rational future isotropic vectors $L_1,\ldots,L_N$ such that:

* $D$ lies in the interior, in $W$, of the finite cone $P=\sum_j\mathbf R_{\ge0}L_j$;
* every real quadratic form $f$ on $W$ with $f(L_j)=0$ for every $j$ is a scalar multiple of $Q$.

Such a set exists. To see this first over the reals, use coordinates $A=(a,z)$ with $D=(1,0)$ and $Q(A,A)=a^2-\|z\|^2$. Take

$$
(1,\pm e_i)\quad(1\le i\le r),
\qquad
\left(1,\frac{e_i+e_j}{\sqrt2}\right)\quad(i<j).
\tag{1}
$$

The first $2r$ vectors put $D$ in the interior of their cone. Write a quadratic form as $f(a,z)=\alpha a^2+2a\lambda(z)+B(z,z)$. Its values at $(1,\pm e_i)$ force $\lambda=0$ and $B(e_i,e_i)=-\alpha$; the remaining values force $B(e_i,e_j)=0$. Thus $f=\alpha Q$.

There are $N=2r+r(r-1)/2=\dim\operatorname{Sym}^2(W^*)-1$ vectors in (1). Both the interior condition and maximal rank of these evaluation conditions are open. Approximate (1) by normalized rational boundary vectors to obtain the required rational set.

**Finite compatibility** means that one can choose positive closed currents $T_j\in L_j$ which obey all the linear relations of their classes:

$$
\sum_j a_jL_j=0\quad\Longrightarrow\quad\sum_j a_jT_j=0.
\tag{2}
$$

Equivalently, these choices extend to a real-linear map

$$
T:W\longrightarrow\{\text{closed real $(1,1)$-currents on }X\},
\qquad [T(A)]=A,
\tag{3}
$$

with $T(L_j)\ge0$. Positivity of $T$ outside the finite cone $P$ is not part of this hypothesis. Because the classes are rational, it would suffice in (2) to impose rational relations.

## Linear smoothing of this finite family

Fix a Kähler form $\omega$ on $X$, with class $H$. Choose smooth closed representatives $\alpha(A)$ linearly in $A$. The $dd^c$ lemma for currents gives potentials $u(A)$ with

$$
T(A)=\alpha(A)+dd^cu(A).
$$

Normalize their mean against a fixed smooth volume measure. They then depend linearly on $A$.

Use the same exponential convolution on every potential. [Demailly, *Regularization of closed positive currents of type (1,1) by the flow of a Chern connection*, formula (3.1) and Theorem 4.1](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/regularization_flow.pdf#page=6) gives smooth cohomologous forms

$$
S_\epsilon(A)=\alpha(A)+dd^c R_\epsilon u(A),
\tag{4}
$$

where the convolution operator $R_\epsilon$ is linear. For a positive current with zero Lelong numbers, that theorem bounds the negative part by a quantity tending uniformly to zero: its continuous scale-dependent Lelong bounds decrease pointwise to zero and hence uniformly on compact $X$. There are only finitely many $T(L_j)$, so there is a common $\eta_\epsilon\downarrow0$ such that

$$
S_\epsilon(L_j)\ge-\eta_\epsilon\omega
\quad\text{for every }j.
\tag{5}
$$

Here a sufficiently large multiple of $\omega$ supplies the fixed tangent-curvature bound required by the theorem. No curvature sign on $X$ is imposed. The harmless constants added to make regularized potentials monotone have zero $dd^c$ and do not affect linearity of (4).

Set

$$
\sigma_\epsilon(A)
=S_\epsilon(A)+\eta_\epsilon\ell(A)\omega.
\tag{6}
$$

This is still a real-linear map. It is positive on $P$, and

$$
[\sigma_\epsilon(A)]=A+\eta_\epsilon\ell(A)H.
\tag{7}
$$

In particular $\sigma_\epsilon(D)\ge0$. Boundary square-zero gives

$$
\int_X\sigma_\epsilon(L_j)^2\wedge\omega
=2\eta_\epsilon L_jH^2+\eta_\epsilon^2H^3\longrightarrow0,
\tag{8}
$$

whereas

$$
\int_X\sigma_\epsilon(D)^2\wedge\omega
=(D+\eta_\epsilon H)^2H\longrightarrow D^2H>0.
\tag{9}
$$

All integrands in (8) and (9) are nonnegative. Hence there are points $x_\epsilon$ where the denominator below is positive and

$$
\frac{\sum_j\sigma_\epsilon(L_j)^2\wedge\omega}
{\sigma_\epsilon(D)^2\wedge\omega}(x_\epsilon)
\longrightarrow0.
\tag{10}
$$

Indeed, one can choose a point where this ratio is at most the ratio of the total integrals. This argument never forms an intersection product of the original singular currents.

## A principal minor detects the entire Lorentz space

The following argument replaces the smooth pointwise rank-two step in [A semipositive lift would bound the Lorentz rank](semipositive-lift-lorentz-rank.md).

At $x_\epsilon$ put $P_\epsilon=\sigma_\epsilon(D)_{x_\epsilon}$. Since $D$ is interior to $P$, for every fixed $A\in W$ there is a constant $b_A$ independent of $\epsilon$ such that $b_AD\pm A\in P$. Consequently

$$
-b_AP_\epsilon\le\sigma_\epsilon(A)_{x_\epsilon}
\le b_AP_\epsilon.
\tag{11}
$$

A semipositive Hermitian form which has zero value on a vector also has zero mixed pairings with that vector. Applying this to both sides of (11) shows that every $\sigma_\epsilon(A)_{x_\epsilon}$ annihilates $\ker P_\epsilon$.

The positivity in (10) means that $k:=\operatorname{rank}P_\epsilon$ is at least two. Passing to a subsequence, $k$ is fixed and is either two or three. Choose an $\omega$-orthonormal frame diagonalizing $P_\epsilon$, with positive eigenvalues $p_{1,\epsilon},\ldots,p_{k,\epsilon}$. On its range define

$$
B_\epsilon(A)
=P_\epsilon^{-1/2}\sigma_\epsilon(A)_{x_\epsilon}P_\epsilon^{-1/2}.
$$

Then $B_\epsilon(D)=I_k$, the matrices $B_\epsilon(L_j)$ are semipositive, and (11) bounds $B_\epsilon$ on a fixed basis of $W$. After a further subsequence, these linear maps converge to a linear map $B:W\to\operatorname{Herm}_k(\mathbf C)$.

For a pair of indices $a<b$, write $B_\epsilon(A)[a,b]$ for the corresponding principal $2\times2$ block and put

$$
w_{ab,\epsilon}
=\frac{p_{a,\epsilon}p_{b,\epsilon}}
{\sum_{u<v}p_{u,\epsilon}p_{v,\epsilon}}.
$$

The principal-minor formula for the wedge square gives

$$
\frac{\sigma_\epsilon(A)^2\wedge\omega}
{\sigma_\epsilon(D)^2\wedge\omega}(x_\epsilon)
=\sum_{a<b}w_{ab,\epsilon}\det B_\epsilon(A)[a,b].
\tag{12}
$$

These weights are nonnegative and sum to one. Pass to limits $w_{ab}$. For each $j$, equations (10) and (12) give

$$
\sum_{a<b}w_{ab}\det B(L_j)[a,b]=0.
\tag{13}
$$

Every determinant in (13) is nonnegative, since $B(L_j)\ge0$. Choose a pair $(a,b)$ with $w_{ab}>0$. The quadratic polynomial

$$
f(A)=\det B(A)[a,b]
$$

therefore vanishes at every $L_j$. By their defining property, $f=\lambda Q$. Evaluation at $D$, whose block is $I_2$, gives $\lambda=1$. Thus

$$
\det B(A)[a,b]=Q(A,A)\quad\text{for all }A\in W.
\tag{14}
$$

If the block map kills $A$, polarization of (14) gives $Q(A,A')=0$ for every $A'\in W$. Nondegeneracy of $Q$ gives $A=0$. Hence

$$
W\hookrightarrow\operatorname{Herm}_2(\mathbf C),
\qquad\boxed{\dim W\le4.}
\tag{15}
$$

This contradicts $r\ge4$ and proves the finite-compatibility criterion. Notice that no limit current was asserted smooth, no absolutely continuous mass was assumed nonzero, and no continuity theorem for products of singular currents was needed.

## One rigid interior class is sufficient

Call a pseudoeffective class rigid if it contains exactly one closed positive current. The elementary inheritance principle for subcurrents is also recorded in [Lazić–Xie, Remark 3.1](https://afst.centre-mersenne.org/item/10.5802/afst.1852.pdf#page=8).

Suppose $B\in\operatorname{relint}\mathcal C$ is rigid. For any $A\in\mathcal C$, choose $t>0$ with $tB-A\in\mathcal C$, and choose a positive current $U$ in $tB-A$. If $T_0,T_1$ are positive currents in $A$, then $T_i+U$ both represent $tB$. Rigidity of $B$ gives $T_0=T_1$.

Thus every class in $\mathcal C$ is rigid. Its unique currents obey addition and positive scalar multiplication, because sums and positive multiples remain positive representatives of the corresponding classes. Extend by differences to $W=\mathcal C-\mathcal C$. This produces a linear current map positive on the whole cone, and in particular finite compatibility. Consequently

$$
\boxed{\text{one rigid interior class}\quad\Longrightarrow\quad r\le3.}
\tag{16}
$$

Equivalently, a hypothetical $r\ge4$ forces every interior class to contain at least two distinct positive currents. For the finite family above, every choice of positive currents $T_j\in L_j$ then violates at least one rational relation among the $L_j$.

The hypothesis in (16) concerns uniqueness of the current, not uniqueness of a Ricci-flat metric in a Kähler class. Those are different assertions.

## A uniform obstruction for harmonic representatives

The proof from (6) onward only uses a sequence of linear smooth representative maps with

$$
S_\epsilon(L_j)\ge-\eta_\epsilon\omega,
\qquad\eta_\epsilon\to0.
$$

Therefore, if $r\ge4$, there is a number $\eta_0>0$, depending on the fixed classes and $\omega$, such that no real-linear smooth cohomological representative map $S$ satisfies

$$
S(L_j)\ge-\eta_0\omega\quad\text{for every }j.
\tag{17}
$$

Otherwise a sequence with errors tending to zero would repeat the proof and contradict (15). Individually, each $L_j$ does admit almost-positive smooth representatives by nefness. Equation (17) concerns simultaneous representatives respecting the same finite linear relations.

For every Kähler metric $\omega_t$, the map taking a class to its harmonic real $(1,1)$ representative is linear. Thus (17) applies, in particular, to every Ricci-flat metric in a degenerating family. At least one of the finitely many boundary representatives retains a negative direction of size greater than $\eta_0$ when measured against the fixed background $\omega$.

This does not measure negativity against the changing metric $\omega_t$. No uniform comparison between $\omega_t$ and $\omega$ is available in the collapsing situation. Small Chern–Weil curvature energy consequently does not, by itself, supply the missing simultaneous positivity estimate.

## A metric consequence of nonrigidity

There is a further consequence using only the dimension-independent Green-function estimate in [Fu–Ouyang, Proposition 4.1 and Corollary 4.5](https://arxiv.org/html/2609.33632v1#S4.SS2), a September 2026 preprint. For a nonrigid nef class $B$ on a fixed Calabi–Yau manifold, that estimate gives a constant $c_B>0$ such that

$$
\operatorname{diam}\bigl(X,\operatorname{CY}(B+\kappa)\bigr)\ge c_B
\tag{18}
$$

for every Kähler class $\kappa$. Only their Green-function argument is used here; no K3-specific converse or collapse classification is imported. The estimate compares two distinct positive currents through their mean-zero potential difference against the fixed holomorphic-volume probability measure.

Combining (16) with (18), if $r\ge4$, every interior class has this diameter lower bound. Conversely, collapse to a point along any Kähler perturbations of one interior class would imply $r\le3$.

For $B=D$ and $\kappa=tH$ on the smooth source,

$$
\operatorname{Vol}(\operatorname{CY}(D+tH))
=\frac{(D+tH)^3}{6}
=\frac{D^2H}{2}\,t+O(t^2).
$$

Consequently the volume-one normalization has diameter at least a positive constant times $t^{-1/6}$ when $r\ge4$. This is a necessary metric degeneration for a large radical, not a contradiction or a uniform estimate across all threefolds.

## Remaining geometric step

The smooth-lift hypothesis has been removed from the rank argument. Its replacement is finite compatibility of singular positive currents; current uniqueness in one interior class is a sufficient scalar condition for that compatibility. The endpoint supplies existence and zero Lelong numbers for the individual rational boundary currents, but it does not supply compatibility of their potentials or uniqueness in an interior class.

Neither separate regularization nor harmonic projection repairs this distinction: separate regularization does not preserve the required linear relations, while (17) shows that a large radical would obstruct simultaneous harmonic almost-positivity against a fixed background. Non-pluripolar products alone were not used to infer pointwise ranks.

An unconditional radical bound would follow by proving finite compatibility, proving rigidity of one interior class, or supplying a metric condition that forces such rigidity. None of those additional assertions is established here. The uniform Hodge-bound problem remains unresolved.
