# Zero-irregularity trace and the cubic canonical pencil

Date: 2026-10-28. Status: new exact trace and sheaf deductions, with a scoped zero-irregularity bounded sector, beyond commit d178348. The derivations await separate mathematical review. No uniform bound for all $q(L)=0$ cubic closures is proved.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Put $F=\mathbf C(X)$ and suppose $F/K$ is non-Galois of degree three, with a rationally connected smooth projective model of $K$. Let $L/K$ be its normal closure, $G=S_3$, and $H=\operatorname{Gal}(L/F)=C_2$. Assume

$$
q(L)=0,\qquad
m=p_g(L^{A_3}),\qquad p=h^{2,0}(L).
$$

Resolve the standard canonical pencil equivariantly and take its connected Stein factorization $h:Y\to C$. Then $C\simeq\mathbf P^1$. Set $E=h_*\omega_{Y/C}$.

**Theorem A.** With the natural standard linearization of $\mathcal O_C(1)$, precisely one of the following equivariant splittings occurs:

$$
\boxed{
\begin{aligned}
E&\simeq
(\mathcal O_C(3)\otimes\chi)
\oplus(\mathcal O_C(2)\otimes1^{\oplus m})
\oplus(\mathcal O_C(1)\otimes R)
\oplus(\mathcal O_C\otimes\operatorname{sgn}^{\oplus v}),
&&\text{case I},\\
E&\simeq
\mathcal O_C(4)
\oplus(\mathcal O_C(2)\otimes1^{\oplus(m-1)})
\oplus(\mathcal O_C(1)\otimes R)
\oplus(\mathcal O_C\otimes\operatorname{sgn}^{\oplus v}),
&&\text{case II}.
\end{aligned}}
\tag{1}
$$

Here $\chi\in\{1,\operatorname{sgn}\}$, $R$ is an arbitrary finite-dimensional $G$-representation, $u=\dim R$, $0\le v\le p$, and case II requires $m\ge1$. The finite map from $C$ to the original standard-pencil line has degree one in case I and degree two in case II.

Let $\pi:C\to T=C/H\simeq\mathbf P^1$, and let $g:W\to T$ resolve the induced connected rational pencil on the original $X$. Then its relative canonical bundle has the exact trace description

$$
\boxed{
E_X:=g_*\omega_{W/T}
\simeq
\bigl(\pi_*(E\otimes\omega_C)\bigr)^H\otimes\omega_T^{-1}
\simeq\mathcal O_T(2)\oplus\mathcal O_T(1)^{\oplus(r-1)},}
\tag{2}
$$

where $r$ is the geometric genus of the actual generic source surface. In particular,

$$
\boxed{
r=
\begin{cases}
m+u+v+1,&\text{case I},\\
m+u+v,&\text{case II}.
\end{cases}}
\tag{3}
$$

Every $\mathcal O_C(1)$ summand in (1) contributes a nonzero $\mathcal O_T(1)$ summand in (2). Thus the terms invisible to $H^0(Y,K_Y)$ survive **relative canonical trace** and represent genuine generic-surface canonical forms. They are not exceptional-resolution noise. This statement does not identify them with separate summands of ordinary $H^3(X)$.

**Theorem B.** Suppose in addition that $L$ is of general type, its complete canonical image is a curve, and $L$ admits a **Gorenstein terminal minimal model**. Then

$$
\begin{array}{c|c|c}
p_g(L)&\operatorname{vol}(L)&
\text{canonical volume of the actual generic source surface}\\ \hline
2&\le64&\le256\\
3&\le128&\le144
\end{array}
\tag{4}
$$

and the source Hodge sum is uniformly bounded. A Gorenstein canonical model also supplies the required minimal model. The automatically Gorenstein finite double normalization over smooth $X$ does not supply this extra hypothesis.

There is also an exact source-side description of the holomorphic correction. Write the branch divisor of that finite normalization as $B\in|2N|$, with $N$ a line bundle, and set

