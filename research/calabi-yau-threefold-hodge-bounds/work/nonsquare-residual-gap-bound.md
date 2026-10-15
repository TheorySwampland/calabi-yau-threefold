# Nonsquare residual gap bound

Status: 2026-10-16. New deduction pending separate independent review.

## Result

Let \(X=D_k(\varphi)\subset\mathbf P^N\) be the entire smooth connected expected-rank locus of an ordinary bundle map \(\varphi:E\to F\). Suppose \(X\) is a simply connected strict Calabi–Yau threefold, the embedding is nondegenerate, and

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad H=\mathcal O_X(1).
\]

Write the residual ranks as

\[
a=\operatorname{rk}E-k,\qquad
b=\operatorname{rk}F-k=a+t,\qquad t\geq3.
\]

Then

\[
\boxed{a\leq4(t-1).}
\tag{1}
\]

In particular, each fixed residual rank difference has bounded residual ranks. If the embedding is also linearly normal, Riemann–Roch supplies a degree bound for each fixed difference, hence bounded embedded families in that class.

The proof does not assume that either ambient bundle splits, that its homomorphism bundle is globally generated, or that the reduced tensor quotient is itself a normal bundle. Linear normality is needed only for the final degree consequence.

## Actual tensor and ambient class

Smoothness of the entire expected-rank locus gives constant rank \(k\) along \(X\). Put

\[
K=\ker(E|_X\to F|_X),\qquad
C=\operatorname{coker}(E|_X\to F|_X),
\]

and normalize the factors by

\[
U=K^*,\qquad V=C(-H).
\]

Thus

\[
G=N_{X/\mathbf P^N}(-1)=U\otimes V,
\qquad \operatorname{rk}U=a,\quad\operatorname{rk}V=b.
\tag{2}
\]

The normal and Euler sequences give

\[
G\text{ globally generated},\qquad
c_1(G)=4H,\qquad H^0(G^*)=0.
\tag{3}
\]

The original presentation supplies an integral ambient \(K\)-class

\[
\mathcal A=[F]-[E]\in K^0(\mathbf P^N)
\]

with the restriction identity

\[
[\mathcal A]|_X=[V(H)]-[U^*].
\tag{4}
\]

This identity is retained from the original presentation. It is stronger than merely having an abstract globally generated tensor product with first Chern class \(4H\).

Since \(t\geq3\), a general section of \(G=\operatorname{Hom}(U^*,V)\) gives an everywhere-injective bundle map \(U^*\to V\). Its first rank-drop stratum has expected codimension \(t+1\geq4\), so global generation excludes that stratum on the threefold. Denote its locally free rank-\(t\) quotient by \(Q\). Then

\[
[Q]=[V]-[U^*],\qquad
0\longrightarrow\operatorname{End}(U)
\longrightarrow G
\longrightarrow G'=U\otimes Q
\longrightarrow0.
\tag{5}
\]

