# Rational Chern-null class from automorphism dynamics

Date: 2026-10-28. Status: proved dynamical deductions, including the rank-four-source/rank-three-quotient case; independent mathematical review remains pending.

## Scope

Let \(Y\) be a smooth projective complex threefold with \(K_Y\simeq\mathcal O_Y\) and \(h^1(\mathcal O_Y)=h^2(\mathcal O_Y)=0\). Write \(\Lambda_Y=\operatorname{Pic}(Y)/\operatorname{tors}\), \(c_Y(D)=c_2(Y)\cdot D\), and \(\mathcal N_Y=\operatorname{Nef}(Y)\). Let \(p:Y\to X=Y/G\) be any finite free quotient. No normalization relation between an automorphism of \(Y\) and \(G\) is assumed.

The proved positive result is that an infinite-order automorphism of zero entropy supplies an integral nef Chern-null class, and its norm supplies such a class on \(X\) in every Picard rank. The extraction uses actual automorphism powers. Replacing those powers by the abstract unipotent part of a positive-entropy matrix is not justified.

The accepted [numerical-semiampleness input, version 2026-10-03, Corollary `cor:cy`](../input/openai/numerical-semiampleness/sections/introduction.tex) turns a rational nef class into a semiample numerical representative. Its rationality hypothesis remains in force. The retained real-class result and rank-two averaging argument are in [quotient exceptional degree](quotient-exceptional-degree.md).

## Polynomial orbit theorem

**Theorem.** Suppose \(f\in\operatorname{Aut}(Y)\) has infinite order and first dynamical degree \(d_1(f)=1\). There are integers \(m>0\), \(k\in\{2,4\}\), and a nonzero primitive integral nef class \(D\) such that

\[
 f^*D=D,\qquad c_Y(D)=0,\qquad D^2=0.
 \tag{1}
\]

The ray \(\mathbb R_{\geq0}D\) is canonical for the cohomological action of \(f\): after putting \(N=(f^m)^*-I\), it is the nef half of the one-dimensional rational space \(\operatorname{im}N^k\). The source therefore has a genuine fibration to a curve supplied by numerical semiampleness. Every finite free quotient \(X\) has a nonzero integral nef class \(P\) with \(c_2(X)\cdot P=0\).

**Proof.** The numerical kernel of \(\operatorname{Aut}(Y)\to\operatorname{GL}(\Lambda_Y)\) is finite: an automorphism in that kernel preserves an ample line bundle after a fixed torsion-killing power of the bundle, and the polarized automorphism group is finite because \(H^0(Y,T_Y)=0\). Thus \(A=f^*\) has infinite order on \(\Lambda_Y\). The condition \(d_1(f)=1\), integrality, and Kronecker's theorem make some power \(U=A^m\) unipotent and nontrivial. Put \(N=U-I\), and let \(k\geq1\) be maximal with \(N^k\ne0\).

For an integral ample \(H\) outside \(\ker N^k\), the binomial identity gives

\[
 \frac{U^nH}{n^k}\longrightarrow\frac{N^kH}{k!}.
 \tag{2}
\]

Every term on the left is nef; consequently \(D_0=N^kH\) is a nonzero integral nef class. The identities \(c_Y(U^nH)=c_Y(H)\) and \((U^nH)^3=H^3\) give \(c_Y(D_0)=D_0^3=0\) upon dividing by \(n^k\) and \(n^{3k}\). Also \(ND_0=0\). Applying (2) to negative iterates shows that \((-1)^kD_0\) is nef; pointedness of the nef cone forces \(k\) even.

