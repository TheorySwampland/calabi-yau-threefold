# Symbolic discriminant jets on a fixed tangent curve

Date: 2026-10-28. Status: new conditional normal-support bound and an exact residual correction, awaiting independent review. The earlier notes remain unchanged. No smooth adjunction formula is used for a Weil curve on a singular surface.

## Result

Retain the actual ideal-kernel setting and the normal integral support \(S\subset Y\) of [source-normal-residual.md](source-normal-residual.md). Suppose the first-order tangent system is nonzero, and let

\[
A\in|\mathcal A|,\qquad
\mathcal A=\lambda\otimes\omega_S^{-1},
\qquad A=F+M
\tag{J1}
\]

be a general Cartier tangent-limit divisor, decomposed into its full fixed Weil divisor \(F\) and its moving Weil divisor \(M\). The surface \(S\) can have isolated singularities. The retained actual identities are

\[
HA+HC=d\le K,\qquad
0\le b_A=-\chi(\mathcal O_A)\le b,\qquad
\lambda A=2b_A,
\qquad
S\gamma=2b_A-A^2+SC.
\tag{J2}
\]

Fix an integral reduced component \(R\) of \(F\) that is not contained in the residual curve \(C\). There is an intrinsic node smoothing line on \(R\),

\[
\boxed{\mathcal L_R
\simeq\mathcal O_R(A-D_R),\qquad
D_R=C\cap R\text{ finite effective Cartier}.}
\tag{J3}
\]

The fixed node determines a formal discriminant along \(R\). If its generic symbolic normal order is \(k\), its leading term is a nonzero global section

\[
q_k\in H^0\left(R,
\frac{I_R^{(k)}}{I_R^{(k+1)}}\otimes\mathcal L_R\right).
\tag{J4}
\]

Here \(I_R\) is the ideal in the smooth threefold \(Y\), and the symbolic power is the contraction of its ordinary power at the generic point of \(R\). One has \(k\ge2\). This construction uses symbolic powers specifically to retain singular points of \(R\), where the ordinary conormal symmetric power need not be the right sheaf.

**Bounded-order theorem.** For each fixed \(k_0\), one uniform integer \(a=a(k_0)\), depending only on the bounded ambient family and \(K\), has the following property:

\[
2\le k\le k_0
\quad\Longrightarrow\quad
AR\ge\deg D_R-a\,HR\ge-a\,HR.
\tag{J5}
\]

In particular, a nonzero quadratic symbolic discriminant jet gives (J5) with \(k_0=2\), even when \(R\) or \(S\) is singular. This replaces a normal-bundle splitting argument and requires no genus-zero or Cartier hypothesis on \(R\subset S\).

If every reduced component of \(F\) is not contained in \(C\) and has order at most \(k_0\), then

\[
\boxed{A^2\ge-aK.}
\tag{J6}
\]

For a residual curve meeting \(S\) properly, this closes the normal-support degree argument:

\[
\boxed{H^2S\le
18K^2(3K+2b+K+2+aK),}
\tag{J7}
\]

outside the already-bounded case where the complete tangent line bundle has surface image.

The new hypothesis is an upper bound on the first nonzero symbolic discriminant order. It is not a consequence of nodality alone. The zero-quadratic-jet case and fixed components contained in \(C\) are separated below.

## The residual correction to the smoothing line

Write \(E=s_S^*(I_{\mathcal Z}/I_{\mathcal Z}^2)\), so \(\det E=\lambda^{-1}\), and let \(T=\mathcal O_S(-A)\). The canonical torsion map \(T\to E\) has local column \((-b,a)\), where \((a,b)=I_C\) after dividing the incidence equations by the equation of \(S\).

At a general point of \(R\), the residual pair is not simultaneously zero because \(R\not\subset C\). Every directional determinant section vanishes there, so the source gradient has rank one. This rank condition is closed and holds on all of \(R\). Its rank never drops to zero, since every original curve has at worst an ordinary node. Thus there are vector-bundle sequences on the possibly singular integral curve \(R\),

\[
0\longrightarrow L_0\longrightarrow E|_R
\longrightarrow G\longrightarrow0,
\qquad G\hookrightarrow T_x^*X\otimes\mathcal O_R.
\tag{J8}
\]

