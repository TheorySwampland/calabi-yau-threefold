# Minimum-selector pencil annihilator bound

Date: 2026-10-25. Status: a new obstruction to lifting a persistent surface pencil, pending separate mathematical review. A small-degree ambient class without sections can have at most two independent hyperplane sections annihilating any one nonzero obstruction class. This forces large variation in the universal cohomology kernel. In the free-system setting, a separate Chern-cycle identity measures the fixed curves that must appear on the parameter boundary.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be its actual integral nef-big minimum positive-volume movable selector, and let $B\in\operatorname{Pic}(X)$. Put

$$
V=H^3,\qquad r=h^0(X,H),\qquad
e=H^2B,\qquad b=HB^2.
\tag{1}
$$

Assume

$$
h^0(X,B)=0,\qquad e<V,\qquad 2e-b<V.
\tag{2}
$$

For $\alpha\in H^1(X,B-H)$ define its annihilator by actual multiplication of sections:

$$
\operatorname{Ann}(\alpha)
=\{s\in H^0(X,H):s\alpha=0\text{ in }H^1(X,B)\}.
\tag{3}
$$

**Theorem.** Every nonzero $\alpha$ satisfies

$$
\boxed{\dim\operatorname{Ann}(\alpha)\le2.}
\tag{4}
$$

If $B|_S$ is the line bundle of a connected free pencil on an actual smooth member $S\in|H|$, then $b=(B|_S)^2=0$. In that favorable class-lifting situation, (2) holds whenever $e<V/2$. The theorem itself does not require $|H|$ to be free or a pencil to have been constructed.

## The two minimum-selector inputs

