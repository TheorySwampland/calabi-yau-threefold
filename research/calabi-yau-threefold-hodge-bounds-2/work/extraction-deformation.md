# Deforming a map while preserving its extraction support

Date: 2026-10-28. Status: new general deduction, pending separate mathematical review. A favorable rational map persists through deformations that extend a suitable resolution of the map. The extraction Iitaka dimension is constant on such a family with fixed rationally connected target. This produces actual favorable field inclusions nearby, rather than only transferring a Hodge bound already proved at one fibre.

The result also gives a limitation: deforming a map within this controlled family cannot turn a big extraction divisor into a nonbig one. A general-type normal closure likewise stays of general type whenever its smooth projective model deforms smoothly.

## A family with fixed target

Let $T$ be a smooth connected complex variety. Suppose

$$
\mathcal W\xrightarrow{a}\mathcal X\longrightarrow T,
\qquad h:\mathcal W\longrightarrow S\times T
\tag{1}
$$

has the following properties.

* Both $\mathcal W\to T$ and $\mathcal X\to T$ are smooth projective families of connected threefolds.
* Every $a_t:W_t\to X_t$ is birational.
* The target $S$ is a fixed smooth projective threefold with $H^1(S,\mathcal O_S)=0$. Rationally connected targets satisfy this condition.
* There are finitely many relative divisors $F_1,\ldots,F_r\subset\mathcal W$, flat over $T$ with geometrically integral fibres, whose fibres are exactly the exceptional prime divisors of $a_t$, for every $t$.
* For at least one $t$, the morphism $h_t:W_t\to S$ is generically finite and dominant.

A sequence of blowups along smooth relative centres with the relevant incidence pattern fixed is one way to obtain the exceptional-divisor hypothesis. The statement does not assume that an arbitrary deformation of the source supplies such a sequence.

Let $\phi_t:X_t\dashrightarrow S$ be the induced rational map. Define $E_t$ to be the reduced image of every prime of the normalization of $S$ in $\mathbf C(X_t)$ that is exceptional over $X_t$, as in [extraction-production.md](extraction-production.md).

**Theorem.** Every $h_t$ is dominant and generically finite of the same degree $e$, and

$$
\boxed{\kappa(S,E_t)\text{ is independent of }t.}
\tag{2}
$$

Consequently, if the sources are strict smooth projective Calabi–Yau threefolds, then nonbig extraction support at one fibre gives actual degree-$e$ maps with nonbig extraction support at every fibre of (1). The [full extraction-support criterion](extraction-support-bound.md) applies to those maps when $S$ is rationally connected.

### Constant degree and constant image dimension

Choose an ample Cartier divisor $A$ on $S$, and set $P=h^*\operatorname{pr}_S^*A$. Intersection numbers in the flat projective family are constant. At a fibre where $h_t$ has degree $e$,

$$
P_t^3=eA^3>0.
$$

The same positive intersection holds at every fibre. Thus no $h_t$ can have image of dimension at most two; each is dominant, and the projection formula gives the same degree $e$.

For each relative exceptional divisor, the number

$$
d_i=P_t^2F_{i,t}
\tag{3}
$$

is independent of $t$. It is positive exactly when $h_t(F_{i,t})$ is a surface, and is zero when the image has dimension at most one. Therefore an exceptional divisor cannot acquire or lose a divisorial target image in this family.

The Stein factorization of $h_t$ shows that the extraction support is precisely

$$
E_t=\bigcup_{d_i>0}h_t(F_{i,t})
\tag{4}
$$

with reduced structure. This uses all the exceptional primes of $a_t$, not only the base locus visible on $X_t$.

### Relative image and its divisor class

For each $i$ with $d_i>0$, let $\mathcal B_i$ be the reduced closed image of $F_i$ in $S\times T$. It is an integral horizontal divisor: its fibres have dimension two, by (3). Since $S\times T$ is smooth, $\mathcal B_i$ is Cartier. It contains no whole fibre $S\times\{t\}$, so its restriction to each fibre is a nonzero effective Cartier divisor.

Properness identifies its fibre support with the actual image:

$$
\operatorname{Supp}(\mathcal B_i|_{S\times\{t\}})
=h_t(F_{i,t}).
\tag{5}
$$

