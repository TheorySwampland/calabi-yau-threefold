# Source codimension at the adjoint minimum

Date: 2026-10-28. Continuation from batch f2a94a1.

A fixed-codimension source subsystem cannot compete at the global adjoint minimum in the high-volume regime. Every big Cartier class retaining a codimension-$k$ subsystem with three-dimensional image has volume at least $V/6-k-3$. The existing sublinear point objective therefore forces the source codimension of such a minimizer to grow at least as $V/6-O(V^{3/4})$. Hypothetical nefness of a fixed-codimension positive adjoint does not remove this obstruction.

Every fixed further canonical subtraction can nevertheless be carried out in the original, unscaled source section space. The full discrepancy conditions have uniformly bounded cost in every order, including the rank-one smooth-conic sector. The resulting complete volumes satisfy an explicit upper bound, and every proper higher field is Hodge bounded by the fixed-codimension theorem. These systems serve as field selections and improvements of nonminimal conductor presentations.

There is a concrete next operation after a birational third output. In the established all-line global-repair sector, the fourth source-jet system has codimension at most 41; for $V\ge1417$ it has degree at most six and generated moving cube at most $V-72$. If its field is still the original field, its positive adjoint is big with complete volume less than $V-47$. Nefness of that adjoint is not proved. Even if obtained, this fixed-codimension class would remain above the global adjoint minimum for sufficiently large $V$.

## Actual model and higher complete system

