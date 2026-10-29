# Selecting the actual scroll target from one nef root

Date: 2026-10-28. Active baseline: `f74f431`. Status: one new compatible-target construction and an original-field consequence, pending separate mathematical review. The supplied target may be any smooth geometrically rational surface. The exact canonical algebra and nefness of one actual Frobenius root are genuine hypotheses; no replacement of an arbitrary singular image by such a target is assumed.

## Result and supplied geometry

Let $k=\mathbf C(t)$ and retain an actual resolved complete canonical map

$$
h:S\longrightarrow T,
\qquad K_S=h^*L+Z,
\qquad Z\ge0,
\qquad [F:R]=4,
\quad F=k(S),\ R=k(T).
\tag{1}
$$

Assume $T$ is smooth and geometrically rational, $L$ is generated, nef and big and defines a birational map to the actual complete canonical image, $q(S_{\bar k})=0$, and

$$
p=h^0(T,L)=p_g(S)\ge30,
\qquad h_*Z=0.
\tag{2}
$$

The last condition is on this actual smooth target. If only the intrinsic $P_0=0$ on a singular image is supplied, it does not automatically give (2) on its smooth resolution.

The accepted exact Frobenius theorem gives the normal finite Stein algebra and, geometrically, its actual line summands

$$
\mathcal A_{\bar k}
=\mathcal O_T\oplus\mathcal O_T(-U)
\oplus\mathcal O_T(-V)\oplus\mathcal O_T(-U-V),
\qquad U+V=L-K_T.
\tag{3}
$$

The two middle lines are the isotropic directions of its intrinsic binary form. They are not an independently chosen splitting. Assume that **at least one of $U,V$ is nef**, and label it $U$.

**Theorem.** One of the original cross-multiplication coefficients

$$
\gamma_1\in H^0(T,2U-V),
\qquad \gamma_2\in H^0(T,2V-U)
$$

vanishes. Consequently there is an actual intermediate field over the original $k$,

$$
\boxed{R\subset K\subset F,
\qquad [K:R]=[F:K]=2.}
\tag{4}
$$

In the retained Calabi–Yau jet scope this gives the inherited bound $H^3<256^4$ and hence source Hodge boundedness.

The construction behind the theorem is stronger than a rational-surface minimal-model choice. If both coefficients were nonzero, the actual root system would produce a rational ruling with $L$-degree one. Contracting only $L$-null $(-1)$-curves in its fibres then produces a genuine Hirzebruch target with exactly the same complete section frame. The finite canonical source transports crepantly. No positive-$L$-degree contraction or scalar absorption is used.

## The exact root identities

Work first over $\bar k$. From connectedness, regularity and completeness in (1)–(3),

$$
H^0(-U)=H^1(-U)=H^0(K_T+U)=0,
$$

and the same holds for $V$. Thus $\chi(-U)=\chi(-V)=0$. Riemann–Roch on the rational surface gives

$$
U(U+K_T)=V(V+K_T)=-2.
$$

Using $L=U+V+K_T$ and $\chi(L)=p$ gives

$$
\boxed{UV=p+1,\qquad LU=LV=p-1.}
\tag{5}
$$

Here $H^1(T,L)=0$ follows either from the accepted image theorem or directly from finite pushforward and $H^1(Y,K_Y)=0$ for the exact canonical Stein source $Y$.

Suppose both actual coefficients are nonzero. Since $U$ is nef and $2U-V$ is effective,

$$
\boxed{U^2\ge\frac{p+1}{2}>4.}
\tag{6}
$$

Also $H^2(T,U)=H^0(K_T-U)=0$, because $(K_T-U)U=-2U^2-2<0$ and $U$ is nef. Therefore Riemann–Roch and (5) give

$$
h^0(T,U)\ge U^2+2.
\tag{7}
$$

## The nef root produces a scroll ruling

The inequalities (6)–(7) force $|U|$ to be generated and birational onto a surface of minimal degree. Here is a direct proof retaining possible initial fixed curves and base points.

Write $|U|=D+|M|$ and resolve the base points of the movable system. On a smooth surface a movable divisor is nef. If its image were a curve, its Stein base would be $\mathbf P^1$ because the surface is rational. Write its free moving class as $aF$, with $F$ a connected fibre. Then $a\ge h^0(U)-1$, while the big nef pullback of $U$ has positive integral intersection with $F$. It follows that

$$
U^2\ge U M\ge a\ge h^0(U)-1\ge U^2+1,
$$

a contradiction.

If the image is a surface, let $\widetilde M$ be the free moving class. The nondegenerate image degree gives

$$
U^2\ge M^2\ge\widetilde M^2
\ge h^0(U)-2\ge U^2.
$$

All inequalities are equalities. There are no base points, the map has degree one, and its image has minimal degree. Moreover $(U+M)D=0$; nefness gives $UD=MD=0$, hence $D^2=0$. The Hodge index theorem for big $U$ forces $D=0$.

