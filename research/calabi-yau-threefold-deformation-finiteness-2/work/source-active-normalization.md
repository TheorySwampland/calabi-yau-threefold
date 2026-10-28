# A bounded tangent curve supplies the nef shift

Date: 2026-10-28. Status: new actual-sector deduction, awaiting independent review. The frozen stable-map packet remains unchanged. This note concerns nonnormal, reducible, and nonreduced full divisorial supports; its regular tangent-section hypothesis is explicit.

## Result

Retain the actual common-point ideal-kernel Fourier–Mukai equivalence, the proper flat family of connected reduced nodal original curves, and the bounded parameter pairs \((Y,H)\). At a noncommon nonflat source point, write the intrinsic point-sheaf sequence as

\[
0\longrightarrow i_*(\omega_S\otimes\lambda^{-1})
\longrightarrow M_x\longrightarrow I_C(-S)\longrightarrow0.
\tag{N1}
\]

Here \(S\) is the full effective Cartier support, \(C\) is the full residual lci curve, and \(\lambda\) is the actual nef relative dualizing line on \(S\). No reducedness, irreducibility, normality, or proper residual-intersection assumption is imposed in the following theorem.

**Uniform nef-shift theorem.** Suppose the actual tangent system has a section regular on the whole Cartier scheme \(S\), with effective Cartier zero curve \(A\subset S\). There is one integer \(q\ge1\), depending only on the original bounded parameter frame and the retained numerical bounds, such that

\[
\boxed{S+qH\text{ is nef on }Y.}
\tag{N2}
\]

The integer is independent of the degree, singularity, conductor, component number, and multiplicity of \(S\). The proof uses the bounded ambient ideal of \(A\). It does not assert that \(S\) is seminormal or slc, and does not extend the normal-surface Jacobian argument along a singular curve.

With \(\gamma\) the ordinary transposed curve class and \(d=H\gamma\le K\), the all-genus nef-functional estimate gives

\[
\boxed{H^2S+qH^3\le18d^2(S\gamma+qd).}
\tag{N3}
\]

Consequently an upper bound for \(S\gamma\) bounds the full support and its actual transformed point objects in this entire regular-section sector, including reducible and nonreduced supports.

There is also a uniform proper-residual intersection bound when the full \(S\) is reduced, with no irreducibility or normality assumption. Combined with the fixed-curve bounds below, this gives exact new nonnormal and reducible subcases.

**Integral proper-residual completion.** If the full \(S\) is integral and no component of \(C\) lies in \(S\), all these supports and their actual point objects are bounded. Normality, a reduced fixed tangent cycle, and Cartierness of its prime curves are unnecessary. This uses the new [source-branch conormal transport theorem](source-noncartier-multiple-hessian.md) together with the nef shift proved here; the detailed combination is in [source-conductor-movement.md](source-conductor-movement.md).

## The regular tangent curve is bounded before the support

The [actual excess-fiber calculation](source-excess-fiber.md), including its colon-sheaf correction for contained residual curves, gives

\[
\begin{gathered}
\gamma=[A]+[C],\qquad HA+HC=d\le K,\\
-b\le\chi(\mathcal O_A)\le0,\qquad1\le b\le49,\\
\omega_A\simeq\lambda|_A,\qquad
\lambda\simeq\omega_S\otimes\mathcal O_S(A).
\end{gathered}
\tag{N4}
\]

These statements retain the full curve schemes and surface multiplicities. In particular

\[
P_A(n)=(HA)n+\chi(\mathcal O_A)
\tag{N5}
\]

ranges over a finite list before any bound on \(S\). The possibly empty \(A\)'s form a bounded embedded family in the bounded projective embeddings of \(Y\).

Choose one ambient projective space \(\mathbf P^N\) after enlarging the bounded embeddings if necessary. Applied to

\[
0\longrightarrow I_{A/\mathbf P^N}
\longrightarrow\mathcal O_{\mathbf P^N}
\longrightarrow\mathcal O_A\longrightarrow0,
\]

[Stacks, Lemma 33.35.18][regularity] bounds the regularity of the first term using only \(N\) and the finite list (N5). Regularity implies generation after that twist by [Lemma 33.35.12][generation]. Thus one \(q\ge1\) makes

