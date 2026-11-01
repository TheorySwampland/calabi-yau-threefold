# Extension of the canonical ruling and canonical roots

Date: 2026-11-01. Seventh-batch deduction. Status: new result, pending separate mathematical review. The intrinsic elliptic ruling of the canonical-support surface does not extend to an elliptic-base map of the ambient CY field. Canonical-support cyclic covers also introduce no new ramification over the source. The distinct involution route, including its conditional corrected Cartier trace, is developed in [ruled-symmetry-extension.md](ruled-symmetry-extension.md).

## The ruling cannot extend to the whole field

Retain the actual smooth birational morphism

$$
f:T\longrightarrow X
$$

from the repaired-pair construction, where $X$ is a strict projective CY threefold. The intrinsic canonical-support ring recovers the original ruled surface

$$
p:E=\mathbf P(N_{C/X}^*)\longrightarrow C
$$

over the elliptic witness. All smooth projective models of $\mathbf C(X)$ have irregularity zero.

**Proposition.** There is no nonconstant rational map from $T$, or from any birational model of $X$, to $C$. In particular the ruling $p$ cannot be the restriction of an ambient rational elliptic-base map.

**Proof.** Resolve a proposed rational map to obtain a morphism $\widetilde T\to C$. A nonconstant map to a smooth curve is dominant. In characteristic zero, the pullback of a nonzero holomorphic one-form on $C$ is then nonzero. This contradicts $h^{1,0}(\widetilde T)=h^{1,0}(X)=0$. $\square$

Composing the ruling with the degree-two map $C\to\mathbf P^1$ avoids this obstruction but does not itself produce a new source divisor. In the retained positive restriction scope,

$$
H^0(X,2H)\twoheadrightarrow H^0(C,\mathcal O_C(2p)).
$$

Thus its pencil already extends through the doubled source class $2H$. Its extension as a rational pencil does not imply a CY fibration, and does not give a source trace independent of $H$.

When $\operatorname{Pic}(X)/\operatorname{Pic}(X)_{\mathrm{tors}}\simeq\mathbf Z[H]$ with $H$ primitive, every integral source divisor class is numerically an integer multiple of $H$. In that case a useful operation must change the field, exploit a different birational invariant, or prove a quantitative restriction; a new exceptional divisor on $T$ is not a new primitive divisor class on $X$.

## The first neighborhood does extend

The global obstruction does not mean that the intrinsic ruling lacks an infinitesimal extension. Work on the original smooth blowup $W=\operatorname{Bl}_C X$, with exceptional divisor $E$, and assume the actual acyclic normal bundle

$$
H^0(C,N_{C/X})=H^1(C,N_{C/X})=0,\qquad \det N_{C/X}\simeq\mathcal O_C.
$$

Write $E_m$ for the thickening defined by $I_E^{m+1}$. For an existing lift $p_m:E_m\to C$, the obstruction to lifting across the next square-zero extension lies in

$$
\begin{aligned}
H^1\!\left(E,p^*T_C\otimes I_E^{m+1}/I_E^{m+2}\right)
&=H^1(E,\mathcal O_E(m+1))\\
&=H^1\!\left(C,\operatorname{Sym}^{m+1}N_{C/X}^*\right).
\end{aligned}
\tag{1}
$$

This is the usual obstruction group for lifting a map to a smooth target; $T_C\simeq\mathcal O_C$ and the projective-bundle direct image give the equalities. The corresponding ambiguity group is $H^0(C,\operatorname{Sym}^{m+1}N^*)$.

The first group vanishes by acyclicity, so the ruling extends to the first neighborhood. In the split case $N=P\oplus P^{-1}$,

$$
h^1(C,\operatorname{Sym}^jN^*)
=\#\{\,0\le i\le j:P^{j-2i}\simeq\mathcal O_C\,\}.
\tag{2}
$$

In particular the even quadratic invariant already gives a nonzero possible obstruction at $j=2$. Formula (1) identifies the successive obstruction spaces; it does not assert that their actual classes are nonzero or that compatible formal lifts algebraize. Even a formal lift cannot simply be promoted to a global map, by the preceding proposition.

## A cover supported only on canonical exceptionality is étale

**Proposition.** Let $F$ be an effective divisor supported on the exceptional locus of $f:T\to X$. Suppose a cyclic cover is defined by an $n$-th root of a section of a line bundle whose divisor is $F$, and normalize a connected component of that cover. Then its induced finite cover of $X$ is étale. The normalized cover of $T$ is the corresponding étale base change of $T$.

**Proof.** The morphism $f$ is an isomorphism over an open $U\subset X$ whose complement has codimension at least two. On $U$ the defining section is nowhere zero, so the cyclic cover is étale. Let $X'$ be the normalization of $X$ in its function field. This is finite because $X$ is excellent, and it is unramified at every codimension-one point of $X$. Purity of the branch locus makes $X'\to X$ étale; see [Stacks Project, Lemma 58.21.4, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB).

The base change $T\times_X X'$ is étale over the smooth $T$, hence normal. Its component with the specified function field is therefore the normalization of $T$ in that field. This proves the second assertion. $\square$

The result applies in particular to a cyclic cover built solely from transported canonical support. It does not apply to the quotient by an ambient involution with fixed curves: that quotient changes the field in the opposite direction and has codimension-two quotient singularities.

## The actual canonical class is relatively primitive

There is a stronger elementary restriction in this particular construction. The morphism $T\to X$ is a sequence of smooth curve blowups. At each step the Picard group gains one free exceptional class, and the canonical divisor changes by one copy of that exceptional divisor. In the basis of successive total exceptional transforms,

$$
\operatorname{Pic}(T)/f^*\operatorname{Pic}(X)\simeq\mathbf Z^{r},
\qquad [K_T]=(1,\ldots,1).
\tag{3}
$$

Therefore $K_T$ has no nontrivial integral $n$-th root. More generally, an equality $nR\sim mK_T$ forces $n\mid m$ by projection to (3). When this divisibility holds,

$$
R\sim\frac mnK_T+T_0
$$

with $T_0$ an $n$-torsion line bundle pulled back from $X$. Every pluricanonical section is a scalar multiple of the transported volume form's corresponding power. After canceling that power, its normalized root cover is just the torsion étale cover from $T_0$, as also follows from the purity argument.

Thus neither the intrinsic Albanese ruling nor a root of the canonical-support section automatically supplies a new primitive ambient CY field. The ambient involution of the companion note is a different candidate and retains its formal-extension and line-bundle-invariance gates. Its former initial nefness gate is handled by the eighth-batch [movable quotient repair](quotient-movable-repair.md), once the actual involution exists.
