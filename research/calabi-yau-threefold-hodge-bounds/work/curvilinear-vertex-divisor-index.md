# Divisor index at a curvilinear vertex

Date: 2026-10-16. Status: new deduction for the finite-curvilinear rank-six projection branch, pending independent review.

## Setup

Use the notation and local model of [Curvilinear vertex spinor identity](curvilinear-vertex-spinor-identity.md). Thus $X$ is a smooth strict Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is primitive and very ample. The rank-six projection has finite curvilinear base scheme

$$
Z=\coprod_i Z_i,\qquad I_{Z_i}=(x,y,z^{m_i}),
$$

and its blowup $\pi:Y\to X$ resolves the projection to a generically finite morphism $f:Y\to T\subset Q^4$. The reduced exceptional divisors $P_i\simeq\mathbf P^2$ are pairwise disjoint, and $f|_{P_i}$ is a linear isomorphism onto a maximal plane $\Pi_i\subset T$. Write $e=\deg(f)$.

Assume in this note that $T$ is normal. For a fixed image plane $\Pi$, write $e_i$ for the ramification index of the divisorial valuation $P_i$ over the generic point of $\Pi$, for those $i$ with $\Pi_i=\Pi$.

## Primitive divisor exclusion

There is no prime divisor $G\subset Y$ that is nonexceptional for $\pi$ and whose image under $f$ is contained in $\Pi$.

Indeed, the space of hyperplanes in $\mathbf P^5$ containing $\Pi$ has dimension three. Their pullbacks are three independent sections of $H$ on $X$, since the six coordinates defining the rank-six projection are independent. If $G$ existed, every such section would vanish along the nonzero prime divisor $D=\pi(G)$. Since $D\sim bH$ for an integer $b\ge1$, this would require

$$
3\le h^0(X,H-D)=h^0(X,(1-b)H)\le1,
$$

a contradiction. This excludes divisors mapping to proper subvarieties of $\Pi$ as well as divisors dominating $\Pi$.

## Local index lemma

Suppose there is an integer $q>0$ and a finite set $B\subset T$ such that $q\Pi$ is Cartier on $U=T\setminus B$. Then

$$
\boxed{m_i\mid q e_i\quad\text{for every }i\text{ with }\Pi_i=\Pi.}
\tag{1}
$$

In particular, $m_i\le q e_i$.

To prove this, pull back the effective Cartier divisor $q\Pi|_U$. The preceding exclusion shows that its Weil divisor is

$$
f^*(q\Pi|_U)=q\sum_{\Pi_i=\Pi}e_iP_i
\quad\text{on }f^{-1}(U).
\tag{2}
$$

The $P_i$ are disjoint. Hence $q e_iP_i$ is Cartier near every point of $P_i\cap f^{-1}(U)$.

For $m_i>1$, the singular locus of $Y$ along $P_i$ is a projective line. In an $x$-chart the local equation is

$$
z^{m_i}=xv,
\qquad P_i=(x,z),
\tag{3}
$$

with one additional smooth coordinate. Since $f|_{P_i}$ is an isomorphism, the image of this singular line is a line in $\Pi$; it cannot be contained in the finite set $B$. Thus (2) makes $q e_iP_i$ Cartier at a general point of this line.

The divisor $(x,z)$ in (3) has exact Cartier index $m_i$. One direct proof uses the quotient cover

$$
x=s^{m_i},\qquad z=st,\qquad v=t^{m_i},
\qquad (s,t)\longmapsto(\zeta s,\zeta^{-1}t),
\tag{4}
$$

where $\zeta^{m_i}=1$ and the extra coordinate is fixed. The pullback of $P_i$ is $(s=0)$ with coefficient one. If $\ell P_i$ is principal, its pulled-back equation is $s^\ell$ times a unit. Invariance and evaluation of that unit at the fixed origin imply $\zeta^\ell=1$ for all $\zeta$, so $m_i\mid\ell$. Conversely, $x$ has divisor $m_iP_i$. This proves (1); the case $m_i=1$ is immediate.

