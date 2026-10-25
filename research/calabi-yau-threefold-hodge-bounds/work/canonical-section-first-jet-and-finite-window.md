# Canonical section first jet and finite weight window

Date: 2026-10-25. Status: new algebraic and geometric deductions, pending independent mathematical review. The actual Calabi–Yau extension of a canonical surface has a nonzero graded deformation term by order six in the Chern-ceiling branch; the presentation alone gives order eight. If its first nontrivial order is $q\ge2$, the preceding trivial jet produces an actual weight-minus-$q$ tangent of the threefold cone. A separate calculation on the smooth threefold records the conormal class and its exact dimension formula. The two calculations use different surface models and are not identified without a comparison theorem.

The complementary [extension-jet calculation](canonical-surface-extension-jet-dichotomy.md) proves the stronger primary-obstruction relation $sP(\eta)=0$ for the weight-minus-two class arising from a split first jet. The present note supplies the sharper finite window and the separate smooth-source conormal calculation; neither note proves integration.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with its actual integral nef-big minimum-volume selector $H$, in the nonfibred branch, and suppose $V=H^3\ge730$. Write

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
R=\bigoplus_{n\ge0}H^0(X,nH),
\qquad s\in R_1\setminus\{0\}.
\tag{1}
$$

Choose $s$ general. The [all-Chern section theorem](all-chern-canonical-section-normality.md) gives a normal Du Val surface $S=(s=0)\subset X$ and a normal Du Val surface $D=(s=0)\subset Y$. They satisfy

$$
K_S=H|_S,\qquad K_D=A|_D\text{ ample},\qquad
B:=R/(s)=R(D,K_D)=R(S,K_S).
\tag{2}
$$

The last equality concerns full section rings; it does not identify $S$ with $D$. In particular, $K_S$ can be only nef and big. Put $T_C^i=\operatorname{Ext}_C^i(L_{C/\mathbf C},C)$ for a graded algebra $C$.

The actual graded $\mathbf C[s]$-algebra $R$ has a first nontrivial deformation order $q$ with

$$
\boxed{1\le q\le8,\qquad 0\ne\theta_q\in T_B^1(-q).}
\tag{3}
$$

More precisely, after trivializing the preceding jet, $R/(s^{q+1})$ differs from the trivial extension of $B[s]/(s^q)$ by the nonzero class $\theta_q$. The bound does not assert $q=1$.

Let $\eta_s\in T_B^1(-1)$ be the first-jet class. There is a second alternative involving the actual threefold ring:

$$
\boxed{\eta_s=0\quad\Longrightarrow\quad
\ker\bigl(s:T_R^1(-2)\longrightarrow T_R^1(-1)\bigr)\ne0.}
\tag{4}
$$

More generally, if $q\ge2$ is the order in (3), then $T_R^1(-q)$ contains a nonzero element killed by $s^{q-1}$. Thus either the surface-cone first jet is nonzero or the actual threefold cone has a nonzero tangent in one of weights $-2,\ldots,-8$. In the actual Chern-ceiling branch, the stronger full-cone HN vanishing excludes the last two weights and improves the first nontrivial order to $q\le6$, as in (20). The abstract integration alternative (19) is retained separately.

On the original smooth threefold, let $\xi_s$ be the conormal extension class of $S\subset X$. Independently of (4),

$$
\boxed{\xi_s=0\quad\Longrightarrow\quad
\ker\bigl(s:H^1(X,T_X(-2H))\longrightarrow H^1(X,T_X(-H))\bigr)\ne0.}
\tag{5}
$$

Thus either the actual surface conormal class is nonzero or the smooth threefold supplies a negative tangent source. Equation (5) does not assume stability, a Noether–Lefschetz statement, or an ample $H$.

## A finite jet detects a graded product

The following elementary lemma separates the presentation argument from its geometric application.

**Lemma.** Let $R$ be a finitely generated connected positively graded algebra, let $s\in R_1$ be a nonzerodivisor, and put $B=R/(s)$. Suppose $R$ has a homogeneous polynomial presentation, with $s$ among its degree-one variables, whose relation generators have degrees at most $N$. If there is a graded isomorphism of $\mathbf C[s]/(s^{N+1})$-algebras

