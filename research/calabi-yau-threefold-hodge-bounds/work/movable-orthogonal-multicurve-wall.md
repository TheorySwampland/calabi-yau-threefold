# Exposure of a movable multicurve wall

Date: 2026-10-25. Status: new global exposure theorem, pending separate mathematical review. Numerically proportional fibre components force a primitive small contraction with at least as many exceptional components after projective flops, provided their common annihilator meets the interior of the relative movable cone. This removes the common-ray exposure and single-ordinary-node obstruction in the degree-seven node-attachment problem. It does not by itself preserve the marked surface through the preliminary flops or prove the exact two-node hypothesis of the existing neutral repair.

## Statement

Let $f:X\to Y$ be a crepant projective birational morphism from a smooth projective threefold to a normal Gorenstein threefold, with fibres of dimension at most one. Work in the finite relative Fano-type chamber framework established in the [primitive residual note](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target). In particular, there are finitely many relative nef chambers on the smooth projective flop models of $X$ over $Y$, each rational polyhedral, and every rational movable class has a nef model reached by its directed flop programme.

Suppose $C_1,\ldots,C_r$ are distinct irreducible components of fibres of $f$, possibly over different points, with

$$
[C_i]=a_i\alpha\quad\text{in }N_1(X/Y),
\qquad a_i>0.
\tag{1}
$$

Assume that there is a relatively open nonempty subset

$$
U\subset\alpha^\perp\cap\operatorname{Mov}(X/Y)^\circ
\tag{2}
$$

whose members have strictly positive degree on the generic contracted curve of every exceptional prime. For a prime with several geometric generic components, require positivity on each component. All these are rational open conditions on the hyperplane $\alpha^\perp$.

Then some smooth projective flop model $X_D$ over $Y$ has a projective primitive small contraction

$$
q:X_D\longrightarrow Z\longrightarrow Y,
\qquad \rho(X_D/Z)=1,
\tag{3}
$$

whose contracted numerical space is the marked line $\mathbf R\alpha$ and whose exceptional locus has at least $r$ irreducible components. More precisely, if $r_y$ of the chosen curves lie over $y\in Y$, at least $r_y$ exceptional components of $q$ lie over that same point.

The assertion concerns the marked numerical line; the effective orientation can change during flops. It also counts components on the final model, without asserting that they are the strict transforms of the original $C_i$.

For $r\ge2$, the target of $q$ cannot have exactly one ordinary double point as its entire singular locus.

## Local input

