# Free selector bounded normalization module

Date: 2026-10-23. Status: new uniform presentation theorem for the normalization and section-generation defect, pending separate mathematical review. The argument uses the previously proved free-selector Hilbert bound and codimension-one normality. It does not bound the dimension of the original section space or the selected volume.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let \(L\) be a nef integral movable class of minimum positive volume, with

\[
V=L^3\ge730,\qquad c_2(X)L\ge2V,\qquad |L|\text{ free}.
\]

Put

\[
j=\frac{c_2(X)L-2V}{4},\qquad
\varepsilon=6-j\in\{0,\ldots,6\},\qquad
R=\bigoplus_{m\ge0}H^0(X,mL),\qquad B=\mathbf C[R_1],\qquad Q=R/B.
\tag{1}
\]

There are constants \(D_\varepsilon,K_\varepsilon,C_\varepsilon\), depending only on \(\varepsilon\), with the following properties.

* After choosing four general linear projection parameters \(S=\mathbf C[t_0,t_1,t_2,t_3]\subset B\), the module \(Q\) has at most \(14\varepsilon\) homogeneous \(S\)-generators, all in degrees two through four, and a presentation whose relation degree is at most \(D_\varepsilon\).
* The possible graded Hilbert series of \(Q\) belong to a finite set. Its Castelnuovo–Mumford regularity is at most \(K_\varepsilon\), and

    \[
    \boxed{\dim Q_m\le C_\varepsilon(m+1)\qquad(m\ge0).}
    \tag{2}
    \]

* The homogeneous coordinate ring \(B\) of the first image has regularity at most \(\max\{4,K_\varepsilon+1\}\). Its homogeneous ideal is generated in degree at most \(\max\{5,K_\varepsilon+2\}\).
* If \(Q\ne0\), its projective support is scheme-theoretically contained in a linear subspace of the original first-image projective space of dimension at most

    \[
    \boxed{1012\varepsilon^2-1.}
    \tag{3}
    \]

    The support is the locus of the normalization quotient, with its annihilator scheme structure. At \(\varepsilon=0\), \(Q=0\).

The constants in the first two assertions are not evaluated numerically. Since there are only seven values of \(\varepsilon\), one may replace them by absolute constants. These are bounds for the defect module. The normal, standard graded endpoint \(Q=0\) still permits an unbounded formal value of \(h^0(X,L)\).

## A small complement in the full section ring

