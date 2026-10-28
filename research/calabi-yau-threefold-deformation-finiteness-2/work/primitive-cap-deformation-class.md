# Canonical cap and deformation class

Author: Lacia. Date: 2026-10-28. Status: a class-level exclusion for a specified smooth-cap sector and a closed cohomology-jump locus; new deductions await independent review.

## Result

Let \((X_0,H_0)\) be the actual Tonoli threefold in the frozen [canonical-cap test](primitive-tonoli-canonical-test.md). Its retained data are

\[
H_0^3=17,\qquad c_2(X_0)H_0=50,\qquad
(h^{1,1},h^{2,1})(X_0)=(1,23),
\]

\[
H^1(X_0,T_{X_0}(-mH_0))=0\qquad(m\ge1).
\tag{1}
\]

The characteristic-zero construction and exact certificate establishing these facts are not rerun or audited here.

**Theorem.** No member of the exact smooth projective deformation class of \(X_0\) admits a smooth anticanonical Fano fourfold cap \(W\) with \(b_3(W)=0\), regardless of the proposed ample normal line bundle.

More generally, any smooth Fano cap of any representative in this class would necessarily satisfy

\[
\boxed{
\operatorname{Pic}(W)=\mathbf Z[-K_W],\qquad
(-K_W)^4=17,\qquad
1\le h^{2,1}(W)\le23.
}
\tag{2}
\]

This excludes a whole cap sector throughout the deformation class, not just on the computed Tonoli fiber. It does **not** exclude smooth caps with nonzero \(b_3\), or singular canonical Gorenstein caps at special representatives. No capped representative of the class is constructed here.

The proof does not determine \(\pi_1(X_0)\) or its Picard torsion independently. A hypothetical smooth cap would itself force those invariants to be trivial throughout the class, which is exactly what is needed to transport its polarization.

## The full negative-jump locus

Consider a smooth projective family of strict Calabi–Yau threefolds

\[
\pi:\mathcal X\longrightarrow S
\]

with a relative ample line bundle \(\mathcal L\), over a finite-type complex base. Put

\[
J_m=\{s\in S:
H^1(X_s,T_{X_s}\otimes L_s^{-m})\ne0\},
\qquad
J=\bigcup_{m\ge1}J_m.
\tag{3}
\]

**Lemma.** The union in (3) is locally a finite union of closed cohomology-jump loci. In particular, \(J\) is closed locally on the base. On a quasi-compact family it is a finite union.

**Proof.** Serre duality on each fiber gives equality of dimensions

\[
h^1(T_{X_s}\otimes L_s^{-m})
=h^2(\Omega^1_{X_s}\otimes L_s^m).
\tag{4}
\]

The relative cotangent bundle is locally free and hence flat over \(S\). Relative Serre vanishing with cohomology and base change gives, locally on \(S\), an integer \(M\) such that the right side of (4) vanishes for every fiber and every \(m>M\). The remaining loci \(J_1,\ldots,J_M\) are closed by upper semicontinuity. A finite cover supplies one \(M\) when the family is quasi-compact. ∎

