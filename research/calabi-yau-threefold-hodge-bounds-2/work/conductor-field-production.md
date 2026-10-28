# The proper line-conductor branch is Hodge bounded

Date: 2026-10-28. Starting state: 609cf17. Status: new exclusion of every proper nonuniruled output of the actual smooth line-conductor projection, with the finite endpoint and surface argument below; pending separate mathematical review. The degree-one output remains outside this result.

## Result and scope

Retain the actual source of [projection-source-production.md](projection-source-production.md#source-and-result) and [integral-lift-production.md](integral-lift-production.md#actual-source-and-prepared-map):

* $X$ is a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$.
* $H$ is the ample free actual minimum in the stated nonfibred sector.
* The actual section ring has one primitive quadratic generator with the line-conductor presentation.
* The full inverse conductor $D\subset X$ is a smooth elliptic curve.

Write

$$
V=H^3\ge730,\qquad c=c_2(X)H\ge0,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
$$

Then $H|_D=p^*\mathcal O_{\mathbf P^1}(1)$ for the actual degree-two map $p:D\to\mathbf P^1$, and

$$
H\cdot D=2,\qquad
U=H^0(X,\mathcal I_D(H)),\qquad \dim U=r-2.
\tag{1}
$$

On $W=\operatorname{Bl}_D X$, with exceptional divisor $E$, the complete conductor system

$$
M=\pi^*H-E
$$

is free, has cube $V-6$, and defines the actual field

$$
K=\mathbf C(u/u_0:u\in U)\subset F=\mathbf C(X),
\qquad 1\le e=[F:K]\le4.
\tag{2}
$$

**Theorem.** If $e>1$, then $K$ is uniruled. If $\pi_1(X)$ is finite, $K$ is rationally connected. Consequently the proper branch of this actual projection belongs to a uniformly Hodge-bounded source class.

The last conclusion uses the already proved full extraction-support theorem for the RC branch. If $\pi_1(X)$ is infinite, the source already satisfies the inherited bound $h^{1,1}(X)+h^{2,1}(X)\le42$.

The new part is the nonuniruled exclusion. It retains the possible nontrivial canonical character of the produced finite quotient. No Galois hypothesis is imposed on (2), and no involution of the elliptic conductor is extended by assertion.

## A finite canonical endpoint for the nonuniruled branch

Assume for contradiction that $K$ is nonuniruled. Let

$$
Y=\operatorname{Norm}_K(\varphi_M(W)),\qquad
Z=\operatorname{Norm}_F(Y).
$$

The preparation gives

$$
W\xrightarrow{g}Z\xrightarrow{q}Y,
\tag{3}
$$

where $g$ is small and birational and $q$ is finite of degree $e$. The image $B\subset Y$ of $E$ is a prime divisor. Moreover, **$E$ is the only prime of $W$ mapping into $B$**. Its image in the raw projection is a surface $S_E\subset\mathbf P^3$, with

$$
\deg(E\to S_E)\deg S_E=4,\qquad
\deg(E\to S_E)\in\{1,2\}.
\tag{4}
$$

These are the actual-source statements of the preparation, not assumptions about a selected abstract field.

Nonuniruledness, the dimension-three minimal-model and abundance inputs, and $\kappa(K)\le\kappa(X)=0$ give a nonzero pluricanonical form $\eta$ of some degree $a>0$ on a smooth projective model of $K$. This is the same accepted input used in [the canonical-cover argument](nonextracting-field-production.md#the-canonical-cover-lies-inside-the-source-field); pseudoeffectivity is supplied by [Boucksom–Demailly–Păun–Peternell](https://arxiv.org/abs/math/0405285).

Its pullback to $W$ is a nonzero scalar multiple of $\Omega_X^a$, with divisor $aE$. For a prime $P\subset W$ mapping to a prime $T\subset Y$, the order formula is

$$
\operatorname{ord}_P(\eta|_F)
=r_P\operatorname{ord}_T(\eta)+a(r_P-1),
\tag{5}
$$

where $r_P$ is the ramification index. The target order is nonnegative because $\eta$ is regular on a smooth model.

For $P\ne E$, the left side is zero, hence $r_P=1$. All extension primes of every target divisor $T\ne B$ are represented on $W$ away from $E$, because (3) has a small birational first map. Thus every such extension is unramified.

Let $L/K$ be the normal closure of $F/K$. Its inertia above $T\ne B$ is trivial: in the faithful permutation action on the $e$ embeddings of $F$, its orbits have the ramification indices of those extension primes, all equal to one. Every prime of the original $X$ maps to a target prime different from $B$. Therefore the normalization

$$
\alpha:\widehat X=\operatorname{Norm}_L(X)\longrightarrow X
\tag{6}
$$

is unramified at every source divisor. [Purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB) makes (6) finite étale. In particular $\widehat X$ is smooth and $K_{\widehat X}\simeq\mathcal O_{\widehat X}$.

At $E$, equation (5) becomes

$$
a=r_E\operatorname{ord}_B(\eta)+a(r_E-1),
$$

so $r_E\le2$. Since $E$ is the unique prime above $B$, the fundamental equality gives

$$
e=r_Ef_E,\qquad
f_E=[\mathbf C(E):\mathbf C(B)]\le\deg(E\to S_E)\le2.
$$

Consequently

$$
\boxed{e\in\{1,2,4\}.}
\tag{7}
$$

### The actual polarization makes the normal-closure action regular

Put

$$
G=\operatorname{Gal}(L/K),\qquad
\Pi=\operatorname{Gal}(L/F),\qquad
\widehat H=\alpha^*H.
$$

The birational $G$-action on the smooth $K$-trivial $\widehat X$ is an isomorphism in codimension one. For two pulled-back conductor sections $u,v$, the ratio $u/v$ lies in $K$. Hence, for each $g\in G$,

$$
g^*\operatorname{div}(u)-\operatorname{div}(u)
$$

is independent of $u$. The coefficientwise minimum of these section divisors is zero, since $U$ has no fixed prime and (6) is étale. Taking the coefficientwise minimum before and after applying $g$ proves that every individual section divisor is $G$-invariant.

Choose one nonzero section divisor. It is ample and gives $\widehat H$; its invariant divisor description makes $G$ act on the full section ring. Taking its Proj therefore makes the action regular on the actual $\widehat X$. The quotient diagram is

$$
\boxed{
\widehat X\longrightarrow X=\widehat X/\Pi
\xrightarrow{\,f\,}Q=\widehat X/G,
\qquad \deg f=e,\qquad \mathbf C(Q)=K.
}
\tag{8}
$$

The subgroup $\Pi$ need not be normal in $G$.

The same $\eta$ is regular on a resolution of $Q$, by birational invariance of pluricanonical forms. Its pullback to $\widehat X$ has zero divisor. Applying (5) to $\widehat X\to Q$ forces every divisorial ramification index to be one and $\operatorname{div}_Q(\eta)=0$. Thus $Q$ is canonical, $K_Q\sim_{\mathbf Q}0$, and both maps to $Q$ in (8) are quasi-étale. Canonicality follows explicitly because $aK_Q$ is trivialized by $\eta$ and that pluriform is regular on a resolution.

For completeness, the invariant section divisor descends to an integral ample Weil divisor $A_Q$ with

$$
f^*A_Q\sim H,\qquad eA_Q\ \text{Cartier},\qquad A_Q^3=V/e.
\tag{9}
$$

For the Cartier assertion, locally trivialize $f^*A_Q$ on the semilocal inverse image of a target point and take the field norm of that local equation. Its divisor is $eA_Q$. The original conductor sections descend to $A_Q$.

### The canonical character is retained

Let

$$
g^*\Omega_{\widehat X}=\chi(g)\Omega_{\widehat X},
\qquad m=|\chi(G)|.
$$

The étale deck subgroup $\Pi$ fixes the pullback of $\Omega_X$, hence $\Pi\subseteq\ker\chi$. The actual canonical-cover field is

$$
\boxed{
K\subseteq K^\#:=L^{\ker\chi}\subseteq F,\qquad
[K^\#:K]=m,\qquad m\mid e.
}
\tag{10}
$$

The integer $m$ is also the global canonical torsion order of $Q$: a power of its reflexive canonical sheaf is trivial precisely when the corresponding power of $\Omega_{\widehat X}$ is $G$-invariant. Thus $m=1$ is a conclusion to be used only in that branch; it has not been assumed in constructing (8).

## An involution over the conductor field is symplectic

Suppose $\tau$ is a nontrivial involution of $F$ fixing $K$. It acts regularly on $X$, either by (8) or by the invariant ample section-ring argument above. Its quotient is an intermediate factor of the finite quasi-étale map $f$, so it fixes no divisor.

Normalize its lift to $H$ to fix every section of $U$. This normalization satisfies $\tau^2=1$. The minus-eigenspace in $H^0(X,H)$ has dimension at most two.

The full $H$-map

$$
\nu:X\longrightarrow \operatorname{Proj}\mathbf C[H^0(X,H)]
$$

is the finite birational normalization map and is an isomorphism off the full inverse conductor $D$. If the minus-eigenspace were zero, $\tau$ would be the identity on that dense open set. If it had dimension one, the zero divisor of its generator would be fixed pointwise off $D$, contradicting quasi-étaleness. Therefore

$$
H^0(X,H)=U_+\oplus \langle u,v\rangle_-.
\tag{11}
$$

The restrictions of $u,v$ form the full two-dimensional space $H^0(D,H|_D)$, so they have no common zero on $D$. The complete intersection

$$
C=(u=v=0)
\tag{12}
$$

is nonempty and disjoint from $D$. Off $D$, the map $\nu$ identifies its scheme with the fixed locus in the invariant projective subspace. Thus $C$ is a smooth, possibly disconnected curve, and the normal eigenvalues of $\tau$ along it are $(-1,-1)$. Consequently

$$
\tau^*\Omega_X=\Omega_X.
\tag{13}
$$

Here the nonempty complete intersection is essential: symplecticity is derived on the original smooth source.

The projective action on the conductor line is scalar, so $p\circ\tau|_D=p$. If $\tau|_D$ were the nontrivial deck involution of the elliptic double cover, it would have four isolated fixed points on $D$. A symplectic involution on a smooth threefold has a curve, and no isolated point, as its local nontrivial fixed locus. Such a curve could lie neither in the disjoint $C$ nor in a non-pointwise-fixed $D$. Hence $\tau|_D$ is the identity, and

$$
\boxed{\operatorname{Fix}(\tau)=C\sqcup D,\qquad H\cdot C=V.}
\tag{14}
$$

The normalized $H$-linearization has fibre sign $+1$ on $C$ and $-1$ on $D$.

## The exact surface quotient and its complete canonical map

Choose a general member $S=(s=0)$, with $s\in U$. It is smooth away from $D$ by Bertini. Along $D$, the actual ideal generation gives a surjection

$$
U\otimes\mathcal O_D\longrightarrow N_{D/X}^*\otimes H|_D.
$$

A general section of this globally generated rank-two bundle has no zero on the curve $D$. Thus $S$ is smooth along $D$ as well. It meets $C$ transversely in $V$ points.

Adjunction, Kodaira vanishing, and strictness give

$$
K_S=H|_S,\qquad K_S^2=V,\qquad
q(S)=0,\qquad p_g(S)=r-1.
\tag{15}
$$

Since $D$ is elliptic and $K_S D=2$,

$$
D_S^2=-2.
\tag{16}
$$

The restriction of $\tau$ to $S$ fixes the curve $D$ and the $V$ isolated points $S\cap C$. Hence $S/\tau$ is smooth along the image of $D$ and has precisely $V$ ordinary $A_1$ quotient points elsewhere. Let

$$
T\longrightarrow S/\tau
$$

be its minimal resolution. The ramification formula and (16) give

$$
\boxed{
K_T^2=\frac{(K_S-D)^2}{2}=\frac{V-6}{2}.
}
\tag{17}
$$

The strict transform of $S$ in $W$ is isomorphic to $S$, since $D$ is Cartier on $S$, and

$$
M|_S=K_S-D.
$$

This divisor is free. It follows that the canonical divisor of $S/\tau$, and then $K_T$, is nef and big; $T$ is a smooth minimal surface of general type.

By (13) and the normalization fixing $s$, the residue identification

$$
H^0(S,K_S)\simeq H^0(X,H)/\langle s\rangle
$$

has the same $\tau$-action as the indicated section quotient. Invariant forms descend through the branch curve and the canonical $A_1$ points. Therefore

$$
\boxed{
H^0(T,K_T)\simeq U/\langle s\rangle,\qquad
p_g(T)=r-3,\qquad q(T)=0.
}
\tag{18}
$$

This is the **complete** canonical space, not merely a selected subsystem. Its map is exactly the restriction of the original conductor projection, after passing through the degree-two quotient.

### The exact section count

The identity below can be obtained by holomorphic Lefschetz; a direct double-cover Riemann–Roch derivation records all contributions.

Blow up the $V$ isolated fixed points on $S$. The lifted involution has a smooth quotient equal to $T$, and the resulting double cover is branched along the disjoint union

$$
B_T=\overline D+\sum_{i=1}^V A_i=2L_T,
$$

where $\overline D^2=-4$, each $A_i^2=-2$, $K_T\overline D=4$, and $K_TA_i=0$. These follow by pulling back $\overline D$ to $2D$ and $A_i$ to twice the exceptional $(-1)$-curve. Thus

$$
L_T^2=-1-\frac V2,\qquad K_TL_T=2.
$$

The double-cover eigensheaf decomposition and ordinary surface Riemann–Roch yield

$$
\chi(\mathcal O_S)
=2\chi(\mathcal O_T)+\frac{L_T(L_T+K_T)}2.
$$

Substituting (15) and (18) gives

$$
r=2(r-2)+\frac12-\frac V4.
$$

Equivalently,

$$
\boxed{
r-4=\frac{V-2}{4},\qquad
r=\frac{V+14}{4},\qquad
c=V+42.
}
\tag{19}
$$

Combining (17)–(19), put $p=p_g(T)$. Then

$$
\boxed{
p=r-3=\frac{V+2}{4},\qquad K_T^2=2p-4.
}
\tag{20}
$$

### The image field is unchanged

To state the degree precisely, take a general pencil in $U$ and work on its smooth geometric generic surface. Its source and target fibres are geometrically connected, and finite extension degrees are retained after extending the pencil base field. The canonical image of $T$, by (18), has exactly the geometric generic hyperplane field of $K$, and

$$
\boxed{\deg(\varphi_{K_T})=e/2.}
\tag{21}
$$

One can equivalently obtain this by restricting the generically finite map $W\to\varphi_M(W)$ to a general hyperplane and then dividing its degree $e$ by the involution.

If this geometric generic image were ruled, its ruling curves would spread to a covering family of rational curves on a projective model of $K$. Thus the assumed nonuniruledness of $K$ makes that image nonruled. This retains the actual image field in (21); no unrelated ruled model is substituted.

## Excluding the proper nonuniruled degree

By (7), only $e=2$ and $e=4$ need to be considered.

### Degree two

The quadratic extension $F/K$ supplies its deck involution. The preceding lemma proves that it is symplectic, and (21) makes the complete canonical map of $T$ birational.

The Castelnuovo inequality for a surface with birational canonical map gives $K_T^2\ge3p_g(T)-7$. A primary source is [Beauville, Theorem 5.5 and Remark 5.6(1), printed pp. 137–138](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=17). With (20), this gives $p\le3$, or

$$
V\le10,
$$

contrary to the stated source range.

### Degree four and trivial canonical character

Suppose $e=4$ and $m=1$. Then a regular three-form of a smooth model of $K$ pulls back to $\Omega_X$. The smoothness and adjunction statements for a general $S\in|U|$, including (15), do not require an involution and still apply here.

For the general $S=(s=0)$ above, the $r-3$ residue forms

$$
\operatorname{Res}_S\left(\frac{u}{s}\Omega_X\right),
\qquad u\in U/\langle s\rangle,
\tag{22}
$$

descend to its target surface. They are regular on a smooth resolution: a pole of a rational two-form on a target divisor would still be a pole after pullback, since for an order $b\le-1$ and ramification index $j$,

$$
jb+(j-1)\le-1.
$$

Pullback to a resolution of the smooth $S$ is regular, excluding such a pole.

The ratios of the descended forms in (22) generate the actual hyperplane field of $K$. Therefore this subsystem is birational on the target surface; its complete canonical map is birational as well, and its geometric genus is at least $r-3$. Castelnuovo and canonical-volume monotonicity under a generically finite degree-four map give

$$
V\ge4\bigl(3(r-3)-7\bigr)=12r-64.
$$

Using $12r=2V+c$, this becomes

$$
\boxed{V+c\le64,}
\tag{23}
$$

again impossible.

### Degree four and nontrivial canonical character

By (10), $m=2$ or $4$.

If $m=4$, then $K^\#=F$ and $F/K$ is cyclic of degree four with faithful volume character. Its order-two deck element acts by $-1$ on $\Omega_X$. This contradicts the involution lemma, which proves that every such deck involution is symplectic.

If $m=2$, then $[F:K^\#]=2$, so its deck involution fixes $K$. Its exact surface quotient has (20), and its complete canonical map has degree two by (21). Let $\Sigma\subset\mathbf P^{p-1}$ be that image. It is nonruled under the current hypothesis. The elementary degree inequality

$$
\deg\Sigma\ge2p-4
$$

is [Beauville, Lemma 1.4, printed p. 123](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf#page=3); its curve-restriction proof is also retained in [the actual-image polarization argument](rc-canonical-surface.md#the-original-polarization-cannot-disappear-from-the-bound). Hence

$$
2p-4=K_T^2
\ge2\deg\Sigma
\ge4p-8.
$$

This forces $p\le2$, contradicting (20) and $V\ge730$.

Every proper nonuniruled output is excluded.

## The resulting bounded proper branch

Thus $e>1$ makes the actual field $K$ uniruled. In the finite-fundamental-group source class, the inherited [Kollár–Larsen factorization argument](canonical-orbit-field-descent.md#an-exact-replacement-field) makes every such generically finite uniruled image rationally connected. The argument needs no Galoisness.

The original projection still has degree at most four, and [the full extraction-image theorem](integral-lift-production.md#every-target-resolution-contribution-is-retained) gives $\kappa_{\mathrm{exc}}=0$ on a smooth target model, including every target-resolution contribution. In the finite-fundamental-group remainder, its established RC boundedness theorem now applies to every proper output of this source sector:

$$
\boxed{\mu_{\rm mov}(X)\le V(4),}
$$

with the inherited uniform Hodge consequence. The infinite-fundamental-group class is already bounded by [the Beauville decomposition reduction](global-theorem-bridge.md#foliation-obstruction), so it does not create a further proper-output exception.

What remains here is exactly the birational output $e=1$. The proof does not force the conductor projection to be proper, replace the actual ample minimum by a different selector, or treat a singular or nonreduced inverse conductor. Smoothness of $X,D$, the actual line-conductor presentation, and the preparation's no-contracted-prime statement are retained throughout. The unrestricted Hodge-bound proposition remains unresolved.
