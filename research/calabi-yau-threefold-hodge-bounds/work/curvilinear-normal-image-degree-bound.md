# Degree bound from a normal curvilinear projection image

Date: 2026-10-16. Status: new deduction for the finite-curvilinear rank-six projection branch, pending independent review.

Batch-thirty update: [the nonnormal-image theorem](curvilinear-nonnormal-image-boundedness.md) removes normality of the projected image using a finite, unevaluated resolution-determinant constant. The explicit numerical bound here remains valid and sharper on the normal-image subclass. Noncurvilinear or positive-dimensional vertex intersections remain open.

## Statement

Let $X$ be a smooth strict Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is primitive and very ample. Put

$$
d=H^3,\qquad c=c_2(X)H.
$$

Suppose a rank-six quadric contains the complete embedding defined by $H$. Assume its vertex meets $X$ in a finite scheme whose nonempty local pieces have analytic ideals

$$
I_i=(x,y,z^{m_i}),\qquad m_i\ge1.
\tag{1}
$$

The empty vertex intersection is allowed. Blow up this ideal to resolve projection from the vertex:

$$
\pi:Y\longrightarrow X,\qquad f:Y\longrightarrow T\subset Q^4.
$$

Assume the projected image $T$ is normal. Then

$$
\boxed{c\ge2d\quad\Longrightarrow\quad d\le2{,}870{,}526{,}000.}
\tag{2}
$$

No global canonical-singularity hypothesis on $T$ is required. The argument proves the needed canonicality near the generic points of curves in the exceptional image planes. The existence of a quadric satisfying these hypotheses is an additional condition; it is not established here for every primitive polarized threefold.

## Projection datum

Use [Curvilinear vertex spinor identity](curvilinear-vertex-spinor-identity.md) for the following consequences of (1). The variety $Y$ is normal, Gorenstein, and canonical. Its only singularities are locally

$$
\{xv=z^{m_i}\}\times\mathbf A^1,
\tag{3}
$$

along lines in the reduced exceptional planes $P_i\simeq\mathbf P^2$. These planes are pairwise disjoint. The exceptional Cartier divisor is

$$
D=\sum_i m_iP_i,\qquad L=\pi^*H-D=f^*\mathcal O_{Q^4}(1),
\qquad N=\sum_i m_i.
$$

Each $f|_{P_i}$ is a linear isomorphism onto a maximal plane $\Pi_i\subset T$. The image $T$ is a nondegenerate integral threefold. Thus it is a Cartier divisor of class $a\mathcal O_{Q^4}(1)$ for an integer $a\ge2$. Write $e=\deg(f)$. The spinor identity gives, under $c\ge2d$,

$$
L^3=d-N=4k\le48,\qquad k\ge1,
\qquad 2ea=L^3,\qquad ea\le24.
\tag{4}
$$

In particular $a\le24$. Adjunction also shows that $T$ is Gorenstein, with $K_T=(a-4)\mathcal O_T(1)$.

The plane scheme of $T$ has finite support. Here is the primitive argument used in [Clean-vertex canonical section bound](clean-vertex-canonical-section-bound.md). Two distinct maximal planes of the same ruling in $Q^4$ span a hyperplane. If a positive-dimensional family of such planes lay in $T$, choose two whose inverse images have components not exceptional for $\pi$. Pulling back their spanning hyperplane gives a section of $H$ containing two distinct nonzero divisors on $X$. Each divisor has class at least $H$, contradicting primitivity. The exceptional planes account for only finitely many choices, so they do not affect the argument.

For each of the two rulings, the maximal planes of $Q^4$ are parametrized by $\mathbf P^3$. Writing a plane in one ruling as $u\wedge v$ for fixed $u\in\mathbf C^4$, substitute into an equation of degree $a$ for $T$. Its coefficients as a polynomial in $v$ are homogeneous forms of degree $a$ in $u$. Their common zero scheme parametrizes the planes contained in $T$. Its support is finite, so three general linear combinations of those coefficient forms have a zero-dimensional common zero scheme. Bézout therefore gives

$$
\#\{\text{maximal planes contained in }T\}\le2a^3.
\tag{5}
$$

This estimate counts distinct planes; several $P_i$ may have the same image.

