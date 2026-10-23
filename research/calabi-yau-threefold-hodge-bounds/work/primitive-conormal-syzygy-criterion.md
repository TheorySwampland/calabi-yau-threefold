# Primitive conormal syzygy criterion

Date: 2026-10-14. Status: a proved conditional criterion, with an application using a published conormal-resolution computation. The criterion and the application remain subject to independent review. No general vanishing theorem follows from primitivity or Picard rank one alone.

## Result

Let $X\subset\mathbf P^N$ be a smooth projectively normal complex threefold, with $H=\mathcal O_X(1)$, satisfying

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Put $S=\mathbf C[z_0,\ldots,z_N]$, let $I\subset S$ be the saturated homogeneous ideal of $X$, and set $M=I/I^2$. Write a graded free resolution of this actual conormal module as

\[
\cdots\longrightarrow F_j\longrightarrow\cdots\longrightarrow F_0\longrightarrow M\longrightarrow0,
\qquad F_j=\bigoplus_b S(-b)^{\beta_{j,b}}.
\]

The following finite syzygy condition suffices:

\[
\boxed{\beta_{N-2,b}=0\quad\text{for every }b\ge N+3.}
\tag{1}
\]

Under (1),

\[
\boxed{H^1(X,\Omega_X^1(kH))=0\quad\text{for every }k\ge2.}
\tag{2}
\]

Two stronger, readily stated sufficient conditions are

\[
\operatorname{pd}_S(I/I^2)\le N-3,
\tag{3}
\]

or $\operatorname{reg}_S(I/I^2)\le4$. Condition (3) says that the dimension-four conormal module is Cohen–Macaulay; it actually gives (2) for every $k\ge1$.

Consequently, if $H$ is primitive and $H^1(X,T_X(-H))\ne0$, condition (1) supplies the entire cotangent-vanishing hypothesis of the accepted [negative-weight integration criterion](negative-weight-extension-integration.md). It is a condition on a finite graded resolution, with no quantification over infinitely many twists. The resolution must be that of $I/I^2$, not merely that of $S/I$.

## Proof

Kodaira vanishing, Serre duality, and the strict Calabi–Yau hypotheses give

\[
H^1(X,\mathcal O_X(tH))=H^2(X,\mathcal O_X(tH))=0
\qquad(t\in\mathbf Z).
\tag{4}
\]

For $k\ge1$, the restricted Euler sequence is

\[
0\longrightarrow\Omega^1_{\mathbf P^N}|_X(kH)
\longrightarrow\mathcal O_X((k-1)H)^{\oplus(N+1)}
\longrightarrow\mathcal O_X(kH)\longrightarrow0.
\]

Projective normality makes the multiplication map on global sections surjective. Together with (4), this gives

\[
H^1(\Omega^1_{\mathbf P^N}|_X(kH))
=H^2(\Omega^1_{\mathbf P^N}|_X(kH))=0.
\]

The conormal sequence therefore yields canonical isomorphisms

\[
H^1(X,\Omega_X^1(kH))
\simeq H^2(X,\widetilde M(k))
\qquad(k\ge1).
\tag{5}
\]

Graded local duality identifies the dual of the last group with

\[
\operatorname{Ext}^{N-2}_S(M,S(-N-1))_{-k}.
\tag{6}
\]

The relevant term of the dual free complex is

\[
\operatorname{Hom}_S(F_{N-2},S(-N-1))_{-k}
=\bigoplus_b S_{b-N-1-k}^{\beta_{N-2,b}}.
\]

When (1) holds and $k\ge2$, every displayed graded piece is zero. Its cohomology, hence (6), vanishes. Condition (3) removes this term altogether. The regularity alternative follows from $b-(N-2)\le4$.

