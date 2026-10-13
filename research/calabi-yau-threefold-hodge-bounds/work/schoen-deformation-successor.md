# Small successor of the Schoen deformation class

Research date: 2026-10-13. This combines the whole-class transport theorem in [small-deformation-closure.md](small-deformation-closure.md) with the grid calculation in [schoen-small-transition.md](schoen-small-transition.md). The new geometric input supplied here is local completeness of the original smooth Schoen family. The combined conclusion is pending independent review.

## Result

Let $\mathcal D_{\mathrm{Sch}}$ be the smooth projective deformation class containing a general smooth Schoen fiber product of two rational elliptic surfaces with section and disjoint discriminant sets. Suppose

\[
X\longrightarrow Z\rightsquigarrow Y,
\qquad X\in\mathcal D_{\mathrm{Sch}},
\]

is a nontrivial projective small contraction followed by a smooth projective smoothing. The source $X$ is allowed to be any member of the entire deformation class; no fiber-product presentation of $X$ is assumed.

Then, for some integers $2\leq a\leq b\leq9$,

\[
\boxed{
(h^{1,1}(Y),h^{2,1}(Y))
=(20-a-b,\ 20+ab-a-b).
}
\tag{1}
\]

Every pair in (1) occurs. There are exactly $36$ distinct such Hodge pairs, and

\[
\boxed{h^{1,1}(Y)+h^{2,1}(Y)
=36+(a-2)(b-2)\leq85.}
\tag{2}
\]

The bound is sharp: $a=b=9$ gives the bicubic smoothing with Hodge pair $(2,83)$.

In particular, no member of $\mathcal D_{\mathrm{Sch}}$ has a smoothable projective small contraction of relative Picard rank one or two. The rank of a smoothable small contraction is $a+b-1$, hence lies between $3$ and $17$. No one-step small successor has Picard rank one.

The successor varieties also lie in finitely many smooth projective deformation classes, by whole-class transport and the established nef cone conjecture on a general Schoen representative. The number $36$ counts Hodge pairs, not deformation classes; equality of Hodge numbers is not used to identify deformation classes.

## Complete local family

