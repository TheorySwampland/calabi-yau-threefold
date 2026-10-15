# Uniform $A_n$ common contraction

Status: proof developed in this exploration; pending independent review. This note treats an actual projective contraction with several intersecting divisors. It does not assume a factorization through smooth primitive contractions, a linear quotient-bundle neighborhood, or a global smoothing supplied by a local calculation.

Batch-thirty-four update: [the crossed Schoen theorem](crossed-schoen-contraction.md) realizes singular-curve crossings in an actual compact family, globalizes every crossing section, and controls all smoothing components. Arbitrary crossing gluings remain outside that new scope.

## Result

Let $X$ be a smooth projective complex threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Let

$$
f:X\longrightarrow Y
$$

be a projective crepant birational contraction. Suppose that its entire singular and exceptional geometry has the following form.

* $\operatorname{Sing}Y=C$ is a smooth connected projective curve of genus $q$.
* At every point of $C$, the analytic pair $(Y,C)$ is a product of a surface singularity of type $A_n$ with a smooth curve germ, with the same $n\geq1$ everywhere.
* The diagram local system is split: the $n$ exceptional components are individually defined over $C$. Thus $E_i\to C$ is a smooth $\mathbf P^1$-bundle, adjacent components meet in a section, and nonadjacent components are disjoint.
* The morphism is the relative minimal surface resolution in these local product charts. In particular, there are no additional exceptional components over points.

Transition functions between the local charts may be nonlinear and need not preserve a global retraction to $C$.

Write $h=h^{2,1}(X)$ and $\rho=h^{1,1}(X)$. The following conclusions hold.

| Genus | Deformation of $Y$ | Hodge number of every smoothing $Z$ |
| --- | --- | --- |
| $q=0$ | $Y$ is not smoothable; $\operatorname{Def}(Y)$ is smooth of dimension $h$. | No smoothing. |
| $q=1$ | $Y$ is smoothable; $\operatorname{Def}(Y)$ is smooth of dimension $h$. | $Z$ is deformation equivalent to $X$, so $(h^{1,1},h^{2,1})(Z)=(\rho,h)$. |
| $q\geq2$ | $Y$ is smoothable; $\operatorname{Def}(Y)$ is smooth of dimension $h+G$. | $(h^{1,1},h^{2,1})(Z)=(\rho-n,h+G)$, where $G=n(n+1)(q-1)-n\geq n^2$. |

Here $\operatorname{Def}(Y)$ denotes the full small analytic semiuniversal deformation germ. Smoothness in the table concerns that germ, not merely a chosen reduced component. All sufficiently small smoothing fibers lie in one deformation class.

Consequently, within this family, zero Hodge gain occurs exactly in genus one, and it is absorbed by deformation saturation. For $n\geq2$ this is a statement about a contraction of a common face whose exceptional divisors intersect. No primitive factorization is used.

