# Volume character and the nonuniruled quotient

Date: 2026-10-14. Status: new deduction from the equivariant Hilbert-scheme resolution and the companion fixed-point calculation, pending independent review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $G\subset\operatorname{Aut}(X)$ be finite. Write

\[
\chi:G\longrightarrow\mathbf C^*,\qquad g^*\Omega=\chi(g)\Omega,
\qquad m=|\operatorname{im}\chi|.
\]

If $X/G$ is not uniruled, then

\[
\boxed{m\in\{1,2,3,4,5,6,8,10,12\}.}
\tag{1}
\]

There is no assumption that the volume character is faithful. In particular, if $m$ lies outside this set, the original $X$ belongs to the Hodge-bounded class in the [uniruled-quotient theorem](rationally-connected-quotient-bound.md). For finite fundamental group and Picard rank one, that theorem also bounds the primitive ample cube and second-Chern pairing.

In the nonuniruled case the global canonical index of $Y=X/G$, meaning the least positive $r$ such that $rK_Y\sim0$, is exactly $m$. Consequently

\[
120K_Y\sim0.
\tag{2}
\]

When $m>1$, $Y$ has a projective crepant $\mathbf Q$-factorial terminal model $W$ with isolated cyclic quotient singularities whose stabilizer multiset is one of the eight rows in [Purely nonsymplectic quotient residual](pure-nonsymplectic-quotient-residual.md). The table concerns this model $W$, not necessarily the original quotient $Y$.

This is an index restriction and a reduction to the purely nonsymplectic case. It does not bound the order of the symplectic kernel or the Hodge numbers of the nonuniruled residual.

## Resolve the symplectic kernel equivariantly

Set $H=\ker\chi$ and $C=G/H$. The group $C$ is cyclic of order $m$. The volume form gives an $H$-equivariant trivialization of $K_X$.

Apply [Bridgeland–King–Reid, Theorem 1.2](https://arxiv.org/pdf/math/9908027#page=4) to the smooth projective threefold $X$ with its $H$ action. Their hypothesis that the canonical bundle be locally trivial as an equivariant sheaf holds here globally. The theorem gives a smooth crepant resolution

\[
\pi:Z=H\text{-}\operatorname{Hilb}(X)\longrightarrow X/H.
\tag{3}
\]

The Hilbert scheme in (3) is the component containing free orbits; in dimension three the cited theorem also proves irreducibility. It is projective because it is a closed component of the Hilbert scheme of the projective variety $X$.

The quotient $X/H$ is Gorenstein canonical: each stabilizer has determinant one. The descended volume form extends under the crepant resolution to a nowhere-zero form $\Omega_Z$ on $Z$. Quotient singularities are rational, so

\[
H^i(Z,\mathcal O_Z)=H^i(X/H,\mathcal O_{X/H})
=H^i(X,\mathcal O_X)^H=0\qquad(i=1,2).
\tag{4}
\]

The middle equality uses the finite quotient map and exactness of invariants in characteristic zero. Thus $Z$ is again a smooth strict projective Calabi–Yau threefold.

Every $g\in G$ sends an $H$-cluster to an $H$-cluster: normality of $H$ preserves the invariant ideal, and conjugation by $g$ preserves the isomorphism class of the regular $H$ representation. It therefore acts regularly on the Hilbert scheme and preserves the component of free orbits. Every $h\in H$ fixes every $H$-invariant ideal, so $H$ acts trivially. We obtain a regular $C$ action on $Z$, with $\pi$ equivariant.

This action is faithful. Its action on the function field is the faithful quotient action

\[
C\curvearrowright\mathbf C(Z)=\mathbf C(X)^H.
\]

Indeed, the finite faithful action on $\mathbf C(X)$ makes $\mathbf C(X)/\mathbf C(X)^G$ Galois with group $G$, and the kernel on the intermediate fixed field is $H$.

On the dense open set of free $H$ orbits, the form $\Omega_Z$ is the descent of $\Omega$. Therefore its $C$ character is precisely the faithful character induced by $\chi$; equality extends across $Z$.

## Apply the purely nonsymplectic calculation

The equivariant morphism (3) descends to a projective birational morphism

\[
f:W=Z/C\longrightarrow Y=X/G.
\tag{5}
\]

Birationality follows either over the free-orbit open set or from

\[
\mathbf C(W)=(\mathbf C(X)^H)^C=\mathbf C(X)^G.
\]

Uniruledness is a birational property, so if $Y$ is not uniruled neither is $W$. If $m>1$, the pair $(Z,C)$ satisfies every hypothesis of the [purely nonsymplectic theorem](pure-nonsymplectic-quotient-residual.md). Hence its order lies in $\{2,3,4,5,6,8,10,12\}$, all its nonidentity fixed loci are finite, and $W$ has the corresponding terminal cyclic basket. If $m=1$, (1) holds directly and $W=Z$ is smooth.

This proves (1). It also shows why the symplectic kernel causes no problem for the order of the volume character, although it invalidates a direct terminal-point calculation on $X/G$.

## Canonical index and crepancy

[Kollár–Larsen, Theorem 10](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=5) implies that the nonuniruled quotient $Y$ is canonical and that $X\to Y$ is étale in codimension one. The invariant form $\Omega^{\otimes m}$ descends over this codimension-one étale locus to a nowhere-zero pluricanonical form. On the normal quotient it gives

\[
\mathcal O_Y(mK_Y)\simeq\mathcal O_Y.
\]

One can see this locally from the determinant character of each stabilizer, or extend the isomorphism of rank-one reflexive sheaves across codimension two. Conversely, if $rK_Y\sim0$, a trivializing section pulls back to a nonzero constant multiple of $\Omega^{\otimes r}$. Since it is $G$ invariant, $\chi^r=1$, and hence $m\mid r$. This proves the asserted exact global index. Every integer in (1) divides $120$, proving (2).

The same invariant pluricanonical form on $W$ has zero divisor: for $m>1$ the quotient $Z\to W$ has only isolated fixed points, and for $m=1$ it is the identity. The two forms agree under the birational map (5). Their associated canonical $\mathbf Q$-divisors therefore satisfy

\[
K_W=f^*K_Y.
\]

Finally, finite quotients of a smooth variety have $\mathbf Q$-factorial quotient singularities. Here, for $m>1$, the local models are exactly the terminal cyclic models from the companion theorem. Thus $W$ is a projective $\mathbf Q$-factorial terminal crepant model as claimed.

## Scope

The construction compares quotient geometry and volume characters. It does not identify the Hodge numbers of $X$ and $Z$: resolving the symplectic quotient can change them. Nor does the order bound on $C$ bound $|H|$ or $|G|$. The eight stabilizer baskets and their cohomological formula apply to $Z/C$, with the invariant cohomology of $Z$ still uncontrolled.

The argument in this note uses a regular action on a smooth threefold. The companion [birational volume-character theorem](birational-volume-character-bound.md) subsequently extends the character-order criterion to finite birational actions by terminal Riemann–Roch. Its terminal basket argument retains eleven formal index multisets and does not assert the eight smooth fixed-point baskets above for an arbitrary birational action.

Thus the new bounded subclass consists of smooth strict projective Calabi–Yau threefolds carrying an actual finite regular action with volume-character order outside (1). The unrestricted boundedness proposition remains open in this research unit.
