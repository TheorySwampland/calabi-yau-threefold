# Bounding transposed point objects through their tangent system

Date: 2026-10-28. Status: new exploratory deduction, awaiting independent review. All hypotheses of the retained actual ideal-kernel sector remain in force. The unrestricted deformation-finiteness question is not settled.

## Result and setting

Use the notation of the pinned [source-presentation theorem][source]. Thus

\[
P=I_{\mathcal Z},\qquad
\Theta=\Phi_P^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad A_x=\Theta(\mathcal O_x),
\tag{P1}
\]

and \(\mathcal Z\to Y\) is the actual flat family of connected reduced nodal source curves \(C_y\), smooth in general. The distinguished common point supplies \(1\le b\le49\). The bounded parameter pairs admit very ample bundles \(H\) for which every ordinary transposed curve has Hilbert polynomial

\[
P_{D_x}(n)=dn-b,\qquad 1\le d\le K
\tag{P2}
\]

with one uniform \(K\). The inherited nonflat locus \(\Sigma\subset X\) has dimension at most one, and its common-point subset \(F\) is finite. For \(x\in\Sigma\setminus F\), the exact special-object structure is

\[
0\longrightarrow T_x\longrightarrow A_x
\longrightarrow I_{C_x}(-S_x)\longrightarrow0,
\tag{P3}
\]

where \(S_x\) is the full divisorial transposed fiber, \(C_x\) is its residual locally complete-intersection curve, and \(T_x\) is a line bundle on \(S_x\).

This note gives four refinements.

* The torsion line is canonically a canonical-minus-nef line: \(T_x\simeq\omega_{S_x}\otimes\lambda_x^{-1}\), where \(\lambda_x=s_x^*\omega_{\mathcal Z/Y}\) is nef on \(S_x\).
* If \(S_x\) is integral and no component of \(C_x\) lies in \(S_x\), first-order source directions produce actual flat limits \(C_x\cup A_v\) with polynomial (P2). If the tangent system of the \(A_v\)'s has two-dimensional image, then \(H^2S_x\le K^2\), and all such point objects are bounded.
* Every common point whose full gradient degeneracy scheme has codimension two has the same invariant \(b\) as the distinguished point. Its source directions also produce bounded flat-limit curves and a specific cohomology jump. A simultaneous bound relative to the original parameter polarization is still needed for all common-point objects.
* In the integral, residual-free case, simplicity forces an exact cohomological obstruction. The torsion divisor cannot lie sufficiently far inside a fixed translate of the nef cone. This identifies an actual remaining obstruction in the pencil case.

## The torsion line and its nef companion

Fix \(x\in\Sigma\setminus F\), and abbreviate \(S=S_x\), \(C=C_x\). The embedding of \(\{x\}\times S\) in \(\mathcal Z\) defines a section over \(S\), denoted \(s\). Put

\[
E=s^*(I_{\mathcal Z}/I_{\mathcal Z}^2),
\qquad
\lambda=(\det E)^{-1}=s^*\omega_{\mathcal Z/Y}.
\tag{P4}
\]

These are a rank-two vector bundle and a line bundle on the full scheme \(S\). Adjunction uses \(K_X\simeq\mathcal O_X\). Locally on \(Y\), the two restricted incidence equations have the form

