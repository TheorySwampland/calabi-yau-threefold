# Boundedness with a nonnormal curvilinear projection image

Date: 2026-10-16. Status: new deduction, pending independent review.

## Statement

Let $X$ be a smooth strict Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is primitive and very ample. Put $d=H^3$ and $c=c_2(X)H$. Suppose a rank-six quadric contains the complete embedding defined by $H$, and its vertex meets $X$ in a finite scheme with analytic local ideals

$$
I_i=(x,y,z^{m_i}),\qquad m_i\ge1.
\tag{1}
$$

The empty intersection is allowed. If $c\ge2d$, then $d$ is bounded by an absolute constant, without assuming that the image of projection from the quadric vertex is normal.

More precisely, define the finite integer $M_{24}\ge1$ in the resolution lemma below. Then

$$
\boxed{d\le48+1{,}327{,}104\,M_{24}.}
\tag{2}
$$

This is an existence bound; the resolution constant $M_{24}$ is not numerically evaluated. It removes the normal-image hypothesis from [Degree bound from a normal curvilinear projection image](curvilinear-normal-image-degree-bound.md). It does not assert the existence of a quadric with the finite-curvilinear property (1) for every $X$.

## Existing projection calculation

Use [Curvilinear vertex spinor identity](curvilinear-vertex-spinor-identity.md). Blowing up the ideal in (1) resolves projection:

$$
\pi:Y\longrightarrow X,\qquad f:Y\longrightarrow T\subset Q^4.
$$

The normal Gorenstein variety $Y$ has only singularities locally isomorphic to $A_{m_i-1}\times\mathbf A^1$, so it is canonical and rational. Its pairwise disjoint reduced exceptional divisors $P_i\simeq\mathbf P^2$ map linearly isomorphically to maximal planes $\Pi_i\subset T$. Set

$$
N=\sum_i m_i,\qquad D=\sum_i m_iP_i,\qquad L=\pi^*H-D.
$$

The image $T$ is a nondegenerate integral divisor of class $a\mathcal O_{Q^4}(1)$, $a\ge2$. Write $e=\deg(f)$. Under $c\ge2d$, the established calculation gives

$$
0<d-N=L^3=2ea\le48,\qquad ea\le24,\qquad a\le24.
\tag{3}
$$

The maximal planes contained in $T$ have finite support, with

$$
\#\{\text{maximal planes in }T\}\le2a^3.
\tag{4}
$$

Neither assertion uses normality of $T$. For (4), primitivity rules out a positive-dimensional plane family, and the two parameter spaces $\mathbf P^3$ for the rulings give degree-$a$ coefficient equations and the bound $a^3$ in each ruling. See the linked normal-image note for that argument.

Let

$$
\nu:\overline T\longrightarrow T
$$

be the normalization. The map from the normal variety $Y$ factors as $f=\nu\circ g$.

## Rationality near an exceptional image curve

The primitive divisor exclusion still applies to a nonnormal $T$: no prime divisor $G\subset Y$ nonexceptional for $\pi$ can map into any fixed image plane $\Pi$. Three independent hyperplanes in $\mathbf P^5$ containing $\Pi$ would otherwise give three independent sections of $H$ with a common nonzero divisor $B\sim bH$, $b\ge1$, whereas

$$
h^0(X,H-B)=h^0(X,(1-b)H)\le1.
\tag{5}
$$

For every integral curve $C\subset\Pi$, this implies that $f$ is finite over a neighborhood of the generic point of $C$. A positive-dimensional generic fiber over $C$ would close up to a divisor mapping into $C$. It cannot be a $P_i$, which maps isomorphically to a plane, and (5) excludes every other divisor. Properness then gives finiteness on an open neighborhood. The induced $g$ is finite over the inverse image of this neighborhood under $\nu$.

Consequently $\overline T$ has rational singularities near the generic point of every curve over $C$. Indeed, the normalized trace splits

$$
\mathcal O_{\overline T}\longrightarrow g_*\mathcal O_Y
$$

