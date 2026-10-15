# Semistable reflexive third-Chern budget

## Status

This deduction is pending separate independent review.

This note gives an explicit upper bound for the third Chern class of the rank-two reflexive sheaf in the semistable residual branch. The proof uses an effective vanishing theorem of Hao Max Sun and elementary section counts. It permits divisorial zeros of sections and does not assume that a smallest twist with a section has a codimension-two zero scheme.

The bound is deliberately coarse. Its point is effectiveness in fixed numerical data, including after the exponent-independent polarization and determinant normalization in [boundary-semistability-ray-normalization.md](boundary-semistability-ray-normalization.md). It does not give a uniform bound for all Calabi–Yau threefolds without further bounds on those numerical inputs.

In the full foliation residual, [Serre target budget](serre-target-budget.md) already gives the stronger numerical estimate \(\lambda\le c^2+c+2\) for very ample \(c=c_2(X)H\), without a semistability assumption, using the established global Euler lower bound. The present result is an independent sheaf-cohomological route that does not use that Euler theorem. It is not claimed to improve the existing fixed-Chern estimate.

## Proposition

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(H\) be a very ample integral divisor. Let \(E\) be a rank-two reflexive sheaf that is slope-semistable with respect to \(H^2\). Suppose

\[
c_1(E)=-n,\qquad
n^2=0\ \text{numerically},\qquad
n\,c_2(E)=n\,c_2(X)=0.
\]

Put

\[
v=H^3,\qquad a=nH^2\geq0,\qquad
k=c_2(E)H,\qquad c=c_2(X)H,\qquad
\lambda=c_3(E).
\]

Bogomolov's inequality gives \(k\geq0\). Define the positive integer

\[
m=4k+\left\lfloor\frac{2a^2+a}{2v}\right\rfloor+1
\]

and the positive integer \(T=2mv-a\). For any integer \(d\geq0\), define

\[
\begin{aligned}
q&=\left\lfloor d/v\right\rfloor,\\
B_v(d)
&=\sum_{j=0}^{q}(j+1)(d-jv+1)\\
&=\binom{q+2}{2}(d+1)-2v\binom{q+2}{3}.
\end{aligned}
\]

Then

\[
\boxed{
\lambda\leq
2\left[
1+B_v(2mv-a)
-\frac{v m^3}{3}
+\frac{a m^2}{2}
+\left(k-\frac c6\right)m
\right].
}
\tag{1}
\]

All quantities on the right are explicit in \(v,a,k,c\). One may take its integer floor if desired. An alternative without the auxiliary sum or floor inside \(B_v\) is the weaker bound

\[
\lambda\leq
2\left[
1+v\binom{2m+3}{3}
-\frac{v m^3}{3}
+\frac{a m^2}{2}
+\left(k-\frac c6\right)m
\right].
\tag{2}
\]

The same estimate holds if only an upper bound \(k\leq K\) is known: set

\[
m_K=\left\lfloor4K+\frac{2a^2+a}{2v}\right\rfloor+1
\]

and replace \(m,k\) in the right-hand side of (1) or (2) by \(m_K,K\). The larger twist still satisfies the vanishing threshold, and replacing \(k\) by \(K\) in the final Riemann–Roch bound increases its right-hand side. Thus exact knowledge of \(c_2(E)H\) is unnecessary.

## Effective vanishing

Use the normalized slope convention

\[
\mu_H(E)=\frac{c_1(E)H^2}{\operatorname{rk}(E)H^3}
=-\frac{a}{2v}.
\]

The generalized discriminant in Sun's theorem is

\[
\overline\Delta_H(E)
=(c_1(E)H^2)^2
-2H^3\operatorname{rk}(E)\operatorname{ch}_2(E)H
=a^2+4vk.
\]

For a slope-semistable torsion-free sheaf of rank at least two, Sun's effective vanishing theorem gives

\[
H^2(X,E(tH))=0
\quad\text{whenever}\quad
t>\frac{\overline\Delta_H(E)}{v}-\mu_H(E)
=4k+\frac{a^2+a/2}{v}.
\tag{3}
\]

