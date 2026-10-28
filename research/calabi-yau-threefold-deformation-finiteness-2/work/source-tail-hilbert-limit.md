# Hilbert branch limits and retention of the node path

Date: 2026-10-28. Status: new actual-sector comparison and boundedness deduction, awaiting independent review. This note uses the bounded stable-map presentation in [source-stable-map-presentation.md](source-stable-map-presentation.md). It does not extend the rational Hilbert map across the nonflat locus, and leaves all earlier notes unchanged.

## Result

Retain the actual ideal-kernel sector. Write

\[
\varphi:X\dashrightarrow\mathcal H,
\qquad U=X\setminus\Sigma,
\tag{T1}
\]

for the ordinary Hilbert map to its bounded projective Hilbert closure. Its restriction to \(U\) is an isomorphism onto an open subset. The original proper nodal family is \(\mathcal Z\to Y\), with fibers \(C_y\subset X\).

Three conclusions distinguish morphisms from their stable-map replacements.

* Maps from the normalizations of the components of an original nodal fiber descend to that fiber precisely when the two branch values agree at every node. For the actual first-order limits below, agreement means equality of the corresponding projective tangent sections. The two values are generally different in the remaining constant-complementary-branch configuration.
* If both components carrying a specified original node have generic points in \(U\), their strict transforms in a common semistable refinement carry nonconstant maps to \(\mathcal H\). The entire path replacing that node is retained in the stable-map domain. The actual node's symbolic normal order is consequently bounded by the stable-map valuation theorem, even when its two branch values differ.
* This retention criterion, together with the exact residual-contact calculation, bounds the full smooth integral proper-residual support sector. The final addendum gives two normal-surface extensions requiring Cartierness only of multiply occurring fixed primes not already controlled by a whole contained Cartier residual curve. Coefficient-one Weil fixed primes are included there.

The last conclusion includes a completely fixed tangent system of zero charge. It uses a regular-sequence calculation on a possibly singular Cartier fixed curve, rather than assuming that curve is smooth.

## The two Hilbert branch values

At a noncommon point \(x\), assume for this discussion that the full divisorial fiber \(S\) is integral and that the residual curve \(C\) meets \(S\) properly. Locally the fiber ideal is \((ha,hb)\), with \(S=(h)\) and \(I_C=(a,b)\). The actual tangent map is

\[
k:T_xX\longrightarrow H^0(S,\mathcal A),
\qquad \mathcal A=\lambda\otimes\omega_S^{-1}.
\tag{T2}
\]

If a source branch through \(x\) is generically ordinary and has tangent \(v\) with \(k_v\ne0\), the [actual flat-limit calculation](source-excess-fiber.md) gives its Hilbert limit

\[
Q_v=C\cup A_v,
\qquad A_v=V_S(k_v).
\tag{T3}
\]

The parameter curve is normalized before taking this DVR limit. Properness of \(\mathcal H\) gives a unique limit on that normalized branch; it does not identify the limits of two different branches.

For nonzero sections, the map

\[
\mathbf P(V)\longrightarrow\operatorname{Hilb}(Y),
\qquad [k_v]\longmapsto[C\cup A_v]
\tag{T4}
\]

is injective on geometric points. Removing \(C\) recovers a dense open of the Cartier divisor \(A_v\), and hence recovers \(A_v\) on the integral surface. Equal divisors are defined by proportional sections because the only units on the projective integral \(S\) are constants. The union construction is a flat family: \(C\cap A_v=C\cap S\) is the same finite scheme for every nonzero section.

Therefore, when both tangent sections are nonzero,

\[
Q_{v_+}=Q_{v_-}\quad\Longleftrightarrow\quad
[k_{v_+}]=[k_{v_-}]\text{ in }\mathbf P(V).
\tag{T5}
\]

