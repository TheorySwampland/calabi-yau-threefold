# A Cartier trace on a symplectic quotient

Date: 2026-11-01. Seventh-batch continuation from `83cd588`, with an eighth-batch extension recorded below. Status: a conditional CY-field operation, pending independent mathematical review. The direct formulas in this note retain nefness of the corrected trace as a hypothesis. The later [movable repair](quotient-movable-repair.md) removes that initial nefness requirement for the field operation by fixed-part subtraction and smooth CY flops. Existence of the polarized ambient involution remains an explicit gate. No unrestricted Hodge bound is claimed.

The intrinsic symmetry of the elliptic ruled canonical surface suggests an operation that changes the CY function field. If it extends to a polarized involution of the source, blowing up the fixed curves and then taking the quotient produces a smooth projective CY threefold. Correcting the polarization by the exceptional divisors with negative stabilizer character gives an actual Cartier divisor on this new source. When that correction is nef, it either produces a genuine fibration or has positive cube strictly less than half the original cube. In Picard rank one the new source has Picard rank at least three.

## The two geometric gates

Let $X$ be a smooth strict projective CY threefold and $H$ the ample Cartier selector. Let $C\subset X$ be the actual smooth elliptic degree-one witness, with

$$
H|_C=\mathcal O_C(p),\qquad HC=1,\qquad H^0(C,N_{C/X})=0.
$$

In the split-normal sector, the intrinsic ruled surface admits involutions covering $c\mapsto2p-c$ and interchanging the two normal factors. Their formal extension obstruction is studied in [ruled-symmetry-extension.md](ruled-symmetry-extension.md).

For the present construction assume an **actual automorphism**

$$
\tau:X\longrightarrow X,\qquad \tau^2=1,
$$

whose restriction to $C$ is $c\mapsto2p-c$, whose normal action interchanges the two factors, and which satisfies the linear, not merely numerical, polarization condition

$$
\boxed{\tau^*H\simeq H.}
\tag{1}
$$

One may choose a linearization of $H$ for this order-two action. The normal interchange has determinant $-1$, while the tangent action on $C$ at a fixed point is $-1$. Thus $\tau$ preserves the nowhere-zero three-form on $X$: it is symplectic.

Picard rank one by itself does not imply (1) when $\operatorname{Pic}(X)$ has torsion. The condition is automatic if the Picard group is torsion-free of rank one. Replacing $H$ by its norm $H+\tau^*H$ otherwise gives a different, doubled-degree problem and is not used here.

The second gate will be nefness of the explicitly constructed line bundle (3) below. It is not inferred from the intrinsic ruled involution.

## A smooth CY quotient resolution

The fixed locus of a nontrivial symplectic involution on a smooth CY threefold is a disjoint union of smooth curves

$$
\operatorname{Fix}(\tau)=F_1\sqcup\cdots\sqcup F_k.
$$

Indeed the eigenvalues at a fixed point are $\pm1$ and their product is one. A nontrivial local action therefore has one $+1$ and two $-1$ eigenvalues. There are no fixed divisors or isolated fixed points.

Blow up all fixed curves:

$$
\pi:\widehat X=\operatorname{Bl}_{\sqcup_iF_i}X\longrightarrow X.
$$

The involution lifts. Let $E_i$ denote its exceptional divisors, and form the projective quotient

$$
q:\widehat X\longrightarrow Y=\widehat X/\tau.
$$

The target is smooth. Locally along a fixed curve, use coordinates $(u,x,y)$ with action $(u,x,y)\mapsto(u,-x,-y)$. On the blowup chart $x=t,y=tv$, the action is $(u,t,v)\mapsto(u,-t,v)$; its quotient has smooth coordinates $(u,t^2,v)$.

The canonical formulas give

$$
K_{\widehat X}=\sum_iE_i,\qquad
K_{\widehat X}=q^*K_Y+\sum_iE_i.
$$

The invariant three-form descends as a nowhere-zero form: locally its pullback is a nonzero multiple of $t\,du\wedge dt\wedge dv=\frac12du\wedge d(t^2)\wedge dv$. Hence $K_Y\simeq\mathcal O_Y$, not merely a torsion class. Finite-quotient invariants and the smooth blowup formula give $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. Thus $Y$ is a smooth strict projective CY threefold.

This is a crepant resolution of $X/\tau$. It is a new degree-two invariant subfield, rather than an operation retaining the original source trace on a birational model of $X$.

