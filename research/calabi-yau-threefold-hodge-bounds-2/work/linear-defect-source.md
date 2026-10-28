# Linear normalization defect on the actual source

Date: 2026-10-28. Starting state: `610b294`. Status: new source geometry from the established linear presentation, pending separate mathematical review. A two-generator defect either has no divisorial support or produces an actual effective source divisor of degree below the minimum volume. Picard rank one excludes the latter. A general-rank incidence argument also excludes the two largest possible generic defect ranks on a surface. No uniform Hodge bound or source-changing endpoint is obtained.

## Scope and result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be its actual integral nef-big minimum positive movable-volume selector in the nonfibred smooth flop class. Retain the scope of [quadratic-generator-production.md](quadratic-generator-production.md#actual-source):

$$
V=H^3\ge730,\qquad
c=c_2(X)H,\qquad 0\le c\le2V,\qquad |H|\text{ free}.
\tag{1}
$$

Put

$$
r=h^0(X,H)=\frac{2V+c}{12},\qquad
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad
T=\mathbf C[R_1],\qquad P=\operatorname{Sym}R_1.
\tag{2}
$$

The actual complete first map is birational. Its factorization is

$$
X\xrightarrow{f}Y=\operatorname{Proj}R
\xrightarrow{\nu}C=\operatorname{Proj}T\subset\mathbf P^{r-1},
\qquad H=f^*A,
\tag{3}
$$

where $Y$ is the normal ample model, $A=\nu^*\mathcal O_C(1)$ is ample Cartier, and $\nu$ is finite birational. The quadratic defect is

$$
g=\dim R_2/R_1^2,
\qquad Q=R/T.
\tag{4}
$$

This $g$ counts primitive **quadratic ring generators**. The established source theorem gives the linear module presentation

$$
P(-3)^h\xrightarrow{M}P(-2)^g\longrightarrow Q\longrightarrow0.
\tag{5}
$$

It is used as an input; no claim that cubic ideal relations vanish is made. The distinction between total-degree-four ideal or module relations and primitive cubic ring generators remains as in the preceding note.

**Theorem A.** Suppose $g=2$. If the projective normalization defect has a surface component, then its reduced support is a single rational normal scroll

$$
Z\subset C,\qquad \deg Z=t\le r-2,
\tag{6}
$$

possibly a cone. There is an actual effective divisor cycle $D_X$ on $X$, obtained from the inverse image of the **reduced** surface $Z$, satisfying

$$
\boxed{0<H^2D_X=2t\le2r-4<V.}
\tag{7}
$$

Every prime component of $D_X$ therefore meets the already established [small-degree source-prime criterion](source-prime-volume-descent.md#result). Outside its fibred bounded alternative, that prime is rigid and, after smooth flops, admits an individual projective crepant divisorial contraction. No simultaneous contraction or alignment with a field map is asserted.

If $\rho(X)=1$, the divisor in (7) is impossible. Consequently

$$
\boxed{g=2,\ \rho(X)=1\quad\Longrightarrow\quad
C\text{ is normal in codimension one}.}
\tag{8}
$$

Together with the preceding one-generator classification, this gives (8) for $g\le2$. If the first image is also $S_2$, it is normal; in Picard rank one, $\nu:X\to C$ is then an isomorphism and $H$ is very ample. Vertex-supported failure of normal generation may still remain.

**Theorem B.** For arbitrary $g\ge3$, let $Z$ be a surface component of the projective defect and define its generic defect dimension by

$$
s_Z=\dim_{\kappa(\eta_Z)}
\bigl(\widetilde Q\otimes\kappa(\eta_Z)\bigr).
\tag{9}
$$

Then

$$
\boxed{s_Z\le g-2.}
\tag{10}
$$

This statement does not require Picard rank one. In the three-generator case, the remaining possibility is exactly $s_Z=1$; it is not excluded here.

The inverse image in Theorem A retains its scheme-theoretic multiplicities over the reduced surface. It is not asserted equal to the full conductor subscheme defined by $\operatorname{Ann}(Q)$, which may be thicker. The argument uses neither flatness of a conductor cover nor adjunction on a possibly nonnormal source divisor.

## The source excludes every plane in the first image

The inherited minimum-selector property is

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective divisor }E.
\tag{11}
$$

