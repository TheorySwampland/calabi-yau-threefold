# Ideal-kernel production and Picard rank

Author: Lacia. Date: 2026-10-28. Status: scope deduction from a pinned geometric theorem and derived invariance; new deductions await independent review.

## Result

The retained common-point nodal ideal-kernel presentation cannot exist for any target threefold of Picard number one. This is an obstruction to the requested universal production mechanism, even if its parameter threefold is allowed to range over an unbounded collection.

The geometric exclusion on the parameter side is already proved in the pinned predecessor. The deduction here transports that exclusion to the original arbitrary source through a derived-invariant numerical rank. Thus completing the current special-point support bounds cannot, through this presentation alone, address the primitive Picard-one bottleneck.

The statement does not exclude curve-ideal equivalences with no common point. That is a different geometric production problem, and no bounded partner is presumed for it.

A separate direct obstruction addresses the universally available starting construction. The diagonal ideal gives an autoequivalence and point ideals on every \(X\), but one forward or inverse twist at any locally free spherical sheaf cannot turn those objects into shifted rank-one ideals with a genuine curve defect. A longer construction would have to leave the rank-one torsion-free sheaf sector or use different spherical objects.

The most direct geometric curve production also fails: when \(\operatorname{Pic}(X)=\mathbf Z[H]\), a curve-ideal equivalence cannot contain even one scheme-theoretic complete-intersection fiber. The full local complete-intersection parameter space is rational, whereas equivalence forces its three-dimensional Hilbert component to be birational to the Calabi–Yau parameter. On a quintic, its excess tangent dimension already gives a contradiction.

## Exact presentation

Let \(X,Y\) belong to the exact class in the [input problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). Suppose

\[
\mathcal Z\subset X\times Y,
\qquad f:\mathcal Z\longrightarrow Y,
\qquad
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{1}
\]

has the following properties:

* \(f\) is flat and its fibers \(C_y\subset X\) are connected reduced nodal curves.
* A general fiber is smooth.
* There is a point \(x_0\in X\) lying on every \(C_y\).

These conditions are weaker than the retained bounded-parameter setup: no codimension-two condition on the full gradient-minor scheme, no bound on its invariant \(b\), and no bounded family of \(Y\)'s is assumed here.

**Proposition.** Under (1),

\[
\boxed{\rho(X)=\rho(Y)\ge2.}
\tag{2}
\]

In particular, if \(\rho(X)=1\), every everywhere-nodal curve-ideal equivalence as in (1) satisfies

\[
\bigcap_{y\in Y}C_y=\varnothing.
\tag{3}
\]

## Derived transfer

For any smooth projective strict Calabi–Yau threefold \(V\), Hochschild–Kostant–Rosenberg gives

\[
HH_0(V)\simeq\bigoplus_{p=0}^3H^p(V,\Omega_V^p).
\tag{4}
\]

Hodge symmetry and duality yield

\[
\dim HH_0(V)=1+h^{1,1}(V)+h^{2,2}(V)+1
=2+2h^{1,1}(V).
\tag{5}
\]

Since \(H^2(V,\mathcal O_V)=0\), all of \(H^2(V,\mathbf C)\) is of type \((1,1)\). The Lefschetz \((1,1)\) theorem therefore gives \(\rho(V)=h^{1,1}(V)\). Torsion in integral cohomology does not affect this equality of ranks. Consequently

\[
\rho(V)=\frac{\dim HH_0(V)-2}{2}.
\tag{6}
\]

