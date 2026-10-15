# Finite positive-Jacobian vertex without a normal-image hypothesis

Batch-thirty-five extension: [the arbitrary-center numerical envelope](finite-center-numerical-envelope-bound.md) removes the rational-singularity and Q-Cartier-curve devices from the global proof. Together with [the arbitrary complete-intersection spinor theorem](arbitrary-complete-intersection-vertex-spinor-bound.md), it also bounds every finite complete-intersection rank-six vertex with zero Jacobian in the same Chern range. General zero-Jacobian non-complete-intersection local estimates remain open.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. The result is an absolute qualitative degree bound for the stated rank-six branch. It removes the normal-image hypothesis from the earlier vertex bounds; it does not treat a zero-Jacobian or positive-dimensional vertex intersection.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is primitive and very ample. Use the complete embedding by $|H|$. Suppose a containing rank-six quadric has finite vertex intersection, and the vertex ideal has positive Jacobian rank at every point of its support. Put

$$
d=H^3,\qquad c=c_2(X)H.
$$

There is an absolute integer $C$ such that

$$
\boxed{c\ge2d\quad\Longrightarrow\quad d\le C.}
\tag{1}
$$

No normality assumption on the projection image, Galois assumption on its function field, complete-intersection assumption on the vertex ideal, or linear-span assumption on an exceptional image is required. The argument does not calculate a useful numerical value of $C$. For a normal projection image, [the product-envelope theorem](normal-target-product-vertex-envelope-bound.md) supplies an explicit, very large constant.

The proof combines three facts: the nonplane exceptional contribution is bounded by mixed multiplicity; the plane contribution satisfies a negative-definite matrix inequality; and the relevant normalized marked surfaces belong to a bounded algebraic family. The last step controls the matrix even when the threefold projection image is not normal.

## Projection and local charge

Write the six-dimensional projection system as $W\subset H^0(X,H)$ and its base ideal as $I$. The accepted [positive-Jacobian normal form and spinor calculation](nonzero-jacobian-vertex-spinor-bound.md) give, at each base point,

$$
I=(x,JK)\subset\mathbf C[[x,y,z]],
\tag{2}
$$

where $J,K\subset\mathbf C[[y,z]]$ are parameter ideals or the unit ideal. Set

$$
\pi:Y=\operatorname{Bl}_I(X)^{\mathrm{norm}}\longrightarrow X,
\qquad I\mathcal O_Y=\mathcal O_Y(-D),
\qquad L=\pi^*H-D.
$$

The globally generated line bundle $L$ defines a proper generically finite morphism

$$
f:Y\longrightarrow T\subset Q^4\subset\mathbf P^5,
\qquad T\sim aH_{Q^4},\qquad \deg f=e.
$$

The prior spinor calculation gives integers $N,M\ge0$ with

$$
L^3=d-N-2M=2ae\le48,
\qquad 2\le a\le24,\qquad e\le12,\qquad M\le22.
\tag{3}
$$

Here $N$ is the spinor defect sum; the total Samuel charge is

$$
\mu=D L^2=N+2M.
\tag{4}
$$

These two quantities must be distinguished for a product ideal.

For clarity, the local numerical input used below can be stated on a common principalization of $J$ and $K$ on a smooth surface. Write $J\mathcal O=\mathcal O(-Z_J)$ and $K\mathcal O=\mathcal O(-Z_K)$. For an exceptional curve $E_v$, put

$$
t_v=v(J),\quad s_v=v(K),\quad
a_v=-Z_JE_v,\quad b_v=-Z_KE_v.
$$

The last two integers are nonnegative. The divisors of the normalized threefold blowup correspond to $a_v+b_v>0$. If $F_v$ is such a divisor and $S_v=f(F_v)$, then

$$
q_v:=\operatorname{coeff}_{F_v}D=t_v+s_v,
\qquad L^2F_v=a_v+b_v=\deg(F_v\to S_v)\deg S_v,
\tag{5}
$$

and

$$
N=\sum_v(t_va_v+s_vb_v),\qquad
M=\sum_vt_vb_v=\sum_vs_va_v.
\tag{6}
$$

The image $S_v$ is a plane exactly when $a_vb_v=0$. These local statements and their ruled-surface interpretation are developed in [the product-envelope note](normal-target-product-vertex-envelope-bound.md). They concern reduced image surfaces and retain finite covering degrees.

