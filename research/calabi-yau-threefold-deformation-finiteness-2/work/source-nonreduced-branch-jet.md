# A residual jet repairs multiple-support branch transport

Date: 2026-10-28. Status: an actual source-transport estimate using the new residual-degree bound; awaiting independent review. The argument retains a residual curve acquired during transport.

## Result

Retain the actual ideal-kernel family and the bounded parameter frame. Suppose the full divisorial fiber at the noncommon source point is

\[
S=mP,
\qquad P\text{ integral and reduced},\qquad m\ge1,
\tag{1}
\]

and the actual tangent system has a section regular on the full \(mP\), with Cartier zero curve \(A\). Let \(R\) be a reduced fixed prime of that tangent system, and assume \(R\not\subset C\), where \(C\) is the original residual curve.

If an original node branch belongs to a source component in the nonflat locus \(\Sigma\), then one uniform constant \(a\) satisfies

\[
\boxed{AR\ge-Ka\,HR.}
\tag{2}
\]

Unlike the multiplicity-one transport proof, this argument permits \(R\) to enter the residual curve at the transported source point. The new input is the uniform full-residual degree \(HC_\eta\le K\), proved in [passive separation](source-nonreduced-passive-separation.md#the-passive-defect-bounds-its-own-coefficient). A first nonzero residual jet of bounded order replaces the residual unit that may have been lost.

Combined with the retained ordinary-branch and contained-residual estimates, (2) bounds \(A^2\) for arbitrary residual schemes. The faithful function-algebra bound and mixed residual-intersection estimate from [the nonreduced budget](source-nonreduced-budget.md) then bound the full support and point objects whenever the reduced full support \(P\) is irreducible, with its complete coefficient \(m\) retained.

## What survives source transport

The fixed node geometry gives

\[
\lambda^{\otimes2}|_R\simeq\mathcal O_R,
\qquad \lambda R=0,
\qquad AR=-SR.
\tag{3}
\]

The local implication uses the residual unit at the original point and the fixed tangent determinant; it is valid for a nonreduced full support, as recorded in [the active-conductor calculation](source-active-conductor-local.md#the-two-jacobian-maps-are-different).

As in the retained [source-branch transport theorem](source-noncartier-multiple-hessian.md), choose the fixed source branch \(\Gamma\subset\Sigma\), its DVR normalization \(T\), and its generic point \(\eta\). Then

\[
\Gamma\times R\subset\mathcal Z.
\tag{4}
\]

The horizontal closure \(\mathcal S\subset Y\times T\) of the full generic divisorial fiber is an effective flat Cartier divisor. Its special divisor is a nonzero sub-divisor of (1), so

\[
\mathcal S_0=rP,
\qquad 1\le r\le m.
\tag{5}
\]

The lower bound follows from properness and nonemptiness of the generic divisor. The upper bound follows from scheme containment in the original incidence at the generic point of \(P\). Thus

\[
S_\eta R_K=rPR,
\qquad SR=\frac mr S_\eta R_K,
\tag{6}
\]

where \(K\) is the fraction field of the DVR and \(R_K\) is the constant base change of the parameter curve.

If \(r<m\), the special residual pair after dividing by \(\mathcal S\) contains the extra factor \(P^{m-r}\). It need not be a unit on \(R\), even though the original residual pair was a unit there. No assertion that \(R_K\not\subset C_\eta\) is made.

The triviality of the source conormal nevertheless survives. The actual relative dualizing line on \(R\times T\) has constant degree zero. At the generic source point, an original reduced nodal curve containing \(\Gamma\) is smooth there for general parameter on \(R\). The source-gradient minors are sections of that degree-zero line, and at least one is nonzero. After normalizing \(R_K\), a nonzero minor is nowhere zero, all minors are constant multiples, and the rank-two source conormal becomes trivial:

\[
\nu^*\mathcal E_\eta\simeq\mathcal O_{\widetilde R_K}^{\oplus2}.
\tag{7}
\]

This is exactly the degree-zero gradient argument in the retained transport theorem. It does not use a unit in the generic parameter residual pair.

## The residual conormal and its first symbolic jet

Let \(C_\eta\) denote the full residual lci curve of the generic transposed fiber. If \(R_K\not\subset C_\eta\), the residual pair is generically nonzero on \(R_K\). Equation (4) then puts \(R_K\) in \(S_\eta\), and the retained conormal map from (7) gives

\[
S_\eta R_K\le0.
\tag{8}
\]

Suppose instead that \(R_K\subset C_\eta\). This includes the case in which \(R_K\) is contained in both the generic divisor and its residual curve. Locally along the generic source fiber, write the actual incidence equations as

\[
f=h a,\qquad g=h b,
\qquad I_{C_\eta}=(a,b),
\tag{9}
\]

where \(h=0\) is \(S_\eta\). Dividing by the Cartier equation twists the conormal transition matrices by \(\mathcal O(S_\eta)\). Therefore on \(R_K\)

\[
\boxed{
(I_{C_\eta}/I_{C_\eta}^2)|_{R_K}
\simeq\mathcal E_\eta|_{R_K}\otimes
\mathcal O_{R_K}(S_\eta).
}
\tag{10}
\]

This is a statement about the full residual complete intersection. It does not replace its scheme structure by the reduced curve. On overlaps, a change of incidence generators multiplies \((f,g)\) by an invertible matrix, while a change of the local equation \(h\) divides \((a,b)\) by its unit transition. These give exactly (10).

Let \(\mu\) be the generic multiplicity of \(R_K\) in \(C_\eta\), and let \(k\ge1\) be the first symbolic order of its ideal along \(R_K\):

\[
I_{C_\eta}\subset I_{R_K}^{(k)},
\qquad I_{C_\eta}\not\subset I_{R_K}^{(k+1)}.
\tag{11}
\]

At the generic point of \(R_K\), the ambient local ring is regular of dimension two. The containment of its residual ideal in the \(k\)-th maximal-ideal power gives

\[
\mu\ge\operatorname{length}(\mathcal O_{Y_K,\eta_R}/\mathfrak m^k)
=\frac{k(k+1)}2.
\tag{12}
\]

The new [full residual-degree theorem](source-nonreduced-passive-separation.md) applies at this actual generic source point, after the same field extension. Hence

\[
\mu HR\le HC_\eta\le K,
\qquad 1\le k\le K.
\tag{13}
\]

The first symbolic term in (11) is a canonical generically nonzero morphism

\[
(I_{C_\eta}/I_{C_\eta}^2)|_{R_K}
\longrightarrow I_{R_K}^{(k)}/I_{R_K}^{(k+1)}.
\tag{14}
\]

It is well defined because \(I_{C_\eta}^2\subset I_{R_K}^{(2k)}\subset I_{R_K}^{(k+1)}\), and multiplication by \(I_{R_K}\) also lands in the next symbolic power. The symbolic quotient retains singular points of \(R\), rather than extending a rational normal form across them by assumption.

Normalize \(R_K\) and discard only the zero-dimensional torsion of the pulled-back target of (14). The bounded symbolic-jet construction in [source-pencil-discriminant.md](source-pencil-discriminant.md#fixed-order-symbolic-jets-of-bounded-curves-are-bounded) applies uniformly for \(1\le k\le K\): there is one \(a\ge0\) and an injection of its torsion-free target into a sum of \(\mathcal O_{\widetilde R_K}(aH)\).

Using (7) and (10), a nonzero component of (14) therefore gives

\[
\nu^*\mathcal O_{R_K}(S_\eta)
\longrightarrow\mathcal O_{\widetilde R_K}(aH)
\quad\text{nonzero}.
\]

Degree on the smooth projective normalization yields

\[
\boxed{S_\eta R_K\le aHR.}
\tag{15}
\]

The same inequality contains (8). The order bounded here is a residual complete-intersection order, not the original node's smoothing order; the two should not be identified.

## Returning to the full multiple support

A regular tangent curve on \(mP\) satisfies

\[
HA=m\,\deg_H\bigl(\mathcal O_{mP}(A)|_P\bigr).
\tag{16}
\]

The retained connected-block lemma makes its restriction to \(P\) nonempty. The degree on the right is therefore a positive integer. Since \(HA\le K\),

\[
1\le m\le K.
\tag{17}
\]

Combine (3), (6), (15) and (17):

\[
AR=-SR=-\frac mr S_\eta R_K
\ge-\frac mr aHR\ge-KaHR.
\]

This proves (2). It neither asserts that the generic residual misses \(R_K\) nor identifies the horizontal special divisor \(rP\) with the full \(mP\).

## Completion for one reduced support prime

Allow arbitrary components of the original residual scheme inside or outside \(S=mP\), including transverse nilpotent structure. If the actual tangent system restricts to zero on \(P\), the full support is in the retained all-passive bounded sector. Otherwise a general actual section is a nonzerodivisor on \(mP\), because it avoids its sole associated prime.

First consider a reduced fixed prime \(R\not\subset C\). There are two alternatives. If a node branch lies in \(\Sigma\), use (2). If both original branch components meet the ordinary source open, the retained [full-path lemma](source-tail-hilbert-limit.md#both-ordinary-branch-components-retain-the-full-path) bounds the symbolic node order, and the retained symbolic-jet estimate gives \(AR\ge-a_0HR\).

The latter local estimate requires the original residual unit and the actual node-gradient line; it does not require a reduced equation of \(S\). The first parameter-order calculation eliminates a smooth **source** coordinate with nonzero derivative, so it remains valid when the parameter equation is a power. These are the same arbitrary-full-support local ingredients recorded in [the active-conductor note](source-active-conductor-local.md).

For a reduced fixed prime contained in \(C\), use the downstream part of [the mixed residual-line theorem](source-mixed-residual-line.md#comparing-the-actual-lines-on-the-scheme-intersection). Its required inputs are now available on the full \(mP\): the new function-algebra and mixed-duality estimate bounds \(SC\), the regular-section theorem gives \(S+qH\) nef, and the actual dualizing restrictions agree on the scheme intersection. These bound the whole embedded residual curve \(C\), as in that note's Hilbert-polynomial argument, and give a uniform \(w\) with \(\omega_C(wH)\) generated.

The scheme-level identity

\[
\mathcal O_{C\cap S}(A)
\simeq\omega_C|_{C\cap S}\otimes\mathcal O_{C\cap S}(S)
\]

therefore gives \(AR\ge-(q+w)HR\). This downstream argument requires neither integrality of the full \(S\) nor a node over \(R\); it uses the explicitly listed inputs. The old multiplicity-one transport theorem from that note is not used for exterior primes here.

Choose \(c\ge\max\{a_0,Ka,q+w\}\). Then every fixed prime satisfies \(AR\ge-cHR\). The retained moving-cycle argument uses only degrees of the Cartier line on reduced curves, and therefore gives

\[
A^2\ge-cHA\ge-cK
\tag{18}
\]

on the full nonreduced surface. Combining the uniform nef shift, (18), and the arbitrary-residual estimate of [the nonreduced budget](source-nonreduced-budget.md#a-mixed-residual-and-the-actual-tangent-lift) gives, for example,

\[
\boxed{H^2S\le
18K^2\bigl(2b+cK+2(B_0+B_1+1)+qK\bigr).}
\tag{19}
\]

The actual full-support completion theorem then bounds the transformed point objects.

Thus the full sector with irreducible reduced support is bounded, retaining arbitrary full multiplicity, nonnormality, and residual intersection. The new step beyond the integral-support theorem is (10)–(15), which handles residual inclusion acquired during source transport; the mixed residual-line step is used at its already established downstream scope.

## Scope

The transported jet bound (15) controls the horizontal special divisor class. For a reducible full support, that special divisor can have several coefficients and need not control the full \(S\)-degree on \(R\). No extension to that case is inferred here.

The bound (17) uses a regular actual tangent section and the one-prime support. It is not a bound on every coefficient of an arbitrary reducible nonreduced support. The all-passive alternative is used only at its retained actual scope.

Original contained residual components are handled by the retained dualizing-line comparison after the new global-function bound supplies its numerical inputs. The new transport argument specifically handles a previously external fixed prime becoming residual after transport. These are different mechanisms, and neither discards the full residual scheme.

All source points and conormal bundles in the argument come from the actual incidence family. Bounded-degree formal ideals alone would not supply the trivial source conormal (7) or the relation (6). No arbitrary impure-sheaf model or compact CY counterexample is substituted.
