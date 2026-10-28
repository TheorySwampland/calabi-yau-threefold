# Conductor and movement on an integral full support

Date: 2026-10-28. Status: new integral nonnormal support theorem, awaiting independent review. The support is not assumed seminormal, demi-normal, or semi-log-canonical. Earlier notes remain unchanged.

## Result

Retain the actual common-point ideal-kernel equivalence and bounded parameter pairs \((Y,H)\). At a noncommon nonflat source point assume:

* The full divisorial support \(S\subset Y\) is integral, with coefficient one; normality is not required.
* The residual lci curve \(C\) has no component in \(S\).
* The actual first-order tangent system is nonzero.

Every nonzero tangent section is regular on integral \(S\). For a general section let \(A\subset S\) be its actual Cartier zero curve, and write its cycle as
\[
[A]=F+M,\qquad F=\sum_R n_RR,
\tag{C1}
\]
where \(F\) records all fixed prime curves with their full generic multiplicities and \(M\) is the remaining effective moving cycle. Neither \(F\) nor any of its primes is assumed Cartier or \(\mathbf Q\)-Cartier on \(S\).

The retained identities are
\[
HA+HC=d\le K,\qquad
b_A=-\chi(\mathcal O_A)\in[0,b],\qquad
\omega_A\simeq\lambda|_A,\qquad
S\gamma=2b_A-A^2+SC.
\tag{C2}
\]
Here \(1\le b\le49\), and \(A^2=\deg\mathcal O_A(A)\) is a Cartier intersection.

**Theorem.** All these full supports \(S\), and their actual transposed point objects, are bounded in the original parameter frame. There is a constant \(c\) such that
\[
A^2\ge-cK.
\tag{C3}
\]
With \(q\) from [the uniform tangent-ideal nef shift](source-active-normalization.md), one may consequently use
\[
\boxed{H^2S\le
\max\{K^2,\ 18K^2(2b+cK+K+2+qK)\}.}
\tag{C4}
\]

The proof bounds intersections with the actual Cartier \(A\); it never multiplies arbitrary Weil curves on a nonnormal surface. The new source-transport theorem treats a branch contained in the nonflat locus, while the stable-map theorem treats two ordinary branch components. Direct positivity of the moving cycle then sums the estimates without normality.

The zero tangent system is already bounded by the [passive-support theorem](source-passive-residual.md), with no active part. Thus the combined results bound the entire full integral proper-residual support sector, including arbitrary nonnormality.

The separate conductor estimate (C17) retains the additional reduced-fixed-cycle hypothesis. The intrinsic conormal-kernel lemma (C19)–(C22) is retained as a tool for reducible supports, where full source transport need not apply.

## Coefficient one excludes the generic conductor locus

Let \(R\) be a coefficient-one component of the actual lci curve \(A=(h,k)\), where \(h=0\) is the full \(S\). At the generic point of \(R\), the ambient local ring
\(\mathcal O_{Y,\eta_R}\) is regular of dimension two, and the cycle coefficient is
\[
\operatorname{length}\mathcal O_{Y,\eta_R}/(h,k)=1.
\tag{C5}
\]
Therefore \((h,k)\) is the maximal ideal, and the classes of \(h,k\) form a basis of its cotangent space. In particular \(S=(h)\) is regular at \(\eta_R\).

Thus no coefficient-one fixed curve is a generic nonnormal curve of \(S\). More generally, if a Cartier section cuts a curve along the generic singular locus of a reduced hypersurface, its coefficient there is at least two. At such a point \(h\) lies in the square of the ambient maximal ideal, so \((h,k)\) cannot have colength one.

This elementary statement is enough for the generic normal-coordinate calculation along each fixed \(R\). It does not assert that \(S\) is normal at every point of that curve.

## The local coefficient-one estimate does not need normality

The local statement is recorded in the companion [active-conductor calculation](source-active-conductor-local.md). The hypotheses used in its application here are worth separating.

