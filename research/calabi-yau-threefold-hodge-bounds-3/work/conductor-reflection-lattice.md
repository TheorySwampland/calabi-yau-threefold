# Finite semismooth repair with a bounded conductor count

Date: 2026-11-01. Tenth natural batch, with Owner's renewed quota-pause instruction retained. In the explicit semismooth conductor sector below, the conductor Hodge budget bounds every normalization-changing repair. Between those finitely many changes, the ordinary root argument terminates on the current fixed normalization. This gives an actual integral nef repair without assuming global normality. It does not assert descent of every divisor to the original normalization lattice, and does not assert existence of a semismooth member in the unrestricted residual. New deductions await separate mathematical review.

## The stable geometric scope

Retain the actual elliptic blowup and divisor classes

$$
W=\operatorname{Bl}_C X,\qquad
P=\pi^*H,\qquad E=K_W,\qquad
M=P-E\text{ nef},\qquad Q=P-2E,
\qquad V=H^3>45.
\tag{1}
$$

Here $X$ is smooth strict CY, $H$ is ample, and the supplied smooth elliptic witness has $HC=1$ and degree-zero normal bundle. Suppose an actual member $S\in|Q|$ is integral, and its nonnormal locus is a finite disjoint union of smooth curves

$$
\Gamma_1,\ldots,\Gamma_c\subset S,
\qquad \Gamma_i\cap E=\varnothing.
\tag{2}
$$

Assume $S$ is semismooth along this whole locus: every local singularity there is an ordinary double crossing or a pinch point. It is normal away from these curves; isolated normal hypersurface singularities elsewhere are allowed. These are explicit hypotheses on an actual member, not consequences of generic smoothness or a leading quadratic normal form.

Set

$$
d_i=Q\Gamma_i=P\Gamma_i>0,
\qquad g_i=g(\Gamma_i).
\tag{3}
$$

The equalities and positivity use (2), $K_W=E$, and ampleness of the original $H$.

Normalize $S$ and take the minimal resolution of its normalization. Denote the resulting smooth surface by $Y$, the composite map to $S$ by $f$, and put

$$
L=f^*(M|_S),\qquad B=f^*(K_W|_S),\qquad s=V-5>40.
$$

The actual intersection data are

$$
L^2=s,\qquad B^2=-1,\qquad LB=3.
\tag{4}
$$

The normalization-duality argument of [nonnormal-negative-curve.md](nonnormal-negative-curve.md) gives $K_Y=L-Z$ with $Z$ effective. Its conductor part is reduced near (2). The singularities of the normalization lie away from that conductor.

## The actual repair operation

At each completed stage, retain the actual integral strict surface $S_j\in|Q_j|$ in the smooth projective threefold $W_j$, with

$$
K_{W_j}+Q_j=g_j^*M.
\tag{5}
$$

For a negative curve which is generically in the smooth locus, the retained Hodge calculation gives a smooth rational strict transform $D$ on the resolved normalization with

$$
LD=0,\qquad BD=1,
\qquad (D^2,ZD)=(-2,0)\text{ or }(-1,1).
\tag{6}
$$

The $(-2,0)$ curve avoids the conductor and every non-Du-Val exceptional cycle. Its image is a smooth rational ambient centre, and the existing Du Val repair applies locally. The resolved normalization remains fixed and the change of $B$ is an effective integral root $R$ with

$$
R^2=-2,\qquad BR=1,\qquad LR=0.
\tag{7}
$$

For the $(-1,1)$ curve, Yau's inequality and the Cartier projection budget exclude a normal non-Du-Val encounter, exactly as in [canonical-cycle-curve.md](canonical-cycle-curve.md). It cannot meet a separate Du Val point either: its fundamental cycle has square $-2$, is orthogonal to $L,B$, and intersects $D$ positively, so projection to their span costs at least two, contradicting $1+9/s<3/2$. Thus its only singular encounter is one transverse point of the conductor. The normalization map makes its image smooth at an ordinary double crossing; at a pinch point the normalization coordinates give the same conclusion.

The checked operations are recorded in [pinch-wall-repair.md](pinch-wall-repair.md):

* At an ordinary double crossing, one ambient blowup suffices. On normalization, $\beta:Y'\to Y$ blows up the opposite conductor preimage, and
  $$
  L'=\beta^*L,\qquad B'=\beta^*(B+D)+e.
  \tag{8}
  $$
* At a pinch point, blow up the curve and then its strict transform once more. On normalization, $\beta:Y'\to Y$ is one point blowup, and the completed block gives
  $$
  L'=\beta^*L,\qquad B'=\beta^*(B+2D).
  \tag{9}
  $$

Here $e$ is the new normalization exceptional curve. The two centres in the pinch block, and the single centre in the double-crossing block, all have

$$
Q_jD_j=-1,\qquad K_{W_j}D_j=1,
\qquad \deg N_{D_j/W_j}=-3.
\tag{10}
$$

Every ambient blowup is consequently projective and preserves the strict-surface cube, the canonical intersection, and (5). The local equations show that the strict surface remains integral and semismooth along its transformed conductor. Each $\Gamma_i$ stays smooth and unchanged as an abstract curve; the different conductor curves stay disjoint. At a pinch, the pinch point moves onto the new exceptional curve. Normal singularities away from the centre are untouched, and every met normal singularity is handled by the Du Val calculation.

Thus the geometric hypotheses required to repeat these operations are stable. No contraction of an arbitrarily chosen curve ray is being assumed: the operations are ordinary blowups of actual smooth curves in a smooth projective threefold.

## The conductor cannot become negative

Let $F_i$ be the full reduced conductor above $\Gamma_i$ on $Y$. It may be disconnected; its total map to $\Gamma_i$ has degree two. Initially,