The map \(T|_R\to E|_R\) lands in \(L_0\) and is generically nonzero. It is therefore a nonzero map of line bundles. Its zero scheme is a finite effective Cartier divisor \(D_R\). Since the inclusion \(L_0\hookrightarrow E|_R\) is a subbundle, a local generator has unimodular coordinates. Factoring the column \((-b,a)\) through it gives

\[
(a,b)\mathcal O_R=\mathcal O_R(-D_R),
\qquad D_R=C\cap R
\tag{J9}
\]

scheme-theoretically. In particular,

\[
L_0\simeq\mathcal O_R(-A+D_R),\qquad
G^{-1}\simeq\mathcal O_R(S+D_R).
\tag{J10}
\]

The second line is globally generated. The node Hessian gives
\(\lambda^{\otimes2}|_R\simeq\mathcal O_R\).
Dualizing the relative cotangent-complex presentation identifies the node smoothing line with

\[
\mathcal T^1_{\mathrm{node}}|_R
=\operatorname{coker}
(T_xX\otimes\mathcal O_R\to E^\vee|_R)
=L_0^\vee.
\tag{J11}
\]

Equations (J10)–(J11) prove (J3). The correction subtracts \(D_R\) from \(A|_R\), rather than adding it.

If \(C\cap S=Z\) is finite, then \(\mathcal O_Z\twoheadrightarrow\mathcal O_{D_R}\), so

\[
\deg D_R=\operatorname{length}D_R
\le\operatorname{length}Z.
\tag{J12}
\]

