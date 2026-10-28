# The two node branches and the remaining tangent degree

Date: 2026-10-28. Status: new actual-incidence theorem and a precise remaining bound, awaiting independent review. The frozen reducible and nonreduced packets remain unchanged.

## Result

Retain the actual common-point ideal-kernel equivalence and the proper flat family of connected reduced nodal original curves. At a noncommon source point \(x\), let \(S\subset Y\) be the full effective Cartier divisorial support, with arbitrary reducibility and multiplicity, and let \(C\) be the full residual lci curve. Put

\[
\mathcal A=\lambda\otimes\omega_S^{-1},
\qquad T=\mathcal A^{-1}.
\tag{B1}
\]

Let \(R\subset S_{\mathrm{red}}\) be a reduced integral curve outside \(C\), on which all actual tangent sections vanish. The original source point is a node over every parameter in \(R\). Its two branches give three alternatives.

* If both branch components meet the ordinary source open, the retained stable-map theorem bounds the node smoothing order and hence the negative degree of \(\mathcal A|_R\).
* If both branches lie in the source nonflat locus \(\Sigma\), then
  \[
  \boxed{\mathcal A|_R\simeq\mathcal O_R(C\cap R),
  \qquad\deg\mathcal A|_R\ge0.}
  \tag{B2}
  \]
  Here \(C\cap R\) is an effective Cartier divisor. The full line statement requires no regular tangent section on \(S\).
* If exactly one branch lies in \(\Sigma\), the other branch defines a morphism
  \[
  \tau_R:R\longrightarrow\mathbf P(T_xX/U),
  \tag{B3}
  \]
  where \(U\) is the fixed tangent line of the \(\Sigma\)-branch. Its degree is the exact remaining quantity:
  \[
  \boxed{\deg\mathcal A|_R
  =\operatorname{length}(C\cap R)
  -\deg\tau_R^*\mathcal O(1).}
  \tag{B4}
  \]

The second alternative covers the case in which both source arcs carry \(R\) only as a generic residual curve. It does not need their horizontal divisors to cover \(S\). The third alternative is a degree of an actual marked tangent map, not the degree of an arbitrary line subbundle introduced to model the situation.

The line identities (B2) and (B4) are intrinsic. Uniform constants in the symbolic-jet and primary-curve estimates below are asserted when the embedded \(R\)'s belong to a bounded family, as they do for reduced prime components of a bounded regular actual tangent curve \(A\). No boundedness of arbitrary curves on an unbounded support is inferred from the intrinsic identities.

The [two-fixed-branch companion](source-two-branch-incidence.md) proves (B2), including the Cartier residual contact and line-bundle identities. The [local companion](source-two-branch-local.md) proves (B4), identifies which line the transported residual jet misses, and gives a new bounded-kernel criterion when two actual tangent members have different primary ideals.

## Both nonflat branches control the full support line

There are only finitely many branches of \(\Sigma\) at \(x\). If both original node branches belong to \(\Sigma\) over general \(R\), they are a fixed pair of transverse source germs. Their tangent lines \(U_1,U_2\subset T_xX\) span a constant plane \(P\).

Let \(\mathcal E\) be the actual rank-two incidence conormal bundle on \(\{x\}\times R\). Its source-gradient map has rank one everywhere on the reduced \(R\). Its image is the constant annihilator line \(P^\perp\), and its kernel \(\mathcal K\) is a line bundle. The nondegenerate node Hessian is a binary quadratic form on \(P\), valued in \(\mathcal K^\vee\). The two fixed branch directions are isotropic, so its mixed coefficient is a nowhere-vanishing section of \(\mathcal K^\vee\). Therefore

\[
\mathcal K\simeq\mathcal O_R,
\qquad\lambda|_R\simeq\mathcal O_R.
\tag{B5}
\]

The canonical torsion column \((-b,a)\), where \((a,b)=I_C\), gives a nonzero map \(T|_R\to\mathcal K\). A generator of the kernel subbundle is unimodular, so the two residual coefficients have one common Cartier factor on \(R\). Its zero scheme is exactly \(D_R=C\cap R\). Thus

\[
T|_R\simeq\mathcal O_R(-D_R),
\qquad
\mathcal O_R(S+D_R)\simeq\mathcal O_R.
\tag{B6}
\]

This proves (B2) and the exact equality \(SR=-\operatorname{length}D_R\). It retains the full equation of \(S\), including all its components and coefficients. No comparison with a transported subcycle is needed.

## One fixed branch leaves one projective tangent map

Suppose now that only one branch is generically contained in \(\Sigma\). Its fixed source germ has tangent line \(U\subset W=T_xX\). Let \(\mathcal P\subset W\otimes\mathcal O_R\) be the node plane and let \(\mathcal K\) again be the source-gradient kernel. The fixed isotropic line \(U\otimes\mathcal O_R\) lies in \(\mathcal P\).

The nondegenerate binary node form has a unique other isotropic line \(\mathcal L\). Its pairing with the fixed line gives

