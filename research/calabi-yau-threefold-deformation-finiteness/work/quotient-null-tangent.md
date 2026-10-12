# Excess in the tangent lift of the null curve current

Date: 2026-10-12. Status: new exact calculation and obstruction to identifying raw tangent-lift limits with a fixed regular foliation. Independent review remains pending.

The algebraic curves used to construct the woven null current have a nonzero limiting genus-to-area ratio. More precisely, after fixing their limiting class to be \(c_2(X)\), their tangent lifts have tautological degree \(4c_2(X)\cdot H\), where \(H\) is the initial ample divisor. Scaling \(H\) changes this degree while keeping the limiting curve class fixed. Thus the raw tangent lifts cannot all be the graph lift of one regular foliation; any such identification must account for excess over the base.

## Input

Let \(X\) be the residual smooth projective strict Calabi–Yau threefold with finite fundamental group. Write
\[
c=c_2(X)\cdot-,\qquad F(v)=c(v)Q(v),\qquad W=\ker c,
\]
and let \(B\) be the symmetric bilinear form with \(Q(v)=B(v,v)\). The polarization convention is
\[
abd=\frac13\bigl(c(a)B(b,d)+c(b)B(a,d)+c(d)B(a,b)\bigr).
\tag{1}
\]

Choose a hyperbolic automorphism \(g\) with expanding eigenvalue \(\lambda>1\), and a very ample integral divisor \(H\). Its eigenspace decomposition is
\[
H=H_0+u_++u_-,\qquad
g^*H_0=H_0,\qquad g^*u_\pm=\lambda^{\pm1}u_\pm.
\]
Here \(u_\pm\in W\) are nef, \(u_\pm^2=0\), and
\[
B(H_0,u_\pm)=0,
\qquad
b:=B(u_+,u_-)>0,
\qquad
\kappa:=\frac b3>0.
\]
For almost every fixed pair of hyperplane sections \(H_a,H_b\in|H|\), the curves
\[
C_n=g^{-n}(H_a)\cap g^n(H_b)
\]
are smooth and
\[
\lambda^{-2n}[C_n]\longrightarrow R_H,
\qquad [R_H]=\kappa c_2(X).
\tag{2}
\]
These are the accepted construction and convergence theorem in [quotient-null-lamination.md](quotient-null-lamination.md). No reconstruction of that proof is needed here.

## Exact leading term

Put
\[
A_n=(g^n)^*H=H_0+\lambda^nu_++\lambda^{-n}u_-,
\qquad
B_n=(g^{-n})^*H=H_0+\lambda^{-n}u_++\lambda^nu_-.
\]
Then \([C_n]=A_nB_n\), \(c(A_n)=c(B_n)=c(H)\), and
\[
Q(A_n)=Q(B_n)=Q(H),
\qquad
B(A_n,B_n)=Q(H_0)+(\lambda^{2n}+\lambda^{-2n})b.
\tag{3}
\]
For every fixed divisor \(L\), equation (1) yields
\[
\lambda^{-2n}(L\cdot C_n)\longrightarrow\kappa c(L).
\tag{4}
\]
Adjunction and \(K_X\simeq\mathcal O_X\) give
\[
\begin{aligned}
\deg K_{C_n}
&=(A_n+B_n)A_nB_n\\
&=\frac{4c(H)}3B(A_n,B_n)+\frac{2c(H)}3Q(H).
\end{aligned}
\]
Consequently
\[
\lambda^{-2n}\deg K_{C_n}\longrightarrow4\kappa c(H).
\tag{5}
\]
In particular, for any fixed ample \(L\),
\[
\frac{2g(C_n)-2}{L\cdot C_n}
\longrightarrow\frac{4c(H)}{c(L)}>0.
\tag{6}
\]
The same adjunction identity works componentwise if needed. The tangent-lift argument therefore uses bounded genus-to-area ratio. It does not establish the vanishing ratio required by an Ahlfors or parabolic-leaf argument.

## The tautological class remembers the initial polarization

Let
\[
\pi:P(T_X)\longrightarrow X
\]
parametrize tangent lines, and write \(\zeta=c_1(\mathcal O_{P(T_X)}(1))\). Let \(\widetilde C_n\) be the graph of the tangent line of \(C_n\). The tautological line bundle restricts to \(T_{C_n}\), so
\[
\pi_*[\widetilde C_n]=[C_n],
\qquad
\zeta\cdot[\widetilde C_n]=\deg K_{C_n}.
\tag{7}
\]
The established tangent-lift area bound gives subsequential positive-current limits
\[
\frac{1}{\kappa\lambda^{2n}}[\widetilde C_n]
\longrightarrow\widetilde R_H.
\]
Equations (2), (5), and (7) imply
\[
[\pi_*\widetilde R_H]=c_2(X),
\qquad
\int_{P(T_X)}\zeta\wedge\widetilde R_H=4c(H).
\tag{8}
\]
The cohomological assertions do not depend on which subsequence is chosen.

Replace \(H\) by \(kH\), where \(k\ge2\) is an integer, and repeat the same construction with generic sections of \(|kH|\). The normalized base class in (8) remains \(c_2(X)\), while the tautological degree becomes \(4k c(H)\). By the projective-bundle formula, the difference of the two normalized lift classes is
\[
[\widetilde R_{kH}]-[\widetilde R_H]
=4(k-1)c(H)[\ell],
\tag{9}
\]
where \([\ell]\) denotes the class of a projective line in a fiber of \(P(T_X)\). This is an equality of curve classes; it does not assert that the difference of the two currents is positive.

## Consequence for a proposed global foliation

Suppose a fixed regular rank-one holomorphic foliation \(\mathcal F\) were obtained, and suppose additionally that every normalized raw tangent-lift limit above were supported entirely on its graph
\[
\sigma_{\mathcal F}:X\longrightarrow P(T_X).
\]
On this graph,
\[
\sigma_{\mathcal F}^*\mathcal O_{P(T_X)}(1)=K_{\mathcal F}.
\]
Every such lift with base class \(c_2(X)\) would therefore have the fixed tautological degree
\[
c_1(K_{\mathcal F})\cdot c_2(X).
\tag{10}
\]
Equations (8)–(9) contradict this claim when both \(H\) and \(kH\) are used. Hence common local null disks do not justify identifying all the original tangent-lift limits with one regular graph. Curvature can remain in vertical or otherwise excess lift mass even though the base current is well behaved.

For a singular coherent foliation, the graph closure itself has exceptional fibers, and the pullback of \(\zeta\) can acquire exceptional contributions. Equation (9) identifies exactly the degree that a proposed comparison must control; it does not exclude a singular foliation. The separate obstruction using directed currents and foliation residues is recorded in [quotient-null-foliation-obstruction.md](quotient-null-foliation-obstruction.md).
