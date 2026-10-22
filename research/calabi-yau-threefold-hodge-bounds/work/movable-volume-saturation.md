# Movable volume under deformation and flop

Research date: 2026-10-16. Status: new deduction from the Wilson–Lutz deformation theorem and its geometric Weyl-group action, pending independent mathematical review. This is a direct mechanism, separate from [deformation-class-nef-volume.md](deformation-class-nef-volume.md) and from arguments using degeneration boundedness.

## Result

For a smooth projective strict Calabi–Yau threefold $X$, define

\[
\Sigma_{\mathrm{mov}}(X)
=\{\operatorname{vol}_X(D):D\in\operatorname{Pic}(X),\ [D]\in\overline{\operatorname{Mov}}(X)\cap\operatorname{Big}(X)\}.
\tag{1}
\]

Throughout this note, “big movable” means precisely the cone condition in (1). In this region, an integral class becomes nef and big on a projective smooth flop model. In particular, a multiple has no fixed divisor on the original model; movability of the system $|D|$ itself is not required. This follows from the decomposition into nef cones of small modifications in [Lutz, §2, equation (1)](https://arxiv.org/html/2410.05949v3#S2), citing Kawamata. Smoothness of the flop models is the threefold result recalled in [bounded-birational-cy-model.md](bounded-birational-cy-model.md).

**The spectrum (1) is invariant under smooth projective deformation equivalence and under projective flops.** Consequently, it is invariant under every finite chain that alternates these operations. More strongly, the set of sequences

\[
\left\{\bigl(h^0(X,mD)\bigr)_{m\geq1}:D\text{ integral, big and movable}\right\}
\tag{2}
\]

is invariant under the same operations.

Each value in (1) is a positive integer: on a nef flop model it is the integral cube of the transformed divisor. Thus the nonempty set (1) has a minimum

\[
\mu_{\mathrm{mov}}(X)=\min\Sigma_{\mathrm{mov}}(X)\in\mathbb Z_{>0},
\tag{3}
\]

which is another invariant of the entire deformation-and-flop equivalence class.

Let $\mathcal C$ be any collection of smooth projective strict Calabi–Yau threefolds. Suppose that every $X\in\mathcal C$ has an integral big movable divisor $D_X$ with $\operatorname{vol}(D_X)\leq V$, for one finite constant $V$. Then the closure of $\mathcal C$ under arbitrary finite chains of smooth projective deformations and projective flops is birationally bounded. In particular:

* One chosen movable volume on one starting threefold bounds its entire closure.
* The closure of any birationally bounded collection is birationally bounded, using the bounded smooth flop representatives constructed in [bounded-birational-cy-model.md](bounded-birational-cy-model.md).

## Generic section function

Choose a connected, sufficiently small, contractible full Kuranishi chart

\[
p:\mathcal X\longrightarrow B
\]

with central fibre $X$. It is a smooth projective family. Integral Picard classes extend over the chart and are identified by parallel transport; see [Lutz, §3.1](https://arxiv.org/html/2410.05949v3#S3.SS1). Write $\Lambda=\operatorname{Pic}(X)$, including its finite torsion subgroup, and choose a line bundle $\mathcal L_a$ for each $a\in\Lambda$. One common chart suffices: extend finitely many generators and form their tensor products.

For $m\geq1$, put

\[
q_m(a)=\min_{s\in B}h^0(X_s,\mathcal L_a^{\otimes m}|_{X_s}).
\tag{4}
\]

Cohomology semicontinuity makes the locus where the value exceeds (4) a proper closed analytic subset of $B$. There are only countably many pairs $(a,m)$. Remove all of these jumping loci, together with the countably many loci needed for the generic movable cone in [Lutz, Proposition 3.1](https://arxiv.org/html/2410.05949v3#S3.SS1). The complement is dense and nonempty by the Baire property of a complex ball.

Every point in this complement has the same section functions (4) and the same movable cone. Restriction to any nonempty open subchart leaves these generic data unchanged: a proper analytic subset has empty interior. We may therefore speak of the generic section function and generic movable spectrum of the full chart, without choosing a particular very general point permanently.

## Central movable divisor

For every integral big movable class $a$ on the central fibre,

\[
h^0(X,ma)=q_m(a)\qquad\text{for every }m\geq1.
\tag{5}
\]

To prove this, take a finite sequence of projective flops

\[
\alpha:X\dashrightarrow Z
\]

such that the strict transform $L=\alpha_*a$ is nef and big. The endpoint $Z$ is smooth. The flops extend between full Kuranishi families, after identifying their base germs. Their restrictions to very general fibres are small modifications. This is precisely the deformation input used in [Lutz, Lemma 3.3(6) and Lemma 3.4](https://arxiv.org/html/2410.05949v3#S3.SS1), citing Kollár–Mori. Strict transform under a small modification preserves every space of sections: sections are rational functions satisfying the same inequalities at the corresponding prime divisors.

Extend $L$ over the deformation family of $Z$. Choose one $k>0$ such that $kL$ is generated. Kawamata–Viehweg vanishing, base change, and properness of the support of the evaluation cokernel give one neighborhood of the central parameter on which $kL_s$ is generated. Hence $L_s$ is nef there; its constant positive cube makes it big.

On this one neighborhood, vanishing applies to every positive multiple, so

\[
h^0(Z_s,mL_s)=\chi(Z_s,mL_s)=\chi(Z,mL)=h^0(Z,mL)
\qquad(m\geq1).
\tag{6}
\]

There is no infinite sequence of shrinkings in (6). Generation of one multiple first gives nefness for the line bundle on every nearby fibre, and then vanishing gives all positive powers simultaneously. Combine (6) with preservation of sections under the central and very general small modifications. A sufficiently generic point of this neighborhood has the generic values of the original full chart. This proves (5).

The neighborhood may depend on $a$. No intersection of these divisor-dependent neighborhoods is required: each proves equality with the already defined generic values (4). Taking section growth in (5) gives

\[
\operatorname{vol}_X(a)=\operatorname{vol}_{\mathrm{gen}}(a).
\tag{7}
\]

It also proves the inclusion of the central spectra (1) and (2) into the generic spectra.

## Weyl action on generic sections

The essential additional input is [Lutz, Proposition 5.9](https://arxiv.org/html/2410.05949v3#S5.SS3). For each $w\in W_X^{\mathrm{big}}$, it constructs a birational action on the full Kuranishi family, covering an automorphism $b_w$ of its base germ. On sufficiently very general fibres,

\[
\Phi_{w,s}:X_s\dashrightarrow X_{b_w(s)}
\]

is an isomorphism in codimension one. Its strict-pushforward action on the marked integral divisor group is $w$. The identification with the reflection action is explicit in Proposition 5.7 and then extended to the group in Proposition 5.9. In these conventions,

\[
(\Phi_{w,s})_*(a_s)=(wa)_{b_w(s)}.
\tag{8}
\]

Here is the required simultaneous generic choice. Fix $w$ and shrink to an open domain $U\subset B$ on which its base germ is a biholomorphism onto an open subset of $B$. Choose $s\in U$ outside:

* all section-jumping loci used in (4);
* all their inverse images under $b_w$;
* the exceptional countable union outside which $\Phi_{w,s}$ is a small modification.

These are still countably many proper analytic subsets, so such $s$ exists. Preservation of sections under the small modification, together with (8), now gives

\[
q_m(a)=h^0(X_s,ma_s)
=h^0(X_{b_w(s)},m(wa)_{b_w(s)})
=q_m(wa)
\tag{9}
\]

for every $a\in\Lambda$ and $m\geq1$. Thus the big Wilson group preserves the generic section function, and in particular the generic volume function.

This statement concerns section growth on very general fibres. It does not assert that $W_X^{\mathrm{big}}$ preserves the cubic form or the $c_2$ pairing on the fixed central model. The generic fibre maps may be genuine flops.

## Reverse inclusion and globalization

Let $a$ be an integral big movable class on a very general fibre. [Lutz, Theorem 1.4(2), equivalently the existence assertion in Theorem 4.15(2)](https://arxiv.org/html/2410.05949v3#S4.SS4), gives $w\in W_X^{\mathrm{big}}$ such that

\[
wa\in\overline{\operatorname{Mov}}(X)\cap\operatorname{Big}(X).
\tag{10}
\]

The class $wa$ is integral. Apply (5) to it and then (9):

\[
h^0(X,mwa)=q_m(wa)=q_m(a)
\qquad(m\geq1).
\tag{11}
\]

This proves the reverse inclusion of both spectra. Hence the central and generic spectra agree exactly.

A small full Kuranishi chart is locally miniversal at every nearby fibre. Recenter the preceding argument at any of its points. Its generic section function and movable cone agree with those of the original chart, since they are unchanged on nonempty open subcharts. Therefore both spectra are constant on the full chart.

An arbitrary connected smooth projective family is locally induced from full Kuranishi charts, including when it lies entirely in a special sublocus of a larger deformation space. Thus the spectra are locally constant on its base and consequently constant along the connected family. Repeating this over every family in a finite chain gives invariance under smooth projective deformation equivalence. No Weyl action on the given special subfamily is assumed.

For a projective flop, strict transform bijects integral big movable classes and preserves all their sections. It therefore preserves both spectra directly. Induction along an arbitrary finite alternating chain completes the invariance theorem.

On a nef flop model $(Z,L)$ the sequence in (2) is exactly

\[
h^0(Z,mL)=\frac{L^3}{6}m^3+\frac{c_2(Z)\cdot L}{12}m.
\tag{12}
\]

The argument therefore preserves these section polynomials as well. The linear coefficient in (12) is computed on a nef model; it need not equal the $c_2$ pairing of the original non-nef divisor on the original model.

## Uniform birational bound

Let $Y$ belong to the deformation-and-flop closure of $\mathcal C$. Spectrum invariance supplies an integral big movable divisor on $Y$ of volume at most $V$. Flop it to a nef and big Cartier divisor $L$ on a smooth model $Z$, with

\[
0<L^3\leq V.
\tag{13}
\]

[Fujino, Theorem 1.1 and Remark 1.2](https://arxiv.org/html/0709.0332#S1), with dimension $3$ and $a=1$, make $1536L$ base point free. The published boundedness result [Borisov–Zhan Li, Theorem 3.2](https://sites.math.rutgers.edu/~borisov/pubs/pdf/BoundCICY.pdf#page=5) now applies with the base point free big divisor $1536L$, whose cube is at most $1536^3V$. It proves birational boundedness, with no $c_2$ hypothesis.

There is also an explicit bounded-degree construction. Take the Stein factorization of the map given by $1536L$:

\[
f:Z\longrightarrow\bar Z,\qquad 1536L=f^*A.
\tag{14}
\]

The morphism $f$ is birational, $\bar Z$ is normal, and $A$ is ample and generated. The canonical-form argument in [deformation-class-nef-volume.md](deformation-class-nef-volume.md) shows that $\bar Z$ is Gorenstein canonical with $K_{\bar Z}=0$ and that $f$ is crepant. [Fujino, Lemma 7.1](https://www.math.kyoto-u.ac.jp/~fujino/Fujita-type3.pdf#page=19), makes $4A$ very ample. Its embedding has degree

\[
\deg_{4A}(\bar Z)=(4A)^3=6144^3L^3\leq6144^3V.
\tag{15}
\]

A nondegenerate integral threefold in $\mathbb P^N$ has degree at least $N-2$. Hence these embeddings have

\[
N\leq6144^3V+2.
\tag{16}
\]

Bounded dimension and degree give finite-type Hilbert or Chow bounds for these integral projective images, which also proves the asserted birational boundedness. The boundedness theorem cited above provides an alternative endgame independent of this explicit embedding construction.

Finally, if the starting collection is merely birationally bounded, [bounded-birational-cy-model.md](bounded-birational-cy-model.md) provides bounded smooth flop representatives with bounded ample cubes. Strict transform gives one uniformly bounded movable volume on each original member, so the hypothesis preceding (13) holds.

## Scope

This result controls arbitrary finite chains of smooth projective deformations and projective flops, with no growth of a chosen movable volume along the chain. It does not assert volume-spectrum invariance across a singular small transition, boundedness of every original polarized model, or a universal bound for $\mu_{\mathrm{mov}}$ over all Calabi–Yau threefolds.

The proof requires full local deformation spaces when applying the Wilson group. Their use is compatible with propagation along any given smooth projective family because the final assertion is local constancy of an existence spectrum, rather than a simultaneous action on that family.

Two geometric refinements are recorded separately. The [conic-root matrix criterion](conic-root-movable-kernel.md) produces a nonbig movable class from a nonnegative rational kernel on its support; its spectral-radius-greater-than-two sector supplies movable classes that may remain big and does not supply the uniform volume budget used here. For a finite small Wilson group, the [averaged-polarization contraction](finite-small-wilson-contraction.md) has $h^{1,1}(X)=ih^{1,1}(Y)+r$ and $h^{2,1}(X)=ih^{2,1}(Y)+r$, but neither these identities nor finite averaging bounds $r$ or the polarization volume absolutely.
