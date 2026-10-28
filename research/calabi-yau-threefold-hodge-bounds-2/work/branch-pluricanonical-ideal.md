# The pluricanonical ideal of a normal closure

Date: 2026-10-28. Status: new general deduction and a proved local obstruction, pending separate mathematical review. A bounded field degree gives a fixed pluricanonical power detecting every noncanonical center of the source-normalized closure. It does not bound the colength of the resulting ideal, even for actual normal closures of finite smooth maps with uniformly controlled reduced branch thresholds.

## Exact ideal

Let $X$ be a smooth complex variety, let $L/\mathbf C(X)$ be a finite Galois extension with group $H$ and degree $d$, and let $q:Z\to X$ be its normalization. Put

$$
\Delta=\sum_D\left(1-\frac1{r_D}\right)D,
\tag{1}
$$

where $D$ runs over the divisorial branch components and $r_D$ is their inertia order. Let $\mu:Y\to Z$ be a smooth $H$-equivariant resolution and put $h=q\mu$. For any divisorial valuation $v$ over $X$, let $r(v)$ be the common ramification index of its extensions to $L$. In particular, $r(v)$ divides $d$.

**Theorem.** There is a coherent integrally closed ideal $\mathcal I_m\subseteq\mathcal O_X$ such that

$$
\boxed{
\bigl(h_*\omega_Y^{\otimes m}\bigr)^H
=\omega_X^{\otimes m}(\lfloor m\Delta\rfloor)\otimes\mathcal I_m.
}
\tag{2}
$$

For a local regular function $g$, its exact valuative condition is

$$
\boxed{
g\in\mathcal I_m
\quad\Longleftrightarrow\quad
v(g)\ge v(\lfloor m\Delta\rfloor)-mA_X(v)
+\left\lceil\frac m{r(v)}\right\rceil
\quad\text{for every }v.
}
\tag{3}
$$

The valuations in (3) are those centered in the open set on which the section is considered. When $d\mid m$, the formula becomes

$$
\boxed{
g\in\mathcal I_m
\quad\Longleftrightarrow\quad
v(g)\ge m\left(\frac1{r(v)}-A_{X,\Delta}(v)\right)
\quad\text{for every }v.
}
\tag{4}
$$

For these divisible powers:

* $\mathcal I_m$ is the unit ideal exactly where all points of $Z$ above the given open set are canonical.
* Its support satisfies $\operatorname{Supp}(\mathcal O_X/\mathcal I_m)=q(\operatorname{NCan}(Z))$, with the reduced support on either side. In particular, this support has codimension at least two.
* The ideals form a multiplicative system: $\mathcal I_m\mathcal I_{m'}\subseteq\mathcal I_{m+m'}$ if $d\mid m,m'$.
* There are multiplier-ideal inclusions

$$
\boxed{\mathcal J(X,m\Delta)\subseteq\mathcal I_m\subseteq\mathcal J(X,\Delta).}
\tag{5}
$$

The equality $\mathcal I_1=\mathcal O_X$ always holds, even when $Z$ is noncanonical. Thus ordinary invariant canonical forms do not detect the defect measured by a sufficiently divisible pluricanonical power.

## Proof of the valuative formula

The finite ramification formula gives

$$
K_Z=q^*(K_X+\Delta).
\tag{6}
$$

Consequently $dK_Z$ is Cartier. This conclusion concerns the index; it does not assert that $Z$ is canonical.

Choose a nowhere-zero local volume form $\Omega_X$ and write an invariant rational $m$-pluriform upstairs as the pullback of $a\Omega_X^m$ with $a\in\mathbf C(X)$. If $w$ extends the primitive valuation $v$ and has ramification index $r=r(v)$, then

$$
\operatorname{ord}_w h^*(a\Omega_X^m)
=r v(a)+m\bigl(rA_X(v)-1\bigr).
\tag{7}
$$

Indeed, a volume form acquires order $A_X(v)-1$ on a model representing $v$; pullback multiplies this order by $r$ and adds the different exponent $r-1$. A pluriform regular on a smooth resolution remains regular after any further smooth birational modification. Thus its regularity is equivalent to nonnegativity of (7) at every divisorial $w$.

