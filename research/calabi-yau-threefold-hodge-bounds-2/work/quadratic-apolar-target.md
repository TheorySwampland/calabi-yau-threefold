# Quadratic and graph targets in the residual Hilbert stratum

Date: 2026-10-28. Starting state: `876fc24`. Status: exact graph-generator counts and an explicit quadratic Gorenstein target in every residual Hilbert stratum. The flag construction also supplies a reduced but reducible and nonnormal full section-algebra candidate. No smooth or integral lift, incidence with the prescribed source component, or new Hodge bound is proved. New deductions await separate mathematical review.

The actual standard Picard-one residual has

$$
a\ge70,\qquad 3a-2<b\le4a-24,\qquad
h_A=(1,a,b,a,1),
\tag{1}
$$

with polarization data

$$
V=2a+b+2,\qquad c=8a-2b+44.
\tag{2}
$$

The inherited actual-source argument excludes a minimal annihilator generator of **total degree four**. Its notation is shifted:

$$
\beta_{p,q}(A)=\dim_{\mathbf C}\operatorname{Tor}^{P}_p(A,\mathbf C)_{p+q},
\qquad \beta_{1,3}(A)=0.
\tag{3}
$$

In particular, (3) does not exclude cubic ideal generators, which are counted by $\beta_{1,2}$. It also does not count primitive generators of the graded algebra. The source hypothesis and the high-syzygy argument are recorded in [irreducible-apolar-production.md](irreducible-apolar-production.md#quartic-relations-are-absent).

## Exact graph calculation

Use the target from [available-graded-endpoint.md](available-graded-endpoint.md#a-target-in-every-residual-hilbert-stratum). Let $G$ be a simple graph on $a\ge2$ vertices, with $e$ edges, $t$ triangles, and $k$ connected components, and set

$$
F=\sum_i c_i y_i^4+\sum_{\{i,j\}\in E(G)}c_{ij}y_i^2y_j^2,
\qquad
I=\operatorname{Ann}(F)\subset P=\mathbf C[u_1,\ldots,u_a].
\tag{4}
$$

Assume that every $c_i$ and every edge coefficient is nonzero and that the coefficient matrix of the diagonal second derivatives is invertible. These are nonempty open conditions in the original target construction. They give $h_{A_F}=(1,a,a+e,a,1)$.

Write $g_d=\dim\operatorname{Tor}_1^P(A_F,\mathbf C)_d$ for the number of minimal ideal generators of total degree $d$. Then

$$
\boxed{
g_2=\binom a2-e,\qquad
g_3=2e+t,\qquad
g_4=k-1,\qquad
g_d=0\ (d\ge5).
}
\tag{5}
$$

### Quadratic and cubic generator

The diagonal differential operators $u_i^2$ map invertibly onto the span of the square monomials $y_i^2$. For an edge, $u_iu_jF=4c_{ij}y_iy_j$, and these edge monomials are independent of that square space and of each other. A nonedge operator annihilates $F$. Consequently

$$
\boxed{I_2=\langle u_iu_j:\{i,j\}\notin E(G),\ i\ne j\rangle.}
\tag{6}
$$

Put $J=(I_2)$. The degree-three monomials surviving in $P/J$ are the $a$ cubes, the $2e$ oriented-edge monomials $u_i u_j^2$, and the $t$ triangle monomials. Since $\dim(A_F)_3=a$,

$$
g_3=\dim(P/J)_3-\dim(A_F)_3=2e+t.
\tag{7}
$$

Representatives for a basis of the minimal cubic relations are

$$
6c_i u_i u_j^2-c_{ij}u_i^3
\quad\text{for each oriented edge }(i,j),
\qquad
u_i u_j u_\ell
\quad\text{for each triangle }\{i,j,\ell\}.
\tag{8}
$$

The first family annihilates $F$ because $u_i u_j^2F=4c_{ij}y_i$ and $u_i^3F=24c_i y_i$. Distinct oriented-edge and triangle monomials establish independence modulo $P_1I_2$; the count in (7) establishes spanning.

### Linear strand and quartic generator

The entire linear strand is determined by the graph:

$$
\boxed{
\beta_{p,1}(A_F)=
\sum_{\substack{W\subseteq V(G)\\|W|=p+1}}
\bigl(k(G[W])-1\bigr).
}
\tag{9}
$$

Here $G[W]$ is the induced graph. To see the formula directly, the Koszul complex computing this strand uses only $(A_F)_0,(A_F)_1,(A_F)_2$, and hence agrees with the corresponding complex for $P/J$. In a squarefree multidegree $W$, its middle term has one basis vector for each vertex of $W$. The differential records differences across edges, so its kernel consists of functions constant on each component of $G[W]$. The preceding differential contributes the globally constant functions. A nonsquarefree multidegree has at most one middle basis vector, and its differential contains a nonzero square monomial, so it contributes no homology. This proves (9), the linear-strand case of Hochster's formula; see also [Jacques, §1.5](https://arxiv.org/pdf/math/0410107).

For example, summing over triples gives

$$
\beta_{2,1}(A_F)=2\binom a3-(a-2)e+t.
\tag{10}
$$

The Artinian Gorenstein resolution has length $a$ and last shift $a+4$. Its duality therefore gives

$$
g_4=\beta_{1,3}(A_F)=\beta_{a-1,1}(A_F)=k-1.
\tag{11}
$$

Similarly, $g_5=\beta_{1,4}=\beta_{a-1,0}=0$: since $a\ge2$, the right side is a positive homological degree on the zero diagonal, which vanishes for an algebra with no linear relations. Regularity four rules out all larger generator degrees. The exceptional one-variable case is $\operatorname{Ann}(y_1^4)=(u_1^5)$.

Thus **connectivity alone** gives $I_4=P_1I_3$. The additional pairwise coefficient inequalities used in the earlier prolongation proof are unnecessary for this conclusion. For a connected graph with $a\ge2$, equation (7) also shows that the annihilator is never generated only by quadrics.

Reduction by four regular linear parameters preserves the graded Betti numbers of a full lift: after choosing the parameters as four ambient coordinates, tensor its minimal free resolution with their quotient. Regularity makes this tensor product exact, and minimality persists. Therefore the graph calculation prescribes the ideal-generator counts of any such lift. It passes the actual source's quartic-relation prohibition (3); its cubic relations are no contradiction. It fails only the stronger, optional requirement that the ideal be quadratically generated.

## A quadratic target in every residual stratum

**Proposition.** For every pair $(a,b)$ satisfying (1), there is a flag simplicial three-sphere $\Delta$ with

$$
f_0(\Delta)=a+4,\qquad h_\Delta=(1,a,b,a,1).
\tag{12}
$$

Consequently a reduction of $\mathbf C[\Delta]$ by four general linear parameters is a standard Artinian Gorenstein algebra of socle degree four whose annihilator is generated by quadrics. Its concise inverse quartic is irreducible and is not a sum of nonzero quartics in disjoint variable blocks.

### Subdivision rule

Let $C_m$ denote a cycle on $m\ge4$ vertices. The join of two cycles is a flag three-sphere, and $h_{C_m}(z)=1+(m-2)z+z^2$. In particular,

$$
h_{C_m*C_6}=(1,m+2,4m-6,m+2,1).
\tag{13}
$$

If an edge $e$ of a flag three-sphere has link $C_\ell$, stellar subdivision at $e$ preserves both the sphere and the flag property and changes its $h$-polynomial by

$$
h_{\operatorname{sd}_e\Delta}(z)-h_\Delta(z)
=z\,h_{C_\ell}(z).
\tag{14}
$$

Thus it changes $(a,b)$ by $(1,\ell-2)$. For completeness, if $f_\Delta(x)=\sum_{\sigma\in\Delta}x^{|\sigma|}$, the replacement of $e*\operatorname{lk}(e)$ by the cone over $\partial e*\operatorname{lk}(e)$ gives

$$
f_{\operatorname{sd}_e\Delta}(x)-f_\Delta(x)
=x(1+x)f_{\operatorname{lk}(e)}(x).
$$

Substituting $x=z/(1-z)$ proves (14). Flagness follows directly: after deleting the old edge, a clique of old vertices remains a face; a clique involving the new vertex lies in its star, which is the cone over $\partial e*\operatorname{lk}(e)$. Stellar subdivision preserves the underlying sphere. If $w$ is the new vertex and $v$ is either endpoint of $e$, the new edge $\{v,w\}$ has the same link as $e$. Hence one may repeat any such subdivision along a descendant edge with unchanged link.

### Exact construction

Set

$$
D=4a-14-b,\qquad
r\in\{0,1\},\quad r\equiv D\pmod2,
\qquad q=\frac{D-r}{2},\qquad
p=a-8-q-r.
\tag{15}
$$

The residual range gives $10\le D\le a-13$, so $q\ge5$ and $p\ge0$. Start with

$$
\Delta_0=C_{6+p}*C_6,
\qquad (a_0,b_0)=(8+p,18+4p).
\tag{16}
$$

Label the cycles by $u_0,u_1,\ldots$ and $v_0,\ldots,v_5$. Every cross edge initially has link $C_4$.

If $r=0$, perform $q$ subdivisions along a cross edge and its successive descendants. Each contributes $(1,2)$.

If $r=1$, first subdivide $e_0=\{u_0,v_0\}$. The cross edge $e_1=\{u_1,v_1\}$ survives, and its original $C_4$ link contained $e_0$ as one of its edges. Its link is now $C_5$; subdividing $e_1$ therefore contributes $(1,3)$. The cross edge $e_2=\{u_3,v_3\}$ and its $C_4$ link are unaffected by both operations: neither $e_0$ nor $e_1$ lies in a simplex with $e_2$, since $u_3$ is adjacent to neither $u_0$ nor $u_1$. Perform the remaining $q-1$ link-$C_4$ subdivisions along $e_2$ and its descendants.

In both cases the final entries are

$$
a'=8+p+q+r=a,\qquad
b'=18+4p+2q+3r=4a-14-D=b.
\tag{17}
$$

This proves (12) without assuming that two unspecified subdivision operations commute.

### Artinian consequence

A simplicial homology sphere has a Gorenstein Cohen–Macaulay face ring, and its Hilbert numerator is its $h$-polynomial; these standard face-ring facts are recalled in [Athanasiadis, §2](https://arxiv.org/pdf/0807.4369). Thus

$$
B=\mathbf C[\Delta]
\quad\text{has dimension }4,\qquad
\operatorname{Hilb}_B(z)=\frac{1+az+bz^2+az^3+z^4}{(1-z)^4}.
\tag{18}
$$

For a general linear system of parameters $\theta_0,\ldots,\theta_3$, the quotient $A=B/(\theta_0,\ldots,\theta_3)$ is Artinian Gorenstein with the required Hilbert vector. A flag complex has only quadratic minimal nonfaces, so the defining ideal of $B$, and consequently that of $A$ after eliminating the four linear parameters, is generated by quadrics. In particular,

$$
\beta_{1,2}(A)=\beta_{1,3}(A)=0.
\tag{19}
$$

Macaulay duality gives a concise quartic inverse form. The purely linear-algebraic lemma in [apolar-selector-geometry.md](apolar-selector-geometry.md#linear-algebra-lemma) says that a reducible concise quartic in this range must have either $b\le3a-2$ or $b\ge4a-23$. Both are excluded by (1), so this inverse form is irreducible. Finally, a decomposition into $k\ge2$ disjoint variable blocks would contribute at least $k-1$ minimal quartic relations by [the connected-sum calculation](irreducible-apolar-production.md#connected-sums-introduce-quartic-relations), contradicting (19).

These quadratic targets therefore meet the residual Hilbert condition, irreducibility, additive indecomposability, and the stated quartic-relation condition. No theorem that every actual source can be deformed to a quadratic ideal is used or proved.

## The full reduced candidate and the remaining gate

Unlike the universal product $S\otimes A$, this construction already supplies an explicit reduced full algebra $B$. With $S=\mathbf C[\theta_0,\ldots,\theta_3]$, its Cohen–Macaulay property makes it finite free:

$$
B\simeq
S\oplus S(-1)^a\oplus S(-2)^b\oplus S(-3)^a\oplus S(-4)
\quad\text{as a graded }S\text{-module}.
\tag{20}
$$

One can see freeness directly by lifting a homogeneous basis of $A$; graded Nakayama gives a surjection from the displayed free module, and equality of Hilbert series makes it an isomorphism. The actual multiplication in $B$ supplies all four-parameter multiplication data, rather than just its Artinian reduction.

The projective scheme $Z=\operatorname{Proj}B\subset\mathbf P^{a+3}$ is a reduced union of coordinate $\mathbf P^3$'s, one for each tetrahedron of $\Delta$. It is connected and arithmetically Cohen–Macaulay. The Gorenstein shift is $\deg h-\dim B=0$, so

$$
\omega_Z\simeq\mathcal O_Z,\qquad
h^1(Z,\mathcal O_Z)=h^2(Z,\mathcal O_Z)=0,
\qquad h^3(Z,\mathcal O_Z)=1.
\tag{21}
$$

Its degree is $V=2a+b+2$. Expanding (18) gives the Hilbert polynomial

$$
\chi(Z,\mathcal O_Z(m))=\frac V6m^3+\frac c{12}m,
\qquad c=8a-2b+44.
\tag{22}
$$

Here $c$ labels a Hilbert coefficient; no smooth Chern class is assigned to $Z$. At the generic point of each common coordinate $\mathbf P^2$, the two adjacent components meet with local equation $xy=0$. Thus $Z$ is reducible and nonnormal in codimension one. It does not meet the normal canonical or smooth endpoint requirements.

The remaining assertions would be substantive geometric input: an integral smoothing or other controlled endpoint of this full ring, and incidence of that endpoint with the actual full deformation component of the prescribed source. The fixed-stratum quadratic target and the explicit reduced lift establish neither assertion. In particular, the construction supplies no Hodge transfer, bounded endpoint, or absolute Hodge bound.
