# Plane incidence excluded by selector atomicity

Date: 2026-10-25. Status: new geometric restriction on the plane graph, pending separate mathematical review. Every coordinate hyperplane section has a component of degree at least three spanning its full hyperplane. In particular the four-cycle appearing in the numerical spectral-boundary example for a $(2,3)$ target cannot occur for an actual minimum-selector target. Other boundary and supercritical graphs remain possible at the level of the present argument.

## Result

Let six independent sections of a line bundle $H$ on an integral projective threefold $X$ define a rational map with three-dimensional image

$$
\varphi:X\dashrightarrow T=Q^4\cap\{F_A=0\}\subset\mathbf P^5,
\qquad A\ge2,
$$

where $Q^4$ is a smooth quadric and $T$ is integral. Assume the minimum-selector section exclusion

$$
h^0(X,H-E)\le1
\qquad\text{for every nonzero effective divisor }E.
\tag{1}
$$

The [free minimum-selector theorem](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion) supplies this hypothesis in the intended application. The conclusions below do not require normality of $T$, a condition on its singular locus, or $\mathbf Q$-factoriality.

For every hyperplane $\mathcal H\subset\mathbf P^5$, at least one integral surface component of $T\cap\mathcal H$ spans the full $\mathcal H\simeq\mathbf P^4$. Consequently the sum of the degrees, including divisor multiplicities, of its components spanning at most $\mathbf P^3$ is at most $2A-3$. In particular,

