# A common frame quotient and degree-independent source boundedness

Date: 2026-10-28. Starting state: `609cf17`. Status: new exact common-field identification and degree-independent boundedness transfer, with complete arguments below, pending separate mathematical review. The actual trace–socle construction and its finite overgroup description from [proper-noether-field.md](proper-noether-field.md) are inherited inputs. No new frame symmetry or bound on the normalization defect is assumed automatic.

## Result

Retain the actual Noether-frame setting of the cited note: $X$ is a smooth strict projective Calabi–Yau threefold of Picard number one with finite ordinary topological fundamental group; $H$ is the stated ample minimum selector with standard graded section ring; and

$$
P=\langle x_0,x_1,x_2,x_3\rangle\subset H^0(X,H),\qquad
S=\operatorname{Sym}P
$$

is a base-point-free linear Noether frame. Put $F=\mathbf C(X)$, $V=H^3$, and

$$
K_0=\mathbf C(x_1/x_0,x_2/x_0,x_3/x_0).
$$

Let $\pi:Y\to X$ be the finite universal étale cover, let $\Pi=\operatorname{Gal}(Y/X)$, and let $L=\pi^*H$. The actual finite polarized symplectic frame stabilizer is

$$
\Gamma_P=
\{g\in\operatorname{Aut}(Y,L,\Omega_Y):
g\text{ fixes }\mathbf P(\pi^*P)\text{ pointwise}\}.
\tag{1}
$$

**Common-field theorem.** A $\Gamma_P$-invariant quartic socle selector $v\in H^0(X,4H)$ produces exactly

$$
\boxed{
K_0(v/x_0^4)=K_P:=\mathbf C(Y)^{\Gamma_P}.
}
\tag{2}
$$

Its normalization is the actual common quotient

$$
q_P:X=Y/\Pi\longrightarrow T_P=Y/\Gamma_P.
\tag{3}
$$

This map is finite and quasi-étale. The target is projective canonical with Cartier $K_{T_P}\sim0$, has a projective smooth strict crepant model, and carries an actual ample Cartier divisor $A_P$ satisfying

$$
\boxed{q_P^*A_P\simeq H,\qquad
d_P=[\Gamma_P:\Pi],\qquad
w=A_P^3=V/d_P.}
\tag{4}
$$

Its Cartier Picard rank is one: finite pullback injects its Cartier Néron–Severi space into that of the Picard-one source. This is a bounded-rank endpoint on the new quotient field, not a replacement for the same nodal source model in the preceding Hodge-correction theorem.

Every actual trace–socle output over this same frame has field containing $K_P$ and maps finitely to $T_P$. If any such output is proper, then (3) is proper. When $\Gamma_P=\Pi$, the common field is $F$; no proper field is asserted in that case.

**Degree-independent transfer.** For each $w_0>0$, there is a constant $N(w_0)$ such that every actual finite quasi-étale map

$$
q:X\longrightarrow T
\tag{5}
$$

with $X$ a smooth strict projective Calabi–Yau threefold of finite ordinary fundamental group, $T$ canonical with $K_T\sim0$, and an ample Cartier divisor $A$ on $T$ with $A^3\le w_0$, satisfies

$$
\boxed{
\deg(q)\,|\pi_1(X)|=|\pi_1(T_{\rm reg})|\le N(w_0).
}
\tag{6}
$$

Consequently the original smooth sources form an actual bounded family, and their Hodge numbers are uniformly bounded. Neither the covering degree nor the source fundamental-group order is an input bound.

For the common quotient (3), this gives

$$
\boxed{w\le w_0\quad\Longrightarrow\quad
|\Gamma_P|\le N(w_0),\qquad V\le N(w_0)w_0.}
\tag{7}
$$

Thus a bound for the inherited polarization on an actual common quotient transfers uniformly through an entire same-frame quotient chain. The number of steps and their individual degrees need not be bounded beforehand.

There is also an actual ring-theoretic criterion. Let $B_P$ be the normalized graded ring produced by the quartic selector in (2), and define its degree-one normalization defect by

$$
g_P=\dim(B_P)_1-4.
\tag{8}
$$

Then

$$
\boxed{g_P+1\le w\le6(g_P+4).}
\tag{9}
$$

A uniform bound for this defect therefore gives a uniform bound for the original source, with no group-order assumption. In particular, $g_P=0$ gives $w\le24$. The boundedness of $g_P$ itself is not proved here.

## The actual common quotient preserves the original polarization

