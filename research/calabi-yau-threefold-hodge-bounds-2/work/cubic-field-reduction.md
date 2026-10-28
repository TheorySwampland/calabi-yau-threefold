# The cubic normal closure and its canonical pencil

Date: 2026-10-28. Status: the representation calculation, explicit field normal form, and fixed-support obstruction below have complete derivations. They are research deductions pending separate mathematical review. They do not prove the unrestricted Hodge bound, or even a bound for every non-Galois degree-three rational map to a rationally connected target.

## Setup and conclusion

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and suppose that $K\subset F$ has degree three and has a rationally connected smooth projective model. Assume that $F/K$ is not Galois. Let $L/K$ be its normal closure, and write

$$
G=\operatorname{Gal}(L/K)=S_3,
\qquad H=\operatorname{Gal}(L/F)=\langle(23)\rangle,
\qquad M=L^{A_3}.
\tag{1}
$$

The following conclusions identify exactly what the small degree supplies.

* The canonical representation on a smooth projective $G$-model $Y$ of $L$ is $\operatorname{Std}\oplus\operatorname{sgn}^{\oplus m}$, where $m=p_g(M)$. The three conjugate source volume forms span the unique standard summand.
* The [complementary resolvent argument](cubic-resolvent-geometry.md) bounds $q(L)=q(M)\le2$ and restricts extraction over nonnegative norm coefficients to three local discrepancy patterns. It does not bound $m$.
* The volume-form ratios give nonconstant functions $t\in L$, $u\in F$, $j\in K$, and $r\in M$ with

$$
u=t^2,
\qquad j=\frac{27(1-u)^2}{(u+3)^3},
\qquad r^2=27\frac{1-j}{j},
\qquad L=K(t),\quad F=K(u),\quad M=K(r).
\tag{2}
$$

* The normal closure is therefore a base change of the fixed $S_3$-cover $\mathbf P^1_t\to\mathbf P^1_j$ with inertia orders $(2,2,3)$. Every horizontal prime for the resolved canonical pencil has trivial inertia over $K$.
* A horizontal common fixed prime of the resolved standard subsystem is exceptional over **every** conjugate copy of $X$. This universal exceptionality does not make its restriction to the generic surface nonbig.
* General type really occurs in degree three. A general spectral cubic construction gives a strict Calabi–Yau quotient and a smooth normal closure with ample canonical bundle. Resolving the standard pencil produces a horizontal common fixed divisor whose restriction to the generic surface is ample.

The last construction is a structural obstruction to the proposed pencil argument; it is not a search for Hodge examples or an unbounded family of Calabi–Yau Hodge numbers. Its source already lies in the bounded finite-morphism sector of [the extraction-support theorem](extraction-support-bound.md).

## The canonical representation

Choose a smooth projective $G$-model $Y$ resolving all three conjugate maps to $X$. Let $\Omega_1$ be the pullback of a nowhere-zero form $\Omega_X$ for the chosen inclusion $F\subset L$. It is fixed by $H$. Its three conjugates $\Omega_1,\Omega_2,\Omega_3$ are regular three-forms on $Y$.

Invariant canonical forms on a smooth finite-group model identify with canonical forms on a resolution of the corresponding quotient. This follows from finite duality and the rational singularities of a finite quotient. Birational invariance therefore gives

$$
\dim H^0(Y,K_Y)^H=h^{3,0}(X)=1,
\qquad H^0(Y,K_Y)^G=0.
\tag{3}
$$

The second equality uses rational connectedness of a model of $K$.

The irreducible representations of $S_3$ are the trivial representation, the sign representation, and the two-dimensional standard representation. Their $H$-fixed dimensions are respectively $1,0,1$. Equation (3) excludes the trivial representation and permits exactly one standard representation. The remaining summands can only be sign representations. Thus

$$
\boxed{H^0(Y,K_Y)=\operatorname{Std}\oplus\operatorname{sgn}^{\oplus m}.}
\tag{4}
$$