The restriction can have a multiplicity. Different $\mathcal B_i$ can also have coincident fibre supports. Neither phenomenon causes a problem. Put

$$
\mathcal D=\sum_{d_i>0}\mathcal B_i,
\qquad D_t=\mathcal D|_{S\times\{t\}}.
$$

Then $D_t$ is effective and has exactly the same support as $E_t$. Coefficientwise comparison by positive multiples gives

$$
\kappa(S,D_t)=\kappa(S,E_t).
\tag{6}
$$

The line bundle $\mathcal O_{S\times T}(\mathcal D)$ gives a family of points in $\operatorname{Pic}(S)$. Since $\operatorname{Pic}^0(S)=0$, this family is locally constant and hence constant on connected $T$. Thus all $D_t$ are linearly equivalent. Equation (6) proves (2), including the case when the index set is empty and $E_t=0$.

It is not necessary that the reduced divisors $E_t$ themselves form a flat family or have a constant divisor class. The effective sum $D_t$ handles both support collisions and multiplicity changes.

## Intrinsic extraction dimension

The theorem immediately gives

$$
\kappa_{\rm exc}\bigl(X_t/\mathbf C(S)\bigr)
\le\kappa(S,E_t)=\kappa(S,E_{t_0}).
\tag{7}
$$

Here each field inclusion is the one furnished by $\phi_t$; no identification between the fields $\mathbf C(X_t)$ is assumed.

There is a useful strengthening when the source-saturation condition can also be followed through the family. Suppose finitely many relative divisors $G_j\subset\mathcal W$, flat with geometrically integral fibres, account for every prime divisor of $W_t$ whose image under $h_t$ has dimension at most one. Choose a relatively ample Cartier divisor $H$ on $\mathcal X$. The numbers

$$
(a_t^*H_t)^2G_{j,t}
\tag{8}
$$

are constant, and vanish exactly when $G_{j,t}$ is exceptional over $X_t$.

