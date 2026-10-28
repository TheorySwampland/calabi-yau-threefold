# Lifting graded selector changes to projective families

Date: 2026-10-28. Status: the finite-family construction, exact lifting obstruction, and local lifting theorem below have complete arguments from the stated standard inputs, pending independent review. No vanishing of the obstruction is proved for every source, and no bounded canonical endpoint is selected.

The useful positive conclusion is local and genuinely projective. Full graded multiplication tables give actual flat projective families, and a surjective reduction differential at a smooth Calabi–Yau point lifts nearby Artinian algebra families after an étale base change. The missing differential is identified explicitly. A socle quartic alone does not specify the required full table, and the unrestricted existence of an Artinian deformation does not remove that obstruction.

## Actual source and fixed module

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be very ample and normally generated. Use the full standard graded section ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH).
$$

Choose four linear sections $x_0,\ldots,x_3$ with no common zero, and put

$$
S=\mathbf C[x_0,\ldots,x_3],\qquad
A=R/S_+R.
$$

The induced map $X\to\mathbf P^3$ is finite. The ring $R$ is Cohen–Macaulay and Gorenstein of dimension four with $a$-invariant zero. The four parameters form a regular sequence, and $R$ is finite free over $S$.

Write the Artinian Hilbert vector and an associated graded $S$-module frame as

$$
h(A)=(1,a,b,a,1),\qquad
M=S\oplus S(-1)^a\oplus S(-2)^b\oplus S(-3)^a\oplus S(-4).
$$

The degree-zero basis vector is the unit. Put

$$
d=\operatorname{rank}_S M=2+2a+b,\qquad
r=h^0(X,H)=a+4.
$$

The numerical data are

$$
H^3=d,\qquad c_2(X)H=12r-2d.
$$

These are the actual free-normalization data being studied in the apolar selector route. The following argument does not replace them by an arbitrary algebra having the same Hilbert vector.

## A finite multiplication space produces actual projective families

Fix the graded vector space $V$ underlying $A$. Every degree-zero, unital, commutative $S$-bilinear product on $M=S\otimes V$ is specified by finitely many coefficients:

$$
V_i\otimes V_j\longrightarrow S_{i+j-k}\otimes V_k,
\qquad 0\le i,j,k\le4.
$$

The polynomial degree $i+j-k$ lies between zero and eight whenever this term is nonzero. Associativity is a finite set of quadratic equations in these scalar coefficients.

Let $\mathscr C_h$ be the resulting finite-type algebra-structure scheme, restricted to the locus where its Artinian reduction is degree-one-generated and Gorenstein with socle in degree four. Let $\mathscr G_h$ be the corresponding finite-type scheme of framed graded Artinian algebra structures on $V$. Reduction modulo $S_+$ gives

$$
\pi:\mathscr C_h\longrightarrow\mathscr G_h.
$$

**Proposition.** Every actual family of multiplication tables in $\mathscr C_h$ gives a flat projective family of threefold schemes, finite flat over $\mathbf P^3$ on every fibre, with invertible trivial relative dualizing sheaf. The fibrewise structure-sheaf cohomology is

$$
(h^0(\mathcal O),h^1(\mathcal O),h^2(\mathcal O),h^3(\mathcal O))
=(1,0,0,1).
$$

Smooth fibres are therefore strict Calabi–Yau threefolds. Normality and canonical singularities are additional conditions, not consequences of the multiplication equations.

**Proof.** The universal algebra has underlying $S$-module $M$ everywhere. It is thus finite free over the polynomial algebra and flat over the parameter scheme. Relative Proj is finite over $\mathbf P^3$ times that parameter scheme, hence projective and flat. The sheaf $\mathcal O(1)$ is the pullback of $\mathcal O_{\mathbf P^3}(1)$.

Let $\lambda:M\to S(-4)$ be projection onto the unique weight-four basis vector. The pairing

$$
(u,v)\longmapsto\lambda(uv)
$$