Retain the smooth strict Picard-one, ample free minimum, one-quadratic-generator, degree-one conductor source used in [adjoint-class-repair.md](adjoint-class-repair.md#actual-source-and-fibre-sector), including $V=H^3\ge730$ and $0\le c_2(X)H\le2V$. Set

$$
r=h^0(X,H)\ge V/6,\qquad
\pi:W=\operatorname{Bl}_{D_0}X\longrightarrow X,
\qquad
K_W=E,\qquad M_W=\pi^*H-E.
$$

The inverse conductor $D_0$ is smooth elliptic, with $H D_0=2$ and semistable degree-zero normal bundle. The generated $M_W$ defines the actual small birational morphism.

Assume every nontrivial scheme fibre is reduced and irreducible. These fibres are the reduced lines and smooth conics in the established scheme-fibre list. Their intrinsic inverse-canonical principalization is supplied by [global-conductor-repair.md](global-conductor-repair.md) and the completed rank-one calculation in [conductor-global-generation.md](conductor-global-generation.md#the-rank-one-conic-inverse-square). Write

$$
b:T\longrightarrow W,\qquad
F=K_T-b^*K_W,\qquad
\mathfrak c\mathcal O_T=\mathcal O_T(-F).
\tag{1}
$$

The centres are actual smooth curves. Equality between the whole global base ideal and $\mathfrak c$ is not assumed. Put

$$
M=b^*M_W,\qquad K=K_T^\Omega\ge0,\qquad
\mu=M^3=V-6,\qquad M^2K=4.
\tag{2}
$$

For every integer $j\ge1$, take the complete, corrected system

$$
B_j=M-jK,\qquad
U_j^\sharp=H^0(T,B_j)
\subseteq H^0(X,\mathcal I_{D_0}^{j+1}(H)),
\qquad
\mathbb K_j=\mathbf C(s/s_0:s\in U_j^\sharp).
\tag{3}
$$

Thus $j=2$ is the corrected third source system, while $j=3$ is the corrected fourth source system. These are degree-one spaces with respect to the retained source polarization. Neither $H$ nor $M$ is multiplied.

## A minimum requires growing source codimension

**Theorem.** Let $U\subseteq H^0(X,H)$ have dimension $m=r-k$, and suppose its rational map has three-dimensional image. Let $D$ be a big Cartier divisor on any normal projective model of the same function field. Suppose $H^0(D)$ contains $U$ after multiplication by one common rational section, preserving its ratios. Then

$$
\boxed{\operatorname{vol}(D)\ge m-3=r-k-3\ge V/6-k-3.}
\tag{3a}
$$

**Proof.** Resolve the base ideal of the retained subsystem of $|D|$. Its moving divisor $Q$ is generated and big, and the pulled-back $D-Q$ is effective. The $m$ independent sections give a nondegenerate threefold image in $\mathbf P^{m-1}$, of degree at least $m-3$. Hence

$$
\operatorname{vol}(D)\ge Q^3
=\deg(\phi_U)\deg(\phi_U(Y))\ge m-3.
$$

This proves the statement without a nefness assumption on $D$. $\square$

The positive adjoint $K_Y+Q$ retains $U$ by multiplication with the nonzero source volume form. Every subsequent model preserving its degree-one section space and ratios retains the same lower bound. More generally, discarding only a fixed additional number of sections merely increases $k$ by that fixed number.

In the retained high-volume residual sector, the [optimized actual point replacement](point-capacity-repair.md#result-and-scope) gives

$$
\mu_{\rm adj}(X)\le
\nu_{\rm pt}(V):=8V^{3/4}+32V^{5/8},
\qquad V^{1/4}\ge1600.
$$

Consequently an adjoint minimizer retaining $U$, or a proposed competitor with volume at most that minimum, must satisfy

$$
\boxed{
k\ge r-\nu_{\rm pt}(V)-3
\ge\frac V6-8V^{3/4}-32V^{5/8}-3.
}
\tag{3b}
$$

For every fixed $k$, the right side eventually exceeds $k$. Thus no fixed-codimension third or higher system can lower the global adjoint minimum in the high-volume regime, even after a successful nef repair retaining that system. This leaves its proper-field alternative intact and does not prevent improvement of a nonminimal conductor pair of cube close to $V$.

## Uniform section cost for every reduced irreducible fibre

Let $C_i$ be a reduced fibre, with intrinsic width $w_i$ and canonical degree $\kappa_i=K_WC_i\in\{1,2\}$. The whole source-base estimate gives

$$
\sum_i\kappa_iw_i\le154.
\tag{4}
$$

All its conormal summands have degree between zero and four. The intrinsic ideals satisfy

$$
\boxed{\mathcal I_{C_i}^{w_i+1}\subseteq\mathfrak c.}
\tag{5}
$$

For a line or nondegenerate conic torsor, this follows from $\mathfrak c=(x,z^{w_i})$. For the standard $(-1,-3)$ conic it follows from $\mathfrak c=(y,x^2)$, with width two. In the rank-one conic charts,

$$
\mathfrak c=(ux+z^n,z^\ell x,x^2),
\qquad
w_i=n+\min(\ell,n).
$$

The ideal contains $x^2$ and $z^{w_i}$; hence $(x,z)^{w_i+1}\subseteq\mathfrak c$. The second chart has the same containment. These are the actual formal ideal identities in the cited principalization theorem, and faithful flatness gives the algebraic containments.

Taking powers and pulling to (1) yields

$$
\mathcal I_{C_i}^{\,j(w_i+1)}
\subseteq\mathfrak c^j
\subseteq b_*\mathcal O_T(-jF).
\tag{6}
$$

The second inclusion alone suffices; no formula for the intrinsic inverse-$j$ module of every conic is required.

On $W$, the uncorrected space is

$$
H^0(W,M_W-jK_W)
=H^0(X,\mathcal I_{D_0}^{j+1}(H)).
$$

The conductor thickening has $(j+1)(j+2)$ sections: its successive quotients are $\operatorname{Sym}^qN_{D_0/X}^*\otimes H|_{D_0}$ for $0\le q\le j$, each with $2(q+1)$ sections. Surjectivity of restriction from $X$ is unnecessary for the resulting codimension bound.

Impose the additional vanishing order $N_i=j(w_i+1)$ in (6). On $C_i\simeq\mathbf P^1$, the relevant twist has degree $-j\kappa_i$. Ignoring that negative twist only increases the jet-space dimension. Since each conormal summand has degree at most four,

$$
h^0\!\left(
\operatorname{Sym}^qN_{C_i/W}^*
\otimes\mathcal O_{C_i}(-j\kappa_i)
\right)
\le(q+1)(4q+1).
$$

The exact sequences of the infinitesimal-neighbourhood filtration therefore bound the image loss by

$$
p(N_i):=\sum_{q=0}^{N_i-1}(q+1)(4q+1)
=\frac{N_i(8N_i^2+3N_i-5)}6.
\tag{7}
$$

By (4), there are at most 154 fibres and $N_i\le155j$. One explicit, deliberately coarse bound is consequently

$$
\boxed{
\operatorname{codim}_{H^0(X,H)}U_j^\sharp
\le k_j^{\rm all}:=(j+1)(j+2)+154\,p(155j).
}
\tag{8}
$$

This is a fixed cubic polynomial bound for each order. It covers all reduced irreducible fibres and uses no first global-generation equality. Reducible conics and doubled fibres remain outside this statement.

For any fixed $j$, the fixed-codimension source-presentation theorem also bounds the whole source base scheme of (3), including nilpotent and embedded structure. Thus neither the source codimension nor the base is replaced by an unspecified formal subsystem when the order is increased.

## Exact cost in the all-line sector

When every nontrivial fibre is a reduced degree-one line, one can replace (8) by an exact local quotient calculation. Write $w=\sum_iw_i\le154$.

On the width-one model $\operatorname{Tot}(\mathcal O(-1)\oplus\mathcal O(-2))$, fibre coordinates $x,y$ have weights one and two. The intrinsic evaluation ideal of the inverse-$j$ canonical module is

$$
\mathfrak c_j=(x^ay^b:a+2b\ge j).
\tag{9}
$$

Indeed a monomial contributes a coefficient section of $\mathcal O_{\mathbf P^1}(a+2b-j)$, and this line bundle is generated precisely in the displayed range. Width $n$ is the retained finite flat base change $h=z^n$, so flat base change transports this entire module; see [Stacks Project, Lemma 30.5.2](https://stacks.math.columbia.edu/tag/02KH).

Every discrepancy valuation is retained in

$$
b_*\mathcal O_T(-jF)=\mathfrak c^j.
\tag{10}
$$

On a width-$n$ chart, $\mathfrak c=(x,z^n)$. At the $q$-th extraction the valuation weights are $(q,1)$ and the coefficient of $F$ is $q$. The last inequality $na+b\ge jn$ selects exactly $(x,z^n)^j$ and implies all preceding valuation inequalities.

For width one, the twisted quotient is the direct sum

$$
(\mathfrak c_j/\mathfrak c^j)(-jK_W)
\simeq
\bigoplus_{\substack{a,b\ge0\\a+b<j\\a+2b\ge j}}
\mathcal O_{\mathbf P^1}(a+2b-j).
$$

All summands have nonnegative degree. Its section dimension is

$$
h_j=\sum_{q=\lceil j/2\rceil}^{j-1}
\binom{2q-j+2}{2},
$$

or equivalently

$$
\boxed{
h_{2r}=\frac{r(r+1)(4r-1)}6,\qquad
h_{2r+1}=\frac{r(r+1)(4r+5)}6.
}
\tag{11}
$$

For orders $1,\ldots,6$ these are $0,1,3,7,13,22$. The first cohomology vanishes. Under the width-$n$ flat base change the section module is tensored with a free rank-$n$ extension of $\mathbf C[h]$, so its dimension becomes $nh_j$.

The corrected complete space is the kernel of the map from the full unscaled conductor-jet space to these local quotients. Hence

$$
\boxed{
\operatorname{codim}U_j^\sharp
\le(j+1)(j+2)+wh_j
\le k_j^{\rm line}:=(j+1)(j+2)+154h_j.
}
\tag{12}
$$

No surjectivity of the quotient map is asserted. Formula (12) imposes the full power $jF$ before taking the source field.

The multiplication description is also finite in each order. If the actual canonical module is identified with $R+R\xi+R\eta$, with generator degrees $0,1,1$, the inverse-$j$ degree-one kernel is

$$
\left\{h\in R_1:
h\xi^a\eta^b\in R_{1+a+b}
\text{ for every }a+b\le j\right\}.
\tag{13}
$$

The local quotient then imposes the additional discrepancy conditions. Tests use actual multiplication only through degree $j+1$; they are not products of $j$ degree-one inverse-canonical sections.

## The bound controls complete volume

For a big $B_j$,

$$
\boxed{
\operatorname{vol}(B_j)
\le\Phi_j(\mu):=\frac{(\mu-4j)^3}{\mu^2}.
}
\tag{14}
$$

In the ranges used below $\mu>4j$. Take a nef Fujita approximant $A'$ on a modification $a:Y\to T$, with $a^*B_j=A'+G$ and $G\ge0$. Since $a^*M$ is nef,

$$
(a^*M)^2A'\le M^2B_j=\mu-4j.
$$

Khovanskii–Teissier gives $(A')^3\le\Phi_j(\mu)$. Taking the supremum over the approximants proves (14). The volume-approximation input is [Lazarsfeld–Mustaţă, *Convex bodies associated to linear series*, §3](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Laz.Mustata.CBALS.pdf).

Resolve the whole complete base ideal of (3):

$$
a_j:Y_j\longrightarrow T,\qquad
a_j^*B_j=Q_j+G_j,
\qquad G_j\ge0,
$$

where $Q_j$ is the integral generated moving divisor. Its nef mixed intersections give the same estimate. If $\mu>48j^2$, then

$$
\Phi_j(\mu)
=\mu-12j+\frac{48j^2}{\mu}-\frac{64j^3}{\mu^2}
<\mu-12j+1.
$$

Therefore

$$
\boxed{Q_j^3\le V-6-12j.}
\tag{15}
$$

Both (14) and (15) retain every further base condition. The non-nef formal cube $(M-jK)^3$ is not substituted for a volume.

There is also a complete positive-adjoint comparison:

$$
K_{Y_j}+Q_j
=a_j^*B_{j-1}+K_{Y_j/T}-G_j.
$$

Since the positive term is exceptional over normal $T$, pushforward gives multiplicative injections in every degree:

$$
\boxed{
R(Y_j,K_{Y_j}+Q_j)\hookrightarrow R(T,B_{j-1}).
}
\tag{16}
$$

When $Q_j$ is big, its positive adjoint is big because $K_{Y_j}^\Omega\ge0$. Thus

$$
\boxed{
\operatorname{vol}(K_{Y_j}+Q_j)
\le\operatorname{vol}(B_{j-1})
\le\Phi_{j-1}(\mu).
}
\tag{17}
$$

Here $B_0=M$ and $\Phi_0(\mu)=\mu$. This is an injection and an inequality, not section-ring equality or a nefness assertion.

## A fixed-order selection theorem

Use $k_j=k_j^{\rm all}$ in the full reduced-irreducible sector, or $k_j=k_j^{\rm line}$ in the all-line sector. Fix $j$, and assume

$$
V\ge730,\qquad
V-6>48j^2,\qquad
V>42k_j+90-72j.
\tag{18}
$$

The constructed space has at least six sections. It is an actual unscaled source subsystem, so the retained image-dimension theorem gives either Hodge sum at most $42$ or a nondegenerate threefold image. In the latter case the image degree is at least $r-k_j-3$.

Writing $e_j=[\mathbf C(X):\mathbb K_j]$, equation (15) gives

$$
e_j(r-k_j-3)\le V-6-12j.
$$

If $e_j\ge7$, then $r\ge V/6$ contradicts the last inequality in (18). Hence

$$
\boxed{1\le e_j\le6.}
\tag{19}
$$

Source minimum atomicity excludes a fixed source prime. Because $j$ and $k_j$ are fixed, every proper output in (19) is uniformly Hodge bounded by [the fixed-codimension proper-field theorem](second-conductor-repair.md#the-bounded-codimension-proper-field-theorem). The lower-volume complement to (18) is likewise in a bounded-polarization class. No numerical all-proper Hodge constant is assigned.

For example, in the all-line sector $j=3$ has $k_3=482$. For

$$
\boxed{V\ge20119}
$$

the actual fourth source system has degree at most six and moving cube at most $V-42$, outside the bounded alternative. If its field is still $\mathbf C(X)$, this is an actual birational generated model. Its positive adjoint has complete volume at most

$$
\frac{(V-14)^3}{(V-6)^2}<V-29.
\tag{20}
$$

Thus a birational third output does not stop the construction: a further corrected system is produced with all of its source conditions.

## The sharper fourth system after the first global repair

Assume all fibres are reduced degree-one lines and the whole first global base ideal equals the intrinsic ideal. Then $A=M-K$ is free and big, with

$$
A^3=V-24,\qquad A^2K=8,\qquad t+w\le11,\quad w\le8,
$$

where $t=\operatorname{rank}\theta_2$. These are the actual first-repair identities.

For $j\ge2$, use the known rank of the second jet before bounding the remaining source jets. Equation (12) improves to

$$
\operatorname{codim}U_j^\sharp
\le(j+1)(j+2)-6+t+wh_j
\le k_j^{\rm free}:=(j+1)(j+2)+8h_j-3.
\tag{21}
$$

Fujita approximation with reference $A$ gives

$$
\operatorname{vol}(B_j)
\le\frac{(V-24-8(j-1))^3}{(V-24)^2}.
\tag{22}
$$

If $V-24>192(j-1)^2$, the integral moving cube is at most $V-24j$. The degree-six conclusion follows when also $V>42k_j^{\rm free}+126-144j$.

In particular,

$$
\boxed{
j=3,\quad k_3^{\rm free}=41,\quad V\ge1417
\quad\Longrightarrow\quad
e_3\le6,\quad Q_3^3\le V-72
}
\tag{23}
$$

outside the inherited Hodge-$42$ alternative. Every proper field in (23) is uniformly Hodge bounded. If it is birational, the positive-adjoint candidate satisfies

$$
\boxed{
\operatorname{vol}(K_{Y_3}+Q_3)
\le\frac{(V-32)^3}{(V-24)^2}<V-47.
}
\tag{24}
$$

This is a complete volume estimate on the actual smooth resolved model. It is not yet the cube of an admissible nef positive adjoint.

## What iteration selects and what remains

The complete spaces (3) are nested under the common canonical section, and

$$
\mathbb K_{j+1}\subseteq\mathbb K_j.
$$

For any fixed finite range, resolve all its base ideals together. The generated moving divisors are then ordered by effective differences, so their cubes are nonincreasing. No strict drop at every adjacent order is asserted. In a range where every field degree is at most six, there can be at most two strict field drops, since three would give degree at least eight.

For any prescribed absolute generated-volume deficit, choose a sufficiently large but fixed $j$ and apply (18). This gives a bounded proper-field alternative or a birational generated model achieving that deficit by (15). Equations (14), (16), and (17) also give arbitrary prescribed absolute deficits for complete positive-adjoint volumes at a sufficiently high fixed order.

Equivalently, for every fixed $J$ there is a Hodge bound such that a source escaping that bound must have $\mathbb K_1=\cdots=\mathbb K_J=\mathbf C(X)$ wherever the displayed constructions apply. This is a necessary condition on a hypothetical escaping sequence; it does not construct such a sequence.

The codimension cost grows cubically with the order in the width sector. The present estimates therefore do not force properness at a bounded order or a bounded final generated volume. A bound depending on $j$ cannot be applied uniformly after letting $j$ grow with $V$.

Finally, $K_{Y_j}+Q_j$ is big but not proved nef. Equations (3a)–(3b) show more than a missing nefness proof: at fixed order, even a ring-preserving admissible repair would have volume growing linearly with $V$ and could not compete with the available sublinear point objective. A global-minimum construction must discard a growing number of source sections or change the class in a way that does not retain this subsystem.

Generated volumes on these noncrepant models are not pushed back as equal volumes on the Calabi–Yau source. The remaining purpose of the fixed-order construction is to force a proper bounded field, or to improve a nonminimal presentation before a different selection. A uniformly bounded order of properness and an operation reaching the global adjoint minimum remain open.