This is Corollary 1.8 in [Sun, arXiv:1609.03245v3](https://arxiv.org/pdf/1609.03245v3), with the generalized discriminant defined in Section 2.3; it is the result quoted as Corollary 1.9 of the published article by Nakashima. Our \(m\) satisfies the strict inequality in (3), so \(H^2(X,E(mH))=0\). No third Chern class occurs in its threshold.

## Line-bundle section count

For every line bundle \(L\) on \(X\) with \(d=c_1(L)H^2\geq0\),

\[
h^0(X,L)\leq B_v(d).
\tag{4}
\]

Indeed, choose a smooth integral hyperplane section \(S\in|H|\), and then a smooth integral hyperplane curve \(C\in|H|_S|\). Repeatedly use the restriction sequences for \(H\) on \(X\) and on \(S\). A line bundle of negative \(H\)-degree has no section, so both iterations terminate. On \(C\), a line bundle of degree \(e\geq0\) has at most \(e+1\) sections. Consequently

\[
\begin{aligned}
h^0(X,L)
&\leq\sum_{i,j\geq0}
\max\{d-(i+j)v+1,0\}\\
&=\sum_{s=0}^{\lfloor d/v\rfloor}(s+1)(d-sv+1).
\end{aligned}
\]

The formula \(B_v(d)=\sum_{s\geq0}(s+1)\max\{d-sv+1,0\}\), when restricted to integral \(d\geq0\), also shows that its values extend to an increasing convex function on the nonnegative real axis. In particular, if integers \(0\leq d\leq T\) are given, then

\[
B_v(d)+B_v(T-d)\leq B_v(0)+B_v(T)=1+B_v(T).
\tag{5}
\]

For the simpler estimate used in (2), monotonicity and \(T\leq2mv\) give

\[
\begin{aligned}
B_v(T)&\leq B_v(2mv)\\
&=v\binom{2m+2}{3}+\binom{2m+2}{2}
\leq v\binom{2m+3}{3},
\end{aligned}
\]

where the last inequality uses the positive integer \(v\geq1\).

## Rank-two section count

Let \(G=E(mH)\). If \(h^0(X,G)=0\), the next estimate is automatic. Otherwise take a nonzero section and saturate its image. Since \(G\) is reflexive, the saturated rank-one subsheaf is a line bundle; hence there is an exact sequence

\[
0\longrightarrow\mathcal O_X(D)
\longrightarrow G
\longrightarrow\mathcal I_Z\otimes\det(G)(-D)
\longrightarrow0,
\tag{6}
\]

with \(D\geq0\) and a closed subscheme \(Z\) of codimension at least two. No purity or local-complete-intersection assertion about \(Z\) is needed.

Set \(d=DH^2\). Semistability gives

\[
0\leq d\leq\frac{c_1(G)H^2}{2}
=\frac{2mv-a}{2}=\frac T2.
\]

The determinant line bundle in the quotient of (6) has \(H\)-degree \(T-d\geq0\). Taking sections, forgetting the ideal condition, and applying (4) and (5) therefore gives

\[
h^0(X,E(mH))
\leq B_v(d)+B_v(T-d)
\leq1+B_v(T).
\tag{7}
\]

This step accounts explicitly for the entire divisorial zero \(D\). It does not remove \(D\) by subtracting a multiple of \(H\).

## Riemann–Roch

Under the stated numerical assumptions, Hirzebruch–Riemann–Roch reads

\[
\chi(X,E(mH))
=\frac{\lambda}{2}
+\frac{vm^3}{3}
-\frac{am^2}{2}
+\left(\frac c6-k\right)m.
\tag{8}
\]

The constant term is \(\lambda/2\): both \(n c_2(E)\) and \(n c_2(X)\) vanish. The rank-two cubic term is \(vm^3/3\).

By (3),

\[
\chi(X,E(mH))
=h^0(X,E(mH))-h^1(X,E(mH))-h^3(X,E(mH))
\leq h^0(X,E(mH)).
\]

Combining this with (7) and (8) proves (1).

## Application boundary

The proposition requires semistability for the square of the very ample class actually inserted into \(v,a,k,c\). Semistability for a curve class approaching a nef boundary is not, by itself, semistability for the original ample class. The separate [ray-normalization argument](boundary-semistability-ray-normalization.md) supplies an explicit permissible polarization and removes the power of the nef normal line bundle from the resulting numerical inputs.

The auxiliary note [foliation-semistable-defect-bound.md](foliation-semistable-defect-bound.md) develops a different effective cohomology route. The proof above does not depend on its surface estimates or on the constants in a Langer section bound.

## Source

* Hao Max Sun, *Tilt-stability, vanishing theorems and Bogomolov–Gieseker type inequalities*, Advances in Mathematics **347** (2019), 677–707; [arXiv version 3](https://arxiv.org/pdf/1609.03245v3), Corollary 1.8, Section 2.3, and the proof following Theorem 6.3. [Published article](https://doi.org/10.1016/j.aim.2019.02.026).
* Tohru Nakashima, *Cohomology bounds and Chern class inequalities for stable sheaves on a smooth projective variety*, Indian Journal of Pure and Applied Mathematics **54** (2023), 789–796, Proposition 2, [publisher-hosted PDF](https://insa.nic.in/writereaddata/UpLoadedFiles/IJPAM/Vol54_2023_3_ART15.pdf). This was used to locate Sun's vanishing result; no subsequent numerical formula in that paper is needed here.
