# Collar extension and analytic metric obstruction

Batch-thirty-nine strengthening: [collar excision and determinant cohomology](collar-excision-and-determinant-cohomology.md) remove the entire exceptional locus and lift the nonzero localized product through H²(Y,G). Thus the actual null tangent line has nonvanishing degree-two cohomology and a nonzero numerical-dimension-one boundary determinant, without a Cartier or quotient assumption. The original collars and full global extension remain extra hypotheses.

Date: 2026-10-16. Status: new deductions with complete arguments below, pending independent review. The general endpoint and its radical rank remain unresolved.

## Setting and conclusion

Retain the accepted nef Lorentz cone on the Calabi–Yau endpoint. On a smooth crepant source \(X\), write \(D_X\) for the pullback of the distinguished nef class. Every class in the cone has cube zero, interior classes have nonzero square, and two distinct nonzero boundary classes \(\alpha_1,\alpha_2\) satisfy
\[
\alpha_1\alpha_2=\lambda D_X^2,\qquad \lambda>0.
\tag{1}
\]
Also retain the extra assumption that each of these two boundary classes has at least two smooth semipositive representatives. This assumption is not obtained from nonrigidity of positive currents.

The accepted collar construction gives pluriharmonic functions \(h_i\) on open sets \(N_i\), closed holomorphic one-forms
\[
\vartheta_i=2\partial h_i,
\]
and global smooth closed semipositive forms
\[
\beta_i=\chi_i(h_i)\,i\vartheta_i\wedge\overline{\vartheta_i},
\qquad [\beta_i]=t_i\alpha_i,\qquad t_i>0.
\tag{2}
\]
Here \(\chi_i\) is nonnegative and compactly supported in a regular interval of \(h_i\). The forms are extended by zero outside \(N_i\). Their support is compactly contained in \(N_i\). Set
\[
\Psi=\beta_1\wedge\beta_2,\qquad
[\Psi]=cD_X^2,\quad c=t_1t_2\lambda>0.
\tag{3}
\]
Thus \(\Psi\) has compact support in \(N_1\cap N_2\), and it is nonzero. Fix a nowhere-zero holomorphic three-form \(\Omega\) on \(X\). On the overlap define
\[
\iota_V\Omega=\vartheta_1\wedge\vartheta_2.
\tag{4}
\]
Where \(\Psi\ne0\), the vector field \(V\) is nonzero and its line is the common kernel of the collar forms.

There are two new conclusions.

* If this line distribution, on every component meeting the active support of \(\Psi\), extends to a saturated rank-one subsheaf \(\mathcal F\subset T_X\), then
  \[
  c_1(\mathcal F)\cdot D_X^2=0.
  \tag{5}
  \]
  Consequently such an extension is impossible in the accepted smooth form-free endpoint, where \(T_X\) is strictly \(D_X^2\)-stable. This rules out extension of the projective line distribution even after allowing a nontrivial normalizing line bundle; it does not just rule out extending the particular vector field \(V\).
* Under the same collar assumption, a single real-analytic semipositive representative of any interior class forces precisely such a global extension. Hence no interior class has such a representative in that smooth form-free case.