The root-counting formula for $G$ is familiar from the compatible deformation construction in Katz–Morrison–Plesser, §3.4, especially equation (3.19). The additional work here is to construct the required global resolved deformation from the actual compact $X$, bound the full tangent space of $\operatorname{Def}(Y)$ for an arbitrary analytic neighborhood, and use equality of dimensions to cover every smoothing branch. [Katz–Morrison–Plesser](https://arxiv.org/pdf/hep-th/9601108)

## Global Cartan direction

Fix a nowhere vanishing holomorphic three-form $\Omega$ on $X$. Let $p_i:E_i\to C$ and $j_i:E_i\hookrightarrow X$ be the projection and inclusion. Adjunction gives

$$
N_{E_i/X}\simeq K_{E_i},\qquad
R^1p_{i*}K_{E_i}\simeq K_C.
$$

The second identification follows from relative duality for the $\mathbf P^1$-bundle. In particular,

$$
H^1(E_i,N_{E_i/X})\simeq H^0(C,K_C).
$$

Set $Q=R^1f_*T_X$. The local surface calculation gives

$$
f_*T_X=T_Y,\qquad
Q\xrightarrow{\ \sim\ }
\bigoplus_{i=1}^n R^1p_{i*}N_{E_i/X}
\simeq K_C^{\oplus n}. \tag{1}
$$

Here the middle morphism is induced by restriction of a vector field to the normal direction of each $E_i$. To explain the local assertion, let $S\to\overline S$ be the minimal resolution of an $A_n$ surface singularity. Its deformation space is the Cartan space, and the obstruction to retaining its $i$th exceptional curve is the corresponding simple-root linear functional. The $n$ simple roots are independent. Thus

$$
H^1(S,T_S)\longrightarrow
\bigoplus_iH^1(\mathbf P^1_i,\mathcal O_{\mathbf P^1_i}(-2))
$$

is an isomorphism. These are all its local deformation directions. The maximal ideal of the surface singularity annihilates this $H^1$: under the scalar action on the quotient $\mathbf C^2/\mu_{n+1}$, all Cartan parameters have the same weight, whereas every nonconstant invariant function has positive weight. The product curve direction contributes no $R^1$, because the surface singularity is rational. This proves the asserted description of $Q$ in a product chart, including its scheme-theoretic support on the reduced curve. The restriction map makes the identifications glue without a choice of linear neighborhood.

For the first equality in (1), a local infinitesimal automorphism of the surface singularity lifts to its unique minimal resolution. The lift is unique off the exceptional set and hence unique everywhere. This also applies to a vector field with a component in the smooth curve direction. The surface deformation and period description used here is recalled in Szendrői, Proposition 2.5. [Szendrői, *Artin group actions on derived categories of threefolds*](https://arxiv.org/pdf/math/0210121)

The Leray sequence starts as

$$
0\longrightarrow H^1(Y,T_Y)
\longrightarrow H^1(X,T_X)
\xrightarrow{\epsilon}
H^0(C,K_C)^{\oplus n}
\longrightarrow H^2(Y,T_Y).
\tag{2}
$$

The map $\epsilon$ is surjective. This is the global step that cannot be replaced by a local smoothing argument. Contraction with $\Omega$ identifies $T_X$ with $\Omega_X^2$. Under this identification, the $i$th component of $\epsilon$ is

$$
H^{2,1}(X)
\xrightarrow{j_i^*}H^{2,1}(E_i)
\xrightarrow{p_{i*}}H^{1,0}(C).
$$

Consider the Gysin map

$$
\Gamma:H^{1,0}(C)^{\oplus n}\longrightarrow H^{2,1}(X),
\qquad
(\alpha_i)\longmapsto\sum_i j_{i*}p_i^*\alpha_i.
$$

Its composite with $\epsilon$ has matrix

$$
-A_n=
\begin{pmatrix}
-2&1&0&\cdots&0\\
1&-2&1&\ddots&\vdots\\
0&1&-2&\ddots&0\\
\vdots&\ddots&\ddots&\ddots&1\\
0&\cdots&0&1&-2
\end{pmatrix}
$$

tensored with the identity of $H^{1,0}(C)$. The diagonal entry is the degree $-2$ of $N_{E_i/X}$ on a fiber. An adjacent intersection is a section and contributes $1$; all other entries vanish. The Cartan matrix is invertible. Therefore

$$
\epsilon\text{ is onto},\qquad
h^1(Y,T_Y)=h-nq,\qquad h\geq nq.
\tag{3}
$$

The same intersection matrix proves that the fiber classes

$$
F_1,\ldots,F_n\in H_2(X,\mathbf Q)
$$

are independent. Indeed, $E_i\cdot F_j=-(A_n)_{ij}$.

## Intrinsic local tangent filtration

Put $\mathcal T_Y^1=\mathcal E xt^1(\Omega_Y,\mathcal O_Y)$. The uniform analytic type implies that $Y$ is a local complete intersection. Its local equation is

$$
xy-z^{n+1}=0,
$$

with a fourth coordinate along $C$. The Jacobian description is

$$
\mathcal T_Y^1\simeq
\mathcal R^\vee\otimes\mathcal O_C[z]/(z^n)
$$

in a local presentation; $\mathcal R$ denotes the line of defining equations restricted to $C$. This notation does not posit a global ambient fourfold. The equation line and the coordinate changes can be tracked on overlapping local embeddings.

For $n\geq2$, let $V=I_C/I_C^2$, a rank-three conormal bundle. The quadratic part has rank two and distinguishes a rank-two subbundle $U\subset V$. Write $Z=V/U$. The two isotropic lines of the quadratic form are globally ordered because the $A_n$ diagram is split. The quadratic term and the residual $(n+1)$st-order term give

$$
\det U\simeq\mathcal R,
\qquad
\mathcal R\simeq Z^{n+1}.
\tag{4}
$$

The second statement can be read after the holomorphic splitting lemma has removed the nondegenerate $x,y$ directions: the first nonzero term in the remaining direction is a nowhere vanishing map $\mathcal R\to Z^{n+1}$. Uniform type makes it nowhere vanishing. Nonlinear changes in the transverse or curve coordinate do not change either leading tensor.

Adjunction along $C$ reads

$$
K_Y|_C\simeq K_C\otimes\det V\otimes\mathcal R^{-1}.
$$

Since $K_Y\simeq\mathcal O_Y$ and $\det V=\det U\otimes Z$, equation (4) gives

$$
Z\simeq K_C^{-1},\qquad
\mathcal R\simeq K_C^{-(n+1)}.
\tag{5}
$$

The $I_C$-adic filtration of $\mathcal T_Y^1$ is intrinsic. Its successive nonzero quotients, indexed by $0\leq k<n$, are

$$
\operatorname{gr}^k\mathcal T_Y^1
\simeq\mathcal R^\vee\otimes Z^k
\simeq K_C^{n+1-k}.
\tag{6}
$$

No splitting of this filtration is asserted or needed.

When $n=1$, the quadratic form on $V$ is nondegenerate. It yields $(\det V)^2\simeq\mathcal R^3$, whereas adjunction gives $\det V\simeq K_C^{-1}\otimes\mathcal R$. Combining the two identities gives $\mathcal R\simeq K_C^{-2}$ and $\mathcal T_Y^1\simeq K_C^2$. Thus (6), with its single quotient, also holds for $n=1$.

Consequently, even for a nonlinear neighborhood,

$$
h^0(Y,\mathcal T_Y^1)
\leq\sum_{j=2}^{n+1}h^0(C,K_C^j).
\tag{7}
$$

The local-to-global deformation sequence gives

$$
0\longrightarrow H^1(Y,T_Y)
\longrightarrow \operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\longrightarrow H^0(Y,\mathcal T_Y^1)
\longrightarrow H^2(Y,T_Y).
$$

Writing $e$ for the embedding dimension of the full deformation germ and using (3), one obtains

$$
e\leq h-nq+\sum_{j=2}^{n+1}h^0(C,K_C^j)
=
\begin{cases}
h,&q=0,\\
h,&q=1,\\
h+n(n+1)(q-1)-n,&q\geq2.
\end{cases}
\tag{8}
$$

For the last case, Riemann–Roch gives $h^0(K_C^j)=(2j-1)(q-1)$ and the sum is $n(n+2)(q-1)$. This bounds the entire tangent space, including a potential obstructed or additional component.

## Actual global deformation

The Bogomolov–Tian–Todorov theorem makes $\operatorname{Def}(X)$ smooth of dimension $h$. Every tangent direction chosen below therefore integrates to an analytic deformation of the compact threefold.

The contraction also extends over this deformation. One direct construction starts with an ample line bundle $A$ on $Y$ and $L=f^*A$. The vanishings $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$ make $L$ extend uniquely over a sufficiently small deformation. Rationality of the singularities gives $R^if_*\mathcal O_X=0$ for $i>0$. For a sufficiently high fixed power, $H^i(X,L^m)=0$ for $i>0$, and $L^m$ is generated by global sections. Cohomology and base change and openness of generation preserve these properties nearby. The relative section construction, or its Stein factorization, gives a flat deformation of the contraction after shrinking the base. This is the usual deformation-of-contraction construction also used in Gross's proof of Theorem 1.3. [Gross, *Primitive Calabi–Yau threefolds*](https://arxiv.org/pdf/alg-geom/9512002)

By (3), choose a tangent vector whose image is any prescribed

$$
s\in H^0(C,K_C)\otimes\mathfrak h_{A_n}.
$$

Integrating it produces actual projective contractions

$$
f_t:X_t\longrightarrow Y_t,
\qquad f_0=f,
$$

with $X_t$ smooth and deformation equivalent to $X$.

The surface description applies to this actual threefold deformation as follows. In a central product chart choose a holomorphic coordinate $c$ along $C$. Lift that function to the germ of the total target family and pull it back to the total resolved family. Its differential is nonzero everywhere on the central exceptional fiber, so after shrinking it remains a submersion there. Its level sets give deformations of the resolved surface and of its contraction. The simultaneous surface-resolution description therefore applies locally over the pair of parameters $(t,c)$. This step neither extends a global retraction nor assumes a bundle transition function.

Locally, the deformation of the resolved surface is the Brieskorn simultaneous resolution over its Cartan space. For a positive root $\alpha$, the exceptional curve of class $\alpha$ occurs precisely on its root hyperplane. The leading root function in the present family is

$$
\alpha(a(t,c))=t\alpha(s(c))+O(t^2).
\tag{9}
$$

This is a local analytic statement in each product chart. The derivative is the intrinsic section in (1); a global linear model is unnecessary. The split marking identifies the root classes on overlaps. Higher-order coordinate changes modify the root functions by invertible factors and reparametrization, so a simple isolated zero of the first coefficient persists, and a nonzero first coefficient creates no zero nearby.

Suppose first that $q=1$. Choose a nowhere vanishing one-form $\eta$ and a regular Cartan element $b$, so $s=\eta b$ and every root evaluates to a nonzero section. Equation (9), compactness of $C$, and absence of any other exceptional locus show that $f_t$ is an isomorphism for sufficiently small general nonzero $t$. Thus $Y$ has a smoothing with fibers deformation equivalent to $X$.

Now suppose that $q\geq2$. Choose $s$ so that every positive-root section $\alpha(s)$ has $2q-2$ simple zeros and distinct positive roots have disjoint zero sets. Such a choice exists. Choose two one-forms with no common zero and take $s=b\eta+b'\eta'$ for generic $b,b'\in\mathfrak h_{A_n}$. The ratios associated to distinct positive roots are distinct, and can avoid the finitely many critical values of the canonical pencil. The canonical bundle is basepoint free for $q\geq2$.

For small general $t\ne0$, the only exceptional curves of $f_t$ are then isolated $(-1,-1)$ curves. At a simple zero of a single root section the local contraction has equation $uv=w^2-\gamma(c)^2$ with $\gamma$ a local parameter, hence its target is an ordinary double point. There are exactly

$$
N=\#\Phi^+(A_n)(2q-2)=n(n+1)(q-1)
\tag{10}
$$

nodes. To justify the count without assuming exact linearity of the neighborhood, take mutually disjoint small disks around the zeros of all first-order root sections. Equation (9) and the argument principle preserve one zero on each disk; on the remaining compact set every first-order root section is bounded away from zero. No exceptional curve appears elsewhere because the central contraction is an isomorphism there.

The curve associated to the positive root $\alpha_i+\cdots+\alpha_j$ has homology class

$$
F_i+\cdots+F_j
$$

under a differentiable identification of $X_t$ with $X$. The local simultaneous-resolution description gives this specialization; the split marking makes it global. Since each simple root occurs, the rank of all exceptional curve classes is exactly $n$ by the Cartan intersection calculation.

There are $2q-2\geq2$ homologous curves for each root. Assign nonzero rational coefficients with sum zero within each such group. Taking their union gives a homology relation with every node coefficient nonzero. Friedman's criterion therefore supplies a global smoothing of this projective nodal $Y_t$. The criterion is used after constructing the actual compact nodal contraction; a local smoothing is not being assumed to globalize. One formulation of the full-support condition and its global sufficiency is Namikawa's Theorem 2.5. [Namikawa, *Stratified local moduli of Calabi–Yau threefolds*](https://archive.mpim-bonn.mpg.de/3412/1/preprint_1995_6.pdf)

The conifold surgery formula gives a nearby smooth projective threefold $Z$ with

$$
h^{1,1}(Z)=\rho-n,
\qquad
h^{2,1}(Z)=h+N-n=h+G.
\tag{11}
$$

Thus the constructed smooth fiber attains the upper bound in (8). The construction passes through a small contraction after deformation; it does not factor the original morphism through smooth primitive intermediates.

## Full deformation germ

Here is the dimension argument that promotes the construction to a statement about every smoothing.

For a proper semiuniversal family, versality is open after sufficiently small shrinking. This must be applied to the global proper deformation problem, rather than to the versal germ of a single isolated singularity. In the present projective setting, $H^2(Y,\mathcal O_Y)=0$ because $Y$ has rational singularities and $H^2(X,\mathcal O_X)=0$. An ample line bundle therefore extends, so a polarized Hilbert presentation realizes the deformation germ. The usual algebraic openness of versality and analytic comparison apply. A general reference for proper flat objects is Stacks Project, Lemma 99.13.9. [Stacks Project, openness of versality](https://stacks.math.columbia.edu/tag/0D1D)

There are no infinitesimal automorphisms: $H^0(Y,T_Y)=H^0(X,T_X)=H^0(X,\Omega_X^2)=0$. The same holds at a nearby smooth Calabi–Yau fiber. Consequently, near a smooth fiber $Z$ the semiuniversal base is a smooth factor over the smooth deformation germ of $Z$. In particular, the dimension of the component through that point is at least $h^{2,1}(Z)$.

Let $B=\operatorname{Def}(Y)$. The constructed smoothing lies arbitrarily near its distinguished point. For $q=1$, it yields

$$
h\leq\dim B\leq\operatorname{embdim}B\leq h.
$$

For $q\geq2$, it yields

$$
h+G\leq\dim B\leq\operatorname{embdim}B\leq h+G.
$$

Equality of dimension and embedding dimension makes the local analytic ring regular. Hence $B$ is smooth and irreducible, of the dimensions asserted in the table. In particular, there is neither an additional smoothing component nor an embedded nonreduced component.

After choosing a small connected representative of $B$, the singular-fiber locus is a proper closed analytic subset. Its complement is connected. The proper smooth family over that complement has locally constant Betti and Hodge numbers, and all its fibers are deformation equivalent. When $q=1$, one of them is $X_t$ from the resolved family. It follows that every smoothing of $Y$ is deformation equivalent to $X$. When $q\geq2$, every smoothing has (11).

For completeness, take $q=0$. Formula (7) gives $H^0(\mathcal T_Y^1)=0$, and (2) gives $H^1(T_Y)\simeq H^1(T_X)$. The derivative of the blowdown map

$$
\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Y)
$$

is therefore an isomorphism between $h$-dimensional tangent spaces. Since the source is smooth and the target has embedding dimension $h$, embed the target germ in $\mathbf C^h$ and apply the analytic inverse-function theorem to the composite. Its image contains an open germ, so the target itself is smooth and the blowdown map is an isomorphism of germs.

Each $E_i$ persists over every small deformation of $X$: its embedded deformation obstruction space is

$$
H^1(N_{E_i/X})=H^0(K_C)=0.
$$

Its deformed divisor remains contracted, because the topological intersection $L^2\cdot E_i$ is zero. A surface with a two-dimensional image under the morphism defined by $L$ would have positive such intersection. Since a nontrivial divisorial crepant morphism between smooth threefolds is impossible, the target remains singular. Every small deformation of $Y$ comes from this family, so $Y$ is not smoothable. This completes the proof of the table.

## Compact neutral example

The genus-one case includes a concrete rank-two common-face contraction.

Take a rational elliptic surface $S_1\to\mathbf P^1$ with one $I_3$ fiber and nine $I_1$ fibers, and a second rational elliptic surface $S_2\to\mathbf P^1$ with twelve $I_1$ fibers whose singular values are disjoint from those of $S_1$. The first surface can be obtained from a generic pencil of plane cubics containing a triangle: the nine distinct base points lie three on each side, away from the vertices, so its three proper-transform lines form the $I_3$ fiber. Genericity gives only nodal remaining singular fibers.

The fiber product

$$
X=S_1\times_{\mathbf P^1}S_2
$$

is a smooth projective Calabi–Yau threefold. Choosing the surfaces generically gives the usual Schoen Hodge pair $(19,19)$. [Schoen, *On fiber products of rational elliptic surfaces with section*](https://doi.org/10.1007/BF01215188)

Contract the two nonidentity components of the $I_3$ fiber in $S_1$. Its Weierstrass surface $\overline S_1$ has an $A_2$ singularity. The base-changed morphism

$$
X\longrightarrow Y=\overline S_1\times_{\mathbf P^1}S_2
$$

has a uniform split $A_2$ curve $C$, the smooth elliptic fiber of $S_2$ over that point. Its two exceptional divisors are $\mathbf P^1\times C$ and intersect along $C$. Their fiber classes are independent. Deforming the $I_3$ fiber into three $I_1$ fibers makes the target smooth, while the resolved fiber products stay in a smooth family. The theorem says that every sufficiently small smoothing of this $Y$, not only the displayed one, is deformation equivalent to $X$.

Thus several intersecting divisors can disappear with zero Hodge gain and with no Picard loss. This is a genuine nonprimitive neutral example, rather than a counterexample to deformation saturation.

## Consequence for depth

The argument also applies to a disjoint union of uniform split $A_{n_a}$ singular curves of genus $q_a\geq1$, with no other exceptional locus. The Cartan and local tangent computations become direct sums. Genus-one configurations disappear in a resolved deformation; the other configurations produce

$$
\text{Picard loss}=\sum_{q_a\geq2}n_a,
\qquad
\text{Hodge gain}=\sum_{q_a\geq2}
\bigl(n_a(n_a+1)(q_a-1)-n_a\bigr).
$$

The same equality-of-dimensions argument covers every smoothing. Zero gain means all components have genus one and is again deformation-neutral.

For a chain made of these transitions and deformation or flop moves, discard the neutral steps into deformation/flop saturation. If $G_{\mathrm{tot}}$ is the total gain of $h^{2,1}$, the remaining configurations satisfy

$$
\sum_a n_a^2\leq G_{\mathrm{tot}},\qquad
\sum_a n_a\leq G_{\mathrm{tot}}.
$$

In particular, their number and their total contraction rank are at most $G_{\mathrm{tot}}$. If the chain ends at Hodge pair $(R,H)$, then

$$
\rho(X_{\mathrm{initial}})
\leq R+H-h^{2,1}(X_{\mathrm{initial}})
\leq R+H.
$$

This is a depth and rank bound for the stated family. It does not turn an arbitrary canonical contraction into one of these configurations.

## Remaining family

The unrestricted question remains open: whether every projective canonical smoothing of zero Hodge gain, with a smooth projective crepant source, is absorbed by deformation/flop saturation. This note does not settle configurations with jumping transverse type, singular or intersecting singular curves, diagram monodromy, or additional exceptional surfaces over points.

A concrete next local family is

$$
xy=z^2w^2.
$$

It has two $A_1$ singular curves meeting at the origin and admits smooth toric crepant resolutions with divisors over both curves. Its toric polygon is the lattice rectangle of width two and height one; a triangulation into unit triangles gives such a resolution, and the absence of an interior lattice point means there is no exceptional divisor over the origin.

Its deformation module is already different from the uniform calculation:

$$
T^1\simeq\mathbf C\{z,w\}/(zw^2,z^2w).
$$

The class $zw$ is nonzero and is annihilated by both $z$ and $w$. It contributes a length-one skyscraper module at the crossing, with quotient $\mathbf C\{z,w\}/(zw)$. Thus the full tangent calculation has a point contribution invisible to the two separate generic $A_1$ curves. The smooth-curve filtration (6) and its dimension equality cannot simply be reused. Constructing a compact projective realization and controlling this interaction is a concrete next task; no nonneutral zero-gain compact example is claimed here.

## Source boundary

Szendrői's explicit quotient-bundle construction supplies a useful local model, but its global projective application separately assumes good deformation theory. This note does not read that assumption as automatic or identify an arbitrary neighborhood with the explicit bundle. Equation (3) supplies the needed global directions directly from the compact Calabi–Yau and its Cartan intersection matrix; (6) only uses intrinsic associated graded pieces. [Szendrői, *Enhanced gauge symmetry and braid group actions*, Proposition 6](https://people.maths.ox.ac.uk/szendroi/egs_CMP.pdf)

The remaining inputs are the standard unobstructedness theorem for the smooth compact source, deformation of a semiample contraction, the local simultaneous resolution of a rational double point, the projective nodal full-support smoothing criterion, and openness of versality for a proper family. The proof keeps their roles separate: local root geometry constructs the possible node pattern, global cohomology realizes it, the node relation smooths the resulting compact target, and the tangent bound excludes an additional smoothing branch.
