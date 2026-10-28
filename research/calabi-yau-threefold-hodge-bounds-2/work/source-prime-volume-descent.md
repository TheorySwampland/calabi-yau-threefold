# A crepant operation at a contracted source prime

Date: 2026-10-28. Status: new source-model deduction and a conditional aligned contraction, with proofs below; pending separate mathematical review. The numerical source-prime budget is a companion result, used with its stated hypotheses. The operation contracts one actual source prime. It does not yet produce a smaller integral movable class or a finite map on the contracted model.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be an actual integral nef-big minimum positive integral movable-volume selector. Put $V=H^3$. Let $D$ be a prime divisor satisfying

$$
0\le H^2D<V.
\tag{1}
$$

**Proposition.** Either $X$ belongs to the inherited fibred smooth-flop bounded sector, or $\kappa(X,D)=0$. In the latter case, there is a sequence of smooth projective flops

$$
X\dashrightarrow X^+
$$

followed by a projective crepant divisorial contraction

$$
f:X^+\longrightarrow Y
\tag{2}
$$

whose unique exceptional prime is the strict transform $D^+$. The target is normal and Gorenstein canonical, with $K_Y\simeq\mathcal O_Y$. No normality or smoothness hypothesis on $D$ is required. The case $H^2D=0$ is included.

This applies to every prime in the actual contracted-source divisor of [the companion source-prime budget](contracted-source-prime.md). Its precise input is the one-fewer-point full high-jet map, outside the Hodge-sum-$42$ alternative, with $V\ge73^{12}$. Writing

$$
R_{\rm ctr}=\sum_D a_DD,\qquad
a_D=r_DA_{\mathbf P^3}(v_D)-1\ge1,
$$

that note proves

$$
H^2R_{\rm ctr}<23V^{3/4}<V.
\tag{3}
$$

Since $H$ is nef, (3) gives (1) for each actual contracted source prime. Thus, outside the already bounded fibred class, every such prime admits the individual crepant operation (2). This is stronger than merely knowing that some source valuation is omitted by the target map.

## A prime with positive Iitaka dimension is movable

Suppose $\kappa(X,D)>0$. Choose $n>0$ with $h^0(X,nD)\ge2$. The system $|nD|$ contains the member $nD$, so every fixed prime of that system is $D$. Write its full fixed divisor as $aD$.

We have $a<n$: otherwise removing $nD$ would leave only the constant section, contrary to $h^0(X,nD)\ge2$. After removing the fixed part,

$$
|(n-a)D|
$$

has no fixed prime divisor. Hence the integral class $D$ belongs to the movable cone. This uses primeness of $D$; the analogous assertion for an arbitrary sum of rigid primes does not follow.

The definition of the inherited minimum permits a multiple to be movable: movability of $|D|$ itself is not required. See [the movable-volume spectrum](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md).

If $\kappa(X,D)=3$, then $D$ is an integral big movable class. The minimum and its inherited mixed-intersection inequality give

$$
\operatorname{vol}(D)\ge V,\qquad
H^2D\ge V^{2/3}\operatorname{vol}(D)^{1/3}\ge V,
\tag{4}
$$

contrary to (1). The mixed inequality is the one used in [minimum-volume birationality](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md); it applies to movable classes, after nef approximation on common models.

If $\kappa(X,D)=1$ or $2$, a program directed by a sufficiently small effective klt multiple of $D$ has only small steps, because $D$ is movable. The supplied minimal-model theorem and log abundance give a smooth Calabi–Yau flop model on which $D$ is nef and semiample. Its Iitaka morphism is a nontrivial fibration. This is the inherited fibred bounded sector.

Consequently, outside that sector, the effective prime $D$ has $\kappa(X,D)=0$.

## The actual crepant contraction

Choose a rational $\epsilon>0$ small enough that $(X,\epsilon D)$ is klt. Its adjoint is effective and pseudo-effective:

$$
K_X+\epsilon D\sim_{\mathbf Q}\epsilon D.
$$

Use the terminating choice of program supplied by the ordinary-pair specialization of the accepted [minimal-model theorem](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex). While $D$ survives, a negative divisorial contraction can contract only $D$: if another prime were contracted, a general contracted curve in that prime would not lie in $D$, and its intersection with the effective Cartier divisor $D$ would be nonnegative.

All preceding small steps are $K$-trivial flops. The inherited threefold smooth-flop result keeps those source models smooth. On each such model the strict transform of $D$ is still a prime with the same section ring and Iitaka dimension zero.

The program cannot stop with a nonzero nef transform of $D$. The accepted [log abundance theorem](../input/openai/log-abundance/sections/introduction.tex), applied to the effective rational boundary $\epsilon D$, would make a positive multiple of $D$ generated. A generated divisor of Iitaka dimension zero is trivial. A nonzero effective divisor on a connected projective variety cannot have a positive multiple that is principal. Thus a divisorial contraction of $D$ must occur.

