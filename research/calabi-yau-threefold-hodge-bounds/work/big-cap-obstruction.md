# A cap obstruction without nefness

Date: 2026-10-12. Status: derived argument for smooth projective anticanonical caps with a globally generated ample summand in the boundary normal bundle. This strengthens the unchanged-normal cap obstruction in [log-gluing-normal.md](log-gluing-normal.md). It does not address arbitrary singular caps or arbitrary log Calabi–Yau chains.

## Statement

Let \(Z\) be a smooth projective threefold over \(\mathbb C\), and let \(D\in|-K_Z|\) be a smooth K3 surface. Suppose

\[
M:=\mathcal O_D(D)\simeq A\otimes\mathcal O_D(E),
\]

where \(A\) is an ample globally generated line bundle and \(E\ge0\) is an effective Cartier divisor on \(D\). Additive notation writes this as \(M=A+E\). Then

\[
A^2\le\operatorname{vol}_Z(-K_Z)\le72,
\qquad
h^0(D,A)+1\le h^0(Z,-K_Z)\le39.
\]

In particular, for the Bini–Favale polarization \(A=L_n\) from [the normal-bundle calculation](log-gluing-normal.md),

\[
L_n^2=4n+2,\qquad h^0(D,L_n)=2n+3,
\]

and either inequality gives \(n\le17\). Thus allowing an arbitrary effective correction \(E\) on the positive normal class does not provide a smooth projective anticanonical cap when \(n\ge18\). Nefness of \(M\) is not assumed.

## Vanishing of irregularity

Every morphism from a K3 surface to an abelian variety is constant. Hence the Albanese map \(a:Z\to\operatorname{Alb}(Z)\) contracts \(D\) to a point.

Suppose \(a\) is nonconstant. Choose a general smooth very ample surface \(H\subset Z\), and set \(C=D\cap H\). For an ample line bundle \(B\) on the Albanese variety, the class \(N=(a^*B)|_H\) is nonzero and nef, while \(N\cdot C=0\). The Hodge index theorem gives \(C^2\le0\): if \(C^2>0\), its orthogonal complement would be negative definite, contradicting \(N^2\ge0\).

On the other hand,

\[
C^2=D^2\cdot H=(A+E)\cdot H|_D>0,
\]

a contradiction. Thus the Albanese map is constant, \(q(Z)=0\), and the boundary exact sequence gives a surjection

\[
H^0(Z,\mathcal O_Z(D))\twoheadrightarrow H^0(D,M),
\qquad
h^0(Z,D)=1+h^0(D,M).
\]

Multiplication by the canonical section of \(E\) injects \(H^0(D,A)\) into \(H^0(D,M)\). In particular \(|D|\) contains a divisor distinct from \(D\).

## Bigness and volume lower bound

Lift the subspace \(s_E H^0(D,A)\subset H^0(D,M)\) to \(H^0(Z,D)\), and adjoin the canonical section \(s_D\) vanishing on \(D\). Denote the resulting linear subsystem by \(V\).

Resolve its base ideal by \(\pi:W\to Z\), writing

\[
\pi^*D=L+F,
\]

where \(L\) is globally generated and \(F\ge0\) is the fixed divisor of the pulled-back subsystem. Let \(\widetilde D\) be the strict transform of \(D\). Since \(s_D\in V\), its transformed divisor gives

\[
L\sim\widetilde D+G,\qquad G\ge0.
\]

Because \(A\) is globally generated, the base ideal of \(V\) restricted to \(D\) is exactly the invertible ideal \(\mathcal O_D(-E)\). Consequently the induced morphism on \(\widetilde D\) is the map defined by \(|A|\), composed with \(\pi|_{\widetilde D}\), and

\[
L|_{\widetilde D}\simeq(\pi|_{\widetilde D})^*A,
\qquad L^2\cdot\widetilde D=A^2.
\]

Since \(L\) is nef,

\[
L^3=L^2\cdot\widetilde D+L^2\cdot G\ge A^2>0.
\]

Monotonicity and birational invariance of volume therefore give

\[
\operatorname{vol}_Z(D)=\operatorname{vol}_W(\pi^*D)
\ge\operatorname{vol}_W(L)=L^3\ge A^2.
\]

This proves bigness of \(-K_Z=D\), as well as the desired lower bound. It avoids any assertion that the entire plurisection space on \(D\) extends to \(Z\).