\[
I_{A/Y}(qH)\quad\text{globally generated}
\tag{N6}
\]

for every relevant pair \((Y,A)\). Indeed this ideal is a quotient of the ambient ideal after restriction to \(Y\). This step invokes no family of source varieties, support surfaces, or inverse Fourier–Mukai kernels.

## A quotient of the ambient ideal controls every conductor curve

Because \(A\) is Cartier on the full \(S\), there is an exact sequence on \(Y\)

\[
0\longrightarrow I_{S/Y}\longrightarrow I_{A/Y}
\longrightarrow i_*\mathcal O_S(-A)\longrightarrow0.
\tag{N7}
\]

Twisting (N7) and using (N6) proves that

\[
\mathcal O_S(qH-A)\quad\text{is globally generated}.
\tag{N8}
\]

Adjunction on the full Cartier scheme gives \(\omega_S\simeq\mathcal O_S(S)\), since \(K_Y\simeq\mathcal O_Y\). Therefore

\[
\mathcal O_Y(S+qH)|_S
\simeq\lambda\otimes\mathcal O_S(qH-A).
\tag{N9}
\]

Both factors on the right have nonnegative degree on every integral curve in \(S\). This includes curves in a nonnormal conductor, intersections of distinct support components, and reduced curves under a multiple support component. Hence \((S+qH)B\ge0\) for every integral curve \(B\subset S\).

If an integral curve \(B\subset Y\) is not contained in the support of \(S\), the effective Cartier divisor gives \(SB\ge0\), while \(qHB>0\). This proves (N2). Applying the retained [all-genus nef-functional estimate](kernel-genus-two-exclusion.md) proves (N3).

This proof addresses the missing positivity along singular curves directly. It imposes no condition on the normalization conductor and uses no intersection product of arbitrary Weil curves on a nonnormal surface.

## The remaining numerical quantity

Define the Cartier self-intersection by

\[
A^2=\deg\mathcal O_A(A),\qquad
b_A=-\chi(\mathcal O_A)\in[0,b].
\]

Adjunction on the full Gorenstein curve and (N4) give

\[
SA=2b_A-A^2,
\qquad
\boxed{S\gamma=2b_A-A^2+SC.}
\tag{N10}
\]

These identities are valid on a reducible or nonreduced full \(S\). They use Cartier intersection and degrees on the actual curves, not an undefined prime-curve pairing on a nonnormal surface. Thus a uniform lower bound

\[
A^2-SC\ge-L
\tag{N11}
\]

implies

\[
H^2S\le18K^2(2b+L+qK).
\tag{N12}
\]

The [whole-support completion criterion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) then bounds the full point objects, including torsion lines, residual schemes, and extension classes. Contained residual corrections have not been discarded in (N10)–(N11).

## Proper residual intersection on a reduced full support

Continue to assume a regular actual tangent section, and suppose that no component of \(C\) is contained in \(S\). Then \(Z=C\cap S\) is finite and

\[
\ell=\operatorname{length}Z=SC\ge0.
\]