reduces to the perfect socle pairing of the Artinian Gorenstein quotient. If the homogeneous basis weights are $w_1,\ldots,w_d$, then

$$
\sum_{\ell=1}^d w_\ell=2d.
$$

Every determinant term in the pairing matrix consequently has $S$-degree

$$
2\sum_\ell w_\ell-4d=0.
$$

The determinant is therefore independent of the four variables and equals its nonzero Artinian determinant. On the chosen Gorenstein locus it is a unit on the parameter base. Thus

$$
M\xrightarrow{\sim}\operatorname{Hom}_S(M,S(-4))
$$

as modules over the universal algebra. Finite duality over $\mathbf P^3$ identifies this with trivial relative dualizing sheaf.

Finally, the finite pushforward of the structure sheaf is the fixed split bundle

$$
\mathcal O_{\mathbf P^3}\oplus
\mathcal O_{\mathbf P^3}(-1)^a\oplus
\mathcal O_{\mathbf P^3}(-2)^b\oplus
\mathcal O_{\mathbf P^3}(-3)^a\oplus
\mathcal O_{\mathbf P^3}(-4).
$$

Its cohomology is exactly the displayed vector. $\square$

This construction supplies global projectivity and flatness once the full multiplication equations are solved. It is stronger than having an Artinian quartic family or a formal local germ. It does not certify that a chosen central fibre is reduced, normal, canonical, or crepantly resolvable.

Along every connected smooth subfamily, the Hodge numbers are constant. The polarization cube $d$ and the Chern pairing $12r-2d$ are also fixed. In particular a smooth deformation from a rank-one source remains rank one; reaching a fibred model requires a different operation or a singular transition.

## The exact obstruction to lifting an Artinian change

For a graded $R$-module $N$, set

$$
T^i(R/S,N)=\operatorname{Ext}^i_R(\mathbb L_{R/S},N).
$$

Let $J=S_+R$. Since $R$ is $S$-flat, cotangent base change gives

$$
\mathbb L_{R/S}\otimes_R^{\mathbf L}A
\simeq\mathbb L_{A/\mathbf C}.
$$

