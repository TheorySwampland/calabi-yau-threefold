# Equivariant crepant endpoint and intersection cohomology

Date: 2026-10-28. Status: new conditional model-production criterion, an explicit local obstruction compatible with invariant volume, a global cyclic-order-four quotient construction that avoids that obstruction, and a bounded-target Hodge deduction. The arguments are complete below and remain pending separate mathematical review. No universal production of the required singular endpoint, fixed-locus configuration, or invariant chamber is asserted.

## Setting and output

Let $W$ be a normal projective terminal Gorenstein threefold with $K_W\simeq\mathcal O_W$, and let a finite group $G$ act regularly and faithfully on $W$. Suppose there is a projective small resolution

$$
r_0:X_0\longrightarrow W
$$

with $X_0$ smooth and in the smooth Calabi–Yau flop class under investigation. Fix a nowhere-zero reflexive volume form $\Omega_W$ and, in the quotient conclusions, assume that $G$ fixes it. Write $T=W/G$.

There are three separate sufficient conclusions.

* An invariant relative ample chamber produces a $G$-equivariant projective smooth small resolution $r:V\to W$. The smooth quotient theorem then produces a projective smooth crepant resolution of the actual quotient $T$.
* For a cyclic group of order four, a specified involution fixing exactly all nodes and acting by $-1$ on their ambient tangent spaces gives a different construction: blow up every node, divide first by this involution, and resolve the remaining smooth involution quotient. It produces a projective smooth crepant model of $T$ even when the order-four action exchanges rulings and has no equivariant small resolution.
* If the actual targets $T$ belong to a bounded projective family and $|G|\le M$, the Hodge numbers of $X_0$ are bounded without an equivariant resolution of $W$.

For a nodal $W$, the first condition becomes an exact test on invariant global Weil classes and their local coordinates. The second condition concerns the actual quasi-étale target of $W$; boundedness of an unrelated rational model, or of the birational class of a target, is not its hypothesis.

## A divisorial-algebra criterion

For an integral Weil divisor $D$ on $W$, put

$$
\mathscr R_W(D)=\bigoplus_{m\ge0}\mathcal O_W(mD),
\tag{1}
$$

where the terms are divisorial reflexive sheaves with their natural multiplication inside $\mathbf C(W)$.

**Proposition.** The following statements are equivalent.

1. $W$ admits a $G$-equivariant projective smooth small resolution.
2. There are a projective smooth small resolution $r:V\to W$ and an integral $G$-invariant Weil divisor $D$ on $W$ whose strict transform $D_V$ is $r$-ample.

When (2) holds, there is a canonical identification

$$
V\simeq\operatorname{Proj}_W\mathscr R_W(D),
\tag{2}
$$

and the action on the right gives the required lift.

**Proof.** Smallness identifies prime divisors of $V$ and $W$. Testing rational sections at these primes gives, for every $m\ge0$,

$$
r_*\mathcal O_V(mD_V)=\mathcal O_W(mD).
\tag{3}
$$

Relative ampleness gives finite generation of this section algebra and the reconstruction (2), after a Veronese if necessary. Since $gD=D$ as a Weil divisor for every $g\in G$, pullback of rational functions acts on (1), compatibly with multiplication and the action on the base. Relative Proj therefore gives a regular $G$-action on $V$. The group law is automatic from this construction. It also follows from uniqueness: two lifts agreeing above the common dense open subset agree everywhere.

Conversely, on an equivariant projective small resolution choose an $r$-ample Cartier divisor $A$. The Cartier divisor

$$
A_G=\sum_{g\in G}g^*A
$$

is invariant and remains $r$-ample. Its pushforward $D=r_*A_G$ is an invariant Weil divisor, and its strict transform is $A_G$. This proves (2). Every smooth small resolution here is crepant because both canonical divisors agree away from a set of codimension at least two. $\square$

An invariant divisor **class** is enough. If $[D]\in\operatorname{Cl}(W)_{\mathbf Q}^{G}$ has an ample strict transform, the orbit average of a representative has the same rational divisor class and is invariant as a divisor. Clear denominators before applying (1). Thus no unproved linearization of a chosen line bundle is needed.

