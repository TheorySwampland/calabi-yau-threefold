# Real nef boundary and birational NQC decomposition

Date: 2026-10-28. Status: general deduction and explicit obstruction example, awaiting independent review. The unrestricted deformation-finiteness proposition remains unresolved.

## Result

Let \(X\) belong to the exact class \(\mathcal C\) in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). Define

\[
\operatorname{Nef}^{+}(X)
=\left\{\sum_{i=1}^{r}a_iL_i:
a_i\ge0,\ L_i\in N^1(X)_{\mathbb Q}\cap\operatorname{Nef}(X),\ r<\infty\right\}.
\tag{1}
\]

There is no closure in this definition. Under the accepted rational numerical-semiampleness input, the following conditions on a nef real class \(\alpha\) are equivalent:

1. \(\alpha\in\operatorname{Nef}^{+}(X)\).
2. \(\alpha\) admits a birational NQC weak Zariski decomposition over a point.
3. \(\alpha\) is numerically represented by a finite effective real divisor.
4. \(\alpha\) is a finite nonnegative real combination of numerical classes of semiample rational divisors on \(X\).

In particular, if \(\alpha\ne0\), \(\alpha^3=0\), and any of these conditions holds, then \(X\) admits a nontrivial fibration. Consequently, every nonzero nef cube-zero class on a nonfibered member of \(\mathcal C\) fails to admit a birational NQC weak Zariski decomposition, on every projective birational model.

The implication from finite real effectivity to a fibration is inherited from the old unit's [general nef threshold note](../../calabi-yau-threefold-deformation-finiteness/work/general-nef-threshold.md), at the input version \(8fd695b\). The point recorded here is the equivalence with an unrestricted birational NQC weak decomposition: changing its model or introducing an effective negative part does not weaken the missing condition. This is a deduction from the stated inputs, not a claim of novelty in the literature.

An explicit strict projective CY threefold below has an irrational numerical-dimension-one nef class for which all four conditions fail. Nevertheless its minimum integral nef-big cube is exactly \(6\), and that same irrational class is a normalized limit of primitive ample classes of cube \(6\). Thus failure at a real limit is compatible with a very small integral selector.

## Input used

The supplied [Numerical Semiampleness of Nef Adjoint Divisors](../input/openai/numerical-semiampleness/sections/introduction.tex), version 2026-10-03, commit \(1581d4c\), Theorem `thm:main` and Corollary `cor:cy`, supplies numerical semiampleness for rational nef classes. Its rationality hypothesis is retained.

The supplied [generalized minimal-model paper](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), version 2026-09-24 at the same commit, Theorem `thm:main`, keeps a fixed rational nef b-divisor. Its introduction explicitly gives existence of a terminating choice and does not assert termination of every program. The proof below does not require a new application of that termination result.

