# Orthogonality over a nonordinary small fibre

Date: 2026-10-25. Status: new deduction from the local cDV chamber arrangement and relative finite generation, with an independent audit of the proportional-class case; pending separate mathematical review. After the primitive and noncommuting rank-two removal tests fail on every projective flop model over the fixed ample model, every component over a nonordinary point of any projective small target is orthogonal to every null prime. The argument constructs the required global projective face by a divisor MMP.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad \dim f^{-1}(y)\le1
\tag{1}
$$

be the carried birational ample-model morphism. Write $E_1,\ldots,E_e$ for its exceptional prime divisors and retain these names for their strict transforms under flops over $Y$. Assume the following exhaustion statements hold on **every smooth projective model obtained by flops over $Y$**.

* **Primitive exhaustion.** A primitive projective small contraction with nonzero intersection against some $E_a$ contracts exactly one curve to exactly one ordinary double point.
* **Rank-two exhaustion.** A projective small contraction of relative Picard rank two whose exceptional curve space is not orthogonal to some $E_a$ has a product of two rank-one flop fans. Equivalently for the criterion used here, its transverse chamber arrangement cannot contain three distinct lines.

These are the residual conclusions supplied by [primitive-cdv-null-prime-finite-residual.md](primitive-cdv-null-prime-finite-residual.md) and [rank-two-small-null-prime-budget.md](rank-two-small-null-prime-budget.md). In the second statement, the excluded configurations are the noncommuting rank-two small contractions; it is essential that their joint contraction is small.

Then, for every projective small contraction

$$
X'\xrightarrow{p}Z\longrightarrow Y
\tag{2}
$$

from any such flop model, one has

$$
\boxed{
E_a\cdot C=0
\quad\text{for every }a\text{ and every irreducible }C\subset p^{-1}(z)
\text{ with }z\text{ not an ordinary double point}.
}
\tag{3}
$$

The statement is about every component of each nonordinary fibre, not only the numerical ray of an exposed primitive contraction. It does not assert that all fibres of $p$ are ordinary, or that the ordinary-node classes are independent.

## Global visibility of a local wall

Fix (2), and identify divisor classes on its marked flop models. Put

$$
W=N^1(X'/Z)_{\mathbf R},\qquad V=N_1(X'/Z)_{\mathbf R}=W^*.
\tag{4}
$$

For every Cartier divisor $D$ on $X'$, the evaluation map

$$
p^*p_*\mathcal O_{X'}(D)\longrightarrow\mathcal O_{X'}(D)
\tag{5}
$$

is an isomorphism away from the exceptional locus of $p$. That locus has codimension at least two, so $D$ has no relatively fixed prime divisor. Consequently the relative movable cone is all of $W$.

For completeness, the relative Fano-type argument from the [finite residual note](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target) applies over $Z$. Choose ample Cartier divisors $B$ on $X'$ and $A_Z$ on $Z$. Since $p$ is birational, $p_*\mathcal O_{X'}(-B)$ has generic rank one, and a sufficiently positive twist gives an effective divisor

$$
G\sim mp^*A_Z-B.
\tag{6}
$$

For sufficiently small rational $\epsilon>0$, the pair $(X',\epsilon G)$ is klt and $-(K_{X'}+\epsilon G)$ is ample over $Z$.

