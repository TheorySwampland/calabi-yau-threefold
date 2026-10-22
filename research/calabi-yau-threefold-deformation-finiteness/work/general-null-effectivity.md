# Effectivity from mass in a nef null class

Date: 2026-10-22. Status: derived general theorem and an actual counterexample to an auxiliary limit implication. The curve-fibration conclusion uses the accepted numerical-semiampleness input. Independent review remains pending; the original deformation-finiteness question is unresolved.

## Result

Let \(X\) belong to the exact strict Calabi–Yau class \(\mathcal C\), and let \(0\ne\alpha\in N^1(X)_{\mathbb R}\) be nef with \(\alpha^2=0\). The following conditions are equivalent:

1. The ray \(\mathbb R_{>0}\alpha\) contains a rational class.
2. \(\alpha\) has an effective real-divisor representative.
3. \(\alpha-E\) is pseudoeffective for some nonzero effective real divisor \(E\).
4. Some closed positive current in \(\alpha\) has a positive Lelong number at some point of \(X\).

When they hold, \(\alpha\) is a positive real multiple of a semiample rational class giving a fibration onto a curve. Thus a positive Lelong number, including one initially supported only at a point, supplies a genuine effectivity bridge in numerical dimension one.

An irrational ray of this kind is instead extremal in the pseudoeffective cone. Every positive current in it has zero Lelong number everywhere. Any sequence of effective real divisors converging to it loses all mass carried by prime components of any fixed bounded degree.

Bounded integral volume and Chern data do not force the bridge: the last section constructs, on one actual smooth strict Calabi–Yau threefold, primitive ample integral classes \(A_n\) with constant \(A_n^3\) and \(c_2A_n\), whose normalized limit is an irrational square-zero nef class. This example is fibered and represents only one isomorphism class; its role is to disprove the blanket assertion that such numerical bounds make the limiting class effective.

## A domination lemma

The following argument works on any smooth projective threefold \(Z\); it does not require \(K_Z\equiv0\).

**Lemma.** Suppose \(0\ne\alpha\in N^1(Z)_{\mathbb R}\) is nef and \(\alpha^2=0\). If \(E\ge0\) is a nonzero real divisor and \(\alpha-E\) is pseudoeffective, then \(\alpha\) is numerically equivalent to an effective real divisor.

**Proof.** Fix an ample integral divisor \(H\). The Hodge-index form

\[
q_H(u,v)=H\cdot u\cdot v
\tag{1}
\]

has signature \((1,\rho(Z)-1)\). The vector \(\alpha\) is nonzero and isotropic for this form, and \(H^2\alpha>0\).

Take the divisorial Zariski decomposition

\[
\alpha-[E]=P+[N],
\qquad P\in\overline{\operatorname{Mov}}(Z),\quad N\ge0.
\tag{2}
\]

