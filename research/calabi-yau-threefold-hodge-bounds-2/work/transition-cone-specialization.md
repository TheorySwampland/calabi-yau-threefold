# Polarization spectrum under smooth deformation

Date: 2026-10-28. Status: deduction from Lutz's deformation-cone theorem, with the numerical argument given below; it awaits separate mathematical review. This gives an exact obstruction to reducing a minimum polarization by smooth deformation and reselection. It supplies no comparison across a singular extremal transition.

## Result

For a smooth connected projective threefold $X$ with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,
$$

define the integral nef-big spectrum

$$
\mathscr S_{\mathrm{nef}}(X)
=\left\{\bigl(D^3,c_2(X)D\bigr):
D\in\operatorname{Pic}(X),\ D\text{ nef and big}\right\}.
\tag{1}
$$

**Theorem.** The set $\mathscr S_{\mathrm{nef}}(X)$ is invariant under smooth projective deformation of strict Calabi–Yau threefolds. In particular,

$$
v_{\mathrm{nef}}(X)
=\min\{D^3:D\in\operatorname{Pic}(X),\ D\text{ nef and big}\}
\tag{2}
$$

and the set of second-Chern pairings attained at this minimum are deformation invariants.

The result compares numerical sets. It does not assert that parallel transport preserves the nef cone, or that one fixed divisor stays nef in every direction. An integral correction by a Wilson reflection can be necessary.

There is also a version incorporating changes of birational model. Put