Relative finite generation gives a finite chamber decomposition and a terminating divisor MMP with semiample nef endpoint for every rational movable class. This follows from [BCHM, arXiv Corollaries 1.1.5, 1.1.9 and 1.3.1](https://arxiv.org/pdf/math/0610203#page=9); the relative construction is applied on an affine cover of the base. The [finite residual note](primitive-cdv-null-prime-finite-residual.md#why-only-finitely-many-chambers-occur-over-the-fixed-target) explains the resulting finiteness of global marked models.

Run this MMP for a globally defined rational class $D\in W$. Every step is over $Z$ and is a flop: there is no exceptional divisor available for a divisorial contraction, and the canonical class is numerically trivial. Its endpoint $X_D$ is smooth and projective. The semiample transform of $D$ defines

$$
X_D\xrightarrow{q_D}Z_D\longrightarrow Z.
\tag{7}
$$

The morphism $q_D$ is small, since a divisor contracted by it would also be contracted by the small morphism $X_D\to Z$. Thus the relative flop fan has support all of $W$, and each rational face under discussion defines an actual projective small contraction over $Y$.

Here is how its local structure is identified. The target $Z$ has finitely many isolated cDV singularities. For a singular point $z$, let $W_z$ be the local relative divisor space of its smooth small resolution. The product of restriction maps gives an injection

$$
W\lhook\joinrel\longrightarrow\bigoplus_zW_z,
\tag{8}
$$

because degrees on the exceptional curves detect relative numerical equivalence.

The required local input is [Nabijou–Wemyss, §§2.1–2.3, Remark 2.4 and Theorem 4.4](https://arxiv.org/pdf/2109.13289#page=7): the local curve space has the exceptional components as a basis, and the ample chambers of the marked smooth small models are the chambers of the restricted ADE root hyperplanes. Theorem 4.4 identifies all local crepant models in this description. Only this local fan statement is used below; no GV multiplicity formula is needed.

A divisor is relatively nef exactly when its degrees on every contracted curve are nonnegative. Therefore the global fan in $W$ is the restriction, or common refinement, of the product of these local fans. To check that all resulting chambers are globally realized, choose a rational point outside their walls and run the global divisor MMP just constructed. The resulting nef model must have the prescribed local ample chambers. Boundary faces follow by taking closures, or directly by applying the same MMP to a rational boundary class.

This does not require choosing an arbitrary collection of local partial resolutions and asserting that it glues. A global divisor class and its global MMP provide the projective model.

## Face of a prescribed numerical rank

Use the original local curve markings, and denote the image in $V$ of a local restricted positive root $\beta$ by $c_\beta$. This image is nonzero: an original $p$-ample divisor has positive degree on every positive combination of the original exceptional components. Thus every local root hyperplane cuts $W$ in a genuine hyperplane $c_\beta^\perp$.

Let $S\subset V$ be spanned by some of these root classes, with $\dim S=r$, and put $L=S^\perp\subset W$. Choose a rational point $D\in L$ avoiding every root hyperplane that does not contain $L$. Such a point exists because the arrangement is finite and rational. The normals of the hyperplanes through $D$ span exactly $S$: they lie in $S$ by the choice of $D$, and the chosen generators of $S$ all occur.

It follows that the face containing $D$ has codimension $r$. On a global nef model containing that face, (7) has

$$
N_1(X_D/Z_D)_{\mathbf R}=S,\qquad \rho(X_D/Z_D)=r.
\tag{9}
$$

In particular, a root wall is globally visible as a primitive small contraction, and a codimension-two intersection of independent global root walls is visible as a rank-two small contraction. If $r=2$ and three distinct global root hyperplanes contain $L$, the transverse fan has at least six chambers, so it cannot be a product of two rank-one fans. This is the noncommuting case excluded by rank-two exhaustion.

The local rank of a wall contraction can exceed its global rank. If two linearly independent local root classes have proportional global images, a generic point on their common global wall lies in the intersection of two independent local hyperplanes. The local face then has codimension at least two. Its contraction has local relative rank at least two and contracts at least two local components, even though (9) has global rank one. Hence it cannot be the resolution of exactly one ordinary double point.

## Root along a Dynkin path

Fix a singular point $z$ of $Z$. Write $\Delta$ for its connected ADE Dynkin diagram and $I$ for the vertices deleted in the partial resolution associated with a general surface section. The retained vertices $J=\Delta\setminus I$ correspond to the exceptional components $C_i$ of $p^{-1}(z)$.

Suppose $|J|\ge2$ and fix $i\in J$. Choose another retained vertex $j$ at minimum graph distance from $i$. Every interior vertex of the unique path from $i$ to $j$ lies in $I$. This path is a Dynkin subdiagram of type $A$, so the sum of its simple roots is a positive root. After quotienting out the deleted simple roots, its image is

$$
\beta=[C_i]+[C_j].
\tag{10}
$$

Thus the three local restricted positive roots

$$
[C_i],\qquad [C_j],\qquad [C_i]+[C_j]
\tag{11}
$$

occur. This elementary path argument supplies the third wall; it does not assume that the global relative curve classes remain independent or that a chosen local contraction is projective globally.

## Proof of orthogonality

Suppose $z$ is not an ordinary double point and some component $C_i\subset p^{-1}(z)$ satisfies $E_aC_i\ne0$. Write $c_i\in V$ for its global relative class.

First suppose $p^{-1}(z)$ has only one irreducible component. The local divisor space $W_z$ is one-dimensional. Choose a generic rational point $D$ on the global wall $c_i^\perp$ and form the primitive contraction (7). Its image in $W_z$ is zero, so locally $q_D$ contracts the whole fibre of the small resolution over the original germ $(Z,z)$. Local flops may change the small resolution but do not change this target germ. Thus $q_D$ has a nonordinary singular point. Its curve line is $\mathbf Rc_i$, on which $E_a$ is nonzero, contradicting primitive exhaustion.

Now suppose the fibre has at least two components. Choose $j$ by the Dynkin-path construction. There are two cases.

* If $c_i,c_j$ are proportional in $V$, their proportionality factor is positive, as an original $p$-ample divisor has positive degree on both. The common wall has global rank one. The two local root classes are independent, so the local-rank observation following (9) shows that its primitive global contraction cannot contract exactly one ordinary node. Since $E_a$ is nonzero on its global curve line, primitive exhaustion again gives a contradiction.
* If $c_i,c_j$ are independent in $V$, set $S=\operatorname{span}(c_i,c_j)$. The three roots in (11) give three distinct hyperplanes $c_i^\perp,c_j^\perp,(c_i+c_j)^\perp$ containing $S^\perp$. The construction (9) gives a projective rank-two small contraction whose transverse arrangement has at least three lines. Its exceptional curve space is $S$, and $E_a$ is nonzero on $S$. This contradicts rank-two exhaustion.

Every possible nonzero intersection has led to a contradiction, proving (3).

## Consequence and scope

For any small contraction (2), let

$$
V_1=\operatorname{span}_{\mathbf Q}\{[C]:C\text{ lies over a nonordinary point of }Z\}.
\tag{12}
$$

Under the exhaustion hypotheses, the null-prime pairing factors through the quotient:

$$
V_1\subseteq\bigcap_a\ker(E_a\cdot-),\qquad
N_1(X'/Z)_{\mathbf Q}/V_1\longrightarrow\mathbf Q^e.
\tag{13}
$$

This is the quotient that appears in the [mixed cDV and node smoothability criterion](mixed-cdv-node-period-obstruction.md). Thus, after these two kinds of removal are exhausted, only the ordinary-node part of an arbitrary small face can carry nonzero null-prime labels.

The theorem needs no uniform bound on the local ADE rank, the number of exceptional components, or the ambient Picard number. It does need exhaustion on all projective flop models over the fixed $Y$. Exhaustion only on the original chamber, or exclusion only of primitive contractions, does not supply the rank-two contradiction. The conclusion also supplies no bound on the number of ordinary nodes or on higher-rank nodal circuits, and it does not establish the existence of a small face joining a divisorial ruling to external curves.

For an existing nodal small contraction, the [nodal-flat theorem](nodal-flat-removal-criterion.md) now exposes every numerical matroid flat projectively after relative flops and identifies its actual smoothability with the absence of coloops. A circuit closure carrying a nonzero null-prime label therefore gives a real removal with cost at most its circuit size minus two. The note also isolates why a bound on the number of labelled nodes does not control arbitrarily many independent zero-labelled nodes in the same circuit; no uniform circuit-size bound is inferred here.
