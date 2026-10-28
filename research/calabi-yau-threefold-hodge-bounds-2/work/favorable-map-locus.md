# The local locus of a favorable Galois presentation

Date: 2026-10-28. Status: a local production theorem and a codimension obstruction, with derivation below, pending separate mathematical review. This continues beyond the first-order invariant-space observation in [extraction-deformation.md](extraction-deformation.md#equivariant-first-order-obstruction). It produces actual nearby quotient maps without assuming a prescribed simultaneous graph resolution. It does not show that every Calabi–Yau deformation component meets the resulting locus.

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Put $n=h^{2,1}(X)$.

## Local production theorem

Suppose a finite group $G$ acts faithfully and regularly on $X$, and a smooth projective model of $X/G$ is rationally connected. Let $U$ be the sufficiently small Kuranishi germ of $X$, and let $U^G$ be the fixed germ of the induced action on $U$.

Then:

1. The germ $U^G$ is smooth, with

    $$
    \boxed{\dim U^G=\dim H^1(X,T_X)^G.}
    \tag{1}
    $$

2. Every sufficiently nearby fibre $X_t$ over $U^G$ has a faithful regular $G$-action and a degree-$|G|$ Galois rational map to a smooth rationally connected threefold.
3. The normal closure of that field inclusion is $\mathbf C(X_t)$ itself, so it has Kodaira dimension zero and

    $$
    \boxed{\kappa_{\rm exc}\bigl(X_t/\mathbf C(X_t)^G\bigr)=0.}
    \tag{2}
    $$

4. If $G$ acts trivially on $H^1(X,T_X)$, then $U^G=U$: the favorable presentation extends to every sufficiently small source deformation.

The quotient target is allowed to vary. Rationality of the quotient is not asserted to persist; rational connectedness is sufficient for the unit's normal-closure and extraction criteria. No vanishing $H^1(W,h^*T_S)=0$ for a fixed target map is assumed here.

### The smooth fixed germ

Bogomolov–Tian–Todorov gives smoothness of $U$. Contraction with a volume form identifies $H^0(T_X)$ with $H^{2,0}(X)=0$, so the Kuranishi family is locally universal. Each element of $G$ acts on this family over its induced action on $U$, and the group law follows from universality. A finite holomorphic group action on a smooth germ is analytically linearizable by averaging coordinates. Thus its fixed germ is smooth with tangent space $H^1(T_X)^G$, proving (1).

Over $U^G$ the group acts fibrewise. Faithfulness persists after shrinking: for each nonidentity element, choose a point it moves on the central fibre and extend that point locally; the same inequality holds nearby. There are only finitely many group elements.

Every line bundle on $X$ extends over the Kuranishi germ because $H^2(\mathcal O_X)=0$, and an ample extension stays ample after shrinking. Tensoring its $G$-translates supplies a relatively ample bundle with a group linearization. The quotient family is therefore projective. These are standard polarized Calabi–Yau deformation facts; see [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Theorem 1.1, Proposition 1.2 and Lemma 2.6](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf).

### A simultaneous quotient resolution

The quotient family has a smooth simultaneous resolution near the central fibre. Here the reason comes from the finite action, rather than from an assumption about the graph of an arbitrary rational map.

At a point with stabilizer $H\subseteq G$, choose local coordinates on the smooth total family adapted to its projection to $U^G$. Averaging the three fibre coordinates against the tangent representation of $H$, while retaining the base coordinates, gives equivariant holomorphic coordinates over the base. The inverse-function theorem applies because the averaged derivative is the identity in the chosen representation coordinates. Thus the quotient family is locally analytically a product

$$
(\mathbf C^3/H)\times U^G\longrightarrow U^G.
\tag{3}
$$

Apply functorial resolution of singularities to the quotient. Resolution commutes with the smooth product maps in (3), so the resulting resolved family is smooth over a sufficiently small $U^G$. It is projective, since the quotient was projective and the resolution is a sequence of blowups. The analytic form and smooth-morphism functoriality used here are in [Bierstone–Milman, *Functoriality in resolution of singularities*, Theorem 1.1 and the preceding paragraph](https://archive.mpim-bonn.mpg.de/id/eprint/2624/1/preprint_2007_30.pdf).

Its central fibre is a smooth resolution of $X/G$, hence rationally connected. Rational connectedness persists in a smooth projective deformation: a very free rational curve on the central resolution has unobstructed deformations, and the ampleness of its pulled-back tangent bundle remains open. After shrinking, every quotient resolution is rationally connected. This proves assertion 2. The degree is exactly $|G|$ by faithfulness.

Assertion 3 follows from the [normal-closure theorem and its intrinsic-support comparison](non-general-type-normal-closure.md): a Galois extension is its own normal closure, and the source remains Calabi–Yau. For assertion 4, a finite action on the smooth germ with trivial derivative is trivial after the same linearization, so its fixed germ is all of $U$.

## Exact codimension and the volume-form character

Choose a nowhere-zero three-form $\Omega$. Write

$$
g^*\Omega=\chi(g)\Omega
\qquad(g\in G)
$$

for its one-dimensional character. Contraction with $\Omega$ is an isomorphism $H^1(T_X)\simeq H^{2,1}(X)$, but it is twisted by $\chi$. More precisely, an invariant tangent vector corresponds to a vector in

$$
H^{2,1}(X)_\chi
=\{v:g^*v=\chi(g)v\text{ for every }g\in G\}.
$$

Therefore the favorable fixed-action germ has exact codimension

$$
\boxed{\operatorname{codim}_U U^G
=n-\dim H^{2,1}(X)_\chi.}
\tag{4}
$$

Using the invariant eigenspace $H^{2,1}(X)^G$ instead would generally give the wrong answer when the quotient is rationally connected.

Indeed, $\chi$ must be nontrivial under that quotient hypothesis. If the whole group preserved $\Omega$, every stabilizer representation would lie in $\operatorname{SL}(3,\mathbf C)$. The quotient would have Gorenstein canonical singularities with a nonzero three-form extending to its smooth resolution. A rationally connected resolution has no such form.

### A numerical codimension obstruction

Let $g\in G$, and suppose $\chi(g)$ has order $m$. Let $\varphi(m)$ be Euler's totient. If $\varphi(m)>2$, then

$$
\boxed{\operatorname{codim}_U U^G
\ge
\left\lceil(n+1)\left(1-\frac2{\varphi(m)}\right)\right\rceil.}
\tag{5}
$$

To prove this, put $d=\dim H^{2,1}(X)_{\chi(g)}$ for the eigenspace of this one element. Its eigenvalue $\chi(g)$ occurs in $H^3(X,\mathbf C)$ at least $d+1$ times, counting $H^{3,0}$. Because the action on $H^3(X,\mathbf Q)$ is rational, every Galois-conjugate primitive $m$th root has the same multiplicity. Hence

$$
2(n+1)=b_3(X)\ge\varphi(m)(d+1).
$$

Since $\dim H^1(T_X)^G\le d$, inequality (5) follows. This does not assume that the order of $g$ equals $m$ or that its action on cohomology is faithful.

In particular, an element whose volume-form character has order $5$, $8$, $10$, or $12$ forces codimension at least $\lceil(n+1)/2\rceil$. Such an action cannot extend over the whole local source deformation space.

If the action does extend over the whole germ, its image on $H^3$ is cyclic of order in $\{1,2,3,4,6\}$. This familiar maximal-automorphism restriction is already part of [Rohde, *Maximal automorphisms of Calabi–Yau manifolds versus maximally unipotent monodromy*, §4](https://arxiv.org/pdf/0902.4592); it is not a new bound on the whole deck group. The possible kernel of its action on cohomology must not be discarded. The new use here is the codimension estimate (5) for a nonmaximal favorable locus.

## Picard number one and local reachability

Suppose $\rho(X)=1$. Every birational automorphism of the smooth Calabi–Yau $X$ is regular. It is an isomorphism in codimension one, and the strict transform of an ample divisor is again numerically ample; the induced identification of section rings therefore identifies their projective models. Equivalently, there is no nontrivial projective flop from a Picard-one model.

The automorphism group is finite. After replacing an ample line bundle by a fixed multiple killing the finite torsion of $\operatorname{Pic}(X)$, every automorphism preserves that polarization. Its automorphism group is an algebraic group of finite type with tangent space $H^0(T_X)=0$, hence finite.

The local polarized moduli problem is separated, and its proper change-of-basis action has finite stabilizers, as in [Szendrői, §1–2](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf). On a sufficiently small local slice, a marked finite action is represented by a subgroup of this finite stabilizer and its fixed germ. Thus bounded-order marked Galois presentations are locally organized by finitely many such fixed germs. The theorem above identifies the favorable branch whenever the corresponding quotient is rationally connected.

A useful consequence is

$$
\boxed{\rho(X)=1,\ \operatorname{Aut}(X)=\{1\}
\quad\Longrightarrow\quad
\text{a sufficiently small neighbourhood has no nontrivial Galois}
\text{ rationally connected presentation}.}
\tag{6}
$$

This is an obstruction to local production, not a statement that every deformation component contains such a point or that its favorable locus is globally empty. A favorable non-Galois map is also outside (6).

One can prove the openness in (6) directly. The integral cohomology local system fixes the torsion exponent locally, while $H^1(\mathcal O)=H^2(\mathcal O)=0$ identifies the Picard group with integral degree-two cohomology. Choose one multiple of the extended polarization that every automorphism of every nearby Picard-one fibre must preserve. Its relative automorphism space is proper and unramified, with finite fibres, and hence finite over the base. The identity section is open and closed; the image of its complement is closed. If the central fibre has no nonidentity automorphism, deleting that closed image gives the required neighbourhood. This argument controls birational deck groups as well because $\operatorname{Bir}(X_t)=\operatorname{Aut}(X_t)$ at Picard number one.

If a favorable subgroup at a point has trivial tangent action, the local production theorem instead supplies an open neighbourhood of favorable presentations. If all favorable subgroups have nontrivial tangent action, their fixed-action germs have positive codimension. Producing a special quotient then requires reaching one of those germs; smoothness of the ambient Calabi–Yau deformation space does not force that intersection.

## What the actual selector can deform

The [spherical-selector calculation](stable-selector-general-bound.md) proves that the evaluation sheaf $E_H$ deforms uniquely with the polarized source. Its simplicity gives $\operatorname{Aut}_X(E_H)=\mathbf C^*$. Scalar automorphisms, including their finite root-of-unity subgroups, act over the identity of $X$ and cannot supply a faithful deck group. An automorphism of the pair covering a nontrivial source automorphism presupposes that source automorphism; it is not manufactured by spherical self-rigidity.

There is a more concrete deformation problem for an actual quadratic relation of the selector. The companion [selector relation calculation](selector-relation-deformation.md) treats

$$
\mu:\operatorname{Sym}^2H^0(X,H)\longrightarrow H^0(X,2H)
$$

and a rank-$k$ relation $q\in\ker\mu$. If $U\subset H^0(X,H)$ is its rank-$k$ support, the exact first-order obstruction to preserving that rank is the derivative class

$$
\Theta_q(\xi)=[(d\mu)_\xi(q)]
\in H^0(X,2H)/\mu\bigl(U\cdot H^0(X,H)\bigr).
\tag{7}
$$

This obstruction has two distinct parts. The actual evaluation resolution identifies the full multiplication cokernel with the mixed group $\operatorname{Ext}^1(E_H,H)$. Even when that part vanishes, the rank condition retains the quotient of the multiplication image by $\mu(U\cdot H^0(H))$. Neither is a spherical self-Ext group.

The companion note proves a transverse-incidence criterion that gives actual local production of rank-$k$ relations. It also gives a base-ideal refinement: writing $\mathcal I_U$ for the coordinate ideal and $M_U$ for the kernel of $U\otimes\mathcal O_X\to\mathcal I_U(H)$, the vanishing $H^1(M_U(H))=0$ kills the first-order obstruction. With a base locus present, a further quadratic condition remains at the next order. These are tests on the actual sections and their base scheme, not a consequence of rigidity of the undeformed selector sheaf.

For a rank-six relation, the expected projective fibre dimension of the transverse incidence is

$$
\delta_6=\frac{c_2(X)H-H^3-48}{3}
+\dim\operatorname{coker}\mu.
\tag{8}
$$

When this is negative, every existing rank-six relation is nontransverse. Thus a dimension count cannot be used to assert that such a relation persists across all source directions. Even actual persistence of a relation still requires the degree and full extraction-support conditions of [selector-extraction-bridge.md](selector-extraction-bridge.md) before it produces a favorable bounded-degree map.

## Production limit

The finite-action theorem supplies an actual favorable local family once a central action with rationally connected quotient is given. Formula (4) computes its precise codimension; formula (5) can force substantial codimension. The selector calculation supplies a separate, explicit incidence test for producing the decoration used by a projection.

Neither argument proves that an arbitrary deformation class contains the required central action or a transverse favorable relation. The Picard-one case cannot acquire extra topological Picard rank inside a smooth family, and a trivial automorphism group leaves a neighbourhood with no Galois presentation at all. A global route must therefore prove a genuine intersection with a favorable map locus, or pass through a controlled singular boundary that produces one. Smoothness of source deformations, unique extension of the selector, and one-direction Galois specialization do not establish that intersection.