\[
\mathcal P=(U\otimes\mathcal O_R)\oplus\mathcal L,
\qquad
\mathcal L\simeq\mathcal K^\vee.
\tag{B7}
\]

Projection into \((W/U)\otimes\mathcal O_R\) makes \(\mathcal L\) a line subbundle of a trivial rank-two bundle. It defines (B3), with

\[
\tau_R^*\mathcal O(-1)\simeq\mathcal L,
\qquad
j_R:=\deg\tau_R^*\mathcal O(1)=\deg\mathcal K\ge0.
\tag{B8}
\]

The residual column still has exact Cartier zero divisor \(D_R\), so

\[
\mathcal K\simeq T|_R(D_R)
=\mathcal A^{-1}|_R(D_R).
\tag{B9}
\]

Taking degree proves (B4). Equivalently, the cotangent line \(\psi_{\mathrm{ord}}\) of the ordinary branch at the normalized node satisfies

\[
\psi_{\mathrm{ord}}\simeq\mathcal K,
\qquad
\mathcal A|_R\simeq
\psi_{\mathrm{ord}}^{-1}(D_R).
\tag{B10}
\]

The residual contact is not an independent unbounded term. The full residual-degree theorem gives \(HC\le K\). Since \(C\) is lci and hence Cohen–Macaulay, the retained hypersurface-separation argument gives

\[
0\le\delta_R:=\operatorname{length}D_R\le K^2HR.
\tag{B11}
\]

The issue is the upper bound for the positive degree \(j_R\).

## The transported residual jet controls a different degree

Choose the normalized \(\Sigma\)-branch arc, and let its generic full divisorial fiber specialize to \(B\le S\). Set \(D=S-B\); multiplicities are retained, so \(B,D\) may share reduced components.

