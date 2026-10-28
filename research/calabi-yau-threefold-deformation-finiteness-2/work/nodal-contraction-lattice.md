# Global restrictions on a nodal exceptional lattice

Date: 2026-10-28. Status: deductions for actual projective contractions, awaiting independent review. No unbounded-index compact CY construction or general fixed-source bound is obtained.

## Result

Fix a smooth projective strict CY3 \(Y\), and consider actual nontrivial projective nodal small contractions \(f:Y\to Z\). Their local Cartier-degree indices and the saturation of their joint exceptional lattice obey three global restrictions.

* A normal prime divisor with negative degree on an exceptional curve forces that curve's local degree index to be one. More generally, a high index forces every negatively intersecting prime divisor to have high generic multiplicity along the curve.
* A full set of negatively intersecting prime divisors always exists, by transforming very ample divisors from the opposite projective flop. If the exceptional lattice has unbounded saturation index, the best common local log-canonical threshold among all such full sets tends to zero. This detects joint saturation even when every individual curve class is primitive.
* If \(\rho(Y)\le2\), there are at most two nontrivial nodal contractions. Moreover, in a smooth irreducible family of such sources, at most two minimum ample Cartier cubes occur on their nodal targets. Consequently an algebraically bounded collection of sources of Picard rank at most two has bounded nodal smoothing endpoints.

For higher rank, explicit degree and flop formulas also force any proposed saturation escape on one fixed source toward a nonbig real nef boundary and through adjacent nef regions of shrinking width. These are necessary conditions, not an actual counterexample mechanism.

The threshold antecedent for general smooth flops appears in the old unit's [finite-contraction and conductor note](../../calabi-yau-threefold-deformation-finiteness/work/general-finite-birational-conductor.md#a-local-length-bound-at-one-wall). The contribution here is the elementary nodal multiplicity estimate, its normal-divisor consequence, its extension to the entire integral lattice, and the rank-two family conclusion.

## Integral convention

Write the disjoint exceptional curves as \(C_1,\ldots,C_k\), with

\[
N_{C_i/Y}\simeq\mathcal O_{\mathbf P^1}(-1)^{\oplus2}.
\]

Set

\[
\Lambda=H_2(Y,\mathbf Z)/\operatorname{torsion},\qquad
I=\sum_i\mathbf Z[C_i]\subset\Lambda,\qquad
r=\operatorname{rank}I,\qquad
\Delta(f)=[I^{\mathrm{sat}}:I].
\tag{1}
\]