After that contraction the boundary is zero, so its adjoint is already nef and the program may stop. This proves the form (2). The nowhere-zero source volume form has zero divisor at every prime of $Y$: all such primes are represented on the smooth source. It therefore defines the Cartier Weil canonical divisor $K_Y=0$. On a common smooth resolution its orders are nonnegative, being the orders of the pullback from the original smooth Calabi–Yau. Hence $Y$ is Gorenstein canonical and (2) is crepant.

This proves the proposition. It does not assert that $Y$ is smooth or terminal.

## Regularity of the original curve map in a smooth-divisor case

There is a further actual preparation when the contracted prime $D$ is smooth and

$$
s:=H^2D>0.
$$

Let $U$ be the full high-jet section space, of dimension $u$, and suppose its image on $D$ is a curve. Section atomicity permits at most one independent section of $U$ to vanish identically on $D$. Its image therefore spans at least $\mathbf P^{u-2}$.

Resolve the rational map on $D$ and take its connected curve base $B$. The line bundle defining the map from $B$ to that image has degree

$$
b\ge u-2.
$$

Let $F$ be the integral general fibre pushed to $D$ and put $d=HF>0$. Positivity holds because $H|_D$ is nef and big and these nonzero fibre curves move over $D$. Restricting the original system and intersecting its effective fixed part with the nef pullback of $H|_D$ gives

$$
s\ge bd,\qquad d\le s/b.
\tag{5}
$$

If $b^2>s$, the surface Hodge index theorem gives

$$
0\le F^2\le d^2/s<1.
$$

The left side is a nonnegative integer, so $F^2=0$. Distinct general fibre curves have no common component; any base point of their rational pencil would contribute positively to their intersection. Thus the original map $D\dashrightarrow B$ has no base point and extends to a morphism. This conclusion does not require rational general fibres, but it does require the stated smoothness and numerical hypothesis.

## An aligned contraction under an additional bundle hypothesis

Suppose further that this actual morphism

$$
\psi:D\longrightarrow B
$$

is a smooth $\mathbf P^1$-bundle and $b^2>2s$. Then $s>2d^2$ by (5). Define

$$
A=H+\frac d2D.
\tag{6}
$$

Adjunction gives $D|_D=K_D$. The ruled-surface intersection calculation gives

$$
A|_D\equiv\psi^*M,\qquad
\deg M=\frac{s}{2d}+d\bigl(g(B)-1\bigr)>0.
\tag{7}
$$

For example, writing $H|_D=dC_0+\ell F$ and $C_0^2=-e$, one has $s=-ed^2+2d\ell$ and

$$
K_D\equiv-2C_0+\bigl(2g(B)-2-e\bigr)F,
$$

which yields (7). Positivity also holds when $g(B)=0$, because $s>2d^2$.

Every curve in $D$ has nonnegative intersection with $A$, with equality exactly for curves in the given fibres. For a curve not contained in $D$, nefness follows from $H$ nef and $D$ effective. Hence $A$ is nef; it is big because $A-H$ is effective and $H$ is big. The integral divisor $2A=2H+dD$ is semiample by base-point-freeness on the smooth Calabi–Yau.

Its birational contraction is crepant and contracts, inside $D$, exactly the curves of the original ruling. Existing $H$-null curves outside $D$ are also permitted. This covers a genus-zero ruling under the explicit small-degree inequality; the inherited [ruled-sheet contraction](../../calabi-yau-threefold-hodge-bounds/work/mixed-cubic-ruled-sheet-contraction.md) treats its own different positive-genus, sheet-compatibility setting.

## Remaining gap

The numerical budget produces (1), and the proposition produces an actual individual crepant contraction. It does not identify the original curve map on $D$ with that contraction's ruling. The smooth-divisor regularity criterion and the aligned bundle construction retain their additional hypotheses; neither smoothness nor a $\mathbf P^1$-bundle structure is established for an arbitrary contracted source prime.

There is also no simultaneous contraction assertion. The sum of several Iitaka-dimension-zero primes need not itself have Iitaka dimension zero, and contracting one prime can change the section conditions on the images of the others.

Finally, (6) adds an effective divisor to $H$, so it is not a smaller-volume selector. A target replacement would additionally require compatibility with all other sheets and fibres of the rational map. Pulling a polarization from the singular endpoint back to a smooth model requires actual Cartier data; no uniform Cartier-index bound or volume decrement is proved here.

Thus the new general output is the individual crepant source-model operation (2), together with the stated regularity and alignment criteria. A smaller integral movable class or an unrestricted source bound remains unproved.
