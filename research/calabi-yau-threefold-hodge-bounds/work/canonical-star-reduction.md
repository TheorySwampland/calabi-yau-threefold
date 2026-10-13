# Star reduction on a canonical model

Date: 2026-10-14. Status: new deduction, pending independent review.

## Result

The star reduction is not confined to smooth threefolds. Its geometric conclusion uses only the two-dimensional curve image of each incident prime, the surface Hodge index theorem, and the cubic change across a one-ray small flop. The integral degree classification in [normal star reduction](normal-star-reduction.md) is unnecessary for this extension.

Let \(Y\) be a projective \(\mathbf Q\)-factorial canonical threefold with \(K_Y\sim0\). Let \(q:Y\to W\) be an actual projective primitive small contraction. Suppose \(E_1,\ldots,E_p\), \(p\geq2\), are distinct primes, each the full exceptional locus of an actual primitive divisorial contraction to a curve, with distinct rays \(R_i\). Assume

\[
E_iS<0,\qquad
\overline{\operatorname{NE}}(Y,E_i)
=\operatorname{cone}(R_i,S),
\tag{1}
\]

where \(S\) is the ray of \(q\). The two-edge condition is explicit; no global rational-polyhedral hypothesis is imposed.

**Theorem.** The flop \(Y\dashrightarrow Y^+\) of \(q\) transforms the \(E_i\) into pairwise disjoint primes. For each transformed prime,

\[
\dim N_1(Y^+,E_i^+)=1,
\qquad
-E_i^+|_{E_i^+}\text{ is ample}.
\tag{2}
\]

There is an actual projective contraction

\[
g:Y^+\longrightarrow T
\]

with exceptional locus exactly \(\bigcup_iE_i^+\), contracting the primes to distinct points, such that

\[
\rho(T)=\rho(Y)-p.
\tag{3}
\]

The target is \(\mathbf Q\)-factorial and canonical, with \(K_T\sim0\). The contraction can be factored in any order into the \(p\) corresponding primitive divisorial contractions.

No normality, Gorenstein property, or del Pezzo degree is asserted for the primes themselves. The ample class in (2) is the restriction of the ambient \(\mathbf Q\)-Cartier divisor \(-E_i^+\), which suffices for the contraction construction.

If a nonzero nef class \(D\) is numerically trivial on every \(E_i\), then the flop and contraction preserve a descended nef class and its Hessian rank. In particular this applies automatically when

\[
\nu(D)=1,\qquad DS=0.
\tag{4}
\]

Thus an active small ray carrying at least two such primes admits a rank-decreasing reduction on a canonical model for every nef class of numerical dimension one, without an additional Chern hypothesis.

## Cubic change

The lower flop exists in this category. One chooses an effective rational divisor negative on the given small ray and applies the canonical threefold flop theorem; the construction and exact source are recorded in [canonical small-flop lifting](canonical-small-flop-lifting.md). The output remains projective, \(\mathbf Q\)-factorial and canonical, with trivial canonical class. The birational map identifies the divisor spaces by strict transform, and changes the sign of the relative curve ray.

Fix an integral positive generator \(\eta\) of the numerical ray \(S\), and use the same symbol for its evaluation functional on divisors. Under the dual identification, \(-\eta\) generates the new effective ray. There is a rational scalar \(\lambda\) with

\[
A^+B^+C^+=ABC-\lambda(A\eta)(B\eta)(C\eta).
\tag{5}
\]

Here (5) is needed only as an intersection identity. It does not assume smoothness or a Gromov–Witten interpretation of \(\lambda\).

To prove it, consider a common projective resolution of the flop. A divisor class \(L\) with \(L\eta=0\) is numerically pulled back from \(W\), because the contraction is primitive. For any other divisor, the difference between its two pullbacks is exceptional over the finite small-contraction image. The restriction of \(L\) to every such exceptional divisor is numerically trivial. Expanding the triple products therefore shows that their difference is zero whenever one argument is \(L\). A symmetric trilinear form vanishing whenever one argument lies in the hyperplane \(\eta^\perp\) is a scalar multiple of \(\eta^{\otimes3}\), proving (5). Cartier multiples and then numerical linearity justify the argument for all real classes.

## Incident form

Write

\[
a_i=-E_i\eta>0,
\]

and let \(f_i\) be any positive rational curve generator of \(R_i\). Then \(E_if_i<0\), whereas \(E_jf_i\geq0\) for \(j\neq i\), since the ruling curves sweep \(E_i\).

