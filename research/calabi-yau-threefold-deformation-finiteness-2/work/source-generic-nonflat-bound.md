# Uniform boundedness along the generic nonflat curve

Date: 2026-10-28. Status: a new actual-sector deduction with a complete argument at the stated generic scope, awaiting independent review. The proof uses the proper nodal original family with smooth general fiber. It does not require an irreducible or reduced full transposed support, and it does not bound the number of exceptional source points.

## Result

Retain the actual ideal-kernel equivalence, the bounded parameter pairs \((Y,H)\), and the incidence

\[
e:\mathcal Z\longrightarrow Y,\qquad
p:\mathcal Z\longrightarrow X.
\tag{G1}
\]

The original fibers are connected reduced nodal curves, smooth for general \(y\). Let \(\Sigma\subset X\) be the nonflat locus of the transposed family. Its reduced support has dimension at most one, and the common-point locus is finite.

For every irreducible curve component \(\Gamma\subset\Sigma_{\mathrm{red}}\), there is a nonempty open \(\Gamma^\circ\subset\Gamma\) such that:

* Every full support \(S_x\) at \(x\in\Gamma^\circ\) has a regular actual tangent section.
* The complete divisors \(S_x\), with every component and coefficient, are the fibers of one flat effective Cartier divisor on \(\Gamma^\circ\times Y\). The full residual curves also form a flat family there.
* Every reduced fixed tangent prime \(R\subset S_x\) outside the residual \(C_x\), whose original node has a branch in \(\Sigma\), satisfies \(S_xR\le0\).
* The full supports and the actual transformed point objects at all \(x\in\Gamma^\circ\) are uniformly bounded in the original parameter frame.

The constants depend only on the retained bounded target data. The open set can depend on the actual family and the source curve. No uniform bound for the finite complement \(\Gamma\setminus\Gamma^\circ\) is asserted.

The key distinction from transport at an arbitrary special source point is exact equality of the horizontal special divisor with the **full** fiber. This equality holds on the stated open set; it is not inferred at excluded points.

## Passive surfaces occur over only finitely many source points

Let \(\mathcal N=\operatorname{Sing}(e)\) be the relative node locus. It is closed in \(\mathcal Z\), and \(\mathcal N\to Y\) is finite: properness follows from that of \(e\), and each nodal fiber has only finitely many singular points. The smooth general original fiber makes its image a proper closed subset of the three-dimensional \(Y\). Hence

\[
\boxed{\dim\mathcal N\le2.}
\tag{G2}
\]

This dimension estimate was already used in [the ordinary-curve quotient argument](kernel-curve-quotient.md). Here it is applied to source fibers of the node locus.

The projection \(p|_{\mathcal N}\) is proper. Upper semicontinuity of fiber dimension shows that

\[
F_{\mathcal N}=
\{x\in X:\dim\mathcal N_x\ge2\}
\tag{G3}
\]

is closed. It is finite. Indeed, a positive-dimensional component of this set would have a preimage of dimension at least three, contradicting (G2).

Suppose a reduced support prime \(P\subset S_x\) is passive: all actual tangent sections vanish on its reduction. At a general point of \(P\), the residual pair is a unit because the residual scheme has dimension one. The actual tangent determinant then makes the source-gradient rank at most one. Every original fiber is nodal, so rank zero is excluded; this is a node. Closedness of the relative node locus gives

\[
\{x\}\times P\subset\mathcal N.
\tag{G4}
\]

Thus \(x\in F_{\mathcal N}\). In particular, no passive prime occurs at the generic point of any source curve.

This proof retains arbitrary support multiplicities. It needs neither a relative Picard argument nor a movable-prime estimate. Equivalently, a purported passive surface over the generic point of a source curve would spread after a finite cover to a three-dimensional family inside the at-most-two-dimensional node locus.

Outside \(F_{\mathcal N}\), the actual tangent system is nonzero on every reduced prime of the full \(S_x\). The full Cartier scheme is Cohen–Macaulay and has only its divisorial associated primes. A general tangent section avoiding their finitely many vanishing subspaces is therefore a nonzerodivisor on the whole support. Its actual zero curve \(A_x\) is a regular Cartier curve, including all nilpotent layers.

## The full divisor is a flat family on a source-curve open

Fix \(\Gamma\). Remove its singular points, its intersections with other components of \(\Sigma_{\mathrm{red}}\), the common points, and \(F_{\mathcal N}\). These removals are finite. Work first on the resulting smooth integral curve \(\Gamma_0\).

The scheme \(\Gamma_0\times Y\) is regular. Restrict the actual incidence equations to this product and take their complete divisorial gcd. Intrinsically, this is the effective Cartier divisor \(\mathcal S\) whose coefficient at each codimension-one prime is the minimum of the valuations of the restricted incidence ideal. Every such component dominates \(\Gamma_0\): a vertical divisor in this product would be the entire \(Y\) over a source point, which would be a common point.