The [proper-residual Ext calculation](source-conductor-tangent.md#a-proper-residual-intersection-has-bounded-length) bounds the last quantity by \(K+2\) in the remaining complete-pencil case. The inequality (J5) itself does not need this length bound: its residual correction has the favorable sign.

## The intrinsic symbolic normal jet

The formal discriminant is constructed as in [the passive-discriminant note](source-passive-residual.md#the-intrinsic-formal-node-discriminant), but the completion is along the curve \(R\).

The relative singular locus of the proper nodal original family is finite and unramified over \(Y\). Its fixed-node section over \(R\) is open and closed in the base change. Idempotent lifting selects a formal component over \(\widehat Y_R\), and Nakayama makes that component a closed immersion into the completed base. The local node form \(uv=t\) makes its ideal invertible. Its formal discriminant line restricts to the intrinsic \(\mathcal L_R\) in (J11). These facts use [Stacks, Lemmas 53.20.1 and 53.20.11][node].

The general original curve is smooth, so its local discriminant equation is nonzero and has finite generic order \(k\) along \(R\). At the generic point of \(R\), both \(S\) and \(R\) are smooth and the residual pair has a unit. One can choose incidence generators with \(f(x,y)=h(y)\), \(g(x,y)=0\), where \(h=0\) is \(S\). Eliminate the source coordinate with nonzero derivative of \(f\). On \(R\), the remaining source gradient is zero. Hence both the critical value and its first parameter derivative vanish at the generic point of \(R\), proving \(k\ge2\).

This argument does not assert that the discriminant belongs to the ordinary square \(I_R^2\) at every singular point. It belongs to the symbolic power \(I_R^{(k)}\). To see the global assertion, restrict the formal line and its section to the finite thickening defined by \(I_R^{(k)}\). Completion changes nothing there, because \(I_R^k\subset I_R^{(k)}\). The quotient \(\mathcal O_Y/I_R^{(k)}\) has no zero-dimensional associated component. A section of an invertible sheaf on this thickening that vanishes at its generic point is therefore zero everywhere.

The same argument at order \(k+1\) gives the nonzero leading section (J4). Multiplication by \(I_R\) takes \(I_R^{(k)}\) into \(I_R^{(k+1)}\), so the quotient in (J4) is a coherent sheaf on \(R\). Its generic rank is \(k+1\), the dimension of degree-\(k\) polynomials in two normal variables.

Thus isolated singularities are retained in an actual coherent symbolic-jet sheaf. A rational quadratic form on the smooth part is not extended across them by assumption.

## Fixed-order symbolic jets of bounded curves are bounded

The reduced integral curves \(R\) under consideration have \(HR\le K\). Their arithmetic genera lie between zero and the plane-projection bound \((HR-1)(HR-2)/2\). Hence they belong to finitely many relative Hilbert schemes in the bounded ambient family.

Fix \(k_0\). The sheaves \(\mathcal O_Y/I_R^j\), for \(1\le j\le k_0+1\), form bounded families: take powers of the universal ideal and stratify for flatness. At the smooth generic point of \(R\), its ideal is a regular sequence of length two. Therefore the only difference between \(I_R^j\) and \(I_R^{(j)}\) is the zero-dimensional embedded part of \(\mathcal O_Y/I_R^j\). More precisely,

\[
\mathcal O_Y/I_R^{(j)}
\simeq(\mathcal O_Y/I_R^j)/\mathcal T_j,
\tag{J13}
\]

where \(\mathcal T_j\) is the maximal zero-dimensional subsheaf.

The length of this subsheaf is uniformly bounded:

\[
\operatorname{length}\mathcal T_j
=h^0(\mathcal T_j)
\le h^0(\mathcal O_Y/I_R^j).
\tag{J14}
\]

The last dimensions have a uniform upper bound in a finite-type projective family. Thus the quotients (J13) occur in finitely many relative Quot schemes, with finitely many Hilbert polynomials. Nested quotients give a finite-type flag parameter space for
\[
\mathcal O_Y/I_R^{(j+1)}
\twoheadrightarrow\mathcal O_Y/I_R^{(j)}.
\]
Taking its kernel proves boundedness of

\[
\mathcal F_{j,R}=I_R^{(j)}/I_R^{(j+1)}
\quad (1\le j\le k_0).
\tag{J15}
\]

Normalize the bounded reduced curve family after finite stratification and finite covers of strata as necessary. Let \(\nu:\widetilde R\to R\) denote its fiber normalization. These are bounded families of smooth projective curves with ample \(\nu^*H\). The ordinary pullbacks of (J15) are bounded coherent sheaves. Removing their maximal zero-dimensional torsion preserves boundedness by the same length-and-Quot argument. The resulting sheaves

\[
\mathcal V_{j,R}
=(\nu^*\mathcal F_{j,R})/\text{torsion}
\tag{J16}
\]

are vector bundles on \(\widetilde R\).

Relative Serre generation for their duals gives a uniform integer \(a=a(k_0)\) such that every \(\mathcal V_{j,R}^\vee(a\nu^*H)\) is globally generated. Dualizing,

\[
\mathcal V_{j,R}
\hookrightarrow
\mathcal O_{\widetilde R}(a\nu^*H)^{\oplus N_{j,R}}.
\tag{J17}
\]

Only the existence of a common \(a\) matters; the numbers of summands can be enlarged uniformly after stratification.

This proof uses a fixed symbolic order. It gives no estimate independent of \(j\) when the first nonzero discriminant order grows.

## A bounded-order jet controls the actual intersection

Pull the nonzero section (J4) to \(\widetilde R\) and then pass to (J16). It remains nonzero because it was generically nonzero. It gives

\[
\nu^*\mathcal L_R^{-1}\longrightarrow\mathcal V_{k,R}.
\]

When \(k\le k_0\), composing with (J17) has a nonzero component. Consequently

\[
H^0\bigl(\widetilde R,
\nu^*\mathcal L_R(aH)\bigr)\ne0,
\qquad
\deg\nu^*\mathcal L_R\ge-a\,HR.
\tag{J18}
\]

Degree of a line bundle is preserved by normalization of an integral projective curve. Thus (J3) and (J18) give exactly (J5).

To sum this over the full fixed Weil divisor, use numerical intersection on the normal surface. If \(M\) has no fixed component, two general moving members have no common prime, so \(M^2\ge0\). Distinct effective prime curves have nonnegative numerical intersection. These statements follow from Mumford's numerical pullback on a resolution, as used in [source-contained-cartier.md](source-contained-cartier.md). Hence

\[
AM=M^2+FM\ge0.
\tag{J19}
\]

Since \(A\) is Cartier, its intersection with an integral curve \(R\) is precisely the degree of \(\mathcal O_R(A)\), regardless of whether \(R\) is Cartier. If \(F=\sum n_RR\), the hypotheses of the bounded-order theorem give

\[
A^2=AM+\sum_Rn_R\,AR
\ge-a\sum_Rn_R\,HR
\ge-a\,HA
\ge-aK.
\tag{J20}
\]

This proves (J6), without applying smooth component adjunction at singular points.

For a proper residual intersection, \(SC\le K+2\) outside the complete-system surface-image case. The [normal-support shift](source-normal-residual.md#the-exterior-euler-sequence-supplies-the-shift) says that \(S+3H\) is nef. Combining it with (J2), (J20), and the all-genus nef-functional estimate gives (J7).

## What remains when the quadratic jet vanishes

The [smooth residual-free argument](source-fixed-tangent-curve.md#vanishing-discriminant-hessian-forces-verticality) obtains more than a bound for the moving degree. If the quadratic parameter discriminant is zero, a saturated divided tangent covector gives a quotient line \(J\) of the fixed trivial source space. Its restriction to the source tangent plane is everywhere surjective and has isotropic kernel. The other isotropic branch then identifies \(J\) with a subline of that same trivial space. Its degree is both nonnegative and nonpositive, so the fixed component is vertical.

With residual contacts or isolated singular points of \(S\), the argument on the complement of those points still gives a rational isotropic line. After saturation on the normalization of \(R\), however, the restriction to the source tangent plane may acquire a finite zero divisor. It can only imply a bounded positive moving degree unless that divisor is excluded or otherwise controlled in the normal-jet argument. A bound for the moving degree alone is insufficient: in the remaining smooth rational coefficient-one branch, adjunction already bounds it by two, while the negative normal degree can still escape.

If \(R\subset C\), the map \(T|_R\to L_0\) is identically zero; there is no finite divisor \(D_R\) satisfying (J10). One must first factor the positive generic residual order along \(R\), and the correction then involves its normal direction inside \(S\). The formula (J3), and hence the bound (J5), is not asserted for such a component.

## The exact finite obstruction on a horizontal rational component

There is a sharper statement in the coefficient-one horizontal case isolated by the conductor reduction. Suppose \(R\) is a smooth rational component of \(A\) of coefficient one, is not contained in \(C\), and the induced moving tangent map on \(R\) is nonconstant. The normal surface \(S\) is allowed to be singular at points of \(R\).

The partial-normalization adjunction identity is

\[
\omega_A|_R\simeq\omega_R(\Delta_R).
\tag{J21}
\]

Here \(\Delta_R\) is the conductor divisor separating this smooth component from the rest of \(A\). Because \(\omega_A=\lambda|_A\) and the node Hessian gives \(\deg\lambda|_R=0\), one has \(\deg\Delta_R=2\). This is the same conductor budget that, in the normal-support reduction, excludes a singular rational or elliptic component from being horizontal.

Let \(B_R\) be the zero divisor of

\[
dh:\mathcal O_R(-S)\longrightarrow N_{R/Y}^{\vee}.
\tag{J22}
\]

It measures the failure of \(S\) to be smooth along \(R\). The map is generically nonzero since \(S\) is normal. If \(I_R=(u,v)\) and \(I_A=(h,k)\), write
\[
h=a u+b v,\qquad k=c u+d v.
\]
The determinant \(ad-bc\) cuts the conductor divisor in (J21): it is the determinant of the map between the two conormal presentations, equivalently the adjunction map \(\omega_R\to\omega_A|_R\). Any common factor of \(a|_R,b|_R\) divides this determinant. Therefore

\[
B_R\le\Delta_R,\qquad
b_R:=\deg B_R\le2.
\tag{J23}
\]

Saturate the image of (J22) and let \(\mathcal U\) be its line quotient in \(N_{R/Y}^\vee\). Then

\[
\mathcal U
\simeq\omega_R^{-1}\otimes\mathcal O_R(S-B_R).
\tag{J24}
\]

Indeed the saturated image is \(\mathcal O_R(-S+B_R)\), and
\(\det N_{R/Y}=\omega_R\) because \(K_Y=0\).

The first normal derivatives of the actual tangent sections map to the torsion-free quotient of \(I_{R/S}/I_{R/S}^2\), which is precisely \(\mathcal U\). Hence they define

\[
\beta_0:T_xX\otimes\mathcal O_R\longrightarrow
J_0:=\mathcal O_R(A)\otimes\mathcal U.
\]

This map is nonzero because \(R\) has coefficient one in a general tangent divisor. Remove its common zero divisor \(E_0\), obtaining a surjection onto \(J=J_0(-E_0)\). Using (J24) and \(\deg\lambda|_R=0\),

\[
\boxed{\deg J=2-b_R-\deg E_0.}
\tag{J25}
\]

The quotient \(J\) defines the induced tangent map on \(R\); it has positive degree in the horizontal case.

Suppose now that the quadratic parameter discriminant \(q_2\) vanishes. Let \(\mathcal P\subset T_xX\otimes\mathcal O_R\) be the source node plane from (J8), and let \(E\) be the common zero divisor of the restriction \(\beta|_{\mathcal P}:\mathcal P\to J\). Then

\[
\boxed{E\le D_R+B_R.}
\tag{J26}
\]

This inequality retains orders, not just the support of the exceptional points. A local calculation proves it without assuming \(S\) smooth. Choose normal coordinates \((\xi,t)\) to the smooth \(R\subset Y\), with
\(dh|_R=e\,d\xi\), where \(e\) cuts \(B_R\). Choose incidence generators so the source gradient of the first equation is the coordinate \(u\), while that of the second vanishes. Along \(R\), their residual coefficients can then be written \((a,b)=(d,0)\), where \(d\) cuts \(D_R\).

Write \(\beta=(\beta_u,\beta_{\mathcal P})\) in this splitting and let \(Q\) be the invertible matrix of the source node quadratic form on \(\mathcal P\). Eliminate \(u\). The linear parameter term substituted for it is \(-de\,\xi\). The \(t^2\) and \(\xi t\) coefficients of the vanishing quadratic critical value give, after absorbing a sign into a regular vector \(\eta\),

\[
\beta_{\mathcal P}^{\,t}Q^{-1}\beta_{\mathcal P}=0,
\qquad
de\,\beta_u=\eta^tQ^{-1}\beta_{\mathcal P}.
\tag{J27}
\]

For the unsaturated covector, these follow by writing its first normal derivative as
\(\beta_{0,u}=d\,g_{ut}-b_t\) and
\(\beta_{0,\mathcal P}=d\,g_{\mathcal P t}\).
The mixed critical-value coefficient is
\(e(b_t-dg_{ut})\) minus the mixed quadratic contribution of the critical point. All remaining coefficients are regular, since the eliminated source derivative and \(Q\) are invertible along all of \(R\). Dividing the first identity by the square of the common factor of \(\beta_0\), and the second by that factor, gives (J27) for the saturated \(\beta\).

At a zero of \(\beta_{\mathcal P}\), surjectivity of the full \(\beta\) makes \(\beta_u\) a unit. The second identity in (J27) therefore bounds the common zero order of \(\beta_{\mathcal P}\) by the sum of the orders of \(d\) and \(e\). This proves (J26).

After removing \(E\), the map
\(\mathcal P\twoheadrightarrow J(-E)\)
has an isotropic kernel by the first identity in (J27). The other node branch is therefore a subline of the trivial source bundle isomorphic to \(J(-E)\). It follows that

\[
0\le\deg J\le\deg E\le\deg D_R+b_R.
\tag{J28}
\]

Combining this with (J25), the exact remaining horizontal obstruction is

\[
\boxed{1\le\deg J\le
\min\{\,2-b_R,\ \deg D_R+b_R\,\}.}
\tag{J29}
\]

In particular:

* If \(b_R=2\), the component is vertical.
* If \(b_R=0\), a horizontal zero-quadratic-jet component must meet the residual curve.
* If \(b_R=1\), its moving degree is exactly one.
* If \(b_R=1\) and \(D_R=0\), then \(E=B_R\) and the other node branch is a constant line in \(T_xX\): its line bundle \(J(-E)\) has degree zero and is a subbundle of the trivial bundle.

These alternatives do not bound \(AR\) or the first nonzero higher discriminant order. They identify precisely how residual contact and a degree-one surface defect can prevent the zero-quadratic-jet proof from forcing verticality. The missing higher-order or derived constraint is therefore retained, rather than replaced by a bound on the moving degree that is already too weak.

## Scope

The new unconditional statements are the exact smoothing line (J3), the global symbolic leading jet (J4), and boundedness of its graded sheaf at every fixed order. Together they prove a support bound under a precise bounded-order hypothesis, including singular fixed curves and normal surface singularities.

A nonzero quadratic jet gives the required order bound immediately. For a smooth rational coefficient-one component, (J26)–(J29) sharpen the remaining zero-jet obstruction to the finite residual and surface defects. The remaining mechanism is to exclude the stated horizontal alternatives, or to bound their higher discriminant order using the actual node, residual, and point-object constraints. Contained residual fixed components require their additional normal correction as well. No unrestricted kernel-existence or Calabi–Yau deformation-finiteness result is claimed.

[node]: https://stacks.math.columbia.edu/tag/0C58
