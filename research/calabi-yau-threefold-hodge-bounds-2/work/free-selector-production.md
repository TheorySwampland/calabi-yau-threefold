# Divisorial normalization of a free selector

Date: 2026-10-28. Status: new structural theorem in the surviving free minimum-selector sector, pending separate mathematical review. The total generic divisorial normalization-defect length is at most nine, and every corresponding generic scheme fibre has length at most ten. The proof permits the Chern deficit to grow with the volume. It does not produce a smaller movable class, a bounded-degree rationally connected map, or a Hodge bound for the remaining normal endpoint.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in a smooth flop class with no nontrivial fibration. Let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Assume $|H|$ is free and put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},\qquad n=r-3.
\tag{1}
$$

Work in the low-Chern range

$$
0\le c\le2V,\qquad n\ge241.
\tag{2}
$$

In particular, $V\ge1464$ implies the dimension condition whenever $c\ge0$. The complementary bounded-volume range already has the inherited Hodge bound. Freeness makes the canonical section free as well, so this includes the free/no-Francia sector where the weighted residue is $\lambda=\delta=(2V-c)/4$.

Write the actual full-ring contraction and complete first map as

$$
f:X\longrightarrow Y=\operatorname{Proj}R,
\qquad H=f^*A,
\qquad R=\bigoplus_{m\ge0}H^0(X,mH),
\tag{3}
$$

$$
\nu:Y\longrightarrow T\subset\mathbf P^{r-1},
\qquad T=\operatorname{Proj}\mathbf C[R_1].
\tag{4}
$$

Here $A$ is ample Cartier and free. The accepted minimum-selector birationality theorem makes (4) birational; ampleness makes it finite. Since $Y$ is normal, $\nu$ is the normalization of the integral first image $T$, and $\deg T=V$.

Let

$$
\mathcal Q=\nu_*\mathcal O_Y/\mathcal O_T.
$$

List the prime surface components $D_i$ of its support, let $\eta_i$ be their generic points, and put

$$
\ell_i=
\operatorname{length}_{\mathcal O_{T,\eta_i}}
\mathcal Q_{\eta_i}>0.
\tag{5}
$$

**Theorem.** Under (1)–(2),

$$
\boxed{\sum_i\ell_i\le9.}
\tag{6}
$$

If $m_i$ is the length over $\kappa(\eta_i)$ of the generic scheme fibre $Y\times_T\operatorname{Spec}\kappa(\eta_i)$, then

$$
\boxed{
m_i\le\ell_i+1\le10,
\qquad \sum_i(m_i-1)\le9.
}
\tag{7}
$$

The fibre length includes residue-field degrees and nilpotents. In particular, there are at most nine prime divisorial components of the nonnormal locus.

Two more precise consequences concern the current source range:

$$
\boxed{7c>10V+180
\quad\Longrightarrow\quad T\text{ is normal in codimension one},}
\tag{8}
$$

and

$$
\boxed{\sum_i\ell_i=9\quad\Longrightarrow\quad c\le28.}
\tag{9}
$$

The result bounds generic divisorial defects. It leaves the degrees and geometry of their support, normalization defects along curves or points, and the case where $T$ is already normal outside its scope of control. It does not assume that $T$ is Cohen–Macaulay, Gorenstein, or canonical.

## The target degree floor from the complete system

The actual minimum gives the inherited section-atomicity statement

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective divisor }E;
\tag{10}
$$