$$
\mathscr S_{\mathrm{bir}}(X)
=\bigcup_{X\dashrightarrow X'\,\mathrm{smooth\ projective\ SQM}}
\mathscr S_{\mathrm{nef}}(X').
\tag{3}
$$

Here the union ranges over smooth projective small modifications, and all divisors in (1) are actual line bundles. These modifications are compositions of threefold flops. This is the spectrum obtained by taking an integral movable-big divisor and evaluating its cubic and second-Chern pairing on a nef model; no assertion about effectivity of integral non-big boundary points of the movable cone is used.

**Corollary.** The set $\mathscr S_{\mathrm{bir}}(X)$ is invariant under smooth projective deformation. Consequently, the minimum integral movable volume

$$
v_{\mathrm{mov}}(X)
=\min\{v:(v,c)\in\mathscr S_{\mathrm{bir}}(X)\}
\tag{4}
$$

and the second-Chern spectrum on its nef models are invariant under any finite sequence of smooth projective deformations and flops.

In (3), $c_2$ is evaluated on the model where the divisor is nef. The raw number $c_2(X)D$ for a movable divisor on the initial model need not be preserved by a flop.

## Input and scope

The [entry](../ENTRY.md) and [input description](../input/README.md) were read fully for this continuation beyond `609cf17`. The argument uses no additional hypothesis on the fundamental group, no cone conjecture, and none of the supplied papers beyond their already accepted role in the surrounding research.

The primary source is Wendelin Lutz, [*The Morrison cone conjecture under deformation*, arXiv:2410.05949v3, 14 September 2026](https://arxiv.org/html/2410.05949v3). Its §2 uses precisely the strict Calabi–Yau hypotheses above. The inputs needed here are:

* Lemma 3.3: the central nef-big cone is contained in the very general nef-big cone.
* Theorem 1.4(1), equivalently Theorem 4.15(1): every very general nef-big class has a translate in the central nef-big cone under the small Wilson Weyl group.
* Corollary 4.14 and §4.5: small Wilson reflections are integral and are realized by parallel transport and isomorphisms.
* The relative nef-model construction in the proof of Theorem 4.15(2), before its final reversal of the type-A flops: a movable-big generic class acquires a nef model in a smooth family whose central fibre is a smooth small modification of the original central fibre.

The newer [*Reflection groups on smooth projective threefolds*, arXiv:2610.32450v1, Theorem 1.1](https://arxiv.org/html/2610.32450v1) extends the cone theorem to a wider smooth setting. The strict Calabi–Yau version above already suffices.

## Integral nef-big comparison

Work first over a sufficiently small Kuranishi polydisc of $X$. Unobstructedness makes this base smooth. The vanishing of $H^1(\mathcal O_X)$ and $H^2(\mathcal O_X)$ identifies the integral Picard groups of the fibres with their degree-two integral cohomology and allows line bundles to extend after shrinking the base. Choose a marking of this local system.

Let $X_g$ be a very general fibre. A central integral nef-big class $D$ is nef on $X_g$. Its cubic stays positive, so it remains big. The relative tangent bundle and the cup product give

$$
D_g^3=D^3,
\qquad c_2(X_g)D_g=c_2(X)D.
\tag{5}
$$

This proves $\mathscr S_{\mathrm{nef}}(X)\subseteq\mathscr S_{\mathrm{nef}}(X_g)$.

For the reverse inclusion, take an integral nef-big class $L$ on $X_g$. Lutz's theorem gives $w\in W_X^{\mathrm{sm}}$ with

$$
D=w(L)\in\operatorname{Nef}(X)\cap\operatorname{Big}(X).
\tag{6}
$$

A generating reflection has the form

$$
\sigma_E(x)=x+(x\cdot\ell_E)[E],
\qquad E\cdot\ell_E=-2,
\tag{7}
$$

where $E$ is an elliptic quasi-ruled surface and $\ell_E$ is its integral fibre class. Thus (7) preserves the integral divisor lattice and is an involution. A product of these reflections also sends integral line-bundle classes to integral line-bundle classes. Torsion classes have zero intersection numbers and cause no numerical ambiguity.

Each small reflection is a composite of parallel transport in smooth families and the map induced by an isomorphism of smooth fibres. Cup products and the Chern classes of the relative tangent bundle are preserved by both operations. Therefore

$$
(wL)^3=L^3,
\qquad c_2(X)(wL)=c_2(X_g)L.
\tag{8}
$$

Together, (6) and (8) prove the reverse inclusion and hence

$$
\mathscr S_{\mathrm{nef}}(X)
=\mathscr S_{\mathrm{nef}}(X_g).
\tag{9}
$$

No finiteness of the Wilson group is required. A group element is a finite word, and the result needs existence of the correcting word, not a bound on its length.

## From a germ to a family

Equation (9) applies at every point of a smooth deformation space. The local Kuranishi charts are complete at nearby points, and two overlapping charts have common very general fibres: the excluded jumping loci form a countable union of proper closed analytic subsets. Applying (9) in both charts identifies their numerical spectra. This proves local constancy at every fibre, including fibres inside a jumping locus.

Chaining overlapping charts proves the theorem for any connected smooth projective family, and for a finite chain of such families. This does not require a global marking. Changing a marking introduces monodromy, which preserves the cubic and $c_2$ pairing. Nor need the correcting reflections be monodromies of the particular family under consideration; they occur in the local deformation geometry, and the conclusion concerns the unmarked numerical sets (1).

The minimum in (2) exists because an ample integral divisor exists and every nef-big integral divisor has positive integral cubic. Equality of the sets then proves the minimum and its accompanying second-Chern assertions.

## Nef model of a movable divisor

For clarity, the relevant numerical invariant of an integral movable-big divisor $M$ is defined on a smooth nef model $X'$. If $M'$ denotes its transform there, Kawamata–Viehweg vanishing and Riemann–Roch give, for every integer $m\ge1$,

$$
h^0(X',mM')
=\frac{(M')^3}{6}m^3
+\frac{c_2(X')M'}{12}m.
\tag{10}
$$

Sections are unchanged by a small modification: on the common codimension-one open set, they are the same rational sections satisfying the same divisorial pole conditions. Consequently, two nef models of the same integral movable-big divisor have identical left sides in (10) for every $m$, and hence identical two coefficients. Thus the pair in (3) is independent of the chosen nef model of that divisor.

We now compare a central fibre $X$ with a very general deformation $X_g$.

First, a finite flop chain $X\dashrightarrow X'$ deforms to a chain of relative small modifications between smooth families; this is the deformation-of-flops input used in Lutz's Lemmas 3.3 and 3.4. A nef-big integral divisor on $X'$ extends and remains nef-big on a very general fibre $X'_g$. Its two intersection numbers are unchanged by (5). Hence

$$
\mathscr S_{\mathrm{bir}}(X)
\subseteq\mathscr S_{\mathrm{bir}}(X_g).
\tag{11}
$$

For the converse, take a smooth small modification $X_g\dashrightarrow Z_g$ and an integral nef-big divisor $L$ on $Z_g$. Transfer $L$ as an integral movable-big class $M_g$ to $X_g$. Apply the relative construction in the proof of Lutz's Theorem 4.15(2). At the stage before the construction undoes its central type-A flops, it gives a smooth projective family $\mathcal X'$, a smooth central fibre $X'$ birational to $X$ by flops, and an integral divisor $M'$ which is relatively nef and big.

The smoothness here is part of that construction's scope. Its case (a), called type A, uses deformation of a smooth threefold flop and restricts to a flop on every fibre; the deformation-of-flops theorem is also invoked in Lutz's Lemma 3.3(6), citing Kollár–Mori, Theorem 11.10, and in Lemma 3.4. Its case (b), called type B, explicitly states that the target is again a smooth family and the central fibre is isomorphic to the preceding one. Smooth threefold flops preserve smoothness. Inductively the central and sufficiently nearby fibres therefore stay smooth, and projectivity over the base is preserved by these relative flops. The last nef-model stage precedes the additional flop $\Theta_D$ used in the source to return to a family with central fibre isomorphic to $X$. We stop before that additional operation. Thus the argument never enlarges (3) to include possibly singular terminal models.

On a very general fibre, $M'_g$ and $L$ correspond under small modifications, so their section spaces agree for every multiple. They are both nef and big on their respective smooth models. Equation (10) therefore yields

$$
(M'_g)^3=L^3,
\qquad c_2(X'_g)M'_g=c_2(Z_g)L.
\tag{12}
$$

The smooth family $\mathcal X'$ transports these numbers to its central nef-big divisor $M'_0$. Thus the original pair belongs to $\mathscr S_{\mathrm{nef}}(X')$, proving the reverse inclusion in (11).

This argument uses the actual relative nef-model construction. Preservation of the movable cone by the big Weyl group alone would not imply preservation of the raw cubic or raw second-Chern pairing on the original model, because big reflections can involve flops on general fibres.

The same overlap argument as above now proves deformation invariance of (3). Only countably many integral divisor classes and finite flop chains are involved, so the necessary generic choices can be made simultaneously. Birational invariance of (3) is immediate by concatenating small modifications. This proves the corollary, including (4).

## Consequence for partial transition

Let $X\to Z\rightsquigarrow W$ be an actual projective partial transition of the type constructed in [the coloop partial-transition note](coloop-partial-transition.md), with smooth strict Calabi–Yau source and endpoint. Once $W$ is smooth, subsequent smooth deformation, even combined with flops and polarization reselection, leaves $\mathscr S_{\mathrm{bir}}(W)$ unchanged. In particular, any small-volume nef-big class found after those operations already has the same volume and nef-model second-Chern pairing on some smooth small modification of $W$.

This rules out a specific strategy for improving the endpoint's minimum movable volume: enlarging its nef or movable cone by smooth deformation cannot create a new numerical minimum. It can change which integral classes realize the existing numbers. An ample class on a general fibre may correspond only to a nef-big class on a special fibre, so no invariance of the ample spectrum is asserted.

The theorem does not compare $\mathscr S_{\mathrm{bir}}(X)$ with $\mathscr S_{\mathrm{bir}}(W)$ across the intervening singular fibre. When the partial transition has positive Picard-rank drop, $X$ and $W$ cannot be fibres of a smooth proper family: their second Betti numbers differ. The Kuranishi-family hypothesis needed for the reflection argument is then absent. Flop termination and local rational polyhedrality inside the big cone do not repair this missing deformation identification or provide a numerical bound for a new endpoint class.

Accordingly, a controlled endpoint polarization still requires a comparison across the singular smoothing itself, or a direct construction on the endpoint. The result here isolates the smooth deformation stage completely: it preserves the relevant minimum and its full nef-model second-Chern spectrum, without a bound on the number of disappearing walls or on the correcting flop/reflection sequence.