The primary minimal-degree classification is [Eisenbud–Green–Hulek–Popescu, *Small Schemes and Varieties of Minimal Degree*, Theorem 0.1](https://arxiv.org/pdf/math/0404517#page=2). Since $U^2>4$, the plane, quadric and Veronese cases are excluded. The image is a rational normal scroll, possibly a cone. A smooth resolution of a normal surface factors through its minimal resolution, so in the cone case as well there is a birational morphism from $T$ to a Hirzebruch surface carrying the scroll hyperplane class.

Its ruling therefore gives an actual rational fibration

$$
f:T\longrightarrow\mathbf P^1,
\qquad UF=1,
\qquad K_TF=-2
$$

for a smooth general fibre $F$. Bigness and nefness give $LF\ge1$. On the other hand, effectiveness of $2U-V$ gives $VF\le2$. Since $LF=VF-1$, necessarily

$$
\boxed{VF=2,\qquad LF=1.}
\tag{8}
$$

This fibration is produced by the actual root. No nefness of $V$ is used.

## Every reducible fibre has a permissible contraction

Write a reducible fibre as $D_f=\sum_i m_iC_i$. Its components are smooth rational curves with negative self-intersection: the fibration just constructed is a blowup of a ruled surface. Equation (8) and nefness of $L$ imply that exactly one component has positive $L$-degree. That component has multiplicity one and $L$-degree one.

There must be an $L$-null $(-1)$-component. Otherwise every $(-1)$-component would be the unique positive component. All other components would have square at most $-2$, so adjunction would give

$$
K_TD_f=\sum_i m_i(-2-C_i^2)\ge-1,
$$

contrary to $K_TD_f=-2$.

Contract such an $L$-null $(-1)$-curve. The ruling factors through the smooth contraction, and $L$ descends as a Cartier class with the same global sections, generation, nefness and square. Repeat. The process terminates because the Picard number decreases, and the endpoint has no reducible fibre. It is a Hirzebruch surface $T'$ with

$$
\beta:T\longrightarrow T',\qquad
L=\beta^*L',\qquad
H^0(T',L')=H^0(T,L),\qquad L'F'=1.
\tag{9}
$$

Thus the actual complete image and its frame are unchanged. In particular this construction cannot be substituted for a contraction of positive $L$-degree, which the earlier fixed-part theorem already excludes.

## The finite canonical source survives the contraction

Let $q:Y\to T$ be the exact normal Stein cover, so $Y$ is Gorenstein canonical and $K_Y=q^*L$. Stein-factor the composition $\beta q$:

$$
Y\xrightarrow{\eta}Y'\xrightarrow{q'}T'.
$$

The map $\eta$ is birational and

$$
K_Y\sim\eta^*q'^*L'.
$$

Pushing down makes $K_{Y'}\sim q'^*L'$ Cartier. The difference $K_Y-\eta^*K_{Y'}$ is exceptional and numerically trivial over $Y'$, so the negativity lemma makes it zero. Hence $\eta$ is crepant, $Y'$ is canonical, and

$$
\boxed{K_{Y'}=q'^*L'.}
\tag{10}
$$

The canonical section space and irregularity remain unchanged. The actual extension of function fields is still $F/R$. Equations (9)–(10) therefore provide precisely the compatible Hirzebruch target required by [quartic-algebra-repair.md](quartic-algebra-repair.md#an-arbitrary-hirzebruch-polarization), rather than only a birationally related rational surface.

That accepted high-$p$ theorem forces one of the two isotropic directions to generate a quadratic subalgebra. It remains to identify it with an original direction, rather than silently replacing the functional.

## The vanishing belongs to the original algebra

Over the generic target field, the Frobenius plane is intrinsically

$$
E_R=\ker\lambda\cap\ker\operatorname{Tr}_{F/R}.
$$

Changing a rational trivialization of the target dualizing line multiplies $\lambda$ by an element of $R^*$. This does not change $E_R$ or its unordered pair of isotropic lines. The contractions above retain $L$, the complete canonical frame and the rational source canonical section, and transport the source crepantly. Their duality functionals therefore differ only by such a target scalar.

The scroll's quadratic direction is consequently one of the original two generic directions in (3). Closure under multiplication means that the corresponding original cross coefficient is zero. This contradicts the assumption preceding (6) that both were nonzero, and proves the asserted coefficient vanishing.

For descent, use the actual discriminant cover of degree at most two in [quartic-fixed-part-production.md](quartic-fixed-part-production.md#an-actual-discriminant-double-cover). Its isotropic lines are defined over that cover. Vanishing after geometric base change is vanishing of the actual coefficient. The resulting quadratic intermediate after the discriminant extension descends to a quadratic intermediate in $F/R$ by [the accepted two-pair partition lemma](quartic-fixed-part-production.md#descent-from-the-quadratic-target-extension). The auxiliary geometric contraction sequence need not itself be chosen over $k$ for this coefficient argument.

This proves (4). The induced involution fixes every ratio in the original canonical field, so the existing [adjusted finite-group packing estimate](elliptic-excess-production.md#the-quadratic-outcome-is-bounded) gives $H^3<256^4$ in the retained source scope.

## Remaining target requirement

The new operation removes the assumption that an exact smooth target was already Hirzebruch or weak del Pezzo. A single nef root of its actual Frobenius algebra supplies the ruling, all permissible contractions, the unchanged complete frame and the crepant finite source required to reach the scroll theorem.

It does not produce that root's nefness on every rational target. Nor does intrinsic $P_0=0$ on an arbitrary singular complete image automatically yield an exact smooth model satisfying (2); positive exceptional defect on that model still matters. The intrinsic positive-$P_0$ branch is untouched. These are the retained gates, and no unrestricted Hodge bound is claimed.
