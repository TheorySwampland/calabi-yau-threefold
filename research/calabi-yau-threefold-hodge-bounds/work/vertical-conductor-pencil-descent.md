# Vertical conductor pencil descent

Date: 2026-10-25. Status: new scheme-theoretic descent theorem and geometric closure, pending separate mathematical review. A pencil on the normalization of an integral projective variety with $H^1(\mathcal O)=0$ descends whenever the conductor maps to finitely many base points. Applied to the actual integral anti-divisor, this closes every genus-two surface-fibration case of carried degree two, including nonnormal and noncanonical divisors. No reducedness of the conductor scheme is required.

## Result

Let $U=X^{\dagger}$ be the actual even-scroll cover, with carried nef-big polarization $L$, and suppose its anti-invariant divisor $D=(z=0)\in|L|$ is integral. Let

$$
S\xrightarrow{\sigma}\overline D\xrightarrow{\nu}D,
\qquad N=(\nu\circ\sigma)^*(L|_D),
\qquad N^2=L^3=2V\ge1460,
\tag{1}
$$

be the minimal resolution of the normalization and the pulled-back polarization. Suppose one of the [actual low-degree fibrations](even-cover-anti-divisor-surface-fibration.md) on $S$ has general fibre $F$ satisfying

$$
\boxed{g(F)=2,\qquad NF=2.}
\tag{2}
$$

Then the fibration descends to a morphism

$$
D\longrightarrow\mathbf P^1
\tag{3}
$$

whose general fibre has $L$-degree two. Consequently $U$ has a nonzero integral movable divisor $M$ with

$$
LM^2=0,\qquad \operatorname{vol}_U(M)=0,
\tag{4}
$$

and a smooth projective flop model of $U$ is fibred, using the accepted movable realization and semiampleness input. This puts the cover and, by its Hodge-transfer inequality, the original source into the accepted Hodge-bounded branch.

The proof does not assume normality, canonical singularities or freeness of $|L|$. It uses the whole divisor's integrality; a statement about a single component of a reducible anti-divisor would not supply the same hypotheses.

## Scheme-theoretic conductor descent

Let $Z$ be an integral projective variety over $\mathbf C$, let $\nu:\overline Z\to Z$ be its finite normalization, and assume

$$
H^1(Z,\mathcal O_Z)=0.
$$

Suppose $p:\overline Z\to B$ is a morphism to a smooth projective curve, with $p_*\mathcal O_{\overline Z}=\mathcal O_B$. Put

$$
\mathcal Q=\nu_*\mathcal O_{\overline Z}/\mathcal O_Z,
\qquad K=\operatorname{Supp}\mathcal Q.
\tag{5}
$$

If $p(\nu^{-1}K)$ is finite, then $p$ descends to a morphism $p_Z:Z\to B$ and $B\simeq\mathbf P^1$.

Indeed, both integral projective varieties have only constant global functions. The exact sequence defining $\mathcal Q$ and the assumed cohomology vanishing give

$$
\boxed{H^0(Z,\mathcal Q)=0.}
\tag{6}
$$

Choose an affine open $B^{\circ}\subset B$ containing the finite set $p(\nu^{-1}K)$. For example, remove a nonempty effective divisor disjoint from this set. Let

$$
Z^{\circ}=Z\setminus\nu\bigl(p^{-1}(B\setminus B^{\circ})\bigr).
\tag{7}
$$

The removed closed set avoids $K$, and normalization is an isomorphism there. Thus $\nu^{-1}(Z^{\circ})=p^{-1}(B^{\circ})$, and $K\subset Z^{\circ}$.

Every coordinate function on $B^{\circ}$ pulls back to a regular function on $\nu^{-1}(Z^{\circ})$. Its image in $\mathcal Q|_{Z^{\circ}}$ extends uniquely to a global section of $\mathcal Q$: the support of $\mathcal Q$ lies inside $Z^{\circ}$, and the section glues with zero on $Z\setminus K$. Equation (6) makes this image zero. The function therefore descends uniquely to a regular function on $Z^{\circ}$.

Uniqueness preserves sums, products and the defining relations of the affine curve, so these descended functions define a morphism $Z^{\circ}\to B^{\circ}$. On $Z\setminus K$, use the normalization isomorphism to obtain the original morphism to $B$. The two maps agree on their overlap and glue to $p_Z$.

This argument works with the actual quotient sheaf in (5), not with a reduced conductor or a set of pairwise branch identifications. In particular it retains the infinitesimal compatibility needed at a nonreduced conductor.

Finally, the factorization gives inclusions

$$
\mathcal O_B\subset(p_Z)_*\mathcal O_Z
\subset p_*\mathcal O_{\overline Z}=\mathcal O_B.
$$

Hence $(p_Z)_*\mathcal O_Z=\mathcal O_B$. The Leray edge map injects $H^1(B,\mathcal O_B)$ into $H^1(Z,\mathcal O_Z)=0$, so $B$ is rational. This proves the descent statement without an initial rational-base assumption.

## Every resolution exception is vertical

