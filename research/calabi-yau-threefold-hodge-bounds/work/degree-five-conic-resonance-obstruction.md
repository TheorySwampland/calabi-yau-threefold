# Resonance obstruction for a degree-five conic contraction

Date: 2026-10-25. Status: new consequence of open versality and the accepted small-face construction, pending separate mathematical review. Together with the discriminant smoothing theorem, this gives an exact smoothability criterion for a single smooth rational degree-five conic exceptional divisor of relative rank two or three. The proof uses an actual nearby small contraction and an actual smoothing arc; it does not identify the deformation germ of that nearby target with a subgerm of the original base.

## Result

Let $g:X\to Z$ satisfy the hypotheses of [degree-five-conic-discriminant-smoothing.md](degree-five-conic-discriminant-smoothing.md#result): $X$ is a smooth strict projective Calabi–Yau threefold, the entire exceptional locus is a smooth rational conic divisor $E$ with $E^3=5$, its image is $\mathbf P^1$, and $g$ is the blowup of the reduced curve in a canonical hypersurface target. Suppose

$$
\rho=\rho(X/Z)\in\{2,3\},\qquad h=h^{2,1}(X).
$$

With the volume-normalized component differences $v_0,v_1,v_\infty$, let

$$
W=\ker\left((\tau_0,\tau_1,\tau_\infty)\longmapsto
\tau_0v_0+\tau_1v_1+\tau_\infty v_\infty\right)
$$

and let $\Delta$ be the product of the four signed linear factors in that note. Then

$$
\boxed{
Z\text{ has an actual smoothing}
\quad\Longleftrightarrow\quad
\Delta|_W\not\equiv0.
}
\tag{1}
$$

Every smoothing in the positive case is projective and has Hodge change

$$
(\Delta h^{1,1},\Delta h^{2,1})=(-\rho,4-\rho).
\tag{2}
$$

If $\Delta|_W\equiv0$, the full deformation base is still smooth and irreducible of dimension $h+4-\rho$, but every fibre in a sufficiently small representative is singular. Thus unobstructedness and escape from the divisorial blowdown locus do not imply smoothability in these resonant configurations.

The sufficiency and the Hodge formula are proved in the discriminant note. This note proves necessity by using the projective small contraction available in every resonant arrangement.

## A deformation-space obstruction from a nearby small resolution

We use the following general observation. Let

$$
\pi:\mathcal Z\longrightarrow B
\tag{3}
$$

be a proper semiuniversal deformation of a projective canonical strict Calabi–Yau threefold $Z$. Suppose $B$ is smooth and irreducible of dimension $m$. Shrink its representative so that the family is versal at every point of $B$ and so that an ample Cartier line bundle on $Z$ extends and stays ample. The extension is supplied by $H^2(Z,\mathcal O_Z)=0$; the strict Calabi–Yau conditions persist after shrinking.

Suppose that a nearby fibre $Q=Z_b$ has a nontrivial projective small crepant resolution

$$
T\longrightarrow Q
\tag{4}
$$

with $T$ smooth strict Calabi–Yau and

$$
h^{2,1}(T)\ge m.
\tag{5}
$$

Then the entire family (3) has no smooth fibre after shrinking.

Here is the actual deformation argument. Open versality gives, at any smooth fibre $Z_c$, a surjective Kodaira–Spencer map

$$
T_cB\longrightarrow H^1(Z_c,T_{Z_c}).
$$

Consequently

$$
h^{2,1}(Z_c)\le m.
\tag{6}
$$

On the other hand, any projective smoothing $Q\rightsquigarrow F$ would make (4) a nontrivial small transition. The accepted [strict small-transition gain theorem](cdv-small-transition-loss.md#statement), which does not require the contraction to be primitive or its singularities to be nodes, gives

$$
h^{2,1}(F)\ge h^{2,1}(T)+1\ge m+1.
\tag{7}
$$

If one starts with an arbitrary sufficiently small smoothing of $Q$, versality at $b$ supplies an actual classifying germ map from its disk to $(B,b)$. Its smooth fibres are therefore fibres of (3), so (6) contradicts (7). This uses versality as a statement about families; no embedding of $\operatorname{Def}(Q)$ in $B$ is claimed.

There is also a direct argument entirely within the original family. Properness makes the singular-fibre locus

$$
\mathcal D=\{c\in B:Z_c\text{ is singular}\}
\tag{8}
$$

a closed analytic subset: it is the proper image of the relative nonsmooth locus. If the germ $(\mathcal D,b)$ were proper in $(B,b)$, a general complex line through $b$ would, after shrinking, meet $\mathcal D$ only at its origin. Restricting (3) to this line would be an actual projective smoothing of $Q$, again contradicting (6)–(7). Thus $\mathcal D$ contains a neighborhood of $b$. A closed analytic subset of the connected smooth irreducible base $B$ which contains a nonempty open subset equals $B$. This proves the observation and excludes every smoothing component of the original $Z$.

The openness input is the same proper-family versality theorem used in [degree-six-conic-all-component-neutrality.md](degree-six-conic-all-component-neutrality.md#equality-of-dimension-and-embedding-dimension), with primary source [Buchweitz–Flenner, §6.1 and Theorem 6.1.5](https://grk1670.math.uni-hamburg.de/moduli2013/BuchweitzFlenner-Defotheory.pdf#page=139). Only the tangent upper bound (6) is needed; the family need not remain minimal at nearby fibres. The direct line argument also makes clear why an isolated dimension comparison, without an actual nearby family and open versality, would not suffice.

## The common degree-five deformation base

The discriminant note proves, independently of smoothability, that

$$
B=\operatorname{Def}(Z)\simeq(\mathbf C^m,0),
\qquad m=h+4-\rho.
\tag{9}
$$

This is Gross's canonical Calabi–Yau unobstructedness applied to $H^1(\mathcal T_Z^1)=0$, together with the exact conic tangent-rank formula. We use it as an accepted input.

The [small-face arrangement theorem](degree-five-conic-small-face-arrangement.md#actual-transition-and-uniform-cost) provides projective nodal contractions in precisely the cases needed below. If such a face contains $n$ disjoint ordinary curves whose classes have rank $q$, its actual smoothing has smooth fibre $T$ with

$$
h^{2,1}(T)=h+n-q.
\tag{10}
$$

Carry the auxiliary pullback of an ample divisor on $Z$. The same theorem constructs a flat proper full-ring family with central fibre $Z$ and a small crepant map

$$
T\longrightarrow Q
\tag{11}
$$

on a nearby fibre of that family. Its central marking gives a classifying map to $B$, so $Q$ is an actual nearby fibre of (9). The construction may be taken arbitrarily close to the origin, hence inside the common open versality neighborhood used above.

The auxiliary polarization has the strict transform of $E$ as its sole null prime, and the nodal step removes it. Thus (11) is small. The conic and nodal Euler defects give

$$
e(T)-e_{\mathrm{vir}}(Q)=8-2n.
\tag{12}
$$

The right side is positive for $n=2$ or $3$. Hence (11) is nontrivial. Its target has isolated cDV singularities because it is an lci deformation of the canonical target and has a small crepant resolution. The dimension obstruction needs this nontriviality and the equality in (10), not a classification of the residual cDV points.

## Relative rank two

When $\rho=2$, write $v_i=a_i v$ for a nonzero common vector. The discriminant criterion says

$$
\Delta|_W\equiv0
\quad\Longleftrightarrow\quad
(a_0:a_1:a_\infty)=(\pm1:\pm1:\pm1).
\tag{13}
$$

Relabel components so that all $v_i$ agree. Then one component from each of the three fibres has the same nonzero numerical class. The common wall in the arrangement contracts these three disjoint ordinary curves in relative rank one. The full-support relation makes that nodal target actually smoothable. Here

$$
n=3,\qquad q=1,\qquad
h^{2,1}(T)=h+2=m.
\tag{14}
$$

The residual Euler charge in (12) is two, so (11) is nontrivial. It is in fact a one-node small contraction, but that stronger identification is unnecessary. The deformation-space observation applies and excludes every smoothing of $Z$.

## Relative rank three with a full-support relation

Suppose $\rho=3$ and let

$$
\lambda_0v_0+\lambda_1v_1+\lambda_\infty v_\infty=0
\tag{15}
$$

be the unique relation, up to a scalar. First assume every $\lambda_i$ is nonzero. Resonance means

$$
\epsilon_0\lambda_0+\epsilon_1\lambda_1+
\epsilon_\infty\lambda_\infty=0
\quad\text{for some }\epsilon_i\in\{1,-1\}.
\tag{16}
$$

The arrangement theorem identifies (16) with a projective face contracting three ordinary curves whose classes have rank two and admit a relation with every coefficient nonzero. Its nodal target therefore has an actual smoothing with

$$
n=3,\qquad q=2,\qquad
h^{2,1}(T)=h+1=m.
\tag{17}
$$

Again (12) gives positive residual charge two. Applying the same observation excludes every smoothing of the original conic target.

## Relative rank three with a zero coefficient

It remains to treat a resonant relation (15) with a zero coefficient. Since the three vectors span a plane, its support cannot be empty. If its support had one element, no signed sum of its entries could vanish. Thus resonance forces support exactly two. Equation (16) then says that the two nonzero coefficients have equal magnitude. Equivalently, two of the vectors $v_i$ agree up to sign and are nonzero; the third is independent of them.

The coincident pair wall gives a primitive contraction of two disjoint ordinary curves, with an actual smoothing satisfying

$$
n=2,\qquad q=1,\qquad
h^{2,1}(T)=h+1=m.
\tag{18}
$$

Its residual charge is four. The small target can have two nodes or a nonnodal isolated cDV point. Either way (11) is nontrivial, and the strict gain theorem applies to any hypothetical smoothing of it. Equations (6)–(7) again give a contradiction.

This handles the zero-coefficient case without assuming a relation among its residual curves and without needing to decide which residual cDV topology occurs. All resonant configurations for ranks two and three have now been covered, proving the necessity in (1).

## Directed transition and scope

The theorem separates two actual outcomes. In the nonresonant case, the discriminant construction smooths $Z$ itself and has the Hodge change (2). In every resonant case, $Z$ has no smoothing, but the small-face construction still produces a smooth strict Calabi–Yau $T$ after removing the exceptional divisor direction. Its Hodge-sum change is $+1$ in rank two with three coincident component classes, $-1$ for the rank-three three-curve face, and $0$ for the rank-three coincident pair. The carried full-ring target retains a nontrivial small exceptional locus.

Under the established carried-minimum hypotheses, that small transition removes at least one null-prime direction and costs at most one in the Hodge sum. Its existence is not contradicted by nonsmoothability of the entire conic target: the smooth source $T$ maps to the remaining singular target $Q$.

For the complementary nonresonant smoothing, [degree-five-conic-null-prime-decrease.md](degree-five-conic-null-prime-decrease.md#result) proves the same strict null-prime decrease with cost at most two whenever the carried full-ring contraction has fibres of dimension at most one. Surviving null primes may meet or contain the contracted curve; no incidence hypothesis is needed. The carried actual minimum is preserved under the stated nonfibred-source and minimum-transport hypotheses.

The conclusion requires the single smooth rational conic exceptional divisor, the conic-blowup geometry, degree five, and relative rank two or three. Singular exceptional surfaces, additional exceptional curves outside $E$, and larger conic discriminant degree are outside this exact criterion. No general uniform bound for the remaining small contraction directions follows from the theorem.
