# Hodge descent through the quadratic canonical quotient

Date: 2026-10-28. Starting state: `876fc24`. Status: new exact source-to-quotient Hodge comparison, an explicit projective crepant resolution, and a combined integral-volume descent; pending separate mathematical review. The statements retain the actual regular symplectic involution. No analogous assertion for a non-Galois cubic field is made.

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, and let $\tau\ne1$ be a regular involution satisfying $\tau^*\Omega_X=\Omega_X$. This is the actual endpoint of the positive-geometric-genus quadratic Picard-one branch in [canonical-field-descent.md](canonical-field-descent.md). Put

$$
T=X/\langle\tau\rangle,\qquad
\operatorname{Fix}(\tau)=\coprod_{i=1}^{k}C_i,\qquad
g=\sum_{i=1}^{k}g(C_i),
$$

where the empty fixed locus is allowed.

## Result

There is an actual smooth projective crepant resolution $r:Z\to T$, and $Z$ is again strict Calabi–Yau. Its Hodge numbers satisfy

$$
\boxed{
h^{1,1}(Z)=1+k,\qquad
h^{2,1}(Z)=h^{2,1}(X)^\tau+g,
}
\tag{1}
$$

where $h^{2,1}(X)^\tau$ denotes the dimension of the invariant subspace. The unknown anti-invariant source summand can be eliminated:

$$
\boxed{
h^{2,1}(X)=2h^{2,1}(Z)+k-3g-1.
}
\tag{2}
$$

Writing $s(W)=h^{1,1}(W)+h^{2,1}(W)$, this gives

$$
\boxed{
s(X)=2h^{2,1}(Z)+h^{1,1}(Z)-1-3g
\le2s(Z)-2.
}
\tag{3}
$$

Thus a uniform Hodge bound for these resolved quotients transfers to the original sources, with no separate bound for the number or genera of their fixed curves. The comparison retains all crepant exceptional contributions.

For the actual canonical field, the descended integral Weil divisor $B$ satisfies $q^*B\sim H$, $2B$ Cartier, and $B^3=V/2$, where $V=H^3$ is the source minimum. Rounding $r^*B$ and removing its fixed divisor produces an integral big movable class on $Z$ of volume at most $V/2$. Consequently

$$
\boxed{\mu_{\mathrm{mov}}(Z)\le V/2,}
\tag{4}
$$

including the index-two case. Formula (4) changes the source field; it does not contradict the minimum on the original $X$.

## The actual projective crepant resolution

