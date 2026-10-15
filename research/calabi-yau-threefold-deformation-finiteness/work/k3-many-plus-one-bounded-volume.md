# Bounded volume in many-plus-one gluing

Date: 2026-10-16. Status: a complete bounded-volume branch theorem for actual sequential gluing with fixed bounded local data. The argument constructs compatible ample Cartier divisors on both blocks and applies the [bounded-volume gluing criterion](k3-bounded-volume-gluing.md). It does not bound the lifted volume in the remaining branch or settle general Calabi–Yau threefold finiteness.

## Statement

Work over \(\mathbf C\). Let \(V_1,V_2\) be smooth Picard-one Fano threefolds with smooth anticanonical K3 divisors. Form \(X_1\) by an ordered sequence of blowups of smooth curves on the successive strict transforms of the first K3, and form \(X_2\) by blowing up one smooth curve on the second K3. Identify the strict K3 divisors to obtain an actual projective simple-normal-crossing central fiber

\[
Z=X_1\cup_S X_2.
\tag{1}
\]

Assume normal matching and \(K_{X_i}+S_i\sim0\). Use total-transform exceptional classes on the first block. On the common K3 write

\[
J=-K_{V_1}|_S,\qquad
H=-K_{V_2}|_S,\qquad
n=J-\sum_{j=1}^{m}C_j=C-H,\qquad n^2<0.
\tag{2}
\]

Suppose the first restriction classes \(J,C_1,\ldots,C_m\) are independent. Fix their local Gram matrix, the opposite local Gram matrix of \(H,C\), the Fano deformation families, and the ordered blowup format. More generally, allow a finite collection of such data. All constants below are uniform on this collection; no mixed intersection such as \(JH\) is fixed or bounded.

Actual projectivity makes \(H\) lift to a unique ample rational divisor \(T\) on \(X_1\). For every fixed real number \(V\), the subcollection satisfying

\[
T^3\le V
\tag{3}
\]

has only finitely many smooth projective Calabi–Yau deformation classes among its smoothings.

The conclusion applies in particular to the many-plus-one format in the [higher-rank entry note](k3-higher-rank-gluing-entry.md). Under its strict Picard-one smoothing hypothesis and

\[
\left(\sum_{j=1}^{m}C_j\right)^2\le0,
\qquad C^2\le0,
\tag{4}
\]

the [nonpositive center-sum theorem](k3-nonpositive-center-sum.md) supplies the required finite collection of local data and restriction independence. Here \(m\) may exceed two.

## Uniform local constant

It suffices to work with one fixed local tuple. Set

\[
\Delta=\det\operatorname{Gram}(J,C_1,\ldots,C_m),
\qquad N=|\Delta|.
\tag{5}
\]

The Gram form is nondegenerate because the restriction span contains the ample class \(J\). If an integral K3 class belongs to this rational span, its coordinates have denominator dividing \(N\), by the adjugate formula. Its lift therefore becomes Cartier after multiplication by \(N\).

The opposite blocks, with their marked polarizations and centers, belong to finitely many finite-type families. Indeed, the smooth Fano deformation families are finite in number, and the fixed anticanonical degree and genus of the smooth center fix its Hilbert polynomial after a fixed very ample multiple of the Fano polarization. Take the appropriate locally closed loci of the relative Hilbert schemes.

Write \(P=\pi_2^*(-K_{V_2})\), and let \(E\) be the exceptional divisor of \(X_2\to V_2\). There is one integer \(k\ge2\), depending only on these bounded local families, such that

\[
kP-E\quad\text{is ample on every opposite block.}
\tag{6}
\]

For completeness, on a family of blowups the line bundle \(\mathcal O(-E)\) is relatively ample for the blowup morphism, while the marked Fano polarization is relatively ample over the parameter space. The composition property for relative ampleness makes \(kP-E\) relatively ample for sufficiently large \(k\). A finite cover of the finite-type parameter spaces gives a single such integer. This construction uses only the opposite Fano and center data, so it remains uniform when the gluing map and all mixed degrees vary.

## Ample lift

Choose any ample line bundle on the projective central fiber, with restrictions \(L_1,L_2\). Since the second block has Picard rank two, write

\[
L_2=\alpha P-\beta E,
\qquad \alpha>0,\quad\beta>0.
\tag{7}
\]

The positivity of \(\beta\) follows by intersecting an exceptional fiber. The positivity of \(\alpha\) follows by intersecting the strict transform of a complete-intersection curve on \(V_2\) disjoint from the center. If \(\alpha\le\beta\), then

\[
\beta S_2=L_2+(\beta-\alpha)P
\tag{8}
\]

would be ample. This contradicts \(S_2^3=n^2<0\). Thus \(\alpha>\beta\). On \(S\), the common ample restriction is

\[
L_1|_S=L_2|_S
=(\alpha-\beta)H-\beta n.
\tag{9}
\]