At a fixed rational component \(R\), the zero-quadratic-Hessian splitting labels the kernel node branch and the complementary branch. At a general point of \(R\), the divided tangent covector kills the first branch and is nonzero on the second. Thus, if both global tangent sections are nonzero, they cannot be proportional. In the genuinely escaping constant-complement case, the kernel branch direction is nonconstant; since \(\dim V\ge2\), it avoids \(\mathbf P(\ker k)\) generically. Consequently the two limits in (T5) are different there.

More generally, let every component of a given nodal \(C_y\) meet \(U\). The rational Hilbert map extends uniquely on the normalization of each component. These component maps descend to a morphism \(C_y\to\mathcal H\) if and only if their values agree at each pair of points over a node. This follows directly from the local nodal ring: regular functions on the two normalized branches descend precisely when their constant values coincide. If a component lies in \(\Sigma\), no component map is supplied by this normalization argument. If \(k_v=0\), formula (T3) is unavailable, even when the normalized branch has a unique higher-order Hilbert limit.

## A bounded generic map and its stable limit

For general \(y\), the smooth original \(C_y\) is the normalization of the corresponding integral curve in the bounded universal Hilbert incidence. The map to \(\mathcal H\) is finite birational onto that image. Its degree for the fixed Hilbert polarization is consequently bounded. The original genus is bounded and at least two. These facts yield the proper finite-type stable-map targets and bounded generic classifying maps in [source-stable-map-presentation.md](source-stable-map-presentation.md#uniform-total-map-degree).

Let \(R\subset Y\) be a bounded embedded parameter curve and take the DVR of the generic exceptional divisor of \(\operatorname{Bl}_RY\). Suppose the specified original node has equation

\[
uv=\pi^k\cdot\text{unit}.
\tag{T6}
\]

The integer \(k\) is its generic symbolic normal discriminant order. Stable-map properness gives a limit of the generic normalization map after a finite extension of the DVR. The comparison below may require a further finite extension; write \(e\) for the total ramification index.

The stable-map valuation theorem supplies one uniform \(B_{\mathrm{map}}\), enlarged to at least two, such that the stable-map domain node parameters \(\tau_i\) satisfy

\[
\frac1e\sum_i\operatorname{ord}(\tau_i)\le B_{\mathrm{map}}.
\tag{T7}
\]

Its proof uses the bounded graph of the generic coarse stable-map classifying map on \(Y\). It does not require a morphism on all of \(Y\), a universal stack lift there, or a bound for the auxiliary ramification.

## Both ordinary branch components retain the full path

**Retention lemma.** Suppose that both irreducible components carrying the specified node in the general original fiber over \(R\) are not contained in \(\Sigma\). They may be the same irreducible component. Then

\[
\boxed{k\le B_{\mathrm{map}}.}
\tag{T8}
\]

**Proof.** After a common finite extension, choose a common semistable model \(\mathcal E\) dominating the actual original model \(\mathcal C\) and the stable-map domain \(\mathcal D\), with the identity on the generic smooth curve. Existence follows by applying [Amini–Baker–Brugallé–Rabinoff, Proposition 5.21][refinement] to that generic identity. Resolve or refine the original nodal model first if necessary. These are maps between curve models over the DVR, not a resolution of \(\varphi\) on all of \(X\).

The map \(\mathcal E\to\mathcal D\to\mathcal H\) agrees with \(\varphi\circ p\) wherever the latter is defined. Both are morphisms there and agree on the dense generic fiber; separatedness of \(\mathcal H\) gives equality. The strict transform of each original branch component has a dense ordinary open, on which \(\varphi\) is injective. Its map to \(\mathcal H\) is therefore nonconstant. Neither component can be contracted in the stable-map domain.

Under the semistable refinement, the node (T6) becomes a path between those two retained component vertices, with total edge length \(ek\). The self-node case gives the corresponding loop with two flags on the same retained vertex. Subdivision preserves total length. A degree-zero rational tail cannot contain an edge of this path between retained vertices. Contracted intermediate bridges multiply their smoothing parameters, so their lengths add in the resulting node. It follows that the stable-map domain retains the entire length:

\[
ek\le\sum_i\operatorname{ord}(\tau_i).
\tag{T9}
\]

Combine (T9) with (T7). The ramification index cancels, proving (T8). \(\square\)

Unequal Hilbert branch values cause no difficulty for this criterion. They force a nonconstant part in the intervening map, which may be carried by inserted rational components. Those components arise from the actual stable limit; the proof does not choose arbitrary curves connecting two target points. Their positive degrees consume the uniformly bounded total map degree.

Only one retained branch is insufficient in general. A zero-degree rational tail on the other side may still be removed, and a bubble partway along the old node path need not retain the discarded remainder of its thickness. Likewise, agreement of the two branch values proves descent on that single special fiber, but does not by itself extend a family map over the DVR. The retention lemma avoids both assumptions by keeping the two actual component maps on a common model.

## A branch contained in the nonflat locus is a constant kernel branch

Return to a full normal integral multiplicity-one support \(S\) with proper residual intersection. Let \(R\) be a coefficient-one fixed prime. In this section assume that \(R\) is Cartier on \(S\), but allow it to be singular. Let \(\nu:\overline R\to R\) be its normalization. The exact source node data on \(\overline R\) will be established in the next section.

Suppose a labelled original node branch belongs, generically over \(R\), to a source component contained in \(\Sigma\). There are only finitely many irreducible curves in \(\Sigma\) and finitely many branches of these curves at \(x\). Its tangent direction therefore takes values in a finite subset of \(\mathbf P(T_xX)\), and is constant on the integral \(\overline R\). Equivalently, one fixed source curve \(\Gamma\subset\Sigma\) contains that branch on a dense set of parameters, hence on all parameters by closedness of the incidence.

The [nonflat-arc tangent lemma](source-residual-integrability.md#a-branch-in-the-nonflat-locus-annihilates-the-tangent-system) gives

\[
T_x\Gamma\subset\ker V.
\tag{T10}
\]

Only integrality and multiplicity one of the full \(S\) are needed for that lemma: the closure of the generic divisorial fiber of the source arc is horizontal Cartier in the regular \(Y\times\operatorname{Spec}A\); its special divisor is a nonzero sub-divisor of \(S\), hence is exactly \(S\). Differentiating the common divisor factor proves (T10). Smoothness of \(S\) was not used in that proof.

Thus the constant source branch is killed by the divided tangent covector. When the quadratic parameter jet is zero, it is the kernel isotropic line \(U\), not the complementary line \(U'\). There is no branch-permutation assumption: the isotropic kernel and its unique complementary isotropic line already label the branches globally after normalization.

If no labelled branch is generically contained in \(\Sigma\), both branch components meet the ordinary open for general parameter. The retention lemma then applies. Finitely many exceptional parameters do not affect the symbolic normal order along \(R\).

## The regular-sequence calculation on a singular Cartier fixed curve

Assume the moving part \(M\) is basepoint-free, including \(M=0\). Since \(S\) is Cartier in smooth \(Y\) and \(R\) is Cartier on \(S\),

\[
I_R=(h,t)\text{ is a regular sequence},
\qquad
\operatorname{gr}_{I_R}\mathcal O_Y\simeq\mathcal O_R[H,T].
\tag{T11}
\]

The reduced curve \(R\) is integral. The powers of its complete-intersection prime ideal are primary, so ordinary and symbolic powers agree. Thus a generically zero quadratic normal class is zero in the free degree-two graded piece of (T11). No assumption that \(h,t\) are smooth coordinates at singular points of \(R\) is needed.

The source gradient has rank one everywhere on reduced \(R\). The torsion map \(\mathcal O_R(-A)\to E|_R\), locally \((-b,a)\), factors into its kernel line. A local generator of that kernel is unimodular in \(E|_R\), so

\[
(a,b)\mathcal O_R=\mathcal O_R(-D_R)
\tag{T12}
\]

for an effective Cartier divisor \(D_R\) on \(R\). Its pullback has the same degree \(\delta\), and \(\delta\le\operatorname{length}(C\cap S)\). On \(\overline R\), the source plane has determinant of degree

\[
\deg\det P=AR-\delta,
\tag{T13}
\]

using \(\lambda R=0\). Removing the full common fixed factor from the divided tangent covector gives a surjection

\[
\ell:T_xX\otimes\mathcal O_{\overline R}\twoheadrightarrow J,
\qquad J=\nu^*\mathcal O_R(M),\qquad j=\deg J=MR\ge0.
\tag{T14}
\]

Here is the finite-defect calculation in (T11). Adapt the incidence generators so the source gradient of the first one vanishes on \(R\), while that of the second is the source coordinate \(u\). Write their special values to second normal order as

\[
\begin{aligned}
f_0&\equiv h(h a_h+t a_t)\pmod{I_R^3},\\
g_0&\equiv hd\pmod{I_R^2}.
\end{aligned}
\tag{T15}
\]

where \(d\) cuts out \(D_R\). The first source derivative of \(f\) is \(h\epsilon+t\beta\) in the degree-one graded piece. Let \(Q\) be the nondegenerate binary source node matrix on the plane \(u=0\), and let \(\eta\) denote the mixed \(h\)-source coefficient after eliminating \(u\). Taking the critical value, zero quadratic parameter class gives the same two coefficient identities in \(\mathcal O_R\):

\[
\beta_P^{\mathsf T}Q^{-1}\beta_P=0,
\qquad
a_t-d\beta_u=\beta_P^{\mathsf T}Q^{-1}\eta.
\tag{T16}
\]

The divided tangent covector has components \((a_t-d\beta_u,-d\beta_P)\). Pull to the normalization and cancel its full common factor. Equation (T16) becomes

\[
d\,\ell_u=-\ell_P^{\mathsf T}Q^{-1}\eta.
\tag{T17}
\]

At a zero of \(\ell_P\), surjectivity of \(\ell\) makes \(\ell_u\) a unit. Therefore its zero divisor \(E\) satisfies

\[
E\le\nu^*D_R.
\tag{T18}
\]

The first identity in (T16) makes the saturated kernel \(U\) isotropic. The other source branch gives

\[
P=U\oplus U',\qquad U'\simeq J(-E).
\tag{T19}
\]

All cancellations take place in the discrete valuation rings of \(\overline R\). The use of the graded regular-sequence presentation is what permits this argument at a node or cusp of a Cartier \(R\).

The identities (T15)–(T19) only need the normalized divided covector to have a generated quotient \(J\). The basepoint-free hypothesis identifies that quotient with \(\nu^*\mathcal O_R(M)\) in (T14), but is not needed for the local defect bound itself. In particular, if \(R\) is isolated in a general \(A\), then \(A=R\) near its support, \(R\) is Cartier on \(S\), and this normalized quotient is trivial without any global Cartier or freeness assumption on the moving part.

If a source branch lies in \(\Sigma\), the preceding section makes \(U\) constant. Put \(e=\deg E\). Equations (T13), (T18), and (T19) then give

\[
\boxed{AR=j-e+\delta\ge j\ge0.}
\tag{T20}
\]

For a smooth rational horizontal \(R\), adjunction recovers \(R^2\ge j-2\). For \(M=0\), one has \(J=\mathcal O_{\overline R}\) and obtains \(AR=\delta-e\ge0\) directly, including a singular arithmetic-genus-one fixed curve. The conclusion is not based on smoothness of that curve.

## Completion of the proper-residual support bound

Assume the full \(S\) is normal integral, the residual curve meets it properly, and every reduced fixed prime of the nonzero actual tangent system is Cartier on \(S\). If the complete tangent line system has surface image, or if the actual moving divisor has positive square, Hodge index already gives \(H^2S\le K^2\). Otherwise \(M^2=0\); two general moving Cartier members are disjoint, so \(M\) is basepoint-free. This also includes the constant system \(M=0\).

For a coefficient-one fixed prime \(R\), there are now only three cases. A nonzero quadratic discriminant has order two. A zero quadratic discriminant with a branch in \(\Sigma\) satisfies (T20). In the remaining case both branch components are ordinary generically, and (T8) bounds the first nonzero symbolic discriminant order. The [bounded symbolic-jet theorem](source-pencil-discriminant.md#result) therefore supplies one uniform \(a_0\ge0\) such that

\[
AR\ge-a_0 HR
\quad\text{for every coefficient-one fixed prime }R.
\tag{T21}
\]

The fixed primes of higher multiplicity retain the component adjunction identity. Write \(A=nR+B_R\), \(n\ge2\), \(R\not\subset B_R\), and \(e_R=HR\). Cartier adjunction on the Gorenstein surface gives

\[
(n-1)(-R^2)=2p_a(R)-2+B_RR.
\tag{T22}
\]

The plane-projection genus bound and the [normal-surface intersection-degree bound](source-contained-cartier.md#a-degree-bound-for-curve-intersection-on-a-normal-surface) imply

\[
\sum_{n_R\ge2}n_R^2(-R^2)_+
\le2K(K-3)_+.
\tag{T23}
\]

Since the moving divisor has no fixed prime, \(AM=M^2+FM\ge0\) by Mumford numerical intersection. For a higher-multiplicity prime, \(n\,AR=n^2R^2+nB_RR\ge n^2R^2\). Summing (T21)–(T23) therefore proves

\[
\boxed{A^2\ge-B_*,
\qquad B_*=2K(K-3)_++a_0K.}
\tag{T24}
\]

This includes \(M=0\): coefficient-one components then satisfy \(p_a(R)\le1\), and the singular genus-one alternatives were retained in (T11)–(T20).

Outside the already bounded complete-system case, actual simplicity and the extension-space argument give \(SC\le K+2\). The normal nef shift and the actual curve pairing now yield

\[
\begin{aligned}
H^2S+3H^3
&\le18d^2(3d+S\gamma),\\
S\gamma&=2b_A-A^2+SC
\le2b+B_*+K+2.
\end{aligned}
\tag{T25}
\]

Consequently the support degree is bounded, for example by

\[
\boxed{H^2S\le
\max\{K^2,\ 18K^2(3K+2b+B_*+K+2)\}.}
\tag{T26}
\]

If the actual tangent system is zero on the full normal \(S\), the earlier fixed-node and nef-shift theorem already gives \(H^2S\le54K^3\). Thus the nonzero and zero systems are both controlled. The whole support-degree criterion bounds the actual torsion lines, residual schemes, and extension point objects.

Every prime divisor on a smooth surface is Cartier, so this proves boundedness of the **full smooth integral proper-residual sector**, including the former horizontal zero-Hessian and completely fixed zero-charge cases. The following addendum removes the Cartier condition on coefficient-one fixed primes and includes a precisely specified contained-residual case.

## Normal support with controlled multiple fixed primes

Let the full \(S\) be normal integral and choose a general actual Cartier tangent divisor \(A=F+M\). Either of the following hypotheses suffices for boundedness:

* \(C\) meets \(S\) properly, and every reduced fixed prime with coefficient at least two is Cartier on \(S\).
* The **whole residual scheme** \(C\subset S\) is an effective Cartier divisor, and every reduced fixed prime outside \(C\) with coefficient at least two is Cartier on \(S\).

The zero tangent system is already covered by the passive-support theorem, so consider \(V\ne0\). For a coefficient-one fixed \(R\not\subset C\), the [degree-two conductor reduction](source-nonzero-pencil.md#the-coefficient-one-conductor-has-degree-two) applies to the bounded Gorenstein curve \(A\). On the normalization it gives

\[
\nu_R^*\omega_A\simeq\omega_{\overline R}(\Delta_R),
\qquad 2g(\overline R)-2+\deg\Delta_R=0.
\tag{T27}
\]

If \(R\) meets the rest of \(A\), it is a smooth rational curve. Its support-equation conormal defect \(B_R\) has degree at most two. The [corrected zero-Hessian estimate](source-pencil-discriminant.md#the-exact-finite-obstruction-on-a-horizontal-rational-component) gives

\[
E\le D_R+B_R,\qquad \deg B_R\le2.
\tag{T28}
\]

The normalized quotient \(J\) is generated, so \(j=\deg J\ge0\) even if the global moving Weil divisor is not Cartier or basepoint-free. If an original branch lies generically in \(\Sigma\), it is the constant kernel branch as above, and

\[
\boxed{AR=j-\deg E+\deg D_R\ge-\deg B_R\ge-2.}
\tag{T29}
\]

If instead \(R\) is isolated in \(A\), then it is Cartier on \(S\): near its support the Cartier scheme \(A\) is exactly the reduced coefficient-one \(R\), and off that support Cartierness is automatic. Its normalized quotient is \(J=\mathcal O\). The regular-sequence calculation (T11)–(T20) applies, including an isolated singular arithmetic-genus-one curve, and a \(\Sigma\) branch gives \(AR\ge0\).

In either case, a nonzero quadratic jet is already bounded-order, and when neither branch lies generically in \(\Sigma\), retention gives (T8). The symbolic-jet bound therefore controls every coefficient-one fixed prime after enlarging \(a_0\) to at least two. No Cartier assumption is imposed on such primes.

For a multiply occurring fixed prime assumed Cartier, adjunction on the Gorenstein \(S\) proves (T22); the remaining effective cycle is handled by the normal-surface intersection bound. Thus (T23) holds for these primes. Finally, the moving **Weil** divisor satisfies \(M^2\ge0\), because two general members have no common prime and have nonnegative Mumford numerical intersection. Likewise \(FM\ge0\), so \(AM\ge0\). This argument uses no integer lower bound for a positive Weil square.

In the proper-residual case, (T24)–(T26) follow unchanged, except that \(a_0\) has been enlarged. The complete-system surface-image case still has its independent Hodge bound, so the retained estimate \(SC\le K+2\) is available in the complementary case.

In the whole-contained-Cartier case, [the bounded residual normal data](source-pencil-residual.md#closure-when-the-fixed-part-is-contained-in-the-residual-curve) supply a bounded line

\[
\mathcal O_C(A)\simeq\omega_C\otimes\mathcal O_C(S).
\tag{T30}
\]

Thus \(AR\) is uniformly bounded for every reduced \(R\subset C\), regardless of its multiplicity in \(F\) or its Cartierness on \(S\). Apply the preceding coefficient-one and multiple-prime arguments only outside \(C\), and enlarge \(a_0\) to include the lower degree bound from (T30). The same estimate

\[
A^2\ge-2K(K-3)_+-a_0K
\tag{T31}
\]

follows. Use \(SC\le K^2/16\) from [source-contained-cartier.md](source-contained-cartier.md), rather than the proper-intersection length estimate, in the final nef-shift calculation. For example,

\[
H^2S\le18K^2\left(3K+2b+2K(K-3)_++a_0K+\frac{K^2}{16}\right).
\tag{T32}
\]

This proves the second subcase. In particular it bounds **every smooth integral full support whose whole residual scheme is Cartier and contained in it**, without a hypothesis on the fixed part. It does not include mixed residual schemes or a residual scheme only set-theoretically contained in \(S\); transverse nilpotent structure is not discarded. Multiply occurring non-Cartier fixed primes outside the controlled residual curve remain outside these two normal extensions.

## The role of unequal limits

The proof did not manufacture a morphism on the original nodal curve, equate its two Hilbert branch limits, or choose bubbles joining arbitrary target points. It used the actual generic maps of bounded total degree, their stable-map limit, a common semistable refinement, and the fact that both original branch components have nonconstant identified maps when they are outside \(\Sigma\).

The alternative in which a branch is contained in \(\Sigma\) was handled before invoking retention, by the integral multiplicity-one divisorial specialization and the exact graded conormal calculation. This is the additional actual-kernel input that turns a conditional stable-map thickness bound into (T24)–(T26).

[refinement]: https://www.math.ens.psl.eu/~amini/Publications/hmmcI.pdf