The primary inputs are [Stacks Project, relative Serre vanishing](https://stacks.math.columbia.edu/tag/0B5S) and [cohomology upper semicontinuity](https://stacks.math.columbia.edu/tag/0BDN). No uniform vanishing threshold across all Calabi–Yau varieties is needed for this argument.

Now let \(\mathcal M\) be the connected polarized moduli component containing \((X_0,H_0)\), with the given polarization retained as a line bundle, not replaced by an unspecified numerical class. Its Hilbert polynomial is

\[
P(n)=\frac{17n^3+25n}{6}.
\tag{5}
\]

The preceding lemma applies on its versal algebraic charts. Since the condition (3) is invariant under isomorphism and under changing a universal line bundle by a pullback from the base, the loci descend and agree on overlaps. Thus \(J\subset\mathcal M\) is a closed locus, locally a finite union as above.

The relevant moduli component is locally irreducible. Bogomolov–Tian–Todorov makes the deformation space of each smooth Calabi–Yau threefold smooth, and \(H^1(\mathcal O)=H^2(\mathcal O)=0\) makes extension of the polarization unique locally. Polarized automorphism groups are finite. Consequently the moduli stack has smooth local charts and its coarse charts are finite quotients of smooth germs; these are locally irreducible. A connected component is therefore irreducible. An explicit finite-type construction with smooth versal covers is [Szendrői, arXiv:alg-geom/9708011v3, Proposition 1.2, Theorem 1.3 and Theorem 2.2](https://arxiv.org/pdf/alg-geom/9708011v3).

By (1), the point \((X_0,H_0)\) lies outside \(J\). Hence

\[
\mathcal U:=\mathcal M\setminus J
\tag{6}
\]

is nonempty and dense. In particular, every nonempty analytic open subset of \(\mathcal M\) meets \(\mathcal U\). This follows on the smooth versal charts from the identity theorem for a proper closed analytic subset; it does not require the coarse moduli space itself to be smooth.

## What the closed locus controls

The full-cone torsor calculation in the frozen [Tonoli note](primitive-tonoli-canonical-test.md#passage-to-the-full-cone) applies to any smooth strict polarized Calabi–Yau threefold:

\[
(T^1_{R(X,L)})_{-m}
\simeq H^1(X,T_X(-mL)).
\tag{7}
\]

The same note's negative-rigidity argument shows that if all groups in (7) vanish, every actual strictly negative graded deformation of the full ring is trivial. This includes deformations whose first-order Kodaira–Spencer map vanishes; vanishing at every negative weight excludes their higher-order first nonzero term as well.

A compatible canonical Gorenstein Fano cap supplies a nontrivial negative deformation to a klt affine fiber by the frozen [graded extension theorem](primitive-cone-graded-extension.md). The original cone has a discrepancy-minus-one zero-section extraction, so it is not klt. Therefore a compatible cap with normal bundle \(rL\), \(r\ge1\), requires

\[
H^1(X,T_X(-krL))\ne0
\quad\text{for some }k\ge1.
\tag{8}
\]

It follows that every point of \(\mathcal U\) has no compatible canonical cap with normal bundle any positive power of its marked \(L\), and every such capped point lies in \(J\).

This proves neither that \(J\) is empty nor that cap existence is a closed condition. It explicitly permits capped special points on the proper jump locus. If Picard torsion is present, it also does not replace an arbitrary twist \(rL\otimes T\) by \(rL\); that is a different marked polarization unless separately identified.

## Polarization transport under a hypothetical smooth cap

Let \(Y\sim_{\mathrm{def}}X_0\), and suppose \(Y\) is a smooth ample anticanonical divisor in a smooth projective Fano fourfold \(W\).

A smooth Fano variety is simply connected. The ample-divisor Lefschetz theorem gives

\[
\pi_1(Y)\simeq\pi_1(W)=0,
\qquad
\operatorname{Pic}(W)\xrightarrow{\sim}\operatorname{Pic}(Y).
\tag{9}
\]

Ehresmann transport along every smooth projective family in the defining finite chain then gives \(\pi_1(X_0)=0\) and the same conclusion for every member of that exact deformation class. Together with strictness, the exponential sequence and integral universal coefficient theorem make their Picard groups torsion-free. Their common Picard number is one, so

\[
\operatorname{Pic}(Y)=\mathbf Z[H_Y],
\qquad \operatorname{Pic}(X_0)=\mathbf Z[H_0],
\tag{10}
\]

where the generators are chosen ample. Statement (10) is a consequence **under the hypothetical smooth-cap assumption**; it is not a separate computation of Tonoli topology.

The ample generator now transports uniquely. Its first Chern class extends locally in each smooth family, because \(H^2(\mathcal O)=0\), and the line bundle is unique because \(H^1(\mathcal O)=0\). Monodromy preserves the positive ample ray, so it fixes the primitive generator. Local moduli charts, or local base changes carrying these line bundles, connect \((Y,H_Y)\) to \((X_0,H_0)\) in the same component \(\mathcal M\). No global choice of a relative line bundle on an entire arbitrary original base is assumed.

Integral transport also preserves the cubic form and the second Chern class, so \(H_Y^3=17\), \(c_2(Y)H_Y=50\), and (5) remains the Hilbert polynomial. This is why the exact unpolarized deformation relation can be used in the theorem.

There is a further numerical restriction for every such smooth cap. Let \(A\) generate \(\operatorname{Pic}(W)\) with the ample sign. By (9), \(A|_Y=H_Y\). Write

\[
-K_W=Y=rA,\qquad r>0.
\]

Then

\[
17=H_Y^3=A^3Y=rA^4,
\tag{11}
\]

so \(r\mid17\). The elementary fourfold index bound is \(r\le5\): for \(1\le j\le r-1\), Kodaira vanishing applied to \(-jA=K_W+(r-j)A\) and negativity of \(-jA\) give \(\chi(W,-jA)=0\). The nonzero quartic polynomial \(\chi(W,nA)\), with value one at zero, cannot have more than four distinct roots. Thus \(r=1\). In particular the cap's normal bundle is exactly \(H_Y\), and \((-K_W)^4=17\).

## Class-level exclusion

Suppose now that the smooth cap in the previous section also satisfies \(b_3(W)=0\). The frozen [local production theorem](primitive-canonical-production.md#local-production-from-a-smooth-cap) says that

\[
\operatorname{Def}(W,Y)\longrightarrow
\operatorname{Def}(Y,H_Y)
\tag{12}
\]

is smooth onto an analytic neighborhood of \((Y,H_Y)\). Every member of that neighborhood therefore has a smooth anticanonical Fano cap with the transported normal bundle. By (8), this nonempty analytic open subset of \(\mathcal M\) lies in \(J\).

But \(J\) is a proper closed analytic locus on the irreducible component \(\mathcal M\), and hence cannot contain a nonempty analytic open subset. This contradiction proves the class-level exclusion.

For a smooth Fano fourfold, \(b_3(W)=2h^{2,1}(W)\). Thus any smooth cap still eligible must have \(h^{2,1}(W)\ge1\). Weak Lefschetz injects \(H^3(W,\mathbf C)\) into \(H^3(Y,\mathbf C)\), preserving Hodge components, so

\[
h^{2,1}(W)\le h^{2,1}(Y)=23.
\tag{13}
\]

Together with (11), this proves all of (2).

The same frozen local theorem identifies the local cap image, for a given smooth ambient deformation family, as a locus of codimension \(h^{2,1}(W)\). Positive codimension is consistent with lying in \(J\). Thus the argument deliberately leaves the remaining smooth caps eligible; it does not turn their failure to dominate moduli into their nonexistence.

## The remaining one-representative question

The negative \(T^1\) dimensions are not asserted constant under deformation. Their zero locus is open and dense on \(\mathcal M\), while nonzero groups may appear on special closed loci. No cap-locus closedness theorem is used.

For a singular canonical Gorenstein cap, the smooth logarithmic tangent theorem in (12) need not apply. Its boundary deformation image can have additional local singularity constraints. Likewise the Picard-surjectivity and simple-connectivity argument (9), and hence the smooth index calculation, are not silently transferred to a singular ambient variety. Canonical caps at special representatives, including normal polarizations on other torsion branches when those have not been identified, remain unresolved.

For the original finiteness strategy, one capped representative per exact deformation class would still suffice. The result here rules out obtaining that representative in the smooth \(b_3=0\) cap sector for this actual class. It does not rule out obtaining it from a smooth cap with \(b_3>0\) or a singular canonical cap. The existence or nonexistence of such a representative remains the precise class-level production problem.
