# Bounded parameter degree and an actual source subsystem

Date: 2026-10-28. Starting state: `f2a94a1`. Status: new actual parameter-degree bound, bounded-codimension subsystem, normal-prime exclusion, and conditional double-cover identity, pending separate mathematical review. The bounds retain their dependence on the primitive quadratic generator count. No flat conductor cover, regular ruling on a source divisor, or universal bound for growing generator count is assumed.

## Source and principal result

Retain the free actual minimum selector in the nonfibred smooth flop class:

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
0\le c\le2V,\qquad |H|\text{ free},\qquad
r=h^0(H)=\frac{2V+c}{12}\ge122.
\tag{1}
$$

Here $X$ is smooth strict projective Calabi–Yau. Put

$$
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad
T=\mathbf C[R_1],\qquad Q=R/T,
\qquad g=\dim Q_2.
\tag{2}
$$

The actual linear presentation is

$$
P(-3)^h\xrightarrow M P(-2)^g\longrightarrow Q\longrightarrow0,
\qquad P=\operatorname{Sym}R_1.
\tag{3}
$$

For $g=3$, the preceding [module-growth theorem](higher-conductor-repair.md) excludes surface-incidence components dominating the parameter plane. Every remaining surface component $Z_i$ is parameterized by a proper integral curve $B_i\subset\mathbf P^2$, with line fibres in the complete image. Write $b_i=\deg B_i$ and count each distinct surface-producing parameter curve once.

**Theorem A.** Their total reduced parameter degree satisfies

$$
\boxed{b_{\rm tot}:=\sum_i b_i\le7.}
\tag{4}
$$

This bounds the reduced curves, not multiplicities of the determinantal parameter scheme. In Picard rank one and the high-volume residual, parameter lines and conics are already excluded; consequently there are at most two surface-producing parameter curves, with total degree at most seven.

**Theorem B.** If $5\le b_{\rm tot}\le7$, the same proof constructs an actual subspace

$$
\boxed{U\subset H^0(X,H),\qquad\operatorname{codim}U\le36,}
\tag{5}
$$

