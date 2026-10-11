# A nonrigid rank-one quotient with \(c_2H=12\)

## Result

There exists a smooth projective complex Calabi–Yau threefold \(X\), with \(K_X\simeq\mathcal O_X\) and \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\), and a very ample line bundle \(H\) satisfying
\[
\rho(X)=h^{1,1}(X)=1,\qquad h^{2,1}(X)=3,\qquad
H^3=108,\qquad c_2(X)\cdot H=12.
\]
The complete linear system embeds \(X\) in \(\mathbb P^{18}\). This embedding is projectively normal and arithmetically Gorenstein, with Hilbert series
\[
\operatorname{Hilb}_{R(X,H)}(z)
=
\frac{1+15z+76z^2+15z^3+z^4}{(1-z)^4}.
\]

The construction is a free quotient of a smooth intersection of four quadrics in \(\mathbb P^7\) by a group of order \(32\). Its existence and smoothness are verified for a specific rational parameter. Very ampleness follows from a smooth canonical surface section, an exact finite-field multiplication calculation, and a characteristic-zero lifting argument. Thus the conclusion includes actual embedded geometry, beyond numerical compatibility.

The reproducible certificates are [the geometry script](rank-one-quotient-geometry.sage) and [the section-ring script](rank-one-quotient-calculation.py). Neither depends on a genericity assertion from a group-classification table.

## Explicit construction

Let \(x_0,\ldots,x_7\) be the homogeneous coordinates of \(\mathbb P^7\), and put
\[
U=
\begin{pmatrix}
1&1&1&1\\
1&-1&-1&1\\
1&1&-1&-1\\
1&-1&1&-1
\end{pmatrix},
\qquad
T=\operatorname{diag}(1,2,3,5),
\qquad
C=(U\mid TU).
\]
Define the column of four quadrics by
\[
(q_0,q_1,q_2,q_3)^{\mathsf t}
=
C(x_0^2,\ldots,x_7^2)^{\mathsf t},
\qquad
Y=V(q_0,q_1,q_2,q_3)\subset\mathbb P^7.
\]
The two linear substitutions are
\[
\begin{aligned}
A(x)&=(-x_1,x_0,-x_3,x_2,x_5,x_4,x_7,x_6),\\
B(x)&=(x_2,-x_3,x_0,x_1,x_6,-x_7,x_4,x_5).
\end{aligned}
\]
They generate a group \(\Gamma\subset\mathrm{GL}_8(\mathbb Q)\) of order \(64\), with scalar subgroup \(\{\pm I\}\). In GAP's small-group notation,
\[
\Gamma\simeq\mathrm{SmallGroup}(64,23),
\qquad
G=\Gamma/\{\pm I\}\simeq\mathrm{SmallGroup}(32,2).
\]
The quadrics transform by
\[
(q_j(Ax))_j=\operatorname{diag}(1,-1,1,-1)(q_j(x))_j,
\quad
(q_j(Bx))_j=\operatorname{diag}(1,-1,-1,1)(q_j(x))_j.
\]
Thus \(G\) acts on \(Y\).

