# Endpoint theta pencil and rank-eight family

Date: 2026-10-23. Status: proved geometric necessary condition under the established minimum-selector endpoint hypotheses; pending separate mathematical review. The halfcanonical curve forces a large linear family of quadrics of rank at most eight on the actual threefold. This does not exclude the endpoint.

## Result

Retain the endpoint model of [the projective-normality theorem](free-endpoint-projective-normality.md), and its smooth general double-hyperplane curve:

$$
Z\subset\mathbf P^{b+3},\qquad
C\subset\mathbf P^{b+1},\qquad b\ge242.
$$

For $A=\mathcal O_C(1)$, the established invariants are

$$
2A=K_C,\qquad
\deg A=3b+6,\qquad g(C)=3b+7,\qquad h^0(C,A)=b+2.
\tag{1}
$$

Then $A$ does not compute the Clifford index of $C$, and

$$
\boxed{\operatorname{Cliff}(C)\le b+3,
\qquad \operatorname{gon}(C)\le b+6.}
\tag{2}
$$

Moreover, if $V=H^0(Z,\mathcal O_Z(1))$, there exist a four-dimensional subspace $W\subset V$ and a linear subspace $D\subset I_Z(2)$ such that

$$
\boxed{
\dim D\ge\left\lceil\frac b2\right\rceil-2,
\qquad D\subset W\cdot V,
\qquad \operatorname{rank}(q)\le8\quad(q\in D).
}
\tag{3}
$$

Here $W\cdot V$ means the span of products of one linear form in $W$ and one in $V$. It does not mean that every quadric is a form on $W$ alone. In particular, all quadrics in $D$ vanish on the fixed codimension-four linear subspace defined by $W$.

The complete base scheme of $W$ on $Z$ is a finite local complete intersection on $C$, of length $3b+6-k\ge2b$, where $k$ is the degree of the chosen gonality pencil. Reducedness of this base scheme is not asserted or required.

If the family contains a rank-eight member, the complete base scheme of its eight supporting linear forms is also finite locally a complete intersection, and its ideal has two independent linear terms at every support point. The existence of a rank-eight member, as opposed to ranks five through seven only, is not assumed.

## The theta series does not compute the Clifford index

Equation (1) gives

$$
\operatorname{Cliff}(A)=\deg A-2(h^0(A)-1)=b+4.
\tag{4}
$$

