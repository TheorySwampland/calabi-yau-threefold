# Conormal transport across a reduced support decomposition

Date: 2026-10-28. Status: new partial transport theorem in the actual ideal-kernel sector, awaiting independent review. The full special support is reduced and may be reducible. A regular actual tangent section is assumed. The incompatible residual alternative is isolated explicitly; no boundedness of the source threefold or its exceptional graph is assumed.

## Result

Let \(S\subset Y\) be the full reduced Cartier divisorial fiber at a noncommon source point \(x\), let \(C\) be the residual lci curve, and suppose \(C\cap S\) is zero-dimensional. Choose a regular actual tangent divisor \(A\subset S\). Retain

\[
\lambda=\mathcal O_S(S+A),\qquad HA+HC=d\le K,
\tag{R1}
\]

and let \(R\) be a reduced integral fixed prime of the actual tangent system. Thus \(R\not\subset C\), the original curve has a node at \(x\) over the general point of \(R\), and

\[
\lambda R=0,\qquad AR=-SR.
\tag{R2}
\]

Suppose one node branch is one fixed source branch \(\Gamma\subset\Sigma\). Normalize that branch at \(x\), obtaining a discrete valuation ring \(T\) with special point \(0\) and generic point \(\eta\). Let \(\mathcal B\subset Y\times T\) be the horizontal closure of the full generic divisorial fiber \(S_\eta\). Its special divisor is a nonzero reduced subdivisor \(B\le S\). Write

\[
\mathcal B_0=B,\qquad D=S-B.
\tag{R3}
\]

The conclusions are as follows.