The proof only uses that $f$ is a morphism and is generically finite. It does not require $f$ to be finite, or a restriction theory for rational Weil divisors on the whole exceptional plane.

## Canonical intersection of two quadrics

Now suppose $T$ is a normal complete intersection of two quadrics in $\mathbf P^5$ with canonical singularities. Then every Weil divisor on $T$ becomes Cartier after multiplication by $60$, away from a finite set. In particular, the preceding lemma applies to every image plane with $q=60$.

The needed local statement is stronger than a statement about restricting class groups to a surface. By [Greb–Kebekus–Kovács–Peternell, Proposition 9.3 and the proof in Section 9.C.4](https://sites.math.washington.edu/~kovacs/current/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf#page=27), after removing finitely many points, each singular point of a canonical Gorenstein threefold has an analytic neighbourhood

$$
(S,0)\times(\Delta,0),
\tag{5}
$$

where $S$ is a Du Val surface singularity. Their proof gives the product after shrinking to a dense open subset of each singular curve. The surface factor is canonical because the threefold is canonical and Gorenstein.

A general hyperplane section $A\subset T$ avoids the removed points, is transverse to the remaining singular curves, and is smooth elsewhere by Bertini. In (5), a transverse hyperplane is analytically isomorphic to the surface factor, by the implicit function theorem in the disc coordinate. Consequently $A$ is a degree-four del Pezzo surface with Du Val singularities. Its minimal resolution $\widetilde A$ has $K_{\widetilde A}^2=4$ and Picard rank $6$. The exceptional root lattice is orthogonal to $K_{\widetilde A}$, so its rank is at most $5$. Every generic transverse singularity of $T$ is therefore one of

$$
A_1,A_2,A_3,A_4,A_5,D_4,D_5.
\tag{6}
$$

For completeness, the local Cartier-exponent calculation can be made without assuming that a restriction map on class groups is injective. Write (5) as $(\mathbf C^2/G)\times\Delta$, with $G\subset\operatorname{SL}_2(\mathbf C)$ acting trivially on the disc. The cyclic and binary-dihedral groups are given in [Reid, Table 1 and Section 1.5](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf#page=5). Their abelianization exponents in the cases (6) are respectively

$$
2,3,4,5,6,2,4,
\tag{7}
$$

all dividing $60$. For $D_n$, this also follows directly from the binary-dihedral presentation: in the abelianization, $a^2=1$ and $b^2=a^{n-2}$, giving exponent $2$ for $D_4$ and $4$ for $D_5$.

Pull back an arbitrary local Weil divisor to the factorial smooth covering germ. Its equation $h$ transforms by units $u_g$. The constants $u_g(0)$ form a character of $G$. The remaining unit cocycle takes values in $1+\mathfrak m$; applying the convergent logarithm and averaging over the finite group shows that it is a coboundary. After multiplying $h$ by a unit, it therefore transforms by that character. Its sixtieth power is invariant and descends to an equation for sixty times the original divisor. This proves analytic Cartierness. The corresponding algebraic rank-one reflexive sheaf is locally free as well, by faithful flatness of the analytic local ring over the algebraic local ring.

Thus, for a canonical target of this type,

$$
\boxed{m_i\mid60e_i,\qquad m_i\le60e_i.}
\tag{8}
$$

The finite exceptional set in (5) may contain non-$\mathbf Q$-factorial points. No Cartier assertion at those points is used.

## Scope

Formula (1) isolates the precise local input needed for a multiplicity bound. Formula (8) supplies that input for a normal canonical target of degree four. Canonicality of the projection image is an additional hypothesis here; it has not been deduced from the existence of the smooth Calabi–Yau source. The argument does not control a nonnormal target, or a normal noncanonical target whose divisor class has no bounded Cartier exponent along a singular curve.
