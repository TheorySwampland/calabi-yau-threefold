# Normal support and the residual correction

Date: 2026-10-28. Status: exploratory deduction with proof, awaiting independent review. The sixth-batch notes remain unchanged. This continuation extends the uniform nef shift from smooth support to arbitrary normal integral Cartier support, and combines the global passive-discriminant theorem with the moving part of the actual tangent system. It also separates residual cycle persistence outside the surface from the curve contained in it.

## Statement

Retain the actual nodal common-point ideal-kernel sector and the bounded parameter family \((Y,H)\), with \(H\) very ample. Let \(\gamma\) be the class of the ordinary smooth integral transposed curves, with

\[
d=H\gamma\le K,\qquad P_\gamma(n)=dn-b,\qquad1\le b\le49.
\tag{N1}
\]

At a noncommon nonflat source point \(x\), the retained point sheaf has its intrinsic torsion sequence

\[
0\longrightarrow i_*(\omega_S\otimes\lambda^{-1})
\longrightarrow M_x\longrightarrow I_C(-S)\longrightarrow0.
\tag{N2}
\]

The full effective Cartier surface \(S\) and residual lci curve \(C\) need not be reduced in this notation. The normal-support conclusions below explicitly assume that the full \(S\) is integral and normal. The line \(\lambda=s_S^*\omega_{\mathcal Z/Y}\) is nef, and the actual first-order determinant system is

\[
V\subset H^0(S,\lambda\otimes\omega_S^{-1}).
\]

**Normal nef-shift theorem.** If \(S\subset Y\) is any normal integral effective Cartier surface, then

\[
\boxed{S+3H\text{ is nef on }Y.}
\tag{N3}
\]

This statement uses \(K_Y\simeq\mathcal O_Y\), very ampleness of \(H\), and normality of \(S\). It does not require rational, canonical, or log-canonical singularities, and does not use a kernel equivalence. It strengthens the proposed shift by \(4H\) to the same \(3H\) shift as in the [smooth-support theorem](source-genus-two-surface.md).

In the actual kernel sector, the established all-genus nef-functional estimate therefore gives

\[
\boxed{H^2S+3H^3\le18d^2(S\gamma+3d).}
\tag{N4}
\]

Thus a uniform upper bound for \(S\gamma\) bounds all these normal support surfaces and their full point objects in the original parameter frame.

Two concrete extensions follow.

* If the actual first-order system on the full normal integral \(S\) is zero, then \(S\gamma=0\), so \(H^2S\le54K^3\). This permits an arbitrary residual curve, including contained components, and assumes no regular tangent section.
* Suppose \(V\ne0\), choose its Cartier tangent curve \(A\subset S\), assume no component of \(C\) lies in \(S\), and suppose \(A^2\ge0\). Then all such supports are bounded, including the zero-charge case \(-\chi(\mathcal O_A)=0\). A uniform bound is
  \[
  H^2S\le\max\{K^2,\ 18K^2(3K+2b+K+2)\}.
  \tag{N5}
  \]
  The bound does not require movability, smoothness of \(S\), or positive tangent-curve charge.

For a third extension, suppose the whole residual scheme \(C\) is contained in the normal \(S\) and is an effective Cartier divisor on \(S\). Then the supporting [contained-Cartier calculation](source-contained-cartier.md) proves \(SC\le d^2/16\). With \(V\ne0\) and \(A^2\ge0\), this gives the support bound \(H^2S\le18d^2(3d+2b+d^2/16)\). Cartier containment on \(S\) is an additional hypothesis; lci containment in \(Y\) does not imply it at a singular point of \(S\).

These are support-degree results. The [full support-degree completion criterion](point-object-moduli.md) then bounds the actual torsion lines, residual schemes, and extension middle terms; a separate residual Hilbert-polynomial bound is not an additional hypothesis after \(S\) is bounded.

There is also a completion for mixed supports, with no normality assumption.

**Mixed-support theorem.** Suppose every reduced component of the full \(S\) either has identically zero actual first-order tangent system, or the rational map of that system has two-dimensional image. Then \(S\) and its actual point objects are bounded in the original frame. This allows reducibility, nonnormality, arbitrary multiplicity, and arbitrary residual curves. A regular tangent section on the full \(S\) is not assumed.