The orbit span of $\Omega_1$ is the standard summand: the $H$-fixed line has no sign component. The trace to $K$ is zero, giving the unique relation

$$
\Omega_1+\Omega_2+\Omega_3=0.
\tag{5}
$$

The standard representation has no $A_3$-invariants and the sign representation is trivial on $A_3$. Quotient descent once more yields

$$
\boxed{m=\dim H^0(Y,K_Y)^{A_3}=p_g(M).}
\tag{6}
$$

Thus the quadratic resolvent carries exactly the canonical summands missed by the standard pencil. The dimension two of the orbit span gives no upper bound for $p_g(M)$.

The same invariant calculation in degrees one and two says that $H^0(Y,\Omega_Y^p)$ is sign-isotypic for $p=1,2$: its $H$-fixed part is zero by strictness of $X$. The additional irregularity and inertia consequences are recorded in [the complementary resolvent note](cubic-resolvent-geometry.md).

## Explicit canonical field normal form

Define ratios of regular top forms by

$$
t=\frac{\Omega_2-\Omega_3}{\Omega_1},
\qquad
\frac{\Omega_2}{\Omega_1}=\frac{t-1}{2},
\qquad
\frac{\Omega_3}{\Omega_1}=-\frac{t+1}{2}.
\tag{7}
$$

The function $t$ is nonconstant because $\Omega_1$ and $\Omega_2$ are linearly independent. If $\sigma=(23)$ and $\tau=(123)$ act by the indicated permutations of the forms, then

$$
\sigma(t)=-t,
\qquad
\tau(t)=\frac{t+3}{1-t}.
\tag{8}
$$

These transformations give a faithful $S_3$-action on $\mathbf C(t)$. A nonidentity Möbius transformation cannot fix the nonconstant element $t$. Hence its stabilizer in $G$ is trivial and

$$
K(t)=L.
\tag{9}
$$

Let

$$
I_2=\Omega_1^2+\Omega_2^2+\Omega_3^2,
\qquad I_3=\Omega_1\Omega_2\Omega_3,
\qquad
\Delta=(\Omega_1-\Omega_2)(\Omega_2-\Omega_3)(\Omega_3-\Omega_1).
\tag{10}
$$

These are respectively an invariant section of $2K_Y$, an invariant section of $3K_Y$, and a sign section of $3K_Y$. Their ratios are rational functions, independently of any trivialization of $K_Y$. Substitution into (7) gives

$$
I_2=\frac{t^2+3}{2}\Omega_1^2,
\qquad
I_3=\frac{1-t^2}{4}\Omega_1^3,
\qquad
\Delta=\frac{t(t^2-9)}4\Omega_1^3,
\tag{11}
$$

and the identity

$$
\Delta^2=\frac12 I_2^3-27I_3^2.
\tag{12}
$$

Set $u=t^2$ and

$$
j=54\frac{I_3^2}{I_2^3}
=\frac{27(1-u)^2}{(u+3)^3},
\qquad
r=\frac{\Delta}{I_3}
=\frac{t(u-9)}{1-u}.
\tag{13}
$$

The first function is $G$-invariant and the second transforms by the sign character. Equations (12)–(13) imply $r^2=27(1-j)/j$.

The stabilizer of $u$ is exactly $H$, so $K(u)=F$. The stabilizer of $r$ is exactly $A_3$, so $K(r)=M$. In particular,

$$
K\cap\mathbf C(t)=\mathbf C(j),
\qquad
F\cap\mathbf C(t)=\mathbf C(u),
\qquad
M\cap\mathbf C(t)=\mathbf C(r).
\tag{14}
$$

For the first equality, the intersection is the $G$-fixed field in $\mathbf C(t)$; the rational function in (13) has degree six in $t$, which is the order of $G$. The other equalities follow in the same way. Thus the degree-six extension $\mathbf C(t)/\mathbf C(j)$ stays of degree six after extension of scalars to $K$, proving the claimed base-change description.

This conclusion concerns function fields. It does not assert that the original rational pencils are morphisms on $X$ or on a prescribed smooth target.