## The exceptional character correction

The chosen linearization acts on the fibre of $H$ along each connected fixed curve by a constant sign $\varepsilon_i\in\{+1,-1\}$. Put

$$
I_-=\{i:\varepsilon_i=-1\},\qquad
\widehat H=\pi^*H-\sum_{i\in I_-}E_i.
\tag{2}
$$

**Proposition.** There is an actual Cartier divisor $A$ on $Y$ such that

$$
\boxed{q^*A=\widehat H.}
\tag{3}
$$

**Proof.** The lifted involution fixes every $E_i$ pointwise and acts by $-1$ on its normal direction. Consequently the canonical linearization of $\mathcal O_{\widehat X}(-E_i)$ has fibre character $-1$ along $E_i$. The correction in (2) makes the stabilizer act trivially on every fibre of $\widehat H$. Away from these divisors the action is free. The finite-group descent criterion for line bundles therefore gives (3). $\square$

Without the correction, $H$ cannot descend as a Cartier divisor: its restriction to $C$ has odd degree, whereas a line bundle pulled back from $C/\tau\simeq\mathbf P^1$ has even degree. The correction removes this obstruction on the actual smooth quotient resolution.

For a nef corrected trace, the linearization is forced. Choose the sign so that the unique section of $\mathcal O_C(p)$ is invariant. At the three fixed points of $C$ different from $p$, that section is nonzero, so the fibre characters are positive. At its simple zero $p$, the character is negative because the tangent coordinate changes sign. The other linearization reverses these signs.

If $\widehat C$ denotes the strict transform of $C$, then

$$
\widehat H\,\widehat C=1-s_-,
$$

where $s_-$ is the number of negative-character fixed points on $C$. The two choices give $s_-=1$ and $s_-=3$. Nefness excludes the latter. Thus any nef correction has its only negative point on $C$ at $p$, and

$$
\boxed{A\,\overline C=0,\qquad
\overline C=\widehat C/\tau\simeq\mathbf P^1.}
\tag{4}
$$

Opposite characters cannot occur on one connected fixed curve. Therefore $k\ge2$.

## The new rational curve is an ordinary flopping curve

The strict transform $\widehat C$ is isomorphic to $C$. Blowing up the four transverse fixed-curve intersections gives four elementary normal modifications, so

$$
N_{\widehat C/\widehat X}\hookrightarrow N_{C/X},\qquad
\deg N_{\widehat C/\widehat X}=-4,\qquad
H^0(N_{\widehat C/\widehat X})=0.
$$

The quotient is transverse to its branch divisor along this curve. Near a point of $C$, one can choose coordinates with $\tau(z,x,y)=(-z,x,-y)$, $C$ the $z$-axis and the fixed curve the $x$-axis. After blowing up that fixed curve, write $y=tz$; the quotient coordinates are $(z^2,t,x)$. The two normal coordinates to $\overline C$ pull back unchanged. Hence, for the degree-two map $q_C:C\to\mathbf P^1$,

$$
q_C^*N_{\overline C/Y}\simeq N_{\widehat C/\widehat X}.
$$

Its degree is therefore $-2$, and it has no section. Splitting on $\mathbf P^1$ gives

$$
\boxed{N_{\overline C/Y}\simeq\mathcal O(-1)\oplus\mathcal O(-1).}
\tag{5}
$$

If $A$ is nef-big, basepoint freeness on the CY target makes it semiample, and (4) places this actual rational curve in its projective contraction. This does not assert that the curve is the entire exceptional locus or that its isolated nodal contraction admits a global smoothing.

## The volume dichotomy

Assume now the second gate:

$$
\boxed{\widehat H\text{ is nef on all of }\widehat X.}
\tag{6}
$$

Finite pullback makes this equivalent to nefness of $A$. Put $d_i=HF_i>0$ and $g_i=g(F_i)$. The fixed curves are disjoint, and their normal degree is $2g_i-2$. The actual cube is

$$
\boxed{
A^3=\frac12\left[V-\sum_{i\in I_-}(3d_i-2g_i+2)\right].
}
\tag{7}
$$

On each corrected exceptional surface,

$$
0\le\widehat H^2E_i=2d_i-(2g_i-2).
$$

Thus every cost in (7) is at least $d_i>0$. The negative-character set is nonempty because it contains the fixed curve through $p$, so

$$
0\le A^3<\frac V2.
\tag{8}
$$

