# The Chern potential and its Newton tail in an elliptic limit

Date: 2026-10-16. Status: an exact compact potential identity and an explicit decaying solution on the classified ALE elliptic model.

The hypotheses \(b_2=1\) and \(c_2H=12\) determine the harmonic part of the Chern form and yield a canonical smooth \(dd^c\)-potential. On the nonflat elliptic limit, the corresponding equation has a solution that stays bounded on each compact set while its squared \(L^2\) norm grows logarithmically. Thus the divergence proved in the [Chern Green note](primitive-elliptic-chern-green.md) is compatible with a Newton tail and does not, by itself, produce a new global holomorphic tensor or tangent projection on the compact threefolds.

## Compact identity

Let \((X,\omega)\) be a compact Ricci-flat Kähler threefold with

\[
b_2(X)=1,\qquad [\omega]=c_1(H),\qquad H^3=d,\qquad c_2(X)H=12.
\tag{1}
\]

Write \(c=c_2(g)\) for the Chern–Weil form. Use

\[
d^c=i(\bar\partial-\partial),\qquad
dd^c=2i\partial\bar\partial,\qquad
\Delta=dd^*+d^*d\ge0,\qquad
dV=\frac{\omega^3}{6}.
\tag{2}
\]

In these conventions \(\Lambda dd^c v=-\Delta v\) for a scalar function \(v\). The compact volume is \(d/6\), and \(|\omega|^2=3\).

Let \(P\) denote pointwise projection of real \((1,1)\)-forms onto their primitive part, and define

\[
\sigma=*c,\qquad
f=\frac13\Lambda\sigma,\qquad
S=P\sigma=\sigma-f\omega.
\tag{3}
\]

The Chern–Weil identity gives \(f\ge0\). Its exact normalization here is

\[
3f\,dV=c\wedge\omega,\qquad
\int_X f\,dV=4,\qquad
\bar f=\frac{24}{d}.
\tag{4}
\]

Since the harmonic two-forms are spanned by \(\omega\), the harmonic projections of \(\sigma\) and \(c\) are

\[
\mathcal H_2\sigma=\frac{24}{d}\omega,
\qquad
\mathcal H_4c=\frac{12}{d}\omega^2.
\tag{5}
\]

For the first equality, pair \(\sigma\) with \(\omega\): the numerator is \(12\) and \(\|\omega\|_2^2=d/2\). The second follows from \(*\omega=\omega^2/2\).

There is no primitive harmonic two-form. Consequently the following two potentials are well defined:

\[
B=(\Delta^{1,1,0})^{-1}S,\qquad
\Delta u=f-\frac{24}{d},\qquad
\int_Xu\,dV=0.
\tag{6}
\]

Then

\[
\boxed{\;
c-\frac{12}{d}\omega^2
=dd^c\bigl(B-2u\omega\bigr).
\;}
\tag{7}
\]

This identity fixes every coefficient and sign; it is stronger than an unspecified application of the \(dd^c\)-lemma.

### Derivation

Put \(\eta=c-(12/d)\omega^2\), and let \(G_k\) be the full Hodge Green operator on \(k\)-forms, with value zero on harmonic forms. The form \(\eta\) is closed, of pure type \((2,2)\), and harmonic-orthogonal. The Kähler commutator in (2) is

\[
[\Lambda,d^c]=d^*.
\tag{8}
\]

Since \(G_4\eta\) is both \(d\)-closed and \(d^c\)-closed, this gives

\[
dd^c\Lambda G_4\eta
=-dd^*G_4\eta
=-\Delta G_4\eta
=-\eta.
\tag{9}
\]

The Hodge star and the Lefschetz decomposition commute with the Hodge Laplacian and its Green operator. Equations (3)–(6) therefore imply

\[
G_4\eta=*\bigl(B+u\omega\bigr).
\tag{10}
\]

For a primitive \((1,1)\)-form on a threefold,

\[
*B=-\omega\wedge B,\qquad
\Lambda(\omega\wedge B)=B,\qquad
\Lambda(\omega^2)=4\omega.
\tag{11}
\]

Thus \(-\Lambda G_4\eta=B-2u\omega\), and (9) proves (7). In particular, the exactness in (7) controls a smooth real \((1,1)\)-form. It does not make that form closed or holomorphic.

## Decaying potential on the product model

Let

\[
M=(Y\times E)/\mu_m,\qquad
Y=Y_{A_{m-1}},\qquad
h=\int_E\omega_E,\qquad
\alpha=\omega_Y-2\omega_E.
\tag{12}
\]

The quotient has degree \(m\). The group at the ALE end of \(Y\) also has order \(m\), so the asymptotic unit link of \(Y\) has volume \(2\pi^2/m\). These are two separate factors of \(m\) in the calculation below.

Write

\[
c_2(g_Y)=q\,dV_Y,\qquad
Q=\int_Yq\,dV_Y.
\tag{13}
\]

Here \(q\ge0\), \(q\not\equiv0\), and the ALE estimates give \(\nabla^kq=O(r^{-12-k})\). The retained Chern calculation in the [closed quotient note](primitive-tale-closed-quotient.md) gives

\[
Q=m-\frac1m,\qquad
\mu:=\int_Mc_2(g_M)\wedge\omega_M
=\frac hmQ.
\tag{14}
\]

There is a unique smooth solution of

\[
\Delta_YU=q,\qquad U=O(r^{-2})
\tag{15}
\]

which decays to zero at infinity. For every \(0<\varepsilon<1\), it has the differentiated asymptotic expansion

