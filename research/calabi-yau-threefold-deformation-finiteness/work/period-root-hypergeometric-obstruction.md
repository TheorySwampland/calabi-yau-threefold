# The mixed root has no quadratic hypergeometric descent

Date: 2026-10-14. The integral four-point root in [the two-transvection construction](period-root-two-transvection.md) is not the degree-two pullback of an irreducible rank-four regular hypergeometric local system, even after changing the marking. A trace calculation proves this without using a Hodge realization. Its rigidity index also excludes obtaining it from a rigid system by middle convolutions and rank-one twists alone.

## Local type

Write the root tuple as \((Q,A,B,P)\), with product one. Its local Jordan forms over \(\mathbf C\) are

\[
\begin{aligned}
Q&: J_2(1)\oplus e^{\pi i/3}\oplus e^{-\pi i/3},\\
A,B&: J_2(1)\oplus1\oplus1,\\
P&: J_2(1)\oplus i\oplus(-i).
\end{aligned}
\tag{1}
\]

The tuple is absolutely irreducible and integral symplectic, as established in the root construction. In particular, the trace of every fundamental-group word is integral. This property survives arbitrary marking changes and simultaneous conjugation over \(\mathbf C\).

## The only possible quadratic covering pattern

An irreducible rank-four regular hypergeometric local system has regular local monodromies at \(0,\infty\), meaning one Jordan block per eigenvalue, and a pseudoreflection at \(1\). These local descriptions and rigidity are recorded in [Fedorov, Proposition 2.1 and Proposition 2.4](https://arxiv.org/pdf/1505.01704).

Neither a regular rank-four matrix nor its square can be a conifold of type \(J_2(1)\oplus1\oplus1\). For the square, all eigenvalues of the original matrix would have to be \(1\) or \(-1\). Squaring preserves the Jordan-block sizes of an invertible matrix in characteristic zero, so three blocks would be required, contradicting regularity with only two possible eigenvalues.

Consequently both conifolds in (1) would have to lie over the pseudoreflection point, unramified. The parent pseudoreflection must itself be a conifold. The two other hypergeometric singularities cannot disappear under a quadratic pullback: a regular rank-four matrix cannot have square equal to the identity, because this would make it semisimple with at most two distinct eigenvalues.

To obtain exactly the four nontrivial punctures in (1), the covering must therefore be branched over the two regular singularities and nowhere else. After choosing the corresponding parent generators, its monodromy has a triple

\[
(H,C,K),\qquad HCK=I,
\tag{2}
\]

whose index-two restriction has generators

\[
H^2,\qquad H^{-1}CH,\qquad C,
\tag{3}
\]

and fourth peripheral monodromy \(K^2\), up to the usual simultaneous conjugation and choices of arcs. The squares \(H^2,K^2\) must have the two mixed types in (1), in either order.

## Symplectic descent

The parent triple in (2) must preserve the symplectic form, even if this was not assumed initially.

Indeed, the index-two subgroup is the irreducible symplectic root representation. Its invariant alternating form \(S\) is unique up to a scalar, by Schur's lemma. Since \(H\) normalizes that subgroup,

\[
H^tSH=\eta S,\qquad \eta^2=1.
\tag{4}
\]

The generalized eigenvalue-one space \(W\) of \(H^2\) is a nondegenerate symplectic plane. It has a single length-two unipotent Jordan block. The matrix \(H\) preserves \(W\), commutes with \(H^2|_W\), and is a square root of it. Thus its repeated eigenvalue on \(W\) is \(1\) or \(-1\), and \(\det(H|_W)=1\). On a two-dimensional alternating space the similitude multiplier is the determinant, so \(\eta=1\). Hence \(H\), and then \(C,K\), are symplectic.

## An irrational word trace

For any symplectic triple (2) with \(C\) a nontrivial transvection,

\[
\boxed{
\operatorname{tr}(H^{-1}CHC)
=4-\bigl(\operatorname{tr}K-\operatorname{tr}H\bigr)^2.}
\tag{5}
\]

To prove this, write \(C=I+v\ell\), where \(\ell(u)=c\,S(v,u)\) for a nonzero scalar \(c\). Put \(m=\ell(Hv)\). The rank-one trace formula gives

\[
m=\operatorname{tr}(HC)-\operatorname{tr}H
=\operatorname{tr}K-\operatorname{tr}H.
\]

Here \(\operatorname{tr}K^{-1}=\operatorname{tr}K\) because \(K\) is symplectic. The same symplectic identity gives \(\ell(H^{-1}v)=-m\). Expanding \(H^{-1}CHC\), its two linear terms have trace zero and its quadratic term has trace \(-m^2\), proving (5).

Assume \(H^2\) has the mixed order-six type and \(K^2\) the mixed order-four type. The repeated eigenvalues of the square roots on the unipotent planes are signs. On the complementary symplectic planes, the identity

\[
\operatorname{tr}(M^2)=\operatorname{tr}(M)^2-2
\]

gives traces \(\pm\sqrt3\) and \(\pm\sqrt2\), respectively. Therefore

\[
\operatorname{tr}H=2\varepsilon+\eta\sqrt3,\qquad
\operatorname{tr}K=2\delta+\theta\sqrt2,
\qquad \varepsilon,\eta,\delta,\theta\in\{1,-1\}.
\tag{6}
\]

Set \(c=2(\delta-\varepsilon)\in\{-4,0,4\}\). The square in (5) is

\[
\bigl(c+\theta\sqrt2-\eta\sqrt3\bigr)^2
=c^2+5+2c\theta\sqrt2-2c\eta\sqrt3-2\eta\theta\sqrt6.
\tag{7}
\]

The coefficient of \(\sqrt6\) is nonzero. Since \(1,\sqrt2,\sqrt3,\sqrt6\) are linearly independent over \(\mathbf Q\), (7) is irrational for every sign choice. Swapping the two mixed punctures gives the same conclusion.

But (3) places the word \(H^{-1}CHC\) inside the pullback group. Its irrational trace contradicts the integral-word-trace property of the root tuple. This proves the quadratic-pullback obstruction for every marking, rather than only for the displayed pair \(A,B\).

## Rigidity index

The vanishing of \(H^1_{\mathrm{par}}(V)\) for the standard rank-four local system does not make this root a rigid local system. Rigidity is measured by the endomorphism local system.

The \(\mathrm{GL}_4\) centralizer dimensions of the local matrices in (1) are

\[
(4,10,10,4).
\tag{8}
\]

For either mixed matrix, the \(J_2(1)\) block contributes two and the two distinct eigenlines contribute one each. For a conifold, the partition \((2,1,1)\) has transpose \((3,1)\), giving centralizer dimension \(3^2+1^2=10\).

The parabolic Euler formula therefore gives

\[
\operatorname{rig}(V)
=(2-4)\,4^2+(4+10+10+4)=-4,
\tag{9}
\]

and irreducibility gives

\[
\dim H^1_{\mathrm{par}}(\operatorname{End}V)
=2-\operatorname{rig}(V)=6.
\tag{10}
\]

Middle convolution preserves the rigidity index in its usual irreducible domain; see [Dettweiler–Reiter, introduction to *Painlevé equations and the middle convolution*](https://arxiv.org/pdf/math/0605384). Rank-one twists leave \(\operatorname{End}V\) unchanged. Thus no sequence of those operations alone can take a rigid hypergeometric system, whose index is two, to this root. Pullback can change the index, which is why the separate quadratic trace argument was necessary.

These are obstructions to two proposed constructions. They neither classify higher-degree pullbacks nor address constructions that combine such pullbacks with middle convolution.