## Canonical weak Fano model

The following argument applies whenever \(Z\) is smooth, \(D\in|-K_Z|\) is smooth and irreducible, \(D\) is big, and \(h^0(Z,D)\ge2\).

Smooth integral divisors form a nonempty open subset of \(|D|\), because \(D\) itself is smooth and integral. Choose a distinct smooth member \(D_1\in|D|\). For any exceptional divisorial valuation, the pairs \((Z,D)\) and \((Z,D_1)\) have nonnegative discrepancies: a smooth variety with one smooth reduced boundary component is a canonical pair in the exceptional-discrepancy sense. Hence

\[
\Delta=\tfrac12(D+D_1)
\]

is klt: exceptional discrepancies are nonnegative, and its two boundary coefficients are \(1/2\). Also \(K_Z+\Delta\sim_{\mathbb Q}0\).

Since \(-K_Z\) is big, \(Z\) is of Fano type. It is smooth and therefore \(\mathbb Q\)-factorial, so a \(D\)-MMP terminates in a good \(D\)-minimal model \(Z'\), with \(D'=-K_{Z'}\) nef and big. These implications are recalled in [Jiang–Zhang–Zou, Definition 3.5 and Remark 3.6](https://arxiv.org/html/2510.06856v1#S3.SS1). The map \(Z\dashrightarrow Z'\) is a birational contraction, and pushforward preserves bigness and does not decrease section dimensions, as in their Lemma 3.1.

It remains to check that \(Z'\) has canonical singularities; klt alone would not suffice for the bound used below. Choose a rational top form \(\omega\) with

\[
\operatorname{div}_Z(\omega)=-D.
\]

The divisor \(D\) survives the birational contraction, since its pushforward is big. No divisor is extracted, so

\[
\operatorname{div}_{Z'}(\omega)=-D',
\qquad K_{Z'}+D'=0
\]

as actual divisors. On a common resolution the two log canonical divisors have equal pullback, namely zero. Every divisor exceptional over \(Z\) has nonnegative discrepancy for \((Z,D)\); every original prime divisor contracted from \(Z\), other than \(D\), has discrepancy zero for this pair. Thus \((Z',D')\) is canonical in the exceptional-discrepancy sense.

As \(Z'\) is \(\mathbb Q\)-factorial and \(D'\ge0\), its pullback to a resolution is effective. For every exceptional divisor \(T\),

\[
a(T,Z')=a(T,Z',D')+\operatorname{mult}_T(D')\ge0.
\]

Therefore \(Z'\) is a canonical weak Fano threefold. Anticanonical section dimensions on \(Z\) are at most those on \(Z'\); the same holds for volumes. In fact a good \(D\)-minimal model preserves the section ring, but equality is unnecessary here.

## Numerical conclusion

[Jiang–Zhang–Zou, Theorem 1.1](https://arxiv.org/html/2510.06856v1#S1) proves for any canonical weak Fano threefold \(Z'\) that

\[
(-K_{Z'})^3\le72,
\qquad
h^0(Z',-mK_{Z'})\le(2m+1)(6m^2+6m+1).
\]

Taking \(m=1\), and combining this with the previous arguments, yields

\[
A^2\le\operatorname{vol}_Z(-K_Z)
\le(-K_{Z'})^3\le72
\]

and

\[
h^0(D,A)+1\le h^0(Z,-K_Z)
\le h^0(Z',-K_{Z'})\le39.
\]

For \(A=L_n\), the first inequality becomes \(4n+2\le72\), and the second becomes \(2n+4\le39\). Both give \(n\le17\).

## Scope and limitation

The boundary hypothesis is substantive. A big anticanonical class on an arbitrary smooth threefold does not automatically satisfy these bounds; the smooth irreducible anticanonical divisor provides the canonical log pair used in the argument.

The proof as stated uses a globally generated ample summand \(A\). It applies to every \(L_n\) with \(n\ge1\), since \(L_n\) is the pullback of the very ample scroll polarization \(r+(n+1)f\) on \(\mathbb F_1\). An arbitrary ample K3 line bundle need not be globally generated, so the bigness and volume lower-bound step should not be transferred to arbitrary ample summands without modification.

The argument permits any effective correction \(E\), but does not prove that every multicomponent semistable construction eventually requires a cap whose normal bundle has this form. Establishing that propagation condition is a separate geometric problem.
