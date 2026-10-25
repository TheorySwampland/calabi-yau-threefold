# Positive plane spectrum and selector volume

Date: 2026-10-25. Status: new deduction, pending separate mathematical review. A positive eigenvalue of the target plane intersection matrix bounds the original selector volume when its numerical pullbacks have no positive-degree vertical components. Horizontal curve-centred inverse divisors are allowed. Thus in this sector strict supercriticality supplies a volume bound, while negative definiteness supplies the separate norm-coefficient bound. A zero eigenvalue remains a genuine boundary case.

## Result

Use the actual-relation hypotheses of [the null-curve charge theorem](null-curve-nonplane-charge-bound.md). In particular, $X$ is smooth strict Calabi–Yau, $H$ is a free birational minimum selector with $c_2(X)H\ge2H^3$, its ample model is $f:X\to Z$, and the chosen genuine rank-six relation has three-dimensional image. Every positive-$H$-degree base curve is generically lci and the canonical full-evaluation excess is zero. Null base curves may be arbitrary. Write

$$
d=H^3,\qquad s=H[\text{positive base cycle}]\le11,
\qquad e=\deg(X\dashrightarrow T)\le12.
\tag{1}
$$

Assume the coordinate target $T=(2,A)\subset Q^4\subset\mathbf P^5$ is normal, where $2\le A\le24$. Choose a collection of its planes $\Pi_1,\ldots,\Pi_N$ and a general target hyperplane section $S$. Put

$$
C_i=\Pi_i\cap S,\qquad
M_{ij}=C_i\cdot_{\rm num}C_j.
\tag{2}
$$

The intersection is Mumford intersection on the normal surface $S$. In particular, singular curves contained in the planes are allowed.

Suppose no graph divisor with curve centre on $Z$ has a line image contained in any of the selected planes. If $\lambda_{\max}(M)>0$, then

$$
\boxed{d\le\frac{e s^2}{\lambda_{\max}(M)}
\le\frac{1452}{\lambda_{\max}(M)}.}
\tag{3}
$$

For bounded $A,N$, this gives a uniform original-volume bound in the positive-spectrum sector. Under the more restrictive finite-singular-intersection hypothesis of [the graph theorem](plane-intersection-graph-norm-bound.md), it reads

$$
\boxed{\rho(G)>A-1
\quad\Longrightarrow\quad
d\le\frac{e s^2}{\rho(G)-(A-1)}.}
\tag{4}
$$

The planes in this theorem need not carry negative norm coefficients. One positive-spectrum principal block satisfying the vertical condition suffices.

## Bounded mixed degree

On a smooth resolution of the normalized coordinate graph over $Z$, write

$$
\pi:Y\to Z,\qquad g:Y\to T,
\qquad L=g^*h=\pi^*A_Z-D,
\qquad D\ge0.
\tag{5}
$$

Resolve a general member of $|L|$ to obtain a smooth projective surface $V$ with a generically finite morphism $g_V:V\to S$ of degree $e$. Denote the pullback of the source polarization by $\mathcal H$. The source image surface need not be normal. The generic-lci Segre calculation at the positive-degree curve centres gives

$$
\boxed{\mathcal H^2=d,\qquad
\mathcal H(D|_V)=s.}
\tag{6}
$$

