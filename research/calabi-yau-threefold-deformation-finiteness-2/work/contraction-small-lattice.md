# Small contraction and the supporting cubic

Date: 2026-10-28. Status: deductions with complete arguments at the stated scope, awaiting independent review.

## Result

The bounded-source rank-two theorem for [nodal contractions](fixed-source-nodal-index.md) extends to every projective small contraction from a smooth strict CY threefold. The target may have arbitrary isolated cDV singularities. A global deformation to nodes is unnecessary.

**Theorem.** Let \(\mathcal B\) be an algebraically bounded collection of smooth strict projective CY threefolds with Picard rank at most two. For all nontrivial projective small contractions

\[
f:X\longrightarrow Z,\qquad X\in\mathcal B,
\]

the following collections are algebraically bounded:

* The singular targets \(Z\).
* Every smooth projective small crepant model over such a target, including the smooth flop neighbors of the original sources.
* Every smooth projective smoothing endpoint of such a target.

The smooth members meet finitely many deformation classes under the exact relation in the problem. More precisely, in one smooth irreducible rank-two source family there are at most two values of

\[
\delta(Z)=\min\{A^3:A\text{ ample Cartier on }Z\}.
\tag{1}
\]

The extension beyond nodes has two inputs. Exact Cartier descent identifies (1) with the cube of the primitive supporting class. Wilson's nonvanishing argument keeps a nonzero contracted curve class effective under small deformations of the source. The contraction and its supporting cube therefore persist, although the individual exceptional curves and singularity types can change.

This does not bound targets of arbitrary higher-rank sources or the length and output of arbitrary flop sequences. The final section gives a formal lattice obstruction to deducing finite target cubics merely from finite source cubics and saturation of the pullback lattice. It is not an actual geometric counterexample.

## Integral supporting class

Let \(f:X\to Z\) be a nontrivial projective small contraction, with \(X\) in the class of the problem and \(Z\) normal. Set

\[
\Lambda_X=\operatorname{Pic}(X)/\operatorname{torsion}.
\]

Strictness identifies this lattice with integral second cohomology modulo torsion, and with the numerical divisor lattice. Since \(f\) is small, the nowhere-vanishing canonical form of \(X\) gives a canonical Weil divisor zero on \(Z\). Thus \(K_Z\) is Cartier and trivial, and \(f\) is crepant. Comparing discrepancies on a resolution shows that \(Z\) is terminal: every divisor exceptional over \(Z\) is exceptional over the smooth \(X\), since \(f\) has no exceptional divisor. In dimension three these singularities are isolated cDV points.

The exact Cartier-descent lemma in [the divisorial contraction note](contraction-divisorial-lattice.md) gives

\[
\boxed{
f^*\bigl(\operatorname{Pic}(Z)/\operatorname{torsion}\bigr)
=\{D\in\Lambda_X:D\cdot C=0\text{ for every contracted curve }C\}.
}
\tag{2}
\]

In particular this is a saturated sublattice. The lemma applies because \(K_X\) is numerically trivial over \(Z\); it descends every relatively numerically trivial Cartier line bundle, before quotienting by torsion. Equation (2) requires no surjectivity from algebraic local class groups to their analytic completions, and says nothing about primitivity of the exceptional curve classes themselves.

Suppose now that \(\rho(X)=2\). Every nontrivial contraction has relative Picard rank one, since its projective target has positive Picard rank. Let \(P\in\Lambda_X\) be the primitive positive generator of its supporting nef ray. This ray is big because it contains the pullback of an ample divisor on the three-dimensional target.

Choose a line bundle representing \(P\). By (2) it is \(f^*A\) for a Cartier line bundle \(A\) on \(Z\). A positive multiple of \(A\) is numerically equivalent to an ample class, so \(A\) is ample. Its free class generates the rank-one target Cartier lattice. Therefore

\[
\boxed{\delta(Z)=A^3=P^3.}
\tag{3}
\]

Indeed, every ample Cartier class on \(Z\) is numerically \(nA\) for a positive integer \(n\). Its cube is \(n^3P^3\). Thus an unspecified Cartier descent index is absent from (3); all remaining variation concerns the position of the actual supporting ray.

## Persistence of a small wall