\[
U=a\,r^{-2}+O(r^{-2-\varepsilon}),
\qquad
a=\frac{mQ}{4\pi^2}>0.
\tag{16}
\]

Existence, uniqueness and the stated remainder follow by applying [Joyce, *Asymptotically Locally Euclidean metrics with holonomy \(SU(m)\)*, Theorem 4.5(b)](https://arxiv.org/pdf/math/9905041#page=12) in real dimension four, with source weight \(-4-\varepsilon\). Its flux formula gives \(a\) as in (16). The maximum principle gives \(U>0\). Invariance of the equation and uniqueness make \(U\) invariant under the finite quotient action.

Pull \(U\) back to \(Y\times E\) and descend it to \(M\). Direct product Hodge-star calculations give

\[
*c_2(g_M)=q\omega_E,\qquad
f_\infty=\frac q3,\qquad
S_\infty=-\frac q3\alpha.
\tag{17}
\]

The following smooth potentials solve the limiting equations:

\[
u_\infty=\frac U3,\qquad
B_\infty=-\frac U3\alpha,\qquad
\Delta_Mu_\infty=f_\infty,\qquad
\Delta_MB_\infty=S_\infty.
\tag{18}
\]

Under the parallel norm-preserving identification of primitive real \((1,1)\)-forms with Hermitian traceless complex tangent endomorphisms, put

\[
a_\infty=\operatorname{diag}(1,1,-2),
\qquad
A_\infty=-\frac U3a_\infty.
\tag{19}
\]

Then \(A_\infty\) solves the corresponding connection-Laplacian equation with the Chern source. This statement uses parallelism of \(a_\infty\); it does not identify the Hodge Laplacian on general two-forms with the connection Laplacian.

The limiting version of (7) is also exact:

\[
B_\infty-2u_\infty\omega_M=-U\omega_Y,
\qquad
c_2(g_M)=-dd^c(U\omega_Y).
\tag{20}
\]

Indeed, on the complex surface \(Y\),
\(dd^cU\wedge\omega_Y=(\Lambda_Ydd^cU)dV_Y=-q\,dV_Y\).

## Logarithmic norm and local boundedness

Let \(K_R\) be the quotient of a truncation of \(Y\) at ALE radius \(R\), crossed with \(E\). It can be taken invariant under the finite action; changes by a fixed compact region or a bounded change of radius do not change the leading term. Since \(|\alpha|^2=|a_\infty|^2=6\),

\[
\begin{aligned}
\|B_\infty\|_{L^2(K_R)}^2
&=\frac{2h}{3m}\int_{Y_R}U^2\,dV_Y\\
&=\frac{2h}{3m}\,a^2\frac{2\pi^2}{m}\log R+O(1)\\
&=\boxed{\frac{hQ^2}{12\pi^2}\log R+O(1)}.
\end{aligned}
\tag{21}
\]

The remainder is bounded because the cross term from (16) is \(O(r^{-1-\varepsilon})\,dr\). The same identity holds for \(\|A_\infty\|_{L^2(K_R)}^2\). Both fields are smooth on the compact core, globally bounded, and tend pointwise to zero at infinity.

For every fixed compact subset \(K\subset M\) and every derivative order \(k\),

\[
\left\|
\frac{B_\infty}{\|B_\infty\|_{L^2(K_R)}}
\right\|_{C^k(K)}
\longrightarrow0,
\qquad
\left\|
\frac{A_\infty}{\|A_\infty\|_{L^2(K_R)}}
\right\|_{C^k(K)}
\longrightarrow0.
\tag{22}
\]

This gives a precise way for the logarithmic norm to grow without a growing tensor on the core. The limit already has its factor projection, encoded by \(a_\infty\), but normalization by the divergent \(L^2\) norm does not recover a nonzero local section. A projection on each compact \(X_j\) still needs a separate construction and a controlled global eigenvalue separation.

Equations (18)–(22) describe the decay-normalized solution on \(M\). They do not assert that the canonical compact potentials \(B_j\) or \(A_j\) converge to it. Smooth convergence of their sources alone does not supply bounds or a boundary condition for the potentials. The model shows compatibility with the lower bound in the Chern Green note, rather than constructing the original compact sequence.

## Failure of a uniform six dimensional Sobolev estimate

There is also a direct obstruction to bounding these potentials using a uniform Sobolev constant in real dimension six. Let \(\mathsf S_j\) be any constant for

\[
\|v\|_{L^3(X_j)}^2
\le\mathsf S_j\left(
\|dv\|_2^2+
\operatorname{Vol}(X_j)^{-1/3}\|v\|_2^2
\right).
\tag{23}
\]

Transport a fixed nonzero scalar cutoff on an ALE annulus of radius \(R\), constant along \(E\), to \(X_j\). For fixed \(R\), smooth convergence gives

\[
\|v\|_3^2\ge cR^{8/3},\qquad
\|dv\|_2^2\le CR^2,\qquad
\|v\|_2^2\le CR^4.
\tag{24}
\]

Taking \(j\to\infty\) first removes the volume term because \(\operatorname{Vol}(X_j)=d_j/6\to\infty\). Consequently

\[
\liminf_{j\to\infty}\mathsf S_j\ge cR^{2/3}
\quad\hbox{for every sufficiently large fixed }R,
\qquad
\mathsf S_j\longrightarrow\infty.
\tag{25}
\]

The cost twelve yields a uniform \(L^1\) bound for the Chern source, and \(b_2=1\) gives (5) and invertibility in (6). Neither statement supplies an upper bound for the smooth potential in (7). The Newton model and (25) show why this upper bound cannot follow simply from source mass, kernel removal and a presumed uniform six-dimensional Sobolev inequality.
