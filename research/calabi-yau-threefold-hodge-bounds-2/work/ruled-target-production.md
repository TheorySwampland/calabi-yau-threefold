# A rational target from the retained quartic field

Date: 2026-10-28. Starting state: `b151f8f`. Status: actual field production with a controlled added horizontal ramification term, pending separate mathematical review. The construction preserves the new jet-pencil coordinate. It does not bound the original horizontal branch, vertical coefficient height, or source extraction, and does not prove the unrestricted Hodge bound.

## Result and inherited scope

Use the retained quartic outcome of [elliptic-excess-production.md](elliptic-excess-production.md). Thus

$$
k=\mathbf C(t)\subset R\subset F=\mathbf C(X),
\qquad [F:R]=4,
\tag{1}
$$

where $t=s_1/s_0$ is the actual new general-pencil coordinate after partial deletion of the jet points. The smooth geometric generic source surface $S$ is of general type. Its complete canonical map has geometric ruled image, with a smooth $k$-model $T$, and the actual generated birational image polarization $L$ satisfies

$$
p=h^0(T,L),\qquad
\delta=L^2<2p-4,
\qquad
4\delta\le v<29V^{3/4}.
\tag{2}
$$

The inherited zero-irregularity argument still applies to this enlarged jet space. Consequently $T$ is geometrically rational; positive-genus ruling bases do not occur in this actual branch. This does not assert that $T$ is rational over $k$.

There is an actual rational subfield

$$
\boxed{
\mathbf C(t,u,z)\subset R\subset F,
\qquad [R:\mathbf C(t,u,z)]\in\{1,2\},
\qquad [F:\mathbf C(t,u,z)]\in\{4,8\}.
}
\tag{3}
$$

The construction is over $k$, so $t$ is retained as a coordinate. It is supplied by the surface MMP and explicit maps of its conic-bundle or del Pezzo endpoint, not by identifying geometric rationality with $k$-rationality. The full descent proof, exact primary references, relative branch equations, and actual-polarization comparison are in the authorized companion [ruled-rational-surface-descent.md](ruled-rational-surface-descent.md).

The conic-bundle endpoint has a further source conclusion. Write

$$
K=\mathbf C(t,u),\qquad R=K(C),
\tag{4}
$$

where $C/K$ is its actual smooth conic. Outside the already bounded case $V<256^4$, $K$ is algebraically closed in $F$. Thus the smooth projective curve $D/K$ with function field $F$ is geometrically integral and maps to $C$ with degree four. A degree-two projection $q:C\to\mathbf P^1_K$ can be chosen so that the composed degree-eight map

$$
D\xrightarrow{h}C\xrightarrow{q}\mathbf P^1_K
\tag{5}
$$

preserves all original horizontal branch values without collisions and adds exactly eight reduced ramification points on $D$, over two new geometric target values. A split conic permits a degree-one parameter instead and adds no ramification. This controls the cost of changing the actual field; it does not control the amount of branching already present in $h$.

## Why the new ruled image is geometrically rational