These matrices occur as symmetry \(22\), with one-based indexing, of CICY \(7861\) in the [Constantin–Gray–Lukas quotient dataset](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/CicyQuotients/cicyquotients.m). The source classification is [Braun, *On Free Quotients of Complete Intersection Calabi–Yau Manifolds*](https://arxiv.org/abs/1003.3235), and the dataset accompanies [Constantin–Gray–Lukas, *Hodge Numbers for All CICY Quotients*](https://arxiv.org/abs/1607.01830). The order-\(32\) route is also consistent with the allowable groups in [Hua, *Classification of free actions on complete intersections of four quadrics*, v2](https://arxiv.org/abs/0707.4339v2). Here the explicit checks below establish the required action at the stated parameter.

## Geometry certificate

The [Sage script](rank-one-quotient-geometry.sage) performs all computations over \(\mathbb Q\) or \(\mathbb Q(\zeta_8)\).

*    It verifies \(|\Gamma|=64\), the two small-group identifiers, and the scalar kernel \(\{\pm I\}\).
*    It verifies the displayed transformation of the quadrics.
*    It verifies that all \(\binom84=70\) maximal minors of \(C\) are nonzero.
*    For each of the \(31\) nonidentity projective group elements, it restricts the four quadrics to every eigenspace of a lift. All \(110\) restricted homogeneous ideals have Krull dimension zero.
*    It verifies that both coordinate generators have determinant \(1\), as do their actions on the four defining equations.

For the smoothness assertion, consider any projective solution of a diagonal system with an \(r\times8\) coefficient matrix whose maximal minors are all nonzero. A solution cannot have at most \(r\) nonzero coordinates, since the corresponding columns are independent. Its nonzero coordinate support therefore contains at least \(r+1\) columns, and the Jacobian has rank \(r\). Applied with \(r=4\), this proves that \(Y\) is smooth. The system has the expected dimension because the four square variables \(x_0^2,\ldots,x_3^2\) can be eliminated; equivalently, its homogeneous coordinate ring is finite free over \(\mathbb C[x_4,\ldots,x_7]\).

A projective fixed point of a matrix lies in a projectivized eigenspace. A homogeneous ideal of dimension zero has only the affine origin in its zero set over the algebraic closure. Hence the eigenspace checks prove that the \(G\)-action on \(Y\) is free.

The complete-intersection residue three-form transforms by the determinant of the coordinate substitution divided by the determinant of its action on the equations. Both ratios equal \(1\). Therefore the quotient
\[
\pi:Y\longrightarrow X=Y/G
\]
is finite étale of degree \(32\), \(X\) is smooth, and \(K_X\simeq\mathcal O_X\). The vanishing of \(h^1(\mathcal O_X)\) and \(h^2(\mathcal O_X)\) follows by taking invariants in the corresponding vanishing on \(Y\).

## Polarization and Hodge number

Write \(h=c_1(\mathcal O_Y(1))\). The standard \(\Gamma\)-linearization of \(\mathcal O_Y(2)\) has trivial action by the central scalar \(-I\). It therefore gives a \(G\)-linearization. Since \(G\) acts freely, this line bundle descends to an ample line bundle \(L\) on \(X\), with
\[
\pi^*L\simeq\mathcal O_Y(2).
\]
For a \((2,2,2,2)\) complete intersection,
\[
h^3=16,\qquad c_2(Y)=4h^2,\qquad e(Y)=-128.
\]
Consequently
\[
L^3=\frac{(2h)^3}{32}=4,
\qquad
c_2(X)\cdot L=\frac{c_2(Y)\cdot2h}{32}=4.
\]
Kodaira vanishing and threefold Riemann–Roch give, for \(k>0\),
\[
h^0(X,kL)=\chi(X,kL)
=\frac{4k^3}{6}+\frac{4k}{12}
=\frac{2k^3+k}{3}.
\]
In particular,
\[
h^0(L)=1,\qquad h^0(2L)=6,\qquad h^0(3L)=19.
\]

The Lefschetz theorem gives \(h^{1,1}(Y)=1\), and its generator \(h\) is invariant. Thus \(h^{1,1}(X)=\rho(X)=1\). Moreover,
\[
e(X)=-128/32=-4=2(h^{1,1}(X)-h^{2,1}(X)),
\]
so \(h^{2,1}(X)=3\). The threefold is nonrigid. The primitive numerical ample class is \(L\): if \(L\) were divisible by an integer \(d>1\) modulo torsion, then the integer \(L^3=4\) would be divisible by \(d^3\).

Set \(H=3L\). Then
\[
H^3=108,\qquad c_2(X)\cdot H=12,
\qquad
h^0(X,mH)=18m^3+m\quad(m>0).
\]
The remaining assertion is that this particular third multiple is very ample.

## Base-point freeness

The invariant quadric
\[
f=x_4^2+x_5^2+x_6^2+x_7^2
\]
defines the unique divisor \(S\in|L|\) after descent. It is a nonzero section: its coefficient row is independent of the four rows of \(C\). The geometry script appends that row to \(C\) and verifies that all \(\binom85=56\) maximal minors of the resulting \(5\times8\) matrix are nonzero. The preceding diagonal Jacobian argument proves that
\[
\widetilde S=Y\cap V(f)
\]
is smooth. Its quotient \(S=\widetilde S/G\) is smooth as well.

Adjunction gives \(K_S=L|_S\), so \(K_S\) is ample and \(K_S^2=L^3=4\). The exact sequences for \(S\in|L|\), together with Kodaira and Serre duality on \(X\), give
\[
q(S)=0,\qquad p_g(S)=h^0(L)-1=0.
\]
By [Catanese–Franciosi–Hulek–Reid, *Embeddings of curves and surfaces*, Theorem 1.3(a), p. 187](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/059.pdf), \(3K_S\) is very ample: \(S\) is a canonical surface with \(K_S^2\ge3\) and \(q(S)=0\).

The restriction map
\[
H^0(X,3L)\longrightarrow H^0(S,3K_S)
\]
is surjective because \(H^1(X,2L)=0\). Thus \(3L\) has no base point on \(S\). Outside \(S\), the cube of its defining section is nonzero. Therefore \(H=3L\) is base-point free.

This step supplies base-point freeness only. The next step proves the stronger global embedding statement.

## Exact multiplication certificate

Let
\[
\mathcal A=\mathbb Z[1/2][x_0,\ldots,x_7]/(q_0,q_1,q_2,q_3).
\]
For an even degree \(2k\), the \(\Gamma\)-invariant part of \(\mathcal A_{2k}\otimes\mathbb C\) is \(H^0(X,kL)\). Here the coordinate ring of the complete intersection equals its full section ring in nonnegative degrees. In particular,
\[
R(X,H)_m=(\mathcal A_{6m}\otimes\mathbb C)^\Gamma.
\]

The [Python certificate](rank-one-quotient-calculation.py) uses a direct normal form, without a parameter-dependent Gröbner basis. Put \(y_j=x_{j+4}^2\). Since \(U^{\mathsf t}U=4I\), the equations give
\[
x_i^2=\sum_{j=0}^3 M_{ij}y_j
\quad(0\le i<4),
\qquad
M=-\frac14U^{\mathsf t}TU.
\]
Equivalently, adjoining the \(y_j\) presents \(\mathcal A\) by eight monic relations expressing the eight squares \(x_i^2\) as linear forms in the \(y_j\). The monomials
\[
x^\epsilon y^\gamma,\qquad
\epsilon\in\{0,1\}^8,\quad\gamma\in\mathbb Z_{\ge0}^4,
\]
form a free \(\mathbb Z[1/2]\)-basis. The degree is \(|\epsilon|+2|\gamma|\). Every normal-form coefficient therefore lies in \(\mathbb Z[1/2]\), and every finite graded piece is a free module.

The algorithm has four stages.

1. Enumerate the degree-six monomial orbits under the two signed permutations. An orbit with a sign-changing stabilizer has no invariant vector; every other orbit gives its signed orbit sum.
2. Reduce the \(58\) resulting invariant orbit sums to the preceding normal form and perform sparse Gaussian elimination over \(\mathbb F_{101}\). Their span has dimension \(19\).
3. Multiply this \(19\)-dimensional space successively by the spaces already obtained in section-ring degrees \(1,2,3\), reducing products to normal form at every step.
4. Compare the exact ranks with \(h^0(mH)=18m^3+m\).

The resulting ranks are
\[
\begin{array}{c|c|c}
m & \text{rank of products of degree-one sections} & h^0(mH)\\
\hline
2&146&146\\
3&489&489\\
4&1156&1156.
\end{array}
\]
These are exact finite-field ranks.

### Lift to characteristic zero

The reduction modulo \(101\) cannot create a false characteristic-zero surjectivity conclusion. Indeed, \(|\Gamma|=64\) is invertible in \(\mathbb Z[1/2]\). The Reynolds operator
\[
\frac1{64}\sum_{g\in\Gamma}g
\]
makes \(\mathcal A_d^\Gamma\) a direct summand of the free module \(\mathcal A_d\), and formation of invariants commutes with base change. Each finite graded invariant piece is therefore a finite projective, hence free, \(\mathbb Z[1/2]\)-module, with the same rank over \(\mathbb Q\) and \(\mathbb F_{101}\). In particular, the target ranks really are \(146,489,1156\) over both fields.

The invariant orbit sums span the ambient invariant polynomial space. Exactness of taking invariants also makes their reductions span the quotient invariant space. Thus the calculation uses the full degree-one source, and its iterative products are the images of the multiplication maps over the integral model. Full target rank modulo \(101\) forces a maximal minor of each integral multiplication matrix to be nonzero over \(\mathbb Q\). The maps are consequently surjective in characteristic zero. No smoothness or freeness assumption on the reduction modulo \(101\) is used.

The calculation proves surjectivity of
\[
\operatorname{Sym}^m H^0(X,H)\longrightarrow H^0(X,mH)
\quad\text{for }m=2,3,4.
\]

## Generation and embedding

Because \(H\) is base-point free on the threefold \(X\), four sufficiently general sections span a subspace \(W\subset H^0(X,H)\) with no common zero. Their Koszul complex, twisted by \((m+1)H\), is
\[
0\longrightarrow
\mathcal O_X((m-3)H)
\longrightarrow
\mathcal O_X((m-2)H)^{\oplus4}
\longrightarrow
\mathcal O_X((m-1)H)^{\oplus6}
\longrightarrow
\mathcal O_X(mH)^{\oplus4}
\longrightarrow
\mathcal O_X((m+1)H)
\longrightarrow0.
\]
For \(m\ge4\), all the displayed line bundles are positive multiples of the ample \(H\). Kodaira vanishing makes them acyclic in positive degree. Taking global sections is consequently exact, so
\[
W\otimes H^0(X,mH)\longrightarrow H^0(X,(m+1)H)
\]
is surjective for every \(m\ge4\).

Together with the three calculated degrees, this proves that \(R(X,H)\) is generated in degree one. Since \(H\) is ample, \(X\simeq\operatorname{Proj}R(X,H)\). Degree-one generation therefore makes the morphism defined by the complete linear system \(|H|\) a closed immersion. This proves very ampleness.

The full section ring of a line bundle on a smooth variety is normal. Thus the resulting embedding is projectively normal. Kodaira vanishing, Serre duality, and \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\) give
\[
H^1(X,kH)=H^2(X,kH)=0\qquad(k\in\mathbb Z).
\]
Hence the homogeneous coordinate ring is Cohen–Macaulay. Since \(K_X\simeq\mathcal O_X\), it is Gorenstein with \(a\)-invariant zero. Finally,
\[
1+\sum_{m\ge1}(18m^3+m)z^m
=
\frac{1+15z+76z^2+15z^3+z^4}{(1-z)^4},
\]
giving the stated Hilbert series.

