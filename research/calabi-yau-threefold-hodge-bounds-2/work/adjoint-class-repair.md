# A second canonical class with a controlled source field

Date: 2026-10-28. Continuation from batch bd9e8da.

The actual birational conductor model produces a different, unscaled canonical-subtraction system in the fibre sector specified below. Its complete moving divisor has cube at most $V-30$. For $V\ge7003$, its source field has degree at most six outside the inherited Hodge-sum-$42$ alternative. Every proper output belongs to a uniformly Hodge-bounded source class. This construction does not require equality of the first global base ideal with the intrinsic relative ideal.

The mechanism is an exact inverse-bicanonical calculation, followed by the new bound on the whole source base scheme. It imposes every required discrepancy condition before taking the complete system. In the narrower first global-repair sector, the section loss improves from 168 to 17 and the moving cube improves to $V-48$ throughout $V\ge730$.

## Actual source and fibre sector

Retain the exact smooth Picard-one, ample free minimum, one-generator, degree-one line-conductor source of [birational-conductor-production.md](birational-conductor-production.md#actual-source-and-divisor). Write

$$
V=H^3\ge730,\qquad
r=h^0(X,H)=\frac{2V+c}{12}\ge\frac V6,
\qquad c=c_2(X)H\ge0.
$$

The smooth inverse conductor is an elliptic curve $D_0$ with $H D_0=2$. On the actual blowup,

$$
\pi:W=\operatorname{Bl}_{D_0}X\longrightarrow X,\qquad
E=\operatorname{Exc}(\pi),\qquad
K_W=E,\qquad M_W=\pi^*H-E,
\tag{1}
$$

the divisor $M_W$ is generated and big. Its Stein morphism is small and birational, with $M_W=f^*P$ for ample generated Cartier $P$ on the normal target.

First suppose every nontrivial scheme fibre is a reduced degree-one line. The [intrinsic width theorem](conductor-base-production.md#formal-normal-form-for-a-reduced-degree-one-fibre) gives its finite width $n_i$ and intrinsic relative inverse-canonical evaluation ideal $\mathfrak c$. The actual smooth principalization

$$
b:T\longrightarrow W,\qquad
F=K_T-b^*K_W,\qquad
\mathfrak c\mathcal O_T=\mathcal O_T(-F)
\tag{2}
$$

exists independently of the global base ideal. Put

$$
M=b^*M_W,\qquad
A=M-K_T,\qquad B=M-2K_T.
\tag{3}
$$

The same construction and the broad field conclusion also allow disjoint reduced conic fibres of the following proved types in [global-conductor-repair.md](global-conductor-repair.md):

* the standard $\mathcal O(-2)\oplus\mathcal O(-2)$ type;
* the $\mathcal O(-1)\oplus\mathcal O(-3)$ type;
* the nondegenerate smooth-conic torsor normal form, obtained by the stated finite flat base change of the standard type.

The rank-one quadratic torsor, reducible conics, and doubled lines are not included in this extension. The local quotient calculation for the allowed conics is recorded below. All selected intrinsic centres are $M$-null, and the companion principalization has the canonical discrepancy (2).

Let $t=\operatorname{rank}\theta_2\le6$ be the rank of the actual second normal-jet map. The source identities are

$$
h^0(X,\mathcal I_{D_0}^2(H))=r-6,\qquad
h^0(X,\mathcal I_{D_0}^3(H))=r-6-t.
\tag{4}
$$

Define the actual new space and field by

$$
U_3^\sharp=H^0(T,B)\subseteq H^0(X,\mathcal I_{D_0}^3(H)),
\qquad
K_3=\mathbf C(s/s_0:s\in U_3^\sharp).
\tag{5}
$$

The superscript records the extra infinitely-near canonical conditions. This space need not be the full third source-jet kernel.

## Produced field theorem

In the stated fibre sector,

$$
\boxed{\operatorname{codim}_{H^0(X,H)}U_3^\sharp\le168.}
\tag{6}
$$

For $V\ge7003$, either the Hodge sum is at most $42$, or the complete system (5) has a three-dimensional image and

$$
\boxed{
1\le[\mathbf C(X):K_3]\le6,\qquad
Q^3\le V-30,
}
\tag{7}
$$

where $Q$ is its actual generated moving divisor on a smooth resolution of its whole base ideal. In particular $Q$ is integral nef and big.

The field is nested in the earlier second conductor field:

$$
K_3\subseteq K_2\subseteq\mathbf C(X).
\tag{8}
$$

Neither properness of (8) nor nefness of the original divisor $B$ is assumed. The bounded-degree conclusion is obtained from the corrected complete system, not the formal cube of $M-2K_T$.

## The exact local inverse-square ideal

Use the reduced degree-one width-$n$ normal form with coordinates $(u,x,z)$ on one chart and

$$
y=z^n-ux,\qquad
v=u^{-1},\qquad y'=u^2y
\tag{9}
$$

on the other. Its canonical line bundle is $\rho^*\mathcal O_{\mathbf P^1}(1)$.

On the width-one total-bundle model $\operatorname{Tot}(\mathcal O(-1)\oplus\mathcal O(-2))$, the inverse-square canonical module is generated over the affine contraction ring by $y$ and $x^2$. A contributing fibre monomial with a $y$ factor is divisible by $y$ with a regular-function quotient. A monomial without $y$ must have at least two $x$ factors.

The width-$n$ model is the specified finite flat base change. Flat base change for direct images transports these generators; the precise general input is [Stacks Project, Lemma 30.5.2](https://stacks.math.columbia.edu/tag/02KH). Consequently, if $\mathfrak c_2$ is the intrinsic relative evaluation ideal of $\mathcal O_W(-2K_W)$,

$$
\boxed{
\mathfrak c=(x,z^n)=(x,y),\qquad
\mathfrak c_2=(x^2,y)=(x^2,z^n-ux).
}
\tag{10}
$$

The square required by the second canonical subtraction is smaller than this intrinsic inverse-square ideal.

The regular sequence $x,y$ gives

$$
(x^2,y)/(x,y)^2\simeq\mathcal O_W/(x,y),
$$

locally via the class of $y$. The transition $y'=u^2y$ identifies the quotient with the degree-two line bundle on

$$
\mathbf P^1\times\operatorname{Spec}\mathbf C[z]/(z^n).
$$

Twisting by $-2K_W$ cancels that line bundle. The $M_W=f^*P$ twist is trivial over the formal contraction point. Thus

$$
\boxed{
(\mathfrak c_2/\mathfrak c^2)\otimes
\mathcal O_W(M_W-2K_W)
\simeq
\mathcal O_{\mathbf P^1}\otimes\mathbf C[z]/(z^n).
}
\tag{11}
$$

Its global section dimension is exactly $n$. This is an intrinsic statement; a formal coordinate change need not preserve the marked original exceptional surface.

The principalization also gives

$$
\boxed{b_*\mathcal O_T(-2F)=\mathfrak c^2.}
\tag{12}
$$

Indeed the $j$-th transverse valuation has weights $v_j(x)=j$, $v_j(z)=1$ and canonical coefficient $j$. The last inequality $na+b\ge2n$ says exactly that a monomial $x^az^b$ belongs to

$$
(x^2,xz^n,z^{2n})=(x,z^n)^2.
$$

Those monomials satisfy every earlier valuation inequality as well. Thus no unspecified integral-closure replacement is used in (12).

Every global section of $M_W-2K_W$ factors through the intrinsic relative evaluation module. Equations (11)–(12) therefore give an exact left portion

$$
0\longrightarrow H^0(T,B)
\longrightarrow H^0(W,M_W-2K_W)
\longrightarrow\bigoplus_i\mathbf C[z_i]/(z_i^{n_i}).
\tag{13}
$$

Surjectivity of the last arrow is not asserted. If $w=\sum_i n_i$, then

$$
\boxed{h^0(T,B)\ge r-6-t-w.}
\tag{14}
$$

These are unscaled degree-one sections in the $M$-grading, with the entire discrepancy square imposed.

## The allowed conic quotient

The corresponding local data supplied by the smooth-conic calculation are

| Reduced conic type | Intrinsic $\mathfrak c$ | Intrinsic $\mathfrak c_2$ | Twisted quotient dimension |
| --- | --- | --- | --- |
| Standard $(-2,-2)$ | $(x,y)$ | $(x,y)^2$ | $0$ |
| Nondegenerate torsor of width $n$ | $(x,z^n)$ | $(x,z^n)^2$ | $0$ |
| $(-1,-3)$ | $(y,x^2)$ | $(y^2,xy,x^4)$ | $1$ |

For the last row, inverse-canonical monomials have canonical base degree two, and inverse-square monomials have base degree four. This gives the displayed generators. The quotient by $(y,x^2)^2$ is generated by $xy$ and annihilated by $(x,y)$. Its degree-four transition is cancelled by the twist $-2K_W$, so it is $\mathcal O_{\mathbf P^1}$.

For the first row the two normal coordinates both have base degree two, so the inverse-square ideal is exactly the square. The nondegenerate torsor follows by the same flat-base-change argument. The companion principalizations give (12) in these cases too.

If $w_{2,j}$ denotes the generic length of the intrinsic ideal along an allowed conic, the total section loss $\lambda$ in the analogue of (13) satisfies

$$
\lambda\le\sum_i n_i+2\sum_jw_{2,j}.
\tag{15}
$$

This coarse inequality accommodates all three rows. It makes no assertion about the inverse-square ideal of an excluded fibre type.

## The whole base scheme bounds the loss

Let $\mathscr B_X$ be the full source base scheme of $H^0(X,\mathcal I_{D_0}^2(H))$. The new [global base-presentation theorem](global-conductor-repair.md) gives

$$
\boxed{\deg_{2H}\mathscr B_X\le324.}
\tag{16}
$$

Its precise presentation is useful. Killing the $r-6$ actual linear sections leaves six degree-one variables and the one quadratic generator. The monic quadratic relation in that generator first produces a finite flat double cover of $\mathbf P^5$, with polarization fifth power two. The remaining relations have degree at most three. Four general containing cubics cut a proper complete-intersection curve of $H$-degree $2\cdot3^4=162$, giving (16). The argument retains the whole base scheme, including its embedded and nilpotent structure.

Along $D_0$, the source ideal is contained in $\mathcal I_{D_0}^2$. Its generic transverse colength is therefore at least three. Since $H D_0=2$, this contributes at least $12$ to (16).

Away from $D_0$, the blowup $W\to X$ is an isomorphism. Global evaluation factors through intrinsic relative evaluation. Thus each intrinsic width thickening is contained in the actual source base scheme at its generic point. A degree-one fibre maps to a source curve of $H$-degree one; a reduced conic has $H$-degree two. Consequently

$$
12+2\left(\sum_i n_i+2\sum_jw_{2,j}\right)
\le\deg_{2H}\mathscr B_X\le324,
$$

and hence

$$
\boxed{\lambda\le156.}
\tag{17}
$$

The companion contains a further refinement; the coarser bound (17) suffices here. It does not use $\mathfrak b(|M_W-K_W|)=\mathfrak c$, a nonzero second-jet rank, or global nefness of $A$.

Combining (4), (13), and (17) proves

$$
h^0(T,B)\ge r-6-t-\lambda\ge r-168,
$$

which is (6).

## The actual moving cube and degree

Resolve the complete system $|B|$ by $a:Y\to T$, with

$$
a^*B=Q+G,\qquad G\ge0,
$$

where $Q$ is its generated moving divisor. The canonical divisor of the transported source form is effective, so

$$
a^*M-Q=2a^*K_T+G\ge2a^*K_T.
\tag{18}
$$

Every intrinsic centre is $M$-null. Therefore

$$
M^3=V-6,\qquad M^2K_T=4.
\tag{19}
$$

Both $a^*M$ and $Q$ are nef. Writing $\mu=V-6$, equation (18) gives $(a^*M)^2Q\le\mu-8$. The nef Khovanskii–Teissier inequality then gives

$$
Q^3\le\frac{(\mu-8)^3}{\mu^2}
=\mu-24+\frac{192}{\mu}-\frac{512}{\mu^2}
<V-29
\tag{20}
$$

for $V\ge730$. Since $Q$ is integral,

$$
\boxed{Q^3\le V-30.}
\tag{21}
$$

All additional base curves, points, and divisorial factors are retained in $G$. No formal cube of the possibly non-nef $B$ has entered the estimate.

For $V\ge7003$, equation (6) supplies more than six actual source sections. Minimum-selector atomicity excludes a fixed source prime, and the inherited subsystem theorem gives either Hodge sum at most $42$ or a threefold image. In the latter case the image is nondegenerate and has degree at least $r-171$. If its field degree is $e$, then

$$
e(r-171)\le Q^3\le V-30.
\tag{22}
$$

For $e\ge7$, the inequality $r\ge V/6$ would force

$$
\frac{7V}{6}-1197\le V-30,
\qquad V\le7002.
$$

This proves (7). For the remaining range $730\le V\le7002$, the original ample Cartier volume is already bounded; no new numerical Hodge constant for that inherited bounded-polarization alternative is assigned here.

## Every proper output is Hodge bounded

The [bounded-codimension proper-field theorem](second-conductor-repair.md#the-bounded-codimension-proper-field-theorem) applies to every actual source subspace in this one-generator ring with fixed codimension, no fixed source prime, and degree at most six. In the range $V\ge7003$, equations (5)–(7) supply these data with codimension at most 168. Source atomicity supplies the fixed-prime condition; no atomicity on the nonminimal model $T$ is used.

Consequently there is a constant $B_{168}$, independent of the source, such that

$$
\boxed{
K_3\ne\mathbf C(X)
\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le B_{168}.
}
\tag{23a}
$$

This includes uniruled and rationally connected outputs. The common theorem retains the full base scheme in the fixed weighted ambient space and bounds its conormal and the common span of every Rees-exceptional image. For large source section dimension, source atomicity then gives $\kappa_{\rm exc}=0$; the complementary bounded-section sector is already bounded. Its separate residue-and-character argument treats the nonuniruled branch. No numerical value for $B_{168}$ is assigned here.

The more explicit estimate below remains specific to the nonuniruled branch.

The actual space (5) is contained in $H^0(X,\mathcal I_{D_0}^3(H))$ and has source codimension at most 168. It therefore has parameters $(a,k)=(3,168)$ in [the general subsystem theorem](second-conductor-repair.md#the-general-subsystem-statement).

Its two threshold inequalities are

$$
18k+56-8a=3056,\qquad 12k+96=2112,
$$

both below $7003$. If the output field is proper and nonuniruled, that theorem gives

$$
\boxed{c\le2028,\qquad h^{1,1}(X)+h^{2,1}(X)\le12169.}
\tag{23}
$$

Equation (23a) closes every proper output, while (23) supplies the numerical constant only when that output is nonuniruled. Properness is still a separate issue. The degree-one outcome is permitted by (7); extraction control in (23a) comes from the full bounded-codimension theorem, not solely from the degree bound.

## The sharper first global-repair sector

Suppose now that all nontrivial fibres are reduced degree-one lines and that the whole global first base ideal equals $\mathfrak c$. The established repair makes $A=M-K_T$ free and big. With $\widetilde E=b^*E$,

$$
A^3=V-24,\qquad
(A|_{\widetilde E})^2=8-w.
\tag{24}
$$

The actual restricted section space has dimension $t=\operatorname{rank}\theta_2$ and generates $A|_{\widetilde E}$. A general original ruling fibre has degree two.

If its image is a surface, its nondegenerate degree is at least $t-2$, so $8-w\ge t-2$. If its image is a curve, its square is zero, hence $w=8$; the original ruling has degree two on that curve, forcing $t\le3$. A point image is impossible. Therefore

$$
\boxed{t+w\le11,\qquad h^0(T,B)\ge r-17.}
\tag{25}
$$

Each width blowup has an $M$-null centre of canonical degree one and normal degree minus three. The exact intersections are

$$
M^2K_T=4,\qquad MK_T^2=-2,\qquad K_T^3=0,
\qquad A^2K_T=8.
\tag{26}
$$

On the resolution of $|B|$, one has $a^*A-Q\ge a^*K_T$. Since $A$ is now nef, with $\alpha=A^3=V-24$,

$$
Q^3\le\frac{(\alpha-8)^3}{\alpha^2}<V-47,
\qquad
\boxed{Q^3\le V-48.}
\tag{27}
$$

The image degree is at least $r-20$. Degree at least seven would imply $V\le552$. Hence the field degree is at most six throughout $V\ge730$, outside the same Hodge-$42$ alternative.

For a proper nonuniruled output, $(a,k)=(3,17)$ in the general subsystem theorem gives the sharper Hodge-sum bound

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)\le1297.}
\tag{28}
$$

The bounded-codimension proper-field theorem also applies with codimension 17, so every proper output in this sharper sector is uniformly Hodge bounded. The constant 1297 is retained only for its nonuniruled branch.

There is also an actual positive-adjoint candidate on $Y$:

$$
N_Y=K_Y+Q
=a^*A+K_{Y/T}-G.
\tag{29}
$$

It is big because $K_Y^\Omega\ge0$ and $Q$ is big. Its section ring injects into $R(T,A)$: the positive term is exceptional over the normal smooth $T$, and the negative term only imposes conditions. Therefore

$$
\boxed{\operatorname{vol}(N_Y)\le V-24.}
\tag{30}
$$

No nefness of $N_Y$ is claimed. The known first admissible pair gives only $\mu_{\rm adj}(X)\le V-6$, not equality. Thus neither (27) nor (30) is silently identified with a smaller admissible minimum.

## A degree-one algebraic construction

The section space is also accessible from the actual multiplication data. The conductor canonical module has generators in degrees $0,1,1$. After dividing by its degree-zero canonical section, write

$$
\omega_{R(M_W)}=J=R+R\xi+R\eta,
\qquad \deg\xi=\deg\eta=1.
$$

The inverse-square reflexive module is $(R:J^2)$. Its degree-one elements are exactly those $h\in R_1$ satisfying

$$
h\xi,h\eta\in R_2,\qquad
h\xi^2,h\xi\eta,h\eta^2\in R_3.
\tag{31}
$$

Membership is tested at the height-one valuations of the normal section ring. Taking the reflexive hull of $J^2$ does not change the colon. The resulting kernel is the actual space $H^0(W,M_W-2K_W)$; equations (11)–(13) then impose its finite-dimensional discrepancy conditions.

The inverse-canonical module has no nonzero piece in degree at most zero. Products of two nonzero global inverse-canonical sections consequently have degree at least two. The unscaled sections constructed here are supplied by (31) and the exact loss bound, rather than by multiplying first-adjoint sections and doubling the source class. This kernel description does not assert sheaf generation.

## Remaining scope

The new complete system changes the canonical class and graded ring. It supplies an actual integral nef-big moving divisor on its resolution and a degree-at-most-six source field in the stated fibre sector, without the previously required first global base-ideal equality. Every proper field output is uniformly Hodge bounded by the bounded-codimension theorem. The narrower sector supplies the sharper section, cube, and positive-adjoint-volume estimates.

The excluded fibre types still require their intrinsic inverse-square comparison. Properness of the new field and global nefness of $B$ or $N_Y$ are not produced universally; the birational output remains open. The construction does not push a noncrepant moving cube back to the Calabi–Yau source as an equal movable volume, and does not apply a crepant integral-transport theorem to the packed or conductor blowup. An unrestricted bound for $\mu_{\rm adj}$ or for Hodge numbers remains open.