The additional polytope input is [Han–Liu, *On Numerical Nonvanishing for Generalized Log Canonical Pairs*, Documenta Mathematica 25 (2020), Proposition 2.6, printed p. 102](https://ems.press/content/serial-article-files/26518). A nef generalized lc adjoint whose nef b-part is a finite positive combination of nef Cartier b-divisors decomposes as a finite positive convex combination of nef rational generalized lc adjoints on the same variety. This includes real boundary coefficients and does not require their uniform denominators. The same decomposition is used explicitly in the proof of [Lazić–Tsakanikas, Proposition 2.12](https://link.springer.com/article/10.1007/s00029-022-00798-8).

## Birational decomposition theorem

Here a birational NQC weak Zariski decomposition means that there are a projective birational morphism \(f:Y\to X\), finitely many nef rational Cartier divisors \(P_i\) on \(Y\), coefficients \(a_i\ge0\), and an effective real divisor \(N\) such that

\[
f^*\alpha\equiv P+N,
\qquad P=\sum_i a_iP_i.
\tag{2}
\]

All nefness in (2) is absolute, over a point. One may resolve \(Y\), since pulling back the nef divisors and the effective Cartier real divisor preserves these properties. A common smooth determination model is therefore sufficient.

**Theorem.** For a smooth projective variety with \(K_X\equiv0\), a nef real class admitting (2) belongs to \(\operatorname{Nef}^{+}(X)\). The dimension and the two cohomology vanishings of the problem are not required for this implication.

**Proof.** Set \(B=f_*N\ge0\), and let \(\mathbf M\) be the nef b-divisor determined by \(P\) on \(Y\). Its trace is \(M_X=f_*P\), and

\[
\alpha\equiv B+M_X.
\tag{3}
\]

Because the target is smooth, pushforward of divisors respects the numerical equivalence in (2). The b-divisor \(\mathbf M\) is NQC: clear each \(P_i\)'s denominator and absorb it into \(a_i\).

There exists \(\epsilon>0\) for which the generalized pair

\[
\bigl(X,\epsilon B+\epsilon\mathbf M\bigr)
\tag{4}
\]

is generalized klt. To check this step, take one log resolution determining all the \(P_i\), the boundary support, and the exceptional divisors. By the negativity lemma,

\[
F=f^*M_X-P\ge0
\tag{5}
\]

is exceptional. On this resolution the generalized boundary for (4) is

\[
\epsilon f^*B+\epsilon F-K_{Y/X}.
\tag{6}
\]

At \(\epsilon=0\) all its coefficients are strictly below one, because \(X\) is klt. There are finitely many coefficients on the chosen log resolution, so the same strict inequalities hold for sufficiently small positive \(\epsilon\). Its simple normal crossing support then gives generalized klt. The size of \(\epsilon\) may depend on all the data in (2); no uniform bound is needed or asserted.

The adjoint in (4) is nef because

\[
K_X+\epsilon B+\epsilon M_X\equiv\epsilon\alpha.
\tag{7}
\]

Han–Liu Proposition 2.6, applied to the finite fixed b-divisor data in (4), gives positive \(c_j\) with \(\sum_jc_j=1\) and rational generalized lc pairs whose adjoints

\[
L_j=K_X+B_j+(\mathbf M_j)_X
\tag{8}
\]

are nef rational Cartier divisors on the original \(X\), and satisfy

\[
\epsilon\alpha\equiv\sum_jc_jL_j.
\tag{9}
\]

This proves the assertion. Notice that neither the original \(P_i\) nor their separate traces were asserted nef on \(X\); the rational nef adjoints in (8) are supplied by the polytope theorem. \(\square\)

Conversely, membership in \(\operatorname{Nef}^{+}(X)\) gives (2) with \(Y=X\) and \(N=0\). This proves the equivalence of conditions 1 and 2 without numerical semiampleness. Condition 3 gives condition 2 with \(P=0\). For \(X\in\mathcal C\), the accepted input replaces every rational nef summand in condition 1 by a numerically equivalent semiample rational divisor; taking effective representatives of divisible multiples proves conditions 4 and 3. This completes the announced equivalence.

## Consequence for a nonfibered member

Suppose \(0\ne\alpha\in\operatorname{Nef}^{+}(X)\) and \(\alpha^3=0\). After removing zero coefficients, write \(\alpha=\sum_ia_iL_i\) with \(a_i>0\). Mixed intersections of nef classes are nonnegative, so

\[
0=\alpha^3\ge a_i^3L_i^3\ge0.
\tag{10}
\]

Some \(L_i\) is numerically nonzero and every \(L_i^3=0\). A semiample numerical representative of that nonzero \(L_i\) defines, after Stein factorization, a morphism with connected fibers and base dimension one or two. It therefore gives the relevant fibration on \(X\) itself.

Thus, on a nonfibered member, an attempt to establish an NQC weak Zariski decomposition of a nonzero null nef class is already an attempt to leave the nonfibered sector. Such a decomposition cannot be imported from the bare existence of a real nef class, its pseudoeffectivity, or the existence of minimal models for fixed rational generalized data.

No bound on the size or denominator of the \(L_i\) in (9) follows. The theorem also gives no selector for a Picard-number-one threefold, where the nonzero nef cone has positive cube throughout.

## Numerical-dimension-one obstruction

There is an elementary proof of a stronger rational-ray statement in numerical dimension one, independent of the generalized polytope input.

**Lemma.** Let \(Z\) be a smooth projective variety of dimension \(n\ge2\), and let \(0\ne\beta\) be nef with \(\nu(\beta)=1\). If \(\beta\) has a birational NQC weak Zariski decomposition, its ray is rational.

**Proof.** Pull the decomposition to a smooth model \(g:W\to Z\) and write

\[
\gamma=g^*\beta\equiv\sum_i a_iP_i+\sum_j b_jE_j,
\qquad a_i,b_j>0,
\tag{11}
\]

where the \(P_i\) are nef rational classes and the \(E_j\) are prime divisors. For an integral ample \(H\) on \(W\), put

\[
q_H(u,v)=uvH^{n-2}.
\tag{12}
\]

The Hodge index theorem gives signature \((1,\rho(W)-1)\). Since \(\gamma\) is nef of numerical dimension one, \(q_H(\gamma,\gamma)=0\). Every term \(q_H(\gamma,P_i)\) and \(q_H(\gamma,E_j)\) is nonnegative. Intersecting (11) with \(\gamma H^{n-2}\) therefore shows that each term is zero.

Let \(V\) be the rational linear span of the \(P_i,E_j\). It contains \(\gamma\), and \(V\subseteq\gamma^\perp\). In a Lorentz space the form on \(\gamma^\perp\) is negative semidefinite with radical \(\mathbb R\gamma\). Hence the radical of \(q_H|_V\) is exactly \(\mathbb R\gamma\). Both \(V\) and \(q_H\) are rational, so this one-dimensional radical is rational. Pushforward gives rationality of the ray of \(\beta\). \(\square\)

The proof also excludes a finite effective real representative of an irrational numerical-dimension-one nef ray: set the nef sum in (11) to zero. Under the accepted input on \(\mathcal C\), rationality of this ray conversely gives all four conditions above.

## Compact example with minimum cube six

Take an unnodal complex Enriques surface \(S\), its K3 double cover \(\pi:\widetilde S\to S\) with deck involution \(\iota\), and an elliptic curve \(E\). Put

\[
X=(\widetilde S\times E)/\langle(\iota,-1_E)\rangle.
\tag{13}
\]

The quotient is free, hence smooth and projective. The involution acts by minus one on both the K3 two-form and the elliptic one-form, so their product descends to a nowhere-zero three-form. Taking invariants of the coherent cohomology of the product gives \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Thus this is a member of the exact class \(\mathcal C\). This standard Enriques CY construction belongs to the type-K class described in [Hashimoto–Kanazawa, arXiv:1409.7601v3, introduction and Section 3](https://arxiv.org/html/1409.7601v3).

Let \(f:X\to S\) be its elliptic fibration. The point \(0\in E\) gives a section \(s:S\hookrightarrow X\); write \(T=s(S)\). If \(q:\widetilde S\times E\to X\) is the quotient map, then

\[
q^*T=\widetilde S\times\{0\},\qquad
T^2\equiv0,\qquad
(f^*A)^2T=A^2.
\tag{14}
\]

In particular \(T\) is nef, and its normal bundle is numerically trivial. The needed Enriques lattice and existence facts are \(\operatorname{Num}(S)\simeq U\oplus E_8(-1)\) and the existence of surfaces without smooth rational curves; see [Cantat–Oguiso, arXiv:1107.5862v3, Section 5.1 and Theorem 5.1](https://arxiv.org/pdf/1107.5862v3). On an unnodal Enriques surface every irreducible curve has nonnegative square by adjunction. The Lorentz inequality and the Nakai criterion therefore identify its ample cone with one component of the positive cone.

Choose \(h,v\in\operatorname{Num}(S)\) with

\[
h^2=2,\qquad v^2=-4,\qquad hv=0,
\tag{15}
\]

and \(h\) in the positive component. Such classes are obtained by taking the sum of the standard generators of \(U\) for \(h\) and a norm-minus-four vector in \(E_8(-1)\) for \(v\). The class

\[
\lambda=h+\frac{v}{\sqrt2},\qquad \alpha=f^*\lambda
\tag{16}
\]

is nef, nonzero, and has irrational ray and numerical dimension one. Irrationality survives pullback because \(s^*f^*=1\). The lemma excludes any birational NQC weak Zariski decomposition of \(\alpha\).

For a quantitative comparison, define positive Pell solutions by

\[
a_m+b_m\sqrt2=(3+2\sqrt2)^m,
\qquad a_m^2-2b_m^2=1,
\tag{17}
\]

and choose line bundles representing

\[
A_m=a_mh+b_mv,
\qquad L_m=f^*A_m+T.
\tag{18}
\]

Each \(A_m\) is ample with square two. The pullback of \(L_m\) to \(\widetilde S\times E\) is the sum of ample classes from both factors; hence \(L_m\) is ample. Moreover,

\[
L_m^3=3A_m^2=6,
\qquad c_2(X)L_m=12,
\qquad L_m\cdot F=1
\tag{19}
\]

for an elliptic fiber \(F\), so every \(L_m\) is primitive. The Chern equality follows by pulling to the degree-two cover: only the elliptic point class pairs with \(c_2(\widetilde S)\), whose integral is \(24\). Finally,

\[
\frac{L_m}{a_m}\longrightarrow\alpha,
\qquad
\left(\frac{L_m}{a_m}\right)^3=\frac6{a_m^3}\longrightarrow0.
\tag{20}
\]

In fact \(\eta(X)=6\). To see the lower bound, the Künneth decomposition and finite étale descent identify

\[
N^1(X)_{\mathbb R}=f^*N^1(S)_{\mathbb R}\oplus\mathbb RT.
\tag{21}
\]

For an integral divisor \(D\), set \(d=D\cdot F\in\mathbb Z\) and \(A=s^*D\). Since \(s^*T\equiv0\), equation (21) gives \(D\equiv f^*A+dT\). Nefness implies \(A\) nef and \(d\ge0\); bigness forces \(d>0\) and \(A^2>0\). The Enriques lattice is even, so

\[
D^3=3dA^2\ge6.
\tag{22}
\]

Equation (19) attains this lower bound. This example is already fibered and has no bearing on an infinite list of deformation classes. Its role is to distinguish two possible failures of a limit argument: an irrational limit may have no finite effective or NQC representation even while primitive integral approximants retain the minimum possible cube on that very threefold.

## Remaining direction

The accepted rational input and generalized MMP do not by themselves construct a finite effective or birational NQC presentation at a real null nef limit. Producing such a presentation would already force a fibration on a putatively nonfibered member. The compact example also prevents interpreting failure of the presentation as evidence for large \(\eta\).

A useful continuation must supply extra information tied to the integral selector: for example, a uniform arithmetic control on approximating classes, or a mechanism producing a bounded nef-big class without requiring an effective real boundary limit. Neither mechanism has been proved here.