* If \(R\not\subset D\), the actual conormal transport controls \(BR\le0\). The bounded primary-subcurve determinant theorem in [source-reducible-tangent-factor.md](source-reducible-tangent-factor.md#the-primary-subcurve-controls-cross-contact) controls \(DR\le c_{\mathrm{prim}}\), independently of the multiplicity of \(R\) in \(A\). Consequently \(AR\ge-c_{\mathrm{prim}}\).
* If in addition \(R\) has coefficient one in \(A\), there is the sharper bound \(DR\le2\), hence \(AR\ge-2\). If \(R\) is isolated in \(A\), then \(D\cap R=\varnothing\) and \(AR\ge0\).
* The generic \(S_\eta\) is reduced and admits a regular actual tangent section. The reduced-support residual theorem therefore bounds its full residual scheme \(C_\eta\), including any mixed or nilpotent structure.
* If \(R\subset D\) but \(R\not\subset B\), then \(R_K\subset C_\eta\). In this case residual adjunction bounds \(BR\), but the desired term \(DR\), where \(R\) is contained in \(D\), remains outside the transport conclusion.

The first two items concern the actual divisor selected by the source arc. They do not replace it with the zero block of one tangent section.

## The partial divisor transport

The fixed source branch gives a scheme-theoretic inclusion

\[
\Gamma\times R\subset\mathcal Z.
\tag{R4}
\]

As in the [integral transport proof](source-noncartier-multiple-hessian.md#the-divisor-class-survives-source-transport), the horizontal divisor closure is Cartier in the regular scheme \(Y\times T\), flat and proper over \(T\). Its special divisor is contained in the full special fiber. Since \(S\) is reduced, every generic multiplicity of \(B\) is one. Constancy of line-bundle degree gives

\[
S_\eta R_K=BR.
\tag{R5}
\]

Work near the generic point of \(R\times\{0\}\). Factor the restricted incidence equations along the source arc as

\[
f_t=h_t a_t,\qquad g_t=h_t b_t,
\qquad \mathcal B=(h_t).
\tag{R6}
\]

If \(h_D\) defines \(D\), specialization of the residual coefficients gives, up to a common unit,

\[
(a_0,b_0)=h_D(a,b),
\tag{R7}
\]

where \((a,b)\) is the actual residual ideal at \(x\). Since \(R\not\subset C\), at least one of \(a,b\) is a unit at \(\eta_R\).

Suppose \(R\not\subset D\). Then \(h_D\) is also a unit there, so at least one of \(a_t,b_t\) is a unit in the local ring of \(R\times T\) at \(\eta_R\times0\). Equation (R4) and (R6) force \(h_t\) to vanish on the generic \(R_K\). Thus \(R_K\subset S_\eta\), and \(R_K\not\subset C_\eta\). In particular \(R\subset B\).

The conormal bundle of the actual incidence, restricted to the normalization of \(R_K\), has degree-zero determinant. Its source-gradient map has generic rank two, since a general point of the fixed source branch is a smooth point of each general original curve over \(R\). A nonzero maximal minor is a section of a degree-zero line; it is nowhere zero. The conormal bundle is therefore trivial of rank two. Its generically nonzero map to \(\mathcal O_R(-S_\eta)\) gives

\[
BR=S_\eta R_K\le0.
\tag{R8}
\]

This proof uses neither normality of \(S\) nor a multiplicity-one hypothesis on \(R\) in \(A\). The exact unit needed in the proof is the unit in (R7); this records why \(R\not\subset D\) is a sufficient hypothesis.

## The coefficient-one cross contact

Assume \(R\) has coefficient one in \(A\). The [local conductor lemma](source-active-conductor-local.md#coefficient-one-forces-generic-regularity-of-the-support) first shows that \(S\) is regular at \(\eta_R\). If \(R\) meets the rest of \(A\), that lemma shows that \(R\simeq\mathbf P^1\). The first conormal column of \(S\),

\[
dh_S|_R:\mathcal O_R(-S)\longrightarrow I_R/I_R^2,
\tag{R9}
\]

has a zero divisor \(Z_S\) dominated by the conductor divisor of the bounded Gorenstein curve \(A\) along \(R\). Its degree is at most two.

Suppose \(R\not\subset D\). Since \(R\subset B\), differentiation of \(h_S=h_Bh_D\), restricted to \(R\), gives

\[
dh_S|_R=h_D|_R\,dh_B|_R.
\tag{R10}
\]

The full-support column is generically nonzero. Hence the zero divisor of the nonzero section \(h_D|_R\) is contained in \(Z_S\). This proves

\[
0\le DR\le\deg Z_S\le2,
\qquad AR=-BR-DR\ge-2.
\tag{R11}
\]

There is no use of adjunction for a Weil curve on a singular surface. The conductor estimate is an estimate on the lci curve \(A\subset Y\), and (R10) is an equality in its ambient conormal calculation.

If \(R\) is isolated in \(A\), the conclusion is stronger. If a point \(p\in R\cap D\) existed, the regular Cartier section defining \(A\) would restrict to a regular Cartier section on the reduced union \(D\), vanishing at \(p\). Its zero curve on \(D\) would have a one-dimensional component through \(p\). Because \(R\not\subset D\), that component would be a different component of \(A\) meeting \(R\), contradicting isolation. Therefore

\[
D\cap R=\varnothing,
\qquad DR=0,
\qquad AR\ge0.
\tag{R12}
\]

For higher multiplicity, the companion [primary-subcurve theorem](source-reducible-tangent-factor.md#a-full-primary-subcurve-is-bounded) supplies the uniform replacement for the degree-two estimate. It retains full isolated primary components of the bounded Cohen–Macaulay \(A\) by a bounded-power colon operation. This is essential: no boundedness claim for arbitrary subcurves of a nonreduced curve is used here.

## Regularity persists on the generic divisor

The generic \(S_\eta\) is reduced. Indeed, a generic divisorial component occurring with multiplicity greater than one would have a nonempty special divisor, with at least that multiplicity, in the proper horizontal closure. This contradicts reducedness of \(B\).

Choose a source vector \(v\in T_xX\) whose actual tangent determinant \(k_v\) is regular on every component of \(S\), and extend \(v\) to a vector field near \(x\). Relative to the generic divisor, the tangent determinant is

\[
k^{\mathcal B}_v
=a_t\,\partial_v g-b_t\,\partial_v f
\quad\text{on }\mathcal B.
\tag{R13}
\]

The derivative is taken in the full source neighborhood before restriction to the source arc. The factor \(h_t\) itself need not be defined off that arc. Equation (R7) gives

\[
k^{\mathcal B}_v|_B=h_D\,k_v|_B.
\tag{R14}
\]

At every generic point of a component of \(B\), the right-hand side is nonzero: \(B,D\) have no common divisorial component, and \(k_v\) is regular on \(S\). If \(k^{\mathcal B}_v\) vanished identically on a generic component of \(S_\eta\), it would vanish on its horizontal closure and therefore on a component of its nonempty special divisor. Equation (R14) excludes this. Thus \(k^{\mathcal B}_v\) is a regular actual tangent section on the reduced \(S_\eta\).

The [reduced-support residual bound](source-mixed-residual-structure.md#the-full-residual-curve-and-its-line-on-a-fixed-prime) consequently applies at the generic source point. In its notation, \(h^0(\mathcal O_{S_\eta})\le K\), so

\[
S_\eta C_\eta\le qK+3B_0+5K+3,
\qquad
HC_\eta\le K.
\tag{R15}
\]

Together with the lower bound from \(S_\eta+qH\) nef and the retained Euler identity, these bounds put the whole lci \(C_\eta\) in finitely many embedded Hilbert families. Its dualizing line is bounded. This step permits arbitrary residual structure at the generic point of the source arc, even though the residual intersection was assumed proper at \(x\).

## The incompatible residual alternative

Suppose now that

\[
R\subset D,\qquad R\not\subset B.
\tag{R16}
\]

The reduction of \(h_t\) in \(K(R)[[t]]\) is nonzero, because \(R\not\subset B\). Equations (R4) and (R6), in that integral domain, force both \(a_t\) and \(b_t\) to vanish identically on \(R\times T\). Therefore

\[
R_K\subset C_\eta.
\tag{R17}
\]

The relative dualizing line of the original nodal family has degree zero on \(R\times\{0\}\), and degree is constant on \(R\times T\). Residual conormal adjunction at the generic point gives

\[
\lambda_\eta|_{C_\eta}
\simeq\omega_{C_\eta}\otimes\mathcal O_{C_\eta}(2S_\eta).
\tag{R18}
\]

Restricting to the fixed \(R_K\) yields the exact identity

\[
0=\deg(\omega_{C_\eta}|_{R_K})+2S_\eta R_K,
\qquad
BR=-\tfrac12\deg(\omega_{C_\eta}|_{R_K}).
\tag{R19}
\]

The bounded embedded residual family, flagged by the bounded reduced \(R\), bounds the right-hand side. Thus residual transport controls \(BR\). The primary-subcurve determinant theorem also supplies a bound for this cross term by interchanging \(B\) and \(D\).

Neither calculation bounds the required term \(DR\). Here \(R\) is a component of the divisor \(D\), so its degree against \(D\) is a normal degree rather than a proper intersection length. The identity to be controlled is still

\[
AR=-BR-DR.
\tag{R20}
\]

The boundedness of \(C_\eta\) alone does not complete the preceding proof. Its flat Hilbert limit supplies a bounded conormal target containing the special equation of the omitted support. That equation gives a line mapping into this target; it does not give the generically invertible conormal map whose bounded determinant defect controlled the cross term in (R10) and in the primary-subcurve theorem. A separate argument identifying that line as an intrinsic kernel, or bounding its degree using the marked source derivatives, is still required.

If \(R\subset B\cap D\), the residual-unit step fails for the same reason. The first or higher intrinsic conormal-kernel criterion in [source-active-conductor-local.md](source-active-conductor-local.md#the-intrinsic-conormal-kernel-at-a-multiple-conductor-prime) applies when its stated rank or order condition holds. This note makes no unconditional bound for the remaining crossing case.

## Completion under the component condition

Suppose every fixed prime with a source branch in \(\Sigma\) satisfies \(R\not\subset S-B\) for at least one such branch, or is covered by one of the independent intrinsic conormal-kernel bounds. Then all its \(AR\) have a uniform lower bound proportional to \(HR\). Fixed primes with both branches ordinary generically have the retained stable-map node-order bound. The direct Cartier inequality \(A\cdot M\ge0\) consequently gives a uniform lower bound for \(A^2\).

The reduced-support residual bound and the uniform nef shift \(S+qH\) then bound \(S\gamma\), \(H^2S\), and the actual point objects by the [whole-support completion](source-active-normalization.md#the-remaining-numerical-quantity). This is a conditional completion for reducible reduced support. Its remaining explicit alternative is a fixed curve carried by an omitted component, or by an uncontrolled crossing, for which no suitable intrinsic normal line has yet been bounded.