We use the accepted [mixed-intersection bound](minimum-volume-birationality.md#a-mixed-intersection-bound-from-the-actual-minimum): every nonzero integral movable divisor $D$ satisfies

$$
H^2D\ge V.
\tag{5}
$$

Consequently, if a line bundle $N$ has $H^2N<V$, any subspace of $H^0(N)$ has dimension at most one. Indeed, two independent sections, after removing their common fixed divisor, give a nonzero integral movable divisor $D$ with $H^2D\le H^2N$, contrary to (5).

The second input is the strict section exclusion

$$
h^0(X,H-D)\le1
\qquad(D>0\text{ an effective divisor}).
\tag{6}
$$

Its proof uses the accepted [strict movable-volume decrement](negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume): two independent sections of $H-D$ would give a nonzero integral movable part $M\le H-D$ with volume strictly below $V$. The nonfibred branch makes that moving part big, contradicting the actual minimum. Thus (6) applies independently of freeness and of the Chern row.

## Three lifted sections force semistability

A nonzero class $\alpha\in H^1(B-H)=\operatorname{Ext}^1(H,B)$ defines a nonsplit vector-bundle extension

$$
0\longrightarrow\mathcal O_X(B)
\longrightarrow\mathcal E_\alpha
\longrightarrow\mathcal O_X(H)
\longrightarrow0.
\tag{7}
$$

The connecting map is $s\mapsto s\alpha$. Since $h^0(B)=0$, one has

$$
H^0(X,\mathcal E_\alpha)\simeq\operatorname{Ann}(\alpha).
\tag{8}
$$

Suppose that the right side has dimension at least three. We claim that $\mathcal E_\alpha$ is slope-semistable for $H^2$.

Otherwise choose a saturated destabilizing rank-one subsheaf. It is a line bundle $L$, because a saturated rank-one subsheaf of a vector bundle on smooth $X$ is reflexive. Write the torsion-free quotient as $I_Z\otimes N$, where $Z$ has codimension at least two. Destabilization gives

$$
H^2N<\mu_{H^2}(\mathcal E_\alpha)
=\frac{V+e}{2}<V.
\tag{9}
$$

By (5), at most one independent section of $\mathcal E_\alpha$ projects to $N$. Equation (8) therefore gives $h^0(L)\ge2$.

The composite $L\to\mathcal E_\alpha\to H$ is nonzero: if it vanished, the inclusion $L\hookrightarrow B$ would contradict $h^0(L)\ge2$ and $h^0(B)=0$. Hence $L=H-D$ for an effective divisor $D$. Equation (6) forces $D=0$. The resulting isomorphism $L\to H$ splits (7), a contradiction. This proves the claimed semistability.

Apply [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11), with the nef pair $(H,H)$. Its numerical nontriviality follows from $H^3>0$. Since

$$
c_1(\mathcal E_\alpha)=B+H,\qquad
c_2(\mathcal E_\alpha)=BH,
$$

the nef Bogomolov inequality reads

$$
0\le\bigl(4c_2(\mathcal E_\alpha)-c_1(\mathcal E_\alpha)^2\bigr)H
=2e-b-V.
\tag{10}
$$

This contradicts (2), proving (4). Only three liftable sections were used; the class need not be annihilated by the full section space.

## Consequence for the universal matrix

Assume $r\ge3$, and set

$$
A=H^0(X,H),\qquad U=H^1(X,B-H),\qquad W=H^1(X,B),
\qquad P=\mathbf P(A).
$$

Here $P$ parametrizes one-dimensional spaces of defining sections. Let

$$
\mu:U\otimes\mathcal O_P(-1)\longrightarrow W\otimes\mathcal O_P,
\qquad\mathcal K=\ker\mu.
\tag{11}
$$

Suppose its generic kernel rank is $q>0$, and write $\rho=\operatorname{rank}_{\mathrm{gen}}\mu$. Then

$$
\boxed{\dim U\ge r+q-2,\qquad\rho\ge r-2.}
\tag{12}
$$

To see this, consider the incidence of pairs $([s],[\alpha])$ with $s\alpha=0$. Over the open set of constant kernel rank, its dimension is $r+q-2$. Its fibre over any nonzero $[\alpha]$ is contained in $\mathbf P(\operatorname{Ann}(\alpha))$ and therefore has dimension at most one by (4). Its image in $\mathbf P(U)$ has dimension at least $r+q-3$, proving (12).

In particular,

$$
\boxed{H^0(P,\mathcal K(1))=0.}
\tag{13}
$$

A constant kernel vector would be annihilated by all $r\ge3$ sections. More generally, the rational Grassmann map

$$
P\dashrightarrow\operatorname{Gr}(q,U),\qquad
[s]\longmapsto\ker\mu_s
$$

has fibres of dimension at most one: choose any nonzero vector in a prescribed kernel space and apply (4). Thus its image has dimension at least $r-2$.

The same conclusion holds for any rational choice of a nonzero kernel vector $[s]\mapsto[\alpha(s)]$. Its fibre over a fixed $[\alpha]$ lies in $\mathbf P(\operatorname{Ann}(\alpha))$. Consequently every nonzero homogeneous polynomial kernel vector must have coefficient span of dimension at least $r-1$. In degree one this says

$$
\boxed{\operatorname{rank}\bigl(\alpha:A\to U\bigr)\ge r-1.}
\tag{14}
$$

There is also a determinant constraint. The kernel in (11) is reflexive, and its inclusion in $U\otimes\mathcal O_P(-1)$ is saturated. Write $\det\mathcal K=\mathcal O_P(-a)$. The Plücker minors of $\mathcal K(1)\subset U\otimes\mathcal O_P$ give nonzero sections of $\mathcal O_P(a-q)$, so $a\ge q$. Equality would make the Plücker map constant and, by saturation, give $\mathcal K(1)=U_0\otimes\mathcal O_P$ for a fixed $q$-plane $U_0\subset U$. This contradicts (13). Hence

$$
\boxed{a\ge q+1.}
\tag{15}
$$

These assertions force variation of the obstruction spaces. They do not exclude kernels generated by polynomial syzygies of positive degree.

## A boundary base-cycle identity

Here impose the additional hypotheses that $H$ is globally generated, $N=r-1\ge3$, the generic kernel rank is two, and $B|_S$ is a free pencil for general $S\in|H|$. In particular $b=HB^2=0$. Assume also that the universal evaluation map below has no fixed prime divisor. This last condition retains possible contributions from special reducible members and is not inferred from Noether–Lefschetz alone.

Let

$$
\mathcal I=\{(x,[s])\in X\times P:s(x)=0\},\qquad
p:\mathcal I\to X,\qquad q_P:\mathcal I\to P,
\qquad\xi=q_P^*c_1(\mathcal O_P(1)).
\tag{16}
$$

The map $p$ is a projective-space bundle with fibre $\mathbf P^{N-1}$, so $\mathcal I$ is smooth. The universal divisor sequence and $h^0(B)=h^0(B-H)=0$ identify

$$
\mathcal K=(q_P)_*p^*B.
\tag{17}
$$

Write $c_1(\mathcal K)=-a\xi_P$ and $c_2(\mathcal K)=\delta\xi_P^2$ on $P$. A reflexive sheaf on smooth $P$ is locally free outside codimension at least three. On that open set, evaluation is a section of the rank-two bundle

$$
p^*B\otimes q_P^*\mathcal K^*.
$$

The absence of a fixed prime divisor makes its zero scheme have pure codimension two when nonempty. Let $Z$ be its closure in $\mathcal I$. Flatness of $q_P$ ensures that the omitted locus has codimension at least three, so the codimension-two Chern identity extends across it:

$$
\boxed{[Z]=p^*(B^2)+a\,p^*B\,\xi+\delta\xi^2
\quad\text{in }A^2(\mathcal I).}
\tag{18}
$$

Since the general pencil is free, $Z$ does not dominate $P$. Pushing its intersection with $p^*H$ to $P$ gives the exact boundary budget

$$
\boxed{(q_P)_*\bigl([Z]\,p^*H\bigr)=a e\,\xi_P.}
\tag{19}
$$

For the computation, regard $\mathcal I$ as a divisor of class $p_X^*H+\xi_P$ in $X\times P$. The three terms in (18), after multiplication by $p^*H$, contribute respectively $HB^2\xi_P=0$, $aH^2B\xi_P=ae\xi_P$, and zero.

If $e>0$, (15) gives $ae\ge3e>0$. Thus (19) forces a divisorial subset of parameter space over whose general point the family acquires a fixed curve of positive $H$-degree. Isolated base points on special surfaces cannot supply this codimension-two budget. Components supported over subsets of parameter codimension at least two also make no contribution to the divisor in (19).

There is an ambient effectivity consequence, with a recorded twist. The projective-bundle identities are

$$
p_*(\xi^{N-1})=1,\qquad p_*(\xi^N)=H.
$$

Intersecting $Z$ with $N-2$ general divisors from $\xi$ and pushing to $X$ gives

$$
\boxed{p_*\bigl([Z]\,\xi^{N-2}\bigr)=aB+\delta H,
\quad\text{an effective divisor class, possibly zero}.}
\tag{20}
$$

The coefficient $\delta/a$ is not bounded by (18)–(20). Moreover, this construction does not establish movability of the resulting divisor. Thus the boundary formula quantifies a necessary degeneration without supplying the missing ambient movable competitor.

## Scope of the class-to-section gap

The [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md) supplies ambient classes, modulo its stated exceptional terms. Once a surface pencil actually has class $B|_S$, persistence makes the generic kernel in (11) have rank at least two when $h^0(B)=0$. In the range (2), this note proves that each fixed obstruction class can work over at most a projective line of defining sections, while the full kernel must vary over at least $r-2$ parameters.

The additional free-family calculation records where that variation must produce positive-degree fixed curves on the parameter boundary. It leaves the higher polynomial syzygies, the boundary twist, and any fixed divisorial part of the produced ambient class explicit. Neither generic kernel rank nor a covering incidence family is being promoted to pseudoeffectivity of $B$ or to an ambient fibration.
