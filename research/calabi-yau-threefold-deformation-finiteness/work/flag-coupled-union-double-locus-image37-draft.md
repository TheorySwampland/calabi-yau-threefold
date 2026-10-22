# Double-locus opening image: batch-37 checkpoint

Date: 2026-10-16. Status: paused with the complete target reduced from nineteen dimensions to at most one. A specific four-head candidate for the remaining direction failed the complete actual-family first-order compatibility check. The remaining direction has neither been constructed nor excluded with arbitrary additional companions. No further calculation was started after the pause instruction.

## What is proved

Work over \(k=\mathbf Q(r,s,t,\rho,\chi)\) at the actual five-parameter fiber. Use the [new complete double-locus projection](flag-coupled-union-double-locus-projection37.md), whose single new nilpotent thickening was checked against all 329 actual equations. In the original \(z_0=1\) chart, set

\[
p_0(w)=1,\qquad
p_i(w)=r(rs)^{i-1}w(w-1)^{i-1}\quad(1\le i\le18).
\]

For every full global tangent \(h\), that projection gives

\[
h(yC)|_{\Sigma_X}=BP(w),\qquad
h(yC)|_{\Sigma_W}=BP(1),\qquad
P(w)=\sum_{i=0}^{18}c_i p_i(w),
\quad c_i=[h(yC)]_{Bz_i}.
\tag{1}
\]

The normalized complete-intersection equations are

\[
Q=YD-\rho XW+\alpha C^2,\qquad YC=0,
\]

where \(X=Bx\), \(Y=By\), \(D=B-\rho/2\), \(W=w-1\), and \(\alpha=\rho\chi/r\). The corresponding normalized generic opening pair is \(B^2(P(w),P(1))\). The projection is the entire generic double-locus \(T^1\) target, not a prescribed source ansatz.

The additional exact argument here proves

\[
\boxed{\quad P(w)=c_0.\quad}
\tag{2}
\]

Thus the full global opening image on these two generic double loci is contained in the one-dimensional space

\[
k\cdot\bigl(B^2,B^2\bigr).
\tag{3}
\]

Whether its dimension is zero or one remains unresolved at this checkpoint.

## Exact endpoint proof of the nineteen-to-one reduction

Put \(\delta=rst\), \(\eta=st\chi\). Let \(K_b=bz_0\), \(K_v=vz_0\), \(K_d=dz_0\), \(K_p=pz_0\), \(K_T=Tz_0\), and let \(F_{b18},F_{v18}\) denote the actual equations with heads \(bz_{18},vz_{18}\). They have the exact polynomial syzygies

\[
\begin{aligned}
0={}&z_0F_{b18}-z_{18}K_b
+\delta\left(\frac T2K_p-AK_v+\frac y2K_b-\frac y2K_v\right)
+\eta EK_b,\\
0={}&z_0F_{v18}-z_{18}K_v
+\delta\left(AK_d-AK_v+\frac y2K_d-aK_T\right)
+\eta EK_v.
\end{aligned}
\tag{4}
\]

On \(\Sigma_X\), the multipliers \(A,y,E,a,T\) vanish. Applying an arbitrary global \(h\), restricting, and setting \(z_0=1\) gives

\[
h(F_{b18})=p_{18}(w)h(K_b),\qquad
h(F_{v18})=p_{18}(w)h(K_v).
\tag{5}
\]

The component of any quadratic restriction that is linear in \(B\) is \(B\) times a polynomial in \(w\) of degree at most eighteen, in the basis \(p_0,\ldots,p_{18}\). In (5), multiplication by \(p_{18}\), of degree eighteen, therefore forces the \(B\)-linear parts of \(h(K_b),h(K_v)\) to be constant in \(w\). Write them as \(Bk_b,Bk_v\).

This degree argument covers the whole eighteen-dimensional nonconstant part at once. The helper additionally checks its coefficient matrix explicitly: the coefficients of \(w^{19},\ldots,w^{36}\) in \(p_{18}p_1,\ldots,p_{18}p_{18}\) form an upper-triangular matrix with determinant