At a prime divisor $D$ of $X$, $A_X(D)=1$, so (7) gives precisely the allowed pole order $\lfloor m(1-1/r_D)\rfloor$. This is also the local orbifold pluriform calculation in [Campana–Păun, §1.1](https://www.numdam.org/item/10.5802/aif.2945.pdf). Therefore the reflexive hull of the left side of (2) is $\omega_X^{\otimes m}(\lfloor m\Delta\rfloor)$. The left side is coherent and torsion free: proper pushforward gives coherence, and taking finite-group invariants is a direct-summand operation in characteristic zero. Twisting by this line bundle defines the coherent ideal $\mathcal I_m$.

Locally write $a=g/s_m$, where $s_m$ is a defining equation of the Cartier divisor $\lfloor m\Delta\rfloor$. Substitution in (7) gives

$$
v(g)-v(\lfloor m\Delta\rfloor)+mA_X(v)\ge\frac m{r(v)}.
$$

The left side is integral, proving (3). If $d\mid m$, both $m\Delta$ and $m/r(v)$ are integral and (4) follows. The intersection of these valuation ideals is integrally closed. For divisible powers the inequalities are linear in $m$, which proves multiplicativity.

For $m=1$, $\lfloor\Delta\rfloor=0$ and $\lceil1/r(v)\rceil=1$. The right side of (3) is $1-A_X(v)\le0$ because $X$ is smooth. Hence every regular function lies in $\mathcal I_1$.

## Detection of noncanonical center

For an extension $w$ of $v$, the finite-cover discrepancy identity associated with (6) is

$$
A_Z(w)=r(v)A_{X,\Delta}(v).
\tag{8}
$$

A valuation exceptional over $Z$ restricts to one whose center on $X$ has codimension at least two, and conversely; finiteness preserves the dimension of centers. At the divisors already on $Z$, (8) equals one.

Thus $Z$ is canonical over an open set precisely when

$$
A_{X,\Delta}(v)\ge\frac1{r(v)}
\tag{9}
$$

for all relevant valuations. By (4), this is exactly the condition that the constant function $1$ belongs to $\mathcal I_m$. This proves both the canonicality criterion and the support statement.

One can see the same statement directly on the normalization. Since $mK_Z$ is Cartier for $d\mid m$, let

$$
\mathcal C_m=
\mu_*\mathcal O_Y\!\left(m(K_Y-\mu^*K_Z)\right)
\subseteq\mathcal O_Z.
\tag{10}
$$

The negative discrepancy divisors impose its vanishing conditions, while positive exceptional divisors do not create poles on normal $Z$. Projection and invariants give

$$
\mathcal I_m=(q_*\mathcal C_m)^H.
\tag{11}
$$

If a negative discrepancy occurs, the constant section fails the required order at that valuation. Averaging cannot restore it. This is why a noncanonical center is still visible in the invariant sheaf.

The distinction from klt is exact: klt of $Z$ requires the left side of (8) to be positive, whereas canonicality requires it to be at least one for exceptional valuations. Without a Gorenstein hypothesis these conditions need not agree.

## Comparison with multiplier ideals

Use the valuative definition

$$
g\in\mathcal J(X,c\Delta)
\quad\Longleftrightarrow\quad
v(g)+A_X(v)>c\,v(\Delta)
\quad\text{for every }v,
\tag{12}
$$

as in [Mustaţă, *IMPANGA lecture notes on log canonical thresholds*, §1.4, equation (10), p. 13](https://www.impan.pl/~pragacz/mustata1.pdf).

Suppose $d\mid m$. If $g\in\mathcal J(X,m\Delta)$, integrality gives

$$
v(g)\ge m v(\Delta)-A_X(v)+1.
$$

This is at least the right side of (4), because

$$
(m-1)A_X(v)+1-\frac m{r(v)}\ge0.
$$

This proves the first inclusion in (5). For the second, put $b=v(\Delta)-A_X(v)$. If $b<0$, regularity of $g$ already gives $v(g)>b$. If $b\ge0$, (4), $m\ge1$, and $m/r(v)\ge1$ give

$$
v(g)\ge mb+\frac m{r(v)}\ge b+1>b.
$$

Equation (12) proves the second inclusion.

In particular, the ordinary multiplier ideal $\mathcal J(X,\Delta)$ may be the unit ideal while $\mathcal I_m$ is proper: the latter also detects klt but noncanonical singularities of $Z$. The precise correction is the ramification-dependent term $1/r(v)$ in (4).

## A common detection exponent for bounded degree

Now assume $X$ is a strict smooth projective Calabi–Yau threefold, set $F=\mathbf C(X)$, and let $K\subset F$ have finite degree $e\le M$. Let $L/K$ be the actual normal closure, with

$$
G=\operatorname{Gal}(L/K),\qquad H=\operatorname{Gal}(L/F).
$$

The action on the $e$ embeddings of $F$ is faithful. Its point stabilizer $H$ embeds into $S_{e-1}$, so

$$
d=|H|\mid(e-1)!\mid(M-1)!.
\tag{13}
$$

Set $N=(M-1)!$. Then the single sheaf

$$
\boxed{
\bigl(h_*\omega_Y^{\otimes N}\bigr)^H
=\mathcal O_X(N\Delta)\otimes\mathcal I_N
}
\tag{14}
$$

detects every noncanonical center of $Z$. Its global sections give exactly

$$
H^0(Y,NK_Y)^H
=H^0\!\left(X,\mathcal O_X(N\Delta)\otimes\mathcal I_N\right).
\tag{15}
$$

The degree bound controls this exponent and the possible inertia denominators. Formula (4) still contains $v(\Delta)-A_X(v)$, which depends on branch singularities at exceptional valuations. The following local theorem shows that its effect cannot be bounded using degree and a reduced-branch threshold alone.

## Unbounded colength at fixed degree

**Local obstruction theorem.** There is a family of finite degree-four maps between smooth threefolds whose actual normal closures have intermediate stabilizer $H\simeq S_3$, uniformly bounded reduced-branch threshold $\operatorname{lct}(B)\ge1/6$, and unbounded transverse colength of $\mathcal I_6$ along a smooth curve. The stabilizer is self-normalizing in the total group $S_4$.

The theorem is local. It does not produce projective strict Calabi–Yau threefolds or maps of minimum rationally connected degree.

For the proof, first work with surfaces and let $a\ge4$ satisfy $a\equiv1\pmod3$. Consider the finite smooth-source map

$$
f_a:\mathbf A^2_{u,v}\longrightarrow\mathbf A^2_{u,s},
\qquad s=v^4+u^a v.
\tag{16}
$$

Its field degree is four: $T^4+u^aT-s$ is irreducible over $\mathbf C(u,s)$, equivalently the rational function $v^4+u^av$ has degree four over $\mathbf C(u)$. Let $L_a$ be its splitting field. Over $F_a=\mathbf C(u,v)$, the other three roots satisfy

$$
Q_a(T)=T^3+vT^2+v^2T+v^3+u^a.
\tag{17}
$$

Thus $L_a/F_a$ is exactly the Galois closure extension relevant to this intermediate source, not an independently chosen cyclic cover.

For fixed $u\ne0$, the polynomial map $v\mapsto v^4+u^av$ has three simple critical points, whose critical values are distinct. Loops around these values act by transpositions. The cover is connected, so its monodromy is a transitive group generated by transpositions, hence $S_4$. This monodromy sits in that of (16), proving that the total group is $S_4$ and the point stabilizer is $H=S_3$. A point stabilizer in $S_4$ is self-normalizing.

The cubic discriminant is

$$
\operatorname{disc}(Q_a)
=-\left(16v^6+40u^av^3+27u^{2a}\right).
\tag{18}
$$

The polynomial in parentheses is reduced: it is a nonzero constant times

$$
(v^3-\alpha u^a)(v^3-\beta u^a)
$$

for distinct nonzero constants $\alpha,\beta$. Since $\gcd(3,a)=1$, each factor is an irreducible plane branch. Both branches are smooth away from the origin, and their only intersection is the origin.

At a generic point of either branch, $Q_a$ has exactly one double root and a distinct third root. Its splitting field therefore has inertia two there. Away from the discriminant it is étale. Consequently the source branch divisor and its coefficient are exactly

$$
B_a=\{16v^6+40u^av^3+27u^{2a}=0\},
\qquad \Delta_a=\tfrac12B_a.
\tag{19}
$$

The normalization is smooth away from the origin: locally along a smooth discriminant branch, the double-root splitting is a square-root cover of a smooth local parameter, with only additional étale factors. Therefore $\mathcal I_6$ is the unit ideal off the origin.

Let $\nu_a$ be the primitive monomial valuation with

$$
\nu_a(u)=3,\qquad \nu_a(v)=a.
$$

Its log discrepancy on the smooth surface is $A(\nu_a)=a+3$. This is the usual toric calculation: the order of $du\wedge dv$ along the corresponding primitive ray is $a+3-1$. Each term of the branch equation has weight $6a$, so

$$
\nu_a(B_a)=6a,
\qquad
A_{\mathbf A^2,\Delta_a}(\nu_a)=3-2a.
\tag{20}
$$

Write $r_a=r(\nu_a)$. Since $r_a\mid6$, the exact condition (4) at $m=6$ imposes

$$
\nu_a(g)\ge6\left(\frac1{r_a}-(3-2a)\right)
=12a-18+\frac6{r_a}
\ge12a-17.
\tag{21}
$$

In the completed local ring $R=\mathbf C[[u,v]]$, therefore,

$$
\mathcal I_6R\subseteq\{g\in R:\nu_a(g)\ge12a-17\}.
\tag{22}
$$

The monomials $1,u,\ldots,u^{4a-6}$ have distinct weighted orders strictly smaller than $12a-17$. Every nonzero linear combination of them also has weighted order smaller than this bound. Their classes are consequently linearly independent modulo $\mathcal I_6R$, giving

$$
\boxed{\operatorname{length}(R/\mathcal I_6R)\ge4a-5\longrightarrow\infty.}
\tag{23}
$$

The length is finite because the ideal is coherent, proper by (21), and supported only at the origin. Notice also that the ordinary multiplicity of $B_a$ is exactly six for every $a\ge4$. The general multiplicity bound for thresholds, [Mustaţă, Property 1.18](https://www.impan.pl/~pragacz/mustata1.pdf), gives $\operatorname{lct}(\mathbf A^2,B_a)\ge1/6$ uniformly. This does not make the half-branch pair klt: (20) has negative log discrepancy.

Finally, take the product of (16) with the identity on $\mathbf A^1_t$. The source and target are smooth threefolds, the degree and groups are unchanged, and the defect is supported on the curve $\{u=v=0\}$. At its generic point the identical argument works over $\mathbf C(t)$ and gives transverse colength at least $4a-5$. This proves the theorem.

## An isolated noncanonical center

The construction also gives an isolated center in dimension three, with finite point-colength tending to infinity. Keep $a\ge4$, $a\equiv1\pmod3$, and put

$$
g_a(u,t)=u^a+t^a.
$$

Consider

$$
f_a:\mathbf A^3_{u,t,v}\longrightarrow\mathbf A^3_{u,t,s},
\qquad s=v^4+g_a(u,t)v.
\tag{24}
$$

The degree is four. The same simple-critical-value argument, now on a slice where $g_a\ne0$, gives total monodromy $S_4$ and self-normalizing intermediate stabilizer $H=S_3$. The residual cubic has discriminant

$$
-\left(16v^6+40g_av^3+27g_a^2\right).
$$

Its two factors $v^3-\alpha g_a$ and $v^3-\beta g_a$ are distinct and reduced. They are irreducible because $g_a$ has simple linear factors and hence is not a cube in $\mathbf C(u,t)$. As before, generic inertia is two, so

$$
B_a=\{16v^6+40g_av^3+27g_a^2=0\},
\qquad \Delta_a=\tfrac12B_a.
\tag{25}
$$

We first prove that the source-normalized closure is canonical away from the origin. Let $r_1,r_2,r_3,r_4$ be the ordered roots, and write $e_i$ for their elementary symmetric functions. Its ordered-root scheme is

$$
e_1=0,\qquad e_2=0,\qquad e_3=-g_a,
\qquad e_4=-s.
\tag{26}
$$

This scheme is finite flat of rank $24$ over $\mathbf C[u,t,s]$: adjoin the first root of the monic quartic, then a root of the remaining monic cubic, then a root of the remaining monic quadratic; the last root is determined by their sum. The successive free ranks are $4,3,2$. Generic monodromy $S_4$ makes the generic algebra a field. Flatness then embeds the full algebra in that field, so the scheme is integral.

Eliminate $r_4$ using $e_1=0$, and eliminate $s$ using $e_4=-s$. The scheme is the three-dimensional complete intersection in $\mathbf A^5_{u,t,r_1,r_2,r_3}$ defined by

$$
Q(r)=0,\qquad C(r)+g_a(u,t)=0,
\tag{27}
$$

where $Q=e_2$ is a nondegenerate quadratic form and $C=e_3$ is cubic on the three-dimensional hyperplane $e_1=0$. Explicitly, $Q$ is the negative of $r_1^2+r_2^2+r_3^2+r_1r_2+r_1r_3+r_2r_3$.

If $dg_a\ne0$, the second equation has a nonzero derivative in a base direction. Its gradient is independent of that of $Q$ unless all roots vanish. At a point with all roots zero, $g_a=0$ and $dg_a\ne0$, use $g_a$ as one base coordinate and eliminate it from the second equation. The resulting germ is

$$
\{Q=0\}\times\text{a smooth curve}.
\tag{28}
$$

The surface $Q=0$ is an ordinary quadratic cone. Blowing up its vertex resolves it crepantly: the ambient discrepancy is two and the quadratic equation has multiplicity two. Hence (28) is canonical.

The equation $dg_a=0$ forces $u=t=0$. At such a point the root polynomial is $T^4-s$. If not all roots vanish, then $s\ne0$, all roots are distinct, and the ordered-root cover is étale over its smooth target. It is therefore smooth there. These observations also show that the singular locus of (27) is exactly

$$
\{r_1=r_2=r_3=r_4=0,\ g_a=0\},
$$

which has dimension one. The integral complete intersection is Cohen–Macaulay and regular in codimension one, hence normal. It is consequently the actual normal closure, not merely a nonnormal splitting model. Its quotient by the point stabilizer is the smooth intermediate source of (24), and it is canonical outside the single point with $u=t=r_1=r_2=r_3=r_4=0$.

Now take the primitive monomial valuation on the intermediate source with weights

$$
\nu_a(u)=3,\qquad \nu_a(t)=3,\qquad\nu_a(v)=a.
$$

It satisfies

$$
A_X(\nu_a)=a+6,
\qquad\nu_a(B_a)=6a,
\qquad A_{X,\Delta_a}(\nu_a)=6-2a.
\tag{29}
$$

For $m=6$, equation (4) therefore forces

$$
\nu_a(h)\ge12a-36+\frac6{r(\nu_a)}\ge12a-35
\qquad(h\in\mathcal I_6).
\tag{30}
$$

This makes $\mathcal I_6$ proper at the origin; the canonicality proved above makes its support exactly that point. Thus its colength in $R=\mathbf C[[u,t,v]]$ is finite. Every nonzero polynomial in $u,t$ of total degree at most $4a-12$ has weighted order at most $12a-36$, so its class remains nonzero modulo $\mathcal I_6R$. Counting these monomials gives the stronger estimate

$$
\boxed{
\operatorname{length}(R/\mathcal I_6R)
\ge\binom{4a-10}{2}
\ge4a-11
\longrightarrow\infty.
}
\tag{31}
$$

The ordinary multiplicity of $B_a$ is six at the origin and at most two elsewhere, so $\operatorname{lct}(B_a)\ge1/6$ remains uniform. This proves an isolated-center version of the local obstruction theorem, retaining actual normal closure, fixed degree, smooth intermediate source and target, and self-normalizing $S_3$ stabilizer. Its scope remains local and does not supply a projective Calabi–Yau or minimum-degree counterexample.

## Consequence and limit

For an actual normal closure of bounded degree, noncanonicality is visible at the common power (14), and cannot be removed merely by taking invariant sections. But even actual smooth finite maps of fixed degree, a uniform reduced-branch threshold, and a self-normalizing intermediate subgroup do not bound the local colength of the required pluricanonical correction. This failure occurs both transversely to a curve and at an isolated point.

The self-normalizing property means that a descent argument using only $N_G(H)/H$ has no nontrivial automorphism to use in this family. It does not rule out a different global descent mechanism. The affine sources here are rational, so these maps do not satisfy a global minimum-degree condition among rationally connected targets.

No equality between this ideal colength and an invariant Hodge contribution is asserted. The result prevents replacing the codimension-two or codimension-three correction by a degree-only bound without a further geometric argument. Global projective Calabi–Yau structure, a minimum-degree condition, or an independent control of the relevant valuations would have to supply that argument. The unrestricted Hodge-number bound remains unresolved.