The second conclusion is a restriction on possible metric regularity. No argument here upgrades a smooth semipositive metric, a bounded potential, or a zero-Lelong-number current to a real-analytic semipositive metric. The strict-stability statement for the smooth form-free endpoint is an accepted input recorded in the [authoritative continuation state](continuation.md#authoritative-state).

## Localization detects the degree of an extended line

**Proposition 1.** Let \(X,\Omega,D_X,\beta_i,\Psi,V\) be as above. Suppose that a saturated rank-one subsheaf \(\mathcal F\subset T_X\) agrees with \(\mathbb CV\) on the open set where \(\Psi\ne0\). Then (5) holds.

**Proof.** On a smooth manifold, a saturated rank-one subsheaf of a vector bundle is reflexive, hence a line bundle. One way to see reflexivity is to write it as the intersection of its meromorphic generic line with \(T_X\): a section on the complement of a set of complex codimension at least two extends coefficientwise by Hartogs, and the generic-line relation persists. Write \(F\) for this line bundle and \(F\hookrightarrow T_X\) for the inclusion.

Only finitely many connected components of \(N_1\cap N_2\) meet the compact support of \(\Psi\). On a component where \(\Psi\) is not identically zero, the image of \(V\) in \(T_X/F\) vanishes on a nonempty open subset. Since \(T_X/F\) is torsion-free, it vanishes identically. Thus \(V\) is a holomorphic section \(s\) of \(F\) on that component. It is not identically zero there.

Choose any smooth Hermitian metric on \(F\). With a Poincaré–Lelong normalization of \(dd^c\),
\[
c_1(F)= [Z_s]-dd^c\log\|s\|^2,
\tag{6}
\]
where \(Z_s\) is the effective zero divisor of the section. Since \(\Psi\) is smooth, closed, and compactly supported in the overlap, the distributional exact term contributes zero:
\[
\int_X c_1(F)\wedge\Psi
=\sum\int_{Z_s}\Psi.
\tag{7}
\]
Components on which \(\Psi\) is identically zero contribute nothing.

At every point of \(Z_s\), the vector field \(V\), viewed in \(T_X\), is zero. Equation (4) then gives \(\vartheta_1\wedge\vartheta_2=0\), and equation (2) gives
\[
\Psi=0
\]
as a differential form at that point. Thus every term on the right-hand side of (7) is zero. Using (3) yields
\[
0=\int_X c_1(F)\wedge\Psi=c\,c_1(F)\cdot D_X^2,
\]
and \(c>0\) proves the proposition. \(\square\)

This calculation does not require that \(V\) be nowhere zero throughout the overlap, that its normalization extend globally, or that the line bundle \(F\) be trivial or torsion. Its zero divisor is automatically invisible to the localized positive product. No products of singular positive currents are taken.

The hypothesis concerns extension of the common line on the full active support. Extension from just one chosen connected component is insufficient for (7) unless one separately controls the other components; the total cohomology class \(cD_X^2\) belongs to the full product \(\Psi\).

## Real-analytic kernel continuation

The next lemma supplies an actual extension criterion.

**Lemma 2.** Let \(X\) be a connected complex manifold and let \(E\) be a holomorphic vector bundle. Suppose a real-analytic square bundle map \(A\), with domain \(E\), has generic corank one, has corank at least one everywhere, and its kernel is a holomorphic line distribution on one nonempty open subset of its maximal-rank locus. Then its generic kernel extends to a meromorphic section of \(\mathbb P(E)\), hence to a saturated rank-one coherent subsheaf of \(E\).

Here “real-analytic” means real-analytic in holomorphic local coordinates and local real-analytic frames of the target. The lemma applies in particular to the map \(T_X\to\overline{T_X}^{\,*}\) defined by a real-analytic \((1,1)\)-form of generic rank \(\dim X-1\).

**Proof.** Work in local frames. The columns of the adjugate matrix of \(A\) give real-analytic vectors spanning its kernel on the maximal-rank locus. Denote any such vector by
\[
a(z,\bar z)=(a_1,\ldots,a_m).
\]
Where its projective class is holomorphic, the identities
\[
a_j\,\frac{\partial a_k}{\partial\bar z_\ell}
-a_k\,\frac{\partial a_j}{\partial\bar z_\ell}=0
\tag{8}
\]
hold for every \(j,k,\ell\). These are identities of real-analytic functions, so they persist throughout a connected coordinate neighborhood.

The property expressed by (8) is independent of the choice of a nonzero kernel vector and of a holomorphic frame on the maximal-rank locus. That locus is dense, because a nonzero real-analytic minor cannot vanish on an open set of connected \(X\). Propagating through overlapping coordinate neighborhoods therefore makes (8) valid locally everywhere on \(X\), including neighborhoods of the rank-drop set. Equivalently, the set of points admitting a neighborhood with these identities is nonempty, open, and closed.

Near any point choose an adjugate column not identically zero and complexify its real-analytic coefficients:
\[
a(z,\bar z)\rightsquigarrow a(z,w),
\]
holomorphic in independent variables \(z,w\). Equation (8) becomes
\[
a_j\,\frac{\partial a_k}{\partial w_\ell}
-a_k\,\frac{\partial a_j}{\partial w_\ell}=0.
\tag{9}
\]
Indeed, the holomorphic complexifications vanish on the totally real diagonal \(w=\bar z\), hence identically.

Choose \(j\) for which \(a_j\not\equiv0\). The meromorphic ratios \(a_k/a_j\) have zero derivatives in every \(w\)-direction by (9). Choose a fixed nearby \(w_0\) such that \(a_j(z,w_0)\not\equiv0\). The ratios consequently agree with the meromorphic functions of \(z\) alone
\[
\frac{a_k(z,w_0)}{a_j(z,w_0)}.
\tag{10}
\]
For completeness, this agreement first holds where both denominators are nonzero and then holds identically after cross-multiplication. Thus the holomorphic vector \(a(z,w_0)\) defines a meromorphic projective line extending the original kernel. Different local choices agree on a dense open subset and hence agree meromorphically.

These local extensions glue to a meromorphic section of \(\mathbb P(E)\). Taking the saturation of its generic line inside \(E\) gives the claimed coherent subsheaf. \(\square\)

The lemma needs the real-analytic continuation identities, not merely smoothness. A smooth distribution can agree with a holomorphic one on an open subset without that condition propagating outside the subset.

## One analytic interior metric forces the forbidden extension

**Theorem 3.** In the collar setting (1)–(4), suppose an interior cone class \(B\) has a global real-analytic closed semipositive representative \(\Theta\). Then there is a saturated rank-one subsheaf \(\mathcal F\subset T_X\) agreeing with the common collar line on the entire active support of \(\Psi\), and
\[
c_1(\mathcal F)\cdot D_X^2=0.
\tag{11}
\]

**Proof.** The cone identities give
\[
B^3=0,\qquad B^2\cdot H>0
\]
for an ample class \(H\). Positivity of \(\Theta\) implies that its pointwise rank is at most two everywhere, since its nonnegative top wedge has zero integral. Its rank is two somewhere, since its square has positive mass against a Kähler form. Real-analyticity then makes the rank-two locus dense.

Also
\[
\int_X\Theta\wedge\Psi
=c\,B D_X^2=0.
\]
The integrand is nonnegative, so it vanishes pointwise. Where \(\Psi\ne0\), the two forms \(\vartheta_1,\vartheta_2\) are independent, and the vanishing says that the coefficient of \(\Theta\) in their common kernel direction is zero. Positivity annihilates the corresponding mixed coefficients as well. Hence
\[
\iota_V\Theta=\iota_{\overline V}\Theta=0
\tag{12}
\]
on the active set.

On its intersection with the dense rank-two locus, the kernel of \(\Theta\) is exactly \(\mathbb CV\). That line is holomorphic by (4), and the intersection contains a nonempty open set because \(\Psi\) is nonzero. Lemma 2 extends the generic kernel to a global saturated line \(\mathcal F\subset T_X\).

On every component meeting the active support, (12) and density show that \(\mathcal F\) agrees with \(\mathbb CV\) there. There is no need to analytically continue the particular vector field between different collar components. Proposition 1 now proves (11). \(\square\)

**Corollary 4.** Suppose \(X\) is the smooth form-free endpoint and use the accepted strict \(D_X^2\)-stability of \(T_X\). Under the two-boundary collar assumption, no interior cone class has a real-analytic semipositive representative.

Indeed, \(c_1(T_X)=0\), so strict stability gives
\[
c_1(\mathcal F)\cdot D_X^2<0
\]
for every saturated rank-one subsheaf. This contradicts (11).

In particular, it suffices to obtain one analytic semipositive interior metric to close this smooth subcase; a compatible analytic family representing the whole cone is unnecessary. Conversely, the collar construction together with strict stability shows that the existing smooth representatives must fail this analytic regularity. Smooth approximation by real-analytic potentials does not preserve the required semipositivity along a zero eigenvalue, so it does not furnish the missing metric.

## Canonical target and normal twist

Proposition 1 still gives a precise object when \(g:X\to Y\) is a crepant resolution of a singular canonical endpoint. If the collar line extends to \(\mathcal F\subset T_X\), restrict it to the isomorphism locus of \(g\), descend it there, and saturate its generic line in \(T_Y\). This gives a rank-one reflexive subsheaf \(\mathcal G\subset T_Y\).

The determinants upstairs and downstairs differ only by exceptional divisors. Since \(D_X=g^*D\), every such divisor has zero intersection with \(D_X^2\). Therefore (5) implies
\[
c_1(\mathcal G)\cdot D^2=0.
\tag{13}
\]
If \(\mathcal G\) is a line bundle \(L\), contraction with the trivializing volume form on \(Y_{\mathrm{reg}}\) gives a nonzero section
\[
H^0\!\left(Y,\Omega_Y^{[2]}\otimes L^{-1}\right)\ne0,
\qquad c_1(L)\cdot D^2=0.
\tag{14}
\]
The section extends reflexively across the singular locus. Thus any endpoint branch excluding such Cartier-null-twisted two-forms also excludes the global foliation extension. Local factoriality makes every rank-one reflexive sheaf invertible and removes this particular determinant issue.

For a merely \(\mathbb Q\)-factorial \(Y\), \(\mathcal G\) can be non-Cartier. Equation (13) is still obtained, but replacing it by (14) is not justified. Nor is strict \(D^2\)-stability of \(T_Y\) asserted here. These are exactly the determinant and singular-endpoint distinctions that must remain separate.

## Remaining bridge

This note gives two concrete routes out of the smooth form-free case under the existing collar assumption: global extension of the common projective line distribution, or a single real-analytic semipositive interior representative. The second forces the first, and localization turns the first into a degree-zero tangent subsheaf.

The endpoint presently supplies neither route. Zero Lelong numbers, bounded potentials, and smooth semipositivity do not imply the analytic identities used in Lemma 2. A meromorphic extension theorem would have to reach the whole projective line distribution on the active collar support; extending one component or just producing local normal characters is insufficient. The original assumption giving two smooth representatives in each boundary class remains unproved as well.
