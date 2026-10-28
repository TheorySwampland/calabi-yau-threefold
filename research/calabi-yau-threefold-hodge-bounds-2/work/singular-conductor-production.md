# Excluding the singular cone conductor

Date: 2026-10-28. Starting state: `609cf17`. Status: new actual-module identification and local obstruction, pending separate mathematical review. The remaining two-generator cone conductor is excluded on the isolated terminal Gorenstein ample model. Combined with the preceding smooth-scroll fibration, this removes divisorial two-generator normalization defect throughout that residual sector. Curve, point, and affine-vertex defects, and generator count at least three, remain open.

## Source and result

Use the actual source hypotheses and notation of [conductor-model-production.md](conductor-model-production.md#source-and-result):

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
0\le c\le2V,\qquad |H|\text{ free},
\qquad r=h^0(H)=\frac{2V+c}{12}.
\tag{1}
$$

Here $X$ is smooth strict projective Calabi–Yau, and $H$ is the actual minimum integral nef-big movable-volume selector. Let

$$
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad
T=\mathbf C[R_1],\qquad Q=R/T,
\tag{2}
$$

and assume that the primitive quadratic ring-generator count is $g=2$. The established actual source presentation is

$$
P(-3)^h\xrightarrow M P(-2)^2\longrightarrow Q\longrightarrow0,
\qquad P=\operatorname{Sym}R_1.
\tag{3}
$$

Let $X\to Y=\operatorname{Proj}R\xrightarrow\nu C=\operatorname{Proj}T$ be the ample-model factorization. Assume $Y$ has isolated terminal Gorenstein singularities, as supplied by the small-model theorem in its stated high-volume residual range.

**Theorem.** The nonnormal locus of $C$ cannot have a rational normal scroll cone $Z=S(0,t)$ as a surface component.

More precisely, the actual conductor algebra over its vertex would have one underlying point $y$ and would satisfy

$$
\boxed{t\le\operatorname{edim}\mathcal O_{Y,y}\le4.}
\tag{4}
$$

But the source incidence and atomicity give $t\ge r-3\ge119$. This is a contradiction. The proof does not require the inverse conductor to be Gorenstein, Cartier, reduced, or normal.

The smooth-scroll case already gives a genus-one fibration of a smooth flop model by [the preceding source-model construction](conductor-model-production.md#cartierization-on-the-small-ample-model). Therefore, outside the inherited fibred bounded sector,

$$
\boxed{g=2\quad\Longrightarrow\quad
C\text{ is normal in codimension one}}
\tag{5}
$$

at arbitrary Picard rank under the small-model hypotheses. This does not imply $S_2$, full normality, or normal generation.

## The actual pencil has only one possible extra coordinate

Suppose for contradiction that $Z=S(0,t)$ occurs. The incidence theorem in [linear-defect-source.md](linear-defect-source.md#the-incidence-of-a-linear-presentation) identifies the entire projectivization of $\widetilde Q(2)$ with the ruled surface of a constant-rank pencil

$$
\phi:\mathcal O_{\mathbf P^1}^r\longrightarrow
\mathcal O_{\mathbf P^1}(1)^h.
\tag{6}
$$

Its kernel and image have the splittings

$$
K\simeq\mathcal O\oplus\mathcal O(-t),\qquad
E=\operatorname{im}\phi\simeq
\mathcal O^u\oplus\mathcal O(1)^t,
\qquad u=r-t-2.
\tag{7}
$$

The zero-degree kernel summand is the cone vertex coordinate. The complete tautological image spans $\mathbf P^{t+1}$. Every ambient linear form vanishing on this span also vanishes on a source prime dominating $Z$. Minimum atomicity permits at most one such independent form, hence

$$
\boxed{u\in\{0,1\},\qquad r-3\le t\le r-2.}
\tag{8}
$$

The next reduction concerns the **whole linear presentation** (3). It is the step that determines the actual module at the vertex, where the incidence alone does not identify a conductor scheme.

### No extra coordinate

If $u=0$, the injection $E=\mathcal O(1)^t\hookrightarrow\mathcal O(1)^h$ is a constant matrix. Constant row operations in (6) remove its redundant rows. The constant kernel section gives a vertex coordinate $v$ which does not occur in the remaining pencil. Removing it leaves

$$
0\longrightarrow\mathcal O(-t)
\longrightarrow\mathcal O^{t+1}
\longrightarrow\mathcal O(1)^t\longrightarrow0.
\tag{9}
$$

Dualizing and taking global sections identifies the quotient map with the complete evaluation of $H^0(\mathbf P^1,\mathcal O(t))$. Indeed, $H^1(\mathcal O(-1))=0$ and both spaces of sections have dimension $t+1$. After choosing its monomial basis, the pencil has the standard relations

$$
\lambda_1x_i-\lambda_0x_{i+1},\qquad 0\le i<t.
\tag{10}
$$

Here $x_0,\ldots,x_t,v$ are the ambient coordinates. All changes were constant row operations, constant changes of the two module generators, or linear changes of ambient coordinates, so they preserve the presented module.

### One extra coordinate

Suppose $u=1$. With respect to $E=\mathcal O\oplus\mathcal O(1)^t$, its injection into $\mathcal O(1)^h$ is

$$
[\ell(\lambda),C],
\tag{11}
$$

where $C$ is a constant rank-$t$ matrix and $\ell$ is a column of linear forms in $\lambda_0,\lambda_1$. Constant row operations put $C$ into an identity block. The remaining entries of $\ell$ have no common zero, since the image is a subbundle. They therefore span $H^0(\mathcal O(1))$ and can be reduced to $\lambda_0,\lambda_1$, with zero further entries. Subtracting constant multiples of these two rows removes every component of $\ell$ in the identity block.

The surjection $\mathcal O^r\to E$ has a nonzero constant component $w$ in its $\mathcal O$ summand. Choose $w$ as one ambient coordinate. The two isolated rows of the total pencil are $\lambda_0w$ and $\lambda_1w$. They remove the $w$-column from the remaining rows by constant row operations. The rest is the surjection in (9), with the additional constant vertex coordinate $v$.

Thus the original module presentation is the standard one (10), together with the two relations $we_0=we_1=0$. No unidentified module supported at the vertex is left by this reduction.

## Identification with the Veronese module

In both cases, after suppressing the coordinate $w$ when present, the module $Q(2)$ is the cokernel of

$$
\begin{pmatrix}
-x_1&-x_2&\cdots&-x_t\\
x_0&x_1&\cdots&x_{t-1}
\end{pmatrix}
\tag{12}
$$

over $\mathbf C[v,x_0,\ldots,x_t]$.

Every $2\times2$ minor of (12) annihilates both cokernel generators: use $x_ie_1=x_{i+1}e_0$ twice. The quotient by these minors is the rational-normal-curve cone ring

$$
\mathbf C[v,z_0^t,z_0^{t-1}z_1,\ldots,z_1^t],
\qquad x_i=z_0^{t-i}z_1^i.
\tag{13}
$$

Over this ring, send $e_0$ to $z_0$ and $e_1$ to $z_1$. Its image is the module of monomials whose total $z$-degree is one modulo $t$. If $az_0+bz_1=0$, unique factorization in the polynomial ring gives

$$
(a,b)=(z_1q,-z_0q),
$$

where $q$ has degree $t-1$ modulo $t$. That module is generated by its $t$ monomials of degree $t-1$, and they give exactly the columns in (12). Hence the displayed cokernel equals this semi-invariant module, including at the vertex.

Complete at the projective vertex. Put

$$
\mathscr R=\mathbf C[[z_0,z_1]]^{\mu_t},\qquad
M_j=\{q:q(\zeta z_0,\zeta z_1)=\zeta^j q(z_0,z_1)\}.
\tag{14}
$$

The twist by $2\mathcal O_Z(1)$ is locally trivial. The actual local conclusion is therefore

$$
\boxed{\widehat{\widetilde Q}_v\simeq M_1,
\qquad\operatorname{Ann}(\widetilde Q)=\mathcal I_Z.}
\tag{15}
$$

The module is faithful and rank one over the reduced cone ring. It is Cohen–Macaulay: it is a character summand of the finite regular extension $\mathbf C[[z_0,z_1]]$ of $\mathscr R$. This proves an actual conductor statement, rather than one only about a reflexive hull or a projectivization.

## The full inverse conductor is Cohen–Macaulay

The annihilator in (15) is the conductor of $\nu:Y\to C$, hence an ideal of both structure sheaves. Define its actual inverse conductor scheme $D_Y\subset Y$ by that ideal. The completed algebra $B$ over the cone vertex fits into

$$
0\longrightarrow\mathscr R\longrightarrow B
\longrightarrow M_1\longrightarrow0.
\tag{16}
$$

Both end terms are Cohen–Macaulay of dimension two, so $B$ is Cohen–Macaulay. It is also torsion-free over $\mathscr R$ and has generic rank two.

The generic degree-two trace extends across the codimension-one points of the normal $\mathscr R$, where the finite Cohen–Macaulay module is free, and then extends over the vertex. Dividing by two splits the first map in (16). Consequently

$$
\boxed{B=\mathscr R\oplus M_1}
\tag{17}
$$

as modules, with $M_1$ identified with the trace-zero summand. The product of two trace-zero elements belongs to $\mathscr R$. This follows in the generic rank-two algebra from Cayley–Hamilton and polarization, and extends by torsion-freeness. It also holds if that generic algebra is split or nonreduced.

Unlike the earlier divisor-cycle argument, (16) concerns the full conductor scheme. Its identification is justified by the exact presentation calculation (9)–(15); it is not inferred merely from its reduced support.

## The tangent-space obstruction

Let $\mathfrak m$ be the maximal ideal of $\mathscr R$. The vector space

$$
W=M_1/\mathfrak mM_1
$$

has dimension two, with generators given by $z_0,z_1$. Equation (17) gives the fibre algebra $B/\mathfrak mB=\mathbf C\oplus W$, whose products in $W$ land in $\mathbf C$.

Associativity forces those scalar products to vanish. Indeed, if $x,z\in W$ are independent and $y\in W$, write the scalar multiplication as $b$. Then

$$
b(x,y)z=(xy)z=x(yz)=b(y,z)x,
$$

so both coefficients vanish. Thus $W^2=0$. The fibre algebra is local; consequently $B$ has a single maximal ideal

$$
\mathfrak n=\mathfrak m\oplus M_1.
\tag{18}
$$

Let $J\subset\mathfrak m$ be the image of the multiplication $M_1M_1\to\mathscr R$. Then

$$
\mathfrak n^2=(\mathfrak m^2+J)\oplus\mathfrak mM_1.
\tag{19}
$$

Since $M_1$ has two generators, $J$ is generated by their three pairwise products. Its image in $\mathfrak m/\mathfrak m^2$ therefore has dimension at most three. The Veronese cone has

$$
\dim_{\mathbf C}\mathfrak m/\mathfrak m^2=t+1,
$$

given by its degree-$t$ invariant monomials. Equations (18)–(19) now imply

$$
\boxed{
\operatorname{edim}B
=\dim\frac{\mathfrak m}{\mathfrak m^2+J}
+\dim\frac{M_1}{\mathfrak mM_1}
\ge(t+1-3)+2=t.
}
\tag{20}
$$

Because $B$ is the completed local algebra of the actual closed subscheme $D_Y\subset Y$ at its unique inverse vertex, it is a quotient of $\widehat{\mathcal O}_{Y,y}$. A quotient cannot increase embedding dimension. An isolated terminal Gorenstein threefold singularity is a hypersurface germ in four variables; a regular threefold point has embedding dimension three. Thus

$$
t\le\operatorname{edim}B
\le\operatorname{edim}\mathcal O_{Y,y}\le4.
\tag{21}
$$

This contradicts $t\ge r-3\ge119$ and proves the theorem. At a regular inverse vertex, the same argument gives the sharper local bound $t\le3$ without using a canonical-module calculation.

## Completed sector and remaining defect

The previous smooth-scroll construction and the present cone obstruction exhaust the two possible scroll types for divisorial $g=2$ support. The singular cone case is now closed by an actual local algebra of the normalization, without an unproved Cartier or Gorenstein identification of the inverse conductor.

The conclusion is codimension-one normality of the complete first image in the stated nonfibred small-model sector. It does not eliminate defect on curves, isolated points, or the affine vertex. The one-generator line persistence result remains applicable, and the general $g\ge3$ surface case is unchanged. No smooth deformation to a standard ring, new lower-degree source field, or absolute Hodge bound follows from (5) alone.