This is an application of [the inherited zero-irregularity lemma](low-degree-canonical-core.md#the-original-jet-surface-has-zero-irregularity) to the partial-deletion system, rather than a new general assertion about resolutions of singular divisors.

Resolve its full $U$-map by $\pi:W\to X$. The generated moving divisor $M$ is nef and big because the inherited $U$-image has dimension three. For a smooth general member $D_M\in|M|$, Kawamata–Viehweg vanishing gives

$$
H^2(W,\mathcal O_W(-M))
\simeq H^1(W,\omega_W(M))^*=0.
$$

The restriction exact sequence and $q(W)=q(X)=0$ imply $q(D_M)=0$. Resolving the pencil axis and passing to the geometric generic member preserve this result. Pullback under the generically finite canonical map injects the target's one-forms, so $q(T_{\bar k})=0$. A ruled surface with zero irregularity has rational geometric ruling base and is geometrically rational.

No statement about rational singularities of the raw jet divisor is needed. The vanishing theorem used here is the nef-big form of [Kawamata, *A generalization of Kodaira–Ramanujam's vanishing theorem*, Theorem 2](https://doi.org/10.1007/BF01456407).

## A descended rational field with the same pencil coordinate

The companion applies the surface MMP over the actual $k=\mathbf C(t)$. Its conic-bundle base is a genus-zero curve over $k$, hence is $\mathbf P^1_k$ by Tsen's theorem. The conic over $K=k(u)$ can remain nonsplit. Its anticanonical plane model nevertheless has a degree-two projection defined over $K$, giving (3).

For a del Pezzo endpoint, the corresponding explicit anticanonical double-cover or point-projection constructions give degree at most two to a rational surface over $k$. Rational points are obtained over $k$ using the rationally connected family theorem, with the exact low-degree cases justified in the companion. In particular, no finite extension of $k$ is introduced.

The relative double-cover equations have bounded degree in the surface variables in the del Pezzo case, and degree two in the final fibre variable in the conic case. Their coefficients as rational functions of $t$ remain unbounded. Thus (3) is stronger than a rational-degree assertion which forgets the chosen pencil, but it is not a bounded global presentation of $X$.

If $R/\mathbf C(t,u,z)$ is quadratic, its involution acts on $R$. It need not extend to $F$. One cannot apply the source finite-group packing theorem to this involution. The source involution in the next argument is a different, actual automorphism of $F$.

## Connectedness of the actual source curve

Assume the surface endpoint is a conic bundle and use (4). Let $K_1$ be the algebraic closure of $K$ in $F$, and put $a=[K_1:K]$. Since $R/K$ is regular, $R$ and $K_1$ are linearly disjoint over $K$. Therefore

$$
[RK_1:R]=a,\qquad a\mid4.
\tag{6}
$$

There is also a geometric description. The map from a resolution of $S$ to the ruling base $\mathbf P^1_k$ has Stein factor a smooth projective curve $B/k$ with $k(B)=K_1$. Its geometric irregularity is zero because $q(S)=0$. Since $S$ is geometrically integral over $k$, so is $B$; Tsen's theorem therefore gives $B\simeq\mathbf P^1_k$. In particular, $K_1=k(w)$ for an actual rational parameter $w$, with $u$ a rational function of $w$ of degree $a$.

If $a=4$, then $F=RK_1$, which is the function field of a conic over $k(w)$. Over $\bar k$, the surface $S$ would consequently be ruled, contradicting $v>0$ and its general-type conclusion.

If $a=2$, then

$$
[F:RK_1]=2.
$$

This gives an involution of $F$ fixing $R$. Since $R$ is the actual global canonical field, this involution fixes every ratio in the actual adjoint space $A$. The inherited finite-subgroup packing theorem applies. Its point-count adjustment for this partial-deletion system was already proved in [elliptic-excess-production.md](elliptic-excess-production.md#the-quadratic-outcome-is-bounded), and gives $V<256^4$; that argument needs only an involution fixing all ratios, not equality of its fixed field with $R$.

Thus

$$
\boxed{
V\ge256^4\quad\Longrightarrow\quad a=1.
}
\tag{7}
$$

In characteristic zero this says that $F/K$ is regular. The smooth projective curve $D/K$ is then geometrically integral. Its degree-four map to $C$ is the actual field inclusion $R\subset F$, rather than a newly chosen curve cover.

The same packing argument gives a stronger field statement in this range: $F/R$ has no proper intermediate field. Indeed any $R\subsetneq I\subsetneq F$ would have $[F:I]=2$ and would supply an involution fixing every ratio in $A$. Thus the retained quartic extension is primitive over the actual $K$.

## A projection with controlled added branch

Let $\mathcal B\subset C_{\bar K}$ be the finite original branch set of $h:D\to C$. One may enlarge it by any finite Galois-invariant set of points whose images are to be tracked, such as the horizontal centres of finitely many specified source-exceptional valuations.

Embed $C$ in $\mathbf P^2_K$ by its anticanonical system. Choose a projection centre $P\in\mathbf P^2(K)$ outside

* the conic itself;
* the tangent lines at the points of $\mathcal B$;
* every secant line joining two distinct points of $\mathcal B$.

This is a nonempty Zariski open condition defined over $K$. The field $K$ is infinite, so such a $K$-point exists. Projection from $P$ gives an actual finite degree-two morphism $q:C\to\mathbf P^1_K$. Its two geometric ramification points are distinct, avoid $\mathcal B$, and have target values different from every $q(b)$ with $b\in\mathcal B$. The map $q$ is injective on $\mathcal B$.

The ramification divisor identity is

$$
\boxed{
\operatorname{Ram}(q\circ h)
=\operatorname{Ram}(h)+h^*\operatorname{Ram}(q).
}
\tag{8}
$$

Since $\deg\operatorname{Ram}(q)=2$ and $h$ has degree four,

$$
\boxed{\deg h^*\operatorname{Ram}(q)=8.}
\tag{9}
$$

By the choice of $P$, the pullback in (9) is reduced and disjoint from the old ramification divisor. Over each of the two new geometric branch values there are four simple ramification points, so the local permutation on eight sheets has cycle type $2^4$. Every original branch value is transported without collision, with its original ramification indices and four additional unramified sheets.

For example, if $g=g(D)$, Riemann–Hurwitz gives

$$
\deg\operatorname{Ram}(h)=2g+6,
\qquad
\deg\operatorname{Ram}(q\circ h)=2g+14.
\tag{10}
$$

The difference is uniformly eight; $g$ is not bounded by this operation. The assertion is valid over $K$, and all these maps and avoidance conditions spread over a nonempty open subset of a rational surface with function field $K$. The omitted vertical divisors are not quantitatively controlled.

The genus still remembers the actual source polarization. If $a=L\cdot G$ for the geometric conic fibre $G$, restriction of $K_S=h^*L+Z$ to $D$ gives

$$
2g-2=4a+\deg Z_D,
\qquad g\ge2a+1.
\tag{10a}
$$

The conic projection adds a fixed ramification term to this existing quantity; it does not replace the positive fixed-part term $\deg Z_D$ by zero.

## The exact norm-boundary change

The source data can be tracked before asserting any new global pair theorem. On the generic conic let

$$
\Delta_C=\frac14h_*\operatorname{Ram}(h),
\qquad
\zeta_C=\frac14h_*Z_D,
\qquad
\Lambda_C=\Delta_C-\zeta_C,
\tag{11}
$$

where $Z_D\ge0$ is the restriction of the actual canonical fixed part in $K_S=h^*L+Z$. The generic conic avoids the finitely many centres of the surface MMP contractions, so this restriction retains the original $L$ and fixed-part data. The norm canonical relation is

$$
K_C+\Lambda_C\sim_{\mathbf Q}L|_C.
\tag{12}
$$

The boundary associated to the same fixed divisor after replacing $R$ by $K(z)$ is

$$
\begin{aligned}
\Lambda_{\mathbf P^1}
&=\frac18(qh)_*\operatorname{Ram}(qh)
-\frac18(qh)_*Z_D\\
&=\Delta_q+\frac12q_*\Lambda_C,
\end{aligned}
\qquad
\Delta_q=\frac12q_*\operatorname{Ram}(q).
\tag{13}
$$

Consequently

$$
K_{\mathbf P^1}+\Lambda_{\mathbf P^1}
\sim_{\mathbf Q}\frac12q_*(L|_C).
\tag{14}
$$

At a ramified geometric point with old coefficient $\lambda$, the new coefficient is $(1+\lambda)/2$. At an unramified pair with coefficients $\lambda_1,\lambda_2$, it is $(\lambda_1+\lambda_2)/2$. These are coefficient identities, not only numerical equivalences.

Choose the projection in the preceding section to separate and avoid the whole finite support of $\Lambda_C$ as well. Every old nonzero coefficient then becomes $\lambda/2$ at its distinct new image, and the two fresh branch coefficients are $1/2$. In particular,

$$
\boxed{
\Lambda_C\text{ has a negative coefficient}
\quad\Longrightarrow\quad
\Lambda_{\mathbf P^1}\text{ still has a negative coefficient}
}
\tag{15}
$$

for this generic controlled projection. Thus producing the rational field does not silently solve the effectivity problem. The same choice can keep specified horizontal extraction centres unramified and distinct, so it does not erase those centres either.

There is a precise possible repair operation with an additional hypothesis. Suppose all negative support of $\Lambda_C$ is contained in a reduced $K$-divisor $E$ of degree two and its coefficients are at least $-1$. Every such $E$ is an anticanonical divisor on the conic. Its secant line has a $K$-defined pole under the conic's polarity, and projection from this pole has ramification divisor exactly $E$. Formula (13) then proves

$$
\Lambda_{\mathbf P^1}\ge0.
\tag{16}
$$

Since the old norm coefficients are at most $3/4$, the resulting generic pair is $1/8$-lc. This is an actual choice of lower field under the displayed support condition. Neither that degree-two support condition nor its coefficient lower bound is established for every retained source, and (16) controls no missing vertical divisor.

## What is preserved and what remains missing

The new target field is rational with the actual $t$ coordinate, the original quartic extension is retained as an intermediate field, and in the conic endpoint the added horizontal ramification is exactly controlled. The companion additionally proves that odd $L$-degree on a conic fibre splits that conic, and gives a degree-$a$ construction from the actual generic canonical sections when $a=L\cdot G$ and $p>a+1$. None of these arguments assumes a geometric-fibre polarization descends: $L$ is the one already defined over $k$ by the actual canonical image.

The unresolved source condition has several precise forms. The original ramification and fixed-part support in (11) can be large. Coefficient height in $t$ and the vertical complement of the spread-out conic model are not bounded. A $k$-linear combination of generic canonical sections may involve arbitrarily complicated rational functions of $t$, so it need not arise from a bounded constant-coefficient subsystem of the original global $A$. A proper quadratic lower field also cannot contain every ratio generating $R$.

Finally, pushing a rigid global divisor to a lower finite field does not by itself preserve its section-ring dimension. Thus a generic relation such as (14) cannot be substituted into the existing global marked-pair program without producing the required global effectivity, rigidity, and source-extraction control on the chosen models. The new bounded-degree field and the controlled added term (9) leave those requirements visible rather than replacing them with a rationality assumption.