$$
LF_i=2d_i,\qquad BF_i=0,\qquad
F_i^2=-d_i+4g_i-4.
\tag{11}
$$

For the last equality, blow up $\Gamma_i$ in the ambient threefold. The strict surface is its normalization near this curve and has multiplicity-two subtraction. If $G$ is the ambient exceptional divisor, then

$$
F_i^2=G^2(\pi^*S-2G)
=-d_i+2\deg N_{\Gamma_i/W}
=-d_i+4g_i-4,
$$

since $K_W\Gamma_i=0$. This calculation uses the total conductor and therefore also covers a disconnected normalization preimage.

Suppose $n_i$ completed conductor blocks have occurred on this component. Both (8) and (9) give

$$
F_i'=\beta^*F_i-e,\qquad
(F_i')^2=F_i^2-1,\qquad B'F_i'=BF_i+2.
$$

Ordinary root repairs are disjoint from the conductor and do not change these numbers. Thus at every completed stage

$$
\boxed{
LF_i=2d_i,\qquad BF_i=2n_i,\qquad
F_i^2=-d_i+4g_i-4-n_i,\qquad
Q_j\Gamma_i=d_i-n_i.
}
\tag{12}
$$

Apply Hodge index to the projections of $B$ and $F_i$ into $L^\perp$. Using $g_i\ge0$ gives

$$
s(4n_i^2-n_i-d_i-4)
\le4d_i^2+24n_id_i+9d_i+9n_i+36.
\tag{13}
$$

If this conductor first became negative, its completed count would be $n_i=d_i+1$. Equation (13) would then force

$$
s\le
\frac{28d_i^2+42d_i+45}{4d_i^2+6d_i-1}
=7+\frac{52}{4d_i^2+6d_i-1}
\le\frac{115}{9}<40,
$$

contrary to (4). Therefore

$$
\boxed{0\le n_i\le d_i,\qquad Q_j\Gamma_i\ge0.}
\tag{14}
$$

This is a direct conductor calculation. It does not apply the off-conductor classification (6) to a component of $Z$. A pinch block is treated as a completed two-step operation; its second prescribed centre remains available from the local calculation, so the contradiction at the completed stage does not assume nonnegativity during its intermediate step.

In particular there are at most $\sum_i d_i$ normalization-changing blocks, involving at most $2\sum_i d_i$ ambient curve blowups. This bound depends on the actual member; no uniform bound for the $d_i$ is asserted.

## Why the original numerical lattice is insufficient

The pinch formula (9) descends to the old surface after that completed block. The ordinary-double formula (8) does not: its extra exceptional coefficient is nonzero. Thus it is false in general that every completed semismooth repair remains a reflection on the original normalization's numerical lattice.

There is a second obstruction even if only pinch blocks have occurred. Suppose a later negative $(-2)$-curve $R$ meets a previously created $B$-null exceptional $e$ once. The ordinary update $B\mapsto B+R$ makes

$$
(B+R)e=1.
$$

The updated class no longer descends through that exceptional curve. The negative-definite intersection matrix with $R^2=-2$, $e^2=-1$, $Re=1$ is compatible with the available projection budget, so descent cannot simply be restored by that budget alone.

The finite count (14) avoids this issue: it bounds all changes of normalization, rather than asserting a fixed original lattice throughout the process.

## Termination between the finitely many changes

On any interval containing only ordinary repairs, the current resolved normalization $Y_j$ is fixed. Its positive-square nef class $L_j$ has only finitely many null curves: a decomposition of a positive multiple of $L_j$ into an ample rational divisor plus an effective divisor puts them in a finite support.

Their numerical span is a negative-definite integral lattice. Every ordinary step changes $B$ by the effective nonzero root (7), preserves $B^2=-1$ and $LB=3$, and therefore preserves the norm of its projection to this lattice. A fixed lattice coset has only finitely many points of that norm. Meanwhile, intersection with a fixed ample divisor on $Y_j$ strictly increases under each effective root addition. No class can recur, so an interval of ordinary repairs is finite.

If the entire process were infinite, (14) would leave an infinite ordinary tail after its last conductor block. The preceding fixed-surface argument excludes that tail. Hence the full process terminates, despite the necessary changes of normalization.

## The resulting integral nef divisor

**Theorem.** Under (1)–(3), a finite sequence of ordinary blowups along smooth rational curves produces a smooth projective threefold $g:W'\to W$ and an actual integral strict surface $A$ such that

$$
\boxed{
A\text{ is nef-big},\qquad
A^3=V-12,\qquad K_{W'}A^2=4,\qquad
K_{W'}+A=g^*M.
}
\tag{15}
$$

At termination the conductor curves have nonnegative degree by (14), and no negative curve remains outside them. Curves outside the effective divisor $A$ already have nonnegative intersection with it. Thus $A$ is nef; its preserved positive cube makes it big. Formula (10) and the ordinary curve-blowup identities prove the numerical equalities in (15).

Every chosen centre has strict-surface degree $-1$, so all complete degree-one sections vanish on it. Each blowup therefore transports the whole degree-one section space. Equation (5) transports the complete adjoint ring in every degree. In particular the same adjoint volume $V-3$ and the same retained $\beta,\gamma$ competitors as in the normal-member repair are obtained.

The theorem removes global normality in this precise semismooth sector. It retains the existence of an actual integral member, smooth disjoint conductor curves initially avoiding $E$, and only ordinary-double or pinch behavior along them. Conductor intersections with $E$, worse nonnormal singularities, recovery of a complete divisor on a smooth CY source, and the unrestricted Hodge bound remain outside the conclusion.
