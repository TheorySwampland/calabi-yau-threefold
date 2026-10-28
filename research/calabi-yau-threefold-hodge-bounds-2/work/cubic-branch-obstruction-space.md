# The obstruction space for deforming a cubic branch

Date: 2026-10-28. Status: new coherent deformation calculation and obstruction to an irregularity-based shortcut, pending separate mathematical review. The calculation separates arbitrary double-cover deformations from deformations that still arise from the actual cubic map. It does not supply a transverse cubic family in the remaining non-klt case.

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ be a non-Galois cubic subfield. Let $L/K$ be its $S_3$ normal closure. The finite normalization over the smooth source is a normal flat double cover

$$
p:Z=\operatorname{Norm}_{L}(X)\longrightarrow X,
\qquad p_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad b\in H^0(X,N^2),\quad B=(b=0)\text{ reduced}.
\tag{1}
$$

The line bundle and branch description are the inherited [cubic branch criterion](cubic-residual-bound.md#the-cubic-branch-criterion). Let $\mu:Y\to Z$ be a smooth projective resolution. Write

$$
q_L=h^1(Y,\mathcal O_Y),
\qquad q_Z=h^1(Z,\mathcal O_Z).
$$

These two quantities are not identified when $Z$ is noncanonical.

## What zero irregularity implies

Finite pushforward in (1) gives

$$
q_Z=h^1(X,N^{-1}).
$$

The Leray sequence for $\mu$ gives the exact segment

$$
0\longrightarrow H^1(X,N^{-1})
\longrightarrow H^1(Y,\mathcal O_Y)
\longrightarrow H^0(Z,R^1\mu_*\mathcal O_Y)
\longrightarrow H^2(X,N^{-1}).
\tag{2}
$$

Consequently $q_L=0$ implies

$$
\boxed{H^1(X,N^{-1})=0,\qquad
H^0(Z,R^1\mu_*\mathcal O_Y)\hookrightarrow H^2(X,N^{-1}).}
\tag{3}
$$

Serre duality on the Calabi–Yau source identifies the two groups on the right sides with $H^2(X,N)^*$ and $H^1(X,N)^*$, respectively. Equation (3) does not state vanishing of $H^1(X,N^2)$ or of any branch-jet or Jacobian-ideal cohomology group.

There is a stronger limitation in the isolated-singularity sector.

**Proposition.** If $N$ is ample and $Z$ has only isolated singularities, then $q_L=0$ automatically, without a klt or canonical assumption on $Z$.

**Proof.** The double cover is a hypersurface over smooth $X$, so it is Cohen–Macaulay. For a normal isolated Cohen–Macaulay singularity of dimension three, $R^1\mu_*\mathcal O_Y=0$. This is [Fujino, *On isolated log canonical singularities with index one*, Lemma 2.1, version 1.26 of 2011-05-06](https://www.math.kyoto-u.ac.jp/~fujino/is-sing-ishii4.pdf); that lemma itself assumes Cohen–Macaulayness and isolation, not log canonicity. Applying it at the finitely many singular points gives the global vanishing. Kodaira vanishing and Serre duality give $H^1(X,N^{-1})=H^2(X,N)^*=0$. Equation (2) proves the proposition. $\square$

If $\rho(X)=1$ and $B\ne0$, the line bundle $N$ in (1) is ample: its numerical class is a positive multiple of the ample generator, since $2N$ is represented by a nonzero effective divisor. Thus every actual cubic normalization in this Picard-one isolated-singularity sector already has $q_L=0$. The irregularity condition imposes no further restriction there. It cannot distinguish a canonical branch from an isolated non-klt branch in that sector.

The remaining local coherent correction can live in $R^2\mu_*\mathcal O_Y$. For example, under the ample and isolated hypotheses the next part of the Leray spectral sequence is

$$
0\longrightarrow H^2(Y,\mathcal O_Y)
\longrightarrow H^0(Z,R^2\mu_*\mathcal O_Y)
\longrightarrow H^3(Z,\mathcal O_Z)
\longrightarrow H^3(Y,\mathcal O_Y)
\longrightarrow0.
\tag{4}
$$

Here $H^2(Z,\mathcal O_Z)=0$, while

$$
H^3(Z,\mathcal O_Z)=\mathbf C\oplus H^0(X,N)^*.
$$

Thus the disappearance of the irregularity term does not remove the top coherent correction or the loss of canonical forms. No numerical bound for those terms is inferred from (4).

### The exact multiplier-ideal contribution

The [canonical extension calculation](complete-system-untwisting.md#the-canonical-extension-ideal-at-arbitrary-centres), contributed by the complete-system route, yields a stronger cohomological identity. Put

$$
\mathcal J=\mathcal J(X,B/2),\qquad
Q=N\otimes(\mathcal O_X/\mathcal J),
$$

and write $h:Y\to X$ for the composite cover resolution. That calculation proves

$$
h_*\omega_Y=\mathcal O_X\oplus(N\otimes\mathcal J),
$$

with invariant and anti-invariant summands respectively. Grauert–Riemenschneider vanishing for $Y\to Z$, followed by the finite map $Z\to X$, gives $R^ih_*\omega_Y=0$ for $i>0$. Hence Serre duality and the strict-source vanishing give

$$
q_L=h^2(X,N\otimes\mathcal J).
$$

If $N$ is ample, the exact sequence $0\to N\otimes\mathcal J\to N\to Q\to0$ and Kodaira vanishing therefore give

$$
\boxed{q_L=h^1(X,Q)
=h^1\bigl(X,N\otimes(\mathcal O_X/\mathcal J(X,B/2))\bigr).}
\tag{4a}
$$

In particular, a zero-dimensional non-klt defect forces $q_L=0$ even if canonical singularities elsewhere are not isolated. Equation (4a) does not force the multiplier ideal to be trivial: it controls the first cohomology of its quotient, not the local defect or the branch-response image.

The same sequence also gives

$$
h^0(Q)=h^0(N)+1-p_g(Y)+h^{2,0}(Y).
\tag{4b}
$$

Thus even the section count of the defect is accompanied by canonical-form loss and cover Hodge terms. Neither (4a) nor (4b) supplies a bound or nonvanishing for the source smoothing response below.

## The branch pair deformation complex

Let $\mathcal A_N$ be the Atiyah sheaf of the line bundle $N$, with exact sequence

$$
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal A_N
\longrightarrow T_X\longrightarrow0.
\tag{5}
$$

An operator in $\mathcal A_N$ acts on $N^2$ through the induced operator. Define the two-term complex

$$
\boxed{\mathcal C_b=[\mathcal A_N\xrightarrow{\ d_b\ }N^2],}
\qquad \mathcal A_N\text{ in degree }0,\quad N^2\text{ in degree }1,
\tag{6}
$$

where $d_b(D)=D(b)$. In a local frame, if $D$ has symbol $v$ and scalar part $a$, then

$$
d_b(v,a)=v(b)+2ab.
\tag{7}
$$

The hypercohomology $\mathbb H^1(X,\mathcal C_b)$ is the first-order deformation space of the triple $(X,N,b)$ modulo its infinitesimal isomorphisms. This can be seen directly by Čech descent: a first-order deformation of $(X,N)$ is an Atiyah-sheaf cocycle, local branch variations must differ by its action on $b$, and changes of trivialization are the degree-zero coboundaries of (6). It is the branch decoration of the usual Atiyah deformation complex, rather than a self-Ext problem for a spherical selector.

The sheaf cohomology of (6) is

$$
\mathcal H^0(\mathcal C_b)=T_X(-\log B),
\qquad
\mathcal H^1(\mathcal C_b)=\mathcal Q_b,
\tag{8}
$$

where

$$
\mathcal Q_b=
N^2/\bigl(db(T_X)+b\mathcal O_X\bigr).
\tag{9}
$$

Locally this is the Tjurina sheaf $N^2\otimes\mathcal O_X/(b,\partial b)$. Formula (8) follows because a vector field lifts to the kernel of (7) precisely when it preserves the ideal of $B$; the scalar part is then uniquely determined. The cokernel is (9). These descriptions remain valid for a singular reduced branch divisor.

## Global tangent and local smoothing obstruction

Strictness gives $H^0(T_X)=H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. From (5),

$$
H^0(\mathcal A_N)=\mathbf C,
\qquad H^1(\mathcal A_N)\simeq H^1(T_X).
$$

The map on global scalar operators is multiplication by $2b$. Taking hypercohomology of (6) therefore gives

$$
\boxed{
0\longrightarrow H^0(X,N^2)/\mathbf Cb
\longrightarrow\mathbb H^1(X,\mathcal C_b)
\longrightarrow
\ker\!\left[H^1(X,T_X)\xrightarrow{\partial_b}H^1(X,N^2)\right]
\longrightarrow0.}
\tag{10}
$$

In particular,

$$
\dim\mathbb H^1(X,\mathcal C_b)
\le h^0(X,N^2)-1+h^{2,1}(X).
\tag{11}
$$

The map $\partial_b$ is the branch-section lifting obstruction induced by its Atiyah action. Equation (3) does not force its target to vanish. If $N$ is ample, $H^1(X,N^2)=0$ by Kodaira vanishing, so all source directions occur in (10), independently of $q_L$.

There is also an explicit all-orders interpretation in that ample case. The line bundle $N$ extends uniquely over local source deformations, and positive-twist cohomology vanishing makes its spaces of branch sections a vector bundle. Nonzero branch sections modulo scalar form a smooth projective-bundle germ over the smooth Calabi–Yau deformation base. Thus arbitrary double-cover data have no additional local obstruction there. The requirement that the cover still be the normal closure of a cubic subfield is not part of this projective-bundle construction.

The truncation of (6) by the two sheaves in (8) gives a second exact sequence:

$$
\boxed{
0\longrightarrow H^1(T_X(-\log B))
\longrightarrow\mathbb H^1(\mathcal C_b)
\xrightarrow{\ell_b}H^0(\mathcal Q_b)
\xrightarrow{\mathrm{ob}_{\rm gl}}H^2(T_X(-\log B)).}
\tag{12}
$$

Consequently the finite-dimensional space of local branch directions not realized by a global first-order deformation of the double-cover data is

$$
\boxed{\operatorname{coker}\ell_b
\simeq\operatorname{im}\mathrm{ob}_{\rm gl}
\subseteq H^2(T_X(-\log B)).}
\tag{13}
$$

For isolated branch singularities, $H^0(\mathcal Q_b)$ is the direct sum of their Tjurina spaces. Its dimension is the sum of the Tjurina numbers. For a positive-dimensional singular locus, (12) still holds, but a surjection onto global sections of this sheaf is not asserted to be a versal deformation of every analytic germ along that locus.

One can locate the fixed-source part more concretely. Let $\mathcal J_b$ be the intrinsic Jacobian ideal whose local generators are $(b,\partial b)$. Then

$$
0\longrightarrow\mathcal J_bN^2
\longrightarrow N^2\longrightarrow\mathcal Q_b\longrightarrow0
$$

gives

$$
\boxed{
\operatorname{coker}\!\left[H^0(N^2)\longrightarrow H^0(\mathcal Q_b)\right]
\simeq
\ker\!\left[H^1(\mathcal J_bN^2)\longrightarrow H^1(N^2)\right].}
\tag{14}
$$

If $N$ is ample, the right side is $H^1(\mathcal J_bN^2)$. Vanishing of $H^1(N^2)$ alone therefore does not imply local smoothing surjectivity, even for arbitrary branch variations on the fixed source. Moving the source can supply additional directions through (12), but $q_L=0$ does not identify those directions.

## The actual cubic image

Now suppose an actual parameter germ $\mathcal P$ of cubic maps has been constructed, with degree three retained, and that the corresponding source-normalized double covers form a flat family described locally by $(\mathcal X,\mathcal N,b_{\mathcal P})$. This assumption is needed to define the following branch map. An arbitrary element of $H^0(X,N^2)$ is not declared to come from this family.

Its tangent map and local branch response are

$$
T_0\mathcal P\xrightarrow{\alpha}
\mathbb H^1(\mathcal C_b)
\xrightarrow{\ell_b}H^0(\mathcal Q_b),
\qquad \beta=\ell_b\alpha.
\tag{15}
$$

Put $I_{\rm gl}=\operatorname{im}\ell_b$. The actual local obstruction quotient has the exact decomposition

$$
\boxed{
0\longrightarrow I_{\rm gl}/\operatorname{im}\beta
\longrightarrow H^0(\mathcal Q_b)/\operatorname{im}\beta
\longrightarrow\operatorname{im}\mathrm{ob}_{\rm gl}
\longrightarrow0.}
\tag{16}
$$

The rightmost term is the global branch obstruction from (13). The leftmost term records the additional restriction that a global branch direction must arise from the cubic field inclusion. Neither is removed by (3). In particular, smoothness of the parameter space of arbitrary double covers does not imply surjectivity of $\beta$.

For isolated branch singularities, there is a precise sufficient production criterion. If $\mathcal P$ is a smooth actual cubic-map germ and $\beta$ is onto the sum of the Tjurina spaces of all branch singularities, its classifying map to the product of the local hypersurface deformation bases is a submersion. Those local bases are smooth for isolated hypersurface singularities. The actual family therefore contains members with all those branch singularities smoothed. Properness and openness exclude new singularities away from their chosen neighbourhoods after shrinking. The resulting smooth reduced branch gives a canonical normalization by [the cubic branch criterion](cubic-residual-bound.md#the-cubic-branch-criterion).

This is a sufficient condition. Removing the non-klt centres can require fewer directions than full versality. A nonzero quotient in (16) therefore does not prove that every actual cubic deformation retains a bad centre.

## A bound from a rank six presentation

The tangent domain in (15) can be constrained by the actual section presentation. Suppose the cubic map is given by a six-dimensional subsystem

$$
U\subset W_1=H^0(X,H),\qquad r=\dim W_1,
$$

with a genuine rank-six quadratic relation $q$. The line bundle $H$ and its sections deform as in [selector-relation-deformation.md](selector-relation-deformation.md). The cubic subfield depends on $(X,U)$; changing the chosen quadric equation while keeping $U$ fixed does not change that field or its reduced double-cover branch.

Therefore, for a family produced by varying this six-section subsystem and the source, the branch-response rank satisfies the unconditional parameter bound

$$
\boxed{\operatorname{rank}\beta
\le h^{2,1}(X)+\dim\operatorname{Gr}(6,W_1)
=h^{2,1}(X)+6(r-6).}
\tag{17}
$$

This concerns this specified presentation family, not every possible cubic map of $X$.

A refined bound uses the relation incidence. Write

$$
\mu_2:\operatorname{Sym}^2W_1\to H^0(X,2H),\qquad
K_2=\ker\mu_2,
\qquad
k_U=\dim\bigl(K_2\cap\operatorname{Sym}^2U\bigr).
$$

The earlier obstruction map is

$$
\Theta_q:H^1(T_X)\longrightarrow
H^0(2H)/\mu_2(U\cdot W_1).
$$

Since $\dim(U\cdot W_1)=6r-15$, the first-order tangent space to the projective rank-six relation incidence has dimension

$$
h^{2,1}(X)-\operatorname{rank}\Theta_q
+6r-16-\operatorname{rank}\mu_2(U\cdot W_1).
\tag{18}
$$

In the natural cubic-map locus with a relation certificate, changing that certificate inside $K_2\cap\operatorname{Sym}^2U$ gives $k_U-1$ tangent directions with zero branch response. Thus, whenever (15) is formed on that actual incidence locus,

$$
\boxed{
\operatorname{rank}\beta\le
h^{2,1}(X)-\operatorname{rank}\Theta_q
+6r-15-\operatorname{rank}\mu_2(U\cdot W_1)-k_U.}
\tag{19}
$$

The certificate directions are genuine: nearby nondegenerate quadratic forms in the same kernel on the fixed $U$ do not alter any section ratio generating the subfield. Additional degree-three or base constraints may shrink the actual tangent image further.

If the branch singularities are isolated and $\tau=\dim H^0(\mathcal Q_b)$, (17) gives

$$
\boxed{\dim\operatorname{coker}\beta
\ge\max\{0,\tau-h^{2,1}(X)-6(r-6)\}.}
\tag{20}
$$

The sharper domain bound (19) can be substituted when its specified incidence setting applies. These formulae locate the finite-dimensional comparison needed for actual cubic production. They do not bound $\tau$, $r$, or $h^{2,1}(X)$ absolutely, and a failure of full local versality is not a proof that no useful transverse direction exists.

## Consequence for the remaining case

In the Picard-one isolated-singularity branch, zero irregularity is automatic and cannot supply an extra dimension argument. The actual deformation question is whether the image of the cubic incidence under (15) meets the local directions that improve the half-branch singularities. Its two sources of failure are separated by (16): global branch deformation and preservation of the cubic presentation.

The full finite smooth locus of the cubic map already has canonical normal closure by [cubic-finite-germ-canonical.md](cubic-finite-germ-canonical.md). Hence this calculation is relevant precisely at nonfinite, indeterminate, or missing-sheet loci. No arbitrary perturbation of the double-cover branch has been substituted for a deformation of that actual cubic map.

No vanishing of (13), (14), or the cubic compatibility term in (16) has been deduced from $q_L=0$. Producing an actual parameter family and evaluating its branch response at the remaining centres is still required. The unrestricted Hodge-bound problem remains unresolved.