Indeed, $(\pi^*A_Z)^2D=0$ because every coordinate-base divisor has centre of codimension at least two, while $\pi^*A_ZD^2=-s$. Components with point centre on $Z$, including components over null curves on $X$, contribute zero to these mixed products. This is the ample-model form of [the vertical mixed-degree budget](mixed-envelope-vertical-curve-elimination.md#positive-degree-contracted-curve-budget), also used in [the singular-plane extension](singular-plane-numerical-norm-bound.md#bounded-exceptional-subset).

Let

$$
P_i=g_{V,\rm num}^*C_i,
\qquad t_i=\mathcal H P_i.
\tag{7}
$$

Numerical pullback is effective and is defined using Stein factorization and numerical pullback on normal surfaces. At a component $\Gamma$ dominating $C_i$, its coefficient is the divisorial ramification index $\rho_\Gamma$, with $1\le\rho_\Gamma\le e$.

Every such horizontal component is a component of $D|_V$. Otherwise its source divisor would have coordinate image in a plane, contradicting minimum-selector divisor-section exclusion. Write $q_\Gamma\ge1$ for its coefficient in $D|_V$. Components with point centre have $\mathcal H$-degree zero. A given horizontal component occurs above only one of the distinct curves $C_i$.

The stated vertical hypothesis makes every $g_V$-contracted component in $\operatorname{Supp}P_i$ have $\mathcal H$-degree zero. This is precisely the second part of [the source-null argument](singular-plane-numerical-norm-bound.md#source-null-sufficient-condition); its first part, excluding horizontal curve-centred branches, is not needed here. A fixed point image or an intersection with a line not contained in a selected plane is avoided by the general target hyperplane. Further surface-resolution curves also have degree zero.

Consequently (6) gives the bound

$$
\begin{aligned}
0\le\sum_i t_i
&=\sum_{\Gamma\text{ horizontal over the }C_i}
\rho_\Gamma\,\mathcal H\Gamma\\
&\le e\sum_{\Gamma\text{ horizontal over the }C_i}
q_\Gamma\,\mathcal H\Gamma
\le e s.
\end{aligned}
\tag{8}
$$

This estimate concerns mixed selector degree, not the possibly unbounded coordinate coefficient on a point-centred plane branch. Those point-centred branches have degree zero in (8).

## Hodge index

Projection for numerical pullback gives

$$
P_iP_j=eM_{ij}.
\tag{9}
$$

The divisor $\mathcal H$ is nef and big on $V$, with square $d>0$. Hodge index therefore gives, for every real vector $u$,

$$
e\,u^{\mathsf T}Mu
=\left(\sum_i u_iP_i\right)^2
\le\frac{\left(\sum_i u_it_i\right)^2}{d}.
\tag{10}
$$

Take a Euclidean unit eigenvector for the positive largest eigenvalue. Since $t_i\ge0$, Cauchy–Schwarz and (8) imply

$$
e\lambda_{\max}(M)
\le\frac{\|t\|_2^2}{d}
\le\frac{(\sum_i t_i)^2}{d}
\le\frac{e^2s^2}{d}.
\tag{11}
$$

This proves (3). It does not use the signed norm relation or assume negative definiteness of a different block.

The [finite marked-surface matrix lemma](nonnormal-projection-vertex-bound.md#finite-matrix-lemma) makes the matrices in (2) range through a finite set for bounded $A,N$. Their positive largest eigenvalues thus have a positive minimum, giving the stated uniformity even through arbitrary normal surface singularities.

In the smooth-near-plane graph case, an explicit coarse gap is available. Set $a=A-1$ and $M=G-aI$. Its eigenvalues have absolute value at most $N+23$. After removing the zero roots, the product of its nonzero eigenvalues is a nonzero integer, being a coefficient of its integral characteristic polynomial. Hence every nonzero eigenvalue has absolute value at least $(N+23)^{-(N-1)}$. Formula (3) gives the deliberately coarse explicit bound

$$
d\le1452(N+23)^{N-1}.
\tag{12}
$$

## Residual boundary

There are at most $s$ positive-degree vertical line images relevant to the plane union, and a line of $Q^4$ belongs to exactly two maximal planes. Remove the at most $2s\le22$ planes containing such a line. For the matrix of any remaining collection, a positive eigenvalue is now uniformly volume-bounded by (3), although horizontal curve-centred branches remain present.

For a fixed collection, the outcomes are therefore:

* If its matrix is negative definite, [the numerical norm bound](singular-plane-numerical-norm-bound.md) bounds its negative coefficients, with the coefficients of any omitted planes retained on the right side of the block inequality.
* If its matrix has a positive eigenvalue and it avoids positive-degree vertical corrections, (3) bounds the original volume directly.
* A negative-semidefinite matrix with a zero eigenvalue is not handled by either estimate. The zero-square effective class may have positive selector degree in (8), so Hodge index supplies no volume bound.

The target can be non-klt and non-$\mathbf Q$-factorial throughout. A bounded selector volume gives the already accepted birational and Hodge boundedness conclusion. This note neither produces a fibration from the zero-eigenvalue case nor controls the unbounded valuation coefficients of positive-degree vertical corrections. It also does not assert the required relation hypotheses for every minimum selector.

## Kernel-pencil continuation

The [rational-pencil kernel theorem](plane-kernel-rational-pencil-bound.md) now closes the zero-eigenvalue sector for a normal $(2,3)$ target when the selected planes meet its singular locus finitely and satisfy this note's vertical exclusion. The effective kernel divisor is Cartier on the normal target section, whose trivial canonical bundle and Euler characteristic two force a pencil. A reflexive elementary transform on the smooth source handles a possibly nonnormal coordinate section and all isolated defects; its weighted conductor correction is at most $s/2$. The full budget $2Ae+4s\le48$ gives $H^3\le588$. An eight-plane three-regular kernel on a $(2,4)$ target similarly gives $H^3\le84$.

The [vertical first-jet theorem](vertical-plane-first-jet-defect.md) separately shows that a smooth reduced positive base curve with line image must have nonzero finite first-jet defect, of even length at most twenty-four. A local birational calculation in that note shows why this length and the covering degree alone do not bound the vertical pullback coefficient. The remaining scope therefore includes non-Cartier kernels at target singularities, higher-degree kernels without an established pencil, and positive-degree vertical corrections; the new pencil theorem does not remove the last hypothesis.

The [whole-line Cartier extension](vertical-plane-cartier-line-bound.md) now replaces that vertical exclusion in a concrete sector. If the relevant supporting plane union is Cartier near each entire vertical image line, its exact coefficient is $(A-1)q_F$ for a single plane or $(A-2)q_F$ for a pair. With $K=\max(e,A-1)$, the revised estimate is $\sum_i t_i\le Ks$, giving $d\le K^2s^2/(e\lambda_{\max}(M))$ in the positive-spectrum case. For a Cartier pencil kernel orthogonal to every point-plane image, [pushforward cancellation](plane-kernel-pushforward-volume-bound.md) removes the vertical restriction altogether, with a different bound. Neither extension infers Cartier behavior at non-klt singularities; [the explicit cubic target](cubic-noncartier-kernel-obstruction.md) has a non-$\mathbf Q$-Cartier kernel and no reflexive kernel pencil despite its finite rigid plane cone.
