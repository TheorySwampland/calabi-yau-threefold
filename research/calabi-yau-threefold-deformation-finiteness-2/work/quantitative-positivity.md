# Primitive volume and the jet normalization

## Status

This note isolates a precise obstruction to reusing the supplied numerical-semiampleness proof as a bound on the minimum integral nef-big cube. It does not question that paper or prove deformation finiteness. The new deductions below have complete arguments but have not received an independent review.

Let \(X\) be a smooth strict projective Calabi–Yau threefold of Picard number one. Choose a line bundle \(H\) whose numerical class is the positive generator of the numerical divisor lattice, and put \(d=H^3\in\mathbf Z_{>0}\). The line bundle \(H\) is ample. Every integral nef-big numerical class is a positive integral multiple of \(H\), so

\[
\eta(X)=d.
\]

The main finding is that the normalized small-volume projective-bundle construction has an integral exponent obstruction on this sector. Making \(d\) large makes that obstruction stronger. Replacing the slot divisor by a fractional class merely changes its Cartier index, and purely exceptional Cartier divisors do not remove the obstruction when the testing class remains a pullback.

## Source

The source is *Numerical Semiampleness of Nef Adjoint Divisors*, 2026-10-03, supplied at commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a` and adopted under the authority stated in [the input record](../input/README.md).

The relevant locations are:

* [The bounded-degree lemma](../input/openai/numerical-semiampleness/sections/jet-tools.tex), label `lemma:bounded-curves`.
* [The geometric construction](../input/openai/numerical-semiampleness/sections/geometry.tex), labels `eq:scaling`, `j:volume-window`, `j:bundle-volumes`, and `prop:large-seshadri`.
* [The finite-data comparison](../input/openai/numerical-semiampleness/sections/frobenius.tex), labels `thm:finite-data`, `fr:intersection-bounds`, and `fr:application`.

The original argument assumes a nef integral Cartier divisor \(L\) of full nef dimension with \(L^n=0\). It sets

\[
P=r(L+tA),\qquad r\longrightarrow\infty,
\qquad P^n\longrightarrow\epsilon^n,
\]

where \(A\) is fixed ample and

\[
(14\epsilon)^n<\tfrac14,
\qquad 80\epsilon<\tfrac34.
\]

It then constructs a finite jet system of order \((2n+2)k_0\), while arranging a testing ample class \(T\) satisfying

\[
T^n\le(2\epsilon)^n,
\qquad (2D+qS)T^{n-1}\le4T^n.
\tag{1}
\]

Here \(S\) is integral Cartier and the projective-bundle divisor is \(M=D_1+D_2+q\xi\), with \(q\in\mathbf Z_{>0}\). In the application, \(S=w^*L\), \(D=w^*P\), and \(T\) is a small ample perturbation of \(w^*P\). The step \(r>q+1\) establishes the second inequality in (1).

## Scaling obstruction

On the Picard-number-one threefold, write \(L=\ell H\) numerically, with \(\ell\ge1\), and normalize \(P=pH\) by \(P^3=\epsilon^3\). Then

\[
p=\epsilon d^{-1/3},\qquad
P-rL\text{ nef}\Longrightarrow
r\le\frac{\epsilon}{\ell d^{1/3}}<1.
\tag{2}
\]

Thus the diverging \(r\) used by the proof cannot arise from the large-volume limit \(d\to\infty\). In the original proof it arises from \(L^n=0\), which is exactly the hypothesis absent here.

Replacing \(H\) by \(H/m\) allows the formal coefficient \(r\) to grow, but this divisor has numerical Cartier index \(m\). After clearing the index, the coefficient of the integral divisor \(H\) is \(r/m\le p\). The dimension-only effective-birationality input in `lemma:bounded-curves` applies to a nef polarizing divisor of Cartier index one; changing the index is not a harmless reparametrization of that input.

The bounded-degree inequality itself also has the wrong homogeneity for an upper cube bound. On \(X\), take \(P=\lambda H\), \(L=H\), \(C_0=\lambda^3d\), \(C_1=1/\lambda\), and \(r=\lambda\). The lemma gives only

\[
\lambda\le(m_3/\lambda)^2\lambda^3d,
\qquad\text{equivalently}\qquad 1\le m_3^2d.
\tag{3}
\]

This is a lower-volume inequality, consistent with every positive integer \(d\).

There is a second explicit manifestation. For \(Z=\mathbf P(\mathcal O_X(H)_1\oplus\mathcal O_X(H)_2)\) and \(R=p(H_1+H_2)+q\xi\), projective-bundle intersection gives

\[
\begin{aligned}
R^7=d^2(&140qp^6+420q^2p^5+490q^3p^4
\\&+280q^4p^3+84q^5p^2+14q^6p+q^7).
\end{aligned}
\tag{4}
\]

At \(p=\epsilon d^{-1/3}\), the first term is \(140q\epsilon^6\), while the last term is \(q^7d^2\). The estimate \(R^7\le C_3q\epsilon^6\) used in the original construction is therefore unavailable for fixed \(q,\epsilon\) as \(d\to\infty\). The original proof controls the additional terms using \(r\ge q\). Formula (4) follows from the stated Segre formula; its seven integer coefficients were also checked by exact arithmetic.

## Exponent obstruction

The failure is not repaired by allowing a negative \(D\) so that its intersection compensates for \(qS\).

**Lemma.** Let \(X\) be a smooth projective variety of numerical Picard rank one, with positive integral generator \(H\). Suppose \(D\equiv aH\) is rational Cartier and \(S\equiv sH\) is integral Cartier, where \(s\ne0\). On

\[
Z=\mathbf P(\mathcal O_X(S)_1\oplus\mathcal O_X(S)_2),
\qquad M=D_1+D_2+q\xi,
\]

suppose sections of \(kM\) generate jets through order \(Ak\in\mathbf Z_{\ge0}\) at a torus point, where \(kD\) is Cartier. Then

\[
2a+qs\ge A|s|.
\tag{5}
\]

**Proof.** The summands of the section space have the form

\[
H^0(X,kD+iS)\otimes
H^0(X,kD+(kq-i)S),
\qquad 0\le i\le kq.
\]

A nonzero summand requires

\[
ka+is\ge0,
\qquad ka+(kq-i)s\ge0,
\]

because an effective divisor has nonnegative degree against \(H^{n-1}\). These two inequalities confine the possible exponents \(i\) to an interval of length at most \(k(2a+qs)/|s|\). This argument is unchanged by torsion in the line bundles.

Restrict the jet surjection to the projective-line fiber through the torus point. Its image is contained in the span of monomials with the permitted exponents. Generating jets through order \(Ak\) requires at least \(Ak+1\) independent monomials. An interval containing that many distinct integral exponents has length at least \(Ak\), proving (5). No assumption that \(D\) is nef or effective was used. ∎

Apply the lemma with the finite-data value \(A=2n+2\) and write the testing class in (1) as \(T=hH\). The second inequality in (1) gives \(2a+qs\le4h\), and therefore

\[
h\ge\frac{(n+1)|s|}{2}.
\]

Combining this with \(h^nH^n\le(2\epsilon)^n\) yields

\[
H^n\le
\left(\frac{4\epsilon}{(n+1)|s|}\right)^n<1,
\tag{6}
\]

contradicting the positive integral value of \(H^n\). In dimension three, the required order is \(A=8\), and \(h\ge2|s|\ge2\).

This proves an elementary incompatibility for a direct Picard-number-one transplantation of the normalized construction. It does not contradict the accepted argument: that argument starts with a nonbig integral \(L\), and such an \(L\) cannot have full nef dimension on a Picard-number-one variety in the first place. Nor does (6) prove a new upper bound on \(d\); it says that the attempted finite-data package cannot be produced in this setting.

## Birational variation

Let \(f:W\to X\) be a smooth projective birational model of the same Picard-number-one variety. Suppose the testing class is \(T=f^*(hH)\), and \(f_*D\equiv aH\), \(f_*S\equiv sH\). Take the jet point over the isomorphism locus in both slots, as in the supplied application. A section of a divisor on \(W\) gives a section of its pushforward on \(X\). Consequently, when \(s\ne0\), exactly the same exponent argument applies. Projection formula gives the same intersection inequality as in (1). Thus a Cartier divisor on a higher model with nonzero numerical pushforward does not evade (6) within this normalization.

If \(S\) is genuinely exceptional, so \(f_*S=0\) as a divisor, there is a different elementary obstruction. Away from the exceptional locus, all coefficient spaces in either slot inject into the single space \(H^0(X,kf_*D)\). Restricting a full jet surjection to the first base factor therefore generates order \(Ak\) point jets from that space. Taking products of the generating sections gives order \(AkN\) jets for every positive \(N\). Asymptotic section counting yields

\[
\operatorname{vol}(f_*D)=a^nH^n\ge A^n.
\]

But (1) gives \(a\le2h\), so the same volume is at most \((4\epsilon)^n<A^n\), a contradiction. This also covers linearly trivial pushforward. A merely numerically trivial torsion pushforward can involve several torsion twists and requires retaining their order; it is not silently identified with the exceptional case.

The pullback testing class here is nef rather than ample. The argument concerns its exact numerical inequalities, and the strict gaps persist under sufficiently small ample perturbations for fixed data. A testing class with substantial exceptional contribution is outside this result. Exploiting such a class would require new control of its volume, pushforward, and section conditions; it is not supplied by introducing a higher model alone.

## Remaining possibility

The obstruction is earlier than the choice of a large reduction prime. The paper's integers defining the flag, its curve genus, the finite jet multiple, filler sections, and eventual characteristic bound may depend on the fixed variety and divisors. That dependence would not itself invalidate a contradiction argument applied separately to each hypothetical large-volume threefold. The failed step is constructing the normalized geometry with its integral slot divisor and full jet system.

Replacing point jets by codimension-two transverse jets does not directly supply the original finite-data theorem: on a threefold those jets control a local Frobenius algebra of rank \(p^2\), while the full three-dimensional Frobenius direction has rank \(p^3\). Additional longitudinal control would be necessary to recover the stated full-rank evaluation. Fractional slot divisors likewise require an index-sensitive replacement for both the honest projective bundle and the effective-birationality input.

A useful new route must therefore introduce genuinely new geometric information about primitive large-volume polarizations, or a different finite-data comparison that retains and controls these missing directions or indices. The supplied semiampleness proof provides no upper bound for \(\eta(X)\) through the direct rescaling, negative-slot, or pullback b-divisor modifications analyzed here.