Consequently \(\mathcal S\) is flat over \(\Gamma_0\). Locally, if \(t\) is a source-curve parameter and \(h\) its equation, \(t\) and \(h\) have no common prime in the regular ambient ring. Multiplication by \(t\) on \(\mathcal O/(h)\) is therefore injective, which is flatness over the smooth curve.

Divide the actual incidence ideal by this Cartier factor. Locally one has

\[
I_{\mathcal Z|_{\Gamma_0\times Y}}
=h(a,b).
\tag{G5}
\]

The residual ideal \((a,b)\) has no codimension-one component. Where it is nontrivial it has height two and is a complete intersection in the regular fourfold. Let \(\mathcal C\) be the residual subscheme. Remove the finite images of its vertical components and shrink further by generic flatness. If its generic fiber is empty, remove its whole remaining image instead.

On a resulting nonempty open \(\Gamma^\circ\), the residual family is flat with one-dimensional lci fibers, or is empty. In particular the specialized residual pair has no new divisorial gcd. Thus, at every point of this open,

\[
\boxed{
I_{\mathcal Z_x}=h_x I_{\mathcal C_x},\qquad
\mathcal S_x=S_x,\qquad
\mathcal C_x=C_x.
}
\tag{G6}
\]

The middle equality is equality of full effective Cartier divisors, including all multiplicities. It is stronger than cycle containment. This construction does not label individual geometric components, and so needs no component cover or bound on their monodromy.

The proof only supplies a family-dependent dense open. A vertical residual surface, or another special gcd appearing at an excluded point, is not discarded from that point's actual fiber.

## A fixed nonflat branch now transports the whole support

Fix \(x\in\Gamma^\circ\), and choose a regular actual tangent curve \(A=A_x\). Let \(R\) be a reduced fixed prime with \(R\not\subset C_x\). The retained actual node calculation gives

\[
\lambda R=0,\qquad
AR=-S_xR.
\tag{G7}
\]

Suppose one original node branch, for general parameter in \(R\), belongs to \(\Sigma\). Since \(x\) is a smooth point of the reduced nonflat locus and lies on no other component, that branch is the actual branch of \(\Gamma\). Its underlying fixed source curve is contained in the original fiber for general parameter in \(R\). Closedness gives the scheme-theoretic inclusion of the reduced product

\[
\Gamma\times R\subset\mathcal Z.
\tag{G8}
\]

Take the local DVR of \(\Gamma^\circ\) at \(x\), with generic point \(\eta\). By (G6), the full generic divisor has horizontal closure \(\mathcal S\) and specializes to exactly \(S_x\). Near the generic point of \(R\), write the actual restricted equations as

\[
f(t,y)=h(t,y)a(t,y),\qquad
g(t,y)=h(t,y)b(t,y).
\tag{G9}
\]

The special residual pair is the original pair at \(x\). Since \(R\not\subset C_x\), at least one entry is a unit at its generic point; it remains a unit on the local source arc. Equation (G8) and (G9) therefore force

\[
R_K\subset S_\eta,\qquad
R_K\not\subset C_\eta,
\tag{G10}
\]

where \(K\) is the fraction field. No factor from an omitted special divisor occurs in this residual pair.

The Cartier line on the constant product has constant degree:

\[
S_\eta R_K=S_xR.
\tag{G11}
\]

Thus the geometric step used in the integral-support transport theorem holds here without irreducibility or reducedness. Its required equality is furnished by (G6), rather than by a one-prime argument.

## The transported source conormal is trivial

Pull the actual relative dualizing line to \(R\times\operatorname{Spec}T\). Its degree is constant, and (G7) makes that degree zero. At the generic transported source point, an original fiber containing \(\Gamma\) is smooth there for general parameter on \(R\): its nodes are finite, so the two-dimensional product in (G8) cannot lie in the relative node locus over the one-dimensional parameter curve \(R\).

Let \(E_\eta\) be the actual rank-two incidence conormal on \(R_K\). Its source gradient has generic rank two, and

\[
\det E_\eta=\lambda_\eta^{-1},
\qquad \deg\lambda_\eta|_{R_K}=0.
\tag{G12}
\]

After normalizing \(R_K\), the maximal minors are sections of a degree-zero line, one nonzero. That section is nowhere zero, and all minors are constant multiples. The gradient identifies the conormal with a constant rank-two plane:

\[
\nu^*E_\eta\simeq\mathcal O_{\overline R_K}^{\oplus2}.
\tag{G13}
\]

By (G10), the residual coefficients give a generically nonzero map

