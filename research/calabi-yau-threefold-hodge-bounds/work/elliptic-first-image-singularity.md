# Elliptic centre on the actual first image

Date: 2026-10-27. Status: new generic singularity dichotomy for the normalized first image, pending separate mathematical review. A smooth generically reduced rank-zero elliptic base component produces a nonrational line on that normalization. Its transverse singularity is log canonical exactly when the two-torsion normal character is nontrivial and the actual second normal jet is nonzero. In that case it is Gorenstein simple elliptic of degree one, and the adjacent extracted prime has Cartier index two. Otherwise a rational divisor also contracts to the line; whenever the target is $\mathbf Q$-Gorenstein, the elliptic discrepancy is at most $-2$.

## Setting and result

Use the actual nonfibred minimum-selector source with $V=H^3\ge730$, and let $C$ be a **smooth** generically reduced one-section base component in the rank-zero branch of [the local geometry theorem](rank-zero-base-jet-geometry.md). Put

$$
L=H|_C,\qquad \deg L=1,\qquad
N^*_{C/X}=T^{\oplus2},\qquad
T=\mathcal O_C(p)L^{-1},\qquad T^2=\mathcal O_C.
\tag{1}
$$

The actual first-jet image $U$ has dimension two. Write

$$
V_1=H^0(X,H),\qquad K=\ker(V_1\to U)=H^0(X,I_C^2(H)).
\tag{2}
$$

The next actual normal-jet homomorphism is

$$
j_2:K\longrightarrow
H^0(C,\operatorname{Sym}^2N^*_{C/X}\otimes L)
\simeq H^0(C,L)\otimes\operatorname{Sym}^2\mathbf C^2.
\tag{3}
$$

Choose a generator $\tau$ of $H^0(C,L)$ and write $j_2=\tau\otimes\theta$, with

$$
\theta:K\longrightarrow H^0(\mathbf P^1,\mathcal O(2)).
\tag{4}
$$

The condition $\theta\ne0$ and its rank are independent of these choices.

Let $Y_0\subset\mathbf P(V_1^*)$ be the actual complete first image, let $\nu:Y\to Y_0$ be its normalization, and let $f:W\to Y$ be a smooth resolution of the actual first map. This is a birational morphism by [minimum-selector birationality](minimum-volume-birationality.md). It is not the full-ring ample contraction.

The two local blowups can be retained at the beginning of this resolution. Their first exceptional strict transform $D\simeq C\times\mathbf P^1$ has a line image

