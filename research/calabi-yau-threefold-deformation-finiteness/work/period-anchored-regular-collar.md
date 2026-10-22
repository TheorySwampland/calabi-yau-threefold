# A retained regular MUM end forces the opposite collar monodromy to disappear

Date: 2026-10-16. Batch 37. This proves an estimate for actual polarized horizontal period maps on finite annuli. If a positive regular MUM logarithm is retained in a bounded normalization at one fixed endpoint cutoff, its Hodge norm at the opposite fixed cutoff is at most a power of \(\log L\) divided by the conformal length \(L\). The opposite pure component therefore cannot retain a nonidentity unipotent monodromy.

The estimate excludes the specified attachment between an irreducible positive root and a terminal zero-outer three-conifold component whose middle boundary remains a positive rank-one transvection. It uses the actual regular logarithm throughout. It does not replace that logarithm by its rank-one cube or infer bounded relative component frames.

## Statement and orientation

Let

\[
S_L=\{z=x+iy:0<y<L\},\qquad A_L=S_L/(z\sim z+1),
\]

and let \(\Phi_j:S_{L_j}\to D\) be polarized horizontal holomorphic maps of weight three with Hodge numbers \((1,1,1,1)\), where \(L_j\to\infty\). Suppose

\[
\Phi_j(z+1)=e^{N_j}\Phi_j(z),\qquad
N_j^4=0,\qquad N_j^3\ne0.
\tag{1}
\]

Write \(Q\) for the real alternating form, \(S=-Q\), and

\[
H(v,w)=iQ(v,\bar w).
\]

Thus \(H\) is positive on the top Hodge line and negative on the adjacent middle line. The Hodge metric on the full space is denoted by \(h_z\).

Assume there are real symplectic normalizations at the endpoint \(z=i\) in which the flags remain in a compact subset of \(D\), and the matrices \(N_j\) remain in a compact subset of the positive regular nilpotent orbit. Equivalently for an actual convergent component sequence, its normalized logarithms converge to a positive regular nilpotent \(N_\infty\). This is the retained regular-end hypothesis.

There are constants \(C,K>0\), depending on that compact set and the fixed period-domain metric, such that

\[
\boxed{
\|N_j\|_{h_{i(L_j-1)}}
\le \frac{C(\log L_j)^K}{L_j}.
}
\tag{2}
\]

The far component uses the coordinate \(w=iL_j-z\), so its positively oriented monodromy is \(e^{-N_j}\). Equation (2) therefore forces that matrix to tend to the identity in every normalization whose endpoint flags stay in a compact subset of \(D\).

Fixed additional paths in the two component cores only change the constants. A fixed bounded-degree cover gives the same conclusion for a quasi-unipotent node whose logarithm after that cover is retained and regular. The proof below treats the unipotent, period-one case.

## One bounded Jordan basis at the retained end

A bounded real symplectic change of frame puts every \(N_j\) into the same form

\[
Ne_0=0,\qquad Ne_1=e_0,\qquad Ne_2=e_1,\qquad Ne_3=e_2,
\]

\[
Q(e_0,e_3)=1,\qquad Q(e_1,e_2)=-1,
\tag{3}
\]

with the other independent pairings zero. The kernel generator is \(k=e_0\).

Here boundedness follows from the retained regular hypothesis. For a convergent sequence, choose a fixed real cyclic vector \(v\) with \(q_3=Q(v,N_\infty^3v)\ne0\). The quantities \(Q(v,N_j^3v)\) stay away from zero. Replacing \(v\) by

\[
v-\frac{Q(v,N_jv)}{2Q(v,N_j^3v)}N_j^2v
\]

kills its pairing with its first nilpotent image and preserves the cubic pairing. The resulting Jordan chain has a bounded basis matrix and bounded inverse. A common scaling normalizes its pairings to (3). Positivity of \(S(v,N_j^3v)\) gives the displayed signs. A compact set of retained pairs is covered by finitely many such choices.

We work in these frames from now on. The operator \(N\) and form \(Q\) are fixed, and the root flags remain in a fixed compact subset. For a top vector \(\Omega=(a,b,c,d)^t\), two elementary identities are

\[
Q(\Omega,N\Omega)=c^2-2bd,
\qquad
H(\Omega,\Omega)
=i(a\bar d-d\bar a-b\bar c+c\bar b).
\tag{4}
\]

The fixed linear functional \(Q(k,\cdot)\) is exactly the coordinate \(d\). This choice of basis is made only at the retained end; no uniformly bounded Jordan basis is assumed at the other end.

## A uniform local contact estimate

At a point \(z_0\), put

