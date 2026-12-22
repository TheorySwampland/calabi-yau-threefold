# A bounded heart window for the whole point family

Date: 2026-10-28. Status: conditional boundedness criterion with complete arguments, awaiting independent review. The required uniform window has not been constructed.

## Result

Retain the actual ideal-kernel sector of the pinned [source-presentation theorem][source]: an equivalence

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad A_x=\Theta(\mathcal O_x),
\]

where \(\mathcal Z\to Y\) is the specified flat family of connected reduced nodal curves, smooth in general. The distinguished common point has \(1\le b\le49\). Consequently the parameter pairs admit finitely many bounding families with relative very ample \(H\), and the ordinary transposed curves have polynomials

\[
P_D(m)=dm-b,\qquad 1\le d\le K,
\tag{1}
\]

for a uniform \(K\). The actual point objects have the corresponding fixed polynomial

\[
P_{A_x}(m)=P_{\mathcal O_Y}(m)-dm+b.
\tag{2}
\]

Use normalized slope \(\mu_H(F)=H^2c_1(F)/(H^3\operatorname{rk}F)\), and let \(\operatorname{Coh}_H^\beta(Y)=\langle\mathcal F_\beta[1],\mathcal T_\beta\rangle\) be the first tilt of coherent sheaves. Here \(\mathcal F_\beta\) consists of torsion-free sheaves with maximal slope at most \(\beta\), and \(\mathcal T_\beta\) consists of torsion sheaves and sheaves whose torsion-free quotients have minimal slope greater than \(\beta\). These are the standard slope torsion pair and first tilt of [Bayer–Macrì–Toda, §3](https://www.maths.ed.ac.uk/~abayer/3folds.pdf).

**Theorem.** Suppose there is one \(B>0\) such that, for every source and every \(x\in X\), some real \(\beta_x\ge-B\) satisfies

\[
A_x\in\operatorname{Coh}_H^{\beta_x}(Y).
\tag{3}
\]

Then the entire collection of point objects \(A_x\), on the original bounded parameter families, is bounded. In particular, the source varieties meet only finitely many of the exact smooth projective deformation classes in the problem.

The number \(\beta_x\) may vary with the point. No semistability, common central charge, second tilt, or Bridgeland stability condition is required. The theorem reduces the missing whole-family generator bound to a bounded first-tilt window; it does not prove that window from equivalence or orthogonality alone.

The proof also gives a purely geometric sufficient condition. It is enough to bound \(H^2S_x\) at all noncommon divisorial fibers and \(H^2L_x\) at all common points, in the original parameter marking. Once these degrees are bounded, arbitrary residual curves, reducible or nonreduced divisorial supports, and all common-point complexes are controlled.

## Actual special-object structure

The inherited nonflat locus \(\Sigma\subset X\) has dimension at most one, with finite common-point subset \(F\). Outside \(\Sigma\), the objects are the bounded ideal sheaves in (1).

For \(x\in\Sigma\setminus F\), write \(S=S_x\) for the full effective Cartier divisorial fiber and \(C=C_x\) for its residual locally complete-intersection curve. The object is a sheaf in an exact sequence

\[
0\longrightarrow i_*T\longrightarrow A_x
\longrightarrow I_C(-S)\longrightarrow0,
\tag{4}
\]

where \(i:S\hookrightarrow Y\). The new local calculation in [the tangent-system note](source-point-object.md#the-torsion-line-and-its-nef-companion) supplies

\[
T=\omega_S\otimes\lambda^{-1},\qquad
\lambda=s_x^*\omega_{\mathcal Z/Y}\text{ nef on }S.
\tag{5}
\]

Its scope includes the full Cartier scheme \(S\), all its multiplicities, and residual components contained in \(S\). This is where the actual nodal kernel enters the boundedness proof; an arbitrary impure rank-one sheaf need not have (5).

At every \(x\in F\), the restricted Koszul complex has

\[
\mathcal H^{-1}(A_x)=L_x^{-1},\qquad
\mathcal H^0(A_x)=E_x,\qquad
\operatorname{rk}E_x=2,\quad\det E_x=L_x^{-1}.
\tag{6}
\]

The source gradients give an injection

\[
E_x\hookrightarrow T_x^*X\otimes\mathcal O_Y\simeq\mathcal O_Y^{\oplus3}.
\tag{7}
\]

Indeed the map is injective at the generic point of \(Y\): the general original curve is smooth, hence smooth at the common point \(x\). A generically injective map from a vector bundle has zero kernel on the integral \(Y\). Its maximal minors give a nonzero section of \(L_x\), so \(L_x\) is effective, including the possibility of a trivial line bundle. Neither a codimension-two gradient-degeneracy assumption nor a uniform count of common points is used in (6)–(7).

## The degree consequence of heart membership

For a noncommon object, (3) says that its sheaf \(A_x\) belongs to \(\mathcal T_{\beta_x}\). The latter category is closed under quotients. Its rank-one torsion-free quotient in (4) has slope \(-H^2S/H^3\). Therefore

\[
\frac{H^2S_x}{H^3}<-\beta_x\le B.
\tag{8}
\]

For a common object, (3) and (6) require \(L_x^{-1}\in\mathcal F_{\beta_x}\) and \(E_x\in\mathcal T_{\beta_x}\). Put \(a_x=H^2L_x/H^3\). The line bundle condition and the average slope of \(E_x\) give

\[
-\beta_x\le a_x<-2\beta_x\le2B.
\tag{9}
\]

In particular such a common object can lie in the unshifted first tilt only for \(\beta_x<0\). The bounded parameter families have bounded \(H^3\), so (8)–(9) give uniform integral degree bounds.

These are necessary numerical consequences of (3), not converse criteria for membership in the heart. In particular, knowing the average slope in (9) does not control every Harder–Narasimhan factor of \(E_x\).

## Nef line bundles on bounded Cartier surfaces

We need the following boundedness lemma, including nonreduced supports.

**Lemma.** Let \((Y,H)\) vary in a bounded collection of smooth polarized projective threefolds. Suppose \(S\subset Y\) is an effective Cartier divisor with \(H^2S\le R_0\), and \(\lambda\) is an invertible sheaf on \(S\), nef on every integral curve, with

\[
0\le H\lambda\le R_1.
\tag{10}
\]

Then the sheaves \(i_*\lambda\) form a bounded collection.

**Proof.** Effective Cartier divisors of bounded degree in these families are bounded. One may parameterize their integral reduced prime components by bounded-degree Chow families, then take finite sums with repetitions. The total number of summands is at most \(R_0\), since every prime component has positive integral \(H^2\)-degree. On a smooth ambient variety the cycle determines the Cartier divisor scheme, so no arbitrary ribbon or embedded thickening is introduced. Finite flat stratification gives bounding families for the divisors and their partial sums.

First let \(S\) be integral. On a resolution of its normalization, the pullback of \(H|_S\) is nef and big, and the pullback of \(\lambda\) is nef. The surface Hodge index theorem gives

\[
0\le\lambda^2\le\frac{(H\lambda)^2}{H^2S}\le R_1^2.
\tag{11}
\]

The family of \((Y,H,S)\) is bounded, so one integer \(q\) makes \(qH+S\) and \(qH-S\) ample on every relevant fiber. Since \(K_S=\mathcal O_S(K_Y+S)\) and \(K_Y\) is itself bounded in the ambient family, increasing \(q\) if needed gives

\[
|K_S\lambda|\le qH\lambda\le qR_1.
\tag{12}
\]

Riemann–Roch for the Cartier surface gives

\[
\chi(S,\lambda)=\chi(\mathcal O_S)+\frac{\lambda^2-K_S\lambda}{2}.
\tag{13}
\]

Equations (10)–(13) leave finitely many Hilbert polynomials of \(i_*\lambda\). This pure sheaf is Gieseker stable: a proper nonzero subsheaf has generic rank one on the integral \(S\), and its quotient has lower dimension, decreasing the reduced Hilbert polynomial. Simpson's boundedness of semistable sheaves with fixed Hilbert polynomial therefore bounds these sheaves relative to the bounded polarized ambient family; see [Simpson, Part I, §1, in particular the construction preceding Theorem 1.21][simpson]. Normality of \(S\) is unnecessary.

For a general effective Cartier \(S\), write \(S=S_1+\cdots+S_r\) with integral reduced Cartier prime divisors, repeated according to multiplicity. Nefness and (10) bound \(H\lambda|_{S_i}\) individually. The preceding integral argument bounds every \(\lambda|_{S_i}\). For a decomposition \(S=S_i+S'\), tensor the exact sequence

\[
0\longrightarrow\mathcal O_{S'}(-S_i)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_{S_i}\longrightarrow0
\tag{14}
\]

by the invertible sheaf \(\lambda\), then iterate. This gives a filtration of \(i_*\lambda\) of length at most \(R_0\), with factors of the form

\[
\lambda|_{S_i}\otimes\mathcal O_{S_i}(-D_i),
\tag{15}
\]

where \(D_i\) is one of the bounded partial sums. Thus every factor belongs to a bounded family. Twisting by a bounded line bundle and taking finitely many extensions preserve boundedness. For the latter assertion, stratify the parameter spaces of the two bounded families so relative Ext commutes with base change; the finite-type spaces of extension classes parameterize all middle terms. Applying this a bounded number of times proves the lemma. \(\square\)

The filtration is specific to a Cartier divisor on a smooth ambient threefold. It retains its prescribed scheme structure and therefore avoids treating bounded support degree as a general boundedness theorem for arbitrary nonreduced subschemes.

## All noncommon sheaves are bounded

Let \(\gamma\) be the numerical curve class of an ordinary transposed fiber. Its \(H\)-degree is \(d\le K\), and \(\operatorname{ch}_2(A_x)=-\gamma\). From (5) and the codimension-one Chern-character formula,

\[
\operatorname{ch}_2(i_*T)=\frac12S^2-i_*c_1(\lambda).
\]

Using (4) gives the exact identity

\[
\boxed{\quad
H\lambda+H C=H\gamma+HS^2.
\quad}
\tag{16}
\]

The support degree bound (8) places \(S\) in a bounded family, so \(HS^2\) is bounded as well. Both terms on the left of (16) are nonnegative: \(\lambda\) is nef and \(C\) is effective. Thus \(H\lambda\) is bounded. The lemma bounds \(i_*\lambda\), including reducible and nonreduced \(S\).

The torsion sheaf is recovered without choosing a Picard parameterization:

\[
i_*T\simeq\mathcal Ext_Y^1(i_*\lambda,\mathcal O_Y).
\tag{17}
\]

This is duality for the Cartier immersion, with \(K_Y=0\). Relative derived duality and finite stratification therefore bound \(i_*T\).

Now (2) and (4) give finitely many Hilbert polynomials for \(Q=I_C(-S)\). The sheaf \(Q\) is a subsheaf of the bounded line bundle \(\mathcal O_Y(-S)\). Its quotient \(\mathcal O_C(-S)\) has one of finitely many Hilbert polynomials. A finite union of relative Quot schemes bounds those quotients and their kernels. Hence all \(Q\) are bounded. Finally all extensions in (4) of these bounded families are bounded.

No assumption that \(C\) meets \(S\) properly has entered this proof. It therefore includes residual curves contained in \(S\), the case where the simpler tangent-union argument needs extra hypotheses.

## All common-point complexes are bounded

By (9), the effective line bundles \(L_x\) have bounded \(H^2\)-degree. The effective Cartier divisor argument above bounds these line bundles in the original parameter families, including all their possible torsion lifts represented by effective divisors.

From (6) and (2),

\[
[E_x]=[A_x]+[L_x^{-1}],
\tag{18}
\]

so \(E_x\) has one of finitely many Hilbert polynomials. Use the actual injection (7). The quotients \(\mathcal O_Y^{\oplus3}/E_x\) have finitely many Hilbert polynomials; relative Quot schemes then bound their kernels \(E_x\). This requires neither nefness of \(L_x\) nor the codimension-two gradient presentation available at the distinguished point.

The truncation triangle presents \(A_x\) as a cone determined by an element of

\[
\operatorname{Ext}_Y^2(E_x,L_x^{-1}).
\tag{19}
\]

Both sheaves range over bounded families. After finite stratification, their relative derived Hom complexes and the extension classes (19) are finite-presentation data. Their cones form a bounded family of perfect complexes. Thus every common-point object is bounded, without bounding the number of common points separately.

## From bounded objects to the exact deformation relation

Together the generic ideal sheaves, the sheaves in (4), and the complexes (6) are contained in finitely many bounded relative perfect families. For a fixed relative generator \(G\) on each bounded target family, upper semicontinuity of the cohomology of the corresponding proper perfect Hom complexes gives a uniform constant \(C\) such that

\[
\max_{x\in X}\sum_j\dim\operatorname{Ext}^j_Y(G,A_x)\le C.
\tag{20}
\]

The retained [relative-generator finiteness theorem][generator] applies to (20) and gives finitely many of the specified smooth projective deformation classes of sources. Its proof handles scalar rigidification, nonseparated perfect-object moduli, and persistence of the actual equivalence. Those results are retained at their recorded research status; the present note supplies a sufficient hypothesis for its whole-point-family bound.

## What remains missing

The original equivalence and orthogonality give simplicity and the point-object Ext pattern. They do not currently give (3), or a uniform lower bound for the first-tilt parameters needed by the special objects. Generic ideal sheaves lying in a fixed heart do not control the exceptional objects by openness alone.

The obstruction is measurable in the fixed target polarization: unbounded divisorial support forces \(\beta_x\to-\infty\) by (8), and unbounded common-point determinant degree does the same by (9). Boundedness of the abstract pairs \((Y,L_x)\) up to separate automorphisms does not supply either bound in this common frame.

The companion [determinant-polarization note](point-determinant-polarization.md) supplies a different sufficient stability criterion, using a specified determinant class and its numerical central-charge functional. The theorem here does not require that stronger semistability input. Conversely, neither criterion has been shown automatic for the retained kernel sector, and neither supplies a kernel on an arbitrary CY3.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[generator]: ../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md
[simpson]: https://www.numdam.org/item/PMIHES_1994__79__47_0.pdf