## Chamber interpretation

The strict-transform identification across small models lets $G$ permute their relative ample chambers. Here a chamber means the set of Weil divisor classes whose transforms are relatively ample on one specified projective small model; Cartier pullbacks from $W$ do not affect this condition.

**Corollary.** There is a $G$-equivariant projective smooth small resolution exactly when the collection of chambers belonging to smooth small resolutions contains a $G$-stable chamber.

Indeed, inside a stable chamber take a rational ample class and average its $G$-orbit. All summands lie in that same convex open ample cone, so the result remains relatively ample and the proposition applies. Conversely a lifted action preserves the relative ample cone of its model.

This argument does not average classes from different chambers and then assume ampleness. Such an average can lie on a wall, where relative Proj contracts curves and retains singularities. In particular, smallness of $r_0$ and purity for a separate finite cover do not imply that the given action lifts to $X_0$, or to any smooth small model.

## Exact nodal test

Assume in this section that the singular set $P=\operatorname{Sing}(W)$ consists of ordinary double points. At every $p\in P$, choose a generator of the completed local class group and write

$$
\lambda_p:\operatorname{Cl}(W)_{\mathbf Q}
\longrightarrow\operatorname{Cl}(\widehat{\mathcal O}_{W,p})_{\mathbf Q}
\simeq\mathbf Q.
\tag{4}
$$

Changing the generator changes the sign. The two signs specify the two local small resolutions. The local class calculation and its relation to projective small resolutions are recalled in [Hulek–Verrill, §3.2.4, pp. 118–119](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/487025F9AFED8206531035F581894B47/S0027763000025617a.pdf/on-modularity-of-rigid-and-nonrigid-calabi-yau-varieties-associated-to-the-root-lattice-a4.pdf).

**Theorem.** For nodal $W$, the following are equivalent.

1. There is a $G$-equivariant projective smooth small resolution of $W$.
2. There is a class $d\in\operatorname{Cl}(W)_{\mathbf Q}^{G}$ with

    $$
    \lambda_p(d)\ne0\qquad\text{for every }p\in P.
    \tag{5}
    $$

3. For every $p\in P$, the restriction of $\lambda_p$ to $\operatorname{Cl}(W)_{\mathbf Q}^{G}$ is not the zero map.

**Proof of sufficiency.** Choose an integral invariant representative $D$ of a positive multiple of $d$. This is possible by orbit averaging and clearing denominators. Form (1). Away from $P$, $D$ is Cartier and relative Proj is the identity.

At a node the completed equation is

$$
xy-zt=0.
\tag{6}
$$

The two opposite generators of its class group give the two small resolutions. For one sign the divisorial algebra is the Rees algebra of $(x,z)$; replacing the nonzero local class by a positive multiple replaces this algebra by a Veronese. The opposite sign gives the other ruling. The blowup of $(x,z)$ is smooth and small: in the chart $z=xu$ its strict-transform equation is $y=ut$, while in the chart $x=zv$ it is $t=vy$. Its exceptional fibre is one $\mathbf P^1$. These two affine charts also verify finite generation directly. Local principal changes of a divisor produce isomorphic graded algebras after rescaling each graded piece.

Consequently, (5) implies that $\mathscr R_W(D)$ is locally finitely generated and that its Proj is smooth and small over every node. These statements descend from completion by faithful flatness; there are only finitely many nodes, and the algebra is already locally generated in degree one on the smooth locus. The resulting relative Proj is a projective smooth small resolution of $W$, with a regular $G$-action induced by its invariant algebra.

For necessity, an equivariant resolution supplies an invariant relatively ample divisor by the previous proposition. Its degree on every exceptional $\mathbf P^1$ is positive. A zero local class would give degree zero there, so every coordinate in (5) is nonzero.