The divisor $A$ is nonzero numerically, since $\widehat H(\pi^*H)^2=V>0$.

If $A^3=0$, the supplied [CY numerical-semiampleness theorem](../input/openai/numerical-semiampleness/sections/introduction.tex) makes $A$ numerically semiample. Since $H^1(Y,\mathcal O_Y)=0$, a numerically trivial line-bundle difference is torsion, so a positive multiple of $A$ is actually semiample. It defines a genuine fibration of the smooth CY threefold $Y$ to a positive-dimensional base of smaller dimension. This enters the accepted bounded fibre sector.

If $A^3>0$, the construction supplies a new integral nef-big CY polarization with the strict volume reduction (8). No claim is made that $A$ is itself a primitive or globally minimizing polarization.

The nefness gate includes every source curve, not just the exceptional surfaces. For a curve $\Gamma$ not equal to a fixed curve, its strict transform must satisfy

$$
H\Gamma\ge\sum_{i\in I_-}
\operatorname{length}\bigl(\mathcal O_{\widetilde\Gamma}/I_{F_i}\mathcal O_{\widetilde\Gamma}\bigr),
$$

where the expression on the right means the degree of the pulled-back contact divisor on the normalization. On each negative exceptional surface, the full bundle $\mathcal O_{\mathbf P(N_{F_i/X}^*)}(1)\otimes p_i^*(H|_{F_i})$ must be nef. Neither condition follows merely from the sign pattern. A sufficient concrete condition would be generation of the complete corrected ideal by invariant sections of $H$; such generation has not been produced universally.

## An actual ruled contraction on the new source

Suppose the positive-cube branch holds. Let $B_i\subset Y$ be the image of an exceptional divisor $E_i$ with positive character. The quotient restricts to an isomorphism $E_i\simeq B_i$, and

$$
A|_{B_i}=p_i^*(H|_{F_i}),\qquad A^2B_i=0.
$$

The normal degree of $B_i$ on a ruling fibre is $-2$, because $q^*B_i=2E_i$ and $E_i$ has fibre normal degree $-1$. Since $A$ is nef-big on a smooth CY, it is semiample; let $\phi_A:Y\to Z_A$ be its projective morphism.

For $0<\varepsilon<1$, the pair $(Y,\varepsilon B_i)$ is klt. Over $Z_A$, a curve negative for $K_Y+\varepsilon B_i=\varepsilon B_i$ must lie in $B_i$. Inside that ruled surface, the $A$-null curves are exactly its ruling fibres because $H|_{F_i}$ has positive degree. These fibres span one numerical ray. The relative cone and contraction theorem therefore give a projective divisorial contraction of $B_i$ over $Z_A$. It is crepant because $K_Y=0$, and the image curve has normalization $F_i$.

In fact the image curve is $F_i$ itself. Relative vanishing applies to $\mathcal O_Y(-B_i)$, since $-B_i-(K_Y+\varepsilon B_i)$ is relatively ample. Pushing $0\to\mathcal O_Y(-B_i)\to\mathcal O_Y\to\mathcal O_{B_i}\to0$ makes the target structure sheaf surject onto the pushforward of $\mathcal O_{F_i}$. This identifies the scheme-theoretic image with the normal curve $F_i$.

The Cartier divisor $A$ descends through this contraction by relative basepoint freeness and consecutive sufficiently large generated multiples: on the contracted ray, $aA-(K_Y+\varepsilon B_i)$ is relatively ample. Its cube and complete section ring are unchanged.

At least one positive-character component exists, since the three fixed points of $C$ other than $p$ have positive character. Thus the new source supplies a real projective ruled contraction, not just a Picard-rank inequality. This does not assert a smoothing of its canonical target or a uniform Hodge bound for that target.

For this contraction $c_i:Y\to Z_i$, the complete exceptional geometry is the smooth $\mathbf P^1$-bundle $B_i\to F_i$. The map is semismall and its only nontrivial supported decomposition-theorem summand is the rank-one ruling class on $F_i$. Consequently

$$
\boxed{
H^3(Y,\mathbf Q)\simeq IH^3(Z_i,\mathbf Q)\oplus H^1(F_i,\mathbf Q)(-1),
\qquad h^{1,1}(Y)-ih^{1,1}(Z_i)=1.
}
\tag{8a}
$$