$$
\boxed{\#\{\Pi\subset T:\Pi\text{ a plane and }\Pi\subset\mathcal H\}\le2A-3.}
\tag{2}
$$

Identify the two families of planes of $Q^4$ with the point space $\mathbf P^3$ and its dual. Then any line in either parameter space contains at most $A-1$ parameters of planes contained in $T$.

Finally let $G$ be the line-intersection graph of any collection of contained planes, as in the [plane norm estimate](plane-intersection-graph-norm-bound.md). Every complete bipartite subgraph $K_{a,b}$ with $a,b\ge2$ satisfies

$$
\boxed{a\le A-1,\qquad b\le A-1,\qquad a+b\le2A-3.}
\tag{3}
$$

For $A=3$, this excludes every four-cycle. In particular the matrix example with $G=C_4$ and $\rho(G)=A-1=2$ from the plane norm note is an obstruction to the matrix inequality alone, but is not the plane graph of a target satisfying (1).

## A genuine component in every hyperplane

First, the six-section subsystem has no fixed prime divisor. Such a divisor $E$ would give six independent sections of $H-E$, contrary to (1). Thus $\varphi$ is defined at the generic point of every source prime divisor.

More generally, no source prime divisor $E$ can have its rational-map image contained in a linear $\mathbf P^3\subset\mathbf P^5$. Two independent linear equations of that space pull back to independent sections vanishing on $E$, contradicting (1). This argument applies when the image of $E$ is a surface, curve, or point.

Take any target hyperplane $\mathcal H$. Its defining linear form pulls back to a nonzero section $s\in H^0(X,H)$, because the six coordinates are independent. Its zero divisor is nonempty. Indeed a nowhere-vanishing section would trivialize $H$, whereas an integral connected projective variety has only one independent section of its trivial line bundle.

Choose a prime component $E$ of $\operatorname{div}(s)$. Its generic image is contained in $T\cap\mathcal H$, hence in one of that hyperplane section's finitely many integral surface components $B$. If every such component spanned at most $\mathbf P^3$, the preceding paragraph would give a contradiction. At least one component therefore spans $\mathcal H$.

An integral nondegenerate surface in $\mathbf P^4$ has degree at least three. For example, its general hyperplane curve is nondegenerate in $\mathbf P^3$ and has degree at least three. Since the total degree of $T\cap\mathcal H$ is $2A$, the remaining low-span components have total degree at most $2A-3$. This proves (2), including the stronger statement with multiplicities.

The argument does not assume that a chosen source divisor maps dominantly onto $B$. Only containment in a low-dimensional linear span is used, so contracted source divisors cause no exception.

## A line in the ruling parameter space

Write $Q^4=\operatorname{Gr}(2,V)$ in its Plücker embedding, where $\dim V=4$. Its planes are

$$
\alpha_p=\{\ell\subset\mathbf P(V):p\in\ell\},
\qquad
\beta_P=\{\ell\subset\mathbf P(V):\ell\subset P\},
$$

for a point $p$ and a plane $P$ in $\mathbf P(V)$. Two distinct planes from the same family meet in a point. Planes from opposite families meet in a line exactly when $p\in P$; otherwise they are disjoint. In particular $G$ is bipartite.

Fix a line $\ell_0\subset\mathbf P(V)$. The tangent hyperplane to $Q^4$ at $[\ell_0]$ cuts out a rank-four quadric cone $\mathcal Q\subset\mathbf P^4$ with point vertex. Its two plane rulings consist of the $\alpha_p$ with $p\in\ell_0$ and the $\beta_P$ with $\ell_0\subset P$. This follows directly from the polarized Plücker equation: a decomposable bivector lies in that tangent hyperplane precisely when its wedge with the bivector of $\ell_0$ is zero.

Suppose that $T$ contains $A$ distinct $\alpha$-planes in this cone. Choose coordinates

$$
\mathcal Q=\{x_{00}x_{11}-x_{01}x_{10}=0\},
$$

with vertex coordinate $w$, and substitute $x_{ij}=s_i t_j$. The degree-$A$ equation restricted to $\mathcal Q$ has the form

$$
F_A(w,s_i t_j)=\sum_{j=0}^{A}w^{A-j}f_j(s_0,s_1;t_0,t_1),
\tag{4}
$$

where $f_j$ is bihomogeneous of bidegree $(j,j)$. Vanishing on the chosen $A$ planes means that every $f_j$ vanishes at their $A$ distinct points of $\mathbf P^1_s$, for every $t$. Thus $f_j=0$ for $j<A$, while

$$
f_A(s,t)=P_A(s)\,g_A(t),
\tag{5}
$$

with $P_A$ the product of their distinct linear equations.

The restriction is not identically zero: otherwise the integral $T$ would contain the threefold $\mathcal Q$ and would itself be a hyperplane section of $Q^4$, contrary to $A\ge2$ and the independence of the six coordinates. Over the algebraically closed ground field, (5) therefore expresses $T\cap\mathcal H$ entirely as planes, with multiplicities allowed. This contradicts the preceding section. Hence at most $A-1$ such $\alpha$-planes occur. Interchanging $s$ and $t$ proves the same assertion for the other ruling.

## Complete bipartite obstruction

Suppose $a$ distinct $\alpha_{p_i}$ and $b$ distinct $\beta_{P_j}$ form a complete bipartite subgraph with $a,b\ge2$. Every $p_i$ belongs to every $P_j$. Two of the distinct $P_j$ intersect in a line $\ell_0$, so all the $p_i$ lie on $\ell_0$. Since there are at least two distinct $p_i$, every $P_j$ contains that line.

All $a+b$ planes therefore lie in the same tangent hyperplane section $\mathcal Q$ just considered. The ruling-line bound gives $a,b\le A-1$, and (2) gives $a+b\le2A-3$. This proves (3). When $A=3$, a four-cycle would give $a=b=2$, contradicting the last inequality.

## Remaining spectral issue

These restrictions remove the balanced complete-bipartite boundary graph $K_{A-1,A-1}$ for every $A\ge3$, and remove all four-cycles when $A=3$. They do not prove that $\rho(G)<A-1$.

For example, as abstract graphs, a six-cycle and the four-leaf star both have spectral radius two and contain no four-cycle. The present argument does not assert that either arises from an actual minimum-selector target, but it supplies no exclusion of them. Larger supercritical graphs also require additional geometric input. Thus neither a bound for the remaining plane coefficients nor a fibration follows merely from (2)–(3).

The benefit is that the first spectral-boundary pattern in the previous note is now geometrically excluded, without using plane rigidity as a substitute for coefficient control and without imposing any condition on target singular curves.

## Kernel-pencil continuation

The [kernel-pencil theorem](plane-kernel-rational-pencil-bound.md) subsequently handles every connected spectral-radius-two configuration on a normal $(2,3)$ target whose marked planes meet the singular locus finitely and have no positive-degree vertical correction. It yields $H^3\le588$ using a Cartier kernel divisor and the minimum-selector rational-pencil bound. Thus the six-cycle and four-leaf star mentioned above are no longer unbounded survivors under those additional hypotheses, whether or not they occur as actual target graphs. The eight-plane three-regular kernel on a $(2,4)$ target gives $H^3\le84$ by the same argument. These conditional volume bounds supplement the incidence exclusions here; they do not infer that an abstract graph is realized by a Calabi–Yau source.
