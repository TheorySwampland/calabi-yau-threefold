# Foliation Chern defect

## Result

Let \(X\) be a smooth projective Calabi–Yau threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\subset T_X\) be a saturated rank-two subsheaf. Put

\[
N=\det(\mathcal F)^*,\qquad n=c_1(N).
\]

Assume that \(N\) is nef, \(\nu(N)=1\), and \(c_2(X)n=0\). This includes the residual situation \(K_{\mathcal F}=kD\), with \(k>0\), \(D\) rational nef of numerical dimension one, and \(c_2(X)D=0\). Nonabundance, simple connectedness, integrability, and canonical nondicritical singularities are not needed for the first three conclusions below.

Write the quotient and its singular scheme as

\[
0\longrightarrow\mathcal F\longrightarrow T_X
\longrightarrow I_Z\otimes N\longrightarrow0,
\qquad
0\longrightarrow U\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_C\longrightarrow0,
\]

where \(U\) is the maximal zero-dimensional subsheaf and \(C\) is the pure one-dimensional part, possibly empty. Set \(\lambda=\operatorname{length}U\). Then

\[
\boxed{
n[C]=0,\qquad
c_3(\mathcal F)=\lambda,\qquad
e(X)=-2\chi(\mathcal O_C)-\lambda.
}
\tag{1}
\]

For every integral ample divisor \(H\), writing \(c=c_2(X)H\), one also has

\[
0\le H[C]\le c.
\tag{2}
\]

If equality \(H[C]=c\) holds for one ample \(H\), then \(\mathcal F\) is locally free and \(\lambda=0\).

If \(C\) is reduced, these formulas imply

\[
h^{2,1}(X)-h^{1,1}(X)
\le c+\frac{\lambda}{2}.
\tag{3}
\]

In particular, reduced \(C\) and locally free \(\mathcal F\) give \(h^{2,1}(X)\le h^{1,1}(X)+c\). For an integrable \(\mathcal F\), the additional hypothesis that every singularity is simple gives \(\lambda=0\) and \(\chi(\mathcal O_C)\le c\), even when \(C\) is nonreduced; see [Simple foliation multiple curve](simple-foliation-multiple-curve.md). Under the full simply connected nonabundant residual assumptions, [Persistent curve decomposition](persistent-curve-decomposition.md) strengthens this to \(\chi(\mathcal O_C)\le c-1\) for every canonical pure singular curve, including nonsimple and nonreduced curves. It gives \(h^{2,1}(X)\le h^{1,1}(X)+c-1+\lambda/2\), leaving only the point defect uncontrolled in this quantitative reduction.

## Positivity and the singular curve

The sheaf \(\mathcal F\) is reflexive. The dual map

\[
\Omega_X^1\longrightarrow E:=\mathcal F^*
\]

is surjective away from the codimension-two singular set. Consequently its restriction to a general complete-intersection curve is surjective. Generic semipositivity of \(\Omega_X^1\) therefore makes \(E\) generically nef for every ample multipolarization.

