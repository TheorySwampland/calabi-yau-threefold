# Producing a bounded endpoint from global geometry

Date: 2026-10-28. Status: the production criteria below have complete arguments from the specified inputs, pending independent review. No universal endpoint-production theorem is obtained. The Picard-number-one obstruction is classical and is explicitly recorded by Gross; it is used to delimit the directed strategy, not claimed as a new discovery.

There are two useful general mechanisms. An effective divisor of intermediate Iitaka dimension produces a fibred smooth flop model by the accepted log MMP and abundance. An extendable nef divisor on an actual degeneration produces a fibred smooth member when its cube is zero, or a bounded polarized smooth member when its positive integral cube is uniformly bounded. Both mechanisms require a global divisor; local cDV replacements, a fibration on one central component, and the existence of a compactification do not supply that divisor.

Throughout, a smooth strict Calabi–Yau threefold means the exact class in the problem: a smooth connected complex projective threefold $X$ with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No simple-connectedness assumption is added.

## Input and direction

The following supplied results are accepted at source commit 1581d4c, with no independent audit.

* [Generalized minimal-model existence, Theorem thm:main and Corollary cor:ordinary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), version 2026-09-24: an effective rational ordinary lc boundary has a log minimal model when its adjoint is pseudo-effective. The map extracts no divisors and satisfies the stated discrepancy comparison.
* [Log abundance, Theorem thm:main](../input/openai/log-abundance/sections/introduction.tex), version 2026-09-24: a nef rational lc adjoint is semiample.
* [Numerical semiampleness, Corollary cor:cy](../input/openai/numerical-semiampleness/sections/introduction.tex), version 2026-10-03: a rational nef divisor on a projective klt Calabi–Yau pair is numerically semiample. On a smooth strict threefold this is actual semiampleness, because the numerically trivial part of its Picard group is finite.

The bounded collection $\mathscr F$ of fibred smooth strict Calabi–Yau threefolds is supplied by [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1). Its finite smooth-deformation-and-flop saturation is denoted by $\operatorname{Sat}(\mathscr F)$.

The inherited [deformation-saturated backward theorem](../../calabi-yau-threefold-hodge-bounds/work/deformation-saturated-backward-bound.md) already bounds every ancestor of this class through the stated actual projective small transitions. It retains its recorded pending-review status. The missing geometric input is a production theorem for the collection to be covered, or a complementary estimate. A path in an undirected transition graph is insufficient for applying a theorem about a directed backward closure.

## An effective nonbig divisor produces a fibration or a contraction

**Proposition.** Let $D\ne0$ be an effective rational divisor on $X$, and assume that $D$ is not big.

1. If $\kappa(X,D)\in\{1,2\}$, there is a smooth strict Calabi–Yau threefold $X'$ obtained from $X$ by finitely many flops, admitting a fibration over a base of dimension $\kappa(X,D)$.
2. If $\kappa(X,D)=0$, there are such a smooth flop model $X'$ and a projective crepant birational morphism $f:X'\to Y$ to a normal canonical $K$-trivial threefold, such that every component of the strict transform of $D$ is contracted by $f$.

Thus

$$
\boxed{X\text{ has a fibred smooth birational model}
\quad\Longleftrightarrow\quad
\exists D\ge0\text{ rational with }1\le\kappa(X,D)\le2.}
$$

**Proof.** Choose a positive rational $\epsilon$ such that $(X,\epsilon D)$ is klt. Its adjoint is pseudo-effective. The accepted ordinary minimal-model result gives a non-extracting map

$$
\phi:X\dashrightarrow Y,\qquad D_Y=\phi_*D,
$$

on which $K_Y+\epsilon D_Y$ is nef; the discrepancy comparison keeps the target pair klt.

In fact $K_Y\sim0$. A nowhere vanishing rational canonical form on $X$ has order zero along every prime of $Y$: the map extracts no divisors, so each such prime corresponds to a prime on $X$. Its canonical Weil divisor on $Y$ is therefore zero, which is Cartier. Since $Y$ is klt and its canonical divisor is Cartier, it is canonical. The same canonical form shows that the birational map is crepant for the boundary-free canonical divisors.

