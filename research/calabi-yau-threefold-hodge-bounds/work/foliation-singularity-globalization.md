# Foliation singularity globalization

## Status

This note gives two complete global deductions and precise limits on possible local-to-global arguments. A positive current in a nonzero nef class of numerical dimension one cannot have purely exceptional resolved analytic singularities. An invariant prime divisor that meets the singular locus only in finitely many points forces semiampleness in the residual numerical-dimension-one case. In contrast, a non-Kupka point need not admit a local first integral; an isolated first integral does not by itself produce a global positive current in the normal class; and the quotient metric induced by a Ricci-flat metric cannot be semipositive when its zero scheme is nonempty and has codimension at least two.

These deductions and examples are recorded with proofs and remain pending independent review. No implication from an arbitrary isolated singularity to global semiampleness is claimed. The previous results in [Foliation pullback exclusion](foliation-pullback-exclusion.md) are not reproved here.

## Setting

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\) and \(h^1(X,\mathcal O_X)=0\). Let \(D\) be a nonzero nef Cartier divisor with

\[
\nu(D)=1,
\qquad
c_2(X)D=0,
\qquad
\kappa(D)=-\infty.
\]

The hypothetical codimension-one foliation \(\mathcal F\) under consideration has canonical, nondicritical singularities and

\[
N_{\mathcal F}\simeq K_{\mathcal F}\simeq\mathcal O_X(kD)
\]

for a positive integer \(k\). It is defined by a section of \(\Omega_X^1(kD)\) with no divisorial zero. These reductions are in [Tensor section trigger](tensor-section-trigger.md).

## An invariant divisor forces nonvanishing

**Proposition.** In the setting above, suppose there is a \(\mathcal F\)-invariant prime divisor \(S\subset X\) such that \(S\cap\operatorname{Sing}(\mathcal F)\) is finite. Then \(D\) is semiample, contradicting the residual assumption.

The proof only needs \(N_{\mathcal F}=kD\), nefness and numerical dimension one of \(D\), the vanishing of \(h^1(\mathcal O_X)\), and \(K_X\simeq\mathcal O_X\). Canonical singularities and \(c_2(X)D=0\) are not additional requirements for this proposition.

Where \(\mathcal F\) is regular, an invariant prime hypersurface is locally a plaque of the foliation and is smooth. Choose a sufficiently general very ample divisor \(H\). Then

\[
C=S\cap H
\]

is a smooth complete curve contained in the regular loci of both \(S\) and \(\mathcal F\).

The normal line bundle \(N_{\mathcal F}\) has its flat Bott partial connection along \(\mathcal F\). Explicitly, for a tangent vector field \(v\) and a local section of the normal quotient represented by \(w\),

\[
\nabla_v\overline w=\overline{[v,w]}.
\]

Well-definedness follows from integrability, and flatness follows from the Jacobi identity. On \(S\setminus\operatorname{Sing}(\mathcal F)\), the foliation tangent bundle equals \(T_S\), so this is a full holomorphic connection. Restricting it to \(C\) gives

\[
\deg N_{\mathcal F}|_C=0,
\qquad
D S H=0.
\]

The quotient descriptions of the normal bundles agree near \(C\):

\[
N_{S/X}|_C\simeq N_{\mathcal F}|_C.
\]

Consequently \(S^2H=0\). Since \(\nu(D)=1\), also \(D^2H=0\).

The Hodge-index form

\[
q_H(A,B)=ABH
\]

on \(N^1(X)_{\mathbf R}\) has signature \((1,\rho(X)-1)\). Two nonzero isotropic vectors that are orthogonal for this form are proportional. Hence

\[
S\equiv aD,
\qquad
 a=\frac{SH^2}{DH^2}\in\mathbf Q_{>0}.
\]

The line bundle arising from a cleared-denominator difference is numerically trivial. Since \(\operatorname{Pic}^0(X)=0\), it is torsion. A further multiple of \(D\) is therefore linearly equivalent to a nonzero effective divisor supported on \(S\). Finally, threefold log abundance applied to \((X,\varepsilon S)\), for sufficiently small positive rational \(\varepsilon\), gives semiampleness of \(D\).

There are two useful consequences.

* Every invariant prime divisor in the hypothetical residual case must contain a curve in \(\operatorname{Sing}(\mathcal F)\).
* If the entire singular locus of \(\mathcal F\) is finite, then \(\mathcal F\) has no invariant algebraic hypersurface. In particular, any local analytic separatrix germ at an isolated point is Zariski dense in \(X\): a proper algebraic closure would be an invariant prime divisor, and the proposition would apply.

Under the stated zero-irregularity hypothesis alone, the second statement is a restriction rather than a contradiction: a local analytic hypersurface germ need not lie in a proper algebraic hypersurface. If \(X\) is additionally simply connected, [Negative twist and Bott obstruction](nef-extension-bott.md) excludes a finite singular locus altogether. Its line-bundle vanishing and Bott-class argument force a nonempty singular curve with at least one connected component that cannot be analytically contracted as a whole exceptional set. They do not exclude isolated point defects in the presence of a singular curve.

