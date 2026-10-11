# Hodge bound for an elliptic c₂-null contraction

Status: derived result with a complete argument below; pending independent review. The numerical constants are deliberately coarse and are not asserted to be optimal. The classification and the orbifold Hodge formula are published inputs; their combination and the explicit bound are the derivation recorded here.

## Scope

Let \(X\) be a smooth complex projective threefold satisfying

\[
K_X\simeq\mathcal O_X,\qquad
h^1(X,\mathcal O_X)=h^2(X,\mathcal O_X)=0.
\]

Thus the statement applies to a strict projective Calabi–Yau threefold, including the convention that additionally requires simple connectivity. No assumption on the fundamental group is needed for the argument as stated.

Suppose that \(D\) is a rational nef divisor which is semiample and satisfies

\[
\nu(D)=2,\qquad c_2(X)\cdot D=0.
\]

After replacing \(D\) by a sufficiently divisible positive multiple and taking the Stein factorization, its linear system defines a morphism with connected fibers

\[
f:X\longrightarrow W,\qquad \dim W=2,
\]

where \(W\) is normal and a positive multiple of \(D\) is the pullback of an ample divisor on \(W\). Its general fiber is a smooth genus-one curve. A section is not required.

The condition \(c_2(X)\cdot D=0\) makes \(f\) a \(c_2\)-contraction: the nonnegative linear functional \(c_2(X)\cdot -\) vanishes on all of \(f^*N^1(W)_{\mathbb R}\). Indeed, perturb an ample class on \(W\) in either direction by any fixed divisor class and use nonnegativity on the two pullback nef classes.

**Derived proposition.** Under these hypotheses,

\[
\boxed{h^{1,1}(X)=\rho(X)\le309,\qquad h^{2,1}(X)\le21.}
\]

There is no metric hypothesis and no bound on \(c_2(X)\cdot H\) for an ample divisor \(H\). Semiampleness and rationality of \(D\) are genuine hypotheses.

## Classification input