The completeness input is classical. [Schoen, *On fiber products of rational elliptic surfaces with section*, §8, pp. 193–195](https://gdz.sub.uni-goettingen.de/download/pdf/PPN266833020_0197/LOG_0018.pdf), computes the deformation dimension and studies the Kodaira–Spencer map. The general smooth case has dimension $19$. A directly applicable later formulation is [Kapustka–Kapustka, *Fiber products of elliptic surfaces with section and associated Kummer fibrations*, Proposition 1.8 and its proof](https://arxiv.org/pdf/0802.3760), which realizes the relevant family as an open set in the Kuranishi space. Its Corollary 1.17 also treats deformation of semistable fiber products.

For disjoint discriminants, the Weierstrass coefficients have dimensions $5,7,5,7$. The two independent Weierstrass scalings and the common $\operatorname{PGL}_2$ action give

\[
(5+7+5+7)-2-3=19.
\]

A dimension count alone would not establish completeness unless the Kodaira–Spencer rank were controlled. The following explicit calculation supplies that rank directly for the original split-bicubic presentation.

## Tangent calculation

Put

\[
A=\mathbf P^2_x\times\mathbf P^1_t\times\mathbf P^2_y,
\qquad
D_1=(3,1,0),\quad D_2=(0,1,3).
\]

The threefold is the smooth complete intersection

\[
F=t_0f_0(x)+t_1f_1(x)=0,
\qquad
G=t_0g_0(y)+t_1g_1(y)=0.
\tag{3}
\]

For general pencils, each corresponding surface in $\mathbf P^2\times\mathbf P^1$ is the blowup of the nine transverse base points of a cubic pencil and is a rational elliptic surface with section. Requiring twelve distinct nodal singular fibers on each surface and disjoint discriminant sets is an open condition on the coefficients.

The equation parameter space is an open subset of

\[
\mathbf P H^0(A,\mathcal O_A(D_1))
\times
\mathbf P H^0(A,\mathcal O_A(D_2))
\cong\mathbf P^{19}\times\mathbf P^{19}.
\tag{4}
\]

Its dimension is $38$. Let $I_X$ be the ideal of $X$ in $A$. The Koszul resolution is

\[
0\longrightarrow\mathcal O_A(-D_1-D_2)
\longrightarrow\mathcal O_A(-D_1)\oplus\mathcal O_A(-D_2)
\longrightarrow I_X\longrightarrow0.
\tag{5}
\]

Tensor (5) by $\mathcal O_A(D_i)$. The first term is $\mathcal O_A(-D_j)$, $j\ne i$, which is acyclic because its $\mathbf P^1$ degree is $-1$. The middle terms are $\mathcal O_A$ and $\mathcal O_A(D_i-D_j)$. The latter has zero $H^0$ and $H^1$: for example, $D_1-D_2=(3,0,-3)$ has its first nonzero cohomology in degree two. Consequently

\[
h^0(I_X(D_i))=1,\qquad H^1(I_X(D_i))=0,
\qquad h^0(\mathcal O_X(D_i))=20-1=19.
\tag{6}
\]

Since $N_{X/A}\cong\mathcal O_X(D_1)\oplus\mathcal O_X(D_2)$, restriction of the varying equations identifies the tangent space of (4) with

\[
H^0(X,N_{X/A}),\qquad h^0(N_{X/A})=38.
\tag{7}
\]

Next tensor (5) by $T_A$. The Euler sequence on projective space and Künneth give the following complete cohomology table for the negative terms:

| Bundle on $A$ | Nonzero cohomology |
| --- | --- |
| $T_A(-D_1)$ | $H^2\cong\mathbf C^2$ |
| $T_A(-D_2)$ | $H^2\cong\mathbf C^2$ |
| $T_A(-D_1-D_2)$ | $H^4\cong\mathbf C^3$ |

For example, in $T_A(-D_1)$ only the tangent summand from $\mathbf P^1$ contributes: it is $\mathcal O_A(-3,1,0)$ and has $h^2=2$. In the last row, the two $\mathbf P^2$ tangent summands use $H^1(\mathbf P^2,T_{\mathbf P^2}(-3))\cong\mathbf C$, and the middle summand is $\mathcal O_A(-3,0,-3)$; each contributes one degree-four class.

It follows from (5) that

\[
H^0(A,I_X\otimes T_A)=H^1(A,I_X\otimes T_A)=0.
\]

Thus all ambient vector fields along $X$ come from $A$, and

\[
H^0(A,T_A)\xrightarrow{\sim}H^0(X,T_A|_X),
\qquad h^0(T_A|_X)=8+3+8=19.
\tag{8}
\]

The normal sequence

\[
0\longrightarrow T_X\longrightarrow T_A|_X
\longrightarrow N_{X/A}\longrightarrow0
\]

identifies the Kodaira–Spencer map of (4) with its connecting homomorphism. Since $X$ is strict Calabi–Yau,

\[
H^0(T_X)=H^0(\Omega_X^2)=0.
\]

Therefore the kernel of this Kodaira–Spencer map has dimension exactly $19$ by (8), and its rank is

\[
38-19=19=h^1(T_X)=h^{2,1}(X).
\tag{9}
\]

Here the known Schoen Hodge pair $(19,19)$ is used as the source input. Equations (6)–(9) justify the tangent rank, instead of inferring it from a count of coefficients modulo coordinate changes.

Choose a $19$-dimensional local analytic slice to the ambient automorphism orbit in (4). Its Kodaira–Spencer map is an isomorphism. Both the slice and the Kuranishi space are smooth, so the analytic inverse-function theorem identifies a neighborhood in the slice with a full Kuranishi neighborhood. After shrinking, all its members still satisfy the open nodal-fiber and disjoint-discriminant conditions. This proves the required local completeness.

## Choice of the generic representative

Start at a general split bicubic satisfying the hypotheses of [schoen-small-transition.md](schoen-small-transition.md). The preceding slice shows that its full local deformation space is represented by the same original Schoen construction on a nonempty open neighborhood.

The exceptional sets to avoid in the generic-representative theorem of [small-deformation-closure.md](small-deformation-closure.md) form a countable union of proper closed analytic subsets of this full local space. Their complement meets the Schoen open neighborhood. Hence the representative $X^{\mathrm{gen}}$ appearing in that theorem may be chosen to be an original general Schoen fiber product, with the nef-cone and grid description already established.

This is the needed genericness statement. It is stronger than exhibiting a $19$-parameter family without proving its differential has full rank, and it does not require every distant member of the deformation class to retain the same presentation.

## Successor calculation over the entire class

The whole-class theorem says that any small-transition smoothing from any $X\in\mathcal D_{\mathrm{Sch}}$ is smoothly deformation equivalent to a small-transition smoothing from this $X^{\mathrm{gen}}$. On the latter source, the existing grid calculation gives exactly

\[
(h^{1,1},h^{2,1})=(20-a-b,20+ab-a-b),
\qquad 2\leq a,b\leq9.
\]

Every such grid exists on a general source by choosing subsets of the nine disjoint exceptional sections in each cubic-pencil presentation. Thus there is equality of the possible Hodge-pair sets, rather than only containment. Swapping $a,b$ changes no pair. Conversely, the Hodge pair determines

\[
a+b=20-h^{1,1}(Y),\qquad
ab=h^{2,1}(Y)-h^{1,1}(Y),
\]

and therefore determines the unordered pair $\{a,b\}$. There are $8\cdot9/2=36$ possibilities. Formula (2) and its sharpness follow.

Every source in the class has $h^{1,1}=19$, so the transition formula gives relative Picard rank $a+b-1$. The Euler change is also fixed:

\[
e(X)-e(Y)=2ab\leq162.
\tag{10}
\]

For a special source, its exceptional curves and terminal singularities need not be a disjoint nodal grid. Equation (10) controls the total transition complexity through deformation of the target, without asserting that those special local singularities are nodes.

Finally, the nef cone conjecture on the general representative is [Grassi–Morrison, *Automorphisms and the Kähler cone of certain Calabi–Yau manifolds*, Proposition 3.1 and Corollary 3.2](https://arxiv.org/pdf/alg-geom/9212004). Combining its finite contraction-face orbit consequence with the unique smoothing class of a terminal target gives finitely many successor deformation classes throughout $\mathcal D_{\mathrm{Sch}}$.

The result concerns one forward small transition from the entire original Schoen smooth deformation class. It does not identify contractions on arbitrary flops with grids, and it does not propagate the numerical bound $85$ through additional transitions from the successor classes.