Finite-order analytic linearization and $\tau^*\Omega_X=\Omega_X$ force the tangent eigenvalues at a fixed point to be $(1,-1,-1)$. Three eigenvalues $1$ would make $\tau$ locally, hence globally, the identity. Therefore the fixed locus consists exactly of disjoint smooth curves, with no isolated fixed points or fixed divisors. This is also the fixed-locus description in [Favale, *Calabi–Yau quotients with terminal singularities*, Proposition 2.1](https://arxiv.org/pdf/1306.3555#page=8).

Blow up their union:

$$
b:W=\operatorname{Bl}_{C}X\longrightarrow X,
\qquad E=\mathbf P(N_{C/X}).
$$

The involution lifts and fixes $E$ pointwise, because it is scalar $-1$ on the normal bundle. In local coordinates

$$
C=(x=y=0),\qquad
\tau(z,x,y)=(z,-x,-y),
$$

the blowup chart $y=xt$ has action

$$
\tau(z,x,t)=(z,-x,t).
$$

Its quotient is smooth, with coordinates $(z,u=x^2,t)$. The other blowup chart has the same description, and the action is free away from $E$. Thus $Z=W/\langle\tau\rangle$ is smooth.

The quotient $T$ is locally

$$
uv=w^2,\qquad u=x^2,\quad v=y^2,\quad w=xy.
$$

The map from the displayed smooth chart is

$$
(z,u,t)\longmapsto(z,u,ut^2,ut),
$$

which is a chart of the blowup of the ideal $(u,v,w)$. Hence globally

$$
\boxed{Z\simeq\operatorname{Bl}_{\operatorname{Sing}(T)}T.}
\tag{5}
$$

In particular the resolution is projective. When the fixed locus is empty, $Z=T$ and the original quotient is finite étale.

To check crepancy and triviality without a possible torsion ambiguity, write

$$
\Omega_X=h(z,x,y)\,dz\wedge dx\wedge dy
$$

with $h$ an invariant unit. On the blowup chart,

$$
b^*\Omega_X=xh(z,x,xt)\,dz\wedge dx\wedge dt.
$$

The unit $h(z,x,xt)$ is even in $x$, say $H_0(z,u,t)$. Therefore this form descends to

$$
\frac12 H_0(z,u,t)\,dz\wedge du\wedge dt,
$$

which is nowhere zero. The local forms glue to the descended form away from the exceptional divisor. The hypersurface description makes $T$ Gorenstein, and this calculation proves $K_Z=r^*K_T\simeq\mathcal O_Z$.

## The quotient and blowup cohomology

Let $\widetilde q:W\to Z$ be the finite quotient. Proper base change and finite fibres give $R^j\widetilde q_*\mathbf Q_W=0$ for $j>0$. Each fibre is a single involution orbit, so

$$
(\widetilde q_*\mathbf Q_W)^\tau=\mathbf Q_Z.
$$

Averaging is exact over $\mathbf Q$, and pullback therefore identifies

$$
H^n(Z,\mathbf Q)\simeq H^n(W,\mathbf Q)^\tau
\tag{6}
$$

as rational Hodge structures. The branch divisor is included in this argument; étaleness of $W\to Z$ is not asserted.

The smooth-curve blowup decomposition is

$$
H^n(W,\mathbf Q)
\simeq b^*H^n(X,\mathbf Q)
\oplus H^{n-2}(C,\mathbf Q)(-1).
$$

The second summand is invariant because it is realized by the exceptional divisor, which the lifted involution fixes pointwise. Thus

$$
\boxed{
H^n(Z,\mathbf Q)
\simeq H^n(X,\mathbf Q)^\tau
\oplus H^{n-2}(C,\mathbf Q)(-1).
}
\tag{7}
$$

In particular $h^{1,0}(Z)=h^{2,0}(Z)=0$ and $h^{3,0}(Z)=1$. Since $\rho(X)=1$, its ample class spans $H^2(X,\mathbf Q)$ and is invariant. Formula (7) proves (1). It is the involution case of the usual orbifold Hodge formula, here derived through the actual smooth projective construction rather than invoked without a resolution.

## Eliminating the unknown source summand

The Euler comparison can be computed directly from the two morphisms. Blowing up a curve replaces it by a $\mathbf P^1$-bundle, so

$$
e(W)=e(X)+e(C).
$$

The branch divisor of $\widetilde q$ is the exceptional divisor, isomorphic to $E$, and $e(E)=2e(C)$. Away from it the quotient has degree two. Hence

$$
e(W)=2e(Z)-2e(C),
\qquad
\boxed{e(X)=2e(Z)-3e(C).}
\tag{8}
$$

Substitute $e(C)=2k-2g$, $e(X)=2-2h^{2,1}(X)$ and
$e(Z)=2(1+k-h^{2,1}(Z))$. This gives (2) and then (3).

Consequently, if the resolved quotient belongs to any class with $s(Z)\le C_0$, then

$$
s(X)\le2C_0-2.
\tag{9}
$$

This conclusion is stronger than bounding only $H^{2,1}(X)^\tau$. No separate estimate for the anti-invariant part or the fixed-curve genus is needed.

## The Weil index does not prevent a new integral selector

Retain the actual adjoint subsystem $A$ and the divisor $B$ from [finite-model descent](canonical-field-descent.md#an-actual-finite-model-forces-divisor-descent). Put

$$
P=r^*B,\qquad D=\lfloor P\rfloor.
$$

The divisor $P$ is nef and big, $P^3=V/2$, and $D$ is integral Cartier on smooth $Z$. For a downstairs rational-function section $u$ of $\mathcal O_T(B)$, the effective rational Cartier divisor $\operatorname{div}(u)+B$ pulls back effectively. Since the coefficients of $\operatorname{div}_Z(u)$ are integral,

$$
\operatorname{div}_Z(u)+P\ge0
\quad\Longrightarrow\quad
\operatorname{div}_Z(u)+\lfloor P\rfloor\ge0.
$$

Conversely, pushing down the latter inequality gives the downstairs one. Thus

$$
H^0(Z,D)=H^0(T,\mathcal O_T(B)).
\tag{10}
$$

The descended $A$-subspace generates $\mathbf C(T)=\mathbf C(Z)$, so $|D|$ has three-dimensional image. Remove its fixed divisor and call the resulting integral big movable class $M$. Then $P-M$ is effective and

$$
0<\operatorname{vol}(M)\le\operatorname{vol}(P)=V/2.
\tag{11}
$$

The accepted movable realization on a smooth Calabi–Yau flop model gives (4). This is the quadratic instance of [the companion rounding-transfer argument](aligned-source-contraction.md#rounding-an-integral-weil-polarization). It needs neither Cartier $B$ nor nefness of $D$ or $M$ on this particular resolution. Using $2B$ instead would miss the strict decrease.

## What a repetition would and would not prove

Equations (3) and (4) are a valid one-step field and Hodge descent. They do not alone prove an absolute bound by repeated application.

First, if $k>0$, then $\rho(Z)=1+k>1$. The next source no longer satisfies the Picard-one hypothesis used to eliminate the anti-invariant divisor cohomology. In general, if

$$
r^-:=\dim H^{1,1}(X)^{-\tau},
$$

the same calculation gives

$$
s(X)=2h^{2,1}(Z)+k-3g+2r^-.
\tag{12}
$$

No bound for $r^-$ is supplied by the quotient's Hodge numbers alone in this argument. The theorem also does not construct another suitable involution on $Z$.

Even if every step of a hypothetical chain satisfied $s(X_i)\le2s(X_{i+1})-2$, iteration would give

$$
s(X_0)-2\le2^\ell\bigl(s(X_\ell)-2\bigr).
\tag{13}
$$

A volume-halving chain has finite length for each source, but the length bound grows with its initial volume. Formula (13) therefore is not an absolute source bound from a bounded final Hodge number alone.

There is an additional restriction for a chain consisting only of free quotients. Every intermediate source then remains Picard one. For a finite étale morphism $p:X_0\to X_\ell$ of degree $e$, let primitive ample generators satisfy $p^*H_\ell=mH_0$. Set

$$
V_i=H_i^3,\qquad c_i=c_2(X_i)H_i.
$$

Étale Chern pullback and intersection give

$$
m^3V_0=eV_\ell,\qquad mc_0=ec_\ell,
\qquad
\boxed{\frac{c_0}{V_0}=m^2\frac{c_\ell}{V_\ell}.}
\tag{14}
$$

If the final primitive volume is at most a fixed $B_0$ and $c_\ell>0$, then $c_\ell$ is a positive integer and $c_0/V_0\ge1/B_0$. The existing [positive-Chern-ratio bound](normal-selector-feedback.md#result) consequently gives

$$
s(X_0)\le42
\quad\text{or}\quad
V_0\le\max\{27^4,(48B_0)^4\}.
\tag{15}
$$

Thus such free chains do transfer a bounded final primitive volume to a uniform original-source Hodge bound, independently of their length. If $c_\ell=0$, Picard number one makes $c_2$ numerically zero and the inherited bounded flat sector applies to its étale covers. Formula (15) does not address a chain containing a nonfree quotient, where both the Chern comparison and the Picard-one condition change.

## Direct closure of the actual canonical quadratic branch

The companion [finite canonical-quotient production theorem](canonical-image-finite-production.md#result) supplies the additional step needed for the actual very-general adjoint construction. It retains the original polarization, descends the jet sections to the quotient, and applies multipoint positivity to the rational Cartier divisor of volume $V/2$. In the quadratic case it proves

$$
\boxed{s(X)\le42\quad\text{or}\quad V<128^4.}
\tag{16}
$$

The proof chooses the jet points simultaneously very generally for the finitely many polarized deck actions before the resulting field is known. It neither assumes Cartier $B$ nor infers generic finiteness from a numerical cube. Its second alternative gives a uniform source Hodge bound through the inherited bounded-movable-volume theorem.

Thus the actual quadratic canonical branch has a direct uniform bound; no repeated use of (13) is needed to obtain it. The Hodge comparison (3) remains useful independently for another regular symplectic Picard-one quotient whose resolved target is already in a bounded sector.

## Scope

The actual quadratic Picard-one endpoint now has a projective crepant resolution, a reverse Hodge estimate retaining all fixed-curve corrections, and an integral movable-volume decrease even when the descended divisor has index two. These are concrete source-to-new-field statements.

The direct bound (16) uses the additional finite-quotient jet argument; it is not inferred from the abstract repetition (13). The general non-Galois cubic finite-model problem and the original unrestricted Hodge proposition remain outside the conclusions proved here.