The three rays \(R_i,R_j,S\) are linearly independent. Otherwise three distinct extreme rays would lie in a pointed two-dimensional cone. Thus the two surface curve angles in (1) intersect precisely in \(S\). Every actual small curve lies in every \(E_i\), by \(E_iS<0\). Consequently, for \(i\neq j\),

\[
E_iE_j=m_{ij}\eta,
\qquad m_{ij}>0.
\tag{6}
\]

The intersections here are effective rational curve cycles; clear Cartier denominators if necessary. The coefficients need not be integers or equal for different pairs.

The ambient restriction image on \(E_i\) has dimension two, dual to its curve image. The surface Hodge index theorem, applied after normalization and resolution, makes its intersection form nondegenerate: the image contains an ample restriction of positive square, whose orthogonal complement is negative definite. Hence \(q_{E_i}(A,B)=E_iAB\) factors through the two independent functionals \(f_i,\eta\) and has rank two.

A supporting nef divisor for the actual contraction of \(R_i\) restricts to the pullback of a divisor on its centre curve. Its restricted square is zero, its value on \(f_i\) is zero, and its value on \(\eta\) is positive. Therefore the \(\eta\otimes\eta\) coefficient vanishes, and

\[
q_{E_i}
=A_i f_i\otimes f_i
+B_i(f_i\otimes\eta+\eta\otimes f_i).
\tag{7}
\]

Fix \(j\neq i\) and put \(b_{ij}=f_iE_j\). Evaluating (7) in the \(E_j\) argument and comparing with (6) gives

\[
A_i b_{ij}-B_i a_j=0,
\qquad
B_i b_{ij}=m_{ij}.
\tag{8}
\]

Since \(b_{ij}\geq0\) and \(m_{ij}>0\), these identities force

\[
b_{ij}>0,
\qquad B_i>0,
\qquad A_i=\frac{B_i^2a_j}{m_{ij}}>0.
\tag{9}
\]

This positive coefficient is the new input that makes the numerical-dimension-one conclusion automatic.

## Equality forced by the flop

Equations (5) and (7) give

\[
q_{E_i^+}
=A_i f_i\otimes f_i
+B_i(f_i\otimes\eta+\eta\otimes f_i)
+\lambda a_i\eta\otimes\eta.
\tag{10}
\]

The determinant on these independent coordinates is

\[
A_i\lambda a_i-B_i^2
=B_i^2\left(\frac{\lambda a_ia_j}{m_{ij}}-1\right).
\tag{11}
\]

An effective integral surface in a projective threefold cannot induce two positive directions on restricted Cartier divisor classes: normalize and resolve the surface, then apply the surface Hodge index theorem. As \(A_i>0\), equation (11) gives

\[
\lambda a_ia_j\leq m_{ij}.
\tag{12}
\]

On the other hand, (5)–(6) give

\[
E_i^+E_j^+=(m_{ij}-\lambda a_ia_j)\eta.
\tag{13}
\]

The left side is an effective intersection cycle. An ample class on \(Y^+\) pairs negatively with \(\eta\), so (13) gives the reverse inequality. Therefore

\[
\boxed{m_{ij}=\lambda a_i a_j\quad(i\neq j).}
\tag{14}
\]

In particular \(\lambda>0\), and every transformed pairwise intersection is zero. Distinct \(\mathbf Q\)-Cartier primes in a threefold cannot meet only in isolated points; if they meet, Cartier multiples have a nonzero effective curve intersection. Thus the transformed primes are pairwise disjoint.

Put \(\ell_i=f_i+(B_i/A_i)\eta\). Equation (10) becomes

\[
q_{E_i^+}=A_i\ell_i\otimes\ell_i.
\tag{15}
\]

As before, the ambient restriction image contains an ample class of positive square, so its intersection form is nondegenerate. The rank-one identity (15) therefore proves that this restriction image, and hence the ambient curve image, has dimension one.

Let \(L\) be a common supporting big nef class for the small contraction. Then

\[
L\eta=0,
\qquad Lf_i>0,
\qquad\ell_i(L)>0.
\]

For an ample class \(H\) on \(Y^+\), all \(H+tL\), \(t\geq0\), are ample. Equation (15) prevents \(\ell_i(H+tL)\) from being zero, and this affine function is positive for large \(t\). Thus \(\ell_i(H)>0\). Meanwhile