[Coppens–Martens, *Secant spaces and Clifford's theorem*, Theorem C and its proof in §3.2](https://www.numdam.org/item/CM_1991__78_2_193_0.pdf#page=3), bounds the degree of a series computing the Clifford index $c$, with degree at most $g-1$, by $2(c+2)$ unless the curve is hyperelliptic or bielliptic. Their [Theorem 2.3](https://www.numdam.org/item/CM_1991__78_2_193_0.pdf#page=8) gives $\operatorname{gon}(C)\le c+3$.

If $A$ computed $c$, we would have $c=b+4>2$. This excludes both exceptional cases: their gonality is at most two or four, respectively, and hence their Clifford index is at most two. The degree bound would therefore require

$$
3b+6\le2(b+6),
$$

which fails for $b>6$. Thus $A$ does not compute $c$. Integrality and (4) give $c\le b+3$, and the gonality bound proves (2). No identification of $h^0(A)-1$ with the Clifford dimension of the curve is used.

## Pencil and residual section space

Choose a gonality pencil $E$ of degree $k\le b+6$, with generating sections $f,g$. Put

$$
T=H^0(C,A\otimes E^{-1}).
$$

The basepoint-free pencil trick makes the kernel of

$$
\langle f,g\rangle\otimes H^0(C,A)
\longrightarrow H^0(C,A\otimes E)
$$

isomorphic to $T$. Riemann–Roch and $K_C=2A$ give

$$
h^0(C,A\otimes E)-h^0(C,A\otimes E^{-1})=k.
$$

Comparison of the image dimension with the target dimension now yields

$$
2h^0(A)-\dim T\le k+\dim T,
\qquad
\dim T\ge b+2-\left\lfloor\frac k2\right\rfloor.
\tag{5}
$$

This estimate uses the halfcanonical identity directly and does not require either $A$ or $A\otimes E^{-1}$ to compute a Clifford index.

Fix $0\ne s\in T$. For $t\in T$, define a quadratic form on the ambient section space of $C$ by

$$
q_{s,t}=(fs)(gt)-(gs)(ft)\in\operatorname{Sym}^2H^0(C,A).
\tag{6}
$$

Its restriction to $C$ is zero, and its rank is at most four. The linear map $t\mapsto q_{s,t}$ has kernel exactly $\mathbf C s$. Indeed, $fs$ and $gs$ are independent nonzero linear forms. If (6) is zero as a polynomial, unique factorization in the symmetric algebra implies $ft=\lambda fs$ and $gt=\lambda gs$ for one scalar $\lambda$. Multiplication by the nonzero section $f$ is injective on sections of a line bundle over the integral curve, so $t=\lambda s$. Conversely $q_{s,s}=0$.

Thus these determinants form a linear subspace $D_C\subset I_C(2)$ of dimension

$$
\dim D_C=\dim T-1
\ge b+1-\left\lfloor\frac{b+6}{2}\right\rfloor
=\left\lceil\frac b2\right\rceil-2.
\tag{7}
$$

## Unique quadratic lift

Let $\ell_1,\ell_2\in V$ define the general curve section. They form a regular sequence on $R=\mathbf C[Z]$, and the quotient is the homogeneous coordinate ring of $C$. The restriction map

$$
I_Z(2)\longrightarrow I_C(2)
\tag{8}
$$

is an isomorphism. Surjectivity follows from the ideal of the linear section and the absence of linear equations of $Z$. For injectivity, suppose

$$
q=\ell_1m_1+\ell_2m_2\in I_Z(2).
$$

Regularity of the sequence says that the degree-one syzygy $(m_1,m_2)$ on $(\ell_1,\ell_2)$ in $R$ is a scalar multiple of $(\ell_2,-\ell_1)$. Since $I_Z(1)=0$, the same equality holds among the ambient linear forms, and hence $q=0$.

Take fixed lifts $a,b\in V$ of $fs,gs$. For each $t\in T$, take linear choices of lifts $\alpha_t,\beta_t\in V$ of $gt,ft$. The unique lift $\widetilde q_{s,t}\in I_Z(2)$ of (6) has the form

$$
\widetilde q_{s,t}
=a\alpha_t-b\beta_t+\ell_1m_t+\ell_2n_t
\tag{9}
$$

for ambient linear forms $m_t,n_t$. Therefore all such lifts belong to

$$
W\cdot V,
\qquad W=\langle\ell_1,\ell_2,a,b\rangle.
$$

The space $W$ has dimension four because $a,b$ have independent images modulo $\langle\ell_1,\ell_2\rangle$. Each expression (9) is a sum of four products of linear forms and thus has rank at most eight. The isomorphism (8) preserves the dimension of the linear family. Equations (7)–(9) prove (3).

## Complete base scheme

Let $D_s=(s)_0$ be the zero divisor of the chosen nonzero section $s\in H^0(C,A\otimes E^{-1})$. The scheme-theoretic complete base of $W$ on $Z$ is exactly $D_s$:

$$
V_Z(\ell_1,\ell_2,a,b)=D_s,
\qquad \operatorname{length}D_s=\deg A-k=3b+6-k\ge2b.
\tag{10}
$$

Indeed, quotienting by $(\ell_1,\ell_2)$ first gives $C$. On $C$, the two remaining sections are $fs,gs$, whose common ideal is locally $(s)$ because $f,g$ generate $E$. This also shows that changing the ambient lifts of $fs,gs$ does not change the complete base scheme.

The general curve $C$ lies in the smooth locus of $Z$. At each point of $D_s$, the local ideal of the base scheme is $(\ell_1,\ell_2,s)$ after trivializing the relevant line bundles. The first two elements cut out the smooth curve, and the last is a nonzerodivisor in its regular local ring. They form a regular sequence of length three on the smooth threefold. Thus $D_s$ is a finite local complete intersection, including when $s$ has a multiple zero.

## Full base of a rank-eight member

For a quadratic form $q$, let $\operatorname{Supp}(q)\subset V$ denote the image of its associated symmetric map $V^*\to V$. If $q\in W\cdot V$ has rank eight, then

$$
W\subset\operatorname{Supp}(q).
\tag{11}
$$

To prove this, split $V=W\oplus V'$ and write the symmetric matrix of $q$ in blocks

$$
\begin{pmatrix} A_0&B_0\\ B_0^{\mathsf t}&0\end{pmatrix}.
$$

If $r=\operatorname{rank}B_0$, its total rank is at most $2r+(4-r)=4+r$. Rank eight therefore forces $r=4$. The images of vectors in $(V')^*$ then span all of $W$, proving (11).

The eight supporting forms consequently have a complete base scheme $\Xi_q$ on $Z$ with

$$
\Xi_q\subseteq D_s,\qquad
0\le\operatorname{length}\Xi_q\le3b+6-k.
\tag{12}
$$

Its ideal contains $\ell_1,\ell_2$. Modulo these two equations it is a nonzero ideal of the local ring of the smooth curve $C$, so at each support point it is generated by a single power of a curve parameter. Thus its local ideal on $Z$ is of the form $(\ell_1,\ell_2,u^a)$, with $a\ge1$. It is a regular sequence and contains two independent linear terms. The base may be empty.

This verifies the local vertex-base hypotheses appearing in [the rank-eight finite-lci theorem](rank-eight-finite-lci-vertex-pencil-bound.md) for a rank-eight member on the smooth locus of $Z$. Applying that theorem globally still requires its smooth-threefold and ample-polarization hypotheses, or an established transfer to the canonical ample model; no such transfer is inferred solely from (12).

## Remaining issue

The established minimum-selector obstruction forbids rank at most four in $I_Z(2)$. The family (3) need not contain a form of that rank: lifting across two hyperplanes can add four to the rank. The present argument therefore forces a large family in the unresolved rank-five-through-eight range but gives neither a forbidden relation nor a fibration.

The pencil degree in (2) still grows with $b$. These results do not classify the curve's Clifford dimension, bound $b$, or establish a uniform Hodge-number bound. Their additional input is actual halfcanonical curve geometry and regular extension to the threefold, rather than properties of an abstract Artinian algebra.

## Continuation

The [theta charge and selection theorem](endpoint-theta-rank-eight-charge.md) sharpens every fixed-$s$ family to generic rank six or eight. In rank eight it identifies the exact base $(s,t)_0$, computes the ruling charges, and transfers the finite-lci pencil bound to the smooth nef-big source, giving $V\le(k+1)^2$. The remaining upper bound on gonality still grows with $b$.

The [rank-six common-vertex theorem](endpoint-theta-rank-six-common-vertex.md) reduces the rank-six alternative to a finite base on the smooth source, a fixed positive-image vertex curve, or a fixed contracted curve. The finite-base case is uniformly Hodge bounded. The positive-image curve is controlled by the residual series' fixed divisor, but neither that divisor nor the fixed null-curve alternative is excluded; finiteness on $Z$ alone is not substituted for finiteness on $X$.

The later [residual-birationality theorem](endpoint-theta-residual-birationality.md) proves $\deg F_T+\varepsilon\le3$ for every gonality pencil. Thus a general rank-eight member has base length at most three. In the all-rank-six branch, the [global Pfaffian completion](endpoint-theta-global-pfaffian-completion.md) selects a relation whose positive-degree base cycle has degree at most three and whose additional isolated base points contribute to one ruling only. Its fixed hull is locally free wherever the original full entry base is a pure lci curve; the original non-lci, embedded, isolated, and null geometry remains relevant.

The one-ruling conclusion concerns this special Pfaffian family. The separate [curve-evaluation cutoff](general-pencil-curve-evaluation-cutoff.md) gives $\gamma=0$ at a general point of the whole relation component. These two genericity statements are not automatically combined.
