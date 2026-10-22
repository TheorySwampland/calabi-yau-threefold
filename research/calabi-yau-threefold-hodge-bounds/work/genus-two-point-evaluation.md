# The genus-two point-evaluation branch is excluded

Date: 2026-10-22. Status: a complete new deduction from the normal-coefficient propagation lemma and the accepted jet-produced curve bounds, pending independent review. The result excludes a horizontal exceptional divisor with point image in the high-multiplicity genus-two branch. It does not exclude arbitrary genus-two covering families through a point, and does not prove the unrestricted Hodge bound.

Continuation update: [curve-center propagation](curve-center-multiplicity.md) closes the curve-image branch as well and proves $\mu(L;x)\leq3e$ for every covering family of degree $e$, independently of genus. Its optimized scalar bound is $\mu\leq\max\{v+6,rv\}$, where $v=(L^3)^{1/3}$ and $r(r-1)^2=108$, $r>1$. The point-case derivation below is retained.

## Result

Let $X$ satisfy the original strict projective Calabi–Yau threefold hypotheses, with $\rho(X)=1$. Let $L$ be its primitive ample numerical generator and put

\[
 d=L^3,\qquad v=d^{1/3},\qquad
 \alpha_2=1+\frac6{\sqrt[3]2}.
\]

Assume $d\geq2$ and $\mu(L;x)>\alpha_2v$ at a very general point. The accepted moving-jet deduction, recorded in [accepted-semiampleness-polarization-gap.md](accepted-semiampleness-polarization-gap.md), supplies a covering family whose general normalization has genus at most two and whose $L$-degree $e$ satisfies

\[
 e<2^{2/3}v.
\tag{1}
\]

For a generically finite normalized universal evaluation

\[
 p:Y\longrightarrow X,\qquad q:Y\longrightarrow T,
 \qquad\dim T=2,
\]

there is no $q$-horizontal exceptional divisor $D$ for which $p(D)$ is a point.

Thus the point-image alternative in [jet-center-incidence.md](jet-center-incidence.md) is closed. This reduced the genus-two exception to curve image, subsequently excluded by [the curve-center follow-up](curve-center-multiplicity.md). The proof here does not use an evaluation of degree one, a rational parameter surface, or a factorization through the blowup of the point.

## A fixed-point covering inequality

**Proposition.** Let $X$ be a smooth projective variety and $A$ an ample line bundle. Suppose an algebraic covering family of integral curves has one fixed point $P\in X$ on every general member. Let $e=A\cdot C$ be the constant degree of a general member. Then, at a very general point $x$,

\[
 \boxed{\operatorname{ord}_x(s)\leq2ke
 \quad\text{for all }k\geq1,\ 0\ne s\in H^0(X,kA).}
\tag{2}
\]

Equivalently $\mu(A;x)\leq2e$. The statement does not require a bound on the geometric genus, Picard number one, or trivial canonical bundle.

**Proof.** Choose a covering subfamily with parameter dimension $\dim X-1$ and take its normalized universal graph. After resolving and restricting the parameter to a nonempty open, one has smooth $Y,T$, a smooth proper curve morphism $q:Y\to T$, and a dominant generically finite evaluation $p:Y\to X$. Its general fibre $F$ maps birationally to the normalization of its image curve. Discard parameters for which the whole fibre lies in the ramification locus. All remaining curves still contain $P$, and they still cover a dense subset of $X$.

Use the normal-coefficient propagation lemma proved in [jet-center-incidence.md](jet-center-incidence.md). A complete smooth fibre $F$ has trivial normal bundle in $Y$, and $\deg(p^*(kA)|_F)=ke$. If $z$ is any point of its image $C$, choose a lift $\widetilde z\in F$. Pullback cannot decrease point order, so

\[
 \operatorname{ord}_{\widetilde z}(p^*s)
 \geq\operatorname{ord}_z(s).
\]

The propagation lemma then gives

\[
 \operatorname{ord}_F(p^*s)
 \geq\operatorname{ord}_z(s)-ke.
\]

At the generic point of $F$, evaluation is unramified, so this gives the same lower bound for the generic multiplicity of $s$ along $C$. The multiplicity-at-least-$a$ locus of a section on the smooth $X$ is closed. Consequently, for every other point $w\in C$,

\[
 \operatorname{ord}_w(s)
 \geq\operatorname{ord}_z(s)-ke.
\tag{3}
\]

The lift over $z$ may lie on an exceptional divisor of $p$. Only generic unramifiedness along $F$ was used, not quasi-finiteness or unramifiedness at the chosen point. Thus (3) applies at $P$ as well as at an ordinary moving point.

Take a general member $C_x$ through $x$. Equation (3) gives

\[
 \operatorname{ord}_P(s)\geq\operatorname{ord}_x(s)-ke.
\]

Apply (3) again to any other good member $C_y$, from its point $P$ to a general point $y$ on it. Then

\[
 \operatorname{ord}_y(s)
 \geq\operatorname{ord}_x(s)-2ke.
\tag{4}
\]

If $\operatorname{ord}_x(s)>2ke$, the section vanishes at a dense set of endpoints $y$, hence is zero, a contradiction. This proves (2). The common very general locus for the countably many section spaces gives the stated quantifier. $\square$

This uses exactly two curve links, $x\to P\to y$. The junction is allowed to be singular on the image curves, ramified for evaluation, or the image of a positive-dimensional exceptional fibre. The fibres in the universal family remain complete throughout the argument.

An independent consequence of (2), together with the standard asymptotic jet dimension count, is

\[
 (A^{\dim X})^{1/\dim X}\leq\mu(A;x)\leq2e,
 \qquad
 A^{\dim X}\leq2^{\dim X}e^{\dim X}.
\tag{5}
\]

This is a degree-dependent restriction, not an absolute bound on $A^{\dim X}$.

## Application to the horizontal point centre

If $D$ is horizontal for $q$ and $p(D)=\{P\}$, every general complete fibre of $q$ meets $D$. Its image curve therefore contains the same point $P$. The fixed-point covering proposition applies and gives

\[
 \mu(L;x)\leq2e<2\cdot2^{2/3}v.
\tag{6}
\]

But

\[
 \alpha_2=1+3\cdot2^{2/3}>2\cdot2^{2/3},
\]

so (6) contradicts the assumed high-multiplicity inequality. This proves the result.

The argument is stronger than a classification of the minimum-Jacobian point valuation would be for this purpose: it does not require the coefficient-two equality, the single intersection with a general fibre, or a factorization through an ordinary blowup. A horizontal divisor over any fixed point would already give the two-link contradiction. None of those stronger geometric assertions is needed or inferred.

## Follow-up

The formerly remaining curve-image branch is closed in [curve-center-multiplicity.md](curve-center-multiplicity.md): propagation through one point of the exceptional image sweeps a prime surface, whose integral numerical class bounds its coefficient in the section divisor. Together with this point case and the quasi-finite case, that proves the genus-independent bound $\mu\leq3e$ and excludes the full high-jet genus-two alternative.

The improved scalar upper bound remains on the scale $d^{1/3}$. A uniformly small ample divisor, a uniform covering degree, or an absolute Hodge-number bound is still missing.
