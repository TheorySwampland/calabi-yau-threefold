# A smooth centre at a cA nef endpoint

Date: 2026-10-27. Status: a new local classification and saturation consequence, with complete arguments in the stated scope, pending separate mathematical review. At a one-prime generic-$A_1$ nef endpoint, full small-transition saturation excludes every singular centre point of cA type. The residual factor in the cA equation is allowed to vanish, so the exceptional conic may split and an additional middle node may occur. Singular centre points of cD or cE type remain outside the argument. The initially appended Wilson-based smooth-centre claim has been withdrawn in light of the Brown–Wemyss counterexample discussed below; the cA proof does not use that claim.

## Result

Use the setting of [the normalized-blowup production theorem](singular-centre-normalized-blowup-production.md). Thus

$$
f:X\longrightarrow Z
\tag{1}
$$

is a projective crepant semismall morphism from a smooth projective strict Calabi–Yau threefold, its only exceptional prime is $E$, its reduced image $B=f(E)$ is integral, the generic transverse type is $A_1$ with geometrically connected rational fibre, and $-E$ is $f$-nef. The normalization of $B$ need not be rational.

Assume full small-transition saturation on every projective flop model over the carried target, as in [the nodal-saturation theorem](zero-label-rank-two-nodal-saturation.md). The two consequences used here are:

* Every actual projective small target is nodal.
* Every primitive projective small contraction contracts exactly one curve to exactly one ordinary double point.

Let $b\in B$ be a point with a cA hypersurface germ, meaning that analytic coordinates give

$$
(Z,b)=\{xy=h(z,w)\}\subset(\mathbf C^4,0).
\tag{2}
$$

Then

$$
\boxed{B\text{ is smooth at }b.}
\tag{3}
$$

In particular, if every point of $B$ is of cA type, the whole centre is smooth. This strengthens the exact-equation exclusion of $xy=z^2w^2$ in the normalized-blowup note. It does not classify cD or cE enhancements, produce a divisorial smoothing, or preserve a marked attachment through a change of relative chamber.

## The plane-curve factor

The reduced one-dimensional singular locus of $Z$ is exactly $B$. Indeed, resolving any other singular curve from the smooth source would require an exceptional divisor dominating that curve. There is no such second divisor. Isolated singularities away from $B$ are irrelevant here.

Factor the nonzero convergent power series $h$ into irreducible factors. A curve component of the singular locus of (2) is given by $x=y=0$ and a repeated factor of $h$. Its generic transverse type is $A_{m-1}$ when that factor has multiplicity $m$. Consequently the generic-$A_1$ hypothesis gives

$$
h=q^2r,
\qquad q,r\in\mathbf C\{z,w\},
\qquad q\text{ reduced},\quad r\text{ reduced or a unit},\quad(q,r)=1,
\tag{4}
$$

where the analytic branches of $q=0$ are all branches of the same global integral curve $B$. A unit factor is included in $r$. The reduced centre ideal is

$$
I_B=(x,y,q).
\tag{5}
$$

No assumption that $r(0)$ is nonzero has been made.

## The ordinary blowup is already normal

The production theorem gives

$$
I_B\mathcal O_X=\mathcal O_X(-E)
\tag{6}
$$

and a small crepant map from $X$ to the normalization of $W=\operatorname{Bl}_B Z$. In the present cA presentation, no normalization is needed. The three ordinary blowup charts are

$$
\begin{array}{c|c|c}
\text{chart}&\text{equation}&\text{exceptional divisor}\hline
x&xs=q(z,w),\quad y=xs^2r(z,w)&x=0\\
y&yt=q(z,w),\quad x=yt^2r(z,w)&y=0\\
q&uv=r(z,w),\quad x=qu,\quad y=qv&q=0.
\end{array}
\tag{7}
$$

For example, the $x$-chart is the graph closure with $s=q/x$; its domain equation is $xs=q$, and $y=xs^2r$ follows from $xy=q^2r$. The other two charts follow in the same way, so these are charts of the ordinary Rees blowup, without extra components.

Each chart is a hypersurface. In the first two charts its possible singular locus is given by the two displayed fibre coordinates and the gradient of the reduced plane-curve equation $q$; it is isolated. In the third chart the same assertion holds with $r$, while a unit $r$ gives a smooth chart. Thus every chart satisfies $S_2$ and is regular in codimension one. Hence $W$ is normal, and the actual factorization furnished by (6) is

$$
X\xrightarrow{\pi}W\longrightarrow Z,
\tag{8}
$$

