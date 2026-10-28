# Transporting a nonflat branch past its node

Date: 2026-10-28. Status: new actual-sector deduction, awaiting independent review. The ordinary-branch node-retention and bounded symbolic-jet results in [source-stable-map-tail.md](source-stable-map-tail.md) and [source-tail-hilbert-limit.md](source-tail-hilbert-limit.md) are used as given. No Cartier index of a fixed prime is assumed or bounded.

## Result

Retain the actual proper flat nodal family

\[
e:\mathcal Z\longrightarrow Y,\qquad p:\mathcal Z\longrightarrow X,
\]

where \(X,Y\) are the smooth projective source and parameter threefolds. Let \(x\) be a noncommon source point whose **full** divisorial transposed fiber is an integral effective Cartier divisor \(S\) with multiplicity one. Its residual lci curve is \(C\). Let \(A\) be a nonzero actual Cartier tangent divisor on \(S\), and write

\[
\lambda=\mathcal O_S(S+A).
\tag{N1}
\]

Let \(R\subset S\) be any integral parameter curve such that

\[
R\not\subset C,\qquad \lambda R=0.
\tag{N2}
\]

Suppose that an original node branch at \(x\), for general parameter in \(R\), belongs to a source component contained in the nonflat locus \(\Sigma\). Then

\[
\boxed{\qquad AR\ge0.\qquad}
\tag{N3}
\]

There is no assumption that \(R\) is smooth, Cartier or \(\mathbf Q\)-Cartier on \(S\), or that its multiplicity in \(A\) is one. No discriminant-order assumption is needed. Normality of \(S\) is needed for the later numerical summation, but not for the transport argument proving (N3).

The essential replacement for an nth-order Hessian calculation is to move the **source point** along the actual fixed branch in \(\Sigma\), while keeping the parameter curve \(R\) fixed.

## The fixed source branch

The nonflat locus has only finitely many irreducible curve components, and each has finitely many branches at \(x\). Hence a branch lying generically in \(\Sigma\) is one fixed source branch on a dense open of the integral parameter curve \(R\). Let \(\Gamma\subset\Sigma\) be its underlying irreducible source curve. Closedness of the original incidence gives

\[
\Gamma\times R\subset\mathcal Z\subset X\times Y.
\tag{N4}
\]

The containment is scheme-theoretic for the reduced product: its defining functions vanish on a dense subset of that integral product. The chosen branch of \(\Gamma\) at \(x\) is smooth and immersed, because it is a branch of an ordinary node in an embedded reduced curve.

Normalize \(\Gamma\) and take the discrete valuation ring \(B\) at the point over this branch of \(x\). Put \(T=\operatorname{Spec}B\), with special point \(0\), generic point \(\eta\), and fraction field \(K\). The resulting source arc is immersed at \(0\). Its generic point is noncommon and nonflat. Indeed, if the whole source curve were common to every original fiber, the smooth connected general original curve would be integral and would have to equal that fixed curve, contradicting the distinctness of the actual original family. Thus the common-point locus contains no source curve. This is the same source-arc setting as the frozen nonflat-arc specialization lemma.

## The divisor class survives source transport

Let \(S_\eta\) be the full effective divisorial fiber at the generic source point. Close it in the regular scheme \(Y\times T\), retaining every generic multiplicity. Its horizontal closure \(\mathcal S\) is an effective Cartier divisor. It has no vertical component, is flat over \(T\), and is proper because \(Y\) is projective.

The actual incidence contains \(\mathcal S\). Its special divisor is nonempty and is supported on the unique divisorial component \(S\) of the special transposed fiber. Thus \(\mathcal S_0=mS\), with \(m\ge1\). At the generic point of \(S\), the actual fiber ideal has order exactly one. Scheme containment forces \(m\le1\), so

\[
\mathcal S_0=S
\quad\text{as effective Cartier divisors.}
\tag{N5}
\]

This is precisely where the multiplicity-one hypothesis on the **full surface** is used. It is unrelated to the multiplicity of \(R\) in the tangent curve \(A\).

The line bundle \(\mathcal O_{Y\times T}(\mathcal S)\) restricts to a line-bundle family on \(R\times T\). Degree is constant in that family, giving

\[
S_\eta R_K=SR.
\tag{N6}
\]

Here \(R_K\) is the constant base change of \(R\). No numerical class of an arbitrary birational model is substituted.

## The curve stays in the divisor and outside the generic residual

The condition \(R\not\subset C\) is retained during this transport. Work near the generic point of \(R\) and the special source point. Choose local incidence equations restricted to the source arc and factor them through the horizontal divisor:

\[
f(t,y)=h(t,y)a(t,y),\qquad
 g(t,y)=h(t,y)b(t,y),
\tag{N7}
\]

where \(h\) defines \(\mathcal S\). The factors are regular because \(\mathcal S\) is Cartier and the incidence contains it. By (N5), the special pair \((a(0,y),b(0,y))\) is the actual residual pair, up to units. At least one coefficient, say \(a(0,y)\), is a unit at the generic point of \(R\). After restricting the neighborhood, \(a(t,y)\) remains a unit there.

Both \(f\) and \(g\) vanish on \(R\times T\) by (N4). Therefore (N7) forces \(h\) to vanish on its generic open, and hence on the whole reduced product by closedness. Consequently

\[
R_K\subset S_\eta,
\qquad R_K\not\subset C_\eta,
\tag{N8}
\]

where \(C_\eta\) is the generic residual curve. In particular the parameter conormal map on \(R_K\),

\[
E_\eta|_{R_K}\longrightarrow\mathcal O_{R_K}(-S_\eta),
\tag{N9}
\]

is generically nonzero. Locally its coefficients are \((a(\eta,y),b(\eta,y))\). This conclusion uses no Cartierness of \(R\) on any surface, and it does not discard finite residual contact.