The untwisted conormal/local-duality calculation appears in [Schenck–Stillman–Yuan, §4, equations (4.1)–(4.3)](https://arxiv.org/pdf/2011.10871#page=13). The positive-twist argument above isolates the one resolution column needed here. It controls the obstruction groups $H^2(T_X(-kH))$ by Serre duality; it is not a claim merely about vanishing of negative-weight first-order deformation spaces.

## Exact finite test

The independent [jet-bundle cutoff](jet-bundle-obstruction-cutoff.md) proves $H^1(X,\Omega_X^1(kH))=0$ for every $k\ge5$ whenever $H$ is very ample. Combining that theorem with (5)–(6), the full integration vanishing hypothesis is equivalent to three finite-dimensional linear-algebra checks.

For $k\in\{2,3,4\}$, form the internal degree $-k$ part of the dual free complex:

\[
D_j(k)=\operatorname{Hom}_S(F_j,S(-N-1))_{-k}
=\bigoplus_b S_{b-N-1-k}^{\beta_{j,b}}.
\]

The necessary and sufficient test is

\[
\ker\bigl(D_{N-2}(k)\longrightarrow D_{N-1}(k)\bigr)
=\operatorname{im}\bigl(D_{N-3}(k)\longrightarrow D_{N-2}(k)\bigr)
\quad(k=2,3,4).
\]

Thus only the three adjacent terms of the dual conormal resolution in these three internal degrees are needed. Condition (1) makes the middle term zero and is an immediate sufficient test; when it fails, the actual differential matrices can still give the required exactness. Projective normality remains part of this reduction through (5).

## Primitive example

The criterion applies beyond complete intersections, including a simply connected example with $\operatorname{Pic}(X)=\mathbf ZH$. Let $V\subset\mathbf P^{20}$ be the universal Huneke–Ulrich variety

\[
Yx=0,\qquad\operatorname{Pf}(Y)=0,
\]

where $x$ has six coordinates and $Y$ is a skew-symmetric $6\times6$ matrix with fifteen independent coordinates. A general $\mathbf P^8$ section $X$ is a smooth projectively normal Calabi–Yau threefold of degree $21$. The source gives $\dim V=15$, $\dim\operatorname{Sing}(V)=8$, and

\[
h^{1,1}(X)=1,\qquad h^{2,1}(X)=52.
\]

Its computed conormal resolution has total Betti numbers

\[
(7,50,140,154,78,21),
\]

in homological degrees $0,\ldots,5$, and no higher term. These are published inputs from [Schenck–Stillman–Yuan, §3.1 and Example 4.1](https://arxiv.org/pdf/2011.10871#page=10), not a new computation in this note. Thus $N=8$ and

\[
\operatorname{pd}_S(I/I^2)=5<N-2=6,
\]

so

\[
H^1(X,\Omega_X^1(kH))=0\qquad(k\ge1).
\tag{7}
\]

For completeness, the remaining integration hypothesis can be obtained directly from these equations; no assumption of a nonzero extension class is needed in this example.

## Negative tangent class

Write the affine coordinate space of $\mathbf P^{20}$ as

\[
A=\mathbf C^6\oplus\bigwedge^2\mathbf C^6,
\qquad\dim A=21,
\]

and let $U\subset A$ be the general nine-dimensional subspace defining $\mathbf P^8$. Transversality gives

\[
N_{X/\mathbf P^8}\simeq N_{V/\mathbf P^{20}}|_X.
\]

Differentiating the universal equations in a constant direction $v=(a,B)\in A$ consequently defines a linear map

\[
A\longrightarrow H^0(X,N_{X/\mathbf P^8}(-H)).
\tag{8}
\]

This map is injective for general $U$. Indeed, vanishing of the normal section forces the derivatives of the six quadrics to vanish on $X$. Those derivatives are the linear forms

\[
Bx+Ya.
\]

Since $X$ spans $\mathbf P(U)$, they vanish on $U$. Injectivity of

\[
(a,B)\longmapsto (Bx+Ya)|_U
\]

is an open condition on $U$. To exhibit one subspace with that condition, take any nine-dimensional $U$ containing the six vectors $(e_i,0)$ and one vector $(0,J)$, where $J$ is an invertible skew matrix. Evaluation at $(e_i,0)$ gives $Be_i=0$ for all $i$, hence $B=0$; evaluation at $(0,J)$ then gives $Ja=0$, hence $a=0$. This witness only establishes the open linear-algebra condition; the smooth Calabi–Yau section is chosen in its intersection with the usual nonempty smooth-section open set.

It follows from (8) that

\[
h^0(N_{X/\mathbf P^8}(-H))\ge21.
\]

The restricted tangent Euler sequence gives

\[
h^0(T_{\mathbf P^8}|_X(-H))=9,
\qquad H^1(T_{\mathbf P^8}|_X(-H))=0.
\]

The normal sequence therefore gives

\[
\boxed{h^1(X,T_X(-H))\ge12.}
\tag{9}
\]

In fact equality holds. Since $h^0(X,H)=9$, Riemann–Roch gives $c_2(X)H=66$, while $c_3(X)=-102$. Hence

\[
\chi(\Omega_X^1(H))
=\frac{H^3}{2}-\frac{3c_2(X)H}{4}-\frac{c_3(X)}2
=12.
\]

Equation (7) kills $H^1(\Omega_X^1(H))$. Kodaira–Akizuki–Nakano vanishing kills $H^0(T_X(-H))\simeq H^0(\Omega_X^2(-H))$, and therefore also $H^3(\Omega_X^1(H))$. Serre duality and (9) give

\[
\boxed{h^1(T_X(-H))=12,\qquad h^0(\Omega_X^1(H))=0.}
\tag{10}
\]

## Topology and primitivity

A general flag $\mathbf P^8\subset\mathbf P^9\subset\mathbf P^{20}$ produces a smooth fourfold $W=V\cap\mathbf P^9$ containing $X$. It avoids $\operatorname{Sing}(V)$ because $9+8<20$, and Bertini gives smoothness elsewhere. The Huneke–Ulrich resolution has final shift $9$; after restriction to $\mathbf P^9$, its self-duality gives

\[
\omega_W\simeq\mathcal O_W(9-10)=\mathcal O_W(-1).
\]

The resolution and its behavior under general linear section are also written explicitly in [Kapustka–Rampazzo–Samal, Proposition 2.2, equation (2.11)](https://arxiv.org/pdf/2609.20704#page=9). Thus $W$ is a smooth Fano fourfold and is simply connected, by the classical Fano rational-connectedness theorem and its fundamental-group consequence; see [Campana, *Connexité rationnelle des variétés de Fano*](https://www.numdam.org/articles/10.24033/asens.1658/). The topological Lefschetz theorem for the smooth ample divisor $X\subset W$ gives $\pi_1(X)=0$.

Since $h^{1,1}(X)=1$ and $H^2(X,\mathbf Z)$ has no torsion, the exponential sequence gives $\operatorname{Pic}(X)\simeq\mathbf Z$. Finally, $H^3=21$ has no nontrivial integral cube divisor. If $H=mL$ in this group, then $m^3$ divides $21$, forcing $m=1$. Thus $H$ is the ample generator.

## Scope

The new usable reduction is (1): one finite conormal-syzygy condition supplies all the required higher negative-weight obstruction vanishings. The degree-$21$ calculation demonstrates that the criterion applies to a primitive, simply connected, Picard-rank-one family outside the complete-intersection case, and (10) supplies its nonzero first-order class explicitly. The example already has a geometric Fano extension; it tests the criterion rather than proving a new extension classification.

No implication from Picard rank one, simple connectivity, primitivity, projective normality, or the Betti table of $S/I$ alone to (1) is proved. No counterexample to such an implication is asserted. In particular, this note does not close the arbitrary Calabi–Yau threefold presentation problem.

## Full-depth degree follow-up

The [conormal depth bound](conormal-depth-degree-bound.md) shows that the full Cohen–Macaulay conormal hypothesis already forces codimension at most thirty-four and degree at most 228 for a projectively normal smooth strict Calabi–Yau threefold. It needs no negative tangent direction. The weaker selected-degree syzygy condition in this note remains distinct and is not proved by that bound.
