# Torsion twist on an elliptic zero curve

Batch-thirty-six extension: [the ADE curve theorem](ade-curve-twist-torsion.md) applies the formal version of the elliptic zero-twist argument on a finite étale elliptic uniformization of the canonical stratum. It proves torsion of the occupied twist along ambient ADE curves and closes the occupied zero-radical endpoint across those curves. The form-free endpoint remains open.

Batch-thirty-five closure: [the Atiyah-square theorem](regular-foliation-atiyah-square-obstruction.md) excludes the remaining regular pattern (n1,n2)=(0,1) on the smooth R=0 endpoint. Only the form-free pattern (0,0) remains there. ADE ambient singular curves and general radical rank are outside that new theorem.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. The local result applies to an elliptic curve in a smooth threefold. Its endpoint application concerns zero curves in the smooth locus; no extension across an ADE ambient singular curve is assumed.

Batch-thirty-four update: [the remaining regular-foliation theorem](regular-null-foliation-dense-leaf.md) proves that every leaf in the smooth zero-radical occupied branch is Zariski dense and determines the transverse normal splitting of every actual null curve.

## Local statement

Let $C$ be a smooth elliptic curve in a smooth complex threefold $U$. Suppose its conormal bundle $V=N^*_{C/U}$ is semistable of degree zero and

$$
\det V\simeq\mathcal O_C.
\tag{1}
$$

Let $L$ be a line bundle on a neighbourhood of $C$ with $\deg L|_C=0$. Suppose that a nonzero holomorphic section $s$ of either $\Omega_U^1\otimes L$ or $T_U\otimes L$ vanishes along $C$, and that its zero scheme has no divisorial component near $C$. Then

$$
\boxed{L|_C\text{ is torsion in }\operatorname{Pic}^0(C).}
\tag{2}
$$

If $V=P\oplus P^{-1}$ for a nontorsion $P\in\operatorname{Pic}^0(C)$, the conclusion is stronger:

$$
\boxed{L|_C\simeq\mathcal O_C.}
\tag{3}
$$

Neither integrability nor a canonical-singularity assumption on the section's foliation is needed. The proof permits arbitrary vanishing multiplicity and nonreduced curve zero schemes. It uses a formal neighbourhood only to detect a divisorial zero; it does not claim convergence of a formal coordinate change.

## Elliptic bundle reduction

The degree-zero classification in [Atiyah, *Vector Bundles Over an Elliptic Curve*, Theorem 5, p. 432](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19) gives the following alternatives for the rank-two bundle $V$:

$$
V=P\oplus P^{-1},
\qquad\text{or}\qquad
V=F_2\otimes Q,\quad Q^2\simeq\mathcal O_C,
\tag{4}
$$

where $F_2$ is the nontrivial extension of $\mathcal O_C$ by itself. Semistability makes each summand of a decomposable $V$ have degree zero, and (1) gives the displayed inverse and square relations.

The cotangent restriction sequence is

$$
0\longrightarrow V\longrightarrow\Omega_U^1|_C
\longrightarrow\mathcal O_C\longrightarrow0.
\tag{5}
$$

Write $I=\mathcal I_C$. A nonzero section cannot vanish to every order along $C$, by the Krull intersection theorem in the local ring at a point where its germ is nonzero. Its first nonzero normal jet is therefore a nonzero global section of

$$
\operatorname{Sym}^n V\otimes\Omega_U^1|_C\otimes L|_C
\quad\text{or}\quad
\operatorname{Sym}^n V\otimes T_U|_C\otimes L|_C
\tag{6}
$$

for some $n\ge1$.

If every Jordan–Hölder line factor of $V$ is torsion, the same holds for every factor of the untwisted bundles in (6), by (5), duality and symmetric powers. If $L|_C$ were nontorsion, every line factor after twisting would be a nontrivial degree-zero line bundle, hence would have no section. Induction through a filtration would contradict (6). This proves (2) in this case.

The remaining case is $V=P\oplus P^{-1}$ with $P$ nontorsion. Then $H^1(C,P)=H^1(C,P^{-1})=0$, so (5) splits. Every factor of the untwisted bundles in (6) is a power of $P$. A nonzero section of (6) consequently forces

$$
L|_C\simeq P^k
\tag{7}
$$

for some integer $k$. It remains to prove $k=0$.

## Formal weight normalization

Choose local coordinates $t$ along $C$ and normal coordinate functions $x,y$, whose classes in $I/I^2$ span $P,P^{-1}$. Give them weights

$$
\operatorname{wt}(t)=0,\qquad
\operatorname{wt}(x)=1,\qquad
\operatorname{wt}(y)=-1.
\tag{8}
$$

Degree-zero line bundles on an elliptic curve admit locally constant transition functions, so these choices may use flat frames for $P$. Translation coordinates on the universal cover supply local frames of $T_C$ and $\Omega_C^1$.