The [new residual-jet transport theorem](source-nonreduced-branch-jet.md#the-residual-conormal-and-its-first-symbolic-jet) proves

\[
BR\le a_{\mathrm{res}}HR
\tag{B12}
\]

even when \(R\) enters the generic residual curve. The proof of that inequality uses the trivial transported source conormal, the full residual degree bound, and its first nonzero symbolic jet. It precedes, and is independent of, the one-prime ratio used later in that note.

The universal nef shift at the generic actual source point gives the other bound

\[
BR\ge-qHR.
\tag{B13}
\]

Nevertheless,

\[
DR=SR-BR=j_R-\delta_R-BR.
\tag{B14}
\]

Thus bounding the horizontal degree on both sides does not bound the omitted normal degree without controlling \(j_R\).

The specialized residual jet explains the missing direction. Suppose \(R\subset D\), and locally write the full support equation as \(h_S=b\,d\), with \(b\) the special horizontal factor. After dividing the source-arc incidence equations by the horizontal divisor, the special residual pair is

\[
d(a,c),
\tag{B15}
\]

where \((a,c)\) is the original residual pair and is generically unimodular on \(R\). At the first symbolic order \(r\) of \(d\), the residual jet has row \((a,c)\operatorname{in}_r(d)\). It kills precisely the node-gradient kernel generated by \((-c,a)\). Hence this first map sees the quotient of degree \(-j_R\). Even when its order and target jet are bounded, it produces an inequality in the direction

\[
BR-j_R\le a_rHR.
\tag{B16}
\]

It does not produce an upper bound for \(j_R\). This is an identity in the actual incidence presentation; no arbitrary impure-sheaf or local counterexample replaces the retained kernel hypotheses.

## A varying full primary ideal selects the support line

The [local companion](source-two-branch-local.md) gives an additional way to bound the normal degree. Suppose two general actual regular tangent curves \(A_0,A_1\) have different full primary ideals at a fixed prime \(R\). Retain the full \(R\)-primary part of \(A_1\). It is bounded by the frozen uniform colon construction.

The map from \(I_{A_0}\) to that primary quotient kills the actual support equation \(h_S\), but not the other Cartier generator at the generic point of \(R\). Pass to its first nonzero saturated normal graded layer. Its order is at most the bounded generic length of the primary curve. This produces a generically rank-one map from

\[
(I_{A_0}/I_{A_0}^2)|_R
\]

to a bounded torsion-free graded target. Its kernel is exactly the conormal subbundle \(\mathcal O_R(-S)\). Therefore \(SR\), and hence the required lower degree of \(\mathcal A|_R\), is bounded.

This criterion is useful for singular and crossing support. It also identifies its limit: at a generically regular point of a surface, equal fixed multiplicity already gives the same transverse primary ideal for every general tangent member. The criterion does not resolve that regular-component omitted case. Any fixed prime still outside the proved estimates must have the same entire primary ideal for all general tangent members.

## A unified regular-section completion criterion

Assume a regular actual tangent section exists on the full \(S\), with bounded Cartier zero curve \(A\). The new nonreduced function-algebra and mixed-residual theorems bound the full residual scheme and give

\[
SC\le2(B_0+B_1+1),\qquad S+qH\text{ nef}.
\tag{B17}
\]

Fixed primes contained in \(C\) have their lower \(AR\)-bound from the actual dualizing-line comparison. For primes outside \(C\), both ordinary branches and both \(\Sigma\)-branches are controlled as above. Mixed branches are controlled whenever their tangent degree is bounded, or one of the retained partial-transport, intrinsic-kernel, or new primary-variation criteria applies.

If these alternatives cover every fixed prime, one uniform \(a\) gives \(AR\ge-aHR\). Direct Cartier positivity of the moving cycle then gives

\[
A^2\ge-aK.
\tag{B18}
\]

The shared ordinary-curve functional yields

\[
\boxed{H^2S\le18K^2
\bigl(2b+aK+2(B_0+B_1+1)+qK\bigr).}
\tag{B19}
\]

Thus, in particular, the whole regular-section sector with no mixed ordinary/nonflat branch at an exterior fixed prime is bounded, with arbitrary reducibility, nonnormality, full multiplicity, and residual intersection retained. This is a branch condition on the actual incidence, not a list of surface formats.

## A three-mark lift preserves the path locally

There is a concrete way to make the fixed \(\Sigma\)-component survive at the chosen valuation. Select three distinct fixed smooth source points on \(\Gamma\), away from the nodes of the general original curve over \(R\). Pull the actual family to the DVR of the generic exceptional divisor of \(\operatorname{Bl}_RY\). Each chosen point is a rational smooth point of the special fiber over the residue field. Formal smoothness lifts it to a section over the completed DVR. The sections can be chosen generically in the ordinary source open and stay disjoint near the special fiber.

Add these marks to the generic ordinary Hilbert map and take a pointed stable-map limit. The marked stabilization of the actual special curve retains the \(\Gamma\)-component because its three marks are distinct. In a common semistable refinement, a mark may move to an inserted subtree, but the three corresponding marked branches remain attached at distinct points of that component. It therefore cannot be contracted by pointed map stabilization, even if its map is constant. The ordinary component on the other side has positive map degree and is also retained. The common-refinement path argument retains the full old attaching-node thickness.

This proves the local retention assertion. It does not prove that these three chosen lifts have bounded presentation over the original bounded \(Y\).

The frozen [stable-map presentation theorem](source-stable-map-presentation.md) obtains a uniform boundary valuation from a bounded family of generic classifying maps and their bounded graph resolutions over \(Y\). The [two-hyperplane marking construction](source-stable-map-tail.md) supplies its bounded marked generic families from the ordinary Hilbert incidence. The three source points just chosen lie on \(\Gamma\subset\Sigma\), where that ordinary map is not defined. Smooth local lifting does not identify their lifts with those multisections.

More explicitly, a completed-DVR section need not descend to a rational section over the function field of \(Y\). Algebraizing the lift after an étale neighborhood does not, by itself, bound the degree of a finite cover of the original \(Y\), or the graph degree of the resulting pointed classifying map. Ordering three already constructed sections would cost only a bounded permutation cover; it does not address the preceding construction of the sections.

The pointed moduli target is proper and of finite type, but those facts provide a valuative limit rather than an upper bound for its boundary contact. The latter bound in the frozen argument comes from the bounded graph. Ramification cancels in the node-thickness comparison once that graph bound is available; cancellation does not supply the missing graph bound.

Thus this marking proposal gives a useful sufficient bridge: a uniformly bounded algebraic three-mark lift selecting three distinct smooth points of the fixed component would restore the original node-order argument. The actual local lift exists, while that uniform global bridge has not been proved. Assuming it would reintroduce the marked-presentation hypothesis that the present mixed-branch problem is meant to establish.

## Why unmarked stabilization has not bounded the remaining degree

The fixed \(\Sigma\)-branch labels the ordinary branch at the persistent node. Partial normalization therefore gives an actual attaching mark, with cotangent degree \(j_R\). A stable-map model can erase unstable components carrying that mark. On a common semistable refinement, the exact comparison has the form

\[
\deg\psi_{\mathrm{actual}}-\deg\psi_{\mathrm{retained}}
=\deg E_{\mathrm{retained}}-\deg E_{\mathrm{actual}},
\tag{B20}
\]

where the effective divisors record blowups at the marked section for the two contraction maps. Each such blowup increases its model's cotangent degree by the corresponding point divisor.

Even an upper bound for the retained model's cotangent degree would still need a bound on the positive correction \(E_{\mathrm{retained}}\). The frozen unmarked stable-map boundary estimate does not already supply it. Assuming a bounded pointed lift, or assuming that these unstable marked components are absent, would add an unproved hypothesis. The residual-specialization route is separately testing whether the actual marked conormal data supply that control.

The remaining problem is therefore an actual mixed-branch tangent degree, equivalently the omitted normal degree in (B14), at a fixed prime not selected by the available bounded kernels. Both nonflat branches have been removed from this obstruction without any claim that their horizontal divisors cover the support. No universal ideal-kernel presentation or unrestricted Calabi–Yau deformation-finiteness conclusion is asserted; the structural boundary of this retained sector remains in force.