Finally, (2) implies (3). For the reverse implication, choose one invariant rational class witnessing nonvanishing for each node and take their finite-dimensional rational span. The finitely many kernels of the coordinate functions are proper linear subspaces of that span. A finite union of proper linear subspaces cannot cover a vector space over $\mathbf Q$. Any point outside their union gives (5). $\square$

This is a global projectivity test, not only a consistency test for local ruling choices. If a stabilizer $G_p$ interchanges the two rulings, it acts as $-1$ on the local class group, so (5) is impossible. Even if every stabilizer preserves both rulings, one must still check the image of the **global invariant** class group in (4); global divisor relations have not disappeared.

The same construction gives an explicit invariant partial small model when some coordinates vanish: it resolves precisely the nodes with nonzero local coordinate and leaves the other nodes. It is crepant and projective, but it is not a smooth endpoint unless every coordinate is nonzero.

## An invariant-volume node obstruction

Ruling exchange is possible even for a volume-preserving action that is free away from the node. On the affine node (6), define

$$
g(x,y,z,t)=(ix,iy,it,iz).
\tag{7}
$$

Then $g^2=-\mathrm{id}$ and $g$ has order four. Put $F=xy-zt$. One has

$$
F\circ g=-F,
\qquad
\det(g)=-1.
\tag{8}
$$

The residue volume form therefore satisfies

$$
g^*\operatorname{Res}\frac{dx\wedge dy\wedge dz\wedge dt}{F}
=\operatorname{Res}\frac{dx\wedge dy\wedge dz\wedge dt}{F}.
\tag{9}
$$

The eigenvalues of $g$ are $i,i,i,-i$, and neither $g$, $g^2$, nor $g^3$ has a nonzero fixed vector. Thus the cyclic quotient is étale away from the origin. Nevertheless, the exchange $z\leftrightarrow t$ interchanges the two rulings of the quadric, while scalar multiplication preserves them. Hence $g$ acts by $-1$ on the local class group. An invariant relative ample class cannot exist, so this action has no equivariant projective small resolution over the node. Since the node is terminal, every crepant resolution over it would be small.

The quotient germ is Gorenstein canonical. Indeed, the action is quasi-étale and the invariant residue form trivializes its canonical sheaf on the smooth locus; the finite quotient is Cohen–Macaulay, so the dualizing sheaf is trivial. The quotient is klt by the finite-cover discrepancy formula, and Gorenstein klt singularities are canonical.

This is a local obstruction to the proposed universal lifting implication in the same invariant-volume setting. It is not a construction of a global projective Calabi–Yau counterfamily, nor a claim excluding all crepant resolutions of the quotient itself.

## Producing a smooth model of the actual quotient

Suppose the invariant-chamber criterion, or its nodal version, produces $r:V\to W$. The pulled-back volume form on $V$ is nowhere zero and $G$-invariant. Thus the canonical bundle of $V$ is trivial as a $G$-sheaf. The quotient diagram gives

$$
V/G\longrightarrow W/G=T.
\tag{10}
$$

This is projective, birational, and small: the image under a finite quotient of the exceptional locus of $r$ has dimension at most one. The invariant volume form identifies the canonical divisors, so (10) is crepant.

The smooth threefold quotient theorem of [Bridgeland–King–Reid, Theorem 1.2](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf) now applies to $V$. Its distinguished $G$-Hilbert scheme gives a projective smooth crepant resolution

$$
Z=G\text{-}\operatorname{Hilb}(V)\longrightarrow V/G.
\tag{11}
$$

The composite $Z\to T$ is therefore an actual projective smooth crepant resolution of the original quotient field model. If $X_0$ is strict Calabi–Yau, then so are $V$ and $Z$: birational invariance gives the two structure-sheaf vanishings on $V$, the Reynolds splitting gives their vanishing on $V/G$, and rationality of quotient singularities carries them to $Z$.

The smoothness hypothesis in the cited theorem is supplied by the invariant-chamber construction. Applying that theorem directly to singular $W$, or to an unverified orbit sum of noncommutative resolutions, would not give (11).

## A Hodge bound that avoids the lift

Here bounded means that the varieties in question occur as fibres of finitely many projective morphisms of finite type over $\mathbf C$.

