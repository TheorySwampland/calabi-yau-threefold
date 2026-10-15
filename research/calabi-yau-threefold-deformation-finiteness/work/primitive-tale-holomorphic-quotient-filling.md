# Proper holomorphic fillings of a quartic TALE end

Status: new deductions, awaiting review. This note supplies an additional geometric condition that excludes the finite-fundamental-group branch in [the fundamental-group note](primitive-tale-fundamental-group.md). It does not establish that an arbitrary TALE torus fibration extends holomorphically across its core.

## A proper holomorphic extension forces monodromy extension

Let \(M\) satisfy the quartic TALE Ricci-flat Kähler hypotheses of the fundamental-group note. Assume there is a proper surjective holomorphic map

\[
f:M\longrightarrow S
\]

to a connected normal complex surface, and that outside compact sets this map is the given smooth TALE torus fibration. In particular, its generic fiber is a connected smooth genus-one curve, and all nonsmooth values lie in a compact subset of \(S\). Agreement with the actual end fibration is part of the hypothesis.

**Theorem.** If \(M\) has no compact complex divisors, then the linear torus monodromy of its end extends to \(\pi_1(M)\). Consequently \(\pi_1(M)\) is virtually \(\mathbb Z^2\). The surface \(S\) need not be Stein or a quotient cone.

**Proof.** Let \(D\subset S\) be the union of the singular locus of \(S\) and the critical-value locus of \(f\). The nonsmooth locus of a holomorphic map is analytic; properness and the proper mapping theorem make its image analytic. Thus \(D\) is compact analytic, and the smooth behavior at infinity ensures \(D\ne S\).

If \(D\) contained a compact irreducible curve \(C\), then \(f^{-1}(C)\) would be compact by properness and would contain a complex surface: the fibers over \(C\) have dimension at least one. Such a component is a compact divisor in \(M\), a contradiction. Therefore \(D\) is finite. Likewise, a two-dimensional component of any point fiber over \(D\) would be a compact divisor. Consequently

\[
F:=f^{-1}(D)\quad\text{has complex dimension at most one}.
\tag{1}
\]

The inclusion gives an isomorphism

\[
\pi_1(M\setminus F)\xrightarrow{\ \simeq\ }\pi_1(M).
\tag{2}
\]

Indeed, stratify the compact analytic subset \(F\) by smooth real strata. Every stratum has real codimension at least four. Relative transversality moves every loop, and every homotopy between loops, away from all strata: their domains have dimensions one and two respectively. This proves both surjectivity and injectivity in (2).

On the complement, \(f\) is a smooth proper family of elliptic curves. The integral first homology of its fibers is a local system, with monodromy

\[
\rho:\pi_1(S\setminus D)\longrightarrow SL(2,\mathbb Z).
\]

Pulling it back along \(f\) gives a representation of \(\pi_1(M\setminus F)\). By (2), it extends to \(\pi_1(M)\). On the end it is exactly the original linear torus monodromy. If the metric is flat, the virtually \(\mathbb Z^2\) conclusion already follows from quartic growth. Otherwise end surjectivity from the fundamental-group note makes the extended image finite, and that note's monodromy-extension criterion gives the conclusion. \(\square\)

The argument does not assert that isolated singular or multiple fibers are absent. It removes them from a subset of complex codimension at least two in the total space, which suffices to extend the local system. It needs no section, local projectivity, classification of singular elliptic fibers, or assertion about torsion in \(H_3\).