## Finite morphism near a plane curve

Fix a maximal plane $\Pi\subset T$ that is an image of some $P_i$. The primitive divisor exclusion in [Divisor index at a curvilinear vertex](curvilinear-vertex-divisor-index.md) says that no prime divisor $G\subset Y$ nonexceptional for $\pi$ can map into $\Pi$.

Indeed, three independent hyperplanes in $\mathbf P^5$ containing $\Pi$ pull back to independent sections of $H$. If $D_X=\pi(G)$ were a nonzero divisor common to these sections, then $D_X\sim bH$ with $b\ge1$, whereas

$$
3\le h^0(X,H-D_X)=h^0(X,(1-b)H)\le1.
\tag{6}
$$

Let $C\subset\Pi$ be any integral curve. The fiber of $f$ over the generic point of $C$ is zero-dimensional. Otherwise, the closure of a positive-dimensional fiber component would be a divisor $G\subset Y$ mapping into $C$. It cannot be one of the $P_i$, since each $P_i$ maps isomorphically onto a plane; and (6) excludes every other possibility. Since $f$ is proper, there is consequently an open neighborhood of the generic point of $C$ over which $f$ is finite.

This assertion concerns all fibers above a suitable open neighborhood, not merely the particular branch through $P_i$.

## Canonicality on the finite locus

We use the following elementary discrepancy observation. If

$$
g:V\longrightarrow W
$$

is a finite surjective morphism of normal Gorenstein complex varieties and $V$ is canonical, then $W$ is canonical.

To prove it, write the codimension-one ramification formula as

$$
K_V=g^*K_W+R,
\tag{7}
$$

where $R$ is effective and Cartier: it is the difference of two Cartier divisors, with nonnegative codimension-one coefficients. Choose any exceptional divisorial valuation $E$ over $W$, and extend it to a valuation $F$ of the finite function-field extension. A normalization of the base change of a model extracting $E$ realizes $F$ as a divisor. Its center on $V$ has codimension at least two because the original map is finite. If $r_F$ is its ramification index, the characteristic-zero DVR ramification formula gives

$$
a(F,V)=r_Fa(E,W)+(r_F-1)-\operatorname{ord}_F(R).
\tag{8}
$$

Here $\operatorname{ord}_F(R)$ means the coefficient of the pulled-back Cartier divisor on that model. Since $V$ is canonical and $R$ is effective,

$$
r_F\bigl(a(E,W)+1\bigr)
=a(F,V)+1+\operatorname{ord}_F(R)\ge1.
$$

Thus $a(E,W)>-1$. It is an integer because $K_W$ is Cartier, hence $a(E,W)\ge0$ as required.

Apply this observation to the finite open neighborhoods from the preceding section. It follows that $T$ is canonical near the generic point of every curve in every exceptional image plane. Canonicality elsewhere on $T$ has not been assumed or deduced.

## Transverse singularity and degree