Here \(1\le r\le\rho(Y)-1\), since the pullback of an ample target divisor is nonzero and annihilates \(I\). Strictness identifies the free divisor lattice with the full dual of \(\Lambda\). The [local-to-global equality](conifold-polarization-index.md#local-algebraic-degree-index) therefore gives

\[
\mu_i(f)=\gcd\{D C_i:D\in\operatorname{Pic}(Y)\}
=\operatorname{div}_{\Lambda}[C_i].
\tag{2}
\]

The index \(\Delta\) records saturation in free homology. If the source has integral homology torsion, the full smoothing quotient also retains that torsion and its relation to the exceptional classes; equation (1) alone does not replace the integral surgery formula. On one fixed source that source torsion group is fixed.

## A negative prime divisor detects multiplicity

**Lemma.** Let \(C\subset Y\) be an exceptional \((-1,-1)\)-curve, and let \(E\) be any effective Cartier divisor with \(EC=-a<0\). If \(m=\nu_C(E)\) is its generic vanishing order along \(C\), then

\[
1\le a\le m,
\qquad
\mu(C)\le a\le m.
\tag{3}
\]

**Proof.** Negative degree implies that \(C\) lies in the support of \(E\). Let \(s\) be the defining section. Since \(C\) is smooth, the graded pieces of its ideal are locally free on \(C\). A lower-order normal jet vanishing at the generic point vanishes identically. Thus the first nonzero normal jet is a nonzero global section of

\[
\left(\mathcal I_C^m/\mathcal I_C^{m+1}\right)\otimes\mathcal O_Y(E)|_C
\simeq
\operatorname{Sym}^mN_{C/Y}^{\vee}\otimes\mathcal O_{\mathbf P^1}(-a)
\simeq\mathcal O_{\mathbf P^1}(m-a)^{\oplus(m+1)}.
\tag{4}
\]

Consequently \(m-a\ge0\). Equation (2) gives \(\mu(C)\mid a\), proving (3). \(\square\)

**Normal-divisor consequence.** If \(E\) is a normal prime divisor and \(EC<0\), then

\[
\boxed{EC=-1,\qquad\mu(C)=1.}
\tag{5}
\]

Indeed, a normal surface is smooth at the generic point of every curve. Thus \(\nu_C(E)=1\), and (3) applies. Normality only at the generic point of \(C\) is sufficient. In particular, \(\mu(C)>1\) forces every negatively intersecting prime divisor to be nonnormal along \(C\); its generic multiplicity is at least \(\mu(C)\).

For an effective Cartier divisor \(E\), let \(\lambda_f(E)>0\) be the log-canonical threshold on a neighborhood of \(\operatorname{Exc}(f)\): the supremum of \(\epsilon\) for which \((Y,\epsilon E)\) is log canonical on some Zariski-open neighborhood of that exceptional locus. Blowing up a smooth curve \(C_i\) gives log discrepancy

\[
A_{Y,\epsilon E}(F)=2-\epsilon\nu_{C_i}(E).
\]

Hence, whenever \(EC_i=-a_i<0\),

\[
\boxed{\lambda_f(E)\le\frac2{\nu_{C_i}(E)}\le\frac2{a_i}\le\frac2{\mu_i}.}
\tag{6}
\]

The bound in (6) agrees with the general log-length mechanism in the cited old note. The normal-jet argument additionally controls generic multiplicity and sharpens the conclusion for normal prime detectors from a degree bound of two to degree exactly one.

## A full divisor system detects joint saturation

Suppose effective Cartier divisors \(E_1,\ldots,E_r\) satisfy

\[
E_jC_i\le0\quad\text{for all }i,j,
\qquad
\operatorname{rank}(E_jC_i)_{j,i}=r.
\tag{7}
\]

Assume their generic multiplicities along every negatively intersected curve are at most \(B\). The normal-jet lemma gives

\[
-B\le E_jC_i\le0.
\tag{8}
\]

Define the finite combinatorial constant

\[
D_r=\max\{|\det A|:A\in\{0,1\}^{r\times r}\}.
\tag{9}
\]

**Proposition.** Under (7) and (8),

\[
\boxed{\Delta(f)\le D_r B^r\le r^{r/2}B^r.}
\tag{10}
\]

**Proof.** In an integral basis of \(\Lambda\), the exceptional columns form an integer matrix \(M\) of rank \(r\). Its \(r\)-th determinantal divisor, the gcd of its nonzero maximal minors, is \(\Delta(f)\). The evaluation matrix in (7) is \(UM\) for an integral matrix \(U\). By Cauchy–Binet, \(\Delta(f)\) divides every maximal minor of \(UM\). Choose a nonzero one, which exists by (7). Its absolute determinant is at most \(D_rB^r\): the maximum of the absolute determinant on the box \([0,B]^{r\times r}\) occurs at a vertex, by successive linearity in the entries. Hadamard gives the final inequality. \(\square\)

One has \(D_1=D_2=1\), \(D_3=2\), and the augmented Hadamard bound

\[
D_r\le\frac{(r+1)^{(r+1)/2}}{2^r}.
\tag{11}
\]

For (11), augment a \(0\)-\(1\) matrix by a first row and column of ones and replace its lower block by \(1-2A\). Subtracting the first row from the other rows identifies the augmented determinant with \((-2)^r\det A\); apply Hadamard to the matrix of signs.

Two consequences distinguish individual primitivity from joint saturation.

* If the detectors in (7) are normal primes, their entries belong to \(\{0,-1\}\), so \(\Delta\le D_r\). In relative rank \(r\le2\), the exceptional lattice is saturated. The zeros in (7) are allowed and can be necessary.
* If \(\lambda_f(E_j)\ge\epsilon>0\) for all \(j\), then (6) bounds their relevant generic multiplicities by \(2/\epsilon\), and

    \[
    \Delta(f)\le D_r\left(\frac2\epsilon\right)^r.
    \tag{12}
    \]

A bound on the individual \(\mu_i\) alone does not give (10). The full-rank hypothesis in (7) supplies the missing joint information.

## Actual negative detector systems and their optimized threshold

The preceding hypotheses are not merely formal numerical data. Every actual projective nodal contraction admits a full system with strict negative signs, although its multiplicities and thresholds are uncontrolled.

Take the opposite simultaneous flop

\[
Y\xrightarrow{f}Z\xleftarrow{f^+}Y^+.
\tag{13}
\]

It is projective and smooth; locally it replaces each of the disjoint ordinary small resolutions by the other one. Choose \(r\) very ample divisor classes on \(Y^+\) whose images in \(N^1(Y^+/Z)\) are linearly independent. Such integral classes exist because the ample cone is open and its image spans the relative quotient. General members are smooth prime divisors. Their strict transforms \(E_j\subset Y\) are effective prime Cartier divisors, and the ordinary flop identifies their relative degrees by

\[
E_jC_i=-E_j^+C_i^+<0.
\tag{14}
\]

The evaluation matrix has rank \(r\). Thus it is a full negative detector system for (7).

Let \(\mathcal D(f)\) be the nonempty set of all \(r\)-tuples of prime divisors satisfying strict negativity in (7) and the rank condition. Define

\[
\tau(f)=\sup_{(E_1,\ldots,E_r)\in\mathcal D(f)}
\min_j\lambda_f(E_j).
\tag{15}
\]

Each such finite tuple has positive thresholds, so \(\tau(f)>0\). Applying (6) and (12) to every tuple gives

\[
\boxed{
\tau(f)\le
\min\left\{\frac2{\max_i\mu_i(f)},
2D_r^{1/r}\Delta(f)^{-1/r}\right\}
\le2\sqrt r\,\Delta(f)^{-1/r}.
}
\tag{16}
\]

In particular, unbounded joint saturation forces \(\tau(f)\to0\), even along a sequence with all \(\mu_i=1\). The optimized quantity is invariant under isomorphism of contraction diagrams; arbitrary choices of a fixed source polarization do not enter it. A uniform positive lower bound for \(\tau\) would bound saturation, but none has been extracted from projectivity or from a fixed source.

The opposite-flop construction does not supply normal detectors. If all strictly negative prime detectors were normal, (5) would make every row of their evaluation matrix \((-1,\ldots,-1)\). For \(r\ge2\), a full strictly negative system must therefore contain a prime nonnormal along at least one exceptional curve. The normal-detector corollary after (11) concerns the more flexible weak inequalities with zero entries.

## Picard rank two closes the bounded-source gap

**Proposition.** A fixed smooth projective strict CY3 of Picard rank one has no nontrivial nodal small contraction. One of Picard rank two has at most two, up to isomorphism of the target commuting with the source map.

**Proof.** The pullback of an ample target divisor lies in a nonzero proper face of the nef cone. In rank one every nonzero nef class is ample. In rank two the nef cone has only two boundary rays, and every nonzero proper face is one of them. A semiample class on a given ray determines a unique connected-fiber contraction, by its section ring and Stein factorization. \(\square\)

There is an integral refinement. For a rank-two nodal contraction, let \(P\) be the primitive integral generator of its big supporting ray in \(\operatorname{Pic}(Y)/\operatorname{torsion}\). Then \(P\) descends to an ample Cartier class \(A\) on \(Z\), and

\[
\delta(Z):=\min\{B^3:B\text{ ample Cartier on }Z\}=P^3.
\tag{17}
\]

To justify the integral descent, choose a line bundle representing \(P\). It has degree zero on every exceptional curve. The local class group of an algebraic node injects into the class group \(\mathbf Z\) of its completion; on either completed small resolution that integer is the degree on the exceptional \(\mathbf P^1\). Thus the pushforward Weil class of \(P\) has zero local class at every node, so is Cartier everywhere. Its pullback is \(P\). This argument uses only injectivity into the completed local class group, and does not assume that the image is all of \(\mathbf Z\). Equivalently, degree zero trivializes the completed local line bundle, and faithful flatness descends local freeness.

The same argument shows that the kernel of all exceptional-degree maps on the free divisor lattice is exactly the pullback of the target Cartier lattice. Since this kernel is primitive, the descended \(A\) generates that rank-one lattice. Its numerical ray is ample because a positive multiple is the original ample target class. Every ample Cartier cube is consequently \(n^3P^3\) for an integer \(n\ge1\), proving (17).

**Family theorem.** Let \(\mathcal Y\to T\) be a smooth projective family of strict CY3s of Picard rank two over a smooth irreducible complex algebraic base. Among all projective nodal small contractions from all its fibers, at most two different values of \(\delta(Z)\) occur. Likewise, at most two integral exceptional-configuration types occur, where the type forgets markings by integral parallel transport and lattice isomorphism.

**Proof.** The actual nodal-contraction persistence lemma in the [source-selector note](conifold-source-selector.md#local-persistence-of-a-nodal-contraction) extends a given contraction over all small source deformations, together with its integral exceptional classes. Include its primitive supporting line bundle \(P\) in the data. Strictness extends that line bundle; primitivity and its cube are preserved by integral parallel transport. The local Cartier descent above continues to identify its cube with \(\delta\) for the deformed nodal contraction.

Algebraizing and spreading this family, as in the source-selector note, shows that every occurring value \(d=P^3\) occurs over a nonempty Zariski-open subset of \(T\). If three distinct values occurred, their three open subsets would meet. The common fiber would have three distinct nodal contractions, contradicting the proposition. The same finite-open argument applies to three distinct integral exceptional-configuration types. \(\square\)

For a general finite-type bounding base, use finitely many smooth irreducible strata. Thus an algebraically bounded collection of sources with \(\rho\le2\) has a uniform bound on \(\delta(Z)\). The [bounded target-polarization theorem](conifold-polarization-index.md#result) then bounds its local indices, node counts, full exceptional-lattice types, and smooth nodal smoothing endpoints. In particular, for each supplied bound \(\eta(Y)\le V\), MST boundedness and this argument give a bound on all such targets and smoothings in Picard rank at most two. No nef-cone conjecture or uniform fundamental domain is needed here. This does not bound \(\eta\) for arbitrary rank-two CY3s.

## Fixed ample degree and supporting height

For comparison with geometric escape on a fixed higher-rank source, fix an ample Cartier divisor \(H\) and a basis \(D_1,\ldots,D_\rho\) of its free divisor lattice. Choose positive integers \(b_a\) such that \(b_aH\pm D_a\) are nef, and put

\[
b=\left(\sum_ab_a^2\right)^{1/2},\qquad
d(f)=\max_iHC_i.
\]

For every effective curve, \(|D_aC|\le b_aHC\). Hence each exceptional column has Euclidean norm at most \(b\,d(f)\). Choosing a nonzero maximal minor and using (1) gives

\[
\boxed{\mu_i(f)\le HC_i,\qquad\Delta(f)\le\bigl(b\,d(f)\bigr)^r.}
\tag{18}
\]

Let \(L=f^*A\) for any ample Cartier divisor on the target. The two-hyperplane estimate in the [polarization note](conifold-polarization-index.md#a-direct-degree-bound-for-each-exceptional-curve), now with the fixed \(H\), and Khovanskii–Teissier give

\[
d(f)\le q^2HL^2\le\frac{q^2}{H^3}(H^2L)^2,
\qquad q=1536.
\tag{19}
\]

Thus large intrinsic index requires large supporting height \(H^2L\) for every integral target polarization. The normalization here keeps \(H\) fixed; it supplies no bound on \(L^3\) and does not identify height escape with index escape. The actual Schoen curves in the [source-selector example](conifold-source-selector.md#an-actual-degree-escape-example) have unbounded \(HC\) with \(\mu=1\), all in one automorphism orbit.

## Width of the adjacent nef region

There is a quantitative consequence of the actual ordinary-flop formulas. Under the strict-transform identification for (13), [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4, Section 2](https://arxiv.org/pdf/alg-geom/9707008) gives

\[
(D^+)^3=D^3-\sum_i(DC_i)^3,
\qquad
c_2(Y^+)D^+=c_2(Y)D+2\sum_iDC_i.
\tag{20}
\]

These formulas use the actual curve classes and do not assume their global primitivity.

Normalize a supporting class by

\[
\ell=\frac{L}{H^2L},\qquad H^2\ell=1.
\]

Since \(-H^+\) is relatively ample over \(Z\), the class \(\ell-tH^+\) is ample on \(Y^+\) for all sufficiently small \(t>0\). Let \(w_H(f,L)\) be the supremum of the initial interval of \(t\) on which this class is nef. Chern nonnegativity on nef divisors and (20) imply

\[
0\le c_2(Y^+)(\ell-tH^+)
=c_2(Y)\ell-t\left(c_2(Y)H+2\sum_iHC_i\right).
\]

Therefore

\[
\boxed{
w_H(f,L)\le
\frac{c_2(Y)\ell}{c_2(Y)H+2\sum_iHC_i}.
}
\tag{21}
\]

The normalized nef slice \(\{D\text{ nef}:H^2D=1\}\) is compact. Let \(M_H\) be the maximum of \(c_2(Y)D\) on it. Equations (18) and (21) give the uniform-in-\(L\) estimate

\[
w_H(f,L)\le
\frac{M_H}{c_2(Y)H+2b^{-1}\Delta(f)^{1/r}}.
\tag{22}
\]

Thus saturation escape forces these widths to zero. Conversely a uniform positive lower bound for the widths forces bounded total exceptional \(H\)-degree. The rigid-curve Hilbert argument in the source-selector note then leaves only finitely many actual exceptional configurations on this fixed source. Unlike \(\tau(f)\), the width uses a fixed marking and polarization; collapse can also occur along automorphism translates with constant intrinsic indices.

## Where an infinite sequence can accumulate

Suppose a sequence of nodal contractions on one fixed \(Y\) has unbounded \(\mu_i\) or \(\Delta\). Choose arbitrary integral supporting classes and normalize them as above. After a subsequence, they converge to a nonzero nef class \(\alpha\).

Then necessarily

\[
\boxed{\alpha^3=0.}
\tag{23}
\]

Indeed, [Prendergast-Smith, *Finiteness results for 3-folds with semiample anticanonical bundle*, arXiv:1008.4467v1, Theorem 3.1](https://arxiv.org/pdf/1008.4467) gives local rational polyhedrality of the nef cone inside the big cone for any klt CY pair, together with the contraction attached to a face. If \(\alpha\) were big, a neighborhood would meet only finitely many contraction faces. Each such face determines one contraction from the fixed \(Y\), with a fixed integral exceptional configuration, contradicting unbounded indices. Only this local theorem is used; the paper's separate finiteness results assuming positive anticanonical Iitaka dimension are not applied to \(Y\).

In particular, if every nonzero real nef class on \(Y\) has positive cube, compactness of the normalized slice and the same local argument give finitely many contractions outright. For a nonfibered \(Y\), any null limit in (23) must lie outside the finite rational-nef hull and admit no birational NQC weak Zariski decomposition, by the [real nef-boundary result](real-nef-boundary.md#consequence-for-a-nonfibered-member). No vanishing of \(c_2(Y)\alpha\) follows from the argument.

## Remaining obstruction

The local length of an ordinary node flop is one, but this is a statement about its analytic exceptional scheme. It does not identify the subgroup of global divisor degrees in (2). Nor does integral Riemann–Roch applied to (20) impose an additional divisibility bound: its change is

\[
\chi(Y^+,D^+)-\chi(Y,D)
=-\frac16\sum_i\bigl((DC_i)^3-DC_i\bigr),
\tag{24}
\]

which is integral for every integer degree \(DC_i\).

The fixed-source saturation mechanism therefore has a concrete unresolved requirement. In rank at least three it would need actual projective nodal contractions with exceptional classes escaping every bounded-degree set, whose normalized supports accumulate at a real null boundary, and for which even the best full negative prime-divisor system has threshold tending to zero as in (16). Existing projectivity and flop formulas prove these necessary degenerations, but do not prohibit or realize them. A uniform optimized threshold, a full normal detector criterion, or control of the adjacent nef width would obstruct the mechanism. No such uniform estimate, and no actual compact sequence violating it, is established here.
