# Integral transport and repair of an adjoint model

Date: 2026-10-28. Starting state: 54d1800. Status: new zero-canonical-charge bounded sector, exact smooth-model normalization, and conditional singular-point repairs; pending separate mathematical review. The birational adjoint minimum is used with both nef-big conditions. General models are not assumed to have trivial canonical divisor.

## Result

Let $(T,L)$ attain the [birational adjoint minimum](adjoint-minimum-production.md), and write

$$
A=L-K_T,\qquad \nu=L^3,\qquad \omega=A^3,\qquad
K=K_T^\Omega\ge0.
$$

**Zero-charge theorem.** If

$$
KL^2=0,
\tag{1}
$$

there is a smooth strict Calabi–Yau model $Z$ in the original source's smooth flop class and an integral nef-big Cartier divisor $P$ on $Z$ with

$$
\boxed{P^3=\nu,\qquad \mu_{\rm mov}(Z)=\mu_{\rm adj}(X)=\nu.}
\tag{2}
$$

No Cartier-index multiplication or fractional polarization is used. Outside the already bounded fibred smooth-flop class, the existing minimum-selector degree bounds imply

$$
\boxed{\nu\le729.}
\tag{3}
$$

Thus zero canonical charge at an attained adjoint minimum is a uniformly bounded sector.

For positive charge, a secondary normalization removes every admissible zero-cost smooth blowdown. The remaining degree-zero curve failures have two exact normal bundles and explicit singular endpoints. A separate repair lemma below constructs a smaller integral admissible divisor across a single double-point or index-two contraction when the stated generation and finite-fibre hypotheses hold. Those extra hypotheses are not asserted for every remaining adjoint pencil.

## The zero-charge model and its integral divisor

The divisor $L$ is semiample by effective base-point-freeness. Let

$$
q:T\longrightarrow Y
$$

be its normal ample model, with connected fibres, so for some $k>0$,

$$
kL=q^*H_Y
$$

for an ample Cartier divisor $H_Y$. The morphism is birational because $L$ is big.

Condition (1) forces every component of the effective canonical divisor $K$ to be $q$-exceptional: a prime mapping onto a surface has positive intersection with $L^2$. Consequently the pushed volume form has

$$
K_Y^\Omega=q_*K=0.
\tag{4}
$$

This is a Cartier Weil canonical divisor. On the resolution $T$, and on every further resolution, the same form has nonnegative divisor. Thus $Y$ is Gorenstein canonical.

There is an effective integral Weil divisor $B$ on $Y$ such that

$$
kB\text{ is Cartier},\qquad q^*B=L,\qquad B^3=\nu.
\tag{5}
$$

Here one may choose an effective representative of $L$, available by the [adjoint section bound](adjoint-covering-curve.md), and push it to $Y$. Its $k$th power is a section of $q^*H_Y$ and descends to $H_Y$ because $q_*\mathcal O_T=\mathcal O_Y$. Its divisor downstairs is $kB$, proving the exact equality in (5), not merely numerical equivalence.

Now compare $Y$ with the original smooth Calabi–Yau source $X$. Every prime of $Y$ is represented on $X$: its order of the common volume form is zero by (4), whereas a prime exceptional over smooth $X$ would have positive order. For an ample generated Cartier divisor on $Y$, its integral movable trace on $X$ therefore has the same section ring. The forward inclusion tests the corresponding prime on $X$ for every prime of $Y$; the reverse inclusion pulls back effective sections to a common resolution and pushes them to $X$.

A directed program for that big movable trace consists of smooth Calabi–Yau flops. Its nef endpoint gives a smooth model $Z$ and a projective birational morphism

$$
r:Z\longrightarrow Y.
\tag{6}
$$