For $m_i>1$, let $\ell_i\subset P_i$ be the singular line in (3), and let $C_i=f(\ell_i)$, a line in $\Pi_i$. At a general point of $C_i$, the preceding section makes $T$ canonical. If it is singular there, its analytic germ is a Du Val surface singularity times a disc, after avoiding finitely many points of $C_i$. The generic analytic product follows from [Greb–Kebekus–Kovács–Peternell, Proposition 9.3 and Section 9.C.4](https://sites.math.washington.edu/~kovacs/current/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf#page=27); the Gorenstein canonical condition makes the surface factor Du Val. A general transverse affine hyperplane gives that same surface singularity by the implicit function theorem in the disc coordinate.

The degree $a$ bounds its Milnor number explicitly. Use a Plücker affine chart of $Q^4$ containing the chosen general point. With $p_{12}=1$, it has coordinates $p_{13},p_{14},p_{23},p_{24}$ and

$$
p_{34}=p_{13}p_{24}-p_{14}p_{23}.
$$

An ambient homogeneous equation of degree $a$ for $T$ therefore becomes a polynomial of degree at most $2a$ in four affine coordinates. Intersect with a general affine hyperplane in these coordinates transverse to $C_i$. The resulting surface is defined in $\mathbf A^3$ by a polynomial $G$ of degree at most $2a$, and its singularity is isolated at the chosen point. Consequently

$$
\mu=\dim_{\mathbf C}\frac{\mathbf C\{u,v,w\}}
{(G_u,G_v,G_w)}\le(2a-1)^3.
\tag{9}
$$

For clarity, the inequality is local Bézout. An isolated common zero of the three partial derivatives has multiplicity equal to the displayed local algebra dimension. A sufficiently small general perturbation splits this zero into that many nearby simple common zeros. Three polynomials of degrees at most $2a-1$ have at most $(2a-1)^3$ isolated common zeros counted with multiplicity. Possible components elsewhere do not increase this local contribution.

The local Cartier exponent of a Du Val surface, and of its product with a disc, is bounded by $\mu+1$. Explicitly, the exponent is

$$
\begin{array}{c|cccccc}
\text{type}&A_\mu&D_\mu\ (\mu\text{ even})&D_\mu\ (\mu\text{ odd})&E_6&E_7&E_8\\
\hline
\text{exponent}&\mu+1&2&4&3&2&1.
\end{array}
\tag{10}
$$

These are the abelianization exponents of the finite subgroups of $\operatorname{SL}_2(\mathbf C)$ in [Reid, Table 1 and Section 1.5](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf#page=5). They also follow from the discriminant groups of the corresponding root lattices. The quotient-cover argument in [Divisor index at a curvilinear vertex](curvilinear-vertex-divisor-index.md) shows that this is an exponent for local Weil divisor classes on the product germ itself: pull back to the factorial smooth cover and remove the unit cocycle, leaving a finite-group character. No assertion about injectivity of restriction on class groups is needed.

Set

$$
B_a=(2a-1)^3+1.
\tag{11}
$$

At a general point of each $C_i$, there is therefore an integer $q_i\le B_a$ such that $q_i\Pi_i$ is Cartier in a neighborhood of that point. If $T$ is smooth there, take $q_i=1$. These integers can vary with $i$; a common multiple is unnecessary.

## Multiplicity bound

Fix an image plane $\Pi$. For each $i$ with $\Pi_i=\Pi$, let $e_i$ be the ramification index of the valuation $P_i$ above the generic point of $\Pi$. Since $T$ is normal, that generic local ring is a DVR. The fundamental inequality for the degree-$e$ extension of function fields, and the isomorphisms $P_i\to\Pi$, give

$$
\sum_{\Pi_i=\Pi}e_i\le e.
\tag{12}
$$

For $m_i>1$, pull back $q_i\Pi$ in the neighborhood provided by (11). The primitive divisor exclusion removes every nonexceptional component of its pullback; distinct $P_j$ are disjoint. Thus $q_ie_iP_i$ is Cartier near a general point of $\ell_i$. In the local model (3), the divisor $P_i=(x,z)$ has exact Cartier index $m_i$, as proved in the linked index note. Hence

$$
m_i\mid q_ie_i,\qquad m_i\le B_ae_i.
\tag{13}
$$

The same inequality holds trivially for $m_i=1$. Combining (12) and (13),

$$
\sum_{\Pi_i=\Pi}m_i\le B_ae.
\tag{14}
$$

Finally (5), (4), and monotonicity in $a\ge2$ give

$$
\begin{aligned}
N&\le2ea^3B_a\\
&\le48a^2\bigl((2a-1)^3+1\bigr)\\
&\le48\cdot24^2\cdot(47^3+1)\\
&=2{,}870{,}525{,}952.
\end{aligned}
\tag{15}
$$

Adding $d-N\le48$ proves (2).

## Scope

The new step is a bound on the lengths $m_i$, rather than on the number of reduced exceptional components alone. It uses normality of $T$ twice: to obtain a Gorenstein target for the finite-cover discrepancy argument, and to apply the DVR ramification inequality above an image plane. The explicit constant is deliberately coarse.

The argument covers arbitrary positive curvilinear lengths in (1), with no reducedness assumption. It leaves open a nonnormal projected image, a finite vertex scheme outside the curvilinear local model, and a positive-dimensional vertex intersection. In particular, the existence of a positive-dimensional locus of containing rank-five or rank-six quadrics does not by itself supply the hypotheses of this theorem.