$$
\mathscr A=N\otimes\mathcal J(X,B/2).
\tag{5}
$$

For a smooth resolution $f:Y'\to X$ of the double cover,

$$
\boxed{
f_*\omega_{Y'}=\mathcal O_X\oplus\mathscr A,\qquad
R^if_*\omega_{Y'}=0\ (i>0),\qquad
(h^0,h^1,h^2,h^3)(X,\mathscr A)=(m+1,p,0,0).
}
\tag{6}
$$

The second summand is anti-invariant under $H$. The standard anti-invariant form gives $g_0\in H^0(X,\mathscr A)$ and identifies the source standard ratio exactly as

$$
\boxed{u_{\rm std}=\frac{g_0^2}{b},\qquad
\langle g_0^2,b\rangle\subset H^0(X,2N),}
\tag{7}
$$

where $b$ cuts out $B$. Common divisors must be removed, and the pencil can still have the degree-two composition in case II.

## Input

The full [entry](../ENTRY.md) and [input authority](../input/README.md) were reread. The baseline gives

$$
H^0(Y,K_Y)=\operatorname{Std}\oplus\operatorname{sgn}^{\oplus m},
\qquad
H^0(Y,\Omega_Y^2)=\operatorname{sgn}^{\oplus p}.
\tag{8}
$$

See [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md). The [connected-base theorem](invariant-hodge-control.md#the-connected-canonical-base) makes $C$ rational when $q(L)=0$ and bounds the standard-pencil degree by two. The point-conductor construction and its trace cancellation are baseline results in [cubic-conductor-production.md](cubic-conductor-production.md); no new example is added here.

The direct-image input is Fujita's ample-plus-unitary decomposition, in the scope of [Catanese–Dettweiler, Theorem 17](https://arxiv.org/abs/1311.3232), together with the global invariant-cycle theorem used in the previous notes. [Grauert–Riemenschneider vanishing](https://www.math.uni-hamburg.de/home/riemenschneider/OR1970c.pdf) supplies the higher-direct-image assertion in (6).

For Theorem B, the numerical input is [Greb–Kebekus–Peternell–Taji, Theorem 1.1](https://www.numdam.org/item/10.24033/asens.2414.pdf), combined with Gorenstein threefold Riemann–Roch as already used in [cubic-conductor-production.md](cubic-conductor-production.md#a-bounded-source-sector-from-the-terminal-basket). The generic-surface estimate is [Chen–Hacon, Lemma 2.4 and Proposition 2.5(2), arXiv:math/0602567v1](https://arxiv.org/pdf/math/0602567). Their minimal threefold is explicitly Q-factorial terminal with nef canonical divisor.

## Equivariant splitting on the canonical base

The nef bundle $E$ on $\mathbf P^1$ splits into line bundles of nonnegative degree. Its splitting can be made $G$-equivariant: the degree filtration is intrinsic and $G$-stable, and averaging a splitting over the finite group makes it equivariant. Thus write

$$
E=\bigoplus_{a\ge0}\mathcal O_C(a)\otimes R_a.
\tag{9}
$$

Fix $\mathcal O_C(1)$ with the standard linearization. Then

$$
\omega_C=\mathcal O_C(-2)\otimes\operatorname{sgn},
$$

and the canonical sections of a block with $a\ge2$ are

$$
\operatorname{Sym}^{a-2}(\operatorname{Std})
\otimes\operatorname{sgn}\otimes R_a.
\tag{10}
$$

Their sum must be exactly (8), with one standard summand and no trivial summand.

For $a=2$, this permits trivial multiplicity spaces and potentially one standard multiplicity space. The latter is impossible: two constant sections of an $\mathcal O_C(2)\otimes\operatorname{Std}$ block evaluate to two independent relative forms on a generic fibre. But the two standard canonical forms are proportional on the generic fibre of their connected Stein pencil. Therefore $R_2$ is trivial.

For $a=3$, a nonzero block is one line with $R_3=1$ or $\operatorname{sgn}$, and it supplies exactly one standard canonical representation. For $a=4$, the only allowed nonzero block is one naturally linearized line, since

$$
\operatorname{Sym}^2(\operatorname{Std})=1\oplus\operatorname{Std}.
$$

It supplies $\operatorname{sgn}\oplus\operatorname{Std}$ in (10).

There are no higher-degree blocks. $\operatorname{Sym}^3(\operatorname{Std})$ contains all three irreducibles. $\operatorname{Sym}^4(\operatorname{Std})=1\oplus\operatorname{Std}^{\oplus2}$, whose only twist avoiding a trivial summand still creates two standard summands. Every symmetric power of degree at least five contains all three irreducibles. Thus any nonzero block of degree at least five contradicts either the missing trivial representation or the unique standard representation.

The standard representation must occur, so exactly one of the degree-three and degree-four lines occurs. The remaining degree-two multiplicity is $m$ or $m-1$, as in (1). Degree-one blocks have no global canonical sections and impose no further restriction on $R_1=R$.

The degree-zero part is Fujita's unitary summand. On $\mathbf P^1$ it is a trivial flat bundle. Its fibre $(2,0)$ classes lift by invariant cycles to global two-forms on $Y$. Consequently its $G$-representation is sign-isotypic by (8), and its rank $v$ is at most $p$.

In the degree-three case the standard sections form the complete degree-one system on $C$, so the standard ratio has degree one. In the degree-four case they form the standard subsystem of the complete degree-two system. That subsystem has no common zero: a common linear factor would give a $G$-fixed point on $C$, and a common quadratic factor would make the subsystem one-dimensional. Its map therefore has degree two. This proves (1).

## Exact canonical trace to the source pencil

Choose a smooth resolution $W$ of the induced source pencil and replace $Y$ by a common smooth equivariant model mapping to $W$. Let $Q=Y/H$. The quotient map $Y\to Q$ is finite and $Q\to W$ is birational. Quotient singularities are rational, and canonical pushforward gives

$$
\bigl((Y\to W)_*\omega_Y\bigr)^H=\omega_W.
\tag{11}
$$

One can verify this by finite duality on $Y\to Q$ and Grauert–Riemenschneider pushforward on a common resolution of $Q\to W$. In particular, (11) does not require the original source-normalized double cover to be canonical.

Pushing (11) to $T=C/H$ and using $h_*\omega_Y=E\otimes\omega_C$ proves the first equality in (2).

There is also an intrinsic description of $E_X$. Semipositivity makes every splitting degree nonnegative. Birational invariance gives

$$
h^0(T,E_X(-2))=h^0(W,K_W)=1.
$$

Thus there is one $\mathcal O_T(2)$ summand and all other degrees are zero or one. A degree-zero summand would be unitary and trivial on $\mathbf P^1$, giving an invariant fibre two-form. Its lift to $H^0(W,\Omega_W^2)=H^0(X,\Omega_X^2)=0$ is impossible. Therefore

$$
E_X=\mathcal O_T(2)\oplus\mathcal O_T(1)^{\oplus(r-1)}.
\tag{12}
$$

No nef trace or canonical-member hypothesis on the source pencil was used.

To compute the individual terms in the trace, use coordinates $[x:y]$ on $C$ with the involution acting by $[x:y]\mapsto[x:-y]$. The quotient coordinates are $[x^2:y^2]$. For every integer $k$,

$$
\begin{aligned}
(\pi_*\mathcal O_C(2k))^+&=\mathcal O_T(k),&
(\pi_*\mathcal O_C(2k))^-&=\mathcal O_T(k-1),\\
(\pi_*\mathcal O_C(2k+1))^+&=\mathcal O_T(k),&
(\pi_*\mathcal O_C(2k+1))^-&=\mathcal O_T(k).
\end{aligned}
\tag{13}
$$

Insert the sign twist in $\omega_C$ and then tensor by $\omega_T^{-1}$. The result is:

| Block of $E$ | Contribution to $E_X$ |
| --- | --- |
| The distinguished $\mathcal O_C(3)\otimes\chi$ or $\mathcal O_C(4)$ | $\mathcal O_T(2)$ |
| $\mathcal O_C(2)$ with trivial multiplicity character | $\mathcal O_T(1)$ |
| $\mathcal O_C(1)\otimes R$ | $\mathcal O_T(1)^{\oplus\dim R}$ |
| $\mathcal O_C\otimes\operatorname{sgn}$ | $\mathcal O_T(1)$ |

This proves (3) and the stated survival of $u$.

The generic source surface and the generic surface of $h$ become birational after the finite extension $\mathbf C(C)/\mathbf C(T)$. Thus $r=\operatorname{rank}E$ is their actual geometric genus. In the general-type branch, surface Noether and Bogomolov–Miyaoka–Yau inequalities give

$$
2r-4\le\operatorname{vol}(K_{\rm generic})\le9(r+1).
\tag{14}
$$

Large $u$ therefore reflects potentially large intrinsic generic-surface volume. It is not introduced by a smooth blowup, which changes only divisor classes in degree two.

This is still not an ordinary-$H^3$ lower bound. The line-bundle splitting is not in general a splitting into flat variations. Passage to parabolic cohomology can cancel a term, and passage from $H^3$ to $H^3/N^1$ can remove further classes. The conclusion is precise: source trace does not annihilate the $\mathcal O(1)$ term already at the level of relative canonical forms; any proposed cancellation must use additional variation or support geometry.

## The anti-invariant canonical sheaf on the original source

Let $Z\to X$ be the finite normalization in $L$. Its double-cover algebra is $\mathcal O_X\oplus N^{-1}$, with reduced branch equation $b\in H^0(X,2N)$. Locally write $w^2=b$ and choose the nowhere-zero source form $\Omega_X$.

An anti-invariant rational canonical form is

$$
\frac{g}{w}\,\Omega_X.
$$

For a divisorial valuation $v$ of $F$, write $n=v(B)$ and $a=A_X(v)$. Its ramification index in $L/F$ is one for even $n$ and two for odd $n$. The order above $v$ is

$$
r(v)\left(v(g)+a-\frac n2\right)-1.
\tag{15}
$$

Regularity on a resolution is therefore equivalent to

$$
v(g)\ge\left\lfloor\frac n2\right\rfloor-a+1,
\tag{16}
$$

for every valuation. This is exactly the multiplier-ideal condition for $\mathcal J(X,B/2)$. The invariant canonical summand is $\omega_X$, giving

$$
f_*\omega_{Y'}=
\omega_X\oplus
\bigl(\omega_X\otimes N\otimes\mathcal J(X,B/2)\bigr).
\tag{17}
$$

Grauert–Riemenschneider vanishing on the resolution of $Z$, followed by the finite map, gives $R^if_*\omega_{Y'}=0$ for $i>0$. Taking cohomology, using the strict Calabi–Yau vanishings and Serre duality on $Y'$, proves (6). In particular,

$$
\boxed{\chi(X,\mathscr A)=m-p+1.}
\tag{18}
$$

If $(X,B/2)$ is lc, its multiplier ideal is the radical ideal of its non-klt locus: a zero pair log discrepancy requires a regular function to vanish at that centre, while every positive discrepancy imposes no further condition on a regular function. For an isolated reduced non-klt set $P$,

$$
\boxed{
m-p+1
=\frac{N^3}{6}+\frac{c_2(X)N}{12}-\#P.}
\tag{19}
$$

This formula needs no nefness assumption on $N$. Long exceptional chains over one such point do not enter (19); their multiplier ideal is simply the maximal ideal of the point. This is a source-side holomorphic balance after resolution contributions have been removed, not a bound on $m-p$.

Choose the unique $H$-anti-invariant line in the standard canonical representation. By (17), its form is $g_0\Omega_X/w$ for a section $g_0\in H^0(X,\mathscr A)$. Its ratio to the $H$-invariant source form is $t=g_0/w$, giving (7). Thus the actual canonical-orbit pencil is tied to a specified adjoint section, its square, and the branch equation.

If $g_0^2$ and $b$ share prime divisors, these form a fixed divisor and must be removed to identify the movable trace. Even afterwards the map can be composite of degree two in case II. Formula (7) alone does not make that trace a primitive or minimum-volume selector.

## A bounded zero-irregularity sector

Assume the complete canonical image of $L$ is a curve. The complete canonical field contains the standard ratio field. Since both have transcendence degree one, its connected Stein curve is the same $C$.

In (1), each additional degree-two line supplies an independent relative canonical form on the generic surface. Such a section, together with the distinguished line, would make the complete canonical map vary along that surface. Therefore all those additional lines are absent. The possibilities are exactly

$$
\boxed{
(\text{case I},m=0,p_g(L)=2)
\quad\text{or}\quad
(\text{case II},m=1,p_g(L)=3).}
\tag{20}
$$

Now suppose $L$ has a Gorenstein terminal minimal model $M$. Since $q(L)=0$,

$$
\chi(\omega_M)=p_g(L)-p-1.
$$

Gorenstein Riemann–Roch and the Q-Miyaoka–Yau inequality give

$$
\operatorname{vol}(L)=K_M^3\le64\chi(\omega_M)
=64(p_g(L)-p-1).
\tag{21}
$$

The positive volume forces $p=0$ in the $p_g=2$ case and $p\le1$ in the $p_g=3$ case. This proves the closure-volume entries in (4). Their normalized values over $F$ are at most $32$ and $64$.

For the generic surface $V$ of the complete canonical pencil, [Chen–Hacon, Proposition 2.5(2)](https://arxiv.org/pdf/math/0602567) gives

$$
K_M^3
\ge
\left(\frac{p_g(L)-1}{p_g(L)}\right)^2
(p_g(L)-1)\operatorname{vol}(K_V).
\tag{22}
$$

For $p_g=2$ this coefficient is $1/4$, yielding $\operatorname{vol}(K_V)\le256$. For $p_g=3$ it is $8/9$, yielding $\operatorname{vol}(K_V)\le144$.

By the connected field/base-change identification used in (14), these are also bounds for the geometric canonical volume of the actual generic surface of the source pencil $X\dashrightarrow C/H$. The inherited [generic-surface-volume theorem](generic-fibre-support-production.md#result) gives the Hodge bound directly. Alternatively the normalized closure-volume theorem applies to (21).

The extra Gorenstein-minimal-model hypothesis remains essential to this proof. Without it, Reid's basket correction enters (21). The finite double normalization over smooth $X$ being Gorenstein does not eliminate that correction on a minimal model.

## Remaining source problem

The new trace calculation answers the immediate cancellation question: the $\mathcal O(1)$ terms cannot be discarded merely because they are invisible to the closure's global canonical forms. They survive relative canonical descent and count actual generic-surface forms. It remains possible for their global parabolic cohomology to cancel or to be divisor-supported; neither outcome is automatic.

The exact adjoint sheaf (17) removes resolution conductors from the holomorphic balance and identifies the concrete source pencil. Equations (18)–(19) do not bound its branch intersections, the number of non-klt points, $m$, or $u$.

Theorem B bounds a genuine $q(L)=0$ sector, under its complete-canonical-image and minimal-model singularity hypotheses. No argument here forces those hypotheses for every residual cubic map, bounds the trace-surviving ordinary $H^3$ correction in the remaining sector, or identifies the canonical-orbit pencil with the free/no-Francia minimum selector. The unrestricted Hodge proposition remains unresolved.