If every prime of $X_{t_0}$ has a divisorial centre on $S$, every $h_{t_0}$-exceptional prime is $a_{t_0}$-exceptional. All numbers (8) vanish, so the same holds at every $t$. Thus the global source-saturation condition persists. By [the minimizing-target theorem](extraction-production.md#source-divisor-saturation),

$$
\boxed{\kappa_{\rm exc}\bigl(X_t/\mathbf C(S)\bigr)
=\kappa(S,E_t)
\text{ is constant}.}
\tag{9}
$$

The extra list $G_j$ is substantive. Flat control of the source blowups alone does not assert that every prime contracted by the varying rational map has already been accounted for.

## Extending a resolved map from one fibre

The family (1) need not be assumed wholly in advance. A standard cohomological condition produces the morphism $h$ once a family of the source resolution has been produced.

Suppose $\mathcal W\to T$ and $a:\mathcal W\to\mathcal X$ satisfy the source and exceptional-divisor conditions of (1), and suppose a morphism $h_0:W_0\to S$ is given. If

$$
\boxed{H^1(W_0,h_0^*T_S)=0,}
\tag{10}
$$

then, after replacing a neighbourhood of $0$ by an étale neighbourhood, $h_0$ extends to a morphism $h:\mathcal W\to S\times T$.

For clarity, the deformation-theoretic reason is elementary. Over a square-zero thickening of the parameter, smoothness of $S$ gives local lifts of a map. Differences of two lifts are sections of the pullback tangent sheaf tensored with the square-zero ideal. Their gluing obstruction lies in $H^1(W_0,h_0^*T_S)$ tensored with that ideal. Condition (10) kills these obstructions. The relative Hom scheme, which is locally of finite presentation for these projective data, is therefore smooth over $T$ at $h_0$ and has a section after an étale localization. This is an extension of the actual morphism on the resolved source.

If $h_0$ is generically finite, the constant-intersection argument above keeps its degree fixed. If its extraction support is nonbig, theorem (2) preserves that property on this neighbourhood. Thus (10), together with the specified deformation of the resolution, supplies an open-family production criterion for favorable field inclusions.

### Projective target and a base-ideal test

For $S=\mathbf P^N$, put $B_0=h_0^*\mathcal O_{\mathbf P^N}(1)$. The pulled-back Euler sequence shows that

$$
H^1(W_0,B_0)=0,\qquad H^2(W_0,\mathcal O_{W_0})=0
\quad\Longrightarrow\quad H^1(W_0,h_0^*T_{\mathbf P^N})=0.
\tag{11}
$$

The second vanishing holds when $W_0$ is a smooth birational model of a strict Calabi–Yau threefold. The first is a condition on the resolved linear system, not merely on a positive divisor on $X_0$.

For example, suppose $a_0$ resolves a prescribed base ideal $\mathcal I$ and

$$
(a_0)_*\mathcal O_{W_0}(B_0)=\mathcal I\otimes L_0,
\qquad
R^j(a_0)_*\mathcal O_{W_0}(B_0)=0\quad(j>0).
\tag{12}
$$

These equalities hold for the usual blowup of a smooth centre with a nonnegative imposed multiplicity, and for disjoint such centres. Then

$$
H^1(W_0,B_0)=H^1(X_0,\mathcal I\otimes L_0).
$$

If $H^1(X_0,L_0)=0$, this is the cokernel of the restriction map

$$
H^0(X_0,L_0)\longrightarrow
H^0\bigl(X_0,L_0\otimes(\mathcal O_{X_0}/\mathcal I)\bigr).
\tag{13}
$$

Independent imposed conditions therefore give an explicit sufficient test for extending the resolved map. The base centre must still deform in the specified family. For a smooth centre, the usual embedded obstruction space is $H^1(N_{C/X})$; if incidence with earlier exceptional divisors must be preserved, the relevant normal bundle is the one inside that specified stratum. Unobstructedness of the Calabi–Yau source alone does not remove these additional map and centre obstructions.

As a special case, any finite morphism $f_0:X_0\to\mathbf P^3$ from a strict Calabi–Yau threefold extends along all sufficiently small projective deformations after étale localization: the ample line bundle $L_0=f_0^*\mathcal O(1)$ extends because $H^2(\mathcal O_{X_0})=0$, and its four defining sections extend because $H^1(L_0)=0$. Global generation remains open, and the degree remains $L_0^3$. Here the extraction support stays empty. This statement concerns persistence of the actual map; it is not used as a new proof of the previously established Hodge-bound transfer.

## Normal closure in a smooth family

Suppose a family of finite field inclusions has smooth projective normal-closure models $\mathcal Y\to T$, with the required finite group actions and quotient field identifications on every fibre. Then

$$
\boxed{\kappa\bigl(\mathbf C(Y_t)\bigr)\text{ is constant on connected }T.}
\tag{14}
$$

This follows from deformation invariance of every plurigenus in smooth projective families, [Siu, *Extension of twisted pluricanonical sections with plurisubharmonic weight and invariance of semipositively twisted plurigenera for manifolds not necessarily of general type*, Corollary 0.3](https://people.math.harvard.edu/~siu/siu_reprints/siu_grauert_volume_paper.pdf). The Kodaira dimension is determined by their asymptotic growth.

If it is at most two at one fibre, the favorable normal-closure condition from [non-general-type-normal-closure.md](non-general-type-normal-closure.md) persists throughout this family. Conversely, a general-type closure cannot be turned into a non-general-type closure by varying within this same smooth family. Deforming the source volume form or the product of its conjugates does not change this conclusion.

The hypothesis is a family of actual smooth models of the fibrewise normal closures. Normalizing a total-space cover and then taking its special fibre does not automatically produce the normal closure of the specialized field inclusion; it can acquire multiple components or extra vertical geometry. Nor does a smooth family of the sources $X_t$ guarantee a smooth simultaneous model of the closures.

Over a dense open parameter set, a normal-closure model of the generic field inclusion can be spread out, resolved, and made smooth after a suitable finite base change and shrinking. This yields a stratum to which (14) applies. It does not imply that a chosen special fibre belongs to that stratum.

## Equivariant first-order obstruction

There is an additional obstruction when one tries to extend a favorable Galois presentation from a special source to every nearby source. Suppose its deck group $G$ acts regularly on the smooth $X_0$. A first-order deformation carrying that same $G$-action has Kodaira–Spencer class in

$$
\boxed{H^1(X_0,T_{X_0})^G\subseteq H^1(X_0,T_{X_0}).}
\tag{15}
$$

Indeed, the Kodaira–Spencer extension must be compatible with every group element. Conversely, for first-order deformations, averaging the deformation cocycle over the finite group realizes an invariant class by an equivariant cocycle. Thus the image of the first-order forgetful map is exactly the invariant subspace.

If $G$ acts nontrivially on $H^1(X_0,T_{X_0})$, some ambient deformation directions therefore cannot preserve the specified Galois action. The Bogomolov–Tian–Todorov unobstructedness of $X_0$ does not change this linear restriction. If the group acts only birationally, even extending a regular equivariant model is additional work; (15) is asserted here for a regular action.

This separates the two directions relevant to a specialization theorem. A favorable Galois map on a geometric generic fibre may have specialized realizations, while a favorable map on a special fibre need not spread to all generic source deformations. Nor does the obstruction to preserving this one action rule out an entirely different favorable field inclusion on the nearby source.

## Generic map stratum and specialization limit

For an algebraic family of rational maps to fixed $S$, one can resolve the graph over the generic parameter and spread the resolution over a dense open set. After a finite base change separating geometric components and further shrinking, the exceptional prime divisors become flat families with geometrically integral fibres, and new fibrewise divisorial components are excluded. The proof of (2) applies on that open set. This is an effective way to identify a part of the map parameter space on which extraction dimension cannot change.

The same argument does not pass through every boundary point of that parameter space. The following data can fail there:

* A base centre may fail to extend with the required incidence or scheme structure.
* The powers of a relative base ideal, and hence its blowup or normalized graph, may fail to commute with specialization even if the base subscheme itself is flat.
* New exceptional prime divisors can appear in the special graph resolution.
* The fibrewise normal-closure field and its smooth projective model can change.

For a map to $\mathbf P^3$ defined by a subsystem of $|L|$, a resolution has moving divisor $P=a^*L-F$. Its degree is $P^3$, not automatically $L^3$. Deforming the sections while dropping the base conditions can change $F$ and its intersection contribution. Extending the line bundle and some sections therefore does not by itself preserve the degree of the rational map. The morphism-extension criterion (10) avoids this issue by extending the map on a prescribed resolution.

The primary specialization results and their distinction between a rational target and a ruled target are recorded separately in [map-specialization.md](map-specialization.md). A bound for the degree of some specialized rational map does not, by itself, identify its field inclusion with the original one or preserve its extraction divisor or normal closure.

There is nevertheless a stronger specialization conclusion for Galois presentations. The linked note proves that in a smooth projective strict Calabi–Yau threefold family over a curve with finite fundamental group, a degree-$e$ Galois rational map to $\mathbf P^3$ on the geometric generic fibre produces a degree-$e$ Galois rational map to $\mathbf P^3$ on every closed fibre. It combines faithful specialization of the finite birational group, specialization of its quotient to a ruled component, and the finite-fundamental-group ruled-target lemma. The resulting field inclusion can differ from a naive specialization of the original equations, but its normal closure is the source field itself and its intrinsic extraction dimension is zero. This mechanism does not require a smooth simultaneous model of the original graph or normal closure.

## Consequence for the open route

There are now three precise ways to propagate actual favorable map data:

1. Extend a resolution with fixed exceptional geometry and satisfy (10); the degree and extraction Iitaka dimension then persist locally.
2. Extend the actual smooth normal-closure model; its Kodaira dimension then persists by (14).
3. Start with a Galois rational presentation on the geometric generic fibre of a finite-fundamental-group strict Calabi–Yau threefold family; the specialized finite group produces favorable presentations on all closed fibres, by the companion theorem.

None of these mechanisms manufactures a favorable map inside a component where the controlled extraction dimension is already three and the closure is already of general type. A deformation-based improvement must pass to another component of the map space, or cross a boundary where one of the controlled models degenerates. The missing global step is to show that every relevant source deformation class reaches such a favorable component or boundary with a uniform degree bound and adequate control of the resulting cover. The old movable-volume saturation already transfers any Hodge bound once that production problem has been solved at one fibre; it is not reproved here.