with $\pi$ small and crepant. The exceptional divisor $F$ of $W\to Z$ is Cartier and $\pi^*F=E$.

Nodal saturation applies to this actual small morphism. Suppose for contradiction that $B$ is singular at $b$, so $dq(0)=0$. The $x$-chart has a singularity

$$
xs=q(z,w)
\tag{9}
$$

at its origin. For (9) to be an ordinary double point, the quadratic part of $q$ must have rank two. The analytic Morse lemma in the two variables therefore supplies coordinates with

$$
q=zw.
\tag{10}
$$

Thus any possible singular centre in this cA scope is an ordinary crossing. Write $p_x,p_y$ for the two distinct nodes from the first two charts. In homogeneous coordinates $[X:Y:Q]$ on the exceptional plane, they are $[1:0:0]$ and $[0:1:0]$.

There is at most one further singular point over $b$. It lies in the $q$-chart and can occur only at $u=v=z=w=0$. Call it $p_0$ when it exists. Nodal saturation says that it too is an ordinary double point; equivalently, in this case $r(0)=dr(0)=0$ and the quadratic part of $r$ is nondegenerate. If $r(0)\ne0$, or if $r$ vanishes smoothly at $0$, there is no $p_0$.

## The normalized fibre relation

Let $C_x,C_y\subset X$ be the two small-resolution curves above $p_x,p_y$, and let $C_0$ be the curve above $p_0$ when that point exists. Let $D$ be the cycle with coefficient one on each strict transform of an irreducible component of the exceptional fibre $W_b$. That fibre is the plane conic

$$
XY=r(0)Q^2.
\tag{11}
$$

Accordingly, $D$ has one component when $r(0)\ne0$ and two components when $r(0)=0$.

Normalize the integral surface $E$. Its proper morphism factors through the connected smooth normalization $\widetilde B$ of $B$:

$$
\widetilde E\longrightarrow\widetilde B\longrightarrow B.
\tag{12}
$$

The first map is flat: the normal integral surface is torsion-free over every local discrete valuation ring on $\widetilde B$. Its complete fibre cycles are numerically equivalent. In particular, the pushforwards to $X$ of the fibres over the two preimages of $b$ have the same class, denoted by $\gamma$.

The two cycles have the following form for a partition $\{x,y\}=S\sqcup S^c$:

$$
\gamma
=[D]+\epsilon[C_0]+\sum_{j\in S}[C_j]
=[D]+\epsilon[C_0]+\sum_{j\notin S}[C_j],
\qquad
\epsilon=\begin{cases}1,&p_0\text{ exists},\\0,&\text{otherwise}.
\end{cases}
\tag{13}
$$

Here the $C_0$ term is omitted when it does not exist. The local multiplicity checks establishing (13) are given below. They are needed because a zero of $r$ changes the central conic and can create the extra node.

If $S$ or $S^c$ were empty, (13) would imply $[C_x]+[C_y]=0$, contrary to positivity of an ample divisor on the projective $X$. Hence each part has one element, and

$$
\boxed{[C_x]=[C_y]\ne0\quad\text{in }N_1(X).}
\tag{14}
$$

The equality uses that both analytic branches belong to the same global integral centre. For different global centre components, their generic fibre classes need not agree.

## The local multiplicity check

At $p_x$ the equation and exceptional divisor are

$$
xs=zw,\qquad F=(x=0).
\tag{15}
$$

One small-resolution chart is

$$
x=a,\qquad z=b,\qquad w=\lambda a,\qquad s=\lambda b.
\tag{16}
$$

In the complementary chart, with $\mu=\lambda^{-1}$, these become

$$
w=a',\qquad s=b',\qquad x=\mu a',\qquad z=\mu b'.
\tag{17}
$$

The two normalized surface branches of $F$ are locally $\mu=0$ and $a'=0$. The small curve belongs to just the latter branch as a complete curve. On that branch, the base parameter $z=\mu b'$ has both the strict conic component and the small curve with multiplicity one. On the former branch, the parameter $w=a'$ gives only the strict conic component. The other small resolution exchanges the two assignments. Thus $C_x$ occurs with coefficient one in exactly one branch fibre. The identical calculation at $p_y$ gives the assertion for $C_y$.

Away from these end nodes, the two surface branches are $z=0$ and $w=0$ inside $uv=r(z,w)$. Coprimality in (4) ensures that $r(0,w)$ and $r(z,0)$ are not identically zero. Each branch is a normal surface of the form