The [free-selector theorem](free-endpoint-projective-normality.md#every-free-high-chern-row) gives

\[
\dim Q_m\le\varepsilon(m-1)^2\quad(m\ge2),\qquad Q_0=Q_1=0.
\tag{4}
\]

Its [divisorial normalization exclusion](free-endpoint-projective-normality.md#divisorial-normalization-is-excluded) makes the first image normal in codimension one. Thus \(\widetilde Q\) has support of dimension at most one.

The full ring \(R\) is Cohen–Macaulay and Gorenstein. The vanishing \(H^1(X,mL)=H^2(X,mL)=0\) for all integers \(m\), together with \(K_X\simeq\mathcal O_X\), supplies the same section-ring argument as in [the full section-algebra reduction](rank-one-section-algebra-lifting-gap.md). Since \(L\) is free, four general members have no common zero. They give a linear Noether normalization \(S\subset B\), and \(R\) is a finite free graded \(S\)-module.

Writing \(b=h^0(X,L)-4\), its free basis has degree distribution

\[
(1,b,b+4+\varepsilon,b,1)
\tag{5}
\]

in degrees zero through four. This follows either from Riemann–Roch or from the Hilbert series in the free-selector theorem. No degree-one generation of \(R\) is assumed.

Choose a homogeneous basis of \(R/S_+R\) adapted to the image of \(B\). Lift the basis vectors in that image to actual homogeneous elements of \(B\); extend them by homogeneous lifts of a basis of \(Q/S_+Q\). Graded Nakayama and freeness give a homogeneous decomposition

\[
R=F\oplus G,\qquad F\subset B,\qquad
G=S(-2)^{q_2}\oplus S(-3)^{q_3}\oplus S(-4)^{q_4}.
\tag{6}
\]

Here

\[
q_2\le\varepsilon,\qquad q_3\le4\varepsilon,\qquad
q_4\le9\varepsilon,\qquad
q:=q_2+q_3+q_4\le14\varepsilon.
\tag{7}
\]

Indeed these are the dimensions of the corresponding graded pieces of \(Q/S_+Q\), bounded by (4). Every basis element of \(F\) has degree at most four.

Let \(\pi:R\to G\) be the \(S\)-linear projection and put \(N=B\cap G=\pi(B)\). Then

\[
B=F\oplus N,\qquad Q\simeq G/N.
\tag{8}
\]

The growing free rank of \(R\) has been placed entirely in \(F\), which already lies in the degree-one subalgebra. Only the bounded-rank \(G\) contributes to the quotient.

## Multiplication on the small complement

For \(x\in R_1=B_1\), define

\[
A_x=\pi\circ m_x|_G:G\longrightarrow G,
\tag{9}
\]

a homogeneous \(S\)-linear map of degree one. With source basis degree \(d_j\) and target basis degree \(d_i\), its matrix entry has polynomial degree \(1+d_j-d_i\). Since \(d_i,d_j\in\{2,3,4\}\), every nonzero entry has degree at most three.

The vector space of all such matrices has dimension

\[
M(q_2,q_3,q_4)
=4(q_2^2+q_3^2+q_4^2)
 +11q_2q_3+20q_2q_4+11q_3q_4
\le1012\varepsilon^2.
\tag{10}
\]

The coefficients \(1,4,10,20\) are the dimensions of the degree-zero through degree-three pieces of the polynomial ring in four variables. For example, the two off-diagonal blocks connecting shifts two and three contribute \((10+1)q_2q_3\). A block from shift two to shift four has negative polynomial degree and is zero.

If \(A_x=0\), then \(xG\subset F\subset B\), so \(xQ=0\). Thus the kernel of

\[
R_1\longrightarrow\operatorname{Hom}^{1}_S(G,G),\qquad x\longmapsto A_x
\tag{11}
\]

annihilates \(Q\). Its codimension is at most (10). This proves the scheme-theoretic linear-space bound (3), not merely a set-theoretic containment.

For the presentation bound, let \(N_0\subset G\) be the \(S\)-submodule generated by

\[
\pi(xf),\qquad x\in R_1,\quad
f\text{ a chosen }S\text{-basis element of }F.
\tag{12}
\]

These vectors have total degree at most five. Since \(G\) starts in degree two, their polynomial coefficients again have degree at most three. The space containing all their homogeneous components has dimension

\[
\sum_{a=2}^{5}\dim G_a
=35q_2+15q_3+5q_4
\le140\varepsilon.
\tag{13}
\]

Therefore \(N_0\) is generated by at most \(140\varepsilon\) homogeneous vectors of total degree two through five. Similarly, the operators \(A_x\) may be replaced by a vector-space basis \(A_1,\ldots,A_k\), with \(k\le1012\varepsilon^2\).

The exact description needed below is

\[
\boxed{
N=\sum_{\ell\ge0}
  \sum_{i_1,\ldots,i_\ell}
  A_{i_1}\cdots A_{i_\ell}N_0.
}
\tag{14}
\]

To prove it, note first that \(N\) contains \(N_0\) and is stable under every \(A_x\), because \(xB\subset B\). Conversely, if \(N'\subset G\) contains \(N_0\) and is stable under every \(A_x\), then \(F\oplus N'\) is stable under multiplication by \(R_1\). It contains \(1\in F\), hence contains \(B=\mathbf C[R_1]\). Projecting gives \(N\subset N'\). This proves (14). The compressed matrices need not commute; commutativity is not used.

## Uniform termination before specialization

Fix the finitely many integers \(q_2,q_3,q_4,k\) and the numbers of starting vectors in each degree, within (7), (10), and (13). Introduce independent coefficient parameters for every allowed entry of the \(k\) matrices and every starting vector. Let \(T\) be their polynomial parameter ring and put

\[
S_T=T[t_0,t_1,t_2,t_3],\qquad
G_T=S_T(-2)^{q_2}\oplus S_T(-3)^{q_3}\oplus S_T(-4)^{q_4}.
\]

Define \(\mathcal N_a\subset G_T\) to be generated by the universal matrix words of length at most \(a\) applied to the universal starting vectors. The ascending chain

\[
\mathcal N_0\subset\mathcal N_1\subset\cdots
\tag{15}
\]

stabilizes because \(G_T\) is a finite module over the Noetherian ring \(S_T\). Let its stable index be \(a_0\). Every word of greater length is then an explicit \(S_T\)-linear combination of words of length at most \(a_0\).

These identities specialize under every assignment of the coefficient parameters. No generic-fibre assertion, flatness assumption, or division by a parameter is involved. Consequently every actual module \(N\) in this format is generated by words of length at most \(a_0\), hence by vectors of total degree at most \(5+a_0\).

There are only finitely many formats under the displayed bounds. Taking their maximum proves an integer \(D_\varepsilon\) such that

\[
N\text{ is generated in degrees at most }D_\varepsilon
\tag{16}
\]

for every actual free selector. The number of required generators is bounded as well, by the dimension of \(\bigoplus_{a\le D_\varepsilon}G_a\). This proves a bounded presentation; the earlier small generator count alone would not prove (16).

## Regularity and Hilbert consequence

For completeness, bounded presentation in a fixed polynomial ring gives finitely many possible graded initial modules. One can see this directly by applying a module Gröbner-basis algorithm over the fraction field of the coefficient parameter ring. After inverting finitely many leading coefficients, its reductions specialize correctly. Repeat on the finitely many irreducible components of the closed complement. Noetherian induction gives a finite collection of parameter strata and a finite list of initial modules.

The corresponding ideal statement is [Wibmer, *Gröbner Bases for Families of Affine or Projective Schemes*, arXiv:math/0608019v1, Theorem 11 and the paragraph following its proof](https://arxiv.org/pdf/math/0608019). The module version uses the same leading-coefficient and Buchberger argument; it can also be obtained by encoding a free module using square-zero auxiliary variables. The preceding paragraph states the required specialization step explicitly.

The finite list of initial modules gives finitely many Hilbert series. Gröbner degeneration bounds regularity by that of the initial module, so it also gives a common regularity bound \(K_\varepsilon\). Since \(S_+B\) and \(B_+\) have the same radical, the local cohomology used for regularity is unchanged when \(Q\) is regarded as a module over the full ambient polynomial ring. Thus this also bounds its ambient Castelnuovo–Mumford regularity.

The projective support of \(Q\) has dimension at most one, by the accepted codimension-one normality theorem. Hence \(Q\) has Krull dimension at most two as an \(S\)-module, including the possible finite-length part at the irrelevant ideal. Its Hilbert polynomial has degree at most one. Finitely many Hilbert series, with this dimension restriction, give a constant \(C_\varepsilon\) satisfying (2) in every degree, not only asymptotically.

In particular the weighted degree of the curve part of the normalization quotient, its Hilbert polynomial, and the degree after which its Hilbert function becomes polynomial are uniformly bounded. Together with (3), this confines the entire defect sheaf to bounded algebraic data in a projective space of bounded dimension. It does not bound the degree or dimension of the section space of the containing threefold.

## First-image equation degree

Let \(P=\operatorname{Sym}R_1\), with its usual standard grading. Both \(B\) and \(R\) are finite graded \(P\)-modules; the action on \(R\) need not generate it from \(1\). The full section ring is Cohen–Macaulay of dimension four and has \(a\)-invariant zero. Equivalently, its only nonzero local cohomology is in degree four, where the greatest internal degree is zero, by \(H^3(X,\mathcal O_X)=\mathbf C\) and nef-big vanishing in positive degree. Therefore

\[
\operatorname{reg}_P R=4.
\tag{17}
\]

The exact sequence \(0\to B\to R\to Q\to0\) gives

\[
\boxed{\operatorname{reg}B\le\max\{4,K_\varepsilon+1\}.}
\tag{18}
\]

Consequently, for the homogeneous ideal \(I_Y\subset P\) of the first image,

\[
\boxed{\operatorname{reg}I_Y\le\max\{5,K_\varepsilon+2\},}
\tag{19}
\]

and its minimal generator degrees satisfy the same bound. This controls equation degree uniformly even though the number of ambient variables is not bounded. The endpoint has the stronger already established quadratic-and-cubic generation statement.

## Remaining obstruction

The quotient \(R/B\) can no longer have arbitrarily complicated relations or arbitrarily high regularity while the free high-Chern hypotheses are retained. A proposed obstruction based on an unbounded normalization curve or a defect that first persists to arbitrarily high degree is therefore unavailable.

There is still no argument that the bounded module must vanish. At the endpoint \(\varepsilon=0\) it already vanishes, while the remaining standard Gorenstein numerator \((1,b,b+4,b,1)\) has no proved bound on \(b\). The next task is a geometric constraint on the normal threefold or its smooth crepant source, rather than a bound on the defect module alone.