**Theorem.** Fix a bounded projective collection $\mathcal T$ of normal varieties of dimension $n$, and an integer $M\ge1$. For every finite surjective quasi-étale morphism

$$
q:W\longrightarrow T,
\qquad T\in\mathcal T,
\qquad \deg q\le M,
\tag{12}
$$

with $W$ normal, the dimensions $\dim IH^k(W,\mathbf Q)$ are uniformly bounded in terms of $\mathcal T$ and $M$.

If $n=3$ and $W$ has a projective smooth small resolution $r_0:X_0\to W$, all Betti numbers and hence all Hodge numbers of $X_0$ are uniformly bounded by the same data. No action of the deck group on $X_0$ is required.

**Proof.** Set $U=T_{\mathrm{reg}}$. Purity of the branch locus makes $q^{-1}(U)\to U$ finite étale; the normality and regular-target hypotheses needed here are exactly those in [Zariski–Nagata purity, Stacks Project, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB). Its direct-image local system

$$
\mathbb L=(q|_{q^{-1}(U)})_*\mathbf Q
\tag{13}
$$

has rank $d=\deg q$ and monodromy in the permutation group $S_d$.

For a finite morphism, direct image preserves the support and cosupport inequalities defining the intersection complex. It also has no higher direct images on sheaves. It follows that, with the perverse normalization of intersection complexes,

$$
q_*\operatorname{IC}_W
\simeq j_{!*}\mathbb L[n]
=\operatorname{IC}_T(\mathbb L),
\qquad j:U\hookrightarrow T.
\tag{14}
$$