on this finite locus, and $Y$ is rational. Apply [Kovács, *A characterization of rational singularities*, Theorem 1 and the following trace observation](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs__A_characterization_of_rtl_singularities.pdf#page=1). The normality needed for the trace is that of $\overline T$; no trace into the nonnormal structure sheaf of $T$ is being used.

Each map $g|_{P_i}$ identifies $P_i$ with a plane $\overline\Pi_i\subset\overline T$. To see this scheme-theoretically, $P_i\to\overline T\times_T\Pi_i$ is a section of a finite morphism over $\Pi_i$, because its composite with $\Pi_i$ is an isomorphism. It is therefore a closed immersion. In particular, $\overline\Pi_i\to\Pi_i$ is an isomorphism, including along the image of the singular line of $Y$.

For $m_i>1$, write $\ell_i\subset P_i$ for this singular line and $\overline C_i=g(\ell_i)\subset\overline\Pi_i$. The two-dimensional local ring

$$
A_i=\mathcal O_{\overline T,\eta_{\overline C_i}}
\tag{6}
$$

is thus a normal rational surface local ring. It need not be Gorenstein.

## Uniform resolution determinant

Fix a smooth quadric threefold $Q^3$. Consider all integral surfaces

$$
S\in|\mathcal O_{Q^3}(a)|,\qquad 2\le a\le24.
\tag{7}
$$

There is an integer $M_{24}\ge1$ such that, for every such surface and every rational singularity of its normalization, the absolute determinant of an exceptional intersection matrix on a good resolution is at most $M_{24}$.

Here is a construction of the constant. These surfaces lie in finitely many fixed Hilbert-polynomial families in the smooth projective ambient $Q^3$. [Encinas–Nobile–Villamayor, *On Algorithmic Equiresolution and Stratification of Hilbert Schemes*, Theorems 4.2 and 4.8, with Proposition 2.7](https://arxiv.org/pdf/math/0010228#page=18), provide finite strata on which embedded resolution commutes with the fibers. Refine the strata to smooth connected pieces. The resolved surfaces form smooth proper families, and their boundary curves have relative normal crossings. After finite étale covers splitting the geometric components, the intersection numbers of these boundary curves are constant on each connected piece.

There are therefore finitely many boundary intersection matrices. Every curve contracted to a point by the map from a resolved surface to its normalization is a boundary component. Its exceptional intersection matrix is a negative-definite principal submatrix of one of these matrices. Define $M_{24}$ to be the maximum of $1$ and the absolute determinants of all negative-definite principal submatrices in this finite collection. This proves finiteness and supplies a precise, although unevaluated, constant.

The determinant does not depend on the chosen good resolution of an individual normal surface singularity. Blowing up a point adds a $(-1)$-curve and preserves its absolute value by the Schur-complement formula; any two surface resolutions have a common refinement. The constant consequently bounds the determinant on any good resolution, not merely the particular embedded resolution used to define it.

## Application at a generic curve

The matrices for (6) occur in the preceding surface family. Choose a good resolution

$$
r:W\longrightarrow\overline T.
$$

Over a dense open part of $\overline C_i$, the exceptional curves of the generic surface resolution spread out to smooth families, after an étale cover splitting their components. Their intersections and degrees are constant there. A general hyperplane $A\subset\mathbf P^5$ meets $\overline C_i$ in this open set after pullback by $\nu$ and is transverse to these families.

For such a hyperplane,

$$
S=T\cap A\subset Q^4\cap A\simeq Q^3,
\qquad \overline S=\nu^{-1}(S)
\tag{8}
$$

are integral, and $\overline S$ is normal by Bertini. The finite birational map $\overline S\to S$ is its normalization. The restricted map $W_A\to\overline S$ is a resolution. Its exceptional matrix above a general intersection point with $\overline C_i$ is the geometric exceptional matrix of the local surface (6).

The surface $\overline S$ is rational at these points. One can see this directly from rationality of $\overline T$ on the open set already obtained: restrict the exact sequence for a general pulled-back hyperplane to a resolution and use $R^jr_*\mathcal O_W=0$ for $j>0$, with the projection formula. The resulting surface resolution also has vanishing higher direct images.

Since (8) has class $a$ on a smooth quadric threefold and $a\le24$, its determinant is at most $M_{24}$.

For a rational surface singularity, the divisor class group embeds into the finite discriminant group of its exceptional intersection lattice; over a strictly henselian local ring it is that group. This is [Lipman, *Rational singularities, with applications to algebraic surfaces and unique factorization*, Section 14 and Proposition 17.1](https://www.numdam.org/item/PMIHES_1969__36__195_0.pdf#page=32). Thus an integer

$$
1\le q_i\le M_{24}
\tag{9}
$$

makes $q_i\overline\Pi_i$ Cartier at the generic point of $\overline C_i$. Explicitly, take the absolute determinant of the geometric exceptional matrix; in the smooth case take $q_i=1$. Its Cartier property can be checked after strict henselization, and invertibility descends by faithful flatness. It therefore holds already in $A_i$, and then on an open neighborhood of its generic point. This avoids needing an injective restriction map from a threefold class group to the class group of a transverse surface.

## Length at one normalization branch

Fix a prime divisor $\overline\Pi\subset\overline T$ obtained as some $\overline\Pi_i$. Let $e_i$ be the ramification index of the valuation $P_i$ over its generic point, for $i$ with $\overline\Pi_i=\overline\Pi$. Since $\overline T$ is normal and these planes map isomorphically to $\overline\Pi$, the degree-$e$ extension of function fields gives

$$
\sum_{\overline\Pi_i=\overline\Pi}e_i\le e.
\tag{10}
$$

For $m_i>1$, pull back $q_i\overline\Pi$ near the generic point of $\overline C_i$. Every divisorial component of its pullback is one of the $P_j$: any other component would be a nonexceptional divisor whose image in $T$ lies in $\Pi$, contradicting (5). The $P_j$ are disjoint, so $q_ie_iP_i$ is Cartier near the generic point of $\ell_i$.

In the local chart

$$
xv=z^{m_i},\qquad P_i=(x,z),
$$

the divisor $P_i$ has exact Cartier index $m_i$. The quotient calculation in [Divisor index at a curvilinear vertex](curvilinear-vertex-divisor-index.md) therefore gives

$$
m_i\mid q_ie_i,\qquad m_i\le M_{24}e_i.
\tag{11}
$$

For $m_i=1$, the inequality is automatic. Equations (10) and (11) imply

$$
\sum_{\overline\Pi_i=\overline\Pi}m_i\le M_{24}e.
\tag{12}
$$

## Number of normalization branches

For a fixed image plane $\Pi\subset T$, the number of prime divisors of $\overline T$ lying over $\Pi$ is at most $2a$.

Indeed, $R=\mathcal O_{T,\eta_\Pi}$ is a one-dimensional Cohen–Macaulay local domain, and its finite normalization is semilocal with DVR localizations. For a general parameter $t$ in its maximal ideal,

$$
\operatorname{mult}(R)=\operatorname{length}_R(R/tR)
=\operatorname{length}_R(\overline R/t\overline R)
=\sum_j v_j(t)[\kappa_j:\kappa(\Pi)].
\tag{13}
$$

The middle equality follows by applying multiplication by $t$ to the finite-length module $\overline R/R$: its kernel and cokernel have equal lengths. Every summand on the right is at least one. Finally $\operatorname{mult}(R)\le\deg(T)=2a$, by a general transverse linear section. This proves the branch bound, including planes contained in the conductor locus. Branches occurring as $\overline\Pi_i$ have residue degree one because $P_i\to\Pi$ is an isomorphism.

Combining (4), (12), and (13),

$$
\begin{aligned}
N&\le(2a^3)(2a)M_{24}e\\
&=4ea^4M_{24}\\
&\le96a^3M_{24}\\
&\le96\cdot24^3M_{24}\\
&=1{,}327{,}104\,M_{24}.
\end{aligned}
\tag{14}
$$

Together with $d-N\le48$, this proves (2).

## Scope

The conductor contributes the possible multiplicity of normalization branches over an image plane. Its presence does not require a global Cartier-index statement on the nonnormal target. Finite trace descent gives rational surface singularities on the normalization at the relevant generic curves, and the bounded projected degree supplies a finite collection of resolution lattices.

The resulting degree bound is absolute but not numerically evaluated. It applies to the entire finite-curvilinear rank-six branch under $c\ge2d$. The remaining geometric obstruction is the existence of a containing quadric whose vertex has this local form: finite noncurvilinear vertex schemes and positive-dimensional vertex intersections are outside the argument.