For a nonplane image, $a_v,b_v\ge1$, so $t_v,s_v\le M$. Equations (6) give

$$
\sum_{\mathrm{np}}a_v\le M,\qquad
\sum_{\mathrm{np}}b_v\le M.
$$

Consequently

$$
\mu_{\mathrm{np}}
:=\sum_{\mathrm{np}}q_vL^2F_v
\le2M^2+2M\le1012.
\tag{7}
$$

The number of nonplane exceptional divisors is at most $M$, and the sum of the degrees of the distinct nonplane image surfaces is at most $2M\le44$. Neither assertion bounds the number or multiplicity of plane exceptional divisors.

Finally, $Y$ has rational singularities. This is the suspension-blowup lemma in [the Galois projection note](galois-projection-complete-intersection-vertex-bound.md), whose proof applies to every ideal $(x,Q_0)$ with $Q_0$ primary on the smooth surface. The lemma itself has no Galois or complete-intersection hypothesis. We use it as a prior input here.

## Plane image and finiteness

Every exceptional divisor $F\subset Y$ maps finitely onto its image surface. Indeed, the fiber of the ordinary blowup over a base point is a closed subscheme of $\mathbf P(W^*)$. Normalization is finite, and the map on the fiber is precisely projection to these coordinates. In particular, no exceptional divisor maps to a curve.

No nonexceptional prime divisor of $Y$ maps into a plane $\Pi\subset Q^4$. Otherwise its image under $\pi$ would be a prime divisor $E\subset X$ on which the three independent linear equations of $\Pi\subset\mathbf P^5$ vanish. Since $E\sim mH$ for $m\ge1$, these would give three independent sections in $H^0(X,H-E)$, although this space has dimension at most one. This is impossible.

Every plane contained in $T$ is therefore an exceptional image. To see existence of a divisor above its generic point, pass to the normalization of $T$ and use a prime above the plane. A proper generically finite dominant morphism is finite at the generic point of such a divisor: a positive-dimensional generic fiber there would give a three-dimensional proper closed subset of the integral $Y$. The finite map has a prime divisor above it. Its image on $X$ cannot be a divisor by the preceding paragraph.

Thus $T$ contains only finitely many planes. Their number is at most

$$
2a^3\le27648.
\tag{8}
$$

For completeness, the maximal planes of $Q^4$ have two parameter spaces, each isomorphic to $\mathbf P^3$. Identify $Q^4$ with $\operatorname{Gr}(2,4)$. For one family, substitute $p\wedge v$ into the degree-$a$ Plücker equation of $T$ and take coefficients in $v$; these are homogeneous equations of degree $a$ in $p\in\mathbf P^3$. Use the dual description for the other family. Three general linear combinations cut out a finite set containing every plane of the appropriate ruling; Bézout bounds it by $a^3$. This count requires only finiteness and the equation of $T$, not normality. The same count was used in the prior vertex bounds.

Let

$$
\nu:\overline T\longrightarrow T,\qquad
\overline f:Y\longrightarrow\overline T
$$

be the normalization and the induced morphism. Let $P_1,\ldots,P_r$ be all prime divisors of $\overline T$ above the planes in $T$. The covering degree $\deg(P_s\to\Pi)$ is allowed to exceed one. Every divisor of $Y$ above a $P_s$ is exceptional for $\pi$.

The morphism $\overline f$ is finite in a neighborhood of $P_s$ except over finitely many points of $P_s$. If its nonfinite locus contained a curve in $P_s$, the positive-dimensional fibers over that curve would sweep out a divisor of $Y$. Such a divisor cannot be exceptional, because exceptional divisors map finitely to surfaces, and cannot be nonexceptional, because its projection image would be contained in the corresponding plane. The nonfinite locus is closed by properness. The same argument already excludes a two-dimensional component inside $P_s$.

The normalized trace for a finite map in characteristic zero splits $\mathcal O_{\overline T}\to\overline f_*\mathcal O_Y$. Rational singularities therefore descend to $\overline T$ on this neighborhood. One may use [Kovács, *A characterization of rational singularities*, Theorem 1](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf). Thus $\overline T$ is rational along $P_s$ outside a finite set. This is the required replacement for assuming that $T$ itself is normal and canonical.

## General surface

Choose a general hyperplane $A\subset\mathbf P^5$, avoiding the finite exceptional sets just obtained, and set

