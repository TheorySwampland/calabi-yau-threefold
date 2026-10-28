# Transport through a proper divisorial subcycle

Date: 2026-10-28. Status: new componentwise transport theorem in the actual ideal-kernel sector, awaiting independent review. The frozen integral-support and active-normalization packets remain unchanged.

## Result and exact scope

Retain the actual common-point ideal-kernel equivalence, the proper flat family of connected reduced nodal original curves, and the bounded parameter pairs \((Y,H)\). At a noncommon nonflat source point \(x\), assume that the **full** effective Cartier divisorial support \(S\) is reduced, the residual lci curve \(C\) meets it properly, and the actual tangent system admits a section regular on every component. Its Cartier zero curve \(A\) satisfies

\[
\lambda\simeq\mathcal O_S(S+A)\text{ nef},\qquad
\gamma=[A]+[C],\qquad HA+HC=d\le K,
\qquad0\le b_A=-\chi(\mathcal O_A)\le b\le49.
\tag{R1}
\]

Let \(R\) be a reduced integral fixed prime of this tangent system, with any multiplicity. It is not a component of \(C\), so the actual source point is a node over \(R\), and \(\lambda R=0\).

Suppose one branch of that node belongs to a fixed source curve \(\Gamma\subset\Sigma\). Along its normalized source arc, close the generic full divisorial fiber. Its special divisor is a reduced nonzero sub-divisor

\[
B\le S,\qquad D=S-B.
\tag{R2}
\]

The equality \(B=S\) is not assumed.

**Partial-divisor transport theorem.** If \(R\not\subset D\), then there is one uniform constant \(c_{\mathrm{prim}}\), independent of \(S,B,D\), such that

\[
BR\le0,\qquad
0\le DR\le c_{\mathrm{prim}},\qquad
\boxed{AR\ge-c_{\mathrm{prim}}.}
\tag{R3}
\]

The condition means that the horizontal divisor retains the entire support near the generic point of \(R\). It allows the omitted divisor \(D\) to meet \(R\) at finitely many points, and permits arbitrary multiplicity of \(R\) in \(A\). No normality of any surface component or Cartierness of \(R\) on it is imposed.

The new contact bound comes from a bounded **full primary subcurve** of \(A\). It does not use boundedness of arbitrary subcurves of a nonreduced curve, and it does not require the particular arc tangent to restrict nontrivially on every component of \(D\).

The [factor and primary-subcurve companion](source-reducible-tangent-factor.md) proves the contact bound. The [conormal companion](source-reducible-conormal.md) records the partial transport and the exact alternative when \(R\) lies in the omitted divisor.

## What the source arc actually transports

Normalize the chosen branch of \(\Gamma\) at \(x\), and let \(T\) be its DVR, with parameter \(t\). The actual incidence contains \(\Gamma\times R\). Close the generic full divisorial fiber in the regular scheme \(Y\times T\). It is a horizontal effective Cartier divisor \(\mathscr B\), flat and proper over \(T\).

Its special divisor is contained scheme-theoretically in the actual special fiber. Since the full \(S\) is reduced, every divisorial coefficient of \(\mathscr B_0\) is at most one. Properness prevents the special divisor from being empty. Thus \(\mathscr B_0=B\) is the sub-divisor in (R2).

Near \(\eta_R\times0\), factor the restricted incidence equations as

\[
f(t,y)=h_B(t,y)\alpha(t,y),\qquad
g(t,y)=h_B(t,y)\beta(t,y).
\tag{R4}
\]

At \(t=0\), the full special factorization is \((h_Bh_Da,h_Bh_Db)\), where \((a,b)=I_C\). Consequently

\[
\alpha(0,y)=h_Da,
\qquad\beta(0,y)=h_Db,
\tag{R5}
\]

up to compatible units and changes of incidence generators.