## Ramification and the resolvent

The factorizations

$$
j=\frac{27(1-u)^2}{(u+3)^3},
\qquad
1-j=\frac{u(u-9)^2}{(u+3)^3}
\tag{15}
$$

make the branch structure explicit. The cubic $\mathbf P^1_u\to\mathbf P^1_j$ has a double and a simple point over each of $j=0,1$, and a triple point over $j=\infty$. Its $S_3$-closure has three inertia-two points over each of $0,1$ and two inertia-three points over $\infty$. The double resolvent $\mathbf P^1_r\to\mathbf P^1_j$ branches at $0,1$; the cyclic triple cover $\mathbf P^1_t\to\mathbf P^1_r$ accounts for the inertia-three branch.

After resolving the map to $\mathbf P^1_j$ on a target, a target prime horizontal over that curve sees $j$, $1-j$, and their denominators as nonzero in its residue field. The constant $S_3$-cover is étale there, so its base change is unramified. Equivalently, inertia fixes the residue of $t$, which is transcendental over $\mathbf C$ on a horizontal prime, and faithfulness of (8) forces the inertia group to be trivial.

The finite list of branch values is not a degree bound for their divisors on a chosen model. Rational pencils can have substantial base loci; resolving these creates the horizontal valuations discussed next.

## The horizontal fixed divisor

Resolve the standard subsystem equivariantly, still denoting the resulting smooth model by $\widetilde Y$. Its map to $\mathbf P^1_t$ is a morphism. After removing its full common fixed divisor $B$, including exceptional contributions from this resolution, the remaining two-dimensional subsystem is generated and defines the map. Thus

$$
K_{\widetilde Y}\sim B+P,
\qquad B\ge0,
\qquad P=f^*\mathcal O_{\mathbf P^1}(1).
\tag{16}
$$

One may take Stein factorization when connected fibres are needed; horizontality is unchanged under the resulting finite base change.