$$
\ell'\simeq\mathbf P^1\subset Y,
\qquad \nu|_{\ell'}:\ell'\xrightarrow{\sim}\ell\subset Y_0,
\tag{5}
$$

and $f|_D$ is the projection to $\ell'$. Let $\eta$ be its generic point. Then

$$
\boxed{Y\text{ is not rational at }\eta.}
\tag{6}
$$

More precisely, there is an exact dichotomy.

| Actual normal data | Adjacent exceptional divisor | Normalized first image at $\eta$ |
| --- | --- | --- |
| $T\ne\mathcal O_C$ and $\theta\ne0$ | Survives as a prime surface $P$ | Gorenstein simple elliptic of degree one; discrepancy of $D$ is $-1$ |
| $T=\mathcal O_C$ or $\theta=0$ | Contracts to $\ell'$ | If $Y$ is $\mathbf Q$-Gorenstein, the discrepancy of $D$ is at most $-2$ |

Thus, with log canonicity including its usual $\mathbf Q$-Gorenstein requirement,

$$
\boxed{
Y\text{ is log canonical at }\eta
\quad\Longleftrightarrow\quad
T\ne\mathcal O_C\text{ and }j_2\ne0.
}
\tag{7}
$$

In the first row the compatible canonical Weil divisor and the nonrationality module satisfy

$$
\boxed{
K_Y=2P\text{ near }\eta,\qquad
\operatorname{ind}_{\eta}(P)=2,\qquad
(R^1f_*\mathcal O_W)_\eta\simeq\kappa(\eta).
}
\tag{8}
$$

The last module is annihilated by the ideal of $\ell'$ at its generic point. Special points of the line are not controlled by this generic statement.

## Retaining the actual two-blowup neighborhood

Use the notation

$$
Y_1=\operatorname{Bl}_C X,
\qquad Y_2=\operatorname{Bl}_{\{p\}\times\mathbf P^1}Y_1.
$$

Let $D$ be the strict transform of the first exceptional divisor and let $G$ be the second exceptional divisor. The [local geometry theorem](rank-zero-base-jet-geometry.md#the-first-two-actual-blowups) gives

$$
\begin{gathered}
D\simeq C\times\mathbf P^1,\qquad
G\simeq\mathbb F_1,\qquad
A=D\cap G=\{p\}\times\mathbf P^1,\\
H_2|_D=\mathcal O_C\boxtimes\mathcal O_{\mathbf P^1}(1),\qquad
\mathcal O_D(D)=L^{-1}\boxtimes\mathcal O_{\mathbf P^1}(-1),\\
A^2=-1\text{ on }G,\qquad
H_2|_G=A+2h,
\end{gathered}
\tag{9}
$$

where $h$ is a ruling fibre. The actual transformed system is free on a neighborhood of $D$. Finish principalizing its base with centres outside that neighborhood. Thus $W\to Y_2$ is an isomorphism near $D$, and all the data in (9) remain valid there. This step uses smoothness of $C$: both initial blowups are smooth.

Near $D$, the canonical divisor determined by the original Calabi–Yau volume form is

$$
K_W=D+2G.
\tag{10}
$$

Further exceptional divisors are disjoint from $D$. The free final moving system agrees with $H_2$ in this neighborhood. No nefness is asserted for $H_2$ on all of $Y_2$.

The morphism from $D$ to $Y_0$ is its projection to the line $\ell$. Since $\nu$ is finite, the connected curve $C\times\{t\}$ has a single image point in $Y$. On affine charts this factors the morphism through $\mathbf P^1$, because the projection $C\times\mathbf P^1\to\mathbf P^1$ has structure-sheaf pushforward $\mathcal O_{\mathbf P^1}$. The resulting map $\mathbf P^1\to Y$ is a closed immersion: its composition with the finite map $\nu$ is the closed immersion of the line. This proves (5).

## Atomicity excludes an additional source divisor

An original prime divisor $Q\subset X$ cannot have first image contained in $\ell$. Otherwise the $r-2$ independent linear coordinates vanishing on $\ell$ would all vanish on $Q$, giving

$$
h^0(X,H-Q)\ge r-2>1.
\tag{11}
$$

This contradicts section atomicity. The first system is defined at the generic point of $Q$ because it has no fixed divisor.

Now consider an exceptional curve in the fibre over the generic point $\eta$ of $\ell'$. Spreading it out over an open part of $\ell'$ produces a prime divisor on $W$ mapping to $\ell'$. By (11), that divisor must also be exceptional over $X$.

The only prime divisors exceptional over $X$ that meet $D$ near this generic fibre are $D$ and $G$, by (9)–(10) and the choice of later centres. Consequently

$$
\boxed{
G\text{ survives as a surface on }Y
\quad\Longrightarrow\quad
\operatorname{Supp}f^{-1}(\eta)=C_{\kappa(\eta)}.
}
\tag{12}
$$

Indeed the fibre is connected because $Y$ is normal and $f$ is proper birational. Any additional component would have to connect to the displayed elliptic curve; the first component meeting it would spread out to an excluded divisor. Conversely, if $G$ contracts to $\ell'$, its general fibre supplies an additional exceptional curve meeting that elliptic curve at $p$.

Equation (12) is a statement about reduced support. It does not identify the scheme-theoretic fibre with the reduced elliptic curve.

## The second normal jet decides the adjacent image

A section belonging to $K$ vanishes on $D$. Its first coefficient normal to $D$ lies in

$$
H^0\bigl(D,H_2|_D\otimes N^*_{D/W}\bigr)
=H^0(C,L)\otimes H^0(\mathbf P^1,\mathcal O(2)).
\tag{13}
$$

This coefficient is exactly (3). If $D_1$ denotes the first exceptional divisor on $Y_1$ and $\mu_2:Y_2\to Y_1$ the second blowup, then

$$
H_2-D=\mu_2^*(H_1-D_1).
\tag{14}
$$

Thus the second blowup leaves the original second normal coefficient unchanged, under the natural identifications.

Restrict a section of $K$ to $G$. It vanishes on $A$, so it belongs to

$$
H^0(G,H_2|_G-A)=H^0(G,2h).
$$

Restriction to $A$ identifies this three-dimensional space with $H^0(A,\mathcal O_A(2))$. Its coefficient along $A$ is precisely

$$
\tau(p)\theta(s).
\tag{15}
$$

If this coefficient vanishes, the restriction would belong to $H^0(G,-A+2h)=0$, since that line bundle has negative degree on every ruling fibre. Therefore

$$
\dim\operatorname{im}\bigl[V_1\to H^0(G,H_2|_G)\bigr]
=2+\operatorname{rank}(\tau(p)\theta).
\tag{16}
$$

The first two sections are independent already on $A$. A degree-one line bundle on a smooth elliptic curve has its unique section vanish at $p$ exactly when it is $\mathcal O_C(p)$. By (1),

$$
\tau(p)=0\quad\Longleftrightarrow\quad T=\mathcal O_C.
\tag{17}
$$

If (16) is two, the image of $G$ is the line $\ell$. If it is at least three, the image is a surface: a curve image would contain the whole line, hence equal it and have coordinate section space of dimension two. This proves the image criterion in the table.

In the surviving-surface case a general original member has an ordinary double point $A_1$ at $p$. Indeed, some section in $K$ has a nonzero quadratic normal term at $p$, by $\tau(p)\theta\ne0$. In local coordinates with $C=(u,v)=0$ and parameter $t$ on $C$, the other two actual jets are $tu$ and $tv$. For a general pair $(a,b)$ the nonzero quadratic normal term does not vanish on the line $au+bv=0$. Varying its coefficient therefore makes the full quadratic form $t(au+bv)+Q(u,v)$ nondegenerate. This is an open condition on the actual complete section space.

## Nonrationality and the single-curve case

Pass to the transverse local surface

$$
g:Z=W\times_Y\operatorname{Spec}\mathcal O_{Y,\eta}
\longrightarrow\operatorname{Spec}R,
\qquad R=\mathcal O_{Y,\eta},\quad k=\kappa(\eta).
\tag{18}
$$

After an algebraic closure of $k$ if needed, this is a regular surface resolution with a smooth elliptic exceptional curve $E$ satisfying

$$
E^2=-1,\qquad \mathcal O_E(-E)=L_k.
\tag{19}
$$

The sequence for $E$ gives a surjection

$$
H^1(Z,\mathcal O_Z)\twoheadrightarrow H^1(E,\mathcal O_E)=k.
\tag{20}
$$

Here $H^2(Z,\mathcal O_Z(-E))=0$ because the proper morphism $g$ has fibres of dimension at most one and affine base; see [Stacks, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T). This proves (6) without a $\mathbf Q$-Gorenstein assumption.

Suppose now the first row of the table holds. By (12), $E$ is the entire reduced exceptional support. We use the following direct descent fact:

$$
\boxed{
\mathcal M\text{ invertible on }Z,\quad
\mathcal M|_E\simeq\mathcal O_E
\quad\Longrightarrow\quad
\mathcal M\simeq\mathcal O_Z.
}
\tag{21}
$$

For the proof, the successive kernels for restriction to $nE$ are $L_k^n$, and $H^1(E,L_k^n)=0$ for $n\ge1$. The section $1$ on $E$ consequently lifts compatibly to every thickening $nE$. The $E$-adic and $\mathfrak m_R\mathcal O_Z$-adic filtrations are cofinal, since their ideals have the same radical. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC) identifies these lifts with a section in $H^0(Z,\mathcal M)^{\wedge}$. Restriction to $E$ factors through reduction modulo $\mathfrak m_R$, which completion preserves. Thus an actual section of $\mathcal M$ restricts to $1$. Its zero locus is proper over the local scheme $\operatorname{Spec}R$ and misses its closed fibre. Every nonempty closed subset of that local scheme contains its closed point, so the zero locus is empty. This proves (21).

Apply (21) to $\omega_Z(E)$, whose restriction is $\omega_E=\mathcal O_E$. Its triviality shows that the compatible canonical divisor on $R$ is Cartier and

$$
K_Z=g^*K_R-E.
\tag{22}
$$

A normal surface ring is Cohen–Macaulay, so its invertible canonical module makes it Gorenstein. Its minimal resolution has the sole exceptional curve $E$, smooth elliptic of square $-1$; this is a simple elliptic singularity of degree one. The terminology and its standard surface invariants are recorded in [Okuma–Watanabe–Yoshida, §2.4](https://arxiv.org/pdf/1407.1590#page=3). Formula (22), with a smooth coefficient-one exceptional boundary, also directly proves log canonicity and discrepancy $-1$.

The sequences for $nE$ further give

$$
H^1(nE,\mathcal O_{nE})\xrightarrow{\sim}H^1(E,\mathcal O_E)=k
\qquad(n\ge1).
\tag{23}
$$

These are $R$-linear identifications, with $\mathfrak m_R$ acting by zero. Formal functions proves $R^1g_*\mathcal O_Z\simeq k$, as asserted in (8).

## The adjacent prime has index two

In the same case put $F=G|_Z$ and $P=g(F)$. The volume-form canonical divisor (10) becomes

$$
K_Z=E+2F,\qquad FE=1,
\qquad\mathcal O_E(F+E)=T_k.
\tag{24}
$$

Its pushforward gives the compatible equality $K_R=2P$. The exact Cartier criterion is

$$
\boxed{mP\text{ is Cartier on }\operatorname{Spec}R
\quad\Longleftrightarrow\quad T_k^m=\mathcal O_E.}
\tag{25}
$$

If $mP$ is Cartier, write $g^*(mP)=mF+aE$. Intersecting with $E$ gives $a=m$, and restriction to $E$ gives the necessary condition in (25). Conversely, that condition makes $\mathcal O_Z(m(F+E))$ trivial by (21). Pushing forward a corresponding principal divisor shows that $mP$ is principal on the local base. Since $T$ has exact order two in this branch, (25) proves its stated index. It also gives

$$
g^*(2P)=2F+2E,
$$

consistent with (22) and (24).

The scheme-theoretic fibre has not been replaced by $E$ in this calculation. Such a replacement would make $\mathfrak m_R\mathcal O_Z=\mathcal O_Z(-E)$ and would globally generate the degree-one line bundle $L_k$ on $E$, which is impossible. Cofinality of filtrations, rather than equality of their first terms, is what formal functions requires.

## A contracted adjacent divisor forces discrepancy at most minus two

Suppose instead that $G$ maps to $\ell'$. Its generic fibre supplies another exceptional curve meeting $E$. Assume $R$ is $\mathbf Q$-Gorenstein. Pass from (18) to the minimal surface resolution by contracting exceptional rational $(-1)$-curves.

No such contraction can meet $E$: the two-by-two intersection matrix of $E$ and a meeting $(-1)$-curve would fail to be negative definite. Hence $E$ retains square $-1$. Not every other exceptional curve can disappear, because the last one would have to meet $E$. On the minimal resolution, choose an exceptional curve $B$ meeting $E$, and put

$$
b=-B^2,\qquad c=EB\ge1,\qquad g_B=p_a(B)\ge0.
$$

Negative definiteness gives $b>c^2$.

Write the discrepancy vector as $a$ and the exceptional intersection matrix as $Q$. Adjunction gives $Qa=k$, where $k_i=K_ZE_i\ge0$ on the minimal resolution. The inequality includes singular exceptional curves: the only integral curve with negative canonical degree and negative square would be a smooth rational $(-1)$-curve, already removed. Negative definiteness and nonnegative off-diagonal entries imply $a_i\le0$. For example, if $a_+$ is its positive part, then $a_+^{\mathsf T}Qa<0$ whenever $a_+\ne0$, contradicting $a_+^{\mathsf T}k\ge0$.

Retaining only the equations for $E$ and $B$ therefore gives

$$
\begin{pmatrix}-1&c\\c&-b\end{pmatrix}
\begin{pmatrix}a_E\\a_B\end{pmatrix}
\ge
\begin{pmatrix}1\\b+2g_B-2\end{pmatrix}.
\tag{26}
$$

The inverse matrix has nonpositive entries. Consequently

$$
\begin{aligned}
a_E
&\le-\frac{b+c(b+2g_B-2)}{b-c^2}\\
&\le-2,
\end{aligned}
\tag{27}
$$

where the last inequality follows from

$$
b+c(b+2g_B-2)-2(b-c^2)
=(c-1)(b+2c)+2cg_B\ge0.
$$

The discrepancy of $E$ is unchanged by the removed $(-1)$-curves, so this is the discrepancy of the original divisor $D$ over $Y$. It proves the second row and completes (7). In particular, the trivial normal character forces failure of log canonicity on the actual normalized first image; it does not force a contradiction on the smooth source.

## The surviving embedded surface has degree at most three

In the first row let $P_0=\nu(P)\subset Y_0$ and $q=\operatorname{rank}\theta\in\{1,2,3\}$. Its coordinate span has dimension $q+1$, by (16). The restricted system on $G=\mathbb F_1$ has no fixed curve: the only possible fixed curve has class $A+h$ and leaves the two-dimensional ruling pencil, whereas its actual section dimension is now at least three.

Resolve its finite base points on this surface. The map to the prime $P\subset Y$ is birational because $Y$ is normal and $f$ is proper birational. The restriction of the finite birational normalization $\nu$ to $P$ need not be birational. Put $e=[\mathbf C(P):\mathbf C(P_0)]$ and $A_Y=\nu^*\mathcal O_{Y_0}(1)$. Then

$$
1\le A_Y^2P=e\deg P_0=(A+2h)^2-\sum m_i^2
=3-\sum m_i^2\le3.
\tag{28}
$$

This uses the ample line bundle $A+2h$ on $G$, not nefness of $H_2$ on the threefold. The nondegenerate surface degree bound and the dimension of the complete scroll system give the list

| $q$ | Embedded surface $P_0$ | Restricted base cluster on $G$ |
| --- | --- | --- |
| $1$ | A plane, covered with generic degree $e\in\{1,2,3\}$ | $3-e$ simple points, allowing infinitely near points |
| $2$ | An integral quadric in $\mathbf P^3$ | One simple point |
| $2$ | A nonnormal cubic in $\mathbf P^3$, normalized by $\mathbb F_1$ | Empty |
| $3$ | The cubic scroll $\mathbb F_1\subset\mathbf P^4$ | Empty |

In the last three rows, the nondegenerate degree bound gives $\deg P_0\ge2$, so (28) forces $e=1$. For the cubic $\mathbf P^3$ row, the map is finite because its pullback hyperplane bundle is ample. If that cubic were normal, this finite birational map would be an isomorphism. Adjunction would then give $K_{\mathbb F_1}=-(A+2h)$, contradicting $K_{\mathbb F_1}=-2A-3h$. Thus it is nonnormal. The prime $P$ on the normalized threefold can partially normalize $P_0$; they are not silently identified in this row. In the plane row, two restricted simple base points occur precisely when $e=1$; finite birationality of $\nu$ alone does not supply that condition.

## The actual quadric constraint

Choose lifts $x,y\in V_1$ of a basis of $U$. Every actual quadratic relation has a unique decomposition

$$
q=x\alpha+y\beta+q_K,
\qquad \alpha,\beta\in K,\quad q_K\in\operatorname{Sym}^2K,
\tag{29}
$$

because its restriction to the actual image line is zero. Taking the first coefficient normal to $D$ gives

$$
x\theta(\alpha)+y\theta(\beta)=0.
\tag{30}
$$

Thus there is a linear form $\lambda\in H^0(\mathbf P^1,\mathcal O(1))$ such that

$$
\boxed{\theta(\alpha)=y\lambda,\qquad
\theta(\beta)=-x\lambda.}
\tag{31}
$$

The vertex of $q$ meets $\ell$ exactly when $\alpha,\beta$ are linearly dependent. If $\lambda\ne0$, their images under $\theta$ are independent, so its vertex avoids $\ell$. Consequently a hypothesis that every actual rank-six relation has a vertex point on $\ell$ forces $\lambda=0$ for each such relation. It does not imply their vertices contain the whole line, and $\lambda=0$ does not imply dependence of $\alpha,\beta$.

For $q=3$ in the surface table, use cubic-scroll coordinates $x,y,b_0,b_1,b_2$. Its ideal is generated by

$$
xb_1-yb_0,\qquad xb_2-yb_1,\qquad b_0b_2-b_1^2.
\tag{32}
$$

The first two have nonzero syzygy (31). Hence every rank-six relation with vertex meeting $\ell$ restricts to a multiple of the third relation on the scroll's span. Similarly, if $P_0$ is a smooth quadric, any relation with nonzero restriction to its span has vertex disjoint from $\ell$: that restriction is a nonzero multiple of its nonsingular quadric equation. These are actual restriction conditions; they do not construct a rank-six relation satisfying the desired nonzero condition.

## Remaining global implication

The result identifies the failure of a proposed log-canonical extension to the actual first image. Trivial torsion or a zero second normal jet forces a non-log-canonical or non-$\mathbf Q$-Gorenstein centre. The other branch has a controlled degree-one simple elliptic centre and an adjacent prime with index two and projective degree at most three.

The [coefficient-one quartic theorem](coefficient-one-fixed-quartic-bound.md) independently identifies the global primitive quartic correction when all positive canonical fixed coefficients are one. The length-one nonrationality module in (8) is compatible with one elliptic contribution, but no identification of that module with the global primitive quartic space is asserted here. Such an identification would require control at special points and of the other exceptional image.

Nothing here bounds the number of lines, forces $\theta\ne0$, or makes $Y$ a crepant Calabi–Yau model. In particular, the effective canonical divisor $2P$ in (8) retains the extraction already detected by [the first-image normalization obstruction](degree-one-normalization-base-obstruction.md). Its hyperplane degree cannot be used as a smaller Calabi–Yau selector volume. Intrinsically singular genus-one $C$ also remains outside the singularity dichotomy proved here.