This is the same prime-inequality and directed-flop mechanism used in [the source-model argument](source-prime-volume-descent.md#the-actual-crepant-contraction), with the supplied minimal-model and abundance inputs in their ordinary effective-boundary scope. The morphism (6) is crepant because both canonical divisors are zero.

The integrality issue in transporting (5) is decisive. On a common smooth resolution $W$ of $T$ and $Z$, the pullback of $B$ equals the pullback of the integral Cartier divisor $L$ on $T$. It is therefore an integral divisor on $W$. Pushing this divisor to smooth $Z$ gives exactly

$$
P=r^*B.
$$

Its coefficients are integers, so $P$ is Cartier. Since $B$ is ample rational Cartier, $P$ is nef and big, and $P^3=B^3=\nu$. This proves the first assertion of (2). It is not necessary that $B$ itself be Cartier on the singular $Y$.

Every integral big movable class on a smooth Calabi–Yau has a nef-big smooth flop representative, which is admissible for $\mu_{\rm adj}$. Hence $\mu_{\rm adj}(X)\le\mu_{\rm mov}(Z)$. The constructed $P$ gives the reverse inequality at the attained value, proving (2).

## The numerical bound in the zero-charge sector

Suppose the smooth flop class is nonfibred and $\nu\ge730$. The divisor $P$ in (2) is now an actual minimum Calabi–Yau selector. The inherited [covering-curve and moving-surface bounds](selector-volume-deficit.md#the-minimum-selector-one-point-positivity-bound) give

$$
\nu\le27(PC)^3
\quad\text{for every covering curve family},\qquad
P^2S\ge\nu
\quad\text{for every moving prime surface}.
\tag{7}
$$

Thus covering curves have $PC\ge3$, and moving prime surfaces have $P^2S>35$. On the Calabi–Yau model, the adjoint divisor is $P$ itself, with cube $\nu\ge729$. All three alternatives of the [adjoint-minimum theorem](adjoint-minimum-production.md#a-uniform-alternative-at-a-minimum) are excluded. This contradiction proves (3).

The construction has produced an actual integral class on a smooth model before applying (7). It has not applied the Calabi–Yau selector inequalities directly to the original nonminimal $T$.

## A secondary choice of minimizing model

Among pairs with $L^3=\mu_{\rm adj}(X)$, maximize the positive integer $A^3$. This is possible because $A^3\le L^3$: both are nef and $L-A=K\ge0$. Among those pairs, minimize the Picard number. These secondary choices do not change the primary invariant.

A smooth point blowdown with $L$ trivial on its exceptional lines is excluded on this chosen model. Indeed, if $\pi:T=\operatorname{Bl}_pS\to S$ and $L=\pi^*L_0$, then

$$
A=\pi^*A_0-2E,\qquad A_0=L_0-K_S.
$$

Both target divisors are integral. The class $L_0$ is nef and big. For every target curve, its strict transform shows that $A_0$ has nonnegative degree; there is no curve contained in the point centre. Also

$$
A_0^3=A^3+8.
$$

Thus $(S,L_0)$ is admissible with unchanged primary cube and a strictly better secondary cube.

For a smooth curve blowdown $\pi:T=\operatorname{Bl}_CS\to S$ with $L=\pi^*L_0$, put

$$
d=L_0C\ge0,\qquad k=K_SC,\qquad
\alpha=(L_0-K_S)C=d-k,\qquad
n=\deg N_{C/S}=2g(C)-2-k.
$$

Writing $A_0=L_0-K_S$, one has $A=\pi^*A_0-E$. Every curve of $S$ other than $C$ has nonnegative $A_0$-degree, by its strict transform. The divisor $A_0$ is big because $\pi^*A_0=A+E$. Hence

$$
\boxed{(S,L_0)\text{ is admissible}\iff\alpha\ge0.}
\tag{8}
$$

Moreover,

$$
A_0^3-A^3=3\alpha-n,\qquad
A^2E=2\alpha-n\ge0.
\tag{9}
$$

If $\alpha\ge0$, the secondary cube increases unless $\alpha=n=0$. In that neutral case the Picard number decreases. Thus on the secondary-normalized minimizer every such smooth curve blowdown must have $\alpha<0$.

Combining $k\ge d+1$ with $2\alpha-n\ge0$ gives the exact remaining numerical restriction

$$
\boxed{d+1\le k\le2d+2-2g(C),\qquad d\ge2g(C)-1.}
\tag{10}
$$

It is not legitimate to discard the centre curve when testing the target adjoint.

## The two degree-zero curve failures

If additionally $d=L_0C=0$, (10) gives $C\simeq\mathbf P^1$ and $k=1$ or $2$. Split the normal bundle on $\mathbf P^1$. Nefness of $A|_E$ on the two associated sections forces each normal summand degree to be at most $\alpha=-k$. Therefore the only possibilities are

$$
\begin{array}{c|c|c}
k&N_{C/S}&A_0C\\ \hline
1&\mathcal O(-1)\oplus\mathcal O(-2)&-1\\
2&\mathcal O(-2)\oplus\mathcal O(-2)&-2.
\end{array}
\tag{11}
$$

These arise as forced failure types of an actual attempted model transport.

In the first case $E\simeq\mathbb F_1$. For its negative section $s$ and ruling fibre $f$,

$$
E|_E=-s-2f,\qquad L|_E=0,\qquad A|_E=s+f.
$$

Thus $s$ is an ordinary $(-1,-1)$ curve and is both $L$- and $A$-trivial. The nef-big divisor $L+A$ has adjoint difference $2A$, so a multiple is generated. Over its contraction, a small $(K+\epsilon E)$-negative program flops precisely $s$. This produces a smooth projective model preserving both integral classes and both cubes. The transformed surface is

$$
E^+\simeq\mathbf P^2,\qquad
L^+|_{E^+}=0,\qquad A^+|_{E^+}=\mathcal O(1),\qquad
N_{E^+/T^+}=\mathcal O(-2).
\tag{12}
$$

It has a projective contraction to a point of type $\frac12(1,1,1)$. The canonical discrepancy is $1/2$. The divisor $L^+$ descends Cartier, while its target adjoint is only rational Cartier and has cube $A^3+1/2$. This is an index-two singular improvement, not an admissible smooth-model improvement. These point types and the flop geometry are recorded in [Clemens–Kollár–Mori, *Higher dimensional complex geometry*, §5.5 and pp. 33–34](https://www.numdam.org/issue/AST_1988__166__1_0.pdf#page=33).

In the second case $E=\mathbf P^1\times\mathbf P^1$, in base-fibre order, with

$$
E|_E=\mathcal O(-2,-1),\quad
L|_E=0,\quad A|_E=\mathcal O(0,1),\quad
K_T|_E=\mathcal O(0,-1).
\tag{13}
$$

There is an isolated projective contraction of the other ruling. To see projectivity, choose ample $Q$ with $Q|_E=\mathcal O(q_1,q_2)$ and small rational $\epsilon>0$. The divisor

$$
P_0=L+A+\epsilon Q+\frac{\epsilon q_1}{2}E
$$

and its adjoint difference are nef and big. On $E$ they have bidegrees $(0,1+\epsilon(q_2-q_1/2))$ and $(0,2+\epsilon(q_2-q_1/2))$, respectively; outside $E$ they have positive degree on every curve. Base-point-freeness after clearing denominators therefore contracts exactly the other ruling of $E$.

Both $L$ and $A$ descend Cartier. Relative base-point-freeness makes all sufficiently large multiples of each relatively generated; since their degrees on the contracted fibres are zero, those multiples descend, and two consecutive multiples give exact Cartier descent. The needed all-large-multiples statement is [Fujino, Theorem 1.3](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1). Their difference makes the contraction crepant. Its target is Gorenstein canonical with transverse $A_1$ singularities along the image curve, and both cubes are unchanged.

This endpoint is singular: the contracted ruling has exceptional normal degree $-2$, rather than the $-1$ of a smooth curve blowdown. A smooth resolution of the generic transverse $A_1$ singularity reintroduces a divisor. No alternative smooth charge-removing contraction is asserted.

## A point-polarization lemma

There is a useful repair under additional global positivity. Let $f:T\to Y$ be a point blowup with exceptional divisor $E$, with $T$ smooth, $I_p\mathcal O_T=\mathcal O_T(-E)$, and $-E|_E$ ample. Let $B$ be a generated Cartier divisor on $Y$. Assume its morphism has no positive-dimensional fibre through $p$. Then

$$
f^*B-E\text{ is nef}.
\tag{14}
$$

For a curve outside $E$, a hyperplane through the image of $p$ and avoiding the image of that curve gives $B$-degree at least its $E$-intersection. A $B$-null curve cannot pass through $p$ by hypothesis. On $E$, (14) follows from $-E|_E$ ample. This proves nefness on every curve. Positive cube then gives bigness.

Generation alone, without the finite-fibre condition at $p$, does not prove (14).

## Integral repairs across a single singular point

Suppose an actual adjunction candidate on a smooth $T$ has

$$
M\text{ integral nef and big},\qquad
N=K_T+M\text{ big},\qquad
\operatorname{vol}(N)<\nu_{\rm old},
\tag{15}
$$

where $\nu_{\rm old}$ is the cube to be improved. The [adjoint-pencil construction](adjoint-pencil-production.md) supplies such candidates when its stated additional nef hypothesis holds. Consider a single point contraction $f:T\to Y$, with $Y$ smooth away from that point, such that $M=f^*M_0$ for an actual Cartier divisor $M_0$.

For the blowup of an ordinary double point or the smooth-source quadric-cone double point, assume

$$
K_T=f^*K_Y+E,\qquad E^3=2,\qquad
N_0=K_Y+M_0\text{ nef and big Cartier}.
$$

These identities follow from adjunction for the multiplicity-two hypersurface blowup; they are cases E3 and E4 in the cited classification. If $M_0$ is generated, its morphism has finite fibre at $p$, and $M_0^3>2$, then

$$
\boxed{
L_{\rm new}=f^*N_0=N-E,\qquad
L_{\rm new}-K_T=M-E
}
\tag{16}
$$

are integral nef-big divisors. The adjoint cube is $M_0^3-2>0$ by (14), and

$$
L_{\rm new}^3=N_0^3=\operatorname{vol}(N)<\nu_{\rm old}.
\tag{17}
$$

Thus a projective small resolution of the singular target is unnecessary under these explicit positivity hypotheses.

For the blowup of a point of type $\frac12(1,1,1)$, one has

$$
K_T=f^*K_Y+\tfrac12E,\qquad E^3=4.
$$

Assume $N_0=K_Y+M_0$ is nef and big, and both $M_0$ and $2N_0$ are generated with finite fibre at $p$. If $M_0^3>4$ and $N_0^3>1/2$, then the rounded divisor

$$
\boxed{
L_{\rm new}=K_T+M-E
=f^*N_0-\tfrac12E
=\frac{f^*(2N_0)-E}{2}
}
\tag{18}
$$

is integral Cartier on the smooth $T$. The last equality and (14) make it nef; its adjoint is again $M-E$, nef and big. The exact cube is

$$
L_{\rm new}^3=N_0^3-\tfrac12
<\operatorname{vol}(N)<\nu_{\rm old}.
\tag{19}
$$

Here $\operatorname{vol}(N)=N_0^3$ because $N=f^*N_0+\frac12E$. The half-unit subtraction in (19) is compatible with an integral cube on $T$; no index multiplication has occurred.

These are actual admissible integral classes whenever the displayed target data are available. They concern a single singular point. Several points require a simultaneous nef test for the full exceptional sum, not separate applications of (14).

## Remaining scope

The zero-charge theorem gives a new bounded sector by actual integral transport to a smooth Calabi–Yau model. The secondary model choice removes dispensable smooth blowdowns and identifies the two essential degree-zero curve failures. Their singular endpoints retain the stated index and resolution costs.

The repairs (16) and (18) show exactly how a singular adjunction contraction can yield a smaller integral admissible class. Generation and finite-fibre positivity of the descended polarizations have not been produced for every remaining $K$-negative, $M$-null centre. Positive canonical charge, simultaneous exceptional support, and those missing positivity conditions remain open. No unrestricted bound for the adjoint minimum or for Hodge numbers is claimed.