\[
E_\eta|_{R_K}\longrightarrow\mathcal O_{R_K}(-S_\eta).
\tag{G14}
\]

A nonzero component after (G13) is a global section of the target line. Hence \(-S_\eta R_K\ge0\). Equations (G7) and (G11) prove

\[
\boxed{S_xR\le0,\qquad AR\ge0.}
\tag{G15}
\]

The argument is the retained degree-zero conormal transport, used with its exact residual-unit hypothesis. It does not invoke the weaker residual-jet estimate, nor identify a partial divisor with the full support.

## Uniform control of every fixed prime

All remaining ingredients are already uniform in the bounded parameter frame.

For a fixed prime \(R\not\subset C_x\):

* If an original branch belongs to \(\Sigma\), apply (G15).
* If neither branch belongs to \(\Sigma\), both branch components meet the ordinary source open. The retained full-path stable-map comparison and fixed-order symbolic-jet theorem give \(AR\ge-a_{\mathrm{out}}HR\).

The latter estimate permits arbitrary full support multiplicities: the local elimination uses a nonzero derivative in the smooth source directions, not a reduced parameter equation for \(S_x\). Its use at this scope is recorded in [the nonreduced branch-jet completion](source-nonreduced-branch-jet.md#completion-for-one-reduced-support-prime); only the stated ordinary-branch local estimate is used here.

For \(R\subset C_x\), regularity of the full tangent section supplies the actual function-algebra and mixed-residual estimates

\[
-qK\le S_xC_x\le B_C,\qquad
B_C=2(B_0+B_1+1),\qquad HC_x\le K.
\tag{G16}
\]

The Euler identity bounds the full residual Hilbert polynomial. Thus the whole lci \(C_x\) and its dualizing line are bounded. Choose one \(w\) with \(\omega_{C_x}(wH)\) generated for every such curve. The actual equality of the dualizing restrictions on \(C_x\cap S_x\) gives

\[
\mathcal O_{C_x\cap S_x}(A)
\simeq\omega_{C_x}|_{C_x\cap S_x}
\otimes\mathcal O_{C_x\cap S_x}(S_x).
\tag{G17}
\]

The [downstream residual-line argument](source-mixed-residual-line.md#comparing-the-actual-lines-on-the-scheme-intersection) requires only this identity, the bounded residual family, and \(S_x+qH\) nef. It therefore applies to the present reducible and nonreduced full support and gives

\[
AR\ge-(q+w)HR.
\tag{G18}
\]

Put \(c=\max\{a_{\mathrm{out}},q+w\}\). Every fixed prime has \(AR\ge-cHR\). The direct Cartier second-section argument gives nonnegative degree on the moving cycle, without a normal-surface Weil intersection pairing. Since \(HA\le K\),

\[
\boxed{A^2\ge-cK.}
\tag{G19}
\]

## The generic point objects are uniformly bounded

The actual ordinary-curve identity and the all-genus nef-functional estimate are

\[
S_x\gamma=2b_A-A^2+S_xC_x,\qquad 0\le b_A\le b,
\]
\[
H^2S_x+qH^3\le18d^2(S_x\gamma+qd),\qquad d\le K.
\tag{G20}
\]

Combining (G16), (G19), and (G20) yields

\[
\boxed{
H^2S_x\le
18K^2\bigl(2b+cK+2(B_0+B_1+1)+qK\bigr)
\quad(x\in\Gamma^\circ).
}
\tag{G21}
\]

The [whole-support completion criterion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) then bounds the actual transformed point objects. The support, its torsion line, the entire residual scheme, and the extension class are all retained.

The constants in (G21) are independent of \(\Gamma\), its degree or genus, the component number and multiplicities of \(S_x\), and the chosen shrinking. They use only the retained target bounds and actual nodal/point-object identities. Neither the construction of \(\Gamma^\circ\) nor the proof of (G21) assumes boundedness of the source or of its nonflat curve.

There are finitely many nonflat curve components for each actual source. Consequently one can remove a finite source set so that every remaining nonflat point lies on one of these controlled opens. Ordinary point objects already belong to the bounded ordinary Hilbert family. This gives uniform boundedness of the point objects away from a finite family-dependent set.

## The exceptional-point boundary

The result is a generic nonflat-curve theorem. At an excluded point, the horizontal full divisor may specialize to a proper sub-divisor of the actual fiber, or a vertical residual component may create an extra surface. Such a point need not have a passive prime. The proof does not replace its support by the horizontal part.

It also does not bound the cardinality of the excluded set, the degrees of the source nonflat curves, or all point objects at those exceptional points. Passing from a uniformly bounded family on the complement of finitely many source points to a uniform bound at the missing points needs an additional argument. No properness, Hartogs, or point-moduli extension statement accomplishing that passage is assumed here.