Let $Q$ be a prime horizontal over $\mathbf P^1_t$, and let $v_i$ be the primitive valuation obtained by restricting $\operatorname{ord}_Q$ to the $i$th conjugate copy of $F$. Its inertia over $K$ is trivial, and therefore the ramification indices over all three intermediate fields are one. The source volume-form identity in [the normal-closure note](non-general-type-normal-closure.md#the-valuation-identity-for-the-source-volume-form) becomes

$$
\operatorname{ord}_Q\Omega_i=A_X(v_i)-1.
\tag{17}
$$

All nonzero ratios in (7) have order zero at a horizontal prime. Consequently the three orders in (17) agree. Since smoothness gives $A_X(v_i)=1$ precisely for a prime represented on the corresponding $X$, this proves

$$
\boxed{
Q\subset B\text{ horizontal}
\quad\Longleftrightarrow\quad
Q\text{ is exceptional over every conjugate }X.
}
\tag{18}
$$

If $Q$ is absent from $B$, all three restricted valuations are represented on their source. A horizontal prime cannot be an exceptional sheet for only one of the conjugate maps.

There is also a norm-boundary consequence on any smooth target where $j$ is a morphism. For a horizontal target prime, the Galois translates of (17) give the same integer $A$ for every cubic sheet. Since the cover is unramified there, the residue degrees add to three. The norm formula is therefore

$$
\gamma=1-\frac13\sum_i f_iA_X(v_i)=1-A.
\tag{19}
$$

Thus every horizontal component of the extraction support has a negative integral norm coefficient at most $-1$. Nonnegative-norm extraction can occur only in the special vertical fibres. The complementary note gives the sharper inertia-dependent list.

Formula (18) does not permit contracting $B$ while retaining the pencil as a morphism. A divisor exceptional over the threefold source can restrict to a nonexceptional, even ample, curve on a generic pencil surface.

## What a general-type closure says about the pencil

From $L=F(t)$ and $u=t^2$ we have

$$
[L:F]=[\mathbf C(t):\mathbf C(u)]=2,
\qquad F\cap\mathbf C(t)=\mathbf C(u).
\tag{20}
$$

Hence the generic surface of $Y\dashrightarrow\mathbf P^1_t$ is the generic surface of $X\dashrightarrow\mathbf P^1_u$ after finite base extension, up to birational equivalence. If either pencil needs Stein factorization, the same statement holds after the corresponding finite extension of the base field.

If $\kappa(L)=3$, a general fibre of the resolved pencil on $Y$ is of general type. Indeed, the restriction of a big canonical divisor to a general fibre remains big: write a positive multiple as an ample divisor plus an effective divisor, choose a general fibre not contained in the latter, and restrict. Adjunction identifies the canonical restriction with the fibre canonical divisor. The generic surface of the source pencil is consequently also of general type.

This explains why the [generic-fibre pole-support criterion](horizontal-extraction-tolerance.md) does not automatically settle the remaining cubic case. On the smooth graph over $X$, the support omitted from its generic surface is the support of that surface's effective canonical divisor. In the general-type branch it has Iitaka dimension two. A new bound must control this support or the saturated source linear system; it cannot use only the one-dimensional image of the original standard subsystem.

## A general spectral construction realizing the obstruction

The following argument realizes the fixed-support issue through adjunction, without calculating any Hodge table. It uses the standard cubic-cover setup; a general account of triple-cover algebras is [Miranda, *Triple covers in algebraic geometry*](https://www.math.colostate.edu/~miranda/preprints/TripleCoversInAG.pdf).

Let $S$ be a smooth rationally connected projective threefold with an ample line bundle $A$ satisfying

$$
K_S\simeq A^{-2}.
\tag{21}
$$

Choose sections $a\in H^0(S,A^2)$ and $b\in H^0(S,A^3)$. In the total space of $A$, form the cubic

$$
X:\quad z^3+az+b=0.
\tag{22}
$$

Assume that the resulting cover and its normal closure below are smooth and connected, with full $S_3$ monodromy, and that $C=\{a=b=0\}$ is a nonempty smooth complete-intersection curve. These are achieved by general coefficients when the indicated bundles have the required generation; for instance $S=\mathbf P^3$, $A=\mathcal O_{\mathbf P^3}(2)$ supplies such choices. The argument concerns the entire construction and its local base-locus mechanism.

Both covers are finite over $S$ and hence projective. The cubic algebra is

$$
p_*\mathcal O_X=\mathcal O_S\oplus A^{-1}\oplus A^{-2}.
\tag{23}
$$

Adjunction in $\operatorname{Tot}(A)$ gives

$$
K_X=p^*(K_S\otimes A^2)\simeq\mathcal O_X.
\tag{24}
$$

The two structure-sheaf vanishings follow from (23), rational connectedness, Serre duality, and Kodaira vanishing applied to $A^{-1}=K_S\otimes A$. Thus $X$ is in the strict class of the problem.

Write the three roots as $z_1,z_2,z_3$, where $z_3=-z_1-z_2$. The closure is the complete intersection in $\operatorname{Tot}(A\oplus A)$

$$
Y:\quad
z_1^2+z_1z_2+z_2^2=-a,
\qquad
z_1z_2(z_1+z_2)=b.
\tag{25}
$$

Permuting the roots gives the $S_3$-action, and quotienting by a root stabilizer gives (22). The two equations have bundle degrees two and three. Adjunction therefore yields

$$
K_Y=\pi^*(K_S\otimes A^3)=\pi^*A.
\tag{26}
$$

Since $\pi$ is finite and $A$ is ample, $K_Y$ is ample. In particular,

$$
\boxed{\kappa(L)=3\text{ is possible for a non-Galois cubic Calabi–Yau cover of a rational target.}}
\tag{27}
$$

The equivariant canonical trivialization has sign character. Under the underlying identification $K_Y\simeq\pi^*A$, the conjugate source forms are proportional to the three root differences $z_2-z_3$, $z_3-z_1$, and $z_1-z_2$. One can see this locally by dividing the base volume form by the derivative of (22): the remaining factor in the full root discriminant is exactly the difference of the other two roots. These differences span the same pencil as $z_1,z_2$.

Their common zero locus is the curve

$$
C_Y=\{z_1=z_2=0\}\simeq\{a=b=0\}=C.
\tag{28}
$$

They have no common fixed prime on $Y$, but vanish to order one along this curve. Blow it up:

$$
\rho:\widetilde Y=\operatorname{Bl}_{C_Y}Y\longrightarrow Y,
\qquad E=\operatorname{Exc}(\rho).
$$

The two root coordinates generate the base ideal, so this single blowup resolves the pencil. The moving divisor and canonical divisor satisfy

$$
P=\rho^*K_Y-E,
\qquad
K_{\widetilde Y}=\rho^*K_Y+E=P+2E.
\tag{29}
$$

The first copy of $E$ in the common zero divisor comes from the base ideal and the second from the codimension-two canonical discrepancy. The divisor $E$ is horizontal: along each exceptional projective line, the pencil records the normal direction $[z_1:z_2]$. Its image on every cubic quotient is the curve $C$, so it is exceptional over every conjugate $X$, exactly as in (18).

Let $T$ be a general surface of this pencil. Restriction of (29) gives

$$
K_T=2E|_T,
\qquad
E|_T=\rho^*K_Y|_T.
\tag{30}
$$

The general original pencil member is smooth and contains $C_Y$ as a Cartier divisor. Blowing up along that Cartier divisor leaves the surface unchanged. Consequently $\rho|_T$ is an isomorphism onto that member, and $E|_T$ is ample by (26). Thus the universal exceptional divisor has **big support on the generic surface**.

The corresponding source pencil makes the same obstruction visible without passing to the closure. With the cyclic root-difference choices above, (7) becomes $t=-3z_1/(z_2-z_3)$ and therefore

$$
u=\frac{9z_1^2}{-3z_1^2-4a}.
\tag{31}
$$

The two terms generate a subsystem of $|2p^*A|$ on $X$, with no fixed prime and with base ideal locally $(z_1^2,a)$. Its complete divisor class is ample. Thus its Iitaka dimension is three even though the selected rational map has a one-dimensional image. The distinction between a pencil and its complete section ring is an actual feature of the cubic situation.

This construction rules out three possible shortcuts: a small canonical orbit does not force a non-general-type closure; no fixed prime before resolving the orbit system does not remove the horizontal fixed contribution afterward; and exceptionality over every Calabi–Yau quotient does not make the omitted generic-surface support nonbig.

It does not exhibit unbounded canonical volume at fixed degree, and it does not obstruct selecting a different rational subfield for a given source. The original morphism (22) has zero extraction support, so the source is already covered by the established bounded sector.

## Remaining requirement

The supplied minimal-model and abundance inputs settle the cases $\kappa(L)\le2$ through [the normal-closure theorem](non-general-type-normal-closure.md), and the extraction theorem can still handle general-type closures when their intrinsic extraction support is nonbig. The cubic computation supplies a useful normal form for the complement, but does not show that the complement is empty.

Possible next inputs are a bound for the intrinsic extraction support, the sign canonical contribution of the quadratic resolvent, or the volume of the complete source divisor obtained by saturating the canonical pencil. The equations $u=t^2$ and $j=27(1-u)^2/(u+3)^3$ constrain monodromy and ramification indices; they do not bound the degree or geometry of the rational function $j$ on a target, or the base-locus contribution in (29).

The complementary [normal-closure volume reduction](normal-closure-volume.md) gives another sufficient input: a uniform bound for the canonical volume of a smooth closure divided by its degree over $F$ controls the Calabi–Yau quotient class. The present cubic argument supplies no such bound. The counterfamily in that note has degree four; it does not settle the separate degree-three volume question.

The unrestricted proposition therefore remains undecided by this route. The exact obstruction is a general-type generic surface with a big horizontal exceptional pole support, together with potentially uncontrolled sign and higher pluricanonical sections. The complementary resolvent calculation narrows the possible local discrepancy patterns without currently eliminating this case.