Thus its exact sum cost is $1+g_i$. This uses the actual smooth ruled inventory, with no other exceptional component; it is not a formula for an arbitrary type-III contraction with degenerate fibres. The decomposition-theorem input is the one recorded in [repaired-adjoint-contraction.md](repaired-adjoint-contraction.md#middle-intersection-cohomology-in-the-rational-exceptional-scope), with the nonzero $H^1(F_i)$ retained here.

## Exact Hodge comparison

Let $\rho^+$ and $\rho^-$ be the dimensions of the invariant and anti-invariant parts of $H^2(X,\mathbf Q)$, and put $G=\sum_i g_i$. The blowup and finite-quotient formulas give

$$
h^{1,1}(Y)=\rho^++k,\qquad
H^3(Y,\mathbf Q)\simeq H^3(X,\mathbf Q)^+
\bigoplus_iH^1(F_i,\mathbf Q)(-1).
$$

Topological Lefschetz on $X$ gives

$$
\operatorname{Tr}(\tau|H^3(X))
=2+2(\rho^+-\rho^-)-2k+2G.
$$

Combining these identities yields

$$
\boxed{
s(X)=2s(Y)-2\rho^++2\rho^--k-3G,
\qquad s=h^{1,1}+h^{2,1}.
}
\tag{9}
$$

In Picard rank one, the ample class is invariant, so $\rho^+=1,\rho^-=0$. Consequently

$$
\boxed{
h^{1,1}(Y)=1+k\ge3,\qquad
s(X)=2s(Y)-2-k-3G\le2s(Y)-4.
}
\tag{10}
$$

The Picard-rank change also proves that $Y$ is not birational to $X$ in this case. If the zero-cube branch of (7) occurs and $B_{\mathrm{fib}}$ denotes the accepted uniform Hodge bound for fibred CY threefolds, then

$$
s(X)\le2B_{\mathrm{fib}}-4.
$$

This is a uniform result for that conditional branch. In the positive-cube branch, volume reduction and the factor-two Hodge comparison do not prove a uniform bound under an unbounded number of repetitions. Nor does $h^{1,1}(Y)\ge3$ by itself imply a fibration.

### The signed fixed-curve degree is constrained

The holomorphic fixed-point formula gives a useful compatibility condition for the actual linearization. Kodaira vanishing makes the Lefschetz number of $H$ its trace on $H^0(X,H)$. Along $F_i$, let $x_1,x_2$ be the normal Chern roots. The normal eigenvalues are both $-1$, so the local contribution is the degree-one part of

$$
\varepsilon_i\,
\frac{\operatorname{ch}(H|_{F_i})\operatorname{Td}(F_i)}
{(1+e^{-x_1})(1+e^{-x_2})}.
$$

It equals

$$
\frac{\varepsilon_i}{4}
\left[d_i+(1-g_i)+\frac12\deg N_{F_i/X}\right]
=\frac{\varepsilon_i d_i}{4},
$$

because $\deg N_{F_i/X}=2g_i-2$. Hence

$$
\boxed{
\operatorname{Tr}\!\left(\tau|H^0(X,H)\right)
=\frac14\sum_i\varepsilon_i d_i,\qquad
\sum_i\varepsilon_i d_i\equiv0\pmod4.
}
\tag{11}
$$

This is an application of [Atiyah–Bott, *A Lefschetz fixed point formula for elliptic complexes. II. Applications*](https://annals.math.princeton.edu/1968/88-3/p04), with the local calculation displayed to retain the genus cancellation and character convention. The congruence constrains a proposed fixed inventory; it does not prove its existence or the corrected nefness.

## What remains to produce

The operation requires a polarized ambient involution, not just its action on the ruled canonical surface or its first formal neighborhood. The first Ueda class can already obstruct such an extension, and all higher classes must be respected by the same symmetry. For the unmodified Cartier divisor in this note, (6) remains the exact global nefness requirement; [quotient-nef-criterion.md](quotient-nef-criterion.md) reduces it to a finite sign test in its stated normal-image sector.

When both original hypotheses hold, (3) and (7) give the stated direct integral CY trace and (9) controls its Hodge comparison. More generally, the eighth-batch [movable quotient repair](quotient-movable-repair.md) removes the actual fixed divisor of the complete system and uses smooth CY flops. It produces a nonzero semiample divisor of volume below $V/2$, or a genuine fibration, without initial nefness or raw-image normality. Its volume bound is an asymptotic comparison, not the nonnef cube in (7). The actual ambient involution remains unproved in general; unchanged trace recovery does not supply it.