Fourier–Mukai equivalence preserves Hochschild homology as a graded vector space, so (6) proves \(\rho(X)=\rho(Y)\). The primary statements used are [Căldăraru, *The Mukai pairing—II*, §1.3, Theorem 4.1 and Corollary 4.2](https://people.math.wisc.edu/~caldararu/publications/Mukai2.pdf). Only graded vector-space invariance and HKR are needed; no uncorrected compatibility with cup products or the Mukai pairing is asserted.

## Pinned geometric input

At commit `8fd695b`, [*A common point forces a birational contraction*](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-curve-kernel-common-point.md), its main theorem and corollary, proves under exactly the geometric hypotheses above that

\[
L=s_{x_0}^*\omega_f
\]

is nef, big, semiample and **not ample** on \(Y\). The locus where the fixed source point is a node contains a curve on which \(L\) has degree zero. In particular, it proves the exclusion of a common point when \(\rho(Y)=1\). This geometric theorem, including its pending-review evidence status, is inherited rather than reproved here.

A nef-big divisor on a projective Picard-one variety is ample: its numerical class is a positive real multiple of an ample class. Therefore \(\rho(Y)\ge2\). Combined with the derived transfer, this proves (2) and (3).

The stronger codimension-two package used by [source point object](source-point-object.md) gives \(L^3=2b>0\), \(L|_B\simeq\mathcal O_B\), and the later bound \(1\le b\le49\). None of those stronger numerical conclusions is needed for the exclusion. Improving bounds on the transposed special objects therefore cannot remove it.

## Persistence under replacement

Every smooth quintic \(X\subset\mathbf P^4\) is a member of the target class and has \(\operatorname{Pic}(X)\simeq\mathbf Z\) by integral Lefschetz. Thus it is an actual compact example for which the common-point presentation (1) does not exist, for any smooth strict Calabi–Yau parameter \(Y\).

The obstruction also survives the following changes within the target class:

* A smooth projective deformation preserves \(b_2\), hence preserves \(\rho\) because \(H^{2,0}=0\) throughout the class.
* Replacing the threefold by any Fourier–Mukai equivalent smooth strict Calabi–Yau threefold preserves \(\rho\) by (6).
* A birational replacement by a smooth projective Calabi–Yau minimal model preserves the divisor rank, since the birational map is an isomorphism in codimension one.

Any finite chain of these operations starting in Picard rank one therefore remains excluded. The claim does not cover singular transitions, which are not the problem's smooth deformation relation, or arbitrary finite covers, whose Picard rank can change.

## The universal diagonal and one twist

Every target \(X\) has a universal ideal-kernel autoequivalence, but its incidence is zero-dimensional. Since \(\mathcal O_X\) is spherical, the diagonal ideal sequence gives

\[
\Phi_{I_\Delta}=T_{\mathcal O_X}[-1],
\qquad
\Phi_{I_\Delta}(\mathcal O_p)=I_p.
\tag{7}
\]

Here \(T\) is the spherical twist: applying the ideal sequence to an object gives the evaluation triangle \(\Phi_{I_\Delta}(F)\to R\Gamma(F)\otimes\mathcal O_X\to F\). This is an actual construction on every \(X\). Its parameter space is \(X\) itself, and its fibers are point ideals rather than the curve ideals required by (1).

**One-twist proposition.** Let \(E=I_p\otimes L\) for a line bundle \(L\) on a smooth projective Calabi–Yau threefold, and let \(S\) be a locally free spherical sheaf of positive rank. Neither \(T_S(E)\) nor \(T_S^{-1}(E)\) is a shift of a rank-one torsion-free sheaf \(J\) whose quotient \(J^{**}/J\) has nonempty one-dimensional support. More precisely, if a non-locally-free rank-one sheaf shift occurs, its only possibility is \(E\) in degree zero.

**Proof.** Put \(A_i=\operatorname{Ext}^i(S,E)\), and let \(F=T_S(E)\). The defining triangle gives

\[
0\to\mathcal H^{-1}F\to S\otimes A_0\to E
\to\mathcal H^0F\to S\otimes A_1\to0,
\qquad
\mathcal H^iF=S\otimes A_{i+1}\quad(i=1,2).
\tag{8}
\]

All other cohomology sheaves vanish. Thus a non-locally-free sheaf shift can occur only in degree \(-1\) or zero. If \(F=J\) is a rank-one torsion-free sheaf, (8) becomes

\[
0\to S^{\oplus a}\to E\to J\to S^{\oplus b}\to0.
\tag{9}
\]

Ranks give \(a=b\). If \(a>0\), the injection into rank-one \(E\) forces \(a\operatorname{rank}S=1\). The rank-zero quotient \(E/S^{\oplus a}\) is torsion and injects into torsion-free \(J\), so it vanishes. This would make \(E\) locally free, a contradiction. Hence \(a=b=0\) and \(J\simeq E\).

If the sole sheaf is in degree \(-1\), (8) instead gives

\[
0\to J\to S^{\oplus a}\to E\to0,
\qquad a\operatorname{rank}S=2.
\tag{10}
\]

At \(p\), this would be a surjection \(R^2\to\mathfrak m_p\), where \(R=\mathcal O_{X,p}\) is regular of dimension three. Such a surjection is impossible because \(\mathfrak m_p/\mathfrak m_p^2\) has dimension three.

For the inverse, set \(B_i=\operatorname{Ext}^i(E,S)^\vee\) and \(F'=T_S^{-1}(E)\). The inverse evaluation triangle gives

\[
\mathcal H^{-2}F'=S\otimes B_3,
\qquad \mathcal H^{-1}F'=S\otimes B_2,
\]

\[
0\to S\otimes B_1\to\mathcal H^0F'\to E
\to S\otimes B_0\to\mathcal H^1F'\to0.
\tag{11}
\]

Only degrees zero and one can contain a non-locally-free sheaf. In degree zero, the exact sequence is

\[
0\to S^{\oplus a}\to J\to E\to S^{\oplus b}\to0,
\qquad a=b.
\tag{12}
\]

If \(a>0\), the surjection from rank-one \(E\) forces \(b\operatorname{rank}S=1\). Its kernel is rank zero and lies in torsion-free \(E\), hence vanishes. This would make \(E\) locally free. Otherwise \(J\simeq E\). In degree one, the sequence is

\[
0\to E\to S^{\oplus b}\to J\to0,
\qquad b\operatorname{rank}S=2.
\tag{13}
\]

At \(p\), one has \(\operatorname{depth}\mathfrak m_p=1\) and \(\operatorname{depth}R^2=3\). The depth lemma applied to (13) gives \(\operatorname{depth}J_p=0\), whereas a torsion-free module over the positive-dimensional regular local domain has positive depth. This is the last contradiction. ∎

The twist and inverse triangles are [Seidel–Thomas, arXiv:math/0001043v2](https://arxiv.org/pdf/math/0001043v2), equation (1.1), Definition 2.7 and Proposition 2.10; Theorem 1.2 supplies the autoequivalence. The rank, generator and depth argument above is direct. It uses neither a common point nor nodality, and final tensoring by a line bundle preserves it.

On a strict Calabi–Yau threefold, every object obtained from \(I_p\) by autoequivalences has self-\(\operatorname{Ext}^1\) of dimension three, whereas a line bundle has self-\(\operatorname{Ext}^1=H^1(\mathcal O_X)=0\). Thus a locally free rank-one sheaf cannot be an intermediate output either. Consequently a word of locally free spherical twists, shifts and line-bundle tensors that starts from (7) and stays in shifted rank-one torsion-free sheaves cannot produce the required curve ideals. This does not exclude words with intermediate higher-rank sheaves or genuine complexes, twists at non-locally-free spherical objects, or unrelated ideal-kernel equivalences.

## Complete-intersection production

**Proposition.** Let \(X,Y\) be smooth strict projective Calabi–Yau threefolds, with \(\operatorname{Pic}(X)=\mathbf Z[H]\) and \(H\) ample. Suppose \(\mathcal Z\to Y\) is a flat family of curves and \(\Phi_{I_{\mathcal Z}}:D^b(Y)\to D^b(X)\) is an equivalence. Then no fiber \(C_y\) is a scheme-theoretic complete intersection

\[
C_y=D_a\cap D_b,
\qquad D_a\in|aH|,\quad D_b\in|bH|,
\qquad a,b>0.
\tag{14}
\]

Nodality and a common point are unnecessary for this proposition. The complete intersection in (14) is understood scheme-theoretically, so its equations form a regular sequence.

**Proof.** For every integer \(k\), strictness, Kodaira vanishing and Serre duality give

\[
H^1(X,\mathcal O_X(kH))=H^2(X,\mathcal O_X(kH))=0.
\tag{15}
\]

Write \(s_k=h^0(X,kH)\) for \(k>0\), and assume \(a\le b\). The Koszul resolution of (14) shows

\[
H^1(X,I_C(aH))=H^1(X,I_C(bH))=0.
\tag{16}
\]

Thus the infinitesimal motion of the two defining sections surjects onto

\[
H^0(C,N_{C/X})
=H^0(C,\mathcal O_C(aH))\oplus H^0(C,\mathcal O_C(bH)).
\tag{17}
\]

The same resolution gives its dimension exactly:

\[
h^0(N_{C/X})=
\begin{cases}
2(s_a-2),&a=b,\\
s_a+s_b-s_{b-a}-2,&a<b.
\end{cases}
\tag{18}
\]

For equal degrees, complete intersections are parameterized by the open regular-sequence locus in \(\operatorname{Gr}(2,H^0(X,aH))\). For \(a<b\), their parameter is the corresponding open locus in the bundle \(\mathbf P(Q)\) of lines in \(Q\) over \(\mathbf P(H^0(X,aH))\), where

\[
0\to\mathcal O(-1)\otimes H^0(X,(b-a)H)
\longrightarrow H^0(X,bH)\otimes\mathcal O
\longrightarrow Q\to0.
\tag{19}
\]

Multiplication by a nonzero degree-\(a\) section is injective, so \(Q\) is a vector bundle. Both parameter spaces are smooth and rational, of the dimension in (18). They distinguish their complete-intersection subschemes: if \(a<b\), the degree-\(a\) equation is determined up to scalar, and the degree-\(b\) equation is determined modulo its multiples. For \(a=b\), the two-dimensional equation space is determined.

The resulting map to the Hilbert scheme is therefore injective on geometric points. Its differential is an isomorphism by (16)–(18). The Hilbert tangent space at \([C]\) has dimension (18), and the parameter image already has that dimension, so the Hilbert scheme is smooth there. The map is an open immersion onto a nonempty open subset of a rational irreducible Hilbert component.

On the other hand, the actual equivalence gives the Kodaira–Spencer isomorphism

\[
T_yY\simeq\operatorname{Ext}^1_X(I_C,I_C).
\tag{20}
\]

Since \(C\) has codimension two, \(\operatorname{Hom}(I_C,I_C)\to\operatorname{Hom}(I_C,\mathcal O_X)\) is the isomorphism \(\mathbf C\to\mathbf C\). The ideal sequence therefore injects

\[
T_{[C]}\operatorname{Hilb}(X)
=\operatorname{Hom}(I_C,\mathcal O_C)
\hookrightarrow\operatorname{Ext}^1_X(I_C,I_C).
\tag{21}
\]

The differential of the given family followed by (21) is (20). Hence both maps are isomorphisms, the Hilbert component has dimension three, and the map from \(Y\) is an open immersion near \(y\). Equality of ideal sheaves identifies subschemes, so the point map is generically injective globally. Thus \(Y\) is birational to the same rational Hilbert component. A smooth projective rational threefold has no nonzero holomorphic three-form, contradicting \(K_Y\simeq\mathcal O_Y\). ∎

For a smooth quintic, \(s_k=(5k^3+25k)/6\). Formula (18) then gives

\[
h^0(N_{C/X})\ge6\quad(a=b),
\qquad
h^0(N_{C/X})\ge13\quad(a<b).
\tag{22}
\]

The second minimum occurs at \((a,b)=(1,2)\). Already the required tangent dimension three contradicts (22). Choosing only a three-dimensional subfamily of a larger complete-intersection system does not help: full faithfulness controls the entire \(\operatorname{Ext}^1\) space, not merely the number of chosen parameters.

This does not exclude curves defined by nonsplit vector bundles or other non-complete-intersection constructions. It excludes the scheme-theoretic complete-intersection production mechanism itself, without a degree cutoff.

## What remains eligible

For the Picard-one source, an actual nodal curve-ideal equivalence would have to use the no-common-point branch. The pinned [incidence theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-singular-curve-kernel-orthogonality.md) then makes general members disjoint and constructs their incidence divisor from the Hodge determinant. It does not bound that divisor's cube or manufacture the original curve family. These are retained conclusions, not a new bounded parameter theorem.

There is actual geometry in the broader curve-ideal category. [Borisov–Căldăraru, arXiv:math/0608404v3](https://arxiv.org/html/math/0608404v3), Introduction, §4 and §6, construct an ideal-curve equivalence between the Picard-one Pfaffian and Grassmannian Calabi–Yau threefolds. Their §4 explicitly allows fibers that are not reduced or irreducible; the theorem proves flat one-dimensional fibers and equivalence, not the everywhere-reduced-nodal hypothesis used in (1). This example prevents interpreting the obstructions above as a prohibition on all curve-ideal kernels, while supplying no universal nodal production theorem for an arbitrary \(X\).

Alternatively, a proposed universal kernel could change one of the substantive hypotheses: for example, allow worse singular fibers, cease to be the ideal of a flat curve family, or use a different type of parameter object. Such a change requires new geometry. The current common-point contraction and special-object estimates cannot simply be transferred after that change.

There is no conclusion here that all curve-ideal Fourier–Mukai presentations are impossible, nor that the unrestricted deformation-finiteness statement is false. The precise conclusion is that the retained common-point presentation is structurally unavailable on an entire required sector of the original problem.