If \(R\not\subset D\), then \(h_D\) is a unit at \(\eta_R\). Since \(R\not\subset C\), one of the two coefficients in (R5) is also a unit there. The factorization and \(\Gamma\times R\subset\mathcal Z\) therefore force \(R\) to stay in the horizontal divisor over the generic source point, outside its generic residual curve.

The actual relative dualizing line on \(R\times T\) has constant degree \(\lambda R=0\). At the generic source point on \(\Gamma\), the original curve is smooth for general parameter on \(R\): a nodal curve has only finitely many nodes. As in [the source-branch conormal transport theorem](source-noncartier-multiple-hessian.md), its maximal source-gradient minors trivialize the rank-two conormal bundle after normalizing \(R\).

The residual unit gives a generically nonzero map from that trivial bundle to \(\mathcal O_R(-\mathscr B_\eta)\). Hence \(-\mathscr B_\eta R\ge0\). Constancy of the divisor-line degree on \(R\times T\) gives

\[
BR=\mathscr B_\eta R\le0.
\tag{R6}
\]

This argument transports the class of \(B\), not the class of \(S\). The remaining term \(DR\) is bounded separately below.

## A whole primary subcurve has bounded presentation

Write the minimal primary components of the Cohen–Macaulay curve \(A\) as \(Q_i\), with reduced primes \(P_i\) and generic lengths \(m_i\le K\). There are no embedded associated points.

Retain exactly those primary components whose reduced supports are not contained in \(D\), and call their union \(A_B\). Choose an ambient hypersurface \(G\) containing every discarded reduced prime and no retained prime. Such a separator exists with

\[
\deg_H G\le K.
\tag{R7}
\]

Indeed each discarded reduced curve can be separated from finitely many points on the retained curves by a hypersurface of degree at most its own degree; a general choice and their product suffice. The sum of the reduced component degrees is at most \(HA\le K\).

The generic length bound and primaryness give

\[
\boxed{I_{A_B}=I_A:G^K.}
\tag{R8}
\]

At a discarded prime, the image of \(G\) lies in the maximal ideal of an Artin algebra of length at most \(K\), so its \(K\)-th power is zero. At a retained prime, \(G\) is invertible. Primaryness contracts these statements from the generic points, and the absence of embedded components proves (R8) globally.

Both \(A\) and a hypersurface of degree at most \(K\) vary in finite-type families. The colon in (R8) is the kernel of universal multiplication by \(G^K\) on \(\mathcal O_A\), followed by the corresponding quotient. Flat stratification therefore gives a bounded family of these full primary subcurves. This is the restricted operation for which boundedness is proved; arbitrary partial nonreduced subcurves are not included.

## The bounded conormal determinant absorbs the cross contact

On \(A_B\), multiplication by \(h_D\) is injective: it avoids every associated prime. Since \(h_Bh_D=0\) there, one has \(h_B=0\). Thus

\[
A_B\subset B\quad\text{scheme-theoretically}.
\tag{R9}
\]

For the retained prime \(R\), the conormal map

\[
\mathcal E_R=(I_A/I_A^2)|_R
\longrightarrow (I_{A_B}/I_{A_B}^2)|_R
\tag{R10}
\]

is generically an isomorphism of rank two, because \(A_B\) retains the complete primary component of \(A\) at \(R\). Pull to the normalization \(\overline R\) and remove torsion from the target. This gives a map between bounded rank-two vector bundles with a nonzero determinant. Its zero divisor \(\Delta\) has uniformly bounded degree.

The actual support equation is a primitive conormal column: the nested Cartier embeddings \(A\subset S\subset Y\) give the locally split inclusion \(\mathcal O_R(-S)\hookrightarrow\mathcal E_R\). By (R9), its image under (R10) factors as

\[
\mathcal O_R(-S)
\xrightarrow{\ h_D\ }\mathcal O_R(-B)
\longrightarrow (I_{A_B}/I_{A_B}^2)|_R.
\tag{R11}
\]

Complete the primitive support column to a local basis of \(\mathcal E_R\). The determinant of (R10) is divisible by \(h_D|_R\). Therefore