[Lo Bianco, *On the cohomological action of automorphisms of compact Kähler threefolds*, Bull. Soc. Math. France 147 (2019), Theorem A and Proposition 3.4, printed pp. 470, 482](https://www.numdam.org/item/10.24033/bsmf.2790.pdf), prove that the largest Jordan block has size \(3\) or \(5\) and is unique. Since all of \(H^2(Y,\mathbb R)\) is of type \((1,1)\), this gives \(k=2\) or \(4\) and \(\dim\operatorname{im}N^k=1\). The map \(N^k\) sends the nef cone into itself by (2). It cannot vanish on an ample class: otherwise the openness of the ample cone and pointedness of its closure would force \(N^k=0\). Thus its nef image ray is independent of the ample class used. Let \(D\) be its primitive lattice generator. Because \(f^*\) commutes with \(N\), it preserves this ray; integrality and primitiveness give \(f^*D=D\).

There is a useful strengthening of the cube vanishing. Poincaré duality identifies the action of \(U\) on \(H^4(Y,\mathbb R)\) with the dual inverse of its action on \(H^2(Y,\mathbb R)\). Thus its iterates on \(H^4\) grow at most as \(O(n^k)\). On the other hand, cup-product compatibility gives

\[
 \frac{U^n(H^2)}{n^{2k}}
 =\left(\frac{U^nH}{n^k}\right)^2
 \longrightarrow\frac{D_0^2}{(k!)^2}.
\]

The left side tends to zero because \(k>0\). Hence \(D^2=0\), and \(D\ne0\) has numerical dimension one. A semiample numerical representative therefore gives a fibration to a curve. This proves the source fibration claim.

Choose a line bundle \(L\) representing \(D\), and let \(M=\operatorname{Nm}_{Y/X}(L)\). The norm identity gives

\[
 p^*c_1(M)=\sum_{g\in G}g^*D.
 \tag{3}
\]

This is a nonzero nef class: every summand is nef and has positive intersection with the square of any ample divisor. Hence \(P=c_1(M)\) is integral, nef, and nonzero. Since \(p\) is étale,

\[
 |G|\,c_2(X)\cdot P
 =c_2(Y)\cdot p^*P
 =\sum_{g\in G}c_Y(g^*D)=0.
 \tag{4}
\]

Equations (3)–(4) use no relation between \(f\) and \(G\). \(\square\)

The norm in (3) need not have cube zero merely because each summand has cube zero: mixed intersections remain. Thus the quotient conclusion is a rational Chern-null contraction, possibly birational, and does not by itself assert a quotient fibration or a uniform bound for \(P^3\).

## Cover invariance and bounded sector

The norm argument applies to any rational nef Chern-null source class, independently of dynamics. Conversely, pullback preserves rationality, nefness, nonvanishing, and Chern vanishing. Therefore, in every rank,

\[
 \mathcal N_Y\cap\ker c_Y\cap\Lambda_{Y,\mathbb Q}\ne\{0\}
 \quad\Longleftrightarrow\quad
 \mathcal N_X\cap\ker c_X\cap\Lambda_{X,\mathbb Q}\ne\{0\}.
 \tag{6}
\]

This is also [the cover-invariance theorem in quotient null face](quotient-null-face.md). That note's Proposition 1 proves algebraic boundedness of the entire rational Chern-null sector, using the precise Oguiso–Sakurai classification for a big Chern-null class and the retained fibered boundedness theorem for a nonbig class. Consequently the polynomial orbit theorem puts **all finite free quotients of all such sources** in that globally bounded sector. This conclusion does not need a bound for the degree of the norm class in (3), a bound for the source Picard rank, or a normalization condition on \(G\).

The distinction between boundedness of the underlying varieties and bounded degree of this particular norm remains essential. Equation (6) supplies existence; the classification and fibered theorem supply boundedness by other means.

## Group dichotomy

**Corollary.** If \(\operatorname{Aut}(Y)\) is infinite, then either the polynomial orbit theorem applies to an actual automorphism, or \(Y\) admits an automorphism of positive entropy. In particular, if \(\mathcal N_Y\cap\ker c_Y\) contains no nonzero rational class, every infinite-order automorphism has positive entropy.

Indeed the image in \(\operatorname{GL}(\Lambda_Y)\) is infinite. A torsion subgroup of \(\operatorname{GL}_r(\mathbb Z)\) is finite: its intersection with the torsion-free principal congruence subgroup of level three is trivial, so it injects into \(\operatorname{GL}_r(\mathbb F_3)\). The image therefore contains an infinite-order element, and a lift has infinite order. Its first dynamical degree is either one or greater than one. This argument does not require the whole automorphism group to be finitely generated.

## Positive entropy and the rationality gap

Let \(f\) have \(d_1(f)>1\). Cone Perron–Frobenius supplies a nonzero nef eigenclass \(\alpha_+\) with \(f^*\alpha_+=d_1(f)\alpha_+\). Invariance of the Chern functional and cubic gives

\[
 c_Y(\alpha_+)=0,\qquad \alpha_+^3=0.
 \tag{5}
\]

The same holds for a nef eigenclass \(\alpha_-\) of \((f^{-1})^*\). Finite-group averaging preserves (5)'s Chern vanishing, but does not make an irrational class rational in quotient rank greater than two.

This is a specifically identified open geometric issue. [Oguiso, *Automorphisms of Calabi–Yau threefolds from algebraic dynamics and the second Chern class*, arXiv:2407.17297v1, Question 0.9](https://arxiv.org/pdf/2407.17297), asks whether infinite automorphism group forces a nonzero rational nef Chern-null class. His scope is simply connected projective CY threefolds, a subclass of the present scope. The accepted semiampleness theorem addresses the subsequent production of a contraction, not this rationality step.

The distinction has an actual compact consequence. Oguiso's Theorems 0.5 and 0.7 and Proposition 0.11 identify the two rigid examples \(X_3,X_7\) with birational Chern-null contractions and primitive positive-entropy automorphisms; a universal affirmative rationality answer, together with abundance, would force every simply connected example with a primitive positive-entropy automorphism to be one of these two. Consequently one cannot replace the missing argument by an assertion that positive entropy always produces a fibration of dimension one or two.

## Rational span criterion

**Lemma.** Suppose the Chern-null nef face contains a cone with nonempty relative interior in a nonzero rational linear subspace \(W\subset\Lambda_{Y,\mathbb R}\). Then it contains a nonzero rational class.

**Proof.** Rational points are dense in \(W\), and the specified relative interior is open in \(W\). Choose a nonzero rational point in it. \(\square\)

For positive entropy, the expanding and contracting nef eigenclasses are independent: the eigenvalues of \(f^*\) on them are respectively \(\lambda_+=d_1(f)>1\) and \(\lambda_-^{-1}=d_1(f^{-1})^{-1}<1\). Thus their positive span has relative interior in a two-plane. If that plane is rational, the lemma applies.

One checkable sufficient condition is that the characteristic polynomial of \(f^*\) contains an irreducible reciprocal quadratic factor \(q(t)=t^2-at+1\) with multiplicity one, and that both \(d_1(f)\) and \(d_1(f^{-1})\) equal its root \(\lambda>1\). Then

\[
 W=\ker q(f^*)=\mathbb R\alpha_++\mathbb R\alpha_-
 \tag{7}
\]

is a rational two-plane. The cubic vanishes identically on \(W\): none of the degree-three monomials in eigenvectors with eigenvalues \(\lambda,\lambda^{-1}\) has weight one. The nef class \(\alpha_++\alpha_-\) has nonzero square. Otherwise the Hodge-index form \((u,v)\mapsto Huv\), for an ample \(H\), would vanish identically on their two-dimensional span, contrary to its signature \((1,\rho(Y)-1)\). Every interior rational choice in their positive cone has numerical dimension two, so accepted numerical semiampleness supplies a genus-one fibration on the source. Its arbitrary finite free quotients again belong to the bounded sector of (6).

The general lemma also yields a low-rank consequence with no quadratic-factor assumption. If \(c_Y\not\equiv0\) and \(\rho(Y)\leq3\), two independent Chern-null eigenclasses force \(\rho(Y)=3\) and

\[
 W=\ker c_Y.
\]

This plane is rational. If instead \(c_Y\equiv0\), any ample integral class is already Chern-null. Combining with the polynomial orbit theorem, **infinite automorphism group and source Picard rank at most three imply rational Chern-null existence, and all finite free quotients lie in the globally bounded sector**.

More generally, suppose the automorphism group is infinite but there is no nonzero rational Chern-null nef class. Every infinite-order automorphism then has positive entropy, \(c_Y\ne0\), and \(\rho(Y)\geq4\). Its two independent nef eigenclasses give \(\dim\operatorname{span}(\mathcal N_Y\cap\ker c_Y)\geq2\). There can be no big class in this face: a big nef real class has a finite effective real numerical representative and hence, by [the retained rational-nef decomposition theorem](real-nef-boundary.md), is a positive real combination of rational nef classes; Chern nonnegativity puts every summand in \(\ker c_Y\). Therefore \(\alpha_++\alpha_-\) has cube zero and nonzero square, so numerical dimension two. This is a real class, and no fibration is inferred from it.

## Why a Jordan factor is insufficient

For a positive-entropy matrix \(A=S U\), its commuting semisimple and unipotent factors belong to the algebraic group generated by \(A\), but they need not belong to the actual discrete automorphism image. Positivity is not an algebraic condition on this group; [Lo Bianco, Section 1.1–1.2, printed pp. 472–473](https://www.numdam.org/item/10.24033/bsmf.2790.pdf), makes this distinction before using the Jordan factors for cohomological restrictions.

An eigenvalue of modulus greater than one survives every nonzero power, so powers of a positive-entropy element cannot isolate its unipotent factor. The existence of a nontrivial unipotent radical in an algebraic closure therefore cannot replace the hypothesis of an actual zero-entropy automorphism in the polynomial orbit theorem.

If an actual automorphism realizing a nontrivial virtually unipotent numerical matrix is independently available, the theorem applies to that automorphism. Nothing here supplies such an automorphism from the Jordan decomposition of an unrelated positive-entropy element.

## Rank-four source and rank-three quotient

Put \(V=\Lambda_{Y,\mathbb Q}\), let \(F(v)=v^3\), and write \(c=c_Y\). The following uses only actual automorphism matrices, not equality between the automorphism group and an arithmetic tensor stabilizer.

**Theorem.** Suppose \(\rho(Y)=4\) and \(\operatorname{Aut}(Y)\) is infinite. Either of the following additional conditions forces a nonzero rational nef Chern-null class:

1. The cubic \(F\) is divisible by the nonzero linear form \(c\).
2. There is a finite subgroup \(G\subset\operatorname{Aut}(Y)\) with \(\dim V^G=3\).

In particular, every finite free quotient of Picard rank three of a source of Picard rank four and infinite automorphism group lies in the globally bounded rational Chern-null sector. The first condition puts every finite free quotient of that source in the same sector, in every quotient rank.

**Proof.** If \(c=0\), an integral ample class already suffices, so assume \(c\ne0\). Suppose for a contradiction that the Chern-null nef face

\[
 C_0=\mathcal N_Y\cap\ker c
\]

has no nonzero rational point. The preceding results supply an actual positive-entropy automorphism and two independent classes \(\alpha_+,\alpha_-\in C_0\). Every class of \(C_0\) is nonbig. Set

\[
 U=\ker c,\qquad S=\operatorname{span}_{\mathbb R}C_0.
 \tag{8}
\]

Here \(\dim U=3\). The dimension of \(S\) is at least two; if it were three, \(S=U_{\mathbb R}\) would be rational and the rational-span criterion would contradict the assumption. Thus \(\dim S=2\), and \(S\) is not rational. The cubic vanishes identically on \(S\): it vanishes on \(C_0\), which has nonempty relative interior in \(S\). The nef class \(D=\alpha_++\alpha_-\) has \(D^2H>0\) for every ample \(H\), by the preceding Hodge-index argument.

First suppose \(F|_U=0\). Since \(F,c\) are rational polynomials, write \(F=cQ\) for a rational quadratic form \(Q\), with associated symmetric bilinear form \(B\). For \(u,v\in U\), polarization gives

\[
 Huv=\frac{c(H)}3B(u,v).
 \tag{9}
\]

The Hodge-index form \((u,v)\mapsto Huv\) has signature \((1,3)\), and its restriction to \(U\) contains the positive vector \(D\). Consequently \(B|_U\) is nondegenerate with signature \((1,2)\). Every actual automorphism preserves \(c\) and \(F\), hence preserves \(Q\) and \(U\).

There is a unique rational vector \(e\in V\) with \(c(e)=1\) and \(B(e,U)=0\), because \(B|_U\) is nondegenerate. Every automorphism fixes \(e\). Thus the representation splits rationally as

\[
 V=\mathbb Q e\oplus U,
\]

with the action on \(U\) integral on \(U\cap\Lambda_Y\) and orthogonal for \(B|_U\). A positive-entropy element therefore has eigenvalues \(\lambda,\lambda^{-1},\varepsilon\) on \(U\), with \(\lambda>1\) and \(\varepsilon\in\{1,-1\}\). Its characteristic polynomial on \(U\) is

\[
 (t-\varepsilon)(t^2-at+1),\qquad a\in\mathbb Z.
 \tag{10}
\]

The two nonunit eigenvalues are simple. The nef expanding and contracting eigenclasses span the rational plane \(\ker(A^2-aA+I)\). This contradicts the rational-span criterion. It proves condition 1 and also disposes of this branch under condition 2.

Now assume condition 2 and \(P=F|_U\ne0\). The finite representation of \(G\) on \(V\) has a three-dimensional fixed space and a one-dimensional nontrivial complement. Thus its numerical image is generated by a rational reflection \(\sigma\), and

\[
 V=V^G\oplus L,\qquad \sigma|_{V^G}=1,\qquad \sigma|_L=-1.
 \tag{11}
\]

The rational line \(L\) lies in \(U\), since \(c\) is invariant. The plane \(S\) is \(G\)-invariant because the full face \(C_0\) is invariant. If \(L\not\subset S\), semisimplicity of the involution gives \(S\subset U^G\); both have dimension two, so \(S=U^G\) would be rational. Therefore \(L\subset S\).

Use rational coordinates \((x,y,z)\) on \(U=U^G\oplus L\), with \(z\) along \(L\). The plane \(S\) has an equation \(\ell(x,y)=0\), where \(\ell\) is a real linear form not proportional to a rational form. Reflection invariance gives

\[
 P(x,y,z)=P_3(x,y)+z^2P_1(x,y),
 \tag{12}
\]

where \(P_3,P_1\) are rational homogeneous forms of degrees three and one. Since \(P\) vanishes on \(S\), the form \(\ell\) divides both \(P_3\) and \(P_1\). Irrationality of \(\ell\) forces \(P_1=0\). Hence \(P\) descends to a nonzero rational binary cubic on \(U/L\).

This binary cubic has nonzero discriminant. Indeed it has an irrational linear factor; a repeated irrational factor would bring along all its Galois conjugates with the same multiplicity, exceeding total degree three. A rational binary cubic with a repeated rational factor has only rational linear factors. Both possible repeated-root cases are excluded.

The directional radical

\[
 \operatorname{rad}(P)
 =\{v\in U:\partial_vP\equiv0\}
 \tag{13}
\]

is exactly \(L\). A nonzero directional derivative kernel for a binary cubic would make it depend on a single linear coordinate and therefore have zero discriminant. Thus (13) identifies \(L\) intrinsically from \(F\) and \(c\). Every actual automorphism preserves the filtration

\[
 0\subset L\subset U\subset V.
 \tag{14}
\]

Its action on the lattice line \(L\) is \(\pm1\). Its action on \(U/L\) preserves the binary cubic with three distinct projective roots, so has finite image: projectively it permutes those three roots, and a real scalar preserving a nonzero cubic has cube one and is therefore one. Its action on \(V/U\) is the identity because \(c\) is fixed.

Let \(\Gamma\) be the actual numerical image of \(\operatorname{Aut}(Y)\). It is infinite because the numerical kernel is finite. The finite images on the three graded pieces of (14) give a finite-index infinite subgroup \(\Gamma_0\) acting trivially on all three pieces. Every element of \(\Gamma_0\) is unipotent. Choose a nonidentity element and lift it to an actual automorphism of \(Y\). Its numerical action has infinite order and zero entropy, so the polynomial orbit theorem supplies a nonzero rational class in \(C_0\), the final contradiction.

For a finite free quotient, \(p^*N^1(X)_{\mathbb Q}=V^G\) by norm descent. Thus quotient rank three gives condition 2, and (6) together with the retained rational-null boundedness theorem proves the stated consequence. \(\square\)

The reflection step in (12) is necessary to the proof as written. Merely observing that all Galois conjugates of the plane \(S\) contain \(L\) would not exclude an additional rational linear factor of the ternary cubic that does not contain \(L\). Reflection invariance removes that extra possibility by forcing \(P_1=0\).

## Finite action on a residual rank-four source

**Corollary.** Suppose \(\rho(Y)=4\), \(\operatorname{Aut}(Y)\) is infinite, and \(C_0(Y)\) has no nonzero rational point. Then every finite subgroup of \(\operatorname{Aut}(Y)\) acts trivially on \(N^1(Y)\).

**Proof.** Let \(G\) be finite. Its invariant divisor space contains an ample class, and \(c\) is positive on that class, so \(c|_{V^G}\ne0\). Averaging any nonzero real class of \(C_0(Y)\) gives a nonzero invariant nef Chern-null class. If \(\dim V^G\leq2\), its existence forces \(\dim V^G=2\), and it spans the rational one-dimensional kernel of \(c|_{V^G}\). This contradicts the absence of rational points in \(C_0(Y)\). The rank-three case is excluded by the preceding theorem. Thus \(\dim V^G=4\), proving the claim. \(\square\)

This yields an explicit selector for every finite free quotient of such a source. Choose an integral ample \(H\) on \(Y\), put \(n=|G|\), and let \(P=\operatorname{Nm}_{Y/X}(H)\). Numerical triviality gives

\[
 p^*P\equiv nH,\qquad P\text{ ample},\qquad P^3=n^2H^3.
 \tag{15}
\]

For an algebraically bounded family of sources, choose the standard finite-type polarized presentations with \(H^3\leq A\). The [retained uniform finite-group-order bound](finite-cover-descent.md) gives \(n\leq N\). Therefore (15) supplies \(P^3\leq N^2A\), and the retained bounded-polarization criterion bounds all these quotient varieties. The source's real null face need not be made rational in this residual branch.

Combining with the globally bounded rational-null sector gives: **all finite free quotients of an algebraically bounded collection of Picard-rank-four sources with infinite automorphism group are algebraically bounded, in every quotient rank**. The proof divides according to rational-null existence; it does not assume a bounded degree for an arbitrary orbit average or an arithmetic description of the actual automorphism group.

## Status

The polynomial orbit theorem, arbitrary free-group norm descent, rational-span criterion, source-rank-at-most-three consequence, and rank-four-source/rank-three-quotient theorem are proved above. The residual rank-four corollary gives an explicit bounded norm selector, settling every finite free quotient of bounded rank-four sources with infinite automorphism group. The universal rationality issue remains: an irrational source null face is not excluded in rank four, although its finite actions must be numerically trivial. In higher rank the unresolved branch has only positive-entropy infinite-order automorphisms and a real Chern-null nef face containing a numerical-dimension-two class but no known rational point. No solution of Oguiso's Question 0.9 or actual CY counterexample is claimed.