Equivalently, a finite map is homologically small for intersection complexes. The relevant local-system version of the small-map theorem is [Goresky–MacPherson, *Intersection homology II*, §6.2, p. 121](https://www.math.ias.edu/~goresky/math2710/IH2.pdf). Taking hypercohomology gives

$$
IH^k(W,\mathbf Q)\simeq IH^k(T,\mathbb L).
\tag{15}
$$

The bounded family admits a finite partition for which the topological pairs $(T,T_{\mathrm{reg}})$ have only finitely many types. To see this while retaining the open subset, first flatten the projective family by a finite stratification of its base. Its relative smooth locus then restricts exactly to the regular locus of each fibre. Apply simultaneous topological triviality to the family and the closed complement of that locus. A primary form of the required simultaneous trivialization is [Parusiński–Paunescu, Theorem 9.3](https://math.univ-cotedazur.fr/~parus/publis/WhitneyFibrationArx3e.pdf), which trivializes any finite family of closed algebraic subsets in a projective family after stratifying the parameter space. Intersect with a compatible finite stratification if desired; intersection complexes are invariant under the resulting stratified homeomorphisms.

Choose representatives $(T_a,U_a)$ for these finitely many types. Each smooth quasi-projective $U_a$ has finite CW homotopy type, so $\pi_1(U_a)$ is finitely generated. For every $d\le M$ there are only finitely many homomorphisms

$$
\pi_1(U_a)\longrightarrow S_d.
\tag{16}
$$

Thus there are only finitely many possible permutation local systems (13) on each representative. Their intersection-cohomology groups on the compact space $T_a$ are finite-dimensional. The maximum of these finitely many dimensions is the bound in (15).

Finally, a small resolution of a threefold has one-dimensional fibres only over finitely many points, so it is small in the intersection-cohomology sense. The small-resolution theorem gives

$$
H^k(X_0,\mathbf Q)\simeq IH^k(W,\mathbf Q).
\tag{17}
$$

Alternatively, $q\circ r_0$ is itself a small generically finite map from a smooth source, and the local-system version of the same theorem gives $H^k(X_0,\mathbf Q)\simeq IH^k(T,\mathbb L)$ directly. The bound follows, and $h^{p,q}(X_0)\le b_{p+q}(X_0)$ finishes the Hodge assertion. $\square$

In the invariant-volume quotient setting above, (12) is automatic apart from its bounded-target and degree conditions. At the generic point of a fixed divisor, a finite-order automorphism fixes tangent directions and acts on the normal direction by its determinant. Invariance of $\Omega_W$ forces that eigenvalue to be one; finite-order linearization then forces the stabilizer to be trivial. Hence $W\to W/G$ has no divisorial ramification and is quasi-étale.

## A global cyclic quotient construction

The local failure of a lifted small resolution does not prevent the quotient from having a smooth projective crepant model. The following theorem produces one under a fixed-locus condition on an actual global endpoint.

**Theorem.** Let $W$ be a normal projective threefold with only ordinary double points and $K_W\simeq\mathcal O_W$. Let $G=\langle g\rangle\simeq\mathbf Z/4$ act faithfully and regularly, preserving a nowhere-zero reflexive volume form $\Omega_W$. Put

$$
J=\langle g^2\rangle\simeq\mathbf Z/2,
\qquad P=\operatorname{Sing}(W),
\qquad T=W/G.
\tag{18}
$$

Assume all of the following.

* The fixed locus of the nonidentity element of $J$ is exactly $P$. In particular, it fixes every node and acts freely on $W_{\mathrm{reg}}$.
* At every $p\in P$, this involution acts by $-\mathrm{id}$ on the four-dimensional Zariski tangent space of the node.

Then $T$ has an actual projective smooth crepant resolution. Its construction does not require a $G$-equivariant small resolution of $W$. If a smooth projective resolution of $W$ has $H^1(\mathcal O)=H^2(\mathcal O)=0$, the resulting smooth crepant model of $T$ is strict Calabi–Yau.

**Construction.** Blow up all nodes simultaneously and form the quotient in two stages:

$$
\widetilde W=\operatorname{Bl}_{P}W,
\qquad
U=\widetilde W/J,
\qquad
Q=U/(G/J).
\tag{19}
$$

Then $U$ is smooth projective with a nowhere-zero $(G/J)$-invariant volume form. Thus

$$
Z=(G/J)\text{-}\operatorname{Hilb}(U)
\longrightarrow Q\longrightarrow T
\tag{20}
$$

is the required projective smooth crepant resolution.

**Proof of smoothness and projectivity.** The finite node set is $G$-stable. Its blowup $b:\widetilde W\to W$ therefore carries the lifted regular $G$-action. Blowing up an ordinary threefold node is smooth, with exceptional quadric

$$
E_p\simeq\mathbf P^1\times\mathbf P^1,
\qquad
N_{E_p/\widetilde W}\simeq\mathcal O_{E_p}(-1,-1).
\tag{21}
$$

The exceptional divisors are disjoint. Since the action of $J$ on the tangent space at $p$ is scalar $-1$, its action on the projectivized tangent cone $E_p$ is the identity, and its action on the normal line to $E_p$ is $-1$. Thus its fixed locus on $\widetilde W$ is exactly $E=\sum_{p\in P}E_p$; outside $E$ this follows from freeness on $W_{\mathrm{reg}}$.

At a point of $E$, finite-order holomorphic linearization on the smooth $\widetilde W$ gives local coordinates $(u,v,t)$ in which

$$
E=(t=0),
\qquad
g^2(u,v,t)=(u,v,-t).
\tag{22}
$$

The quotient is smooth with coordinates $(u,v,s)$, where $s=t^2$. Away from $E$ the quotient map is étale. Consequently $U$ is smooth everywhere. If $E'_p$ denotes the image of $E_p$, then

$$
E'_p\simeq E_p,
\qquad
\pi^*E'_p=2E_p,
\qquad
R_\pi=E,
\tag{23}
$$

for $\pi:\widetilde W\to U$.

The blowup is projective. Every finite group quotient of a projective variety is projective: an orbit tensor product of an ample line bundle has a natural group linearization, and a sufficiently divisible power descends to an ample line bundle on the quotient. This applies to $U$, $Q$, and $T$. The induced morphism $Q\to T$ is projective and birational, since the two function fields are both $\mathbf C(W)^G$. In particular, this is a morphism between the actual quotient models, with no substitution of an unrelated birational target.

**Proof for the volume form.** Choose the canonical divisor on $W$ defined by $\Omega_W$, so it is zero. The blowup discrepancy of a threefold ordinary double point is one. For example, in a smooth four-dimensional ambient space the blowup contributes $3E$, while the defining node equation has multiplicity two; adjunction leaves $(3-2)E$. Hence

$$
\operatorname{div}_{\widetilde W}(b^*\Omega_W)=E,
\qquad K_{\widetilde W}=E.
\tag{24}
$$

The rational form $b^*\Omega_W$ is $J$-invariant and therefore descends to a rational form $\Omega_U$ on $U$. Its extension across $E'_p$ can be checked directly in (22). There the pulled-back form has the shape

$$
b^*\Omega_W=t\,a(u,v,t)\,du\wedge dv\wedge dt,
\tag{25}
$$

where $a$ is a holomorphic unit. Invariance makes $a(u,v,t)$ even in $t$, so $a(u,v,t)=a_0(u,v,t^2)$ for a holomorphic unit $a_0$. Consequently

$$
\Omega_U=\tfrac12a_0(u,v,s)\,du\wedge dv\wedge ds
\tag{26}
$$

is regular and nowhere zero there. It is regular and nowhere zero away from the branch divisor because $\pi$ is étale there. Thus $K_U\simeq\mathcal O_U$, with an actual nowhere-zero form rather than only a torsion canonical class. Equivalently, the exact ramification formula

$$
K_{\widetilde W}=\pi^*K_U+R_\pi
$$

cancels the divisor $E$ in (24) against $R_\pi=E$ in (23).

The residual involution $G/J$ acts regularly on $U$ because $J$ is normal. Pullback of rational forms by $\pi$ is injective. Since $b^*\Omega_W$ is fixed by all of $G$, the descended form $\Omega_U$ is fixed by $G/J$.

**Proof of crepancy over $T$.** The canonical bundle of smooth $U$ is trivial as a $G/J$-sheaf. [Bridgeland–King–Reid, Theorem 1.2 and the projective Hilbert–Chow morphism on pp. 536–537](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=2), gives the first morphism in (20) as a projective smooth crepant resolution of $Q$.

The original action on $W_{\mathrm{reg}}$ is free: a point fixed by $g$ or $g^3$ would also be fixed by $g^2$. Thus $T$ is smooth outside the finite image of $P$, and the form $\Omega_W$ descends there to a nowhere-zero form $\Omega_T$. It defines the zero canonical Weil divisor on $T$, hence $K_T$ is Cartier and trivial. The form $\Omega_U$ similarly descends to the reflexive canonical form $\Omega_Q$ on $Q$; a nonidentity volume-preserving involution on a smooth threefold has no fixed divisor, so this canonical Weil divisor is also zero.

The birational map $Q\to T$ identifies these rational forms: both pull back to $b^*\Omega_W$ on $\widetilde W$. Therefore, for these choices of canonical divisors,

$$
K_Q=0=(Q\to T)^*K_T.
\tag{27}
$$

It follows that both arrows in (20), and their composite, are crepant. In particular the constructed smooth resolution also proves that $T$ is canonical. The composite is projective by projectivity of its factors, and $Z$ is projective because $Q$ is.

Finally, ordinary nodes are rational singularities. Thus $H^i(\widetilde W,\mathcal O_{\widetilde W})$ agrees with that of any smooth projective resolution of $W$ for $i=1,2$. The two finite quotients give invariant direct summands in coherent cohomology, and quotient singularities of $Q$ are rational. Hence the assumed vanishings pass first to $U$, then to $Q$, and then to $Z$. Together with $K_Z\simeq\mathcal O_Z$, this gives the strict Calabi–Yau conclusion. $\square$

If a node is fixed by $g$ and the local action is (7), the chamber obstruction proved earlier still applies to $W$. The theorem nevertheless constructs a smooth crepant model of $T$. Its initial blowup is deliberately not crepant over $W$: the ramification in the intermediate quotient is exactly what makes the resulting model crepant over the quotient. No existence assertion for a global $W$ with a specified local action is needed for this conditional theorem.

The assumption that $J$ acts freely on $W_{\mathrm{reg}}$ is part of the theorem. If $J$ fixes curves there, blowing up the nodes alone leaves further quotient singularities, and (23) no longer describes the whole required construction. Such a case would need additional operations and a separate canonical-divisor calculation.

## Integral volume on the cyclic quotient field

The global theorem closes the smooth-target-model requirement for an actual polarization descent in this cyclic configuration. In addition to its hypotheses, suppose that $H$ is a nef and big Cartier divisor on $W$ and that an actual subspace

$$
A\subseteq H^0(W,\mathcal O_W(H))
$$

has no fixed prime divisor and has ratio field

$$
R=\mathbf C(a/a_0:a\in A)=\mathbf C(T)=\mathbf C(W)^G.
\tag{28}
$$

These conditions concern the actual section space and finite quotient $q:W\to T$ of degree four. In particular, a subspace whose ratios generate only a proper subfield of $R$ does not satisfy (28).

The prime-divisor descent and local norm calculation in [the integral-volume transfer](aligned-source-contraction.md#the-finite-map-supplies-the-weil-divisor) use normality, finiteness, Cartier $H$, and absence of a fixed prime; smoothness of the source is not needed for that calculation. They give an effective integral Weil divisor $B$ on $T$ satisfying

$$
q^*B=\operatorname{div}(a_0),
\qquad 4B\text{ Cartier},
\qquad B\text{ nef and big},
\qquad B^3=H^3/4.
\tag{29}
$$

For the actual smooth crepant morphism $\rho:Z\to T$ constructed in (20), put

$$
D=\lfloor\rho^*B\rfloor,
\qquad M=D-\operatorname{Fix}|D|.
\tag{30}
$$

The [rounding identity](aligned-source-contraction.md#rounding-an-integral-weil-polarization) identifies $H^0(Z,D)$ with $H^0(T,\mathcal O_T(B))$. The descended $A$-subspace therefore has ratios generating $\mathbf C(Z)=R$ and makes $|D|$, and hence $|M|$, birational. Moreover $M\le D\le\rho^*B$. Thus

$$
\boxed{0<\operatorname{vol}_Z(M)\le H^3/4.}
\tag{31}
$$

The divisor $M$ is integral, big, and movable on the new smooth field. If $r_0^*H$ is the actual minimum integral movable selector of the original smooth strict small resolution $X_0$, the inherited integral spectrum gives

$$
\mu_{\mathrm{mov}}(Z)
\le\left\lfloor\frac{\mu_{\mathrm{mov}}(X_0)}4\right\rfloor
<\mu_{\mathrm{mov}}(X_0).
\tag{32}
$$

This is a strict selector decrease to a different field, under the displayed global action and section-space hypotheses. It is not by itself a Hodge bound for $X_0$, a construction of another useful quotient of $Z$, or a proof that this cyclic configuration exists in every remaining source class.

## Remaining production requirement

The invariant-chamber criterion produces both a smooth regular deck model and a smooth crepant model of its actual quotient when its geometric hypothesis holds. For nodal endpoints the invariant global class map (4) is a finite linear test after restricting to the span of finitely many divisor classes; the construction resolves precisely the nodes detected by the chosen class. The order-four node shows that neither invariant volume nor quasi-étaleness supplies this hypothesis automatically.

The cyclic construction (18)–(27) gives an actual smooth quotient model without that chamber, under its stated fixed-locus hypotheses. With the actual descended section space, it gives the new-field integral-volume reduction (31). It neither assumes nor proves an equivariant smooth crepant model over $W$.

The intersection-cohomology theorem removes this equivariant-resolution requirement entirely when the actual targets are bounded. It does not show that the relevant canonical $K$-trivial targets form such a family, and it does not convert a birational target bound or a bounded unrelated rational target into that assumption. Producing an actual endpoint satisfying one of these sufficient hypotheses remains the necessary next step for the unrestricted Hodge problem.