See [selector-extraction-bridge.md](selector-extraction-bridge.md#atomicity-gives-the-geometric-condition). If a plane $\Lambda\simeq\mathbf P^2$ lay in $C$, finite normalization and the birational map $f$ would give a prime divisor $E\subset X$ dominating it. The $r-3\ge2$ independent ambient linear forms vanishing on $\Lambda$ would pull back to independent sections of $H-E$. This contradicts (11). Thus

$$
\boxed{C\text{ contains no projective plane}.}
\tag{12}
$$

In particular, every linear space contained in $C$ has dimension at most one.

## The incidence of a linear presentation

Sheafify and twist (5):

$$
\mathcal O_{\mathbf P^{r-1}}(-1)^h
\xrightarrow{M}
\mathcal O_{\mathbf P^{r-1}}^g
\longrightarrow\widetilde Q(2)\longrightarrow0.
\tag{13}
$$

The defect sheaf is $\widetilde Q=\nu_*\mathcal O_Y/\mathcal O_C$. Consider

$$
\mathcal I=
\{(x,[\lambda])\in\mathbf P^{r-1}\times\mathbf P^{g-1}:
\lambda M(x)=0\}.
\tag{14}
$$

Equivalently, this is the projectivization of one-dimensional quotients of $\widetilde Q(2)$. Its image under the first projection is exactly the reduced support of that sheaf. For fixed $[\lambda]$, the equations in $x$ are linear. Hence the second projection has fibres which are empty, a point, or a line, by (12).

For a surface component $Z$ with generic defect dimension $s=s_Z$, the inverse incidence over its generic point is $\mathbf P^{s-1}$. There is therefore an incidence component of dimension

$$
2+(s-1)=s+1.
\tag{15}
$$

Since the parameter space has dimension $g-1$ and all its fibres have dimension at most one, (15) first gives

$$
s\le g-1.
\tag{16}
$$

Suppose equality holds. The component in (15) must dominate the full $\mathbf P^{g-1}$ with general fibre a line. Collecting the coefficients of the linear equations in $x$ gives a vector-bundle map

$$
\phi:\mathcal O_{\mathbf P^{g-1}}^r
\longrightarrow\mathcal O_{\mathbf P^{g-1}}(1)^h.
\tag{17}
$$

Its generic kernel has dimension two. At a special parameter the matrix rank can only drop; any drop would produce a kernel of dimension at least three and therefore a plane in $C$. Thus the rank is constant $r-2$ everywhere. Its kernel $K$ is a rank-two subbundle, and the **entire** incidence is

$$
\mathcal I=\mathbf P_{\rm sub}(K).
\tag{18}
$$

It is irreducible, with no extra vertical component, and its image is precisely the single surface $Z$. Possible higher defect at a point of $Z$ concerns the first projection of (18), not the constant rank of (17).

## Two generators give a complete scroll

Take $g=2$. Equations (15)–(16) force $s=1$, so (17)–(18) apply over $\mathbf P^1$. Write $B=\operatorname{im}\phi$. Constant rank gives an exact vector-bundle sequence

$$
0\longrightarrow K\longrightarrow\mathcal O_{\mathbf P^1}^r
\longrightarrow B\longrightarrow0.
\tag{19}
$$

The bundle $B$ is both globally generated and a subbundle of $\mathcal O(1)^h$. By Birkhoff–Grothendieck splitting, every summand has degree zero or one:

$$
B\simeq\mathcal O^u\oplus\mathcal O(1)^t,
\qquad u+t=r-2.
\tag{20}
$$

Indeed, global generation excludes negative degree; a summand of degree at least two has no nonzero map to any $\mathcal O(1)$ and is incompatible with the injection.

Dualizing (19), and using $H^1(B^*)=0$, shows that the ambient coordinate map is surjective onto the full space of sections:

$$
\mathbf C^r\twoheadrightarrow H^0(\mathbf P^1,K^*),
\qquad h^0(K^*)=r-u=t+2.
\tag{21}
$$

Since $K^*$ is globally generated, it splits as $\mathcal O(d_1)\oplus\mathcal O(d_2)$ with $d_i\ge0$ and $d_1+d_2=t$. Therefore the first projection of (18) is its complete tautological scroll map, with $u$ redundant ambient coordinates. Its surface image is the rational normal scroll $S(d_1,d_2)$, including the cone case, and

$$
\deg Z=d_1+d_2=t\le r-2.
\tag{22}
$$

The value $t=0$ would give a line rather than a surface; $t=1$ would give the plane already excluded by (12). Completeness in (21) is essential: no degree formula for an arbitrary projected scroll is being used.

## The actual inverse-image divisor

Let $\eta_Z$ be the generic point of the reduced surface $Z$. Tensor the normalization sequence with its residue field $\kappa=\kappa(\eta_Z)$. The unit map

$$
\kappa\longrightarrow
(\nu_*\mathcal O_Y)\otimes\kappa
$$

is injective: its target is a nonzero unital finite $\kappa$-algebra, as follows from lying over. Right exactness and $s_Z=1$ then give

$$
\dim_\kappa\bigl((\nu_*\mathcal O_Y)\otimes\kappa\bigr)=2.
\tag{23}
$$

At every prime divisor $F$ of $Y$ over $Z$, normality makes the height-one local ring a discrete valuation ring. The extended ideal of the reduced $Z$ has an order $m_F\ge1$ there. The inverse-image divisor cycle is

$$
D_Y=\sum_Fm_FF,
\qquad
\sum_Fm_F[\kappa(F):\kappa(Z)]=2.
\tag{24}
$$

This allows ramification, residue-field extension, several branches, and nonreduced inverse images. It gives

$$
\nu_*D_Y=2[Z],\qquad A^2D_Y=2\deg Z.
\tag{25}
$$

Let $D_X$ be the sum of the strict transforms of the components in (24), with the same multiplicities. Projection formula for the Cartier class $A$ gives

$$
H^2D_X=A^2D_Y=2t\le2r-4.
\tag{26}
$$

This calculation does not require $Y$ to be factorial. Any additional $f$-exceptional divisor maps into codimension at least two and has $H^2$-degree zero; it is unnecessary for the positive cycle in (26). Each retained prime has positive $H^2$-degree.

Under (1), $r=(2V+c)/12\le V/3$, so

$$
0<H^2D_X\le\frac{2V}{3}-4<V.
\tag{27}
$$

Every prime component thus satisfies the hypothesis $0\le H^2E<V$ of [source-prime-volume-descent.md](source-prime-volume-descent.md#result). Applying that already established proposition proves the rigidity and individual crepant-contraction consequence in Theorem A.

If $\rho(X)=1$, the actual minimum $H$ represents the positive primitive numerical Cartier class; the torsion-inclusive argument is recorded in [parity-tie-production.md](parity-tie-production.md#picard-rank-one-with-torsion-retained). Every nonzero effective integral divisor cycle on smooth $X$ consequently has numerical class $mH$ for an integer $m\ge1$. Equation (27) would imply

$$
V\le mV=H^2D_X<V,
$$

a contradiction. Hence no surface component of the nonnormal locus exists. This proves (8). Serre's criterion gives the additional normality statement only when $S_2$ is separately known.

## The general-rank restriction

For $g\ge3$, suppose $s_Z=g-1$. The constant-rank construction (17)–(18) gives a morphism

$$
\mathbf P^{g-1}\longrightarrow\operatorname{Gr}(2,r)
\tag{28}
$$

whose value is the line which occurs as that parameter's incidence fibre. Every such line lies in the single surface $Z$.

A nonplane integral surface has at most a one-dimensional family of distinct lines. Indeed, a two-dimensional line family would give a positive-dimensional family through a general smooth point of the surface. Those lines lie in its projective tangent plane and sweep that plane, forcing the surface itself to be a plane. Thus (12) makes the reduced family of lines on $Z$ at most one-dimensional.

Any morphism from $\mathbf P^n$, $n\ge2$, to a projective curve is constant. Otherwise the pullback of an ample line bundle of the curve would be $\mathcal O_{\mathbf P^n}(d)$ with $d>0$; its square vanishes as a pullback from a curve but is nonzero after restriction to a plane. Therefore (28) is constant when $g\ge3$.

Its lines would then all be the same line, contradicting the surface image of (18). Hence $s_Z=g-1$ is impossible. Together with (16), this proves $s_Z\le g-2$.

## Remaining case

The two-generator calculation controls the actual source image, rather than an abstract Artinian target. At arbitrary Picard rank it identifies small effective source primes and makes the existing individual contraction available. At Picard rank one it removes divisorial nonnormality. Defect supported on a curve, at a point, or at the affine vertex remains possible; normality in codimension one alone does not make the image normal or the polarization very ample.

For $g\ge3$, the first surviving surface case is a three-generator module with generic defect dimension one. Its incidence can map birationally to a surface in $\mathbf P^2$, so the line-family argument no longer applies. The general linear presentation does not supply the scroll degree bound used in (27) in this case.

Neither the number $g$ nor the remaining support is bounded here. Simultaneous contraction, compatibility with the original field map, integral volume decrease, and a controlled source-changing endpoint remain open. No Hodge bound is inferred solely from the normality or defect-rank conclusions.