## The degree-zero dualizing line makes the source conormal trivial

The proper nodal family has an invertible relative dualizing sheaf. Pull it back along (N4) to \(R\times T\). Its degree on the constant parameter curve is independent of the source point, so

\[
\deg\lambda_\eta|_{R_K}=\deg\lambda_0|_R=0.
\tag{N10}
\]

Let \(\nu:\overline R\to R\) be the normalization, and base change it to \(K\). For the generic source point define

\[
E_\eta=s_\eta^*(I_{\mathcal Z}/I_{\mathcal Z}^2),
\qquad \det E_\eta=\lambda_\eta^{-1},
\tag{N11}
\]

where the determinant identity uses the fixed trivial canonical bundle of \(X\). The source gradient is a map

\[
E_\eta|_{R_K}\longrightarrow
T_\eta^*X\otimes_K\mathcal O_{R_K}.
\tag{N12}
\]

It has rank two at the generic point of \(R_K\). Indeed, every original \(C_y\) is reduced nodal and has only finitely many nodes. Its component \(\Gamma\) therefore has a smooth generic point. Equivalently, the relative node locus cannot contain the two-dimensional product \(\Gamma\times R\), because its fibers over \(R\) are finite. Thus the generic point of the source arc is smooth on the original curve for general parameter in \(R\).

The three maximal minors of (N12), pulled to \(\overline R_K\), are global sections of the degree-zero line \(\nu^*\lambda_\eta\), and at least one is nonzero. A nonzero section of a degree-zero line on a smooth projective integral curve has no zeros. It trivializes that line; every other minor is a constant multiple of it. The Plücker image is consequently constant, and the source gradient identifies

\[
\nu^*(E_\eta|_{R_K})\simeq
W\otimes_K\mathcal O_{\overline R_K},
\qquad \dim_KW=2.
\tag{N13}
\]

This proves triviality of the actual conormal bundle after normalization, not merely constancy of its determinant. It also shows that the generic transported source point cannot acquire a node at one isolated parameter of \(R_K\): such a point would be a zero of all the minors, which the degree-zero argument excludes.

Pull (N9) to \(\overline R_K\) and use (N13). It is a generically nonzero map from a trivial rank-two bundle to \(\nu^*\mathcal O_{R_K}(-S_\eta)\). At least one component is a nonzero global section, so

\[
-S_\eta R_K\ge0.
\tag{N14}
\]

Finally, (N1), (N2), and (N6) give

\[
AR=-SR=-S_\eta R_K\ge0,
\]

proving (N3).

## Consequence for a multiple non-Cartier fixed prime

Let now \(S\) be normal integral and let \(R\not\subset C\) occur with any coefficient \(n_R\ge1\) in the fixed tangent divisor. The established node geometry gives \(\lambda R=0\). There are two alternatives at its generic original node.

* Some branch component lies in \(\Sigma\). The transport theorem proves \(AR\ge0\), independently of \(n_R\), the Cartier index, the parameter Hessian rank, and the first nonzero symbolic order.
* Both branch components meet the ordinary source open. The frozen node-retention theorem bounds the entire symbolic smoothing order by \(B_{\mathrm{map}}\). The frozen bounded symbolic-jet theorem then supplies one uniform \(a\ge0\) with \(AR\ge-aHR\).

Thus every fixed prime outside the residual curve satisfies

\[
\boxed{AR\ge-aHR.}
\tag{N15}
\]

No multiple-component adjunction formula on a non-Cartier Weil curve is used. In particular the multiple non-Cartier case does not require an independent higher-jet or index estimate if the transport theorem applies.

## Numerical completion at the declared normal-support scope

Write the actual Cartier tangent curve as \(A=M+\sum_R n_RR\), where \(M\) is the moving Weil divisor. On the normal surface, the frozen numerical-intersection argument gives \(AM\ge0\). If the residual curve meets \(S\) properly, every fixed prime is outside it, so (N15) gives

\[
A^2=AM+\sum_Rn_RAR\ge-a\sum_Rn_RHR\ge-aK.
\tag{N16}
\]

Outside the independently bounded complete-system surface-image case, the frozen residual extension argument gives \(SC\le K+2\). Hence

\[
S\gamma=2b_A-A^2+SC\le2b+aK+K+2.
\tag{N17}
\]

Using the established nef shift \(S+3H\) and the all-genus curve-functional estimate yields

\[
H^2S\le
\max\left\{K^2,\ 18K^2(3K+2b+aK+K+2)\right\}.
\tag{N18}
\]

For the separate case where the **whole residual scheme** \(C\subset S\) is effective Cartier, the frozen residual-normal theorem bounds \(AR\) on every prime contained in \(C\). Enlarge \(a\) to include that bound; apply (N15) only to primes outside \(C\). Then (N16) still holds. Replacing the residual bound by \(SC\le K^2/16\) gives

\[
H^2S\le18K^2\left(3K+2b+aK+K^2/16\right),
\tag{N19}
\]

with the complete-system case added separately if necessary. Thus, at this declared scope, the Cartier hypothesis on multiply occurring fixed primes can be removed altogether.

## Boundary

The source-transport argument depends essentially on the full special support being integral with multiplicity one and on \(R\) lying outside its old residual curve. It does not apply by discarding a component or multiplicity of a reducible or nonreduced full support. If \(R\subset C\), the unit in (N7) is unavailable; the argument does not assert that the transported conormal map remains nonzero. General mixed residual schemes remain outside the stated completion.

The conclusion concerns the actual ideal-kernel sector and the specified normal integral support cases. It supplies neither universal existence of that kernel presentation nor unrestricted exact smooth-projective Calabi–Yau threefold deformation finiteness.