see [the divisor-section exclusion](../../calabi-yau-threefold-hodge-bounds/work/free-minimum-reduced-vertex-bound.md#divisor-section-exclusion).

Let $D\subset T$ be any prime surface. Choose a prime of $Y$ dominating $D$ and its strict transform $E\subset X$. Every ambient linear form vanishing on $D$ pulls back to a section of $H-E$. The complete system in (4) makes these pullbacks linearly independent. Thus (10) permits at most one such linear form, and

$$
\dim\langle D\rangle\ge r-2.
$$

The minimum-degree inequality for an integral surface in its own linear span gives

$$
\boxed{\deg D\ge r-3=n.}
\tag{11}
$$

This is a degree bound on the target surface itself. It does not follow by dividing the source inequality $H^2E\ge n$: the map $E\dashrightarrow D$ may have residue degree greater than one. The complete-system span argument retains that distinction.

## A general double section

Take two sufficiently general ambient hyperplanes. Their inverse image on $X$ is a smooth connected curve $C$. The slice avoids the images of the exceptional locus of $f$ relevant in codimension two and the singular locus of the normal cDV model $Y$; these images have dimension at most one. Put

$$
A_C=H|_C.
$$

Adjunction and the actual restriction sequences give

$$
\boxed{
K_C=2A_C,\qquad \deg A_C=V,\qquad
g(C)=V+1,\qquad h^0(C,A_C)=r-2=n+1.
}
\tag{12}
$$

These are the inherited free complete-section identities; see [the free-curve construction](../../calabi-yau-threefold-hodge-bounds/work/free-endpoint-projective-normality.md#the-free-curve-at-the-endpoint). They use strict Calabi–Yau vanishing, freeness and minimum-selector birationality, rather than the endpoint Chern equality used later in that note.

Let $\Delta\subset\mathbf P^n$ be the integral image of $C$. The map $C\to\Delta$ is finite birational, hence its normalization. The series on $C$ is complete. Since $H^0(\Delta,\mathcal O_\Delta(1))$ injects into its $(n+1)$-dimensional normalization section space and already contains the $n+1$ ambient linear sections, $\Delta$ is linearly normal.

Its degree $d=V$ satisfies

$$
\boxed{3n+3\le d\le6n+18.}
\tag{13}
$$

Indeed, with $\delta=V-3r\ge0$, one has $d=3n+9+\delta$. The upper bound follows from $c\ge0$, which gives $r\ge V/6$.

## Uniform position through degree seven

Let $\Gamma$ be a general hyperplane point section of $\Delta$ and write $h_\Gamma(m)$ for its coordinate Hilbert function. The points are in uniform position, and

$$
h_\Gamma(0)=1,\qquad h_\Gamma(1)=n.
$$

The inherited [quadratic point-section argument](../../calabi-yau-threefold-hodge-bounds/work/free-endpoint-projective-normality.md#the-quadratic-lower-bound) gives

$$
\boxed{h_\Gamma(2)\ge2n+3.}
\tag{14}
$$

Here is the precise scope being transported. The four smaller possibilities $2n-1,2n,2n+1,2n+2$ give a curve component of the quadric hull of degree at most $n-1,n,n+1,n+2$. In the safe range $n\ge241$, their point-count hypotheses hold as soon as $d\ge3n+3$. Complete restrictions lift the component to the canonical surface and then to the low-degree threefold hull. The inherited [quadric lift](../../calabi-yau-threefold-hodge-bounds/work/primary-canonical-image-scroll-exclusion.md#quadric-lift) and [sectional-genus-three argument](../../calabi-yau-threefold-hodge-bounds/work/primary-canonical-image-scroll-exclusion.md#sectional-genus-three-addendum) produce the forbidden genus-three pencil on the actual canonical section. Thus (14) uses the lower bound in (13), not an upper bound near $3n$.

The old high-Chern proof subsequently set $h_\Gamma(4)=d$. That step does not transfer to the present range. Instead, uniform-position subadditivity

$$
h_\Gamma(i+j)\ge
\min\{d,h_\Gamma(i)+h_\Gamma(j)-1\}
\tag{15}
$$

gives the lower values

$$
\begin{array}{c|rrrrrr}
m&1&2&3&4&5&6\\ \hline
b_m&n&2n+3&3n+2&4n+5&5n+4&6n+7.
\end{array}
\tag{16}
$$

In other words, $h_\Gamma(m)\ge\min\{d,b_m\}$. One more application gives

$$
h_\Gamma(7)\ge\min\{d,7n+6\}=d,
\tag{17}
$$

because $d\le6n+18$ and $n\ge241$. Every later value is also $d$.

## The normalization-genus budget

Set

$$
\eta=p_a(\Delta)-g(C)\ge0.
$$

The hyperplane genus inequality, with the nonnegative saturated-restriction defects retained, is the one used in [the free-curve budget](../../calabi-yau-threefold-hodge-bounds/work/free-endpoint-projective-normality.md#every-free-high-chern-row). It yields

$$
\boxed{
\eta\le F_n(d):=
\sum_{m=1}^{6}\max\{0,d-b_m\}-d-1.
}
\tag{18}
$$

The subtraction is $g(C)=d+1$ from (12). No arithmetic Cohen–Macaulay hypothesis is imposed on $\Delta$.

The function $F_n(d)$ is nondecreasing for $d\ge n$: the first positive-part term already cancels the possible negative slope from $-d$, and every other active term increases that slope. Equation (13) therefore gives

$$
\begin{aligned}
\eta
&\le F_n(6n+18)\\
&=5(6n+18)-(21n+21)-1\\
&=9n+68.
\end{aligned}
\tag{19}
$$

The exact positive-part function (18), rather than only its maximum, will give (8) and (9).

## The divisorial cycle survives the slice

The general double slice computes exactly

$$
\boxed{\eta=\sum_i\ell_i\deg D_i.}
\tag{20}
$$

To keep the scheme structure, use the sequence

$$
0\longrightarrow\mathcal O_T
\longrightarrow\nu_*\mathcal O_Y
\longrightarrow\mathcal Q\longrightarrow0.
\tag{21}
$$

Remove a closed subset of dimension at most one containing the lower-dimensional support of $\mathcal Q$, its nongeneric bad loci along the $D_i$, and the non-Cohen–Macaulay loci needed for restriction. At the generic point of a surface $D_i$, the target is a one-dimensional local domain, the finite normalization is Cohen–Macaulay there, and the quotient has finite length. Thus none of these excluded bad loci contains a whole $D_i$.

A sufficiently general pair of hyperplanes avoids the excluded subset and is a regular sequence for the sheaves in (21) along the relevant slice. Restricting (21) then gives the finite normalization sequence of $C\to\Delta$. Its quotient length is $p_a(\Delta)-g(C)=\eta$. The same length is the degree of the codimension-one cycle $\sum_i\ell_i[D_i]$ after intersection with the two hyperplanes, proving (20). Components of $\mathcal Q$ supported on curves or points make no contribution to this general double slice.

Combining (11), (19), and (20) gives

$$
n\sum_i\ell_i\le\eta\le9n+68.
$$

Since $n\ge241$, integrality yields $\sum_i\ell_i\le9$, proving (6).

## Generic scheme fibre

Fix a generic point $\eta_i$ and abbreviate

$$
A_i=\mathcal O_{T,\eta_i},\qquad
B_i=(\nu_*\mathcal O_Y)_{\eta_i},\qquad
Q_i=B_i/A_i.
$$

The ring $B_i$ is the finite semilocal normalization over the one-dimensional local domain $A_i$, and $\operatorname{length}_{A_i}Q_i=\ell_i$. Let $\mathfrak m_i$ and $k_i$ be the maximal ideal and residue field of $A_i$. Tensoring the defining sequence with $k_i$ gives

$$
k_i\longrightarrow B_i/\mathfrak m_iB_i
\longrightarrow Q_i/\mathfrak m_iQ_i\longrightarrow0.
\tag{22}
$$

The unit map on the left is injective: it is a map from a field into a nonzero finite algebra, with nonzeroness supplied by lying over. Consequently

$$
\begin{aligned}
m_i
&=\dim_{k_i}(B_i/\mathfrak m_iB_i)\\
&=1+\dim_{k_i}(Q_i/\mathfrak m_iQ_i)\\
&\le1+\ell_i.
\end{aligned}
\tag{23}
$$

This proves (7), including the total bound after summing. A count of geometric branches alone would omit both residue degrees and possible nilpotents; (23) is a statement about the full generic scheme fibre.

## Two low-Chern refinements

Suppose first that $2\delta+12<n$. Then $d=3n+9+\delta<4n+5$, so only the first three positive parts in (18) can contribute. Their sum gives

$$
\eta\le2d-6n-6=2\delta+12<n.
$$

Equation (11) then excludes every $D_i$. The inequality $2\delta+12<n$ is equivalent to

$$
7c>10V+180,
$$

which proves (8). This covers an interval of growing deficit; it is not restricted to the already bounded high-Chern range.

For the opposite extreme, (18) gives

$$
F_n(6n+3)=9n-3.
$$

If $\sum_i\ell_i=9$, equations (11) and (20) give $\eta\ge9n$. Monotonicity of $F_n$ therefore forces $V\ge6n+4$. Since $r=n+3$,

$$
c=12r-2V\le12(n+3)-2(6n+4)=28,
$$

proving (9). No classification of the remaining bounded-Chern source sector is inferred.

## Remaining normal endpoint

The old [bounded-normalization-module theorem](../../calabi-yau-threefold-hodge-bounds/work/free-selector-bounded-normalization-module.md) used a bounded high-Chern defect parameter. The present theorem instead permits the current growing low-Chern deficit and extracts an absolute count from two quantities that both scale with the complete-section dimension: the curve-genus defect budget and the target surface-degree floor. The bound nine is therefore a new restriction in this source sector.

It does not bound $\deg D_i$ independently of $n$. Its weighted support-degree estimate is only $\sum_i\ell_i\deg D_i\le9n+68$, and $n$ can grow with the unknown minimum volume. It also gives no bound on the support, multiplicity, or presentation of normalization defects along curves or points. Normality in codimension one does not supply Serre's $S_2$ condition or projective normality.

Most importantly, the full first image may already be normal and standard graded. Then $\mathcal Q=0$ and every conclusion above is vacuous for volume selection. The free linear-parameter reduction of the actual full ring still has socle-four Hilbert vector

$$
(1,r-4,V-2r+6,r-4,1).
$$

Neither the bounded generator weights nor the absence of a normalization defect bounds $r$ or $V$. No new negative tangent, actual smaller integral movable class, or volume-independent map degree is produced here. The structural theorem confines one part of the first-image obstruction while leaving that normal endpoint and the unrestricted Hodge problem unresolved.