Use [Wemyss, *Flops and clusters in the homological minimal model programme*, Invent. Math. 211 (2018), 435–521](https://eprints.gla.ac.uk/144613/7/144613.pdf). Its Setup 2.9 allows a complete local Gorenstein base with a crepant morphism and fibres of dimension at most one; the base need not have isolated singularities. The following statements apply to each completed local morphism obtained from $f$.

* Section 2.2 provides divisor classes $L_i$ dual to the individual fibre components and tilting summands $\mathcal N_i$ with $c_1(\mathcal N_i)=-L_i$.
* Lemma 5.18 and Corollary 5.25 give a finite central hyperplane arrangement whose positive orthant is a chamber.
* Theorem 4.2 identifies actual flops with mutation, including the derived functors. Theorem 5.12(4), Corollary 5.14 and Lemma 5.22 transport genericity across either sign of a mutated coordinate, away from its zero hyperplane.

The last statement is applied only along actual flops. Some other local GIT walls can return the same geometric model, as Corollary 5.23 explains; no identification of all GIT chambers with distinctly marked global models is needed.

## The divisor marking under a flop

Fix a completed local model and one actual flop at the component indexed by $i$. Let $b_j$ be the multiplicities in the exchange approximation. Write $L_j$ and $L_j^+$ for the respective divisor bases on the two models. Under strict transform, the relevant coordinate change is

$$
L_j^+=L_j\quad(j\ne i),
\qquad
L_i^+=\sum_{j\ne i}b_jL_j-L_i.
\tag{4}
$$

There is a necessary distinction in proving (4). Since the original morphism to the complete local base can be divisorial, an equality of determinants of reflexive modules on that base alone would lose exceptional divisor classes. Instead use the functorial identification in Theorem 4.2(2). The projective resolution (2.K), transported through the tilting equivalence, identifies the new summand with the class of the cone

$$
\mathcal N_i\longrightarrow
\bigoplus_{j\ne i}\mathcal N_j^{\oplus b_j}.
\tag{5}
$$

On the common open complement of the actual flopping curves, the flop functor is the identity. Taking determinants there gives (4), because $c_1(\mathcal N_j)=-L_j$. This open set contains every divisorial generic point, so the equality extends to the divisor classes under strict transform. The geometric determinant comparison in the proof of Proposition 4.17, pp. 473–474, supplies the same bridge through the intermediate small contraction.

Consequently, for a fixed divisor class

$$
D=\sum_j\theta_jL_j=\sum_j\theta_j^+L_j^+,
\qquad
\theta_i^+=-\theta_i,
\quad
\theta_j^+=\theta_j+b_j\theta_i\ (j\ne i).
\tag{6}
$$

This is exactly the stability-coordinate transformation in Section 5. Thus the local arrangement is transported in the actual divisor marking, including its exceptional-divisor coordinates.

If $D\cdot C_i\ne0$, choose a neighbourhood of $D$ on which this coordinate remains nonzero. The genericity equivalence identifies the non-generic loci in that neighbourhood. For the negative side, apply Theorem 5.12(4) to the inverse mutation, whose mutated coordinate is positive; Lemma 5.22 identifies its inverse coefficients. This uses the stable-object equivalence, rather than only the resulting isomorphism of coarse moduli spaces. Since both loci are finite unions of hyperplanes, the invertible linear map (6) sends their individual hyperplane germs through $D$ bijectively to those through the transformed $D$. In particular, the rank of the collection of their normals is preserved.

## Global construction

Choose a rational $D\in U$ that avoids the annihilator of every relative extremal-ray class on every smooth projective flop model, unless that class lies in $\mathbf R\alpha$. There are only finitely many rays to exclude. An annihilator that contains the entire hyperplane $\alpha^\perp$ has normal proportional to $\alpha$, so the required choice is possible.

Run the global $D$-directed programme over $Y$. Since $D$ is in the interior of the movable cone, it consists of projective flops and terminates on a smooth projective model $X_D$ where $D$ is nef and semiample over $Y$. Denote its contraction by $q$.

At each chosen point $y$, initially $D\cdot C_i=0$ for the $r_y$ specified components. These are $r_y$ independent coordinate equations in the local divisor space: the components have independent degrees locally even though their global numerical classes are proportional. Hence the initial local parameter lies on at least $r_y$ independent arrangement hyperplanes.

Track these hyperplane germs through the actual global $D$-flops. A global flop can contract several components in a completed local fibre. For this local calculation, factor that small flop into individual $D$-negative flops over its common small target. Such a factorization follows by running the local $D$-programme; its endpoint is the same relatively $D$-ample model. These intermediate local models do not have to globalize. Each mutated coordinate is strictly negative at the current $D$, so the germ argument following (6) applies at every step.

The local parameter on $X_D$ therefore still lies on at least $r_y$ independent hyperplanes. Since $D$ is nef, its local coordinates are nonnegative. Write

$$
J_y=\{j:\theta_j(D)=0\}.
\tag{7}
$$

An arrangement hyperplane through this parameter cannot meet the interior of the positive orthant, because that orthant is an arrangement chamber. Its normal consequently has coefficients of one sign. Vanishing at $D$ forces every coefficient outside $J_y$ to be zero. Thus all normals to arrangement hyperplanes through $D$ lie in the $|J_y|$-dimensional coordinate space supported on $J_y$. Their independence gives

$$
|J_y|\ge r_y.
\tag{8}
$$

The curves indexed by $J_y$ are precisely the local fibre components contracted by $q$. Summing (8) over the chosen points proves the component bound and also shows that $q$ is nontrivial.

By the generic choice of $D$, every extremal ray of the $D$-zero face lies in $\mathbf R\alpha$. The relative cone contains no line, so this face is one-dimensional and $\rho(X_D/Z)=1$. Positivity on the generic contracted curves of every exceptional prime prevents $q$ from contracting a divisor. As all fibres of $f$ have dimension at most one, there is no other divisorial possibility. Hence $q$ is small, proving (3).

## Application to a degree-seven node attachment

Adopt the geometric setup of the [degree-seven attachment note](degree-seven-node-attachment-neutral-repair.md). An ordinary curve $C$ outside a smooth rational primitive degree-seven divisor $E$ meets the node of its reducible conic fibre $A+B=F$. After flopping $C$, the transformed surface $E'$ is smooth of cube six and has fibre

$$
F=A'+B'+2L,
\qquad
[A']=[B']=\alpha=F/2+[C],
\qquad
E'\alpha=0.
\tag{9}
$$

Here $A'$ and $B'$ are distinct disjoint $(-2)$-curves on $E'$, and $F,\alpha$ are linearly independent. Suppose $E'$ is the sole exceptional prime over the carried target. The relative movable interior is then characterized by positivity on its generic fibre class $F$. Indeed, outside $E'$ a relative base locus has no divisorial component, while positive degree on the generic resolved surface fibre excludes $E'$ from that locus. Therefore

$$
\alpha^\perp\cap\{D:D\cdot F>0\}\ne\varnothing
\tag{10}
$$

is the required movable open set. The theorem produces an actual primitive projective small contraction on a flop model, with at least two exceptional components and contracted numerical line $\mathbf R\alpha$. Its intersection with the marked divisor class $E'$ is zero.

Under the accepted primitive small-smoothing criterion, this target is smoothable because it is not the single-node exception. The component bound also implies nonnegative Hodge-sum change. Put $\nu=\tfrac12\sum_z(n_z+\mu_z)$, where $n_z$ and $\mu_z$ are the exceptional-component count and Milnor number over each singular point. The [cDV transition calculation](cdv-small-transition-loss.md) gives $\nu\ge\sum_z n_z\ge2$ and

$$
\Delta h^{1,1}=-1,
\qquad
\Delta h^{2,1}=\nu-1\ge1,
\qquad
\Delta(h^{1,1}+h^{2,1})=\nu-2\ge0.
\tag{11}
$$

This first smoothing has zero intersection with the marked null-prime class. It therefore does not itself prove a strict decrease in the null-prime count. Preliminary flops might change the geometry of the marked surface, and the final exceptional locus may have additional components or nonordinary local singularities. Preserving a suitable rational divisor and obtaining its subsequent type-III contraction remain separate steps. In particular, (11) does not assert the exact neutral two-step transition of the attachment note without its additional surface-preservation argument.

The subsequent [degree-seven common-ray repair](degree-seven-common-ray-repair.md) removes the ordinary-node and exact-support assumptions when the ray is already small and extremal on the marked post-attachment model $X'$. It allows finite-width pagodas at the two marked curves and additional cDV fibres disjoint from $E'$, and obtains total change $(-2,+\nu)$ with $\Delta S=\nu-2\ge0$ and strict null-prime decrease. The present exposure theorem produces the ray on a possibly later flop model; it does not automatically carry the required marked surface geometry to that model. That is the remaining compatibility issue between the two results.

For residual exclusion, this compatibility issue is now bypassed by [exhaustion of zero-label small transitions](zero-label-small-transition-exhaustion.md). Minimize $h^{1,1}$ among models reachable by the permitted flops and primitive small smoothings with nonnegative Hodge-sum change. Every primitive small contraction on every flop model of the resulting saturated variety must then be a single ODP, including contractions orthogonal to every null prime. The multicurve contraction constructed above contradicts this condition. Thus the specified one-prime degree-seven node attachment cannot occur after saturation, without transporting the marked degree-six surface through the exposing flops. Surface transport remains a gap only in concatenating the two constructions into a direct two-step repair from the original marked model; the saturated exclusion is proved within the stated hypotheses.