Return to (1)–(2), and write $p:S\to B$ for the actual connected-fibre fibration. The [effective adjunction theorem on the minimal normalization resolution](anti-divisor-conductor-genus-bound.md#effective-adjunction-on-a-minimal-resolution) gives

$$
\boxed{N=K_S+\Theta,\qquad\Theta\ge0,}
\tag{8}
$$

where $\Theta$ contains the strict transform of the divisorial conductor with its multiplicities, together with an effective exceptional contribution. Adjunction on the smooth general fibre gives

$$
K_SF=2g(F)-2=2,
\qquad \Theta F=NF-K_SF=0.
\tag{9}
$$

Since $F$ is nef, every component of $\Theta$ is vertical for $p$.

Consider an exceptional prime $E$ of $\sigma$ not contained in $\operatorname{Supp}\Theta$. Then $NE=0$ and $\Theta E\ge0$, so (8) implies $K_SE\le0$. Minimality of the resolution gives the opposite inequality. In detail, the exceptional intersection matrix is negative definite, and

$$
K_SE=2p_a(E)-2-E^2\ge0:
$$

a smooth rational exceptional curve cannot have square $-1$ on the minimal resolution, while $p_a(E)\ge1$ and $E^2<0$ also imply the inequality. Thus

$$
K_SE=0,\qquad p_a(E)=0,\qquad E^2=-2.
\tag{10}
$$

These remaining curves are vertical as well. Put $W=N^2=2V$ and

$$
F_0=F-\frac2W N.
$$

Then $NF_0=0$ and $F_0^2=-4/W$. Hodge index makes the intersection form negative definite on $N^{\perp}$, so Cauchy–Schwarz and (10) give

$$
(FE)^2=(F_0E)^2
\le(-F_0^2)(-E^2)=\frac8W=\frac4V<1.
\tag{11}
$$

The intersection is integral and nonnegative, hence $FE=0$. This use of Hodge index is with the nef-big class $N$; no positivity or crepant identity for $K_S$ is assumed.

Every exceptional prime of $\sigma$ is now vertical: those occurring in $\Theta$ by (9), and all the others by (10)–(11). Each connected exceptional fibre maps to a point. The graph argument for a proper birational map onto a normal surface therefore descends $p$ to a morphism

$$
\overline p:\overline D\longrightarrow B.
\tag{12}
$$

Moreover $\overline p_*\mathcal O_{\overline D}=\mathcal O_B$, because $\sigma_*\mathcal O_S=\mathcal O_{\overline D}$ and $p$ has connected fibres.

## Descending through the actual conductor

The conductor curves on $\overline D$ are vertical under (12), since their strict transforms occur in $\Theta$. Any remaining zero-dimensional conductor support has finite image. Thus the inverse image in $\overline D$ of the support of

$$
\mathcal Q=\nu_*\mathcal O_{\overline D}/\mathcal O_D
$$

maps to finitely many points of $B$.

The required cohomology vanishing holds on the actual divisor $D$. From

$$
0\longrightarrow\mathcal O_U(-L)
\longrightarrow\mathcal O_U\longrightarrow\mathcal O_D
\longrightarrow0
$$

and nef-big vanishing on the smooth strict Calabi–Yau cover, Serre duality gives

$$
H^1(D,\mathcal O_D)=0.
\tag{13}
$$

Apply the conductor descent statement to (12). It gives the actual morphism (3) and simultaneously proves $B\simeq\mathbf P^1$.

Choose a general base point avoiding all conductor and exceptional images. Its fibre on $D$ is unchanged from the smooth fibre on $S$ and has $L$-degree two. Therefore $A=p_D^*\mathcal O_{\mathbf P^1}(1)$ is an invertible sheaf on the entire Cartier divisor $D$, generated by its two coordinate sections.

The accepted [pencil theorem for an integral Cartier section](canonical-section-pencil-descent.md#the-pencil-lemma-for-a-singular-cartier-section) now applies directly. Its inequality is

$$
2<\sqrt{L^3}-1=\sqrt{2V}-1,
$$

which holds throughout the present range. It produces (4), and the accepted [movable realization and semiampleness theorem](small-wall-nef-trace-production.md) produces the fibred smooth flop model. The [cover Hodge-transfer inequality](even-scroll-cover-reduction.md#euler-parity-and-hodge-transfer) transfers the accepted Hodge bound to the original source.

## Remaining scope

This includes the [normal canonical pencil closure](even-cover-canonical-pencil-closure.md) and also closes the integral nonnormal genus-two case of degree two. The conductor's vertical multiplicities and the number of its components need not be bounded: equation (6) supplies the descent directly for the full quotient sheaf.

For a genus-two fibre of degree three, effective adjunction instead gives $\Theta F=1$. A horizontal conductor or discrepancy contribution can remain, so the finite-image hypothesis in the conductor descent lemma is not supplied. Genus-zero and genus-one fibres likewise have positive horizontal adjunction degree. Reducible or nonreduced anti-divisors also fall outside the integral normalization sequence used here. No closure of those sectors, no bounded carried volume, and no solution of the unrestricted Hodge-bound problem is asserted.

The subsequent [fibre-parity theorem](anti-divisor-fibre-parity.md) eliminates odd fibre degree on every integral anti-divisor. Therefore the genus-two degree-three alternative above cannot occur, and this note closes the entire integral genus-two sector. For the remaining lower genera, [fixed-curve normality](lower-genus-fixed-curve-normality.md) proves that the base is rational and that the conductor misses the generic point of the fixed curve. The [quotient-polarization identity](anti-divisor-quotient-polarization-bound.md) then excludes the integral genus-one case. Only rational degree-two fibres remain for an integral residual anti-divisor; their horizontal adjunction boundary has fibre degree four, so the vertical descent hypothesis is still not supplied.