It follows that \(H\) belongs to the first restriction span. Let \(T\) be its unique rational lift, and put

\[
A=\frac{L_1}{\alpha-\beta},
\qquad r=\frac{\beta}{\alpha-\beta}>0.
\]

Restriction injectivity gives

\[
T=A+rS_1,
\qquad T|_S=H,
\qquad NT\text{ Cartier}.
\tag{10}
\]

The divisor \(T\) is ample. Choose \(0<\varepsilon<1\) so that \(H-\varepsilon A|_S\) is ample on \(S\). On curves in \(S\), this is the restriction of \(T-\varepsilon A\); on every other curve, the expression \((1-\varepsilon)A+rS_1\) is nonnegative because \(S_1\) is effective. Hence \(T-\varepsilon A\) is nef, and \(T\) is the sum of a nef divisor and the ample divisor \(\varepsilon A\).

## Compatible Cartier polarization

For a smooth projective threefold and an ample Cartier divisor \(B\), the cone theorem's length bound \(-K\Gamma\le6\) on a negative extremal rational curve implies that \(K+6B\) is nef: one has \(B\Gamma\ge1\), and the assertion is immediate on the \(K\)-nonnegative part of the cone. Apply this with \(B=NT\). Since \(K_{X_1}=-S_1\),

\[
6NT-S_1\quad\text{is nef.}
\tag{11}
\]

Choose the fixed integer

\[
M=N(k+7),
\qquad
A_1=MT-S_1,
\qquad
A_2=(M+1)P-E.
\tag{12}
\]

Both divisors are Cartier. They are ample because

\[
\begin{aligned}
A_1&=(M-6N)T+(6NT-S_1),\\
A_2&=(kP-E)+(M+1-k)P,
\end{aligned}
\tag{13}
\]

with positive ample first summands and nef remaining summands. Their restrictions agree:

\[
A_1|_S=MH-n
=(M+1)H-C=A_2|_S.
\tag{14}
\]

The displayed numerical equality is an equality of line bundles because a K3 surface has \(\operatorname{Pic}^0=0\) and torsion-free Picard group. Thus \(A_1,A_2\) glue to an ample line bundle on \(Z\). Neither the common denominator nor the choice of \(M\) depends on the original ample line bundle used in (7), on the gluing map, or on mixed degrees.

## Volume and smoothing

The following integers are fixed by the opposite local data:

\[
g=H^2,
\qquad e=HC,
\qquad c=C^2,
\qquad B=Hn=e-g,
\qquad q=n^2=c-2e+g.
\tag{15}
\]

On the first block, \(T^2S_1=g\), \(TS_1^2=B\), and \(S_1^3=q\). On the second block, the usual smooth-curve blowup intersections are \(P^3=g\), \(P^2E=0\), \(PE^2=-e\), and \(E^3=-e-c\). Consequently

\[
\begin{aligned}
A_1^3&=M^3T^3-3M^2g+3MB-q,\\
A_2^3&=(M+1)^3g-3(M+1)e+e+c.
\end{aligned}
\tag{16}
\]

Under (3), their sum has a uniform upper bound. The [bounded-volume gluing criterion](k3-bounded-volume-gluing.md) therefore applies with denominator one and bounds these actual central fibers. Its smoothing conclusion applies as well: smooth Fano threefolds have \(H^2(\mathcal O)=0\), smooth-curve blowups preserve this vanishing, and the normalization sequence with \(H^1(\mathcal O_S)=0\) gives \(H^2(\mathcal O_Z)=0\). The glued ample line bundle extends to every sufficiently small smoothing, giving the asserted finite set of smooth projective deformation classes.

Taking the finite union over the local tuples proves the stated uniform version. In particular, any hypothetical sequence of pairwise distinct smoothing deformation classes in this format admits a subsequence with

\[
T_i^3\longrightarrow+\infty.
\tag{17}
\]

Thus the bounded-volume phenomenon in the [higher-rank numerical model](k3-higher-rank-bounded-volume-model.md) does not itself obstruct deformation finiteness for actual many-plus-one central fibers. The remaining geometric problem is precisely the branch with unbounded ample-lift volume; controlling its negative normal class through a terminal minimal-model program still requires further arguments.

## Thirty-fifth-batch continuation

The [nonpositive-center theorem](k3-many-plus-one-nonpositive-finiteness.md) now closes the complementary unbounded-lift-volume branch when the reduced first center sum satisfies \(A^2\le0\), the normal has \(n^2<0\), and the stated restriction classes are independent. Fixed bounded local data are retained. A fixed-fiber argument preserves the actual first ample lifts and the opposite numerical square bound; the section filtration produces pseudoeffective \(-n\). The [root-mass theorem](k3-nef-part-root-mass.md) contradicts the bound \(t\le27/4<7\). In particular, the specified actual strict Picard-one many-plus-one format with both center sums of nonpositive square is deformation finite. This does not construct such a degeneration for an arbitrary Calabi–Yau threefold.