Put \(n=h^0(S,\mathcal O_S)\). The [actual extension-algebra theorem](source-multiple-tangent.md#the-extension-family-has-at-most-one-parameter-after-isomorphism) and Cartier duality give

\[
h^1(S,I_{Z/S}\otimes\mathcal O_S(A))
=\dim\operatorname{Ext}^1_Y(I_C(-S),i_*\mathcal O_S(-A))
\le n+1.
\tag{N15}
\]

These statements hold for arbitrary full Cartier \(S\); integral support is not needed for this extension budget. Every actual tangent section lies in \(I_{Z/S}\otimes\mathcal O_S(A)\). A regular one therefore embeds \(\mathcal O_S\) into that sheaf, giving

\[
h^0(S,I_{Z/S}\otimes\mathcal O_S(A))\ge n.
\tag{N16}
\]

The generated line (N8) restricts to a generated line on the bounded Cohen–Macaulay curve \(A\). A general generating section avoids its associated primes, and multiplication by it gives an injection

\[
\mathcal O_A(A)\hookrightarrow\mathcal O_A(qH).
\tag{N17}
\]

The latter sheaves belong to a bounded family, so one constant \(B_0\) satisfies

\[
h^0(A,\mathcal O_A(A))\le
h^0(A,\mathcal O_A(qH))\le B_0.
\tag{N18}
\]

The Cartier sequence \(0\to\mathcal O_S\to\mathcal O_S(A)\to\mathcal O_A(A)\to0\) gives \(h^0(S,\mathcal O_S(A))\le n+B_0\). Apply the evaluation sequence on \(Z\), then (N15)–(N16):

\[
\begin{aligned}
\ell
&\le h^0(S,\mathcal O_S(A))
-h^0(S,I_{Z/S}\otimes\mathcal O_S(A))
+h^1(S,I_{Z/S}\otimes\mathcal O_S(A))\\
&\le n+B_0+1.
\end{aligned}
\tag{N19}
\]

If the full \(S\) is reduced, then \(n=\#\pi_0(S)\). The [regular-section connected-block lemma](source-multiple-tangent.md#a-regular-tangent-section-detects-every-connected-block) gives \(\#\pi_0(S)\le K\). It uses connectedness of the actual full transposed fiber: a connected surface block missed by both \(A\) and \(C\) would be an isolated fiber component. Every remaining block consumes positive degree of \(A\). Hence

\[
\boxed{SC\le K+B_0+1\quad
\text{for reduced full }S\text{ with proper residual intersection}.}
\tag{N20}
\]

No tangent-image-dimension restriction is used in (N20). Combining it with \(A^2\ge-L_0\) and (N3) bounds all such reduced supports by

\[
\boxed{H^2S\le18K^2(2b+L_0+K+B_0+1+qK).}
\tag{N21}
\]

For a nonreduced \(S\), equation (N19) remains true, but the algebra dimension \(h^0(\mathcal O_S)\) has not been replaced by the number of connected components. No uniform bound for that algebra is assumed.

## Fixed-curve positivity without a normal-surface pairing

The companion [local conductor note](source-active-conductor-local.md) uses only degrees of line bundles on integral curves. Choose a general actual tangent divisor \(A_2\), write its cycle as

\[
[A_2]=F+M_2,
\qquad F=\sum_R n_R[R],
\tag{N22}
\]

and choose a second general section whose divisor \(A_1\) contains no prime component of the moving cycle \(M_2\). Its restriction is a nonzero section of \(\mathcal O_R(A)\) on every reduced moving component \(R\). Therefore

\[
A\cdot M_2\ge0,
\qquad
A^2=A\cdot M_2+\sum_R n_R\deg\mathcal O_R(A).
\tag{N23}
\]

The assertion remains valid on reducible, nonnormal, and nonreduced full \(S\), provided the tangent section is regular. In particular a lower bound

\[
\deg\mathcal O_R(A)\ge-aHR
\quad\text{on every fixed prime}
\tag{N24}
\]

implies \(A^2\ge-aK\). There is no intersection of two arbitrary Weil divisors on a nonnormal surface in this argument.

The same companion identifies a class of fixed primes satisfying (N24) directly. Set

\[
\alpha_R:(I_A/I_A^2)|_R
\longrightarrow (I_R/I_R^2)/\operatorname{tors}_0.
\tag{N25}
\]

If the full \(S\) is generically singular along \(R\) and \(\alpha_R\) has generic rank one, its kernel is exactly the conormal subbundle \(\mathcal O_R(-S)\). The bounded embedded flag \((A,R)\) therefore bounds this line. Nefness of \(\lambda\) gives \(AR=\lambda R-SR\ge-SR\), so (N24) follows, even for a prime contained in the residual curve. This includes curvilinear transverse multiple tangent curves along a conductor or an intersection of support components.

For coefficient-one fixed primes, the lci curve \(A\) is generically reduced and forces \(S\) to be regular at their generic points. The earlier node-retention and constant-kernel alternatives therefore remain available under their exact source-arc hypotheses. The stronger source-transport theorem below removes the multiplicity restriction entirely when the full \(S\) is integral. The intrinsic-kernel argument (N25) remains useful for reducible full support and for curves contained in the residual scheme.

For a reduced reducible full \(S\), equations (N20)–(N24) give the same completion whenever the fixed-prime lower bounds are supplied. In particular they apply when every fixed prime is of the intrinsic-kernel type (N25), or when the additional fixed primes have both original node-branch components generically ordinary so that the stable-map symbolic-order bound applies. A branch in the nonflat source locus requires the separate divisorial-specialization compatibility stated in the local note; it is not automatically a constant kernel branch on every component of a reducible full support.

## Completion for every integral proper-residual support

Suppose now that the full \(S\) is integral, allowing nonnormality, the actual tangent system is nonzero, and no component of \(C\) lies in \(S\). Every nonzero tangent section is then regular. At every reduced fixed prime \(R\), the residual pair is generically unimodular, so the source gradient has rank one and the node Hessian gives \(\lambda R=0\).

If both original branch components meet the ordinary source open, the frozen stable-map theorem bounds the whole symbolic smoothing order. The intrinsic smoothing line is \(\mathcal O_R(A-D_R)\), with \(D_R\) the finite residual divisor. The bounded symbolic graded sheaves therefore give \(AR\ge-aHR\). This single-curve argument does not require normality of \(S\): its local elimination uses a nonzero derivative in the smooth source directions, not a nonzero derivative of the support equation in \(Y\).

If a branch component lies in \(\Sigma\), use [the source-branch transport theorem](source-noncartier-multiple-hessian.md). The horizontal generic divisorial fiber along that source branch specializes to exactly the full integral multiplicity-one \(S\). The residual unit keeps \(R\) in that divisor and gives a generically nonzero map from the transported actual conormal bundle to \(\mathcal O_R(-S_t)\). The actual relative dualizing line has constant degree zero on the product of the source arc with \(R\). At the generic transported source point, the original nodal curves are smooth for general parameter on \(R\); their source-gradient minors consequently trivialize the conormal bundle after normalization of \(R\). The nonzero quotient map gives \(SR=S_tR\le0\), and hence \(AR=-SR\ge0\).

This transport applies to every fixed multiplicity and imposes no Cartier index condition on \(R\). It uses the full integral support, rather than one component of a reducible fiber. Together the two alternatives give (N24) for every fixed prime. Equation (N23) then proves \(A^2\ge-aK\).

Outside the already bounded complete-system surface-image case, the sharper integral [actual extension budget](source-conductor-tangent.md#a-proper-residual-intersection-has-bounded-length) gives

\[
0\le SC\le K+2.
\tag{N13}
\]

Equations (N3), (N10), and (N13) give

\[
\boxed{H^2S\le
\max\{K^2,\ 18K^2(2b+aK+K+2+qK)\}.}
\tag{N14}
\]

The full-support completion criterion bounds the actual point objects. If the actual tangent system is zero, the earlier passive-support theorem already bounds the full support. Thus the integral proper-residual sector is closed in this stated sense, including empty residual curve, zero tangent-curve charge, arbitrary fixed multiplicity, and nonnormal support. The mathematical deduction remains subject to review.

## Scope still requiring a bound

The theorem requires a regular tangent section on the whole \(S\). Such a section exists when the restricted actual system is nonzero on every reduced component: avoid its finitely many kernels, and use that a Cartier hypersurface has no embedded associated prime. When the system vanishes on a component, a global regular section is not supplied by this argument. The [passive-support theorem](source-passive-residual.md) remains available once the entire active part is bounded, but that conditional result is not used to assume boundedness of the active part here.

For a reducible full support, a source arc inside \(\Sigma\) can have its generic divisorial closure specialize to a proper subcycle of \(S\). The full-integral transport theorem cannot then identify the transported normal line with \(\mathcal O_R(-S)\). Compatibility at that interface, the remaining fixed primes outside the intrinsic-kernel cases, and general contained or mixed residual corrections still require control. For a nonreduced full support, (N19) also retains the dimension of its global function algebra.

Normalization or an slc assertion is unnecessary for the nef shift, but no such singularity assertion has been proved. In particular the result does not identify the surface conductor with the actual node locus, does not bound the complete graph of the rational source Hilbert map, and does not resolve unrestricted Calabi–Yau deformation finiteness.

[regularity]: https://stacks.math.columbia.edu/tag/08AG
[generation]: https://stacks.math.columbia.edu/tag/08A2