The following primary input applies to nonnodal exceptional configurations. [Wilson, *Symplectic Deformations of Calabi–Yau threefolds*, arXiv:alg-geom/9707007v1, Proposition 1.2 and the Main Claim in Section 1](https://arxiv.org/pdf/alg-geom/9707007) produces, for a primitive Type-I contraction, a nonzero integral homology class \(\beta\) on its contracted ray that remains effective under every compatible symplectic deformation. In particular, its parallel transport is represented by a positive rational-curve cycle on every sufficiently small projective deformation of the source. The proof obtains nonvanishing from a local deformation of cDV resolutions; it does not assert a global holomorphic deformation to nodes.

**Lemma.** Let \(\pi:\mathcal X\to T\) be a smooth projective family of strict CY threefolds over a smooth complex algebraic base, and let

\[
f_0:X_0\longrightarrow Z_0
\]

be a primitive projective small contraction on one fiber. Let \(P_0=f_0^*A_0\), where \(A_0\) is ample Cartier. After an étale localization and a Zariski shrinking around a point above \(0\), \(P_0\) extends to a line bundle \(\mathcal P\), and the family admits projective contractions

\[
F:\mathcal X\longrightarrow\mathcal Z
\tag{4}
\]

whose fibers are nontrivial small birational morphisms onto normal projective threefolds. The supporting cube \(P_t^3\) is constant. If \(P_0\) is primitive in the free divisor lattice, then every \(P_t\) remains primitive.

**Proof.** The vanishings \(H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0\) make the relative Picard space étale at \([P_0]\). After an étale localization, the class is represented by a line bundle \(\mathcal P\) on the source family. Its integral first Chern class is preserved by parallel transport; this preserves its cube and primitivity.

Choose an integer \(m>0\) such that \(mP_0\) is generated. Kawamata–Viehweg vanishing gives

\[
H^i(X_0,mP_0)=0\qquad(i>0).
\]

Cohomology and base change, followed by openness of generation, makes \(m\mathcal P\) relatively generated after shrinking. Consequently each \(P_t\) is nef, and its constant positive cube makes it big. Vanishing now applies to every positive multiple on every fiber:

\[
H^i(X_t,kP_t)=0\qquad(k>0,\ i>0).
\tag{5}
\]

The relative section ring

\[
\mathcal R=\bigoplus_{k\ge0}\pi_*\mathcal O_{\mathcal X}(k\mathcal P)
\]

is finitely generated by relative semiampleness. Its graded pieces are locally free and commute with base change by (5), including degree zero since the fibers are connected. Thus \(\mathcal Z=\operatorname{Proj}_T\mathcal R\) is flat over \(T\), and its fibers are the section-ring models of \(P_t\). They are normal, and the resulting maps \(F_t\) are birational contractions with connected fibers because \(P_t\) is big and semiample. At the central point this construction recovers \(f_0\).

Smallness is open here. Let \(E\subset\mathcal X\) be the inverse image of the locus in \(\mathcal Z\) where \(F\) has a positive-dimensional fiber. This is closed and proper over \(T\). On every fiber, it is exactly the exceptional locus of the normal birational contraction. Since \(\dim E_0=1\), upper semicontinuity of fiber dimension gives \(\dim E_t\le1\) after shrinking. Hence \(F_t\) contracts no divisor.

It remains to rule out an isomorphism. Wilson's class \(\beta\) is nonzero, and

\[
P_0\cdot\beta=0.
\]

In an analytic neighborhood of the original point, its parallel transport is effective and retains degree zero against \(P_t\). Since \(P_t\) is nef, every component of that nonzero effective cycle has degree zero. At least one curve is therefore contracted by \(F_t\), so \(E_t\ne\varnothing\).

The image of the proper map \(E\to T\) is Zariski closed. It contains this analytic neighborhood, so it equals the irreducible component of the localized base containing the original point. Retain that component and the preceding Zariski shrinking. Every resulting \(F_t\) is nontrivial and small, proving the lemma. \(\square\)

The lemma only needs preservation of an effective class on the contracted ray. It does not preserve the number of exceptional components, their individual integral homology classes, local widths, Milnor numbers, or the analytic singularity type. The stronger nodal-configuration result in [source transport](conifold-source-selector.md) uses the special deformation theory of actual \((-1,-1)\)-curves; that conclusion is not extended here.

## Two support cubes over one source family

Let \(\mathcal X\to T\) now have Picard rank two, with \(T\) smooth and irreducible. Given a small contraction from \(X_0\), apply the lemma to its primitive supporting bundle. Every nearby nontrivial small contraction still has relative Picard rank one. Equations (2)–(3) identify its minimum target cube with the same number

\[
d=P_0^3=P_t^3.
\]

The image of the resulting étale neighborhood is a nonempty Zariski-open subset of \(T\). Thus every value of \(\delta\) that occurs anywhere in this source family occurs over a nonempty open subset.

If three distinct values \(d_1,d_2,d_3\) occurred, choose the three corresponding open subsets. Their intersection is nonempty. A fiber over that intersection would have small contractions on three distinct supporting rays: one ray has a unique primitive positive generator and hence a unique cube. This contradicts the two-ray fact for a rank-two nef cone, as used in the [nodal rank-two theorem](nodal-contraction-lattice.md#picard-rank-two-closes-the-bounded-source-gap).

This proves the at-most-two assertion in (1). The reasoning uses finitely many open subsets at a time; no global marking of the divisor lattice or uniform trivialization of monodromy is required.

A rank-one source has no nontrivial birational contraction, because every nonzero nef class is ample. For a bounded source collection of Picard rank at most two, take finitely many smooth irreducible strata of finite-type bounding families. Each rank-two stratum contributes at most two positive integers. Therefore a single integer \(V(\mathcal B)\) satisfies

\[
\boxed{\delta(Z)\le V(\mathcal B)}
\tag{6}
\]

for all the small targets under consideration. This argument extends the already recorded nodal conclusion by replacing rigidity of the exceptional curves with persistence of one effective exceptional class.

## Bounded target and smooth endpoint

For each target, choose the ample Cartier bundle \(A\) supplied by (3), so that \(A^3\le V(\mathcal B)\).

First, the targets themselves are bounded. Use the fixed integer \(q=1536\) from [effective freeness](numerical-twist.md): \(|qf^*A|\) is free on the smooth source. Since \(f_*\mathcal O_X=\mathcal O_Z\), this implies that \(|qA|\) is free on \(Z\). A general member \(B\) avoids its finite singular set and is smooth by Bertini. Hence

\[
\left(Z,\frac1qB\right)\text{ is klt},\qquad
K_Z+\frac1qB\sim_{\mathbf Q}A,\qquad
\left(K_Z+\frac1qB\right)^3\in\{1,\ldots,V(\mathcal B)\}.
\tag{7}
\]

[Hacon–McKernan–Xu, *Boundedness of moduli of varieties of general type*, JEMS 20 (2018), Theorem 1.1](https://ems.press/content/serial-article-files/32286?nt=1) bounds the log canonical models of fixed dimension, fixed positive volume and coefficients in a fixed DCC set. Apply it to the finite list of volumes in (7) and the singleton coefficient set \(\{1/q\}\). Forgetting the boundary bounds all \(Z\).

Second, let \(g:X'\to Z\) be any smooth projective small crepant model. Rational singularities give

\[
H^i(X',\mathcal O_{X'})=H^i(Z,\mathcal O_Z)=0\qquad(i=1,2),
\]

and crepancy gives \(K_{X'}\simeq\mathcal O_{X'}\). Thus \(X'\) belongs to the exact smooth class. Its integral nef-big class \(g^*A\) satisfies

\[
\eta(X')\le(g^*A)^3=A^3\le V(\mathcal B).
\tag{8}
\]

Martinelli–Schreieder–Tasin, Corollary 10, in the form retained in [the bounded-source argument](conifold-source-selector.md#consequence-for-bounded-source-selectors), therefore bounds these \(X'\). This includes every smooth projective flop neighbor and, more generally, every such smooth model that remains over this same target.

Third, rational singularities also give \(H^2(Z,\mathcal O_Z)=0\). The ample Cartier bundle \(A\) extends through every sufficiently small smoothing, and ampleness is open. Its cube on the smooth fiber \(X_t\) remains \(A^3\). The trivial canonical bundle and the two intermediate structure-sheaf cohomology vanishings persist: the central target is Gorenstein and lci, and its canonical line bundle has the unique local extension, while the vanishings follow from semicontinuity. Therefore

\[
\eta(X_t)\le A_t^3=A^3\le V(\mathcal B).
\tag{9}
\]

The same boundedness result applies to all these smoothing endpoints. Finite smooth stratification of the bounding families gives finite classes under the problem's smooth projective deformation relation. No singular transition is being declared to be an allowed deformation equivalence.

## Why the lattice alone does not close induction

Equation (2) removes one proposed obstruction: for a small contraction from a smooth crepant source, the target Cartier lattice is the full integral annihilator of the contracted curve space. An unknown finite index between this annihilator and the Cartier pullback lattice cannot account for unbounded target cubics here.

The position of that annihilator still matters. A fixed integral cubic can have infinitely many inequivalent restrictions even to saturated sublattices cut out by primitive functionals. For example, put

\[
\Lambda=\mathbf Z^3,\qquad F(x,y,z)=6xyz,
\qquad W_m=\ker(z-mx-y)\quad(m\ge1).
\tag{10}
\]

Every \(W_m\) is saturated because its defining functional is primitive. In the integral coordinates \((x,y)\mapsto(x,y,mx+y)\), the restricted binary cubic is

\[
F|_{W_m}=6m x^2y+6xy^2,
\qquad
\operatorname{disc}(F|_{W_m})=6^4m^2.
\tag{11}
\]

The discriminant is invariant under an integral change of basis with determinant \(\pm1\), so (11) gives infinitely many integral target-cubic types. Each plane meets the positive octant, where \(F>0\) and the bilinear intersection form \(B_h\) has signature \((1,2)\). Thus saturation and the basic positive-cone signature do not force finite restrictions.

This is an arithmetic example only. No plane \(W_m\) in (10) has been realized as the supporting hyperplane of an actual small contraction from one compact CY threefold, and no collection of actual sources realizing these formal data is asserted. The example rules out a purely lattice inference; it does not refute a geometric finiteness theorem.

The rank-two result above supplies the missing geometry when the sources are already bounded: actual walls persist and can be compared on a common source fiber. In higher rank a fixed nef cone may have infinitely many walls, so the same argument has no two-ray conclusion. Likewise, after a flop one may choose a different target and a different supporting class. Repeated use of the theorem gives a new bound for each fixed number of steps, not one bound independent of the number of steps. It does not control an arbitrary flop chain or imply the unrestricted deformation-finiteness proposition.