In particular, \(G'\) is globally generated, \(c_1(G')=4H\), and \(H^0(G'^*)=0\). The accepted [conormal propagation theorem](tensor-normal-harder-narasimhan-bound.md) additionally gives

\[
H^1(G'^*(-H))=0.
\tag{6}
\]

Its initial input \(H^1(N^*)=0\) follows from the conormal sequence and the nonzero class \(c_1(H)\); the slope-width estimate needed to pass through (5) applies because \(b\geq4\).

## Integral quotient discriminant

Write

\[
c_1(\mathcal A)=A_1H,\qquad
c_2(\mathcal A)=A_2H^2,\qquad
c_1(V)=vH,
\]

where \(A_1,A_2,v\) are integers. From (4)–(5),

\[
[\mathcal A]|_X-[Q]=[V(H)]-[V].
\]

The first two character identities are therefore

\[
c_1(Q)=(A_1-b)H,
\]

\[
\operatorname{ch}_2(Q)
=\operatorname{ch}_2(\mathcal A)|_X
-\left(v+\frac b2\right)H^2.
\]

Consequently

\[
\boxed{
c_2(Q)=
\left(A_2-A_1b+\frac{b(b+1)}2+v\right)H^2.
}
\tag{7}
\]

Thus the discriminant is an integral multiple of \(H^2\):

\[
\Delta(Q)=2t\,c_2(Q)-(t-1)c_1(Q)^2=\delta H^2,
\qquad \delta\in\mathbf Z.
\tag{8}
\]

No integrality assertion about \(c_2(U)/H^2\) is used in (7).

## Flat quotient threshold

Let \(d=H^3>0\). Apply the determinant-normalized factor estimate from [the primitive flat-factor argument](nonsquare-primitive-flat-factor-bound.md) to the actual globally generated tensor product \(G'=U\otimes Q\). If

\[
Q_0=Q\otimes(\det Q)^{-1/t},
\qquad \tau=\frac4{at},
\]

then the rationally twisted bundle \(Q_0(\tau H)\) is nef. Its degree-two Schur inequalities give

\[
\left|\frac{\operatorname{ch}_2(Q_0)H}{d}\right|
\leq\frac8{a^2}\left(1+\frac1t\right).
\]

Combining this with (8) gives

\[
\boxed{|\delta|\leq\frac{16(t+1)}{a^2}.}
\tag{9}
\]

The same primitive slope-lattice argument gives \(H\)-slope-semistability of \(Q\) whenever

\[
a>4(t-1).
\tag{10}
\]

For clarity, if a last destabilizing quotient has rank \(r\leq t-1\), the difference between its slope and \(\mu_H(Q)\) is at most \(-d/(tr)\), whereas normalized nefness bounds that difference below by \(-4d/(at)\). These estimates contradict (10).

Suppose (10) holds. Since \(t\geq3\),

\[
a^2>16(t-1)^2\geq16(t+1).
\]

Equations (8)–(9) force \(\delta=0\). Semistability and vanishing discriminant make \(\operatorname{End}(Q)\) numerically flat, by the equality theorem used in the linked primitive flat-factor argument. Simple connectivity and \(H^1(\mathcal O_X)=0\) then give

\[
Q\simeq L^{\oplus t}
\tag{11}
\]

for a line bundle \(L\) on \(X\).

Set \(W=U\otimes L\). Equation (5) gives \(G'=W^{\oplus t}\), so

\[
t\,c_1(W)=4H.
\]

Because \(H\) generates the Picard group, \(t\mid4\). Under \(t\geq3\), the only remaining possibility is

\[
t=4,\qquad c_1(W)=H.
\tag{12}
\]

We exclude this case next.

## The rank-four quotient

Write \(L=\mathcal O_X(lH)\) and \(c_1(U)=sH\). By (11), the \(K\)-class identity (4) becomes

\[
[\mathcal A]|_X
=[U^*(H)]-[U^*]+4[\mathcal O_X((l+1)H)].
\tag{13}
\]

An integral \(K\)-class on projective space satisfies

\[
\operatorname{ch}_3(\mathcal A)
-\frac16H^2\operatorname{ch}_1(\mathcal A)
\in\mathbf ZH^3.
\tag{14}
\]

Indeed, integral \(K\)-theory is generated by line-bundle twists, and \(j^3-j\) is divisible by six for every integer \(j\).

Taking the degree-three part of (13) and using (14) gives

\[
\frac{\operatorname{ch}_2(U)H}{d}-\frac s2
+\frac23\bigl((l+1)^3-(l+1)\bigr)\in\mathbf Z.
\]

The last term is an integer. Hence

\[
\frac{c_2(U)H}{d}\in\mathbf Z.
\]

Twisting by \(L\) changes this ratio by an integer, so

\[
\ell:=\frac{c_2(W)H}{d}\in\mathbf Z.
\tag{15}
\]

This top-degree pairing is all the argument needs; no extension of \(U\) to projective space is asserted.

The bundle \(W\) is globally generated, has determinant \(\mathcal O_X(H)\), and satisfies

\[
H^0(W^*)=0,\qquad H^1(W^*(-H))=0
\tag{16}
\]

by (5)–(6). Positivity of \(c_2(W)\) and \(c_1(W)^2-c_2(W)\), paired with \(H\), gives

\[
0\leq\ell\leq1.
\]

Thus \(\ell=0\) or \(\ell=1\).

If \(\ell=0\), then \(a-1\) general sections of \(W\) are everywhere independent: their codimension-two degeneracy cycle has \(H\)-degree \(c_2(W)H=0\). They yield

\[
0\longrightarrow\mathcal O_X^{a-1}
\longrightarrow W
\longrightarrow\mathcal O_X(H)
\longrightarrow0.
\]

This sequence splits because \(H^1(\mathcal O_X(-H))=0\). Since (10) and \(t=4\) give \(a>12\), the splitting contradicts \(H^0(W^*)=0\).

If \(\ell=1\), then \(a+1\) general sections generate \(W\) everywhere. Indeed, their failure-of-surjectivity cycle has expected codimension two and class

\[
c_2(-W^*)=c_1(W)^2-c_2(W),
\]

whose \(H\)-degree is zero; global generation and transversality exclude any nonempty failure locus. The kernel is therefore a line bundle, and its determinant gives

\[
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X^{a+1}
\longrightarrow W
\longrightarrow0.
\tag{17}
\]

Dualizing and twisting by \(-H\) gives

\[
0\longrightarrow W^*(-H)
\longrightarrow\mathcal O_X(-H)^{a+1}
\longrightarrow\mathcal O_X
\longrightarrow0.
\]

Since \(H^0(\mathcal O_X(-H))=H^1(\mathcal O_X(-H))=0\), this forces

\[
H^1(W^*(-H))\simeq\mathbf C,
\]

contrary to (16). Both possibilities are excluded. Assumption (10) is impossible, proving (1).

## Quadratic gap for growing ranks

The integral quotient discriminant gives a further restriction without assuming semistability of \(Q\). Suppose \(\delta=0\) in (8), and write

\[
c_1(Q)=sH,\qquad c_2(Q)=\ell H^2,\qquad s,\ell\in\mathbf Z.
\]

Then

\[
2t\ell=(t-1)s^2,
\]

so \(t\mid s^2\). On the other hand, if \(c_1(U)=uH\), then \(c_1(U\otimes Q)=4H\) gives

\[
as+tu=4.
\]

Thus \(g=\gcd(t,s)\) divides four. Writing \(t=gt_0\), \(s=gs_0\), with \(\gcd(t_0,s_0)=1\), the divisibility \(t\mid s^2\) forces \(t_0\mid g\). Consequently \(t\mid g^2\), and hence \(t\mid16\).

The value \(t=16\) is impossible. In that case \(g\mid4\) and \(16\mid s^2\) force \(v_2(s)=2\); but \(32\nmid15s^2\), contrary to the displayed discriminant equation. Therefore

\[
t\geq3,\quad \delta=0
\quad\Longrightarrow\quad t\in\{4,8\}.
\tag{18}
\]

The already proved bound (1) then gives \(a\leq28\). For \(a\geq29\), therefore, \(\delta\ne0\). Its integrality and (9) yield

\[
\boxed{a\geq29\quad\Longrightarrow\quad a^2\leq16(t+1).}
\tag{19}
\]

Thus any sequence in this presentation class with growing smaller residual rank has rank difference at least \(a^2/16-1\). This consequence uses the actual quotient (5) and its ambiently forced Chern integrality; it is not a realizability assertion about numerical tensor data.

## Fixed-gap boundedness

If the embedding is linearly normal, put \(q=c_2(X)H\). Kodaira vanishing and Riemann–Roch give

\[
ab+4=h^0(X,\mathcal O_X(H))=\frac d6+\frac q{12}.
\]

Here \(q>0\) in the simply connected strict Calabi–Yau setting, as in the primitive flat-factor argument. Hence

\[
d<6(ab+4).
\]

For each fixed \(t\geq3\), (1) yields

\[
ab\leq4(t-1)(5t-4),
\]

so both the ambient dimension and degree are bounded explicitly in \(t\). The embedded threefolds therefore form a bounded family for that fixed difference.

The difference \(t\) itself remains unbounded by this argument. Equations (1) and (19) rule out growing ranks with small difference, but do not close the branch in which the difference grows at least quadratically with the smaller rank.