**Application to the primitive condition.** The retained argument gives \(H_4(M;\mathbb Z)=0\) on the original manifold when \(j=0\). A compact effective divisor \(D'\) would satisfy

\[
\int_{D'}\omega^2>0,
\]

so its real homology class could not vanish. Thus the primitive condition supplies the no-compact-divisor hypothesis. A finite-fundamental-group candidate therefore cannot admit the proper holomorphic extension specified in the theorem. This deduction does not transport \(j=0\) to a cover.

## The quotient-base character as a special case

Continue to assume that \(M\) has no compact complex divisors and satisfies the quartic TALE Ricci-flat Kähler hypotheses of the fundamental-group note. Suppose there is a proper holomorphic map

\[
f:M\longrightarrow B:=\mathbb C^2/G,
\]

where \(G\subset U(2)\) is finite and acts freely on \(\mathbb C^2\setminus\{0\}\). Require that, outside compact sets, \(f\) is the given TALE two-torus fibration over the exterior of a ball in \(B\). In particular, this is a hypothesis about the actual end fibration, rather than merely the existence of some unrelated holomorphic map.

In this case one can write down the extending finite character directly, without examining critical values.

**Proof.** Put \(A=f^{-1}(0)\). Properness makes \(A\) compact. A two-dimensional irreducible component of \(A\) would be a compact divisor in the smooth threefold \(M\), so

\[
\dim_{\mathbb C}A\leq 1.
\tag{3}
\]

Removing \(A\) does not change the fundamental group:

\[
\pi_1(M\setminus A)\xrightarrow{\ \simeq\ }\pi_1(M).
\tag{4}
\]

This follows by the same relative-transversality argument as (2).

The restricted map to the punctured quotient induces

\[
f_*:\pi_1(M\setminus A)\longrightarrow
\pi_1(B\setminus\{0\})\simeq G.
\tag{5}
\]

By (4), this is a representation \(\chi:\pi_1(M)\to G\). On the end it is precisely the homomorphism induced by the base of the torus fibration. If

\[
\rho:G\longrightarrow SL(2,\mathbb Z)
\]

is the linear monodromy of that torus bundle, then \(\rho\circ\chi\) extends its original end monodromy. The monodromy-extension criterion in the fundamental-group note now implies the conclusion. \(\square\)

Equivalently, the finite covering obtained by pulling back \(\mathbb C^2\setminus\{0\}\to B\setminus\{0\}\) extends over \(M\). The preceding general-position proof is the topological form of purity needed here; it avoids any assumption about sections, flatness, or the classification of isolated singular fibers.

## Projective quotient resolutions necessarily pay a divisor cost

There is also a purely algebraic obstruction to the standard quotient-resolution construction. Let

\[
Q=(\mathbb C^2\times E)/G
\]

be a singular quotient, with \(E\) an elliptic curve, and suppose its singular locus is compact. For example, this holds for a product action whose action on \(\mathbb C^2\) is free away from the origin. Let

\[
p:Y\longrightarrow Q
\]

be a projective resolution that is an isomorphism over the regular locus. Then \(Y\) contains a compact exceptional divisor, and \(H_4(Y;\mathbb R)\ne0\). Crepancy is not needed for this obstruction.

Here is the complete divisor argument. Quotient singularities are \(\mathbb Q\)-factorial. If \(p\) were small, choose a relatively ample Cartier divisor \(H\) and a curve \(C\) contracted by \(p\). Such a curve exists because a nontrivial proper resolution cannot be finite over a normal target. Some positive multiple \(m p_*H\) is Cartier. The divisors

\[
mH\quad\text{and}\quad p^*(m p_*H)
\]

agree outside the exceptional locus. Their difference is supported on exceptional divisors, of which smallness permits none. They therefore agree everywhere. Intersection with \(C\) gives \(mH\cdot C=0\), contradicting relative ampleness. Thus an exceptional prime divisor exists. It is compact because the singular set is compact and \(p\) is proper. Positivity of \(\int_D\omega^2\) proves its nonzero real homology class.

This is the argument in [Giusti–Spotti, Remark 2.3, arXiv:2309.12909v3, p. 4](https://arxiv.org/pdf/2309.12909), published as *Mathematische Zeitschrift* **308** (2024), article 61, [DOI 10.1007/s00209-024-03597-3](https://doi.org/10.1007/s00209-024-03597-3). Their proof explicitly uses a quasi-projective small resolution. The statement above retains the projectivity hypothesis rather than silently generalizing that cited argument to every analytic resolution. Quotient \(\mathbb Q\)-factoriality is also recorded in [Hein–Răsdeaconu–Şuvaina, Lemma 2.5, arXiv:1610.05239v3, p. 5](https://arxiv.org/pdf/1610.05239).

The [explicit scalar \(\mu_3\) model](primitive-tale-finite-quotient-model.md) illustrates this cost. Its metric existence does not provide a primitive counterexample: the resolution has compact exceptional surfaces.

## Isolated quotient singularities cannot be smoothed away

Schlessinger's rigidity theorem says that an isolated quotient singularity of complex dimension at least three is rigid under deformation. Hence the isolated \(\mathbb C^3/\mu_3\) germs in the scalar model cannot be replaced by smooth fibers in a local deformation of the singular quotient. Resolving that quotient and then appealing to a smoothing of its original isolated singularities does not avoid its exceptional divisors.

The original reference is Michael Schlessinger, *Rigidity of quotient singularities*, *Inventiones Mathematicae* **14** (1971), 17–26, [DOI 10.1007/BF01418741](https://doi.org/10.1007/BF01418741). The publisher metadata was accessible; the original full text was not. The precise dimension and isolation statement was checked in [Hein–Răsdeaconu–Şuvaina, arXiv:1610.05239v3, p. 2, first paragraph](https://arxiv.org/pdf/1610.05239), which explicitly invokes Schlessinger.

The isolation hypothesis matters. This does not exclude deformations of quotients with a positive-dimensional singular locus, and it does not say that every deformation of a smooth resolution retains each exceptional divisor as a complex subvariety. Nor does it classify arbitrary fillings sharing the same metric end.

## Remaining geometric gap

The theorem excludes a finite fundamental group once the TALE torus fibration extends properly and holomorphically to a normal complex surface. The existing metric end theorem alone has not supplied that extension. Establishing such an extension, or producing a filling for which it fails, is the remaining issue on this route.