\[
\operatorname{div}_{\overline R}(h_D)
\le\Delta,
\qquad
0\le DR\le\deg\Delta\le c_{\mathrm{prim}}.
\tag{R12}
\]

The same conclusion holds for singular \(R\), since line-bundle degree is preserved by normalization. Combining (R6), (R12), and \(\lambda R=0\) gives

\[
AR=-SR=-BR-DR\ge-c_{\mathrm{prim}},
\]

which proves (R3). For coefficient-one fixed curves, the curve-conductor calculation gives the sharper \(DR\le2\), or \(DR=0\) in the isolated Cartier case; that refinement is not needed for the uniform theorem.

## A completion criterion for reduced reducible support

Suppose every fixed prime of a general actual tangent divisor satisfies at least one of the following conditions.

* Both original node-branch components meet the ordinary source open.
* A branch lies in \(\Sigma\), and its horizontal special divisor \(B\) satisfies \(R\not\subset S-B\).
* The fixed prime satisfies one of the intrinsic conormal-kernel criteria in [source-active-conductor-local.md](source-active-conductor-local.md), including the stated higher-order version.

The frozen stable-map theorem gives a bounded symbolic order in the first case. The new theorem (R3) applies in the second. The intrinsic kernel bounds \(\mathcal O_R(-S)\) in the third. Consequently one constant \(a\) gives

\[
AR\ge-aHR
\quad\text{for every fixed prime.}
\tag{R13}
\]

The direct Cartier moving-cycle argument yields

\[
A^2\ge\sum_Rn_RAR\ge-aK.
\tag{R14}
\]

The frozen [active-normalization theorem](source-active-normalization.md) provides \(S+qH\) nef and, under the present reduced proper-residual hypotheses, \(SC\le K+B_0+1\), where \(B_0\) is uniform. Hence

\[
\boxed{H^2S\le
18K^2(2b+aK+K+B_0+1+qK).}
\tag{R15}
\]

The full support-degree criterion then bounds all actual transformed point objects in this stated sector. The criterion permits a proper horizontal subcycle and arbitrary fixed tangent multiplicity; it does not impose compatibility at every component of \(S\), only at fixed primes for which the ordinary-branch and intrinsic-kernel alternatives are unavailable.

## What remains when a component is omitted

If \(R\subset D\) but \(R\not\subset B\), the same source-arc factorization has \(h_B\) generically invertible on \(R\times T\). The fixed product incidence then places \(R\) in the generic residual curve rather than in the horizontal divisor. The symmetric primary-subcurve argument bounds \(BR\), but it does not bound the self-normal term \(DR\).

If \(R\subset B\cap D\), the first conormal class of the full support equation \(h_Bh_D\) is zero along \(R\). The frozen intrinsic-kernel theorem handles curvilinear transverse tangent curves, including generic tangent multiplicities two and three, and its stated unequal-order extension. It does not select the support line in every remaining case.

The [conormal companion](source-reducible-conormal.md) also verifies that the generic horizontal fibers stay reduced and admit a regular tangent section. The new mixed-residual theorem can therefore bound their generic residual curves. That supplies bounded residual data in the omitted-component alternative, but it does not identify \(\mathcal O_R(-D)\) with a fixed bounded conormal kernel. A bounded flat Hilbert limit alone would still leave a variable line subbundle.

Finally, the actual first-order factor is useful only at its stated scope. The arc tangent vanishes on \(B\); if it is nonzero on every remaining component, it bounds the degree of \(B\cap D\). Extra zero components enlarge that vanishing block, and only the enlarged block's cut is controlled. Higher arc coefficients need not retain the same divisor factor. The companion keeps these distinctions explicit.

Thus the remaining reduced reducible problem is the fixed prime carried by an omitted component, or by a crossing whose support line is not selected by the available intrinsic kernels. No equality \(B=S\), bound for arbitrary nonreduced subcurves, or unrestricted Calabi–Yau finiteness claim is inferred.