There are formal coordinate changes fixing $C$ and formal changes of frame of $L$ such that all transition maps of the pair $(\widehat U_C,\widehat L)$ preserve the weights (8), while the action on the chosen line-bundle frame has weight zero. In particular the formal neighbourhood and the line bundle carry the action

$$
\lambda\cdot(t,x,y)=(t,\lambda x,\lambda^{-1}y).
\tag{9}
$$

Here is the order-by-order argument. First-order mixed changes in the base coordinate are controlled by $H^1(T_C\otimes V)=0$, so the linear transition maps can be chosen to preserve (8). At a subsequent normal order, assume this has been done at every smaller order. The nonzero-weight part of the next transition term is a Čech cocycle in the corresponding homogeneous piece of the sheaf of coordinate changes. That piece is a direct sum of line bundles $P^w$, where $w$ is its weight. For example, a monomial correction $x^ay^b\partial_t$ has weight $a-b$ and coefficient bundle $P^{a-b}$; corrections in the two normal coordinates have weights $a-b-1$ and $a-b+1$. Terms of a fixed order involve only finitely many such weights.

Every summand with $w\ne0$ has

$$
H^1(C,P^w)=0,
\tag{10}
$$

because $P$ is nontorsion. Thus all nonzero-weight cocycles at that order are coboundaries and can be removed by local coordinate changes of that order. The cocycle assertion uses only the already normalized lower orders: their compositions have weight zero, so they contribute no nonzero-weight error. The zero-weight terms are retained.

After the ambient transition maps are normalized at that order, the analogous changes in a line-bundle transition function lie in $\operatorname{Sym}^n V$. Its weight-$w$ piece is again a sum of $P^w$, so (10) removes every nonzero-weight term by local changes of frame. Begin with the restriction transition of $L|_C=P^k$ and continue this simultaneous induction. The changes at successive orders preserve the previous ones and converge in the $I$-adic topology. This proves (9), without requiring a formal retraction from $\widehat U_C$ to $C$.

More concretely, the resulting ambient transitions have the form

$$
\begin{aligned}
t_j&=f_{ij}(t_i)+\sum_{a\ge1}c_{ij,a}(t_i)(x_iy_i)^a,\\
x_j&=a_{ij}(t_i)x_i\left(1+\sum_{a\ge1}u_{ij,a}(t_i)(x_iy_i)^a\right),\\
y_j&=a_{ij}(t_i)^{-1}y_i\left(1+\sum_{a\ge1}v_{ij,a}(t_i)(x_iy_i)^a\right).
\end{aligned}
\tag{11}
$$

The initial $a_{ij}$ can be taken locally constant. Formula (11) records the allowed weights, not a claim that the retained coefficient functions vanish. The two formal axis divisors $x=0$ and $y=0$ are preserved by every transition.

## The section has one weight

The formal section $s$ decomposes into weight components for (9). This can be read on each finite normal jet, where there are finitely many weights, and then passed compatibly to the inverse limit. If a component of weight $w$ is nonzero, its first nonzero normal jet has a filtration with line factors

$$
P^{w+k}.
$$

For a one-form, $dx,dy,dt$ have weights $1,-1,0$ and their restriction line bundles are respectively $P,P^{-1},\mathcal O_C$. For a vector field, the corresponding weights and line bundles are the negatives. These observations give the same expression $P^{w+k}$ in both cases.

A nonzero section of a degree-zero line bundle on an elliptic curve requires that line bundle to be trivial. As $P$ is nontorsion, every nonzero component must therefore satisfy $w+k=0$. Hence the entire section is homogeneous:

$$
\boxed{\operatorname{wt}(s)=-k.}
\tag{12}
$$

This also explains why normalization of the line-bundle transition functions was included: the weight decomposition acts on the actual formal twisted section, rather than only on a selected leading polynomial.

## A nonzero weight creates a divisor of zeros

The hypothesis that $s$ vanishes along $C$ says that every coefficient of $s$ lies in $(x,y)$. Restrict those coefficients to the formal axis $y=0$. In the one-form case, a potentially nonzero term has one of the forms

$$
x^a\,dt,\qquad x^a\,dx,\qquad x^a\,dy,
\qquad a\ge1,
$$

whose weights are $a,a+1,a-1$, all nonnegative. In the vector-field case the corresponding weights of $x^a\partial_t,x^a\partial_x,x^a\partial_y$ are $a,a-1,a+1$, again all nonnegative. Thus a section of negative weight vanishes on the entire formal divisor $y=0$.

On the other formal axis $x=0$, the corresponding weights are all nonpositive. Therefore a section of positive weight vanishes on the entire formal divisor $x=0$.