\[
\ell_i(E_i)=f_iE_i-(B_i/A_i)a_i<0.
\]

It follows that \((E_i^+)^2H<0\). The rank-one restriction image now makes \(-E_i^+|_{E_i^+}\) a positive multiple of \(H|_{E_i^+}\), proving its ampleness and (2).

## Actual quotient

Choose an ample Cartier divisor \(H\) on \(Y^+\). For each prime there is a unique rational \(c_i>0\) such that

\[
H|_{E_i^+}\equiv-c_iE_i^+|_{E_i^+}.
\]

The rational divisor

\[
M=H+\sum_i c_iE_i^+
\]

is nef and big. It vanishes on all curves in the selected primes, while on every curve outside their union it has positive intersection, since all the exceptional summands have nonnegative intersection there.

For sufficiently small rational \(\epsilon>0\), the canonical threefold and boundary \(\Delta=\epsilon\sum_i c_iE_i^+\) form a klt pair, and

\[
M-(K_{Y^+}+\Delta)\equiv(1-\epsilon)M+\epsilon H
\]

is ample. Basepoint-freeness gives the stated actual contraction. Contraction descent is supplied by [Fujino, Theorems 1.2 and 1.4(iii)–(iv)](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2).

The surface curve rays are independent, since their pairings with the selected primes form a diagonal matrix with strictly negative diagonal. Hence the relative Picard number is \(p\). The same construction for every subset gives factorization in any order. Connected fibres and disjointness give distinct image points.

To verify \(\mathbf Q\)-factoriality of \(T\), take any Weil divisor downstairs, whose strict transform on \(Y^+\) is \(\mathbf Q\)-Cartier. Adjust it by rational multiples of the \(E_i^+\) to have degree zero on each contracted ray. A Cartier multiple descends by the contraction theorem, and its pushforward makes the original Weil divisor \(\mathbf Q\)-Cartier. Finally, the compatible zero canonical divisors make the morphism crepant; resolving above the canonical \(Y^+\) shows that \(T\) is canonical with \(K_T\sim0\).

## Nef class of numerical dimension one

Suppose \(D\) is nef, \(DS=0\), and \(\nu(D)=1\). Since \(D^2\equiv0\), equation (7) gives

\[
0=D^2E_i=A_i(f_iD)^2.
\]

As \(A_i>0\), \(Df_i=0\). Together with \(D\eta=0\) and the two-edge condition, this proves

\[
D|_{E_i}\equiv0
\quad\text{for every }i.
\tag{16}
\]

More generally, assume (16) directly. The common-resolution argument makes the flop trivial for \(D\), preserves nefness, and makes \(D^+\) trivial on all transformed primes. Contraction descent then gives a nef class \(D_T\). The flop preserves \(q_D\), and the subsequent \(\mathbf Q\)-factorial divisorial contraction preserves its rank while decreasing nullity by \(p\), by [Hessian transport](chern-null-hessian-transport.md#birational-rank-formula). Numerical dimension is unchanged: all intersection tests may be pulled through the actual birational morphisms and the common-resolution pullback of \(D\).

For rational classes, choose common Cartier multiples. Global sections agree under the flop and under contraction descent, so noneffectivity of every positive multiple is preserved. Nothing in the argument assumes nef abundance.

## Iteration scope

If the starting canonical model admits a smooth projective crepant resolution, [canonical small-flop lifting](canonical-small-flop-lifting.md) supplies another such resolution after the flop, even when the small contraction passes through singular centres. Composing that resolution with the divisorial contraction supplies a smooth crepant resolution of \(T\). This retains the lower Picard number; no terminalization is substituted for the canonical iteration model.

Consequently one can repeat the reduction whenever an actual active small ray on the current model has at least two incident primes satisfying (1). In numerical dimension one, the chosen nef class automatically descends at each such step. Every step lowers the canonical Picard number by at least two, so this process cannot continue indefinitely. At a terminal stage for this particular reduction, every actual active small ray has at most one such incident prime.

This is a residual description, not a rank bound. It does not show that an available active small ray exists, that it has two incident divisorial primes, that the cone is finite polyhedral, or that the remaining small rays have bounded span. The canonical model may retain arbitrarily many small rays with zero or one incident prime. In numerical dimension two, (16) is an extra condition; the separate [Chern-null star selection](chern-null-star-selection.md) isolates its smooth degree-four residual.