$$
uv=r(0,w)\quad\text{or}\quad uv=r(z,0),
\tag{18}
$$

possibly with an isolated $A$-type surface singularity. Its fibre over the branch origin is reduced along the generic point of each component of (11), proving the coefficient-one assertion for $D$.

It remains to check a possible $p_0$. The nondegenerate quadratic part of $r$ permits analytic coordinates $\zeta,\eta$ with $r=\zeta\eta$, so the node is $uv=\zeta\eta$. In one chart of either small resolution, after exchanging coordinates when needed, write

$$
u=a,\qquad \zeta=b,\qquad \eta=\lambda a,\qquad v=\lambda b.
\tag{19}
$$

Since $z,w$ are also local coordinates on the plane, they have expansions

$$
z=\alpha b+\beta\lambda a+O((a,b)^2),\qquad
w=\gamma b+\delta\lambda a+O((a,b)^2),
\qquad\alpha\delta-\beta\gamma\ne0.
\tag{20}
$$

For a general nonzero $\lambda$, the two linear forms in $a,b$ are independent. Thus $z,w,\lambda$ are coordinates near the generic point of $C_0$. The two normalized branches $z=0$ and $w=0$ both contain $C_0$, and their respective base parameters $w$ and $z$ vanish on it to order one. No divisor is introduced by the small resolution, so these are precisely the branch strict transforms. Possible remaining surface singularities are isolated and do not change their generic fibre multiplicities. Hence $C_0$ contributes once to each complete normalized fibre, and cancels in (13).

## The saturated contradiction

Apply [global wall exposure](nonordinary-small-face-orthogonality.md#global-visibility-of-a-local-wall) to the existing small morphism $X\to W$. A generic global divisor on the common annihilator of the nonzero equal classes in (14) can be made nef by ordinary-node flops over $W$. Its zero face gives an actual projective primitive small contraction whose exceptional locus contains the two marked curves. Any further curves on that same numerical ray only enlarge its exceptional locus.

The contraction therefore cannot be the single-ODP exception. The [primitive small-transition theorem](small-transition-null-prime-decrease.md#a-primitive-small-contraction-gives-a-new-eligible-step) gives a permitted smoothing, contradicting full primitive saturation. This proves (3).

Nodality alone does not supply this contradiction: it first reduces the plane singularity to a node, and primitive saturation then excludes the equal pair. Both parts of the saturation hypothesis are used.

## Withdrawal of the primitive-factor source claim

An initial version of this note invoked [Wilson, Proposition 3.1](https://arxiv.org/pdf/alg-geom/9707007#page=14) to supply smooth centres for the primitive factors in [the generic-facet theorem](generic-facet-one-prime-factor.md#the-primitive-factor). That inference is withdrawn. [Brown–Wemyss, *The classification of smooth 3-fold flops*, Example 9.13, Proposition 9.14 and Remark 9.17](https://arxiv.org/pdf/2610.31073#page=49), submitted 2026-10-22, explicitly identify the unrestricted historical claim as false and exhibit a smooth crepant divisor-to-curve blowup with singular centre:

$$
Y=\{x^5-3x^2yz+xy^3+z^3-t^2=0\},
\qquad I_C=(t,xz-y^2,x^2y-z^2,x^3-yz).
\tag{21}
$$

The centre is parametrized by $(x,y,z,t)=(s^3,s^4,s^5,0)$. Its origin is a cE$_6$ point of $Y$, while the other centre points have transverse $A_1$ type. The construction is a projective morphism over an affine algebraic target, with a formal version in Proposition 9.14; it does not construct a compact projective strict Calabi–Yau threefold.

Thus the smooth-centre caveat in the generic-facet note must remain. The local counterexample invalidates the historical classification input; a compact exclusion would require a separate global argument. Nothing in the cA proof above depends on Wilson's assertion, and (21) lies outside its cA hypothesis.

## The remaining interface

For the one-prime nef endpoint, an unresolved singular centre must now lie at an enhancement outside the cA normal form. In the cDV setting this leaves cD and cE points, where the Hessian has rank one and the factorization $xy=q^2r$ is unavailable. No exclusion of those points follows from the plane-curve argument.

For a selected primitive factor, smoothness of its new centre remains an additional requirement. The unresolved multiple-prime issue includes producing an appropriate factor with that property while retaining the required attachment and degree information, together with any needed generic-fibre hypothesis. The cA theorem supplies no uniform Hodge bound by itself.