The precise applicable positivity theorem is [Iwai–Matsumura–Müller, Theorem 3.7, pp. 18–20](https://arxiv.org/pdf/2404.07568v4). It applies to reflexive generically nef sheaves on projective klt varieties whose determinant is nef with numerical dimension at most one. It gives \(c_2(E)H\ge0\) for every ample \(H\). Their definition of generic nefness, on p. 16, quantifies over every ample tuple; the cotangent input is recalled in §4.1.

Since a rank-two reflexive sheaf satisfies

\[
\mathcal F^*\simeq \mathcal F\otimes N,
\]

one has \(c_2(E)=c_2(\mathcal F)\). Chern classes of the quotient sequence give

\[
c_2(X)=c_2(\mathcal F)-n^2+[C].
\]

Here \(n^2\equiv0\), so this becomes

\[
c_2(X)=c_2(\mathcal F)+[C]
\quad\text{in }N_1(X).
\tag{4}
\]

The positivity theorem gives (2). Taking a limit of ample classes to the nef class \(n\) gives \(c_2(\mathcal F)n\ge0\). Since \(n[C]\ge0\), equation (4) and \(c_2(X)n=0\) force

\[
c_2(\mathcal F)n=n[C]=0.
\tag{5}
\]

This argument avoids treating a degenerate mixed polarization as an ample polarization.

At equality \(c_2(E)H=0\), the cited theorem gives a locally analytically split filtration with reflexive numerically projectively flat graded pieces. Its Lemma 2.12 makes those pieces locally free after finite quasi-étale local covers. Since \(X\) is smooth, purity makes the covers étale, so local freeness descends. Thus \(E\) and \(\mathcal F\) are locally free. This proves the equality statement following (2).

Local freeness of the tangent sheaf does not mean that the foliation is regular: the quotient \(I_Z\otimes N\) can still fail to be a line bundle along \(C\).

## Euler identity

The decomposition into \(U\) and \(C\), and the relevant Ext computation, are recorded in [Calvo-Andrade–Corrêa–Jardim, §6, proof of Proposition 14](https://www.scielo.br/j/aabc/a/g9ZNjMFqKBkYCVQbDjzJH5x/?lang=en). No Picard-rank-one hypothesis is imposed in that section.

Since \(C\) is a pure curve on a smooth threefold, it is Cohen–Macaulay. Dualizing the quotient sequence and then the decomposition of \(\mathcal O_Z\) yields

\[
\mathcal E xt^1(\mathcal F,\mathcal O_X)
\simeq
\mathcal E xt^2(I_Z\otimes N,\mathcal O_X)
\simeq
\mathcal E xt^3(U\otimes N,\mathcal O_X).
\]

Thus its length is \(\lambda\). For a rank-two reflexive sheaf on a smooth threefold, the length of this Ext sheaf equals \(c_3(\mathcal F)\). One can see the equality directly: the derived dual has class

\[
[\mathcal F^*]-[\mathcal E xt^1(\mathcal F,\mathcal O_X)],
\]

while \(\mathcal F^*\simeq\mathcal F\otimes N\). Comparing the degree-three Chern characters gives

\[
c_3(\mathcal F)=\lambda.
\tag{6}
\]

The remaining calculation keeps track of the scheme structure, including embedded and isolated points. Since \(K_X=0\), Riemann–Roch gives

\[
\int_X\operatorname{ch}_3(\mathcal O_Z)
=\chi(\mathcal O_Z)
=\chi(\mathcal O_C)+\lambda.
\]

Using \(n^3=0\), the quotient sequence gives

\[
\frac{e(X)}2
=
\frac{n\,c_2(\mathcal F)+c_3(\mathcal F)}2
-n[C]-\chi(\mathcal O_Z).
\]

Before using (5), equation (4) rewrites this as

\[
e(X)
=-3n[C]-2\chi(\mathcal O_C)-\lambda.
\tag{7}
\]

Now (5) proves (1). Equivalently,

\[
e(X)=2p_a(C)-2-\lambda,
\]

with \(p_a(C)=1-\chi(\mathcal O_C)\), a convention that also handles disconnected and nonreduced curves. Formula (1), rather than an interpretation as geometric genus, is preferable when \(C=\varnothing\).

Riemann–Roch and (5) also give

\[
\chi(\mathcal F)=\lambda/2,
\]

so the defect \(\lambda\) is even. If \(\lambda>0\), the ample equality case is impossible. Integrality then gives

\[
c_2(\mathcal F)H\ge1,\qquad H[C]\le c-1.
\]

This is an integral cost for a nonzero point defect, not a bound on its length.

When \(C\) is reduced and projective,

\[
\chi(\mathcal O_C)
\le h^0(\mathcal O_C)
=b_0(C)
\le H[C]
\le c.
\]

Substitution in (1) proves (3). Reducedness matters: the equality \(h^0(\mathcal O_C)=b_0(C)\) does not extend to arbitrary nonreduced curves.

## Global Kupka diagnostic

Assume additionally that \(\mathcal F\) is integrable, that \(C\) is smooth, and that the foliation is Kupka at the general point of every component of \(C\). A defining form is a section

\[
\omega\in H^0(X,\Omega_X^1\otimes N).
\]

Although \(d\omega\) is not globally defined on \(X\) without a choice of connection, its restriction to \(Z\) transforms tensorially: differentiating a transition function produces a term divisible by \(\omega\), which vanishes on \(Z\).

Along the Kupka locus, \(d\omega\) lies in \(\det(N_{C/X}^*)\otimes N|_C\). Since \(C\) is smooth, this is a line subbundle of \(\Omega_X^2|_C\otimes N|_C\); the factorization therefore extends across the finitely many remaining points. Adjunction gives a nonzero section on each component,

\[
s=d\omega|_C\in
H^0(C,\omega_C^{-1}\otimes N|_C).
\]

This is the global mechanism in [Calvo-Andrade–Corrêa–Fernández-Pérez, Theorem 2 and §2.2](https://www.scielo.br/j/aabc/a/vK7SxzPZkdSSKbpHrKCGBKR/?format=html&lang=en&ilang=en). Their theorem is stated for projective three-space; the preceding argument supplies the needed smooth-curve version on \(X\).

Let \(R\) be the effective zero divisor of \(s\). By \(n[C]=0\),

\[
\deg R=-\deg\omega_C=2\chi(\mathcal O_C).
\]

Consequently

\[
\boxed{e(X)=-\deg R-\lambda\le0.}
\tag{8}
\]

Each component has genus at most one. A compact component consisting entirely of Kupka points is elliptic. If all components are compact Kupka components and \(\lambda=0\), then \(e(X)=0\). Thus, in this restricted setting, non-Kupka zeros and point defects account exactly for negative Euler characteristic.

The full singular scheme of a compact union consisting entirely of Kupka points need not be reduced. [Kupka scheme adjunction](kupka-scheme-adjunction.md) proves \(\omega_Z\simeq(K_X\otimes N)|_Z\) on that scheme itself, hence \(\chi(\mathcal O_Z)=0\) under the present degree-zero condition. Thus nilpotent thickness on an everywhere-Kupka component contributes no arithmetic Euler defect; extending this conclusion across non-Kupka points requires additional control.

This is an adjunction and global-section calculation, not an assertion of positivity for Baum–Bott residues. Smoothness and generic Kupka behavior are extra hypotheses; they have not been deduced from canonical nondicritical singularities.

## Limit of a boundary equality argument

Equality \(c_2(\mathcal F)n=0\) is much weaker than equality against an ample divisor. Even discriminant vanishing as a class does not repair this difference.

For a nonzero integral nef \(D\) with \(D^2\equiv0\), consider

\[
V=\mathcal O_X(-aD)\oplus\mathcal O_X(-bD),
\qquad a\ne b.
\]

Both summands have zero slope against \(D\cdot H\), so \(V\) is polystable for that boundary slope, and

\[
\Delta(V)=-(a-b)^2D^2\equiv0.
\]

Nevertheless, \(V\) is not projectively flat on a simply connected \(X\). Projective flatness would trivialize its projectivization. Equivalently, \(\operatorname{End}(V)\) would be a trivial flat bundle, whereas its direct summands include the nontrivial line bundles \(\mathcal O_X(\pm(a-b)D)\). A nontrivial line bundle cannot be a direct summand of a trivial bundle on a connected projective variety: the corresponding idempotent matrix has constant entries.

This is a counterexample to the proposed sheaf-theoretic implication, not a realization of \(V\) as the tangent sheaf of the required foliation. The ample equality theorem above yields a filtration, not an unconditional regular or projectively flat foliation theorem.

## Remaining obstruction

The global information is the exact singular-scheme identity (1), the curve-degree budget (2), and the local-freeness consequence at ample equality. These give a Hodge-difference bound when the curve is reduced and the point defect is controlled. The subsequent everywhere-simple calculation also controls nonreduced curves, while the compact Kupka calculation controls their full scheme structure.

[Isolated foliation defect](isolated-foliation-defect.md) shows that local defect is unbounded even for terminal index-one germs. It also constructs canonical nondicritical foliations on one fixed simply connected quintic with unbounded total defect and fixed \(c_2(X)H\). Their normal bundles are ample, of numerical dimension three, so they do not settle the nonabundant numerical-dimension-one case here. Any bound in that residual case must use its global numerical hypotheses, rather than canonical or terminal singularities alone.

There is now a global restriction under simple connectedness and \(\kappa(N_{\mathcal F})=-\infty\). [Negative twist and Bott obstruction](nef-extension-bott.md) proves vanishing of every cohomology group of every nonzero tensor power of \(N_{\mathcal F}\), and uses the Bott class to show that the singular curve is nonempty. At least one connected component of its reduced support cannot be analytically contracted as a whole exceptional set. This excludes an isolated-only singular locus; it does not bound \(\lambda\) when a singular curve is present. [Baum–Bott normal sheaf](baum-bott-normal-sheaf.md) records how the normal quotient sheaf detects the point defect without supplying such a bound.

[Persistent Kupka curve](persistent-kupka-curve.md) further forces a generically Kupka component. If every generic point of \(C\) is Kupka, its global Koszul section gives a finite cokernel \(Q\) with \(\operatorname{length}Q=-2\chi(\mathcal O_C)\), so (1) becomes \(e(X)=\operatorname{length}Q-\lambda\). This is a conditional reduction to a punctual comparison, not a proof that \(\lambda\le\operatorname{length}Q\).

[Persistent curve decomposition](persistent-curve-decomposition.md) removes the generic-Kupka hypothesis from the arithmetic upper bound by separating the scheme supporting the Koszul section from the reduced holomorphic-division component. It proves \(\chi(\mathcal O_C)\le c-1\), improved to \(c-2\) when \(\lambda>0\). [Derived defect comparison](derived-defect-comparison.md) identifies the Atiyah-extension diagram behind the punctual comparison, and constructs canonical mixed germs with fixed reduced \(C\), \(\operatorname{length}Q=0\), and arbitrary \(\lambda\). These germs do not realize the global residual hypotheses, but rule out a purely local length inequality.

No argument here forces \(e(X)\ge0\) for the residual canonical nondicritical foliation. To obtain that sign from (1), one needs

\[
\chi(\mathcal O_C)\le-\lambda/2.
\]

For a quantitative Hodge bound, the positive arithmetic contribution of \(C\) is now controlled. It remains to bound \(\lambda\) in terms of \(c_2(X)H\), using a further global consequence of the residual hypotheses; the Chern equalities and local canonicity alone do not supply it.