Since \(C\cap S\) is finite, no fixed \(R\) is contained in \(C\). The source gradient has rank one on all of \(R\), so the original curve has a node at \(x\) over every parameter in \(R\). The actual node Hessian gives
\[
\lambda^{\otimes2}|_R\simeq\mathcal O_R.
\tag{C6}
\]
The coefficient-one conductor calculation on the Gorenstein curve \(A\), using \(\omega_A=\lambda|_A\), has two alternatives.

* If \(R\) meets the rest of \(A\), then \(R\) is smooth rational. Its component conductor has degree two, and the zero divisor \(B_R\) of \(dh:\mathcal O_R(-S)\to N_{R/Y}^{\vee}\) has degree at most two.
* If \(R\) is isolated in \(A\), it is Cartier on \(S\). The singular arithmetic-genus-one alternative is permitted; the regular-sequence calculation applies on its normalization.

These statements concern \(A\), finite duality, and the ambient conormal presentation. Their proofs do not require normality of the surface. See [the coefficient-one curve-conductor argument](source-nonzero-pencil.md#the-coefficient-one-conductor-has-degree-two).

There are then three ways to obtain a uniform lower bound for \(AR\).

First, if both actual source branch components meet the ordinary source open, the [stable-map retained-path theorem](source-tail-hilbert-limit.md#both-ordinary-branch-components-retain-the-full-path) bounds the discriminant's generic symbolic order along \(R\). The fixed-order symbolic-jet sheaves of the bounded embedded curves are bounded. With the exact smoothing line
\[
\mathcal L_R=\mathcal O_R(A-D_R),\qquad D_R=C\cap R,
\tag{C7}
\]
the [symbolic-jet estimate](source-pencil-discriminant.md#a-bounded-order-jet-controls-the-actual-intersection) gives
\[
AR\ge-a\,HR.
\tag{C8}
\]
Only the single-curve estimate is used here; the normalization assumption in that note's summation is replaced below.

Second, if the quadratic discriminant jet is nonzero, the same estimate applies with order two, regardless of whether one source branch lies in \(\Sigma\).

Finally, suppose a source branch lies in \(\Sigma\) and the quadratic jet vanishes. The nonflat-arc factorization uses integrality and coefficient one of the full \(S\): the horizontal divisorial factor of the source arc specializes to the entire \(S\). Thus the constant source branch is killed by the actual tangent system. It is the kernel isotropic branch in the local node calculation.

For a smooth rational \(R\) meeting the rest of \(A\), the exact finite-defect calculation gives
\[
AR=j-e+\delta,\qquad
j\ge0,\quad e\le\delta+\deg B_R,\quad \deg B_R\le2,
\tag{C9}
\]
where \(\delta=\deg D_R\). Hence \(AR\ge-2\). For an isolated Cartier \(R\), the graded regular-sequence version has \(e\le\delta\), and gives \(AR\ge0\). These are the estimates in [the retained-path note](source-tail-hilbert-limit.md), with the normality assumption removed only after checking that each invoked local statement uses the ingredients just listed.

Since \(HR\ge1\), all cases give one uniform constant
\[
\boxed{AR\ge-c\,HR.}
\tag{C10}
\]
The full-integral multiplicity-one hypothesis is essential in the third case. It is not replaced by reducedness of one component of a reducible full support. The next section removes the coefficient-one restriction for the main integral theorem.

## Source transport controls every fixed prime

Let now \(R\) be any reduced fixed prime, with arbitrary coefficient \(n_R\) in \(A\). Proper residual intersection gives \(R\not\subset C\). At its generic point, the residual equation pair has a unit. Vanishing of every directional determinant forces the source gradient to have rank one; the rank condition extends over the whole reduced \(R\). The original family is nodal, so
\[
\lambda R=0.
\tag{C10a}
\]

If both original branch components meet the ordinary source open, the stable-map retained-path theorem bounds the entire symbolic discriminant order along \(R\). The exact smoothing line is still (C7): its construction uses a nonzero map of line bundles on the reduced \(R\), not the coefficient of \(R\) in \(A\).

The first symbolic order is at least two even when \(S\) is singular at the generic point of \(R\). A residual unit permits incidence generators with \(f(x,y)=h(y)\) and \(g(x,y)=0\). Eliminate the **source** coordinate with nonzero derivative of \(f\). The remaining equation has zero source gradient on \(R\), so its critical value and first parameter derivative vanish. This does not require \(dh\ne0\). The symbolic graded sheaves and their boundedness depend only on \(R\subset Y\), where the ambient \(Y\) remains smooth. Consequently (C8) holds for this arbitrary fixed prime.

If one original branch component lies in \(\Sigma\), apply [the source-transport theorem](source-noncartier-multiple-hessian.md#result). Its precise hypotheses are the full integral multiplicity-one \(S\), the projective integral \(R\not\subset C\), and (C10a). It proves
\[
AR\ge0.
\tag{C10b}
\]

For clarity, this conclusion is independent of the parameter Hessian rank. The branch lies on one fixed source curve \(\Gamma\subset\Sigma\), and \(\Gamma\times R\subset\mathcal Z\). Transport the source point along its DVR branch. The horizontal closure of the generic divisorial fiber specializes to exactly the full \(S\), so its divisor degree on \(R\) remains \(SR\). The residual unit persists, keeping a generically nonzero conormal map to \(\mathcal O_R(-S_\eta)\).

The transported relative dualizing line has degree zero on the normalization of \(R\). At a generic source point on \(\Gamma\), the original curve is smooth there for general parameter in \(R\). A nonzero gradient minor is therefore a nowhere-zero section of that degree-zero line. All minors are constant multiples, making the transported rank-two source conormal trivial. Its nonzero map to \(\mathcal O_R(-S_\eta)\) gives \(-S_\eta R\ge0\). Since \(S_\eta R=SR\) and \((S+A)R=0\), this is (C10b).

No normality of \(S\), Cartier index of \(R\), or fixed coefficient enters that transport. The two branch alternatives are exhaustive, so after choosing one uniform \(c\),
\[
\boxed{AR\ge-c\,HR
\quad\text{for every fixed prime }R.}
\tag{C10c}
\]

## Movement gives positivity without a Weil intersection product

Choose two general tangent sections, with divisors \(A_1,A_2\) and moving cycle \(M_2\) in the second. By definition of the fixed cycle, one can choose \(A_1\) to contain no prime component of \(M_2\): there are finitely many such primes, and none is fixed.

The Cartier section defining \(A_1\), restricted to the normalization of each reduced component of \(M_2\), is nonzero. Its zero divisor is effective. Therefore, with every cycle multiplicity retained,
\[
A M_2=\deg\bigl(\mathcal O_S(A)|_{M_2}\bigr)\ge0.
\tag{C11}
\]
This argument makes sense on a nonnormal, reducible, or nonreduced full support whenever a regular tangent section exists. It uses only the degree of a line bundle on curves.

Because \([A_2]=F+M_2\), the Cartier degree is additive:
\[
A^2=A M_2+\sum_R n_RAR.
\]
Using (C10c) and the full degree budget,
\[
\boxed{A^2\ge-c\sum_R n_RHR\ge-c\,HA\ge-cK.}
\tag{C12}
\]
No normal-surface intersection form, normalization discrepancy, or slc assumption occurs in this summation.

## Conversion to full support boundedness

The [ambient tangent-ideal theorem](source-active-normalization.md) gives one uniform \(q\) with \(S+qH\) nef. Its proof works on the full Cartier support: boundedness of \(I_A(qH)\) gives a generated quotient \(\mathcal O_S(qH-A)\), and
\[
\mathcal O_Y(S+qH)|_S
\simeq\lambda\otimes\mathcal O_S(qH-A)
\tag{C13}
\]
is nef even along a conductor curve.

For proper residual intersection, the actual extension-space calculation gives either the already-bounded complete-system surface-image case or
\[
0\le SC\le K+2.
\tag{C14}
\]
It uses Gorenstein duality and the full actual Ext group, so it also permits nonnormal integral \(S\).

Combining (C2), (C12), and (C14),
\[
S\gamma\le2b+cK+K+2.
\]
The all-genus nef-functional estimate applied to \(S+qH\) proves (C4). The [whole-support completion criterion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) then bounds the torsion lines, residual schemes, and extension middle terms. This proves the theorem.

## A bounded transverse conductor correction

Assume additionally in this section that the fixed cycle is reduced. Then there is a direct normalization estimate. A general actual \(A\) is reduced: off its fixed cycle, Bertini in characteristic zero makes the general moving divisor generically reduced on the regular locus; no conductor prime is fixed by (C5), so a general member contains no such prime. Every fixed coefficient is one. Hence \(A\) is generically reduced on every component, and its Cohen–Macaulay property excludes a zero-dimensional nilpotent remainder.

Let
\[
\nu:\overline S\longrightarrow S,\qquad
\mathcal D=\nu_*\mathcal O_{\overline S}/\mathcal O_S.
\tag{C15}
\]
The quotient \(\mathcal D\) is pure of dimension one: both \(\mathcal O_S\) and the finite pushforward of the normal surface's structure sheaf are Cohen–Macaulay of dimension two, so the depth lemma gives depth at least one for \(\mathcal D\). A general \(A\) contains no component of its support and is therefore a nonzerodivisor on it.

Tensor the normalization sequence with \(\mathcal O_A\). The Tor term vanishes, giving
\[
0\longrightarrow\mathcal O_A
\longrightarrow\nu_*\mathcal O_{\nu^*A}
\longrightarrow\mathcal D|_A\longrightarrow0.
\tag{C16}
\]
The Cartier curve \(\nu^*A\) on the normal \(\overline S\) is generically reduced, hence reduced. Its number of irreducible components is at most its degree for the ample \(\nu^*H\), which is \(HA\). Thus
\[
\chi(\mathcal O_{\nu^*A})
\le h^0(\mathcal O_{\nu^*A})
\le HA.
\]
Taking Euler characteristics in (C16),
\[
\boxed{0\le
\operatorname{length}(\mathcal D|_A)
=A[\mathcal D]_1
\le HA+b_A\le K+b.}
\tag{C17}
\]

This bounds the actual transverse conductor correction in the normalization formula from [source-conductor-tangent.md](source-conductor-tangent.md#the-normalization-and-conductor-correction):
\[
K_{\widetilde S}\,\pi^*A
=K_SA-2A[\mathcal D]_1.
\tag{C18}
\]
It does not bound \(\chi(\mathcal D)\), the resolution term \(\tau\), or the degree of conductor curves disjoint from a general tangent member. Those terms are unnecessary for the proof of (C12).

## A rank-one conormal map controls a multiple conductor prime

There is a second boundedness mechanism along a fixed prime \(R\) where \(S\) is singular at the generic point. It is established in [the local companion](source-active-conductor-local.md) and does not require that \(R\) have coefficient one in \(A\).

The embedded flags \(R\subset A\subset Y\) are bounded. The actual lci curves \(A\) have finitely many Hilbert polynomials, and their reduced integral prime components have bounded degree and arithmetic genus. On such a flag, form the canonical map
\[
\alpha_{\mathrm{tf}}:
\mathcal E_R:=(I_A/I_A^2)|_R
\longrightarrow
\mathcal Q_R:=(I_R/I_R^2)/(\text{zero-dimensional torsion}).
\tag{C19}
\]
These are bounded sheaves and a bounded morphism. Torsion removal is finite-type data: the length of the zero-dimensional torsion is bounded by the zeroth cohomology of a fixed twist of the bounded coherent sheaf, and finite relative Quot schemes contain the resulting quotients.

The nested Cartier embeddings \(A\subset S\subset Y\) give a locally split exact sequence
\[
0\longrightarrow\mathcal O_R(-S)
\longrightarrow\mathcal E_R
\longrightarrow\mathcal O_R(-A)\longrightarrow0.
\tag{C20}
\]
The first line is a subbundle even when the image of its equation in the ambient conormal of \(R\) is zero. Since \(S\) is generically singular along \(R\), that image is zero at the generic point. It is therefore zero in the torsion-free target \(\mathcal Q_R\) everywhere.

If \(\alpha_{\mathrm{tf}}\) has generic rank one, its induced map from the line quotient in (C20) to \(\mathcal Q_R\) is generically nonzero. It is injective, because \(R\) is integral and \(\mathcal Q_R\) is torsion-free. Thus
\[
\boxed{\ker\alpha_{\mathrm{tf}}=\mathcal O_R(-S).}
\tag{C21}
\]

Kernels of this finite-type morphism family are bounded after flattening and base-change stratification. Hence \(\mathcal O_R(-S)\) is bounded. The dualizing lines of the bounded lci curves \(A\) are bounded as well, and adjunction gives
\[
\mathcal O_R(A)
\simeq\omega_A|_R\otimes\mathcal O_R(-S).
\tag{C22}
\]
Consequently \(AR\) is bounded on both sides for these primes. This argument identifies an actual line subbundle in a bounded conormal presentation; it does not attempt to bound an arbitrary quotient line by its rank.

If the generic rank in (C19) is zero, both local equations \(h,k\) lie in the square of the maximal ideal of the regular two-dimensional ring \(\mathcal O_{Y,\eta_R}\). Their complete-intersection quotient has length at least four. Indeed it has length at least the length three of the quotient by the maximal-ideal square; equality would make the two-generated ideal \((h,k)\) equal that square, which requires three generators. Therefore every fixed prime in the singular locus with actual coefficient two or three automatically has rank one and is covered by (C21).

The main integral theorem now needs no rank assumption in (C19), because source transport treats all fixed primes outside \(C\). The intrinsic kernel lemma remains useful beyond that theorem: it works for reducible or nonreduced full supports as well, whenever the stated rank-one condition identifies the support line. Combined with (C11), control of the other fixed primes and of \(SC\) would give a corresponding degree bound there. No claim that the general \(A\) is reduced, or that (C17) holds, follows from the rank-one condition alone.

## What this does and does not say about singularities

Simplicity does not directly distinguish a normal integral surface from a nonnormal integral surface: the torsion line has
\[
\operatorname{End}_S(T)=H^0(\mathcal O_S)=\mathbf C
\]
in either case. The exact Ext/Euler identities constrain the combined normalization expression
\(\chi(\mathcal O_{\widetilde S})+\tau-\chi(\mathcal D)\); they do not separately eliminate its conductor terms.

The actual original family is nodal for its projection to \(Y\). The nonflat support \(S\) belongs to the opposite projection. No implication from that nodality to seminormality or slc singularities of \(S\) is asserted.

The new theorem avoids that implication. It uses the full-integral source-transport alternative, bounded symbolic jets for ordinary branches, direct positivity of the moving cycle, and the nef shift supplied by the bounded actual curve ideal. It imposes no multiplicity restriction on the fixed tangent cycle.

For a reducible full \(S\), (C11) and the uniform nef shift remain valid. The unresolved issue is then componentwise control of \(AR\). A source arc in \(\Sigma\) may specialize its horizontal divisorial factor to only a sub-divisor of \(S\), and the fixed parameter curve may instead lie in the residual part of the generic arc fiber. Full source transport therefore cannot be copied componentwise without a compatibility proof. This is the remaining full-support compatibility issue; the integral theorem already handles multiply occurring fixed primes outside \(C\).

No unrestricted kernel-existence theorem or Calabi–Yau deformation-finiteness statement is claimed.