All numbering in this paragraph refers to the [arXiv version of Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*](https://arxiv.org/pdf/math/9909175), dated 29 September 1999. Theorems (3.6) and (3.7) classify every such surface-valued contraction. Up to flops, the possibilities are:

* Type IIA: the resolution \(X_3\) of \(E_{\zeta_3}^3/\langle\zeta_3\operatorname{id}\rangle\), with \((h^{1,1},h^{2,1})=(36,0)\). Theorem (3.6) gives exactly \(2^9\) relatively minimal models over its specified base.
* Theorem (3.7)(1)–(2): the two smooth abelian quotient types, with Hodge pairs \((3,3)\) and \((2,2)\).
* Theorem (3.7)(3): a model of \(X_{3,1}\), a free order-three quotient of \(X_3\), with Hodge pair \((12,0)\).
* Theorem (3.7)(4): a crepant resolution of \((S\times E)/G\), where \(S\) is a normal K3 surface and \(E\) is elliptic. Write \(\widetilde S\to S\) for the minimal resolution. Here \(W=S/G\), \(K_W\equiv0\), and \(G=H\rtimes\langle g\rangle\), with \(I=|g|\in\{2,3,4,6\}\). The diagonal action preserves the three-form; \(H\) acts faithfully by translations on \(E\).

The proof following Claim (3.8), [PDF page 30](https://arxiv.org/pdf/math/9909175#page=30), explicitly establishes injectivity of both \(G\to\operatorname{Aut}(S)\) and \(G\to\operatorname{Aut}(E)\). Remark 2 following Theorem (3.7) permits replacing \(S\) by \(\widetilde S\), taking a crepant resolution, and passing between the resulting smooth models by flops.

The exceptional Hodge pairs above also follow directly from Theorem (0.1)(II), Theorem (3.4)(2-0)–(2-1), and cohomology under the stated free quotient. In particular, these cases already satisfy the proposed bounds.

For a modern formulation in the simply connected setting, see [Oguiso, *Fibered Calabi–Yau threefolds with relative automorphisms of positive entropy and c₂-contractions*, Proposition 2.6, Example 2.8(1), and Theorem 2.9(2)](https://arxiv.org/pdf/2401.04298#page=8). That version describes the model by \(G\)-Hilbert schemes followed by flops. No positive-entropy hypothesis is needed for its classification theorem. Its reference to the published Oguiso–Sakurai numbering should not be confused with the arXiv numbering fixed above.

It remains to prove the bound in the K3-product case. Put \(V=\widetilde S\times E\), and let \(Y\to V/G\) be a projective crepant resolution. The classification makes \(Y\) and \(X\) connected by flops, which preserve their Hodge numbers.

## Fixed locus

### Rationality of a fixed curve

The normal K3 surface \(S\) has rational double points and \(K_S\sim0\). For the finite quotient map \(q:S\to W=S/G\), the canonical divisor formula is

\[
K_S=q^*K_W+R,
\]

with an effective ramification divisor \(R\). Since \(K_W\equiv0\), we obtain \(R\equiv0\). An effective nonzero divisor on a projective surface has positive intersection with an ample divisor; therefore \(R=0\).

Let \(a\in G\setminus\{1\}\). The action on \(S\), and hence on \(\widetilde S\), is faithful. If a curve fixed pointwise by \(a\) on \(\widetilde S\) were not contracted by \(\widetilde S\to S\), its image would give divisorial ramification for \(q\). Consequently every fixed curve is exceptional for \(\widetilde S\to S\). These exceptional curves are smooth rational curves.

A finite-order automorphism of a smooth complex surface has a smooth fixed locus. Because \(a\ne1\) on \(\widetilde S\), its fixed locus is a disjoint union of isolated points and smooth curves. We have therefore shown that

\[
\widetilde S^a
\quad\text{is a disjoint union of points and smooth rational curves.}
\]

### Number of a fixed component

The topological Lefschetz formula for a finite-order holomorphic automorphism gives

\[
e(\widetilde S^a)
=\sum_{j=0}^4(-1)^j\operatorname{Tr}\bigl(a^*|H^j(\widetilde S;\mathbb Q)\bigr)
=2+\operatorname{Tr}\bigl(a^*|H^2(\widetilde S;\mathbb Q)\bigr).
\]

The trace on the real 22-dimensional space \(H^2\) is at most 22, because the eigenvalues have absolute value one. Each point contributes one and each rational curve contributes two to the Euler characteristic. Thus

\[
b_0(\widetilde S^a)\le e(\widetilde S^a)\le24.
\]

No classification of K3 automorphism groups, bound on \(|G|\), or Smith inequality is needed here.

## Orbifold count

Fix an origin on \(E\) so that \(g_E\) is multiplication by \(\zeta_I^{-1}\). Every element \(a\in Hg^k\), where \(1\le k<I\), acts on \(E\) as a translation followed by multiplication by \(\zeta_I^{-k}\). The isogeny \(1-\zeta_I^{-k}\) is surjective, so this automorphism has exactly

\[
n_k=\deg(1-\zeta_I^{-k})=|1-\zeta_I^k|^2
\]

fixed points, independently of the translation. Every nonidentity element of \(H\) acts without fixed points on \(E\).

Since the action on the product is diagonal,

\[
V^a=\widetilde S^a\times E^a,
\qquad
b_0(V^a)\le24n_k\quad(a\in Hg^k).
\]

Consider the finite set

\[
\mathscr P=\{(a,C):a\in G\setminus\{1\},\ C\in\pi_0(V^a)\}.
\]

The group \(G\) acts by

\[
b\cdot(a,C)=(bab^{-1},bC).
\]

Its orbits are precisely the pairs consisting of a conjugacy class of \(a\) and a centralizer orbit of fixed components. These are the components appearing in the orbifold formula.

The restricted action of \(H\) on \(\mathscr P\) is free. Indeed, every fixed component \(C\) projects to a single point of \(E\), while every nonidentity \(h\in H\) translates that point to a different point. Hence \(hC\ne C\), whether or not \(h\) centralizes \(a\).

It follows that

\[
\begin{aligned}
|\mathscr P/G|
&\le |\mathscr P/H|\\
&=\frac{|\mathscr P|}{|H|}\\
&\le\frac{1}{|H|}\sum_{k=1}^{I-1}|H|\,24n_k\\
&=24\sum_{k=1}^{I-1}|1-\zeta_I^k|^2\\
&=48I\le288.
\end{aligned}
\]

The identity in the penultimate line uses \(\sum_{k=1}^{I-1}\zeta_I^k=-1\). Equivalently, the sums of elliptic fixed-point counts are:

| \(I\) | \((n_1,\ldots,n_{I-1})\) | Sum |
| --- | --- | --- |
| 2 | \((4)\) | 4 |
| 3 | \((3,3)\) | 6 |
| 4 | \((2,4,2)\) | 8 |
| 6 | \((1,3,4,3,1)\) | 12 |

The cancellation of \(|H|\) is the useful feature: the estimate does not require a bound on the translation subgroup.

## Hodge calculation

The input is the orbifold Hodge formula for a projective crepant resolution of a finite quotient preserving the canonical form. In terms of E-functions, [Batyrev, *Non-Archimedian integrals and stringy Euler numbers of log terminal pairs*, Definition 6.3 and Theorem 7.5](https://arxiv.org/pdf/math/9803071#page=17), identifies the orbifold E-function with the stringy E-function. [Batyrev, *Stringy Hodge numbers of varieties with Gorenstein canonical singularities*, Theorem 3.12](https://arxiv.org/pdf/alg-geom/9711008#page=7), identifies the latter with the ordinary E-function of a projective crepant resolution. These statements yield

\[
h^{p,q}(Y)
=h^{p,q}(V)^G
+\sum_{[(a,C)]\in\mathscr P/G}
h^{p-\operatorname{age}(a,C),\,q-\operatorname{age}(a,C)}
\bigl(C/C_G(a,C)\bigr),
\]

where a term with a negative index is zero. Here \(C_G(a,C)\) is the subgroup centralizing \(a\) and preserving \(C\). The finite quotients of the fixed components are again points or smooth rational curves.

The canonical form is invariant, so every nontrivial fixed component has positive integral age. Therefore only age-one components contribute to \(h^{1,1}\), and each contributes one. Künneth gives

\[
h^{1,1}(V)=h^{1,1}(\widetilde S)+h^{1,1}(E)=20+1=21.
\]

Consequently,

\[
h^{1,1}(Y)
\le h^{1,1}(V)+|\mathscr P/G|
\le21+288=309.
\]

For \(h^{2,1}\), an age-one contribution would be \(h^{1,0}\) of a fixed-component quotient, which is zero because that quotient is a point or rational curve. Larger ages give a negative second index. Thus every nontrivial contribution vanishes, and

\[
\begin{aligned}
h^{2,1}(Y)
&=\dim H^{2,1}(V)^G\\
&\le h^{2,1}(V)\\
&=h^{1,1}(\widetilde S)h^{1,0}(E)
+h^{2,0}(\widetilde S)h^{0,1}(E)\\
&=20+1=21.
\end{aligned}
\]

Flop invariance transfers both estimates to \(X\). The explicit remaining classification cases satisfy the same inequalities, completing the argument.

## Limitation

This result treats the existence of a rational semiample nef divisor of numerical dimension two with zero \(c_2\)-pairing. It neither proves semiampleness of an arbitrary nef divisor nor produces a rational divisor from a real nef direction in \(c_2(X)^\perp\).

Thus, in an approach starting from a real \(c_2\)-null boundary class, the unresolved step is reaching this algebraic contraction. Once the stated contraction exists, its Hodge numbers obey the explicit bounds above. The statement is independent of the metric cap-count argument and imposes no restriction that would exclude a separate example with \(c_2(X)\cdot H=12\).