The universal cover $Y$ is smooth, projective, simply connected, and strict Calabi–Yau. The polarized symplectic group in (1) is finite, as established in [the finite overgroup argument](proper-noether-field.md#finite-polarized-overgroup-criterion). The original deck group $\Pi$ is a subgroup of $\Gamma_P$.

For every element of $\Gamma_P$, choose the unique lift to $L$ acting as the identity on $\pi^*P$. These lifts satisfy the group law because their normalization on the nonzero frame is unique. They agree on $\Pi$ with the original pullback linearization. At each point of $Y$, some frame section is nonzero, so every point stabilizer acts trivially on the corresponding fibre of $L$. Finite-group descent therefore supplies an ample **Cartier** divisor $A_P$ on $T_P$ with pullback $L$.

The four descended frame sections generate $A_P$ and give a finite map $T_P\to\mathbf P^3$. Their common base locus is empty; ampleness excludes a positive-dimensional fibre. In particular $w=A_P^3$ is a positive integer.

The compatibility of the linearization on $\Pi$ proves $q_P^*A_P\simeq H$ on the original $X$, not just after its étale pullback. This gives the volume identity (4).

Finite pullback is injective on Cartier numerical divisor classes: a curve on the target can be tested on a curve mapping finitely onto it. Therefore $\rho_{\rm Cartier}(T_P)\le\rho(X)=1$, and the ample $A_P$ makes equality hold.

The invariant volume form on smooth $Y$ excludes divisorial inertia. Its quotient has a zero canonical Weil divisor, which is Cartier; finite discrepancy comparison makes that quotient canonical. The intermediate map (3) is therefore quasi-étale as well. The distinguished $\Gamma_P$-Hilbert component gives a projective smooth crepant model of $T_P$ by the three-dimensional [Bridgeland–King–Reid theorem](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=3). Strictness follows by pullback of one- and two-forms from that model to a resolution of the original $X$.

This construction uses a regular action on the actual smooth universal cover. It requires neither a nodal contraction nor an equivariant small resolution of a different model. The subgroup $\Pi$ need not be normal in $\Gamma_P$, so (3) need not be Galois.

## The quartic selector generates the whole common field

Let

$$
\widetilde R=\bigoplus_{m\ge0}H^0(Y,mL),\qquad
\widetilde A=\widetilde R/S_+\widetilde R.
$$

The inherited trace–socle argument makes $\widetilde A$ Artinian Gorenstein with socle degree four. The normalized frame action and the invariant source volume form make its one-dimensional top piece $\widetilde A_4$ trivial under $\Gamma_P$. Averaging a lift of a nonzero top class therefore gives

$$
v\in\widetilde R_4^{\Gamma_P}\subseteq H^0(X,4H),
\qquad \bar v\ne0.
$$

The existing weighted trace–socle theorem makes

$$
K_v=K_0(v/x_0^4)
$$

an actual finite canonical output from the original smooth source, with its stated Cartier polarization. Let $G_v$ be its universal-cover overgroup. The established finite overgroup description gives

$$
K_v=\mathbf C(Y)^{G_v},\qquad
\Pi\subseteq G_v\subseteq\Gamma_P,
\tag{10}
$$

because $K_v$ contains all four frame ratios. On the other hand, $\Gamma_P$ fixes the frame and $v$, hence fixes $K_v$. Every element of $\Gamma_P$ is therefore an automorphism of $\mathbf C(Y)$ over $K_v$, whose full group is $G_v$. Thus

$$
\Gamma_P\subseteq G_v\subseteq\Gamma_P.
$$

Equality proves (2). This is stronger than merely placing $K_v$ inside the common invariant field. When the inherited invariant degree-two socle selector exists, the same argument proves that it also generates exactly $K_P$.

Any other actual finite canonical frame output has an overgroup $G'\subseteq\Gamma_P$. Its invariant field consequently contains $K_P$, and the quotient $Y/G'\to Y/\Gamma_P$ is an actual finite morphism. This proves the common-endpoint assertion without asserting the existence of an extra symmetry when $\Gamma_P=\Pi$.

## Exact topology of an actual finite quasi-étale map

The topological core of (6) needs only the actual finite map (5), normality of $T$, smoothness of $X$, quasi-étaleness, and finiteness of the ordinary topological group $\pi_1(X)$.

Put

$$
T^\circ=T_{\rm reg},\qquad X^\circ=q^{-1}(T^\circ),\qquad d=\deg(q).
$$

[Purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB), applied over regular $T^\circ$, makes $X^\circ\to T^\circ$ finite étale of degree $d$. Since $T$ is normal and $q$ is finite, $X\setminus X^\circ$ has complex codimension at least two.

Removing such a subset from a smooth complex variety preserves its fundamental group. One can choose a Whitney stratification of the removed set and move both loops and their homotopies transversely away from it: the removed strata have real codimension at least four, while those maps have dimensions one and two. Therefore

$$
\pi_1(X^\circ)\simeq\pi_1(X).
$$

The covering-space index formula gives the exact identity

$$
\boxed{|\pi_1(T^\circ)|=d\,|\pi_1(X)|.}
\tag{11}
$$

In particular, the group on the left is finite for every target occurring here, before any degree bound has been obtained. Normality of the cover or Galoisness is not required.

For the common quotient, the same argument on the simply connected $Y$ identifies $\pi_1((T_P)_{\rm reg})$ with $\Gamma_P$. It also recovers $|\Gamma_P|=d_P|\Pi|$. No disconnected pullback or canonical-index argument is involved.

## Bounded target volume bounds the degree as well

[Birkar, *Geometry of polarised varieties*, Corollary 1.6, printed p. 52](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf#page=6), applies directly to $(T,0)$ with its ample Cartier divisor $A$. The assumptions in (5) give a klt Calabi–Yau pair and $\operatorname{vol}(A)=A^3\le w_0$. Thus the **actual target varieties** belong to a bounded projective algebraic family depending only on $w_0$.

A bounded projective family has finitely many topological types of the pairs $(T,T_{\rm reg})$. To make the subset explicit, first stratify the base to make the family flat; its relative nonsmooth locus restricts on each fibre to its singular locus. Apply simultaneous projective topological triviality to the family and this closed subset. The needed primary statement is [Parusiński–Păunescu, Theorem 9.3](https://math.univ-cotedazur.fr/~parus/publis/PPs.pdf#page=36). Passing to the finitely many connected strata leaves finitely many groups $\pi_1(T_{\rm reg})$.

Among the finite groups in this finite list, let $N(w_0)$ bound their orders. Every target of (5) has finite smooth-locus fundamental group by (11). Consequently

$$
d\,|\pi_1(X)|\le N(w_0),
$$

which proves (6). The constant is not asserted effective.

Now $q^*A$ is an actual ample Cartier divisor on $X$, with

$$
(q^*A)^3=dA^3\le N(w_0)w_0.
\tag{12}
$$

Apply Birkar's same corollary to the smooth source with this divisor. The sources form an actual bounded family, and their Hodge numbers are uniformly bounded after smooth stratification. This proves the transfer theorem and (7).

The actual-target qualification is necessary to this argument. A birationally bounded model of the same target field, or a Hodge bound on a separate crepant model, does not by itself preserve the finite map or identify its smooth-locus fundamental group. Likewise, ordinary finiteness of $\pi_1(X)$ is an input to (11).

## The degree-one normalization defect

For the quartic realization (2), the raw ring $S[v]$ has degree-one part exactly $S_1=P$. Its normalization $B_P$ is the section ring of the actual Cartier polarization $A_P$. Hence

$$
g_P=\dim(B_P)_1-4
=h^0(T_P,A_P)-4
=\dim H^0(Y,L)^{\Gamma_P}-4
\ge0,
\tag{13}
$$

where invariants use the normalized frame linearization. Thus $g_P$ is an actual degree-one normalization correction, not the length of an unspecified conductor scheme.

Let $s:Z_P\to T_P$ be its produced smooth strict crepant model and put $D=s^*A_P$. This is nef and big, with $D^3=w$. The inherited Calabi–Yau vanishing, Riemann–Roch, and second-Chern nonnegativity give

$$
g_P+4=h^0(Z_P,D)
=\frac w6+\frac{c_2(Z_P)D}{12}
\ge\frac w6.
\tag{14}
$$

This proves the upper bound in (9). For the lower bound, the complete globally generated system of the ample $A_P$ is finite onto a nondegenerate threefold in $\mathbf P^{g_P+3}$. Its image has degree at least $g_P+1$. Multiplying by the positive map degree gives $w\ge g_P+1$.

Consequently bounded $g_P$ and bounded inherited Cartier volume $w$ are equivalent boundedness inputs up to (9). The case $g_P=0$ gives $w\le24$, even when the raw quartic presentation has normalization corrections in higher degrees. Equation (7) then bounds the original source volume and Hodge numbers independently of the possibly large frame group.

The fixed-frame symmetry criterion does not force $g_P$ to be bounded. This is the explicit remaining ring-theoretic production quantity in this route.

## Uniformity for a chain that retains the common frame

Suppose the actual field operations fit a chain

$$
\Pi=G_0\subseteq G_1\subseteq\cdots\subseteq G_\ell\subseteq\Gamma_P
$$

on the same smooth universal cover, with the same normalized four-frame and inherited polarization $L$. Each quotient $T_i=Y/G_i$ has its descended ample Cartier $A_i$, and

$$
X\longrightarrow T_i\longrightarrow T_P
$$

are actual finite maps. If the final inherited cube satisfies $A_\ell^3\le w_0$, apply the degree-independent theorem directly to $X\to T_\ell$. It bounds $X$, the total degree, and $|\pi_1(X)|$ without multiplying a sequence of Hodge constants. Equivalently, the maximal common quotient has $A_P^3\le A_\ell^3$ and gives the same uniform conclusion.

Changing to a new minimum selector on an intervening crepant model is a different operation. The inequality $\mu_{\rm mov}(Z_i)\le A_i^3$ does not turn a bound for that minimum into an upper bound for the inherited $A_i^3$. Such changes can also leave the fixed universal cover and its frame group. The present theorem does not automatically cover those selector-changing chains.

The construction preserves the original Cartier data through an actual finite quotient. It does not use a Wilson contraction; the previously established common-null-face obstruction to averaging Wilson rays remains in force. The universal Hodge problem remains open until a bounded common-quotient volume or normalization defect is produced, or another bounded alternative handles the sources for which the frame group supplies no proper quotient.