$$
R=T\cap A,\qquad
\overline S=\overline T\cap\nu^*A,\qquad
S_Y=f^{-1}(A),\qquad
S_X\in\mathbf P(W).
$$

These are integral surfaces, $\overline S$ is normal and is the normalization of $R$, and $S_Y$ is normal. These are general-hyperplane Bertini statements for the finite polarization on $\overline T$ and the globally generated, generically finite system on $Y$. General hyperplanes also preserve rational singularities on the rational open set. This can be seen directly on a resolution: restrict the exact sequence for a general pulled-back hyperplane and use the vanishing of higher direct images of the structure sheaf.

The surface $S_X$ is smooth. Away from the finite base locus this is Bertini. At each base point, (2) contains the regular parameter $x$, and a general member of $W$ has a nonzero coefficient of a linear parameter. There are finitely many such conditions, so they can all be satisfied. The induced map

$$
\pi_S:S_Y\longrightarrow S_X
$$

is birational. The map

$$
g:S_Y\longrightarrow\overline S
$$

has degree $e$ and is finite near the inverse image of every curve

$$
C_s=P_s\cap\overline S.
$$

The $C_s$ are distinct integral curves. Put $\delta_s=\deg(C_s\to\Pi\cap A)$; equivalently $\delta_s=\overline H C_s>0$, where $\overline H$ is the pulled-back hyperplane class. The surface $\overline S$ has rational singularities at all points of every $C_s$. Hence $C_s$ is $\mathbf Q$-Cartier on $\overline S$. More generally, every Weil curve is $\mathbf Q$-Cartier near the union of the $C_s$. The surface fact used here is finiteness of the local class group of a rational surface singularity; see [Lipman, *Rational singularities*, Proposition 17.1](https://www.numdam.org/item/PMIHES_1969__36__195_0.pdf#page=42).

Let $B_1,\ldots,B_t$ be the curves cut out by those prime divisors of $\overline T$ above nonplane image surfaces which are dominated by an exceptional divisor. They are distinct from the $C_s$. They need only be $\mathbf Q$-Cartier near the $C_s$. Define the rational intersection matrices

$$
A_{su}=C_sC_u,\qquad B_{sj}=C_sB_j.
\tag{9}
$$

Here and below intersection on a normal surface means the usual $\mathbf Q$-Cartier intersection when available, or equivalently Mumford's intersection via a resolution. In (9) a $\mathbf Q$-Cartier curve $C_s$ is always one of the two factors. Distinct effective curves have nonnegative intersection, so

$$
A_{su}\ge0\ (s\ne u),\qquad B_{sj}\ge0.
\tag{10}
$$

## Negative-definite plane matrix

The matrix $A$ is negative definite.

Take a resolution $Z\to S_Y$, and write $p:Z\to S_X$ and $q:Z\to\overline S$ for the composites. Since $g$ is finite near the $C_s$, every component above $C_s$ comes from an exceptional divisor of $\pi$; any extra curve of the resolution is also exceptional for $p$. Thus every divisor $q^*C_s$ is supported in the exceptional curve lattice of the birational morphism $p$ to the smooth surface $S_X$.

That lattice has negative-definite intersection form. Pullback of the $C_s$ is injective: pushforward gives $q_*q^*C_s=eC_s$, and the distinct prime curves are linearly independent as Weil cycles. The projection formula gives

$$
(q^*C_s)(q^*C_u)=eA_{su}.
\tag{11}
$$

Consequently $A$ is negative definite. By (10), $-A$ is a positive-definite symmetric matrix with nonpositive off-diagonal entries. Its inverse has nonnegative entries. For example, write $-A=cI-K$ with $K\ge0$ and $c$ sufficiently large. Positive definiteness and symmetry give spectral radius $\rho(K)<c$, so the convergent series $(-A)^{-1}=c^{-1}\sum_{n\ge0}(K/c)^n$ is entrywise nonnegative.

This argument does not infer negativity from a classification of singularities of $T$. Its source is the smooth surface $S_X$.

## Envelope inequality

For each $P_s$, let $F_i$ run through the prime divisors of $Y$ above it. Write

$$
q_i=\operatorname{coeff}_{F_i}D,\qquad
\rho_i=\operatorname{ord}_{F_i}(\overline f^*P_s),\qquad
\gamma_i=\deg(F_i\to P_s).
$$

The order is defined at the discrete valuation ring of the generic point of $P_s$. Since every divisor above it is exceptional,

$$
\sum_{i\mapsto s}\rho_i\gamma_i=e.
\tag{12}
$$

Set

$$
\lambda_s=\max_{i\mapsto s}\frac{q_i}{\rho_i}.
$$

For each marked nonplane prime divisor, define $\zeta_j$ by the same maximum over its exceptional branches. Nonexceptional branches have coefficient zero in $D$ and do not affect the maximum. If $\epsilon_j=\overline H B_j$, choosing a maximizing exceptional branch for each $j$ gives

$$
\sum_j\zeta_j\epsilon_j\le\mu_{\mathrm{np}},
\qquad 0<\zeta_j\le1012,
\tag{13}
$$

because its Samuel contribution is $q_i\gamma_i\epsilon_j\ge(q_i/\rho_i)\epsilon_j$. Distinct marked target primes use distinct exceptional branches in this estimate.

On a neighborhood of the $C_s$ in $\overline S$, form the $\mathbf Q$-Cartier divisor

$$
\Delta=\sum_s\lambda_s C_s+\sum_j\zeta_jB_j.
$$

The divisor $g^*\Delta-D|_{S_Y}$ is effective on the inverse image of that neighborhood. This follows coefficient by coefficient from the maxima; a branch which is not exceptional has coefficient zero in $D$. For a maximizing branch $F_i$ above $P_s$, this difference has coefficient zero on the curve $\Gamma_i=F_i\cap S_Y$. Thus it has nonnegative intersection with $\Gamma_i$.

The general hyperplane preserves the generic ramification and degree data. Using the projection formula and $D|_{F_i}=-L|_{F_i}$ numerically gives

$$
0\le(g^*\Delta-D)\Gamma_i
=\gamma_i\left(\sum_uA_{su}\lambda_u+
\sum_jB_{sj}\zeta_j+\delta_s\right).
$$

Therefore, in vector notation,

$$
(-A)\lambda\le\delta+B\zeta,
\qquad
\lambda\le(-A)^{-1}(\delta+B\zeta).
\tag{14}
$$

The second inequality uses the entrywise nonnegativity already proved. On the other hand, (12) bounds the plane Samuel charge by

$$
\mu_{\mathrm{pl}}
=\sum_s\delta_s\sum_{i\mapsto s}q_i\gamma_i
\le e\sum_s\delta_s\lambda_s.
\tag{15}
$$

Combining (3), (7), and (13)–(15), with $\mathbf1$ denoting the vector of ones of length $t$, yields

$$
d\le1060+
12\,\delta^{\mathsf T}(-A)^{-1}
(\delta+1012 B\mathbf1).
\tag{16}
$$

For $r=0$ the matrix term is zero and $d\le1060$. No equality of the ratios $q_i/\rho_i$ is required. In particular the argument does not need a descent identity for $D$ on the full threefold.

## Finite matrix lemma

We record explicitly the bounded-family fact needed to turn (16) into an absolute constant.

**Lemma.** Fix a projective space, a degree bound for integral projective surfaces in it, a bound on the number of marked reduced curves, and a bound on their total degree. Normalize each surface, and choose any collection of prime components above the marked curves. The degree vectors and Mumford intersection matrices of the chosen components take only finitely many values.

Here one can instead fix the surface Hilbert polynomial; the formulation with bounded degree follows from boundedness of reduced projective subvarieties of bounded degree. A convenient parameter space is a finite union of Chow incidence spaces, stratified so that the reduced supports give projective families. Equivalently, use the finitely many relevant Hilbert families. Nonreduced scheme structures with unbounded embedded points are not being parameterized.

We give the generic-spreading argument, since a simultaneous normalization over the entire parameter space is not assumed. On each irreducible parameter component, normalize the geometric generic surface and label the finitely many prime curves above the marked curves. These objects descend to a finite extension of the generic function field. Spread the finite normalization map and the labeled curves over a generically finite cover of a dense open subset of the parameter component.

After shrinking, the normalization source is flat with geometrically normal integral fibers, and the finite map is birational on each fiber: it is an isomorphism on a relative dense open set, whose complement remains of smaller fiber dimension. Thus each fiber is the actual normalization of the corresponding surface. Flatness and the required open geometric properties can all be imposed after shrinking. Only surjectivity of this cover over a dense open subset is needed; a family over the original base without a cover is unnecessary.

Resolve the geometric generic normalized surface together with the marked curve union. Spread this projective resolution and its finitely many exceptional and strict-transform curves. Shrink again so that the resolved surfaces are smooth, the divisor components and their intersections are flat with relative simple normal crossings, and the fiber morphisms remain birational and are isomorphisms off the recorded exceptional set. Properness allows removal of the parameter image of every extra bad locus which is absent on the generic fiber. The integral intersection matrix on the resolved surface, as well as the degrees against the pulled-back hyperplane, is then locally constant; subdivide into finitely many connected pieces.

Repeat on the closed complement, including every irreducible component. Noetherian induction gives finitely many strata and covers. This is also an instance of the finite equiresolution stratification of [Encinas–Nobile–Villamayor, *On Algorithmic Equiresolution and Stratification of Hilbert Schemes*, §4](https://arxiv.org/pdf/math/0010228). Only its characteristic-zero finite-family consequence is used; no simultaneous resolution of an unstratified family is asserted.

To recover intersection downstairs, let $E_1,\ldots,E_b$ be the exceptional curves of one of these surface resolutions, $M=(E_iE_j)$ their negative-definite matrix, and $\widetilde C$ the strict transform of a chosen curve. The numerical pullback is

$$
\widetilde C+\sum_i x_iE_i,
\qquad
Mx=-\bigl(\widetilde CE_i\bigr)_i.
$$

Consequently

$$
C C'=
\widetilde C\widetilde C'
-\bigl(\widetilde CE_i\bigr)_i^{\mathsf T}
M^{-1}\bigl(\widetilde C'E_i\bigr)_i.
\tag{17}
$$

Every term on the right is fixed on the stratum. This proves finiteness of rational intersection matrices. Choosing subcollections and permuting the finite set of labels adds only finitely many possibilities. The argument does not need rational singularities of every member of the family. Rationality along the chosen plane curves was needed earlier for the actual pullback and effectivity argument, not for this finiteness lemma.

## Application of the lemma

The surfaces $R=T\cap A\subset\mathbf P^4$ have degree $2a\le48$ and come from the finite list of complete-intersection Hilbert polynomials $(2,a)$, $2\le a\le24$. Mark on $R$ all lines arising from its at most $27648$ image planes in $T$, and all curves arising from the nonplane exceptional image surfaces. The latter have total degree at most $44$. Thus these marked pairs belong to one bounded algebraic family.

The normalization of $R$ is $\overline S$, and the curves $C_s,B_j$ are selected prime components over these marked curves. Distinct image surfaces have distinct general hyperplane curves; choosing $A$ generally avoids accidental coincidence. The finite matrix lemma therefore supplies only finitely many triples

$$
(A,B,\delta)
\tag{18}
$$

for all projections under consideration, up to reordering. The number of normalized branches and their covering degrees are included in this conclusion; they need not equal the number and degrees of the curves downstairs.

Let $K$ be the maximum of

$$
\delta^{\mathsf T}(-A)^{-1}(\delta+1012B\mathbf1)
$$

over the finite set (18) with $A$ negative definite and nonnegative off-diagonal entries; include zero for the empty plane set. The maximum is finite. Taking

$$
C=\left\lceil1060+12K\right\rceil
\tag{19}
$$

in (16) proves (1).

This proof bounds the possible inverse matrices through a bounded family, rather than assuming that bounded matrix entries alone keep an inverse bounded. Such an assumption would be false without controlling denominators or the possible determinants. Formula (17) provides precisely that missing finiteness.

## Remaining branch

Within the primitive Picard-rank-one, rank-six, $c\ge2d$ setup, a finite positive-Jacobian vertex now has uniformly bounded degree, even with a nonnormal image or a non-complete-intersection product ideal. The earlier normal and complete-intersection conditions can be removed from this branch of the remaining-case list.

The argument still requires positive Jacobian rank at every base point, finiteness of the vertex intersection, and the rank-six projection with its spinor estimates. It does not cover finite zero-Jacobian centers, positive-dimensional centers, or the other outstanding polarization and endpoint branches. It therefore does not prove the original universal Hodge-number bound. The new theorem and its auxiliary bounded-family argument remain subject to independent mathematical review.