The new [passive-discriminant theorem](source-passive-residual.md#the-intrinsic-formal-node-discriminant) bounds all passive coefficients once the nonpassive part is bounded. The moving-curve argument below provides that bound under the two-dimensional-image hypothesis. It extends the earlier componentwise nonpencil theorem across passive attachments.

## The exterior Euler sequence supplies the shift

Use the embedding \(Y\hookrightarrow\mathbf P^N\) defined by \(H\). The exterior Euler, or equivalently Koszul, sequence gives a surjection

\[
\bigwedge^3 H^0(\mathbf P^N,\mathcal O(1))\otimes\mathcal O_{\mathbf P^N}
\longrightarrow\Omega^2_{\mathbf P^N}(3).
\tag{N6}
\]

One may see its generators explicitly as the alternating expressions

\[
x_i\,dx_j\wedge dx_k-x_j\,dx_i\wedge dx_k+x_k\,dx_i\wedge dx_j.
\]

On a coordinate chart where \(x_i\ne0\), these span the second exterior power of the cotangent bundle after trivializing \(\mathcal O(3)\). Thus \(\Omega^2_{\mathbf P^N}(3)\) is globally generated. The conormal quotient to the smooth \(Y\), followed by its second exterior power, gives

\[
\Omega^2_{\mathbf P^N}(3)|_Y\twoheadrightarrow\Omega_Y^2(3H),
\tag{N7}
\]

so the latter is globally generated as well.

For the Cartier surface, the conormal presentation

\[
\mathcal O_S(-S)\longrightarrow\Omega_Y^1|_S
\longrightarrow\Omega_S^1\longrightarrow0
\]

gives the canonical fundamental-class map

\[
\bigwedge^2\Omega_S^1\longrightarrow\omega_S.
\tag{N8}
\]

The construction and its compatibility with adjunction are [Stacks, Lemmas 48.29.1–48.29.2][fundamental]. In the present hypersurface case its image can also be computed directly. If \(S=(f)\) in local coordinates \((u,v,w)\) on \(Y\), and \(\sigma\) is the adjunction generator of \(\omega_S\), then, with consistent signs,

\[
du\wedge dv\longmapsto f_w\sigma,
\qquad dv\wedge dw\longmapsto f_u\sigma,
\qquad dw\wedge du\longmapsto f_v\sigma.
\tag{N9}
\]

Consequently the image is exactly

\[
\operatorname{Jac}(S)\,\omega_S,
\tag{N10}
\]

where \(\operatorname{Jac}(S)=(f_u,f_v,f_w)\) on this chart. Formula (N8) makes (N10) independent of the equation and coordinate choices.

Restrict (N7) to \(S\) and compose with (N8), twisted by \(3H\). It follows that

\[
\operatorname{Jac}(S)\,\omega_S(3H)
\quad\text{is globally generated}.
\tag{N11}
\]

As a subsystem of the line bundle \(\omega_S(3H)\), its base locus is contained in \(\operatorname{Sing}(S)\). A normal surface is regular in codimension one, so this singular locus is finite. Every integral curve in \(S\) meets its complement, where one of the global sections is nonzero. Restricting that section to the normalization of the curve proves that \(\omega_S(3H)\) has nonnegative degree on it. Hence it is nef.

Adjunction identifies \(\omega_S(3H)\) with \(\mathcal O_Y(S+3H)|_S\). On a curve of \(Y\) not contained in \(S\), effectivity gives \(SC\ge0\). This proves (N3).

For a nonnormal integral surface, (N11) remains true, but its base locus can contain a curve. It does not prove nefness on curves lying in that singular locus. For a nonreduced surface, the Jacobian can vanish generically on a component. Neither case is silently included in (N3).

## Conversion to support degree

The [all-genus ordinary-chain theorem](kernel-genus-two-exclusion.md) supplies

\[
H^2N\le18d^2(N\gamma)
\tag{N12}
\]

for every nef real divisor \(N\) on the original \(Y\). Apply this to \(N=S+3H\) to obtain (N4). This use of the shared ordinary curve class is why the shift is useful: an abstract boundedness statement after changing the polarization would not give the same conclusion.

If \(V=0\) on the normal integral full support, the [projective fixed-node lemma](source-singular-tangent.md#a-projective-family-of-fixed-nodes-cannot-sweep-the-source) gives \(S\gamma=0\). Its proof uses the complete flat nodal incidence over the projective surface and the two distinct node-branch directions; no regular section or residual persistence is used. Equation (N4) gives the first concrete extension in the statement.

Suppose now that \(V\ne0\). Since \(S\) is integral, a nonzero tangent section is a nonzerodivisor and cuts a Cartier curve \(A\). Set

\[
b_A=-\chi(\mathcal O_A),\qquad 0\le b_A\le b.
\]

The actual excess-fiber identities give

\[
\gamma=[A]+[C],\quad HA+HC=d,\quad
\lambda A=2b_A,\quad
S\gamma=2b_A-A^2+SC.
\tag{N13}
\]

These remain valid for contained residual components. They do not reduce \(S\gamma\) to \(2b-A^2\) unless \(C=\varnothing\).

In the proper-residual case, write \(\ell=SC\). The [complete Ext/Euler calculation](source-conductor-tangent.md#a-proper-residual-intersection-has-bounded-length) shows that either the complete tangent line bundle has a two-dimensional image, in which case \(H^2S\le K^2\), or

\[
0\le\ell\le K+2.
\tag{N14}
\]

This length bound uses actual simplicity and the extension-family budget \(\dim\operatorname{Ext}^1\le2\) for integral support. It does not depend on smoothness or on \(b_A>0\). If \(A^2\ge0\), equations (N13)–(N14) give \(S\gamma\le2b+K+2\); combining with (N4) proves (N5).

For negative \(A^2\), the same formulas give the precise remaining bound

\[
H^2S\le18d^2(3d+2b+K+2-A^2)
\tag{N15}
\]

outside the already-bounded complete-system case. Thus a lower bound for \(A^2\) would complete this normal proper-residual sector. The smooth residual-free fixed-curve proof cannot simply be transferred across isolated singular points: the fixed Weil components need not be Cartier there, and the normalization or resolution correction has to be retained.

## Moving curves bound the nonpassive surface-image part

Write the full divisor as

\[
S=P_{\mathrm{pass}}+B,
\qquad B=\sum_i m_iB_i,
\tag{N15a}
\]

where \(P_{\mathrm{pass}}\) contains every reduced component on which the whole tangent system is zero, with its full coefficient. Suppose the restricted system on every \(B_i\) has two-dimensional image. Resolve the integral surface \(B_i\) and its tangent base ideal. Let \(M_i\) be the free moving divisor on that resolution, and let \(H_i\) be the pullback of \(H|_{B_i}\). Then

\[
M_i^2\ge1,\qquad
\delta_i:=H_iM_i\ge1,\qquad
H_i^2=H^2B_i.
\tag{N15b}
\]

The critical degree estimate is

\[
\sum_i m_i\delta_i\le d.
\tag{N15c}
\]

To prove it, remove the entire reduced passive union from \(Y\). On this open set, a general source direction restricts to a nonzero section on every remaining divisorial component; it is therefore regular on the full Cartier support there. The [actual Hilbert–Burch flat-limit calculation](source-excess-fiber.md#the-flat-limit-retains-a-colon-term) applies on this open set, including its colon correction if a residual component is contained in the support. Its one-dimensional cycle is the sum of the Cartier tangent cycle and the residual cycle, both effective.

Take a source arc with this general tangent direction and general point in the ordinary locus. Its projective flat closure has a central curve \(\Gamma\) of class \(\gamma\), degree \(d\). The moving members on \(B_i\) have no component in a fixed curve \(B_i\cap P\), for any passive prime \(P\): such a component would be a fixed component of the restricted tangent system and would have been removed before defining \(M_i\). A general member likewise has no component in a fixed intersection \(B_i\cap B_j\) with \(i\ne j\).

At the generic point of each such moving curve, the open-set flat-limit formula consequently puts its cycle into \(\Gamma\), with the full coefficient \(m_i\) of \(B_i\). Locally this is the cycle of \((h,k_v)\), with \(h\) containing the \(m_i\)-th power of the prime equation; its curve multiplicity is \(m_i\) times the multiplicity of the zero divisor on the reduced prime. Closing these curves in \(Y\) preserves their degree. Their generic supports on different \(B_i\)'s are distinct, so their weighted sum is an effective subcycle of \(\Gamma\). This proves (N15c).

Only the moving part is used in this estimate. A fixed curve inside a passive intersection may change in the subsequent saturation of the full flat limit, so no claim that the full restricted tangent divisor has degree at most \(d\) is needed.

Hodge index on the resolved \(B_i\) gives

\[
H^2B_i\le\delta_i^2.
\]

Therefore

\[
\boxed{H^2B\le\sum_i m_i\delta_i^2
\le\left(\sum_i m_i\delta_i\right)^2
\le d^2\le K^2.}
\tag{N15d}
\]

The full nonpassive part \(B\) is bounded, including its coefficients.

## The passive discriminant controls all remaining coefficients

The supporting [passive-residual theorem](source-passive-residual.md#the-intrinsic-formal-node-discriminant) proves a stronger conclusion than the earlier conditional bound on \(HD_P\). For the distinct passive primes \(P_j\), the matrix

\[
Q_{ij}=HP_iP_j
\tag{N15e}
\]

is negative definite. Here is the mechanism and the exact input being used.

The complete proper nodal original family has an intrinsic formal discriminant along the fixed node \(x\) over the entire passive union. If its generic orders are \(r_j\ge1\), put \(R=\sum r_jP_j\). The first nonzero normal coefficient is a nonzero section of

\[
\lambda_j\otimes\mathcal M_j^{-1}\otimes\mathcal O_{P_j}(-R),
\qquad
\mathcal M_j=\mathcal O_{P_j}(S+D_{P_j})\text{ generated}.
\]

Since \(\lambda_j\) is torsion on the reduced node locus, this gives \(Qr\le0\). The off-diagonal entries of \(Q\) are nonnegative. The exact quadratic identity in the companion note proves negative semidefiniteness; a zero block would force \(R\) on that block to restrict numerically trivially to every prime. Its effectivity would then make it nef on \(Y\), while its \(\gamma\)-degree is zero. The nef-functional bound (N12) excludes such a nonzero divisor. Thus \(Q\) is negative definite.

The [bounded null-prime locus](source-singular-tangent.md#a-uniform-locus-containing-every-null-prime-divisor) places all reduced passive unions in finitely many ambient families. Consequently only finitely many integral matrices (N15e) occur, and their negative eigenvalues have a uniform gap from zero. For

\[
S=\sum_j n_jP_j+B,
\]

the Chern-character identity, valid without a tangent section, gives

\[
\gamma=i_*c_1(\lambda)-S^2+[C],
\qquad HS^2\ge-d.
\tag{N15f}
\]

The inequality uses nefness of \(\lambda\) and effectivity of \(C\). If \(B\) is bounded, (N15f) is a negative definite quadratic inequality in the positive integers \(n_j\), plus uniformly bounded linear and constant terms. It bounds every \(n_j\). No prior bound for \(HC\), \(HD_{P_j}\), or the discriminant orders \(r_j\) is used.

Combining this theorem with (N15d) proves the mixed-support theorem. The case with no nonpassive component is included by taking \(B=0\). Every such full passive fiber is bounded, whether or not it is normal, reduced, or irreducible.

## Exterior residual components and contained residual components

The supporting [residual-cycle note](source-residual-cycle.md) treats the full \(S\), allowing reducibility and multiplicity, without assuming a regular tangent section. Let

\[
C_{\mathrm{out}}=\overline{C\setminus S},
\qquad I_{C_{\mathrm{out}}}=I_C:I_S^{\infty}.
\tag{N16}
\]

At the generic point of every component of \(C_{\mathrm{out}}\), the transposed incidence has fiber dimension one. Its total space is lci and Cohen–Macaulay, while \(X\) is smooth. Miracle flatness therefore makes \(p:\mathcal Z\to X\) flat in a neighborhood of that generic point. Along an arc from \(x\) to the ordinary locus, the actual flat closure agrees with the incidence in that neighborhood. The central cycle consequently retains the exact generic multiplicity of every such component. In particular

\[
HC_{\mathrm{out}}\le d\le K.
\tag{N17}
\]

This conclusion applies to the exterior cycle, not to all of \(C\). At a curve component contained in \(S\), the transposed fiber has a divisorial component through its generic point; the dimension hypothesis of this flatness argument fails. The residual-cycle note gives an explicit local nodal normal incidence in which such a contained residual component is absent from a generic-arc flat limit. That local model is not a projective Calabi–Yau kernel equivalence and does not refute a possible derived constraint. It does rule out treating contained residual persistence as a consequence of nodality and lci flatness alone.

For a passive reduced prime \(P\subset S\), the [node-gradient calculation](source-singular-tangent.md#the-residual-intersection-of-a-passive-component) gives

\[
D_P=C\cap P\text{ effective Cartier or empty},
\qquad
\mathcal O_P(S+D_P)\text{ globally generated}.
\tag{N18}
\]

If no residual component lies in \(P\), this intersection is empty, and the earlier nef-shift argument already bounds its coefficient once the remaining divisor is bounded. When a residual component lies in \(P\), (N17) says nothing about \(HD_P\). The passive-discriminant proof above handles this case through (N15e)–(N15f), so a residual-degree bound is obtained only after the support bound. The [passive-residual note](source-passive-residual.md) also proves the independent transfer lemma that effective Cartier divisors of bounded degree on bounded integral surfaces have bounded line bundles, including for nonnormal surfaces.

## A Cartier residual curve inside a normal support

Assume here that the full \(S\) is normal integral, \(V\ne0\), and the whole residual scheme \(C\) is an effective Cartier divisor on \(S\). Multiplicity in \(C\) is allowed. The tangent determinant belongs to \(I_C\), so its zero divisor satisfies \(A\ge C\). Put \(D=A-C\), an effective Cartier divisor on \(S\).

The two actual sections of the incidence agree over \(C\), hence \(\lambda_C=\lambda|_C\). Combining \(\lambda_C=\omega_C(2S)\), \(\lambda=\mathcal O_S(S+A)\), and Cartier adjunction \(\omega_C=\mathcal O_C(S+C)\) gives

\[
\mathcal O_C(A-C-2S)\simeq\mathcal O_C,
\qquad
\boxed{2SC=DC.}
\tag{N19}
\]

The [contained-Cartier note](source-contained-cartier.md) proves a useful degree inequality for effective cycles on a normal embedded surface:

\[
DC\le(HD)(HC).
\tag{N20}
\]

It uses Mumford's numerical pullback on a resolution. Distinct prime curves have nonnegative intersection; an ambient hypersurface of degree at most that of one curve, containing it but not the other, bounds their mutual intersection by the product of their degrees. Hodge index bounds each prime self-intersection by its squared degree divided by \(H^2S\). Summing these bounds proves (N20), including common components and multiplicities. No smoothness or local factoriality of \(S\) is inserted.

With \(c=HC\), the actual budget \(HA+HC=d\) gives \(HD=d-2c\). Equations (N19)–(N20) therefore yield

\[
\boxed{SC\le\tfrac12(d-2c)c\le d^2/16.}
\tag{N21}
\]

This is an upper bound; \(SC\) is not asserted to be nonnegative. Define \(b_C=SC-\chi(\mathcal O_C)\). The actual residual nef line gives \(\lambda C=2b_C\ge0\), while \(\lambda D\ge0\) gives \(b_C\le b_A\). Since \(b=b_A+b_C\), one also has

\[
b_A\ge\lceil b/2\rceil>0.
\tag{N22}
\]

If \(A^2\ge0\), (N13), (N21), and the normal shift give

\[
\boxed{H^2S\le18d^2(3d+2b+d^2/16).}
\tag{N23}
\]

If \(A^2\) is negative, the remaining degree term is again \(-A^2\), since (N21) already bounds \(SC\) above. Moreover \(A^2=D^2+C^2+4SC\), and Hodge gives

\[
SC\ge(A^2-d^2)/4.
\tag{N24}
\]

Thus a uniform lower bound on \(A^2\) also bounds the residual Euler correction on both sides. These deductions do not cover a mixed residual curve with components outside \(S\), or a contained residual scheme that is not Cartier on \(S\).

## Boundary of this continuation

The proved normal-support bridge is (N3), with its consequences (N4)–(N5). It removes normal singularities as an obstruction to converting \(S\gamma\) into embedded support degree. The mixed-support theorem additionally bounds arbitrary passive attachments whenever the nonpassive components have two-dimensional tangent image, with no regular-section or residual-intersection hypothesis.

The remaining normal proper-residual issue is a lower bound for negative \(A^2\); (N21) makes the same reduction when the entire residual curve is Cartier inside \(S\). For general contained or mixed residual curves, the full quantity requiring control is \(2b_A-A^2+SC\), with the excess term in (N13) retained. More generally, the remaining support-degree question concerns nonpassive components whose tangent image has dimension at most one. Once that entire nonpassive part is bounded, the passive-discriminant theorem bounds all passive coefficients, including those with contained residual curves.

No source fibration, deformation-persistence statement, unrestricted kernel existence theorem, or unrestricted Calabi–Yau deformation-finiteness conclusion is asserted.

[fundamental]: https://stacks.math.columbia.edu/tag/0E9X