The log minimal model preserves the log canonical ring. More explicitly, on a common resolution $p:W\to X$, $q:W\to Y$, the discrepancy comparison gives

$$
p^*(K_X+\epsilon D)=q^*(K_Y+\epsilon D_Y)+E,
$$

where $E\ge0$ is $q$-exceptional. Taking sufficiently divisible multiples and pushing down identifies the section spaces. Hence

$$
\kappa(Y,D_Y)=\kappa(X,D)\le2.
$$

Log abundance makes $D_Y$ semiample. If its Iitaka dimension is positive, its morphism has base dimension one or two. If its Iitaka dimension is zero, a multiple of $D_Y$ is linearly trivial. An effective divisor linearly equivalent to zero on a connected projective variety is zero, so $D_Y=0$.

Take a projective crepant $\mathbf Q$-factorial terminalization $f:T\to Y$. Its existence is the standard canonical case of [BCHM, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203v2). Both $T$ and $X$ are terminal minimal models with trivial canonical class. [Kawamata, Theorem 1](https://arxiv.org/pdf/0704.1013) connects them by flops. Threefold flops starting from a smooth variety remain smooth; see [Kollár–Mori, Theorem 6.15](https://doi.org/10.1017/CBO9780511662560). Consequently $T$ is a smooth strict Calabi–Yau threefold, and it can serve as $X'$.

When $\kappa(D)>0$, compose $T\to Y$ with the semiample morphism of $D_Y$ and take Stein factorization. When $\kappa(D)=0$, every component of the strict transform of $D$ is exceptional over $Y$, because $D_Y=0$. This proves both assertions.

Conversely, pull back an ample effective divisor from the base of a fibration on a smooth birational model. Its Iitaka dimension is the base dimension. Strict transform under the flop factorization preserves the section ring and gives the required effective divisor on $X$. $\square$

This is an actual production step from an unnef divisor; it does not require selecting a nef chamber in advance. In particular, an effective nonzero divisor with a movable positive multiple and zero volume produces a fibred model: its complete system has positive Iitaka dimension, and nonbigness makes that dimension at most two.

The finite-support and effectivity conditions matter. A real class in the closed movable cone with zero volume is not an effective rational divisor, and the proposition does not rationalize or produce sections for such a class. Nor does an arbitrarily selected pencil in a big linear system have the Iitaka dimension of the complete system.

For the residual sector outside the smooth birational fibred class, the proposition has a concrete consequence: every effective nonbig rational divisor has Iitaka dimension zero and becomes entirely exceptional on an appropriate smooth flop model. A useful divisor-selection theorem must escape that exceptional case. The accepted MMP constructs the output after a divisor has been selected; it does not assert that an intermediate-Iitaka divisor exists.

## An extendable central divisor produces a smooth endpoint

Let $\pi:\mathcal X\to\Delta$ be an actual flat projective complex analytic family over a disc, with smooth strict Calabi–Yau fibres over $\Delta^*$. The same argument works for an algebraic family over a smooth pointed curve. Let $Y=\mathcal X_0$, let $\mathcal A$ be relatively ample, and suppose $\mathcal L$ is a line bundle on the family. Write

$$
D=c_1(\mathcal L|_Y),\qquad A=c_1(\mathcal A|_Y).
$$

**Theorem.** Assume that $D$ is nef and

$$
D\cdot A^2>0.
$$

Then $\mathcal L|_{\mathcal X_t}$ is nef and numerically nonzero for very general $t\ne0$, and its cube equals $D^3$. Consequently:

* If $D^3=0$, a very general smooth fibre is fibred. Every smooth fibre belongs to $\operatorname{Sat}(\mathscr F)$ and has the same uniform Hodge bound as $\mathscr F$.
* If $0<D^3\le V$ for one fixed integer $V$, very general fibres have nef and big integral divisors of volume at most $V$. Their Hodge numbers, and those of every smooth fibre in these families, are uniformly bounded in terms of $V$.

The hypotheses concern a line bundle on an existing family. They do not assert the existence of either the family or $\mathcal L$.

**Proof.** If a component of the relative Hilbert scheme of curves dominates the disc, the properness of that Hilbert component lets its curves specialize to a one-dimensional subscheme of $Y$. The degree of $\mathcal L$ is constant in this flat curve family. Its special fibre has an effective one-cycle, so that degree is nonnegative by nefness of $D$. A dominating Hilbert component therefore cannot parametrize curves of negative $\mathcal L$-degree.

There are countably many Hilbert components. Every component parametrizing negative-degree curves consequently has image in a proper analytic subset of the disc. Avoiding their union gives nefness on a very general fibre. Equivalently, in the algebraic setting the geometric generic restriction is nef. This argument does not claim that nefness is open on the whole disc.

Intersection numbers of line bundles on fibres of a flat projective family are constant. Thus

$$
(\mathcal L_t)^3=D^3,\qquad
\mathcal L_t\cdot\mathcal A_t^2=D\cdot A^2>0.
$$

The second identity guarantees numerical nontriviality. If the cube is zero, accepted numerical semiampleness, upgraded to actual semiampleness on the strict smooth fibre, gives a fibration to a base of dimension one or two. All smooth fibres over the punctured disc are smoothly deformation equivalent and have the same Hodge numbers.

If the cube is positive and bounded, apply the nef-and-big integral-volume boundedness criterion already recorded in [global-boundedness.md](global-boundedness.md#qualitative-selection-problem), using [Birkar, Corollary 1.6](https://arxiv.org/pdf/2006.11238v2). Again smooth deformation invariance transfers the Hodge bound to every smooth fibre. $\square$

### Extension from the central fibre

A sufficient condition for the extension hypothesis is

$$
H^2(Y,\mathcal O_Y)=0.
$$

For a line bundle on $Y$, the obstruction to lifting through an infinitesimal thickening lies in $H^2(Y,\mathcal O_Y)$ tensored with the square-zero base ideal. The underlying exact sequence is [Stacks Project, Lemma 37.4.1](https://stacks.math.columbia.edu/tag/0C6Q). Vanishing makes the relative Picard deformation smooth at that line bundle. The relative Picard space or stack is locally of finite presentation, so, after a local base change and shrinking, the line bundle extends over the actual family. This is a local extension assertion, not just the choice of unrelated line bundles on individual fibres.

For a rational Cartier divisor, first take one Cartier multiple. When the cube is zero the multiple is immaterial. In the positive-volume alternative, a bound for the rational cube before clearing a possibly unbounded denominator is insufficient; the bounded cube must be that of an integral extension.

For an actual reduced normal-crossing central fibre $Y=\bigcup_iY_i$, the criterion has a concrete gluing form. Suppose line bundles $L_i$ on the components glue to a line bundle $L$ on $Y$, their restrictions are nef, every $L_i^3$ is zero, and at least one has $L_i\cdot A_i^2>0$. Then

$$
L^3=\sum_iL_i^3=0,\qquad
L\cdot A^2=\sum_iL_i\cdot A_i^2>0.
$$

If $L$ extends, the theorem produces a fibred smooth member. Gluing requires actual identifications on double intersections satisfying the cocycle condition on triple intersections. Merely choosing compatible numerical classes is not enough. For two components there is no triple compatibility, but the line-bundle identification on the double surface is still required.

Every Cartier divisor supported on the central fibre restricts trivially to the smooth fibres. Its central mixed intersection with $\mathcal A^2$ is consequently zero. Adding vertical components therefore cannot supply the positivity required by the theorem. Likewise, a fibration on one component contributes no endpoint until the relevant line bundle glues, is nef on every component, and extends.

## A bounded central family has a bounded smoothing closure

There is also a route through a bounded class of singular central fibres, with no fibration requirement.

**Lemma.** Let $\mathscr Y$ be a bounded algebraic collection of projective varieties $Y$ with $H^2(Y,\mathcal O_Y)=0$. Consider actual projective disc smoothings of its members whose smooth fibres are strict Calabi–Yau threefolds. The Hodge numbers of all such smooth fibres are uniformly bounded.

**Proof.** A bounded collection admits finitely many projective families and a finite stratification on which chosen very ample line bundles have fixed Hilbert polynomials. Replace these line bundles by one sufficiently large power on each family so that their higher cohomology vanishes on every relevant central fibre. There is still a finite list of Hilbert polynomials.

For any given smoothing, extend the chosen central line bundle by the preceding Picard argument. Vanishing and cohomology-and-base-change extend its sections locally. Very ampleness persists after shrinking, so nearby smooth fibres occur in the finite collection of Hilbert schemes with those fixed polynomials. They form a bounded collection. Each named smooth fibre elsewhere on the punctured disc is deformation equivalent to one of these nearby fibres, so its Hodge numbers agree. $\square$

The same conclusion passes through arbitrary finite smooth-deformation-and-flop chains. If one also invokes the inherited saturation theorem, this entire smoothing closure is birationally bounded, with its inherited review status.

Thus inverse transitions could be useful if their singular targets were produced in a bounded algebraic class. Knowing only that a crepant resolution is in a bounded class does not by itself provide the bounded central family used here: the contractions and their supporting polarizations still have to be controlled.

## Picard number one and the necessary direction change

Every fibred smooth strict Calabi–Yau threefold has Picard number at least two. Indeed, the pullback of an ample divisor from a positive-dimensional lower-dimensional base is a nonzero rational nef class of cube zero, and is independent of an ample class.

A smooth strict threefold with $\rho(X)=1$ has no nontrivial projective birational contraction. If $f:X\to Z$ were one, the pullback of an ample divisor on $Z$ would be nonzero, nef and big but not ample. Every nonzero nef class when $\rho=1$ is a positive multiple of an ample class, a contradiction.

Smooth deformation preserves $\rho=h^{1,1}=b_2$ for this strict class, and flops preserve $\rho$. Hence no member of the rank-one sector can take even the first nontrivial forward projective transition after any allowed smooth deformation and flop. In particular,

$$
\boxed{\text{Universal directed reachability of }\operatorname{Sat}(\mathscr F)
\text{ by forward small transitions is false.}}
$$

This is the obstruction discussed in [Gross, Introduction and Definition 0.2](https://arxiv.org/pdf/alg-geom/9512002). The appropriate endpoint collection may include primitive rank-one varieties. The obstruction does not imply that a suitably enlarged endpoint collection is unbounded.

### A canonical birational model does not bypass the obstruction

**Proposition.** If $\rho(X)=1$ and $Z$ is a normal projective canonical variety with $K_Z\sim_{\mathbf Q}0$ birational to $X$, then $Z\simeq X$.

**Proof.** Take a projective crepant $\mathbf Q$-factorial terminalization $T\to Z$. Kawamata's flop theorem connects $X$ to $T$. There can be no first nontrivial flop from $X$, since it would require a projective birational contraction. Thus $T\simeq X$. The morphism $T\to Z$ likewise cannot be a nontrivial birational contraction, so it is an isomorphism. $\square$

Consequently an actual canonical degeneration whose central variety is birational to rank-one $X$ has smooth central fibre isomorphic to $X$. It is smooth near that point, and its nearby strict smooth fibres still have Picard number one. Such a degeneration cannot connect this $X$ to fibred smooth fibres. This rules out replacing the directed contraction by an unspecified canonical central model birational to the same rank-one source.

There is a different possible direction: $X$ could be a smoothing of a singular $Y$ with a fibred crepant resolution $f:F\to Y$. In this situation a fibration divisor on $F$ must fail to descend.

**Corollary.** Suppose a rank-one smooth strict $X$ occurs in a projective smoothing of a normal canonical $Y$, and $f:F\to Y$ is a projective crepant resolution by a smooth strict fibred threefold. No nonzero nef rational fibre divisor on $F$ can be the pullback of a rational Cartier divisor on $Y$.

**Proof.** If $D_F=f^*D_Y$ were such a fibre divisor, then $D_Y$ would be nef, nonzero, and satisfy $D_Y^3=0$. Rational singularities give

$$
H^2(Y,\mathcal O_Y)=H^2(F,\mathcal O_F)=0.
$$

A Cartier multiple of $D_Y$ therefore extends over the smoothing. The central-divisor theorem forces a very general smooth fibre to be fibred, contradicting its Picard number one. $\square$

The same argument applies whenever the smooth fibre lies outside $\operatorname{Sat}(\mathscr F)$, without assuming rank one. A fibration on a crepant resolution of its degeneration must use a divisor class which is lost when passing to a Cartier class on the singular target. Producing that global defect, together with a projective crepant resolution and an actual smoothing, is additional geometry; a local singularity model does not provide it.

## What the generalized MMP and compactification supply

On a smooth $K$-trivial $X$, an admissible generalized adjoint

$$
K_X+B+M_X
$$

with $B\ge0$ and nef higher-model data is pseudo-effective: the trace $M_X$ is the pushforward of a nef, hence pseudo-effective, divisor. The Mori-fibre alternative of the supplied theorem is therefore unavailable for this adjoint. The minimal-model alternative can reveal a fibration when the selected divisor has intermediate Iitaka dimension, as proved above. It does not manufacture that dimension.

In Picard number one, a nonzero pseudo-effective rational class is big, and a numerically trivial adjoint produces no positive-dimensional Iitaka base. Allowing the nef data to descend from a higher model does not change this numerical alternative on $X$. For projective-bundle ambient constructions, the complementary [primitive-endpoint-production.md](primitive-endpoint-production.md) proves that an ordinary klt Mori fibre model retains the original $X$ as its maximal rationally connected quotient.

Three standard constructions consequently have narrower outputs than a bounded-endpoint theorem:

* [Kollár–Xu, Theorem 2](https://arxiv.org/pdf/1906.05907) makes each irreducible component of the moduli of polarized Calabi–Yau pairs projective. It does not select finitely many components or uniformly bound the degree of an integral polarization as $X$ varies. For a chosen polarized family, that degree is constant in the degeneration.
* [Nicaise–Xu, Theorem 2.3.6](https://arxiv.org/pdf/1307.4041v2) supplies good minimal dlt models for the stated algebraic-curve degenerations with semiample generic canonical divisor. It acts on an existing family and preserves its generic variety. It does not select a new deformation class or ensure a central extendable isotropic divisor.
* A pencil in a sufficiently ample linear system on arbitrary $X$ gives a morphism to $\mathbf P^1$ after blowing up its base locus. A general fibre is the strict transform of a smooth ample surface $S$, for which $K_S=H|_S$ is ample. This is a general-type surface fibration on a nonminimal threefold. The complete divisor $H$ still has Iitaka dimension three, so the pencil does not meet the effective-divisor production criterion.

These are statements about the conclusions and inputs of the cited constructions, not assertions that no stronger global theorem can be developed from them.

## Remaining production target

The results leave three concrete global tasks.

1. In a sector with Picard number at least two, produce an effective divisor of Iitaka dimension one or two, or an actual degeneration carrying an extendable nonzero nef integral class of cube zero. Either output now constructs a bounded fibred representative.
2. In the primitive sector, including Picard number one, produce a bounded algebraic endpoint class or a central integral polarization of uniformly bounded positive cube. Properness of each polarized moduli component preserves a chosen cube and does not select a uniform one.
3. If reverse transitions are used to create new divisor classes, produce a bounded class of singular central models, or establish another estimate controlling all required forward smoothing steps. The inherited backward theorem cannot be applied to an arbitrary zigzag by reversing its arrows.

The companion [ambient-production note](primitive-endpoint-production.md) identifies two further sufficient global inputs: an actual uniformly klt Fano smoothing of a selected projective cone, and smooth categorical Fano hosts of uniformly bounded dimension. Neither input is presently produced for every strict Calabi–Yau threefold.

The local constraints in [cone-topology.md](cone-topology.md) and [circuit-relation-budget.md](circuit-relation-budget.md) remain compatible with these targets. The divisors and bounded central families required here are global data; none follows from coalescing local cDV neighbourhoods. The unrestricted Hodge-number proposition therefore remains unresolved.