\[
r^{495}s^{459}\ne0.
\]

Now put \(P_{AC}=(A-x)C-(b-v)B\), \(H=yB-\rho(A-x+y/2)z_0\), and \(D_0=B-\rho z_0/2\). The accepted attachment identity is

\[
CH-D_0(yC)+\rho z_0P_{AC}+\rho B(K_b-K_v)=0.
\]

Apply \(h\), restrict to \(\Sigma_X\), and extract the coefficient of \(B^2\). If \(a_0=[h(P_{AC})]_{B^2}\), equation (1) gives

\[
-P(w)+\rho a_0+\rho(k_b-k_v)=0.
\tag{6}
\]

This proves (2) and identifies the remaining scalar as

\[
c_0=\rho(a_0+k_b-k_v).
\tag{7}
\]

All companions remain arbitrary in this proof. In particular (7) does not fix the \(bz_0\) and \(vz_0\) corrections. Ambient changes \(\delta b=B\) and \(\delta v=B\) give respectively \((a_0,k_b,k_v)=(-1,1,0)\) and \((1,0,1)\), so both have \(c_0=0\), as required for the intrinsic opening projection.

## The explicit candidate tested before the pause

A new central calculation found the simple complete central tangent

\[
h(AC)=B^2,\qquad h(AE)=BC,
\]

with every other value zero. This is only a central input, not a tangent at the actual five-parameter fiber. The natural proposed extension to the latter is

\[
\begin{aligned}
h(AC)&=BD_0,&h(AE)&=CD_0,\\
h(yC)&=\rho Bz_0,&h(yE)&=\rho Cz_0,
\end{aligned}
\tag{8}
\]

with every other head correction zero. Its six standard tail terms are retained in the machine-readable record. Equivalently, to first order in a new parameter \(\theta\), its short-path equations would be

\[
LC=(b-v+\theta B)B,\qquad
LE=(b-v+\theta B)C,
\qquad L=A-x+y/2,
\]

and \(yC=\theta\rho Bz_0\), \(yE=\theta\rho Cz_0\), with the original \(yB=\rho Lz_0\). These formulas satisfy the short-path and attachment identities, and would provide \(c_0=\rho\) if they extended globally.

They do **not** by themselves give a full global tangent. The actual complete first-order check selected all 109 critical pairs whose reductions can encounter one of the four changed heads; the remaining 6712 pairs cannot encounter any changed rule. All five old parameters were retained symbolically, without truncation. The selected pairs have **34 nonzero first-order residual terms**.

The first is the pair \((xz_1,xz_{18})\), with coefficient

\[
-st\chi\,BCz_1.
\tag{9}
\]

Thus the fixed four-head cochain (8) fails global compatibility. This is not a full obstruction to \(c_0\ne0\): no solve allowing additional companions has been performed on these residuals, and no functional excluding them from that full companion image has been established. In particular, the result does not prove that the image in (3) is zero.

No \(\theta^2\) or higher-order check was run, because the first-order cochain already failed. No integration claim is made.

## Saved state and the exact remaining task

The [new helper](flag-coupled-union-double-locus-image37-calculation.py) retains the two endpoint identities, the complete eighteen-dimensional coefficient matrix, the candidate (8), and the full first-order compatibility procedure. Its executed output is

`temp/section-ring/coupled-union-double-locus-image37.json`.

That record contains the 34 exact residual terms, their critical-pair indices, all parameter exponents, and the six proposed standard tail corrections. The independent projection record is

`temp/section-ring/coupled-union-double-locus-projection37.json`.

The remaining mathematical question is whether additional quadratic companions can complete a global tangent with \(c_0\ne0\), or whether a full companion obstruction forces the scalar (7) to vanish. This decides whether the generic double-locus opening image has dimension one or zero. Work stops here; the prior batches remain unchanged.