\[
a=h a',\qquad b'=h b'',\qquad
S=(h),\qquad C=(a',b''),
\tag{P5}
\]

with \(a',b''\) having no common divisorial factor. The restricted ideal complex is the cokernel of

\[
R\xrightarrow{(-h b'',h a')}R^2.
\tag{P6}
\]

Its torsion generator is \((-b'',a')\), modulo multiplication by \(h\). Under a change of the two conormal equations, this generator transforms by their determinant and by the inverse change of the defining equation of \(S\). Consequently the intrinsic line is

\[
\boxed{\quad
T_x\simeq\det E\otimes\mathcal O_S(S)
\simeq\omega_S\otimes\lambda^{-1}.
\quad}
\tag{P7}
\]

This includes the full multiplicity of \(S\). It is stronger than knowing that the torsion is an unspecified invertible sheaf on its support.

The source gradients give \(E\to T_x^*X\otimes\mathcal O_S\). Their maximal minors are sections of \(\lambda\). At a parameter where \(x\) is smooth on the original curve, some minor is nonzero. At a node the gradient has rank one, and its nondegenerate node Hessian gives \(\lambda^{\otimes2}\simeq\mathcal O\) on the reduced node-at-\(x\) locus, exactly as in the [common-point argument][common]. For any integral curve \(\Gamma\subset S\), either a minor restricts nontrivially to \(\Gamma\), or \(\Gamma\) lies in that node locus. Hence

\[
\lambda\cdot\Gamma\ge0.
\tag{P8}
\]

Thus \(\lambda\) is nef on \(S\). No semiampleness theorem on this generally singular surface is being asserted.

## An actual tangent system of bounded curves

For this section assume that \(S\) is integral and no irreducible component of \(C\) is contained in \(S\), allowing \(C=\varnothing\). Since \(C\) is a locally complete-intersection curve, \(h\) is a nonzerodivisor on \(\mathcal O_C\). Put \(Z_0=C\cap S\), a zero-dimensional complete intersection. The conormal map to the divisorial fiber gives

\[
0\longrightarrow T_x\longrightarrow E
\xrightarrow{\gamma}I_{Z_0/S}\otimes\mathcal O_S(-S)\longrightarrow0.
\tag{P9}
\]

Set

\[
\mathcal A=T_x^{-1}
=\lambda\otimes\omega_S^{-1}.
\tag{P10}
\]

A vector \(v\in T_xX\) gives a directional gradient \(\delta_v:E\to\mathcal O_S\). Restricting it to the kernel in (P9) defines

\[
k:T_xX\longrightarrow H^0(S,\mathcal A),
\qquad v\longmapsto k_v.
\tag{P11}
\]

Equivalently \(k_v=\gamma\wedge\delta_v\), with its natural determinant identification. Write \(V=\operatorname{im}k\); its dimension is at most three.

**Tangent-limit lemma.** Every nonzero \(k_v\) cuts out an effective Cartier divisor \(A_v\subset S\), possibly empty, such that the scheme union \(\Gamma_v=C\cup A_v\) is the flat limit of ordinary transposed curves along a source arc tangent to \(v\). Its intersection is \(C\cap A_v=Z_0\). In particular

\[
P_{\Gamma_v}(n)=dn-b,\qquad
H\cdot A_v+H\cdot C=d\le K.
\tag{P12}
\]

**Proof.** Choose an algebraic smooth source curve through \(x\), tangent to \(v\), and otherwise avoiding \(\Sigma\). Such a choice is possible because \(\dim\Sigma\le1\). Write its parameter as \(t\), and abbreviate the two residual equations by \(a,b'\). Along the arc the incidence equations have the form

\[
f_t=ha+t\alpha_t,\qquad
g_t=hb'+t\beta_t,
\qquad (a\beta_0-b'\alpha_0)|_S=k_v.
\tag{P13}
\]

in the corresponding trivializations. The maximal minors of

\[
\begin{pmatrix}a&-\alpha_t\\ b'&-\beta_t\\ t&h\end{pmatrix}
\tag{P13a}
\]

generate \((f_t,g_t,a\beta_t-b'\alpha_t)\), which agrees with the incidence ideal for \(t\ne0\). At \(t=0\), put \(k=a\beta_0-b'\alpha_0\). Since \(k\in(a,b')\) and \(h\) is a nonzerodivisor modulo \((a,b')\),

\[
(ha,hb',k)=(a,b')\cap(h,k).
\tag{P13b}
\]

This is precisely the scheme union \(C\cup A_v\); its intersection is \((a,b',h)\). The nonzero section \(k_v\) is regular on the integral \(S\). Both constituent curves are Cohen–Macaulay and meet in dimension zero, so their union is a pure Cohen–Macaulay curve. The Hilbert–Burch presentation (P13a) consequently has the expected grade two, and its total quotient is Cohen–Macaulay with \(t\) a nonzerodivisor. Thus it is the flat closure, with no additional saturation or embedded term. The local closures glue, and (P2) proves (P12). \(\square\)

This construction uses the actual kernel. It does not substitute an arbitrary curve of the same numerical class. In particular

\[
T_x\simeq\mathcal O_S(-A_v),
\qquad
\omega_{A_v}\simeq\lambda|_{A_v}.
\tag{P14}
\]

There is a useful bounded genus calculation retaining the residual curve. The section \(s_C:C\to\mathcal Z\) gives another line bundle \(\lambda_C=s_C^*\omega_{\mathcal Z/Y}\), nef by exactly the same gradient-and-node argument as (P8). Dividing the two incidence equations by \(h\) identifies their conormal on \(C\) with \(N_{C/Y}^\vee\otimes\mathcal O_C(-S)\), so adjunction gives

\[
\lambda_C\simeq\omega_C\otimes\mathcal O_C(2S).
\tag{P14a}
\]

Consequently \(\chi(\mathcal O_{A_v})\le0\) and \(\chi(\mathcal O_C)\le S\cdot C\). The union sequence and (P12) give

\[
-b=\chi(\mathcal O_C)+\chi(\mathcal O_{A_v})-S\cdot C.
\tag{P14b}
\]

Combining these identities yields the uniform interval

\[
\boxed{\quad
-b\le\chi(\mathcal O_{A_v})\le0,
\qquad S\cdot C-b\le\chi(\mathcal O_C)\le S\cdot C.
\quad}
\tag{P14c}
\]

Thus the actual \(A_v\)'s already have finitely many Hilbert polynomials. When \(C=\varnothing\), this recovers \(\chi(\mathcal O_{A_v})=-b\) and arithmetic genus \(b+1\). No connectedness assumption is used. When a residual component is contained in \(S\), the nonzerodivisor step in (P13b) fails, so this union and Euler argument is not asserted.

## A surface-degree bound outside the pencil case

**Theorem.** In the setting of the tangent-limit lemma, suppose the rational map defined by \(V\) has two-dimensional image. Then

\[
\boxed{\qquad H^2\cdot S\le d^2\le K^2.\qquad}
\tag{P15}
\]

Moreover the special point objects \(A_x\) satisfying these hypotheses form a bounded family over the bounded parameter sector.

**Proof.** Resolve \(S\) and the base ideal of \(V\) by \(\pi:\widetilde S\to S\). Let \(M\) be the free moving part of \(\pi^*V\), and put \(H'=\pi^*(H|_S)\). Then \(H'\) is nef and big, while \(M\) is nef with

\[
M^2\in\mathbf Z_{>0},\qquad
H'M\le H'\pi^*A_v\le d,
\qquad (H')^2=H^2S.
\tag{P16}
\]

The middle inequality keeps the effective fixed part; exceptional components have nonnegative, possibly zero, \(H'\)-degree. The surface Hodge-index inequality gives

\[
(H^2S)M^2\le(H'M)^2\le d^2.
\tag{P17}
\]

Since \(M^2\ge1\), this is (P15). In fact \(M^2\) is the degree of the resolved tangent map to \(\mathbf P^2\), giving the sharper denominator \(M^2\).

Integral surfaces of bounded degree in a bounded projective ambient family form a bounded collection, by the usual Chow/Hilbert boundedness theorem. Together with (P12) and (P14c), this bounds the incidence pairs \((S,A_v)\). For a bounded family of Cartier divisors \(S\), there is a uniform \(m\) for which \(mH-S\) is ample, so

\[
0\le S\cdot C\le mH\cdot C\le mK.
\tag{P17a}
\]

Equation (P14c) therefore bounds the Hilbert polynomial of \(C\) as well. Hence \(\mathcal O_S(-A_v)\) and \(I_C(-S)\) are bounded relative sheaves. After finite stratification, extensions

\[
0\longrightarrow\mathcal O_S(-A_v)
\longrightarrow A_x\longrightarrow I_C(-S)
\longrightarrow0
\tag{P18}
\]

are parametrized by finite-dimensional relative Ext spaces of bounded rank. Hence the middle sheaves are bounded. \(\square\)

The degree estimate is insensitive to normality of the integral surface. The proof takes place on its resolution. It does not cover a nonintegral divisorial fiber or a residual curve with a component contained in the surface.

If \(V\) has image a curve, the moving part instead has \(M^2=0\), and (P17) gives no surface-degree bound. This is a precise failure of the argument: even three independent source-direction sections can define a system composed with a pencil. If \(V=0\), higher-order source motion is required before obtaining any flat-limit section, which is another retained boundary.

## The actual obstruction in the pencil case

Retain integral \(S\), empty residual curve, and a nonzero \(k_v\), but allow the tangent system to be composed with a pencil. Put \(A=A_v\). The actual simplicity \(\operatorname{End}(A_x)=\mathbf C\) forces

\[
\operatorname{Hom}(\mathcal O_Y(-S),\mathcal O_S(-A))=0.
\tag{P19}
\]

Indeed, any nonzero map between the quotient and subobject in (P18) would give a nonzero square-zero endomorphism of its middle term. Also (P18) cannot split, so its Ext group is nonzero. Consequently

\[
H^0(S,\mathcal O_S(S-A))=0,
\qquad H^1(S,\mathcal O_S(S-A))\ne0.
\tag{P20}
\]

Since \(A\) is Cartier on \(S\), there is an exact sequence

\[
0\longrightarrow\mathcal O_Y
\longrightarrow I_A(S)
\longrightarrow\mathcal O_S(S-A)\longrightarrow0.
\tag{P21}
\]

Strictness of \(Y\) turns (P20) into the concrete conditions

\[
\boxed{\qquad h^0(Y,I_A(S))=1,
\qquad H^1(Y,I_A(S))\ne0.\qquad}
\tag{P22}
\]

Thus the actual torsion divisor is the unique member of its linear system containing the bounded flat-limit curve, and its ideal has a required cohomology jump. This excludes using arbitrary impure rank-one sheaves as evidence for the remaining obstruction.

There is a uniform consequence. The ideals \(I_A\) belong to the bounded Hilbert families (P12). Three successive relative evaluation surjections, followed by finite stratification, give resolutions beginning

\[
0\to K_3\to F_2\to F_1\to F_0\to I_A\to0,
\tag{P23}
\]

where every \(F_i\) is a finite sum of \(\mathcal O_Y(-aH)\), with finitely many integers \(a\). Choose \(m_0\) greater than all of them. If \(S-m_0H\) were nef, every summand of \(F_i(S)\) would be ample. Kodaira vanishing on the smooth \(K\)-trivial \(Y\), and three dimension-shifting steps ending in \(H^4(K_3(S))=0\), would give \(H^1(I_A(S))=0\). Therefore

\[
\boxed{\qquad S-m_0H\ \text{is not nef}.\qquad}
\tag{P24}
\]

This does not bound \(H^2S\) near the boundary of the effective or nef cone. It isolates exactly where a sequence of actual unbounded torsion divisors would have to remain. The nonempty-residual case has additional local Ext contributions and is not covered by the cohomological argument (P19)–(P24).

## The common-point volume and its actual flat limit

For every \(x\in F\), the common-section Koszul calculation gives

\[
[A_x]=[E_x]-[L_x^{-1}],\qquad
c_2(E_x)=\beta,
\qquad L_x\beta=2b,
\tag{P25}
\]

where \(\beta\) is the fixed class of the ordinary transposed curves. The last two identities follow from \(\operatorname{ch}_2(A_x)=-\beta\) and \(\operatorname{ch}_3(A_x)=\chi(A_x)=b\), using that \(E_x\) has rank two. They do not require an expected-codimension hypothesis.

Now assume the full gradient degeneracy scheme \(B_x\) has codimension two. The retained [spherical-bundle theorem][constraint] applies at this point and gives

\[
L_x^3=2b_x,\qquad |2L_x|\text{ free},\qquad
\chi(A_x)=b_x,
\qquad b_x=h^0(B_x,\mathcal O_{B_x}).
\tag{P26}
\]

Constancy of the numerical class of \(A_x\) now proves

\[
\boxed{\qquad b_x=b\le49\qquad}
\tag{P27}
\]

at every such common point, not only the distinguished one. This bounds the pairs \((Y,L_x)\) abstractly by the same argument used for the distinguished point. It does **not** yet bound them simultaneously with the original \(H\): changing the identification of the parameter variety for each \(x\) is not permitted in one whole-point-family generator estimate. In particular, bounded cube alone cannot be substituted for bounded \(H^2L_x\).

There is additional information in the fixed \((Y,H)\) frame. Put \(N_x=E_x^\vee\). The gradient map identifies \(T_xX\) with \(H^0(Y,N_x)\), of dimension three. A general directional section \(s_v\) is regular: outside \(B_x\) the three sections generate a rank-two bundle, while along the codimension-two \(B_x\) their evaluation has rank one. The section-incidence dimension count therefore leaves a pure codimension-two zero scheme \(Z_v\), and no divisorial zero. Equivalently, along an arc leaving the common point, both incidence equations vanish to first order in the arc parameter; dividing both by that parameter gives the regular zero scheme of \(s_v\). Hence \(Z_v\) is an actual flat limit with the same polynomial (P2).

Its section sequence and the retained spherical cohomology give

\[
0\longrightarrow\mathcal O_Y\longrightarrow N_x
\longrightarrow I_{Z_v}\otimes L_x\longrightarrow0,
\qquad
h^0(I_{Z_v}\otimes L_x)=2,
\qquad h^1(I_{Z_v}\otimes L_x)=1.
\tag{P27a}
\]

Adjunction gives \(L_x|_{Z_v}\simeq\omega_{Z_v}\). Thus the unbounded datum, if any, is a nef big line bundle extending the canonical line of a bounded actual curve and satisfying the nonzero cohomology condition (P27a). The same uniform resolution argument as in (P23) implies

\[
L_x-m_0H\ \text{is not nef}
\tag{P27b}
\]

for a uniform \(m_0\), enlarged if necessary. This is a restriction on the actual common-point polarizations, not a replacement for their simultaneous boundedness.

If one additionally bounds \(H^2L_x\), then effective divisors representing \(L_x\) have bounded degree in the fixed projective frame, so these line bundles form a bounded relative family. Their three gradient sections then give bounded kernels \(E_x\); the nonzero Postnikov extension belongs to a one-dimensional Ext space by the retained spherical-bundle calculation. Under that additional bound all common-point objects are bounded. A bound on their number is unnecessary. If \(F\) consists only of the original distinguished point, its boundedness in the original frame was already established in the source theorem.

Common points with a divisorial node-at-\(x\) locus are not covered by (P26). Their contractions supplied by the common-point theorem contract that divisor to a point.

There is an additional restriction on this remaining case. Let \(D\) be an integral projective surface contained in the node-at-\(x\) locus. Ordering the two node branches gives a finite étale double cover of \(D\) and a map to

\[
\mathbf P(T_xX)\times\mathbf P(T_xX)\setminus\Delta.
\tag{P28}
\]

On a resolution, write \(H_1,H_2\) for the two nef hyperplane pullbacks. The diagonal has class \(h_1^2+h_1h_2+h_2^2\), so avoidance of the diagonal gives

\[
H_1^2+H_1H_2+H_2^2=0.
\tag{P29}
\]

Every summand is nonnegative. Thus the joint tangent-pair map has image of dimension at most one. On a positive-dimensional complete fiber, both branch tangent directions are constant. The formal-coordinate argument in the common-point theorem applies separately to the ordered smooth branches: all coefficients are global functions on a projective integral curve and are constant. If the original curves were integral at a general parameter of \(D\), one fixed formal branch would make them identical, contradicting the distinctness of the point objects. Therefore a divisorial node-at-\(x\) locus is necessarily contained generically in the reducible-curve boundary. Arbitrary divisorial degeneration is not being left as an unspecified possibility.

## A conditional completion theorem

Suppose a collection of actual sources in the bounded \(b\le49\) sector satisfies both conditions:

1. Every common point has full gradient degeneracy scheme of codimension two, and its polarization \(L_x\) has uniformly bounded \(H^2L_x\) in the original bounded parameter frame. It is enough instead that the distinguished point is the only common point.
2. Every other nonflat transposed fiber has integral divisorial part, its residual curve has no component contained in that divisor, and its tangent system (P11) has two-dimensional image.

Then **all** transposed point objects belong to one bounded family: ordinary points are bounded by (P2), noncommon special points by (P15)–(P18), and common points by the simultaneous-frame argument following (P27b). For a fixed relative generator of the bounded parameter families, all Ext dimensions against these objects consequently have one uniform bound. The retained [relative generator-finiteness theorem][generator] proves finitely many of the exact smooth projective deformation classes of these sources. The retained deformation-spectrum theorem then makes their full deformation saturation algebraically bounded.

These are hypotheses on actual point-object geometry, not on a K3 gluing format. Their automatic validity has not been proved. The remaining source mechanism has now been reduced to specific alternatives: a pencil or higher-order tangent system; a nonintegral divisorial fiber or a residual component contained in it; uncontrolled simultaneous polarizations at further common points; or a common point whose divisorial node locus lies in the reducible boundary. Equations (P22), (P24), and (P27a)–(P27b) constrain the residual-free pencil case and the simultaneous-polarization issue. No unbounded sequence realizing these alternatives has been constructed.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[common]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-curve-kernel-common-point.md
[constraint]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[generator]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md
