# A fixed-vector ratio prevents direct Eisenstein-to-root matching

Date: 2026-10-16. Status: a compatibility obstruction for the explicit [Eisenstein terminal family](period-mum-eisenstein-leaf.md), when that family supplies the period map through the entire regular MUM collar to its attachment-side boundary. It cannot match the prescribed zero-outer root through the indefinite attachment collar and a fixed stable attachment core. The estimate is uniform in every value of the Eisenstein parameter for which the model is polarized, including values much larger than the cubic cutoff scale. It does not exclude an arbitrary terminal variation with the same compact-subset limit.

## Exact setting and comparison point

Keep the fixed vectors and marking of the [actual null-radical tree](period-null-radical-braid.md):

\[
k=r+d,\qquad P=I+N_d-N_r,\qquad
N_v=vv^tJ.
\tag{1}
\]

The root has tuple \((Q,W,P)\). Its limiting middle factor is the elliptic representation on \(\langle w,d\rangle\), and its outer factor is trivial. The attachment component has boundaries \(P^{-1},x,C\), where \(x=t+2r\) denotes its original conifold vector and \(C=D\tau_t\tau_{t+r}\) is regular MUM. The terminal component has the three original conifold vectors \(d,t,t+r\) and outgoing matrix \(C^{-1}\).

Let \(L_P\) and \(L_C\) be the full conformal lengths of the two collars. The comparison point \(b_j\) is at a fixed cutoff on the attachment side of the \(C\)-collar. In the terminal cusp coordinate it has

\[
\tau_j=X_j+iY_j,\qquad Y_j\longrightarrow\infty.
\tag{2}
\]

Assume that the actual period flag at this point is supplied by the explicit Eisenstein model, continued through the whole \(C\)-collar. The argument permits arbitrary real \(X_j\), not merely a bounded fundamental strip.

After removing fixed cusp neighborhoods, the root and the three-pointed attachment component have core paths of uniformly bounded hyperbolic length. A path from a fixed root point to \(b_j\) therefore crosses only the \(P\)-collar and these bounded cores. Its length is

\[
O\bigl(1+\log(1+L_P)\bigr).
\tag{3}
\]

It does not cross the \(C\)-collar. This position of \(b_j\) is essential to the conclusion.

## A metric estimate inside the explicit family

In the adapted coordinates \((k,E,\ell)\) of the Eisenstein construction, write

\[
\Omega_R=(z-iR,\xi,1),\qquad V=\partial_\tau\Omega_R,
\qquad H(a,b)=iQ(a,\bar b).
\tag{4}
\]

The construction proves

\[
h:=H(\Omega_R,\Omega_R)>0,\qquad H(V,V)<0,
\qquad Q(k,\Omega_R)=1,\quad Q(k,V)=0.
\tag{5}
\]

These statements hold at every point of its polarized truncation. Put

\[
s=\frac{H(V,\Omega_R)}h,\qquad
\eta=V-s\Omega_R,\qquad
G=-H(\eta,\eta)
=-H(V,V)+|s|^2h>0.
\tag{6}
\]

The vectors \(\Omega_R\) and \(\eta\) span the Hodge lines of types \((3,0)\) and \((2,1)\). For any real vector \(a\), the compatible Hodge norm satisfies

\[
\|a\|_h^2
=2\frac{|Q(a,\Omega_R)|^2}{h}
 +2\frac{|Q(a,\eta)|^2}{G}.
\tag{7}
\]

Since \(Q(k,\eta)=-s\) and \(G\ge |s|^2h\), equations (5)–(7) give

\[
\|k\|_h^2\le\frac4h,
\qquad
\|d\|_h^2\ge\frac{2|Q(d,\Omega_R)|^2}{h}.
\tag{8}
\]

Consequently

\[
\boxed{\quad
\frac{\|k\|_h}{\|d\|_h}
\le\frac{\sqrt2}{|Q(d,\Omega_R)|}.
\quad}
\tag{9}
\]

The common factor \(h\), and hence the parameter \(R\), has disappeared. This is why the estimate remains valid for \(R\gg Y^3\), or close to the positivity threshold. Only positivity and the strict negative derivative norm in (5) are used.

## The actual cusp gives a quadratic denominator

The quotient boundary of \(C^{-1}\) is the positive transvection in direction \(3q\), where, in the fixed quotient basis \((e,f)\),

\[
q=(1,-1),\qquad d=e=(1,0),\qquad\omega(d,q)=-1.
\tag{10}
\]

Choose a real symplectic cusp basis \((q,p)\), with \(p=(0,1)\). Thus the quotient of \(d\) is \(q+p\). A further real parabolic change of frame can add a fixed multiple of \(k\) to \(d\); it does not change its nonzero \(p\)-coefficient.

In this cusp coordinate the Eisenstein differential is

\[
d\xi=f(\tau)\binom\tau1\,d\tau,
\qquad
f(\tau)=a+\sum_{n\ge1}a_n e^{2\pi i n\tau/h_c},
\qquad a\ne0,
\tag{11}
\]

where \(h_c\) is the fixed cusp width. The nonzero constant term is the exact extension residue. Integrating the Fourier series gives periodic functions \(F_1,F_2\), exponentially small as \(Y\to\infty\), such that