whose rational map sends at least one actual source prime to a curve by contracting its generic ruling curves. Outside the inherited Hodge-sum-$42$ alternative, its field has transcendence degree three and degree at most six whenever $V>1638$. A proper output is Hodge bounded by the fixed-$(36,3)$ theorem in its ample Picard-one source scope. The new [contracted-source-prime theorem](birational-divisor-production.md#the-contracted-source-prime-theorem) bounds the birational output as well. Together with the bounded-volume alternatives, it closes the entire total-degree-five-through-seven sector at Picard number one, including nonnormal source primes. No regular or crepant contraction is inferred merely from this rational map.

**Theorem C.** Assume $\rho(X)=1$ and

$$
c<\frac47V+24.
\tag{6}
$$

Then every actual source prime above a $g=3$ surface-defect component is nonnormal. More generally, a normal prime $D\equiv aH$, $a=1$ or $2$, carrying one of the actual rational parameter pencils would satisfy

$$
\boxed{a^2V\le4e\,b_i\le56,}
\tag{7}
$$

where $e\le2$ is its degree over $Z_i$. This contradicts (1). The proof uses a generated fractional sheaf on normal $D$, so it does not assume that the rational ruling extends to a morphism or a line-bundle pencil on $D$.

Condition (6) holds along the retained residual $c/V\to0$ sector. Nonnormal source primes can contribute extra codimension-one conductor terms to the fractional-sheaf degree; they are not covered by (7).

After the linked closure of total degree five through seven, the remaining unbounded Picard-one surface sector has one parameter curve of degree three or four and one nonnormal inverse prime numerically equal to $H$. An actual finite-flat double-cover factorization through the smooth ruled incidence surface would exclude it: the identity proved below forces $c=4V+36(1-p)$, where $p\le3$ is the parameter genus, and hence $V\le36$. Producing that factorization remains an additional geometric step.

## Simultaneous evaluation on the actual parameter curves

The actual four-parameter Artinian quotient gives the degree-three budget

$$
\dim Q_3\le r+4g-4;
\qquad g=3\Longrightarrow\dim Q_3\le r+8.
\tag{8}
$$

The explicit right-exact quotient proving this is recorded in [higher-conductor-repair.md](higher-conductor-repair.md#the-actual-degree-three-budget); no regularity of the four parameters on $Q$ is required.

Choose common general affine coordinates on the parameter plane, writing its linear series as $\langle1,t,x\rangle$. For each reduced $B_i$, let

$$
F_0=\mathbf C(t),\qquad K_i=\mathbf C(B_i),
\qquad [K_i:F_0]=b_i.
\tag{9}
$$

A general projection centre avoids the parameter curves. The other coordinate generates each plane-curve field, and the distinct irreducible equations are coprime over $F_0$. Thus, with $x=(x_i)$,

$$
\mathbb K:=\prod_iK_i=F_0[x].
\tag{10}
$$

Different surface components have different parameter curves: over a general point of a fixed parameter curve, the entire incidence fibre is one line, so two distinct surface components cannot both dominate it.

At the generic point of $B_i$, the parameter matrix has a two-dimensional kernel. Choose a basis and evaluate the ambient linear forms on that kernel. This gives the actual simultaneous section image

$$
W=\operatorname{im}\left(R_1\longrightarrow\bigoplus_iK_i^2\right),
\qquad w=\dim_{\mathbf C}W\le r.
\tag{11}
$$

Write $W_i$ for its component image. The generic kernel has rank two, so $K_iW_i=K_i^2$. Atomicity on a source prime dominating $Z_i$ gives

$$
\boxed{\dim_{\mathbf C}W_i\ge r-1.}
\tag{12}
$$

The actual degree-three relations define an evaluation map from $Q_3$ whose image contains

$$
\mathcal U W:=W+tW+xW,
\qquad \mathcal U=\langle1,t,x\rangle.
$$

To see this directly, an ambient section $s$ evaluates to a vector $w_s$ in (11), and the three quadratic module generators evaluate, up to the common tautological trivialization, to $1,t,x$. Every relation vanishes because these vectors belong to the kernel of the original parameter matrix. This is the same true-presentation construction used for the preceding plane-growth bound, now evaluated simultaneously in the actual curve fields.

Set

$$
\delta=\dim_{\mathbf C}(\mathcal U W)-w.
$$

Equations (8), (11), and (12) give

$$
\boxed{w\ge r-1,\qquad \delta\le9.}
\tag{13}
$$

No direct-sum replacement of $Q$ has been made: (11) is its simultaneous evaluation image, and thick or embedded structure remains in the upper bound (8).

## An elementary function-field reduction

Let $W$ be a finite-dimensional complex subspace of an $F_0$-vector space, where $F_0=\mathbf C(t)$. Then

$$
\boxed{\dim_{F_0}F_0W\le\dim_{\mathbf C}(W+tW)-\dim_{\mathbf C}W.}
\tag{14}
$$

For a proof, put $\epsilon=\dim(W+tW)-w$. The intersection $W\cap tW$ has dimension $w-\epsilon$. Choose its basis as $tu_1,\ldots,tu_{w-\epsilon}$ and extend $u_1,\ldots,u_{w-\epsilon}$ to a complex basis of $W$. Expressing $tu_i$ in that basis gives $w-\epsilon$ relations over $F_0$. Their first square block is $tI-C$ for a constant matrix $C$; its determinant is a nonzero monic polynomial in $t$. The relations are therefore independent over $F_0$, proving (14).

Now let $W\subset\bigoplus_iK_i^2$ and put $V_0=F_0W$, $q=\dim_{F_0}V_0$. If $V_0$ is not stable under multiplication by $x$, define the actual complex subspace

$$
W'=\{w\in W:xw\in V_0\},\qquad
c_W=\dim W-\dim W'.
\tag{15}
$$

Three facts follow:

$$
\boxed{
1\le c_W\le\delta-q,\qquad
\dim_{F_0}F_0W'\le q-1,\qquad
\dim(\mathcal UW')-\dim W'\le\delta.
}
\tag{16}
$$

Indeed, modulo $V_0$, the only contribution to $\mathcal UW$ is $xW$, and its image has complex dimension $c_W$. Meanwhile (14) gives $\dim(W+tW)\ge w+q$. Therefore $\delta\ge q+c_W$. The subspace $F_0W'$ is contained in the proper $F_0$-subspace $V_0\cap x^{-1}V_0$, proving the rank drop. Finally, $\mathcal UW'\subset\mathcal UW\cap V_0$, whose codimension in $\mathcal UW$ is $c_W$. Subtracting $\dim W'=w-c_W$ proves the last inequality.

The notation $x^{-1}V_0$ means inverse image under multiplication by $x$; no invertibility of $x$ in the product algebra is needed.

## Total parameter degree at most seven

Suppose $b_{\rm tot}\ge8$. By (14), $q\le\delta\le9$.

An $x$-stable $F_0$-subspace is a $\mathbb K$-submodule by (10). If the initial $F_0W$ were stable, the rank-two condition $K_iW_i=K_i^2$ would make it the entire $\bigoplus_iK_i^2$, of $F_0$-dimension $2b_{\rm tot}>9$. Thus the first reduction (15) is available. Equation (16) makes its initial rank at most eight, and its next rank at most seven.

Repeat (15) whenever the current $F_0$-span is not $x$-stable. Its positive ranks strictly decrease. The total discarded complex dimension is at most

$$
\boxed{\sum_{q=1}^{8}(9-q)=36.}
\tag{17}
$$

Every component projection stays nonzero: it started with dimension at least $r-1\ge121$ and loses at most 36 dimensions. Any stable span at a later stage is therefore a $\mathbb K$-submodule nonzero on every factor, of $F_0$-dimension at least $b_{\rm tot}\ge8$. But after the first reduction its rank is at most seven. No stable stage is possible.

The strictly decreasing ranks would have to reach zero, contradicting the surviving component projections. Hence $b_{\rm tot}\le7$, proving Theorem A.

In particular, the normalizations of these parameter curves have total geometric genus at most 15. This is a statement about the reduced parameter curves; it gives no genus formula for an inverse source ruling curve.

## Dependence on a growing generator count

The same argument applies to the curve-parameterized surface components for any $g\ge3$. Choose three general parameter linear forms. Their projection is birational on each curve and has pairwise distinct plane images; a general centre gives only finitely many identifications on the finite union of curves. Their degrees are preserved.

Put

$$
\Delta=4g-3.
$$

The actual budget (8) makes the growth for these three coordinates at most $\Delta$. If

$$
r-1>\binom\Delta2,
\tag{18}
$$

the same rank reduction retains a nonzero projection on every component after discarding at most $\binom\Delta2$ dimensions. Assuming total degree at least $\Delta-1$ then gives the same contradiction as above. Consequently

$$
\boxed{
r-1>\binom{4g-3}{2}
\quad\Longrightarrow\quad
\sum_i\deg B_i\le4g-5.
}
\tag{19}
$$

This concerns surface components whose parameter image is a curve. It does not cover higher-dimensional proper parameter loci. When $g$ grows so that (18) fails, no degree bound is claimed. Thus the fixed-$g$ conclusion is not a universal bound for the full source class.

## The reduction constructs a source subsystem

Assume $5\le b_{\rm tot}\le7$. The initial span cannot be stable because $2b_{\rm tot}>9$. Perform (15) until an $x$-stable span is reached. It must be reached before zero by (12) and (17), and the discarded complex codimension is at most 36.

At the stable stage,

$$
F_0W'=\bigoplus_iK_i^{e_i},\qquad
e_i\in\{1,2\},\qquad
\sum_i e_i b_i\le9.
\tag{20}
$$

Since $2b_{\rm tot}>9$, at least one $e_i$ equals one. Let $U\subset R_1$ be the inverse image of this $W'$ under (11). It is an actual complex linear subspace, obtained by testing equalities in the actual function fields, and its codimension is at most 36.

On the selected $Z_i$, the evaluations of $U$ have rank one over $K_i$. Their ratios are therefore constant along the generic ruling line. Their complex image still has dimension at least $r-37>1$, so the image of $Z_i$ is a curve, not a point. A source prime dominating $Z_i$ has the same curve image. This proves the geometric assertion in Theorem B.

There is no fixed source prime because $\dim U\ge r-36\ge86$ and the minimum is section-atomic. The inherited image-dimension alternative makes the image a threefold outside the Hodge-sum-$42$ branch. Resolve the whole base ideal, with generated moving divisor $L\le\pi^*H$. Both are nef, so $L^3\le V$.

If $e$ is the field degree, nondegeneracy of the image gives

$$
\boxed{e(r-39)\le e(\dim U-3)\le L^3\le V.}
\tag{21}
$$

For $e\ge7$, the inequality $r\ge V/6$ would force $V\le1638$. Thus $e\le6$ for $V>1638$. If the field is proper and the source is in the ample Picard-one scope, [the fixed-$(k,g)$ proper-field theorem](second-conductor-repair.md#a-fixed-quadratic-generator-count) applies with $(k,g)=(36,3)$. The degree-one output is an actual birational rational map contracting a source prime to a curve. The [birational boundary argument](birational-divisor-production.md#application-to-the-produced-three-generator-subsystem) now bounds this output too: the entire extracted target boundary is rigid at large $r$, whereas the contracted ample source prime makes the matching pole ring have transcendence degree three. Thus both field branches are bounded in that source scope. The bounded-volume and Hodge-$42$ alternatives are retained separately, and no regular crepant contraction is inferred.

For total degree at most four, the initial stable span can retain rank two on every component. The above construction does not automatically produce a rank-one subsystem there.

## The full divisorial conductor has a degree budget

There is a separate useful constraint which retains the full conductor ideal. The zeroth Fitting ideal of $Q$ lies in its annihilator and is generated from (3) by $g\times g$ minors of degree $g$. Since $Q$ vanishes at the generic point of the integral first image, at least one such minor is nonzero in $T$. Its pullback is an actual section of $gH$ in the full conductor ideal.

If the divisorial part of that ideal on $X$ is $\sum_j n_jD_j$, then

$$
\boxed{\sum_j n_jH^2D_j\le gV.}
\tag{22}
$$

At Picard rank one, write $D_j\equiv a_jH$, with $a_j$ positive integers. Then

$$
\boxed{\sum_j n_ja_j\le g.}
\tag{23}
$$

Thus $g=3$ permits at most three actual source primes in this divisorial conductor part. Embedded curve and point structure is not bounded by (22)–(23), and the full orders $n_j$ are not replaced by the multiplicities of an inverse cycle of reduced support.

## A reflexive pencil on a normal source prime

The following argument supplies Theorem C and addresses the extension gate explicitly.

Let $\rho(X)=1$, so the actual minimum $H$ is ample and numerically primitive. Suppose an actual source prime $D$ is normal and $D\equiv aH$ with $a\in\{1,2\}$. Its rational ruling gives an inclusion $\mathbf C(B_i)\subset\mathbf C(D)$. Compose with a general plane pencil of degree $b_i$ on the normalization of $B_i$, and denote the resulting nonconstant rational function on $D$ by $t_D$.

Let $e\le2$ be the generic degree of $D\to Z_i$. A general pole fibre consists of the inverse cycles of $b_i$ actual ruling lines. Its pole divisor $P_D$ on normal $D$ therefore satisfies

$$
\boxed{0<HP_D=e\,b_i\le14.}
\tag{24}
$$

Indeterminacy at isolated points does not change this codimension-one pole cycle. Define the coherent generated rank-one fractional sheaf

$$
\mathcal F=\mathcal O_D+t_D\mathcal O_D\subset\mathbf C(D).
\tag{25}
$$

At each codimension-one point, normality makes the local ring a discrete valuation ring and $\mathcal F$ is exactly the pole line module. Its discrepancy from $\mathcal O_D(P_D)$ is supported at finitely many points. Thus these base defects affect the codimension-three Chern term on $X$, not the curve class used below.

With $i:D\hookrightarrow X$, form

$$
0\longrightarrow\mathcal K\longrightarrow\mathcal O_X^2
\longrightarrow i_*\mathcal F\longrightarrow0,
\qquad \mathcal E=\mathcal K^*.
\tag{26}
$$

The kernel is torsion-free and satisfies $S_2$: at codimension-two points the sheaf on $D$ is a line module, and at the remaining isolated points it is torsion-free of depth at least one. The depth lemma therefore makes $\mathcal K$ rank-two reflexive. So is $\mathcal E$. Computing off those finitely many points gives

$$
\boxed{c_1(\mathcal E)=D,\qquad c_2(\mathcal E)=[P_D].}
\tag{27}
$$

Equivalently, the codimension-two term of $\operatorname{ch}(i_*\mathcal F)$ is $[P_D]-D^2/2$. Zero-dimensional sheaf defects do not alter (27).

The Cartier embedding of $D$ gives the exact dual quotient

$$
0\longrightarrow\mathcal O_X^2\longrightarrow\mathcal E
\longrightarrow i_*\operatorname{Hom}_D
\bigl(\mathcal F,\mathcal O_D(D)\bigr)\longrightarrow0.
\tag{28}
$$

Suppose a rank-one subsheaf destabilized $\mathcal E$ for $H$. Its reflexive hull is a line bundle $L$ with $c_1(L)\equiv kH$, $k\in\mathbf Z$, and the map into $\mathcal E$ extends by reflexivity. Destabilization gives $k>a/2$, hence $k\ge a$ for $a=1,2$.

Since $H^0(X,L^{-1})=0$, (28) would yield a nonzero map

$$
\mathcal F\longrightarrow\mathcal O_D(D)\otimes L^{-1}|_D.
\tag{29}
$$

Normality and integrality make this map generically injective. Comparing its codimension-one divisor degrees gives

$$
HP_D\le H\bigl((D-L)|_D\bigr)
=(a-k)aV\le0,
$$

contrary to (24). Thus $\mathcal E$ is slope-semistable. The characteristic-zero Bogomolov inequality for torsion-free sheaves, for example [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://ems.press/content/serial-article-files/26645), gives

$$
0\le\bigl(4c_2(\mathcal E)-c_1(\mathcal E)^2\bigr)H
=4HP_D-a^2V.
\tag{30}
$$

Together with (24), this proves (7). Neither a globally free line-bundle pencil nor smoothness of $D$ was required.

Finally, the inverse cycle above $Z_i$ has

$$
H^2D_{X,i}\le2b_i(r-2)\le14(r-2)
=\frac73V+\frac76c-28.
$$

Under (6) this is less than $3V$. Every prime component therefore has numerical class $aH$ with $a=1$ or $2$. If any such prime were normal, (7) would contradict $V\ge730$. This proves Theorem C.

## The remaining inverse prime is primitive

Work in the remaining unbounded Picard-one residual. Parameter lines and conics are excluded there, and the linked contracted-prime theorem closes total degree five through seven. Hence there is exactly one surface-producing parameter curve, with $b=3$ or $4$.

Its full inverse cycle satisfies the sharper estimate

$$
H^2D_X\le2b(r-2)
\le8(r-2)=\frac43V+\frac23c-16.
\tag{31}
$$

Whenever $c<V+24$, the right side is less than $2V$. Every actual source prime has numerical class a positive integral multiple of the primitive $H$. Consequently this nonzero effective integral inverse cycle must be one reduced prime

$$
\boxed{D_X=D\equiv H.}
\tag{32}
$$

The full inverse algebra has generic length two over $Z$. Since the cycle coefficient in (32) is one, the finite map $D\to Z$ has generic field degree two. In particular the conclusion does not replace a double inverse cycle by its reduction. The class bound proves that the actual inverse cycle is reduced at its generic point. The normal-prime argument then excludes normality of $D$.

For $b=3$, the corresponding bound is $H^2D_X\le V+c/2-12<2V$ already under $c\le2V$. The condition $c<V+24$ is only needed to include $b=4$ and holds eventually along the retained $c/V\to0$ residual.

## A finite-flat double cover would close the remaining surface case

The next statement is conditional on an actual morphism, not merely the generic quadratic extension just obtained.

**Proposition.** Let an integral source prime satisfy $D\equiv aH$, with $a\ge1$. Suppose there is a rank-two projective bundle $S\to\widetilde B$ over a smooth curve, a line bundle $L$ on $S$ of degree one on its ruling fibres, and a finite flat morphism of degree two

$$
q:D\longrightarrow S,\qquad
\mathcal O_D(H)\simeq q^*L.
\tag{33}
$$

Write $p=g(\widetilde B)$. Then

$$
\boxed{
c=a(a+3)V+\frac{12(a+2)}a(1-p).
}
\tag{34}
$$

The surface $D$ need not be normal. Its Cartier embedding in smooth $X$ makes it Cohen–Macaulay and Gorenstein, which is sufficient for the computation.

**Proof.** The trace splits the finite-flat quadratic algebra in characteristic zero:

$$
q_*\mathcal O_D=\mathcal O_S\oplus N^{-1}
\tag{35}
$$

for a line bundle $N$. Locally the trace-zero generator satisfies one quadratic equation, so relative duality gives $\omega_D=q^*(\omega_S\otimes N)$. Adjunction on $X$ and (33) therefore imply the numerical identity $N\equiv aL-K_S$; numerical pullback under the finite map is injective by the projection formula.

On a smooth ruled surface, $\chi(\mathcal O_S)=1-p$ and

$$
L K_S=-L^2+2p-2.
$$

Riemann–Roch and (35) give

$$
\begin{aligned}
\chi(\mathcal O_D)
&=2(1-p)+\frac12N(N+K_S)\\
&=\frac{a(a+1)}2L^2+(a+2)(1-p).
\end{aligned}
\tag{36}
$$

Meanwhile (33) gives $2L^2=H^2D=aV$, and the Cartier divisor sequence on $X$ gives

$$
\chi(\mathcal O_D)=\frac{a^3V}{6}+\frac{ac}{12}.
\tag{37}
$$

Substituting these identities in (36) proves (34). $\square$

In the remaining case (32), $a=1$. The normalization of a plane parameter curve of degree at most four has genus $p\le3$, so (34) becomes

$$
\boxed{c=4V+36(1-p).}
\tag{38}
$$

Combining this with $c\le2V$ forces $V\le18(p-1)\le36$, contrary to the retained $V\ge730$ source. Thus a factorization (33) would exclude every such remaining prime, including a nonnormal one.

The actual incidence constructs a smooth projective bundle $S$ mapping birationally to $Z$, and the actual prime $D$ maps finitely to $Z$ with generic degree two. If this map lifted to a morphism $D\to S$, the lift would automatically be finite: it is proper, and each fibre lies in a finite fibre of $D\to Z$. It would also be flat, since a finite map from the Cohen–Macaulay surface $D$ to the smooth surface $S$ is locally free. Locally, a regular system of parameters on $S$ pulls back to a system of parameters on $D$, which is a regular sequence; the resulting finite module over the regular local surface ring is free. The tautological map supplies $q^*L=\mathcal O_D(H)$. Thus producing the morphism lift alone would provide all the assumptions of (33).

Such a lift from the nonnormal $D$ has not been obtained. Passing to the normalization of $D$ changes its conductor and dualizing data. A lift only to a singular ruled target would require its own flatness and duality argument. Neither the generic degree-two algebra nor the Cartier property of $D$ supplies the missing morphism to the smooth incidence surface.

## Remaining case

The total degree seven and the codimension-36 subsystem are derived from the actual normalization module. The normal-prime exclusion uses the actual rational ruling through a fractional sheaf, so it does not discard a base point or demand an unproduced regular pencil.

The linked contracted-source-prime theorem closes both proper and birational outputs of (21) in the ample Picard-one scope, so total degree five through seven is no longer a surviving sector. After the previous line and conic exclusions, the remaining unbounded three-generator surface sector has one parameter curve of degree three or four and one nonnormal primitive inverse prime as in (32).

For that nonnormal prime, the fractional sheaf can acquire a codimension-one conductor contribution in its quotient by $\mathcal O_D$. That contribution can change $c_2$ in (27), and is not bounded here by the reduced parameter degree or the divisorial budget (23). The conditional double-cover identity (34) excludes an actual finite-flat lift to the smooth ruled incidence surface, but such a lift has not been produced. This nonnormal lifting problem and lower-dimensional normalization defects remain.

For growing $g$, both the threshold in (19) and its resulting bound depend explicitly on $g$. Higher-dimensional proper parameter loci are outside this argument. These results therefore close the stated normal-prime and total-degree-five-through-seven sectors, while leaving the unrestricted Hodge-bound proposition unresolved.