\[
R=\min\{\operatorname{Im}z_0,L-\operatorname{Im}z_0\}.
\]

For every top vector of Hodge norm one there are uniform constants such that

\[
\boxed{|Q(\Omega,N\Omega)|\le C e^{-cR}\qquad(R\ge R_0).}
\tag{5}
\]

This local estimate does not assume that the kernel-period gauge is already defined globally. The following argument extends the [rank-one untwisting calculation](period-rank-one-collar.md#uniform-affine-chart-after-untwisting) to regular nilpotent monodromy.

First normalize \(\Phi(z_0)\) to a fixed reference flag. The complete annulus density is

\[
\lambda_L(y)=\frac{\pi}{L\sin(\pi y/L)}\le\frac{C}{R}.
\tag{6}
\]

Choose an integer \(m\asymp R\) with \(3m\le R\). For \(r=0,1,2,3\), the horizontal path from \(z_0\) to \(z_0+rm\) has uniformly bounded source hyperbolic length. The horizontal Schwarz estimate bounds its period-domain length. Projection to the symmetric space \(\operatorname{Sp}_4(\mathbf R)/\mathrm U(2)\) therefore bounds the singular values of

\[
E_r=e^{rmN}
\]

in the reference Hodge metric. In particular all four \(E_r\) have uniformly bounded operator norms.

Since \(N^4=0\), interpolation of the degree-three polynomial \(e^{tmN}\) gives the exact identity

\[
mN=\frac{-11E_0+18E_1-9E_2+2E_3}{6}.
\tag{7}
\]

Hence \(\|N\|_{h_{z_0}}\le C/R\). On a fundamental rectangle of width one and vertical half-height \(aR\), with fixed sufficiently small \(a>0\), both the period map and the untwisted flag

\[
\Psi(u)=e^{-uN}\Phi(z_0+u)
\]

remain in fixed compact-dual charts. The latter is exactly one-periodic. Its top line has a bounded periodic affine lift \(b(u)\), with \(b(0)=\Omega_*\), where \(\Omega_*\) is a fixed top vector. The Fourier estimate for a bounded periodic holomorphic function on this rectangle gives

\[
\|b'(0)\|\le C e^{-cR}.
\]

The actual local top lift is \(e^{uN}b(u)\). Its contact equation is

\[
0=Q(\Omega_*,N\Omega_*)+Q(\Omega_*,b'(0)),
\]

proving (5). Real symplectic invariance and a fixed normalization of the top vector make its constants independent of the map and of the endpoint marking.

## Polynomial metric comparison

For every flat vector, the harmonic-bundle decomposition and the horizontal Schwarz estimate give

\[
|d\log\|v\|_h|\le C\,ds_{\mathrm{hyp}}.
\tag{8}
\]

The same inequality compares the full positive quadratic forms and their induced operator norms. The [explicit radial integral](period-constant-zero-outer-exclusion.md#polynomial-comparison-of-hodge-norms) is

\[
\int_1^y\lambda_L(t)\,dt
=\log\frac{\tan(\pi y/(2L))}{\tan(\pi/(2L))}.
\tag{9}
\]

Consequently a top vector of Hodge norm one has coordinates in the fixed basis (3) bounded by

\[
|a|,|b|,|c|,|d|\le P_L(y),
\]

where fixed constants \(C,M\) give

\[
P_L(y)\le C(1+y)^M\quad(1\le y\le L/2),
\qquad
P_L(y)\le CL^{2M}\quad(1\le y\le L-1).
\tag{10}
\]

Horizontal segments of length at most one change only the constants, so these estimates are uniform around each circle. We take \(P_L(y)\ge1\).

## The kernel period has no zeros in the bulk

At one point set \(P=P_L(y)\), \(\varepsilon=C e^{-cR}\), and normalize the top vector by \(H(\Omega,\Omega)=1\). Equations (4), (5), and (10) imply

\[
|c|^2\le2P|d|+\varepsilon,
\qquad
1\le2P(|d|+|c|).
\tag{11}
\]

There are absolute positive constants \(c_0,c_1\) such that

\[
P^2\varepsilon\le c_0
\quad\Longrightarrow\quad
|d|\ge c_1P^{-3}.
\tag{12}
\]

Indeed, if \(|d|\le\delta P^{-3}\), the right side of the second inequality in (11) is at most

\[
2\delta+2\sqrt{2\delta+P^2\varepsilon}.
\]

Choosing \(\delta\) and \(c_0\) sufficiently small makes this less than one, a contradiction.

Choose fixed \(Y\) sufficiently large and then fixed \(A>0\) sufficiently large. On the first half of the collar, exponential decay in (5) beats the polynomial bound in (10) for every \(y\ge Y\). On the second half, the same conclusion holds when \(L-y\ge A\log L\). Thus (12) holds throughout

\[
Y\le y\le L-A\log L.
\tag{13}
\]

In particular, \(Q(k,F^3(z))\ne0\) everywhere on this entire bulk annulus. The unique top lift satisfying

\[
Q(k,\Omega(z))=d(z)=1
\tag{14}
\]

is therefore holomorphic there. Its norm in the fixed root frame is bounded by a fixed power of \(L\), because (10) and (12) bound it by \(CP_L(y)^4\). On each fixed circle near \(y=Y\), it is bounded independently of \(L\).

This proves the needed zero-free gauge instead of assuming it from compact convergence on the terminal component. It permits zeros in the remaining logarithmic-width layer next to that component; the subsequent transport estimate does not use a gauge in that layer.

## One bounded Fourier constant controls the far bulk

The kernel is fixed by monodromy. Hence the normalized lift in (14) satisfies \(\Omega(z+1)=e^N\Omega(z)\) exactly, and

\[
b(z)=e^{-zN}\Omega(z)
\tag{15}
\]

is a holomorphic one-periodic vector on (13). Its last coordinate is one. Since \(e^{-zN}\) is a degree-three polynomial, there is a fixed exponent \(M_1\) such that

\[
\|b(z)\|\le CL^{M_1}
\]

on a fundamental rectangle in (13). On the fixed line \(y_0=Y+1\), the bound is a constant. Put

\[
y_1=L-A\log L-1,
\qquad
\gamma=\int_0^1b(x+iy_0)\,dx.
\tag{16}
\]

The Fourier constant \(\gamma\) is bounded independently of \(L\), and its last coordinate equals one. Estimating positive Fourier coefficients on \(y_0\) and negative coefficients on \(y_1\) yields, for \(y_0+1\le y\le y_1-1\),

\[
\boxed{
\|b(z)-\gamma\|+\|b'(z)\|
\le Ce^{-2\pi(y-y_0)}
 +CL^{M_1}e^{-2\pi(y_1-y)}.
}
\tag{17}
\]

The derivative has the same bound after changing the constant, by summing the differentiated geometric series. The bound is uniform in the real part of \(z\).

At \(y=L/2\), (17) is exponentially small in \(L\). The exact contact equation in this gauge reads

\[
Q(b,Nb+b')=0.
\]

Since \(N\) and \(\gamma\) are bounded, it follows that \(|Q(\gamma,N\gamma)|\le Ce^{-cL}\). Write \(\gamma=(a_0,b_0,c_0,1)^t\), and replace it by

\[
\widehat\gamma=(a_0,c_0^2/2,c_0,1)^t.
\tag{18}
\]

Then \(\|\widehat\gamma-\gamma\|\le Ce^{-cL}\), and \(Q(\widehat\gamma,N\widehat\gamma)=0\) exactly. This constructs one exact horizontal regular orbit with bounded parameters; it does not assume that the original untwisted flag was constant.

## Comparison with the positive regular orbit

Set \(\tau=c_0\) and \(\kappa=a_0-c_0^3/6\). Both are uniformly bounded. The comparison top lift and flag are

\[
\Omega_0(z)=e^{zN}\widehat\gamma
=\left(
\frac{(z+\tau)^3}{6}+\kappa,
\frac{(z+\tau)^2}{2},z+\tau,1
\right)^t,
\]

\[
F_0^3=\mathbf C\Omega_0,
\qquad F_0^2=\langle\Omega_0,N\Omega_0\rangle.
\tag{19}
\]

These are the [exact regular-orbit formulas](period-regular-orbit-endpoint.md#metric-and-middle-arrow). With \(t=y+\operatorname{Im}\tau\) and \(a=-2\operatorname{Im}\kappa\), they give

\[
h_0=H(\Omega_0,\Omega_0)=a+\frac43t^3,
\qquad
D_0=h_0'^2-h_0h_0''.
\tag{20}
\]

Uniformly for these bounded parameters and for large \(y\),

\[
h_0\asymp y^3,\qquad D_0\asymp y^4,
\qquad G_0:=\frac{D_0}{4h_0}\asymp y.
\tag{21}
\]

Thus the orbit is polarized there, its two Hodge arrows are \(O(1/y)\), and the [nilpotent norm estimate](period-regular-orbit-endpoint.md#nilpotent-norm-and-endpoint-disappearance) gives

\[
\|N\|_{h_{F_0(z)}}\le\frac Cy.
\tag{22}
\]

The comparison is also polynomially controlled in the fixed root coordinates. Let

\[
s_0=\frac{H(N\Omega_0,\Omega_0)}{h_0},
\qquad \eta_0=N\Omega_0-s_0\Omega_0.
\]

One has \(|s_0|=O(1/y)\), \(H(\eta_0,\eta_0)=-G_0\), \(\|\Omega_0\|=O(y^3)\), and \(\|\eta_0\|=O(y^2)\). The real Hodge frame formed from \(\Omega_0/\sqrt{h_0}\) and \(\eta_0/\sqrt{G_0}\) therefore has matrix norm and inverse norm at most \(Cy^{3/2}\).

Choose a fixed sufficiently large \(B>0\), and evaluate at

\[
y_*=y_1-B\log L
=L-(A+B)\log L-1.
\tag{23}
\]

Equation (17), followed by (18), makes both \(b-\widehat\gamma\) and \(b'\) at this point \(O(L^{-10})\), after choosing \(B\) with \(2\pi B>M_1+10\). Applying \(e^{zN}\) to these errors costs at most \(CL^3\).

For clarity, this controls the full flag, not only its top line. Put \(V=\Omega'\) and \(V_0=N\Omega_0\). Normalize the actual vectors by the comparison quantities:

\[
\frac{\Omega}{\sqrt{h_0}},
\qquad
\frac{V-s_0\Omega}{\sqrt{G_0}}.
\tag{24}
\]

In the comparison Hodge frame, their errors from the corresponding vectors of \(F_0\) are bounded by \(CL^4L^{-10}\). They remain independent. Horizontality then identifies their span with the actual \(F^2\); symplectic orthogonality determines \(F^1\). The actual flag is consequently \(O(L^{-6})\)-close to \(F_0\) in a fixed period-domain chart.

The two Hodge metrics are uniformly equivalent there. Combining (22) and (23) gives

\[
\boxed{\|N\|_{h_{iy_*}}\le C/L.}
\tag{25}
\]

This step handles the possibility that the actual monodromy approaches a lower-rank stratum in the far normalization. No lower bound for its far-end square or cube is used.

## The remaining logarithmic layer

The conformal distance from \(y_*\) to the far endpoint is \((A+B)\log L+1\). The source hyperbolic distance from that circle to the fixed far cutoff \(y=L-1\) is only

\[
\int_{y_*}^{L-1}\lambda_L(y)\,dy
=O(1+\log\log L).
\tag{26}
\]

Apply (8) to the induced operator norm of the flat operator \(N\). Equations (25) and (26) prove (2).

A different lifted crossing path can insert a power of \(e^N\). It commutes with \(N\), so the operator being transported is unchanged. The proof needs one short geometric crossing and does not bound every possible full transition matrix.

## Application to the terminal three-conifold attachment

Consider the specified single-C5 split: the positive root has two original conifolds and two MUM boundaries, with profile \((a,b)=(1,1)\), and an attached terminal zero-outer C3 has middle degree one. At their common edge, the exact matrix on the positive root is positive regular MUM. The terminal component sees its inverse.

The positive root is absolutely irreducible. The [carrier lattice retention theorem](period-carrier-lattice-compactness.md#rank-and-jordan-retention) retains the actual regular type and sign in its convergent pure normalization. Thus the retained regular-end hypothesis of (2) holds, after a bounded-degree cover if a finite scalar part must be removed.

The proposed terminal limit retains a nonidentity positive rank-one transvection in its irreducible middle factor. At a fixed terminal cutoff its logarithm therefore has Hodge norm bounded below by a positive constant. But that logarithm is the limit of the normalized opposite operator \(-N_j\), whose norm tends to zero by (2). This is a contradiction.

Hence this precise polarized attachment is excluded. The exact invariant kernel line of the terminal group, and its outer limiting position, are consistent with the setup but are not needed for the final contradiction. No statement that this line must enter the middle plane is asserted.

As a direct corollary, among the two shapes in the [single-five-conifold branch theorem](period-single-five-conifold-branch.md), only the unsplit five-conifold carrier with profile \((a,b)=(1,2)\) remains. The split shape is exactly the retained-regular-root attachment excluded above.

The result treats an actual long collar with a retained regular end and a retained nonidentity opposite end. The earlier finite models lose the full regular monodromy at their constant end and therefore do not satisfy its hypothesis. No new annulus model, global smoothing, Hurwitz-reachability claim, or classification of other single-C5 through C8 trees is supplied here.

All new scalar and Fourier estimates are proved above. The accepted exact-orbit formulas are used as inputs; no previous certificate was rerun and no Batch 35 or Batch 36 file was changed.