\[
\begin{aligned}
\xi_p(\tau)&=a\tau+c_p+F_1(\tau),\\
\xi_q(\tau)&=\frac a2\tau^2+c_q+	au F_1(\tau)-F_2(\tau).
\end{aligned}
\tag{12}
\]

Their bounds are uniform for every real part of \(\tau\), by periodicity. It follows from (10)–(12) that

\[
Q(d,\Omega_R)
=-\frac a2\tau^2+O(1+|\tau|),
\tag{13}
\]

uniformly on \(\{\operatorname{Im}\tau\ge Y_0\}\). The expression is independent of \(R\), because \(Q(d,k)=0\). Since \(|\tau|\ge Y\), there are fixed positive constants such that

\[
|Q(d,\Omega_R)|\ge cY^2
\tag{14}
\]

for all sufficiently large \(Y\), all real parts of \(\tau\), and every admissible \(R\).

Combining (9), (14), and \(r=k-d\) proves

\[
\boxed{
\frac{\|k\|_h}{\|d\|_h}\le\frac C{Y^2},\qquad
\left|\frac{\|r\|_h}{\|d\|_h}-1\right|
\le\frac C{Y^2}.}
\tag{15}
\]

In particular the ratio at the attachment-side endpoint of the explicit model tends to one.

An arbitrary integral twist at the \(C\)-boundary changes the lift of \(\tau\) by an integer multiple of \(h_c\), or equivalently applies a power of \(C\) to the transported vectors. Equivariance and the uniform real-part estimate above give the same conclusion. Twists at \(P\) fix both \(r\) and \(d\) exactly.

## The root forces the same ratio to vanish

Normalize the actual root maps at a fixed core point so that they converge to the prescribed polarized root flag and their representations converge to the elliptic middle representation plus the trivial outer plane. The [root reduction](period-zero-tree-reduction.md#an-integral-restriction-on-the-branch-radical) specifies this limit.

The following exact identity makes the disappearing direction explicit:

\[
(WP)^6=(WDR^{-1})^6=R^{-6}=I-6N_r.
\tag{16}
\]

Here \((WD)^6=I\), and \(R=I+N_r\) commutes with \(W,D\). Since the limiting \((W,P)\) pair is \((W_0,D_0)\), equation (16) shows that \(N_r\to0\), hence \(\|r\|_h\to0\). Also \(D=PR\to D_0\), so \(\|d\|_h\) stays bounded above and below by positive constants.

Every normalized direction of \(r\) is fixed by the limiting root group, since the exact root group fixes \(r\). It therefore lies in the outer plane. The limiting direction of \(d\) lies in the elliptic middle plane. Their Hodge angle consequently tends to a right angle. The exact rank-two identity

\[
\|\wedge^2(P-I)\|_h
=\|d\wedge r\|_h^2
\tag{17}
\]

then bounds \(\|r\|_h^2\) from above, up to a fixed factor, at the root point.

The [indefinite collar estimate](period-indefinite-collar.md#annulus-statement), transported from the center of the \(P\)-collar to that root point, gives

\[
\frac{\|r\|_h}{\|d\|_h}
\le C(1+L_P)^A e^{-cL_P}.
\tag{18}
\]

Polynomial transport is sufficient here: every flat vector obeys

\[
|d\log\|v\|_h|\le C\,ds_{\mathrm{hyp}},
\tag{19}
\]

and a half-collar has hyperbolic length \(O(1+\log(1+L_P))\). Constants and exponential rates in (18) absorb the square root from (17).

Apply (19) to both vectors along the path (3). At the attachment-side point \(b_j\),

\[
\boxed{\quad
\frac{\|r\|_{h(b_j)}}{\|d\|_{h(b_j)}}
\le C(1+L_P)^B e^{-cL_P}
\longrightarrow0.
\quad}
\tag{20}
\]

For a degenerating \(P\)-edge this contradicts (15). If \(L_P\) stays bounded while the same root limit is imposed, the qualitative root ratio \(\|r\|/\|d\|\to0\) and bounded transport already give the same contradiction.

## Scope of the exclusion

The explicit Eisenstein terminal family, continued to the far boundary of the entire \(C\)-collar, cannot be matched to the prescribed root through \(P\) and a uniformly bounded attachment core. This remains true for arbitrary admissible \(R\), and for boundary twists. It uses the exact fixed vectors and the original cusps already present in that family; no local obstruction to regular MUM monodromy has been asserted.

If the explicit model describes only convergence or an approximation on the leaf side of the \(C\)-collar, its far endpoint need not satisfy (15). Comparing the root with a point still on the leaf side crosses an additional part of the \(C\)-collar and costs a power of \(L_C\). That loss is compatible with the existing hierarchy \(L_P=O(\log L_C)\), so the present proof does not exclude it.

Likewise, an attachment parameter approaching one of its cusp regions must be treated through its actual source path length. The bounded-core assertion (3) applies to the stated stable three-pointed attachment, with fixed cutoffs; it is not a uniform claim for a differently degenerating source region. A general period map with the same terminal compact-subset limit may have different behavior on the long \(C\)-collar. Such maps, and a full constant-side border model, remain unresolved here.