This is [Stacks Project, Lemma 92.6.2](https://stacks.math.columbia.edu/tag/08QQ). Apply derived Hom to $0\to J\to R\to A\to0$ and take graded degree zero. The resulting exact sequence contains

$$
T^1(R/S,R)_0
\longrightarrow T^1(A/\mathbf C,A)_0
\xrightarrow{\delta}T^2(R/S,J)_0.
$$

**Proposition.** A graded first-order deformation class $\nu$ of the actual Artinian quotient $A$ lifts to a first-order graded $S$-algebra deformation of the given $R$ exactly when

$$
\boxed{\delta(\nu)=0.}
$$

The deformation interpretation is the cotangent-complex classification in [Stacks Project, §92.16](https://stacks.math.columbia.edu/tag/08SM). Fixing an $S$-module frame changes the gauge description but not this condition: the underlying finite free module can be identified after any first-order deformation.

The map depends on the actual lift $R$, not only on the Artinian algebra or its Hilbert vector. Thus smoothability of the zero-dimensional algebra by itself does not imply liftability of its chosen change through the original Calabi–Yau ring.

### Mixed associativity with the four actual parameters

Choose the graded $S$-frame and write the actual multiplication as

$$
\mu_R=\mu_0+\sum_{i=0}^3x_i\kappa_i+\text{higher parameter terms}.
$$

Here $\mu_0$ is multiplication on $A$, and each $\kappa_i$ has internal degree $-1$. The coefficient of $x_i$ in associativity makes $\kappa_i$ a commutative Hochschild two-cocycle.

Suppose $\nu$ is a degree-zero first-order change of $\mu_0$. A lift must also vary the first parameter jets, say by $\theta_i$. The coefficient of the product of the deformation parameter and $x_i$ in associativity is

$$
d\theta_i+[\nu,\kappa_i]=0.
$$

In explicit bilinear-map notation, the mixed term is

$$
[\nu,\kappa_i](u,v,w)
=\nu(\kappa_i(u,v),w)-\nu(u,\kappa_i(v,w))
+\kappa_i(\nu(u,v),w)-\kappa_i(u,\nu(v,w)).
$$

Therefore a necessary condition is

$$
\boxed{[\nu,\kappa_i]=0
\quad\text{in }HH^3(A,A)_{-1}\quad(0\le i\le3).}
$$

One may retain the commutative Harrison obstruction rather than forget to Hochschild cohomology. The exact cotangent connecting map above is the complete first-order criterion; these mixed classes are concrete necessary tests. If all first parameter jets vanish, the same coefficient calculation starts at the first nonzero parameter order. No rank or nonvanishing of that order is assumed.

## A genuine local lifting theorem

Let $\mathscr C_h^{\rm sm}$ denote the open locus where the full algebra is generated in degree one and its projective spectrum is smooth. The actual ring $R$ defines a point of this locus.

**Theorem.** The framed scheme $\mathscr C_h^{\rm sm}$ is smooth at $R$. If the connecting map $\delta$ above vanishes identically, then

$$
\pi:\mathscr C_h\longrightarrow\mathscr G_h
$$

is smooth at $R$. After shrinking around these points, every actual Artinian family in the target lifts étale locally on its parameter base through $R$ to a flat graded $S$-free family whose relative Proj is a smooth projective strict Calabi–Yau family.

**Proof of source smoothness.** Consider a small extension of local Artinian parameter rings. The underlying smooth Calabi–Yau deforms unobstructedly by BTT. Its polarization lifts uniquely up to isomorphism, because $H^2(\mathcal O_X)=H^1(\mathcal O_X)=0$. Kodaira vanishing lifts every positive-degree section space, including the four selected projecting sections. The absence of a common zero, very ampleness, and normal generation persist locally.

The resulting finite projection remains flat. Its four parameters are a relative regular sequence, so the Artinian quotient is free degreewise with ranks $(1,a,b,a,1)$. Lift its chosen homogeneous bases and then their representatives in the section ring. Graded Nakayama and the fixed Hilbert series make those representatives an $S$-free frame extending the original one. These are smooth choices. Conversely the relative Proj and its full section ring recover these data from an algebra deformation in the stated open locus.

Thus the framed deformation problem is unobstructed. Both algebra-structure schemes are of finite type, so the source is smooth at the given complex point. For primary references to the smooth-source and polarization inputs, see [Szendrői, Some finiteness results for Calabi–Yau threefolds, Theorems 1.1 and 1.3 and Proposition 1.2](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf#page=2).

**Proof of the lifting assertion.** The exact sequence makes $\delta=0$ equivalent to surjectivity on deformation-class tangents. Every degree-preserving Artinian basis gauge lifts to a graded $S$-linear basis gauge of $M$, so the differential of the framed map is also surjective.

A surjective tangent map from a smooth source forces this target germ to be smooth. Indeed, present its completed local ring minimally as $\mathbf C[[z_1,\ldots,z_n]]/I$. The images of the $z_i$ in the regular source have independent linear terms. Substitution is then injective on the power-series ring, so $I=0$. The formal implicit function theorem makes the morphism formally smooth. Finite type gives an actual smooth morphism near the point, and smooth morphisms admit étale-local sections through a chosen complex point. Base change gives the stated lift. $\square$

The all-orders conclusion uses source smoothness and the finite-type implicit-function argument. It is not an inference from an arbitrary tangent vector at a singular Calabi–Yau. No universal proof of $\delta=0$ is given.

### A source-dimension lower bound for the obstruction

Changing a smooth polarized $X$ contributes $h^{2,1}(X)$ parameters. Choosing the four-dimensional subspace of $H^0(X,H)$ contributes

$$
\dim\operatorname{Gr}(4,r)=4(r-4)=4a.
$$

Changing its ordered basis does not change the ideal it generates, and changing the module frame does not change the Artinian deformation class. The image of the reduction map on unframed tangent classes therefore has dimension at most $h^{2,1}(X)+4a$. Exactness yields

$$
\boxed{\operatorname{rank}\delta
\ge\max\{0,\dim T^1(A)_0-h^{2,1}(X)-4a\}.}
$$

This is a rank constraint on the specific reduction map. It is not an upper bound on $h^{2,1}$, and it does not assert that every Artinian tangent direction is realized by changing the four parameters.

### Quantitative constraint on the actual large minimum

Now additionally assume that $\rho(X)=1$ and $H$ is the actual integral minimum positive movable-volume selector. Put $V=H^3=d$ and $c=c_2(X)H$. For $V\ge27^4$, the new [complete-system Chern feedback](normal-selector-feedback.md#result), with its pending-review status, gives outside the already bounded Hodge-$42$ alternative

$$
c<48V^{3/4}-36.
$$

Here $H$ is very ample. The precise polarized Hodge input recorded in [apolar-selector-geometry.md](apolar-selector-geometry.md#the-precise-hodge-input), namely [Kanazawa, Theorem 5.3](https://arxiv.org/html/2609.17513v2#S5.SS2), gives $h^{2,1}(X)\le3c$ for $c>0$. The $c=0$ case is already bounded. Therefore

$$
\boxed{\operatorname{rank}\delta
\ge\max\{0,\dim T^1(A)_0-4a-144V^{3/4}+108\}.}
$$

Moreover, $a+4=(2V+c)/12$ and $c\ge0$ give $V\le6a+24$, so

$$
\boxed{\operatorname{rank}\delta
\ge\max\{0,\dim T^1(A)_0-4a-144(6a+24)^{3/4}+108\}.}
$$

Thus only $4a+O(a^{3/4})$ Artinian deformation-class directions can come from the actual smooth source and its projecting four-plane. If a proposed Artinian stratum has superlinear tangent dimension, most of its tangent directions fail this lifting test. No universal superlinear lower bound for $\dim T^1(A)_0$ is asserted.

This is a degree-zero full-ring deformation route. The mixed classes $\kappa_i$ are negative-degree classes of the Artinian fibre $A$, not negative-weight tangent classes of the full cone $R$. The [full-cone negative-tangent vanishing in the large-volume residual](normal-selector-feedback.md#consequence-for-the-full-cone) therefore does not itself kill this route or prove that $\delta$ vanishes.

## Why the socle quartic is not a relative inverse system

Write $A=\mathbf C[y_1,\ldots,y_a]/\operatorname{Ann}(F)$ for its concise degree-four Macaulay inverse polynomial. Simply treating a finite-degree polynomial $F_S$ in the dual $y$ variables as an inverse system over $S$ cannot give the actual integral cover algebra $R$.

Indeed, if $\deg F_S\le N$, every $y$-monomial of degree greater than $N$ annihilates it. The ideal generated by the $y_i$ in the relative apolar quotient is therefore nilpotent. The generic $S$-fibre of a nontrivial integral finite cover in characteristic zero is a separable field extension, so it has no such nonzero nilpotent ideal.

The actual relative Frobenius functional $\lambda:R\to S(-4)$ records moments

$$
\lambda(y^\alpha)\in S_{|\alpha|-4}.
$$

The Artinian quartic contains only the degree-four part at the origin of $\operatorname{Spec}S$. Higher moments can be nonzero in arbitrarily high $y$-degree, with recurrences supplied by the full finite multiplication table.

There is no claim that infinitely much independent input is required. [Elias–Rossi, Definitions 3.6 and Theorems 3.8 and 3.11](https://arxiv.org/pdf/1705.05686v1) describe the compatible higher inverse-system data. Their Proposition 4.2 recovers an existing graded lift of dimension four and regularity four from the admissible dual element indexed by $(6,6,6,6)$, using annihilator generators of degree at most five. This dual element has degree twenty-four and belongs to the inverse system of a larger Artinian quotient in all variables. It is not a finite relative inverse polynomial for the generically étale cover, and the proposition explicitly assumes that the graded Gorenstein lift exists.

### The universal trivial lift remains nonreduced

There is always a zero-section lift $S\otimes A$ to $\mathscr C_h$. Its projective spectrum is a nonreduced thickening of $\mathbf P^3$, since $A_+$ is nilpotent.

More generally, if the full table is written $\sum_\alpha x^\alpha\mu_\alpha$, the tables

$$
\mu_t=\sum_\alpha t^{|\alpha|}x^\alpha\mu_\alpha
$$

give an actual flat projective family with central algebra $S\otimes A$. For $t\ne0$, rescaling a basis element of weight $j$ by $t^j$ identifies the fibre with the original algebra. This degeneration is isotrivial on its smooth part.

Thus surjectivity of the raw algebra reduction map is not the desired existence theorem: arbitrary Artinian families lift along its zero section, but those lifts are nonreduced and do not pass through the prescribed smooth threefold. The canonical-locus and prescribed-source requirements remain essential.

## The parameter-choice locus has no projective curve

For the fixed very ample $(X,H)$, let

$$
U_X\subset\operatorname{Gr}(4,H^0(X,H))
$$

be the locus of four-planes with no common zero on $X$.

**Proposition.** $U_X$ is affine. Its complement is the Cayley–Chow divisor, of class $d$ times the Plücker hyperplane class. Hence every morphism from a connected complete curve to $U_X$ is constant.

**Proof.** The incidence of pairs $(p,W)$ with all sections in $W$ vanishing at $p$ has dimension

$$
3+\dim\operatorname{Gr}(4,r-1)
=\dim\operatorname{Gr}(4,r)-1.
$$

Very ampleness shows that a general point of its image has a unique common zero, so its image is the Chow divisor. To compute its class, fix three general sections. Their complete intersection is $d$ reduced points. Fourth sections, modulo the chosen three-plane, must avoid the $d$ corresponding hyperplanes. Restriction to this Schubert projective space therefore has degree $d$. Since the Grassmannian Picard group is generated by its Plücker line bundle, the divisor has the stated ample class.

The complement of this ample divisor is affine. A complete connected curve has no nonconstant morphism into an affine variety. $\square$

Consequently one cannot use compactness of the full Grassmannian to force a desired Artinian quartic while keeping the normalization parameters free throughout. A nonconstant complete parameter curve must meet a common-zero locus, where the chosen finite $S$-free model ceases to be the displayed normalization. This does not obstruct an affine family or a genuine deformation of $X$; it identifies the missing step in a parameter-only compactness argument.

## Useful endpoint incidence still has to be produced

The new [reducible inverse-quartic theorem](apolar-selector-geometry.md#source-theorem) supplies a useful candidate. Its hypotheses require an actual Picard-one minimum selector whose four-linear-parameter Artinian reduction is generated in degree one and whose inverse quartic is reducible. This gives a uniform Hodge bound for that source sector. Mere normality of a projective first image does not substitute for the full generation hypothesis.

To use that result here, the **smooth full multiplication component through the actual ring $R$** must meet that sector with the source hypotheses preserved. A connecting curve in that smooth locus is an actual projective Calabi–Yau deformation, and its Hodge numbers then agree with those of $X$. In the rank-one setting, transport of the primitive polarization preserves the minimum-selector property as long as the family stays smooth.

The local lifting theorem does not prove this global intersection. Even a locally dominant reduction map can have a smooth-source image avoiding a specified closed reducible-quartic locus. A lift in the closure may instead be nonreduced or noncanonical, as the explicit zero-section degeneration demonstrates. Reaching a canonical singular point also requires the corresponding resolution and smoothing hypotheses before applying a transition budget.

The present advance is the full finite algebraic lifting space, its automatic Gorenstein property, the exact obstruction map and mixed tests, and an actual local projective lifting theorem when that map vanishes. No map vanishing, normal canonical endpoint, or universal Hodge bound is asserted for the remaining free Picard-one selector.