[Smooth invariant surface](smooth-invariant-surface.md) also strengthens the divisor restriction: every smooth invariant prime divisor in the residual case must be uniruled, even when it contains singular curves. A smooth non-uniruled invariant surface would force \(n(D)\le2\), contradicting the full nef dimension of the nonsemiample divisor. Singular invariant surfaces remain outside that argument.

## What an isolated point supplies

Malgrange's singular Frobenius theorem states that an integrable holomorphic one-form whose zero locus has codimension at least three can be written locally as

\[
\omega=u\,df,
\qquad
u(0)\ne0.
\]

See *Frobenius avec singularités. I. Codimension un*, [Theorem 0.1, p. 163](https://www.numdam.org/item/10.1007/BF02684321.pdf). On a smooth threefold, a genuinely isolated zero satisfies this hypothesis. It supplies a holomorphic first integral and analytic separatrices in a neighbourhood of that point.

It does not assert compactness of a nearby leaf, finite global holonomy, algebraicity of a separatrix, or extension of the first integral over \(X\). The invariant-divisor proposition identifies a sufficient extension statement: an algebraic extension whose intersection with the singular locus remains finite would finish the semiampleness argument.

A non-Kupka point only means \(\omega=0\) and \(d\omega=0\) at that point. It need not satisfy Malgrange's codimension hypothesis.

### A canonical non-Kupka germ without a first integral

Consider on \(\mathbf C^3\)

\[
\omega=yz\,dx+\sqrt2\,xz\,dy+\sqrt3\,xy\,dz.
\]

It is the simple logarithmic foliation represented away from the coordinate hyperplanes by

\[
\frac{dx}{x}+\sqrt2\frac{dy}{y}+\sqrt3\frac{dz}{z}.
\]

The positive coefficients satisfy the nonresonance condition in the definition of a simple singularity. Simple singularities are canonical and nondicritical; see Spicer–Svaldi, *Local and global applications of the Minimal Model Program for co-rank one foliations on threefolds*, [Definition 1.8 and Section 1.9](https://ems.press/content/serial-article-files/32763).

The singular locus is the union of the three coordinate axes, and \(d\omega(0)=0\). Nevertheless there is no nonconstant holomorphic first integral. If a monomial \(x^a y^b z^c\) occurs in such an integral, the equation \(dF\wedge\omega=0\) forces

\[
(a,b,c)=t(1,\sqrt2,\sqrt3)
\]

for some scalar \(t\). With nonnegative integral exponents, this is possible only for \(a=b=c=0\). Applying the same coefficient argument to a convergent power series proves the assertion.

Thus canonical singularities and the non-Kupka condition do not supply a local first integral. This example is local and is not a counterexample to the global Calabi–Yau hypothesis.

## The quotient metric does not supply positivity

Write \(L=N_{\mathcal F}\), and locally write the defining section as

\[
\omega=\alpha_i\otimes e_i,
\]

where \(e_i\) is a local holomorphic frame of \(L\). A Ricci-flat Kähler metric \(g\) on \(X\) induces the singular quotient metric

\[
|e_i|_{h_L}^2=|\alpha_i|_g^{-2}.
\]

Its curvature current, with \(dd^c\) normalized to represent the first Chern class, is

\[
T_g=dd^c\log|\alpha_i|_g^2\in c_1(L).
\]

At a zero of the one-form, its local potential has a logarithmic singularity, with positive Lelong number equal, up to the fixed normalization, to the minimum vanishing order of the coefficients. The issue is positivity of the current.

On the regular locus, the curvature formula for a quotient Hermitian bundle expresses the curvature of \(L\) as the projected curvature of \(T_X\) plus the nonnegative square of the second fundamental form. Ricci-flatness makes the Hermitian–Einstein contraction of the first term zero. It therefore gives nonnegative trace of \(T_g\) with respect to \(g\), but does not give a semipositive \((1,1)\)-form.

There is a direct local test. At a nonflat Ricci-flat Kähler point, some holomorphic bisectional curvature is negative; otherwise nonnegative bisectional curvature and zero Ricci curvature would force all the curvature to vanish. Take Kähler normal coordinates, choose the normal direction to realize such a negative value, and use the regular coordinate foliation \(\ker(dz_1)\). Its second fundamental form vanishes at the point. The quotient line curvature in the selected direction is then precisely the negative tangent-bundle curvature component.

This shows that Ricci-flatness alone cannot make the quotient metric semipositive, even locally. Smooth curvature bounds do give a lower bound

\[
T_g\ge -C A
\]

for a fixed Kähler form \(A\), but adding \(CA\) changes the cohomology class.

Nor does an immediate convex combination with nef approximations retain the desired singularity. If \(T_\varepsilon\in c_1(L)\) is smooth with \(T_\varepsilon\ge-\varepsilon A\), then

\[
(1-\delta)T_\varepsilon+\delta T_g
\ge-((1-\delta)\varepsilon+\delta C)A.
\]

Sending this guaranteed negative error to zero forces \(\delta\to0\), and the inherited Lelong number \(\delta\nu(T_g,p)\) then tends to zero. A separate positivity or extension mechanism would be needed.

## An isolated singularity does not create a global normal-class current

There is a global projective example showing why the Calabi–Yau and numerical hypotheses cannot be omitted from a proposed local-to-global theorem.

Take

\[
Y=C_1\times C_2\times C_3,
\]

where each \(C_i\) is a smooth curve of genus at least two, and choose holomorphic one-forms \(\eta_i\) with simple zeros. The closed holomorphic one-form

\[
\alpha=\sum_i\operatorname{pr}_i^*\eta_i
\]

defines a codimension-one foliation with trivial normal bundle. Its singular points are exactly the finite set consisting of triples of zeros. At each such point, holomorphic coordinates put it in the form

\[
\alpha=d(z_1^2+z_2^2+z_3^2).
\]

Thus it has isolated holomorphic first integrals of Morse type. But every closed positive \((1,1)\)-current in \(c_1(N_{\mathcal F})=0\) is zero: its mass against the square of a Kähler form is zero. In particular no such current can have a positive Lelong number at these singular points.

This example has \(K_Y\ne0\) and numerical dimension zero for its normal bundle. It does not contradict the target statement. It disproves the implication that an isolated holomorphic first integral on a projective manifold, by itself, creates a global positive current with a positive Lelong number in the normal class.

## A stronger obstruction to an isolated analytic pole

**Proposition.** Let \(M\) be a smooth projective threefold and \(N\) a nonzero nef divisor with \(\nu(N)=1\). Suppose \(T\) is a closed positive current in \(c_1(N)\) admitting a modification \(\pi:\widetilde M\to M\) with

\[
\pi^*T=\beta+[E],
\]

where \(\beta\) is a smooth semipositive form and \(E\) is an effective exceptional real divisor. Then \(E=0\).

This applies to analytic singularities with a smooth resolved remainder whose singular support has codimension at least two. It does not assert the same conclusion for arbitrary positive currents.

Put \(L=\pi^*N\), \(P=[\beta]\), and choose an ample class \(A\) on \(\widetilde M\). Both \(L\) and \(P\) are nef, and

\[
0=L^2A=LPA+LEA.
\]

Each summand is nonnegative, so \(LPA=0\). The Hodge-index form associated with \(A\) is negative semidefinite on the orthogonal complement of the nonzero isotropic class \(L\), with radical spanned by \(L\). Since \(P\) is nef, \(P^2A\ge0\); therefore \(P=aL\) for some \(a\ge0\). It follows that

\[
E\equiv(1-a)L.
\]

Pushforward gives \(0=(1-a)N\), because \(E\) is exceptional. Since \(N\ne0\) numerically, \(a=1\), and hence \(E\equiv0\). A nonzero effective divisor has positive intersection with \(A^2\), a contradiction. Thus \(E=0\).

For the quotient metric constructed above, principalize the coefficient ideal of \(\alpha_i\). After extracting its exceptional common factor, the remaining vector of coefficients is nowhere zero; its squared norm in the pulled-back smooth Hermitian metric is smooth and strictly positive. The remaining curvature is consequently smooth. If the quotient current were positive, this remaining curvature would be semipositive, so the proposition would apply. Since the defining one-form has no divisorial zero, every extracted divisor is exceptional. A nonempty zero scheme would give \(E\ne0\), which is impossible.

Thus **the quotient metric cannot be semipositive in the residual setting when the foliation has any singular point**. This uses numerical dimension one and no Calabi–Yau, canonical-singularity, or zero-irregularity assumption. A positive current with resolved analytic singularities and a positive Lelong number must also have a divisorial contribution downstairs. A proposed construction confined to an isolated analytic pole cannot work in this nef class.

## Remaining analytic requirement

Lazić–Oguiso–Peternell, [Theorem 3.8](https://arxiv.org/pdf/1601.01273), gives the desired endpoint: in the numerical-dimension-one Calabi–Yau setting, a semipositive singular metric on a positive multiple of \(D\) with a nontrivial multiplier ideal forces semiampleness. A closed positive current in \(c_1(D)\) with positive Lelong number would satisfy this criterion after taking a sufficiently large tensor power.

The missing step is consequently precise. Sufficient geometric targets are an invariant divisor without a curve of foliation singularities, or a smooth non-uniruled invariant divisor. A globally semipositive metric in the prescribed normal class with a positive Lelong number would also suffice. A local first integral, nefness of the class, and the Ricci-flat quotient metric do not individually provide any of these targets. No transverse affine or projective structure, compact leaf, or global first integral has been deduced from an arbitrary isolated singularity here.