The negative part has finite support. The positive part is modified nef, which for projective divisor classes means membership in the closed movable cone. These are the properties of [Boucksom, Divisorial Zariski decompositions on compact complex manifolds, Proposition 3.8 and Theorem 3.12](https://www.numdam.org/article/ASENS_2004_4_37_1_45_0.pdf).

Nefness of \(\alpha\) gives

\[
q_H(\alpha,P)\ge0,
\quad q_H(\alpha,[E])\ge0,
\quad q_H(\alpha,[N])\ge0.
\]

Their sum is \(q_H(\alpha,\alpha)=0\), so all three vanish. Also

\[
q_H(P,P)=HP^2\ge0.
\tag{3}
\]

To see (3), first take a movable rational divisor: two sufficiently general members of a movable linear system have no common divisorial component, so their intersection has nonnegative ample degree. Pass to real classes and the closure by continuity.

The restriction of a Lorentz-signature form to \(\alpha^\perp\) is negative semidefinite with radical exactly \(\mathbb R\alpha\). Equations (2)–(3) therefore force \(P=t\alpha\). Since \(P\) is pseudoeffective, \(t\ge0\). Intersecting

\[
(1-t)\alpha=[E]+[N]
\tag{4}
\]

with \(H^2\) gives \(t<1\), because \(E\ne0\). Equation (4) is the required effective representative. \(\square\)

The use of \(\alpha^2=0\) is essential to this proof: it supplies an isotropic vector for the nondegenerate form (1). For a general nef cube-zero class of numerical dimension two, \(q_H(\alpha,\alpha)>0\), and this argument does not force \(P\) onto the same ray.

## Effective square-zero rays are rational

This fact also holds on an arbitrary smooth projective threefold.

**Lemma.** If \(\alpha\ne0\) is nef, \(\alpha^2=0\), and \(\alpha\equiv\sum_{i=1}^r a_iE_i\) with \(a_i>0\) and integral prime divisors \(E_i\), then \(\mathbb R\alpha\) is a rational line.

**Proof.** For the form (1), nefness gives \(q_H(\alpha,E_i)\ge0\). Their positive weighted sum is \(q_H(\alpha,\alpha)=0\), so each pairing is zero. Therefore the rational subspace

\[
V=\operatorname{span}_{\mathbb Q}\{[E_1],\ldots,[E_r]\}
\tag{5}
\]

satisfies \(V_{\mathbb R}\subset\alpha^\perp\) and contains \(\alpha\). The form \(q_H|_{V}\) is rational and negative semidefinite, with radical exactly \(\mathbb R\alpha\). Its one-dimensional kernel is consequently defined over \(\mathbb Q\). \(\square\)

This avoids any assumption about rational coefficients in the original effective representative. The rationality comes from the finite rational span and the Hodge-index radical.

## A point Lelong number is sufficient

Suppose now that \(T\) is a closed positive current in the class \(\alpha\), and that \(\nu(T,x)>0\) at a point \(x\in X\). Blow up \(x\):

\[
\pi:\widetilde X\longrightarrow X,
\qquad E_x=\pi^{-1}(x).
\]

The pullback current is positive and has generic Lelong number at least \(\nu(T,x)\) along \(E_x\). One can see the inequality from a local plurisubharmonic potential: for every \(0<c<\nu(T,x)\), its logarithmic growth bound pulls back to \(c\log|t|+O(1)\) in a generic blowup chart. The Siu decomposition therefore gives

\[
\pi^*\alpha-c[E_x]\in\overline{\operatorname{Eff}}(\widetilde X)
\qquad(0<c<\nu(T,x)).
\tag{6}
\]

Pullback preserves nefness and the equality \(\alpha^2=0\). Apply the domination lemma on \(\widetilde X\). It gives an effective real representative of \(\pi^*\alpha\); pushing that divisor forward gives an effective real representative of \(\alpha\). The pullback and Siu-decomposition facts used here are recalled in [Boucksom, §2.2](https://www.numdam.org/article/ASENS_2004_4_37_1_45_0.pdf).

This proves condition 4 implies condition 2. The domination lemma proves 3 implies 2, and the rationality lemma proves 2 implies 1. Conversely, on \(X\in\mathcal C\), condition 1 supplies a nonzero rational nef divisor \(L\) proportional to \(\alpha\). The accepted numerical-semiampleness theorem and \(\operatorname{Pic}^0(X)=0\) make \(L\) semiample. A nonzero effective multiple of \(L\) proves both conditions 3 and 4. Since \(L^2=0\), its morphism has one-dimensional base. This proves the equivalence stated at the beginning.

In particular, positive Lelong mass at a point is useful here even though a point blowup is not \(K\)-trivial. The argument applies the elementary domination lemma on the blowup, then pushes effectivity back before invoking semiampleness. It does not apply the accepted adjoint theorem to a Seshadri divisor on the blowup, so the [canonical-discrepancy obstruction](general-nef-threshold.md#canonical-discrepancy-on-a-blowup) is not bypassed or contradicted.

The same argument applies to positive generic Lelong number along a divisor on any projective birational model. Thus an irrational square-zero nef ray has no such positive divisorial valuation for any positive current representing it.

## Extremality and mass escape

**Proposition.** An irrational nef square-zero ray on a smooth projective threefold is extremal in the pseudoeffective cone.

**Proof.** Let \(\alpha=\beta+\gamma\), with \(\beta,\gamma\) pseudoeffective. If the negative part of either divisorial Zariski decomposition is nonzero, it is an effective divisor dominated by \(\alpha\). The two lemmas would make \(\alpha\) rational, a contradiction. Thus both \(\beta,\gamma\) lie in the closed movable cone. Nefness of \(\alpha\) and \(q_H(\alpha,\alpha)=0\) give \(q_H(\alpha,\beta)=q_H(\alpha,\gamma)=0\). Their nonnegative squares and the Lorentz argument force them both to be nonnegative multiples of \(\alpha\). \(\square\)

There is a sequence version which does not assume the divisors have fixed support.

**Theorem.** Fix a very ample \(H\) and an irrational nef square-zero class \(\alpha\) normalized by \(H^2\alpha=1\). Let \(F_n\ge0\) be finite real divisors with \([F_n]\to\alpha\). For every fixed \(B>0\), let \(F_{n,\le B}\) be the sum of those prime components \(S\) of \(F_n\) for which \(H^2S\le B\), with their original coefficients. Then

\[
H^2F_{n,\le B}\longrightarrow0.
\tag{7}
\]

**Proof.** Prime divisors of bounded \(H\)-degree have only finitely many numerical classes: the finitely many relevant projective Chow varieties have finitely many connected components, and the numerical class is constant in a connected family of cycles. Choose prime representatives \(S_1,\ldots,S_s\) of these classes.

The classes of \(F_{n,\le B}\) belong to the finite cone generated by the \([S_i]\). Their total \(H^2\)-mass is bounded, so their nonnegative coefficients can be passed to a convergent subsequence. If (7) failed, the limit would be a nonzero effective real class \(E\). The complementary classes \([F_n-F_{n,\le B}]\) are pseudoeffective, hence their limit \(\alpha-E\) is pseudoeffective. The domination and rationality lemmas give a contradiction. \(\square\)

In particular, a fixed positive fraction of normalized effective mass in bounded-degree prime components is enough to force a rational semiample ray defining a fibration onto a curve. To prove effectivity of an actual irrational candidate, one would have to establish precisely such an impossible concentration, a positive Lelong number, or another condition implying domination.

For an escaping integral nef sequence \(A_n\), normalize by \(t_n=H^2A_n\to\infty\). If \(A_n/t_n\to\alpha\) and \(A_n^3\) and \(c_2A_n\) stay bounded, then

\[
\alpha^3=0,\qquad c_2\alpha=0.
\tag{8}
\]

These equations do not establish \(\alpha^2=0\); that is an additional hypothesis for the results above. Even when it holds, (8) gives no positive Lelong mass or bounded-degree component mass. The following example shows that this last distinction occurs in the exact geometric class of the problem.

## An actual bounded sequence with a noneffective limit

Let \(E=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\), where \(\zeta^3=1\) and \(\zeta\ne1\), and put

\[
Q=E^3/\langle\zeta I\rangle.
\]

Let \(p:X\to Q\) be the blowup of its twenty-seven singular points of type \(\tfrac13(1,1,1)\). This is the smooth projective crepant Calabi–Yau threefold in [Oguiso–Truong, Explicit Examples of Rational and Calabi–Yau Threefolds with Primitive Automorphisms of Positive Entropy, §1.3](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220112.pdf). Its lower \(\mathcal O\)-cohomology vanishes: the scalar order-three action has no invariants on \(H^{0,1}(E^3)\) or \(H^{0,2}(E^3)\). Thus \(X\in\mathcal C\).

Choose the explicit symmetric integral matrix

\[
G=\begin{pmatrix}2&1&0\\1&1&0\\0&0&1\end{pmatrix}\in\operatorname{SL}_3(\mathbb Z).
\tag{9}
\]

It acts on \(E^3\), commutes with \(\zeta I\), and induces an automorphism \(g\) of \(X\). The lifting of every element of \(\operatorname{GL}_3(\mathbb Z[\zeta])\) to this resolution is explained in §4, printed p. 380, of the same source. The eigenvalues of (9) are

\[
\lambda=\frac{3+\sqrt5}{2},\qquad1,\qquad\lambda^{-1}.
\tag{10}
\]

Let \(\Theta\) be the product polarization on \(E^3\). A positive multiple descends to an ample Cartier divisor \(B\) on \(Q\). If \(E_1,\ldots,E_{27}\) are the exceptional planes, then for sufficiently large \(m\),

\[
A=mp^*B-\sum_{i=1}^{27}E_i
\tag{11}
\]

is ample. The sum of the exceptional planes is \(g\)-invariant. Divide the free integral class of \(A\) by its maximal positive integral divisor, if necessary, and choose a line-bundle lift; numerical ampleness makes this a primitive ample integral class. This replacement only rescales the following limit by a fixed positive factor.

Set \(A_n=g^{n*}A\). These classes remain primitive, integral and ample, and

\[
A_n^3=A^3,
\qquad c_2(X)\cdot A_n=c_2(X)\cdot A.
\tag{12}
\]

On the abelian cover, the product polarization is represented by the identity Hermitian matrix. The classes \(\lambda^{-2n}G^{n*}\Theta\) therefore converge to a positive multiple of the rank-one semipositive form

\[
\frac{i}{2}\,\theta\wedge\overline\theta,
\qquad\theta=v_1dz_1+v_2dz_2,
\tag{13}
\]

where \((v_1,v_2,0)\) is an expanding eigenvector of \(G\). The normalized exceptional term in (11) tends to zero. Consequently

\[
\lambda^{-2n}A_n\longrightarrow\alpha\ne0
\tag{14}
\]

for a nef class \(\alpha\) on \(X\). The rank-one form has square zero. This equality descends numerically to \(Q\) and then pulls back to \(X\): its square pairs trivially with pullbacks of divisors from \(Q\), and the pullback class restricts trivially to every exceptional plane. Since \(Q\) is \(\mathbb Q\)-factorial, these classes span \(N^1(X)_{\mathbb R}\), so

\[
\alpha^2=0.
\tag{15}
\]

Moreover \(g^*\alpha=\lambda^2\alpha\), where \(\lambda^2=(7+3\sqrt5)/2\) is irrational. A rational eigenline of an integral matrix has a rational eigenvalue. Therefore \(\mathbb R\alpha\) is irrational. The rationality lemma proves that \(\alpha\) is not effective as a real divisor. Chern invariance gives \(c_2\alpha=0\), also directly from (12)–(14).

Taking any fixed very ample \(H\) and renormalizing (14) by \(H^2A_n\) gives exactly the normalization in (7)–(8). Effective divisors can be chosen in a fixed sufficiently positive multiple of every \(A_n\), since all \(A_n\) are automorphic transforms of one ample divisor. Hence the example includes actual effective approximants, not merely abstract lattice vectors.

The quotient projection to its third elliptic factor descends to a morphism \(Q\to E/\langle\zeta\rangle\simeq\mathbb P^1\), and composing with \(p\) shows that \(X\) is already fibered. Thus this is not a counterexample to finiteness, nor to a theorem which would use essential extra geometry specific to nonfibered members. It shows that constant primitive volume, constant Chern pairing, a fixed smooth threefold, and actual effective approximants are jointly insufficient to force the particular null limit to become effective.

The irrational direction in (13) also explains why identifying a local complex foliation alone is insufficient: on the abelian cover its kernel is an irrational linear foliation, rather than the fibers of a morphism determined by that class. The threefold has other rational fibration classes, which the limiting procedure need not select.

## Remaining bridge

For numerical dimension one, the task has been sharpened from producing a complete effective representative to producing any positive Lelong number, even at one point or on one birational model. Equivalently, retaining a nonzero amount of bounded-degree divisorial mass in normalized effective approximants would suffice. None of the numerical bounds in (8) supplies such mass; the actual example shows why an unrestricted assertion would be false.

The subsequent [surface-restriction theorem](general-null-envelope-geometry.md) resolves the positive-Chern branch for real nef \(\alpha\) with \(\alpha^2=0\): its ray is rational and gives a K3 fibration under accepted semiampleness, hence an effective representative with positive divisorial Lelong number. This is a separate argument; results quoted for positive Chern pairing in [Liu–Svaldi, §2.2](https://arxiv.org/html/2010.12233#S2.SS2) assume a nef Cartier divisor and do not alone apply to irrational real rays. The Chern-zero example above and numerical dimension two remain outside that new theorem. No uniform minimum-volume bound has been established.