$$
R/(s^{N+1})\simeq B[s]/(s^{N+1}),
\tag{6}
$$

inducing the identity on $B$, then $R\simeq B[s]$ as graded $\mathbf C[s]$-algebras.

To prove the lemma, first discard redundant polynomial variables. A minimal homogeneous generating set of $R$ containing $s$ descends, after deleting $s$, to a minimal generating set $\bar x_i$ of $B$. Indeed, a new decomposition modulo $s$ would differ from the original generator by an element of $sR$, hence would already be a decomposition in $R$.

Use (6) to choose homogeneous lifts $x_i'$ of the constant elements $\bar x_i$ in its right-hand side. They can be represented in the original polynomial ring by

$$
x_i'=x_i+sG_i,\qquad \deg G_i=\deg x_i-1.
\tag{7}
$$

This substitution is a polynomial automorphism fixing $s$: ordered by weight, its correction to $x_i$ uses only smaller-weight variables. For a degree-one variable the correction is a scalar multiple of $s$. Its inverse is obtained successively in the same order. Therefore the relation-degree bound $N$ persists in the new coordinates.

Write $P=\mathbf C[s,x_1',\ldots,x_e']$ and $R=P/I$. A homogeneous generator $F\in I$ of degree at most $N$ maps to zero in $B[s]/(s^{N+1})$. It consequently maps to zero in $B[s]$, since a nonzero polynomial divisible by $s^{N+1}$ has degree at least $N+1$. Thus $I$ is contained in the kernel of $P\twoheadrightarrow B[s]$, and there is a surjection $R\twoheadrightarrow B[s]$. Regularity of $s$ gives

$$
\operatorname{Hilb}_R(t)=\frac{\operatorname{Hilb}_B(t)}{1-t}
=\operatorname{Hilb}_{B[s]}(t).
\tag{8}
$$

The surjection is an isomorphism in every degree, proving the lemma.

## The product is excluded by its cone vertex