## Reproduction

From the repository root, run:

~~~sh
sage research/calabi-yau-threefold-deformation-finiteness/work/rank-one-quotient-geometry.sage
uv run research/calabi-yau-threefold-deformation-finiteness/work/rank-one-quotient-calculation.py
~~~

The first script uses SageMath with GAP and Singular; the second uses only the Python standard library. The geometry script was run with SageMath 10.9. Its output was:

~~~text
GL group: order 64, GAP (64, 23); scalar kernel: {-I, I}; quotient: GAP (32, 2).
Quadric semi-invariance and section invariance: exact; both residue multipliers: 1.
Smooth Y: all 70 maximal 4 x 4 minors nonzero.
Smooth section S: all 56 maximal 5 x 5 minors nonzero.
Free action: all 110 eigenspaces of 31 nonidentity projective elements avoid Y.
PASS: the fixed parameter quotient and its invariant section are smooth; O_Y(2) descends and the holomorphic three-form is invariant.
~~~

The section-ring output was:

~~~text
Field: F_101
Ambient degree-6 invariant orbit sums: 58
Degree-6 quotient invariant dimension: 19
Products in section-ring degree 2: rank 146, expected 146
Products in section-ring degree 3: rank 489, expected 489
Products in section-ring degree 4: rank 1156, expected 1156
PASS: multiplication is surjective through section-ring degree 4.
~~~

## Scope

This gives an actual nonrigid, Picard-rank-one, arithmetically Gorenstein example with \(c_2H=12\). Thus neither nonrigidity nor Picard rank one forces that intersection number to be large.

It supplies one deformation type and one polarization degree. It does not produce an unbounded sequence of polarized degrees or deformation types, and it does not resolve the exploration's general deformation-finiteness question. The very ample class is \(H=3L\); the primitive ample class \(L\) itself has only one section.