If $k\ne0$, equation (12) gives such a formal divisor of zeros. At a point of $C$, further completion along the maximal ideal identifies the ambient ring with $\mathbf C[[t,x,y]]$. The completed coefficient ideal of $s$ is contained in one of the height-one ideals $(x)$ or $(y)$. Faithful flatness of completion then makes the original local zero ideal have height at most one. This contradicts the absence of a divisorial zero near $C$.

Consequently $k=0$, proving (3) and completing the local theorem.

## Endpoint restriction

Keep the square-null-prime-free canonical endpoint and notation of [null-form Koszul localization](null-form-koszul-isolated-defect.md):

$$
W=\mathbf RD+R,\qquad R=\operatorname{rad}q_D,
\qquad 0\ne\sigma\in H^0(Y,\Omega_Y^{[p]}(B)),\quad p=1,2,
\quad D^2B=0.
$$

Let $C$ be an irreducible component of the ordinary zero scheme $Z_\sigma$ lying in $Y_{\mathrm{reg}}$. The accepted localization and separation theorem makes $C$ smooth elliptic, makes $N_{C/Y}$ semistable of degree zero, and gives

$$
\det N_{C/Y}\simeq K_C\simeq\mathcal O_C,
\qquad B\cdot C=0.
$$

For $p=1$, apply the local theorem directly. For $p=2$, use the nowhere-vanishing volume form to identify $\sigma$ with a twisted vector field. In both cases its ordinary zero ideal agrees with the one already used in the localization theorem. Thus

$$
\boxed{\mathcal O_C(B)\text{ is torsion}.}
\tag{13}
$$

The endpoint form theorem writes $B=\beta D+M$ numerically, with $\beta>0$ and $M\in R$. Clear denominators, using numerical injectivity of the Picard group, to write

$$
aB=bD+M_0,
\qquad a,b>0,\quad M_0\in R\text{ an integral Cartier class}.
\tag{14}
$$

Since $\mathcal O_C(D)$ is nontorsion, (13)–(14) force

$$
\boxed{
\mathcal O_C(M_0)\otimes\mathcal O_C(bD)
\text{ is torsion},\qquad
\mathcal O_C(M_0)\text{ is nontorsion}.
}
\tag{15}
$$

In particular $M_0\ne0$. A smooth-locus zero curve therefore requires a nonzero radical class with a specified nontrivial restriction in $\operatorname{Pic}^0(C)$. Numerical annihilation $M_0C=0$ alone does not supply this relation.

If $B$ is rationally proportional to $D$, (15) is impossible. Therefore such a section has no zero in $Y_{\mathrm{reg}}$. Its zero scheme, if nonempty, is confined to the ADE singular curves. The present theorem makes no assertion about those curves.

## Smooth endpoint with zero radical

Suppose additionally that $Y$ is smooth and $R=0$. Every occupied degree is then a positive rational multiple of $D$. The preceding result and the accepted pure-curve zero theorem show that every occupied one-form or twisted vector field is everywhere nonvanishing.

There is no occupied one-form. Indeed, it would define a regular codimension-one foliation with normal line bundle $\mathcal O_Y(B)$. The Bott identity gives

$$
c_1(B)^2=0.
\tag{16}
$$

In this codimension-one situation, the identity follows directly from local first integrals. Conormal frames are $df_i$, and their transition functions depend only on $f_i$. The Čech one-forms $d\log g_{ij}$ representing the first Chern class all lie in the conormal line. Their cup product followed by exterior multiplication is zero, since the wedge of two local sections of the same line is zero. Thus $c_1(B)^2$ vanishes in $H^2(Y,\Omega_Y^2)$, and hence in degree-four cohomology on the smooth projective variety.

But $B$ is a positive rational multiple of $D$ and $D^2H>0$ for an ample $H$, contradicting (16). Therefore

$$
\boxed{Y\text{ smooth},\ R=0\quad\Longrightarrow\quad n_1=0,\ n_2\le1.}
\tag{17}
$$

The bound on $n_2$ uses the accepted wedge rule: two independent twisted vector fields produce a nonzero one-form. Thus the only patterns in this subcase are $(0,0)$ and $(0,1)$. In the latter, the unique twisted vector field generates a regular rank-one foliation whose canonical class is a positive rational multiple of $D$.

## Scope

The new result closes the smooth-locus elliptic-zero possibility for twists on the $D$ ray, and excludes the entire occupied one-form branch on a smooth endpoint with zero Hessian radical. It gives the stronger restriction (15) whenever a smooth elliptic zero curve exists at a general endpoint.

It does not force a form in the completely empty pattern $(0,0)$, prove algebraicity of the remaining regular rank-one foliation, bound the radical dimension or the exceptional rank, or treat a zero curve contained in the ADE singular locus. The formal axis argument detects divisorial zeros; it does not algebraize a foliation or construct a covering family of null curves.