The [all-Chern quartic ring cutoff](quartic-ring-negative-cotangent-cutoff.md#result) supplies the actual presentation needed above: generator weights are at most four and relation weights are at most eight. Choosing $s$ as one of the degree-one coordinates preserves these bounds.

The algebra $R$ cannot be $B[s]$. Otherwise its projective scheme $Y=\operatorname{Proj}R$ would be the full projective cone over $(D,K_D)$. The chart where $s\ne0$ is $\operatorname{Spec}B$, including its vertex. For the natural cone contraction

$$
p:\operatorname{Tot}_D(K_D^{-1})\longrightarrow\operatorname{Spec}B,
\qquad E\simeq D,
\tag{9}
$$

one has $\mathcal O_E(E)=K_D^{-1}$. Adjunction gives $K_{\operatorname{Tot}(K_D^{-1})}|_E=2K_D$, so the coefficient of $E$ in the relative canonical divisor is $-2$. Equivalently, [Kollár, *Canonical Models*, Proposition 62(4), printed p. 28](https://web.math.princeton.edu/~kollar/book/chap2.pdf#page=28), gives $-r/m-1=-2$ when $\mathcal O_D(mK_D)=K_D^r$ with $m=r=1$. This computation applies to the full cone of an ample line bundle and needs no degree-one generation. Du Val singularities of $D$ do not change the coefficient at the generic point of $E$.

The vertex is therefore not canonical, whereas the ample model $Y$ has canonical singularities. This contradiction proves $R\not\simeq B[s]$.

The finite-jet lemma now shows that $R/(s^9)$ is not a trivial graded deformation of $B$. Choose the smallest $q$ for which no trivialization modulo $s^{q+1}$ exists, and choose a trivialization modulo $s^q$. The difference from the trivial lift is classified by $T_B^1(-q)$ and is nonzero. The torsor statement is [Stacks, Lemma 92.16.1(2)](https://stacks.math.columbia.edu/tag/08SM); the coefficient $s^qB$ places its class in weight $-q$. This proves (3).

## A trivial preceding jet produces a negative tangent

Suppose $q\ge2$ and there is a graded trivialization $R/(s^q)\simeq B[s]/(s^q)$. Differentiation in $s$, followed by reduction modulo $s^{q-1}$, is well-defined: the derivative of a multiple of $s^q$ vanishes in that quotient. It supplies a degree-minus-one derivation

$$
d:R\longrightarrow R/(s^{q-1}),\qquad d(s)=1.
\tag{10}
$$

Apply $R\operatorname{Hom}_R(L_R,-)$ to $0\to R(-(q-1))\xrightarrow{s^{q-1}}R\to R/(s^{q-1})\to0$. The degree-minus-one part gives

$$
\operatorname{Der}(R,R)_{-1}\longrightarrow
\operatorname{Der}(R,R/(s^{q-1}))_{-1}
\xrightarrow{\partial}T_R^1(-q)
\xrightarrow{s^{q-1}}T_R^1(-1).
\tag{11}
$$

We claim $\partial d\ne0$. If it vanished, $d$ would lift to a homogeneous derivation $D:R\to R$ of degree minus one. Then $D(s)=1$, since this is already a degree-zero equality modulo $s^{q-1}$. Positive grading makes $D$ locally nilpotent. The finite exponential projection

$$
\pi_D(a)=\sum_{j\ge0}\frac{(-s)^j}{j!}D^j(a)
\tag{12}
$$

lies in $\ker D$ and is congruent to $a$ modulo $s$. The usual Taylor expansion, or induction on degree, gives $R=(\ker D)[s]$ and $\ker D\simeq R/(s)=B$. This again contradicts the cone calculation. Hence $0\ne\partial d\in T_R^1(-q)$ is killed by $s^{q-1}$. Taking $q=2$ proves (4); taking the first nontrivial order from (3) proves the stated finite-window alternative. When that order is larger than two, truncating its preceding trivial jet also recovers the weight-minus-two class.

This proof does not require every negative derivation of $R$ to vanish. It only excludes a derivation with the slice $D(s)=1$.

## The original surface conormal class

Return to $S\subset X$, not $D\subset Y$. Set

$$
E=\Omega_X^1|_S,\qquad L=\mathcal O_S(-K_S),
\qquad V_m=H^1(X,T_X(-mH)),\qquad
C_m=H^1(X,\Omega_X^1(mH)),
\tag{13}
$$

and write $\mu_s:V_2\xrightarrow{s}V_1$ and $\nu_s:C_1\xrightarrow{s}C_2$. Because $S$ is an integral Cartier divisor in the smooth threefold, its conormal sequence is exact even at its Du Val points:

$$
0\longrightarrow L\longrightarrow E\longrightarrow\Omega_S^1
\longrightarrow0,
\qquad \xi_s\in\operatorname{Ext}_S^1(\Omega_S^1,L).
\tag{14}
$$

Here $\Omega_S^1$ denotes ordinary Kähler differentials. The smooth bundle $E$ is locally free; $\Omega_S^1$ need not be.

Strictness gives $H^0(X,T_X)=H^0(X,\Omega_X^2)=0$. Multiplication by $s$ therefore implies $H^0(X,T_X(-H))=0$. The restriction sequence for $T_X(-H)$ gives

$$
\operatorname{Hom}_S(E,L)=\ker\mu_s.
\tag{15}
$$

Applying $\operatorname{Hom}_S(-,L)$ to (14), and using $H^1(S,\mathcal O_S)=0$, gives an exact sequence

$$
0\longrightarrow\mathbf C\xi_s\longrightarrow
\operatorname{Ext}_S^1(\Omega_S^1,L)
\longrightarrow H^1(S,E^*\otimes L)\longrightarrow0.
\tag{16}
$$

The preceding map $\operatorname{Hom}_S(E,L)\to\mathbf C$ sends a homomorphism to its restriction to the conormal line. If $\xi_s=0$, this map is surjective. Equation (15) proves (5). In addition, a split (14) makes $\Omega_S^1$ a direct summand of the locally free $E$; a Du Val hypersurface then must be smooth. Thus a singular $S$ automatically has $\xi_s\ne0$.

The next segment of the same restriction sequence, together with Serre duality on $X$, gives

$$
0\longrightarrow\operatorname{coker}\mu_s
\longrightarrow H^1(S,E^*\otimes L)
\longrightarrow(\operatorname{coker}\nu_s)^*
\longrightarrow0.
\tag{17}
$$

Consequently, with $\varepsilon_s=1$ if $\xi_s\ne0$ and $\varepsilon_s=0$ otherwise,

$$
\boxed{
\dim\operatorname{Ext}_S^1(\Omega_S^1,\mathcal O_S(-K_S))
=\varepsilon_s+\dim\operatorname{coker}\mu_s
+\dim\operatorname{coker}\nu_s.
}
\tag{18}
$$

All groups in (15)–(18) are on the original smooth threefold or its actual divisor. No stability or Picard-rank hypothesis enters this count.

## The abstract highest-order alternative

The same [quartic ring cutoff](quartic-ring-negative-cotangent-cutoff.md#result) gives $T_R^2(-m)=0$ for $m\ge13$. If the first nontrivial surface-extension order is $q=7$ or $q=8$, the derivation construction produces $0\ne\partial d\in T_R^1(-q)$, and every obstruction to integrating it has weight $-nq$ with $n\ge2$. These groups vanish. The [intrinsic higher-weight integration theorem](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) therefore gives a normal canonical Gorenstein Fano fourfold containing $Y$ with normal polarization $qA$. In particular,

$$
\boxed{q\in\{7,8\}\quad\Longrightarrow\quad q^3V\le V_4,}
\tag{19}
$$

where $V_4$ is the universal anticanonical-volume bound for that Fano class. Before imposing the stronger HN vanishing below, the canonical quartic-ring extension therefore yields one of three alternatives: a nonzero first surface-cone class; an actual threefold-cone tangent of weight $-q$ for some $2\le q\le6$; or the Fano volume bound (19). The middle alternative has remaining obstruction groups and is not declared integrable.

## The actual first nontrivial order is at most six

Assume the actual Chern ceiling $0\le c=c_2(X)H\le2V+24$, as in the current low-Chern branch. The [minimum-model theorem](minimum-selector-cdv-ample-model.md#result) makes $Y$ compound Du Val, so it is a local complete intersection. The accepted [full negative tangent theorem](cdv-full-cone-negative-tangent-vanishing.md#result), valid already for $V\ge137$, then gives $T_R^1(-m)=0$ for every $m\ge7$. This statement concerns the full cone; it requires neither a finite degree-one base nor an exceptional-genus condition.

If the first nontrivial order were $q=7$ or $q=8$, the nonzero class $\partial d$ from (11) would contradict that vanishing. Hence the actual branch satisfies the sharper conclusion

$$
\boxed{
1\le q\le6;\qquad
q=1\Longrightarrow0\ne\eta_s\in T_B^1(-1),\qquad
q\ge2\Longrightarrow0\ne\partial d\in T_R^1(-q).
}
\tag{20}
$$

Thus only the first-order surface class or an actual threefold-cone tangent of weight $-2,\ldots,-6$ remains. The cases $q=7,8$ are excluded in this branch, rather than handled by a Fano bound. Equation (19) describes the broader canonical quartic-ring situation before this stronger HN hypothesis is imposed.

## Scope

Equation (3) is a nonvanishing statement for the cone of the canonical surface $D$. Equation (4) constructs a tangent of the actual threefold ring only when that surface-cone first jet is split. Equation (5) instead constructs a smooth-threefold source when the original conormal sequence is split. If $f|_S:S\to D$ contracts curves, identifying the two first-jet classes requires a separate comparison and is not used here.

A nonzero conormal class is compatible with a unique Calabi–Yau extension; the [earlier uniqueness calculation](primitive-universal-extension-obstruction.md#scope) is not a contradiction. The argument does not prove a Chern-ratio bound or a negative tangent of $R$ in the nonsplit first-order case. Its Fano conclusion is limited to (19). The new finite window records a deformation actually supplied by $X$, without assuming its first order is nontrivial.
