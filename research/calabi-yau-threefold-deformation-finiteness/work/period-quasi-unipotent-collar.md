# A finite-phase constraint on a rank-one quasi-unipotent collar

Date: 2026-10-14. Status: a finite-cover extension of the actual [rank-one collar estimate](period-rank-one-collar.md), with an additional quantitative restriction on the top Hodge character. It applies to finite annuli and includes either sign of the rank-one logarithm. In the mixed order-six case, a trivial top character forces the unipotent logarithm to be exponentially small in a Hodge-normalized frame. A nonvanishing monodromy anchor at the other end excludes that character.

## Cover estimate

Let \(\Phi:S_L\to D\) be a polarized horizontal period map of weight three and Hodge numbers \((1,1,1,1)\), where

\[
S_L=\{z=x+iy:0<y<L\},\qquad
\Phi(z+1)=T\Phi(z).
\]

Suppose that, for an integer \(m\ge1\),

\[
T^m=e^K=I+K,
\qquad K^2=0,
\qquad \operatorname{rank}K\le1.
\tag{1}
\]

Set

\[
N=K/m,\qquad S=T e^{-N}.
\tag{2}
\]

These are the commuting unipotent and finite parts: \(S^m=I\), \([S,N]=0\), and \(T=S e^N\). The logarithm is of the form \(N=\sigma v v^tJ\), with \(\sigma\in\{1,-1\}\), or is zero.

Write \(R(z)=\min\{y,L-y\}\), and measure the outer arrow \(\alpha\) on the Euclidean coordinate vector \(\partial/\partial z\). There are constants \(C,c,R_0>0\), independent of \(m,L,T,\Phi\), such that

\[
\boxed{\quad
|\alpha(z)|\le\frac C m e^{-cR(z)/m},
\qquad R(z)\ge mR_0.
\quad}
\tag{3}
\]

The outer energy of the central cylinder consequently satisfies

\[
\int_{\{R(z)\ge R\}/\mathbf Z}|\alpha|^2\,dx\,dy
\le\frac C m e^{-cR/m},\qquad R\ge mR_0.
\tag{4}
\]

Indeed, the degree-\(m\) annular cover has circumference \(m\). In the coordinate \(w=z/m\), its circumference is one, its height is \(L/m\), and its monodromy is \(T^m\). Its outer coefficient is \(\alpha_w=m\alpha_z\). Applying the rank-one theorem at depth \(R/m\) gives (3), and integration gives (4). Thus bounded finite order \(m\le M\) only changes the uniform exponential scale from \(R\) to \(R/M\).

## Quantitative untwisting

Fix \(z_0\), put \(R=R(z_0)\), and normalize \(\Phi(z_0)\) to the fixed flag \(F_*\) by a real symplectic transformation. Use the Euclidean metric equal to its Hodge metric. The rank-one estimate on the cover gives

\[
\|K\|_{\mathrm F}\le C m/R,
\qquad
\|N\|_{\mathrm F}=\|v\|^2\le C/R.
\tag{5}
\]

The same uniform-chart argument applies to the rectangle

\[
0\le\operatorname{Re}u\le m,
\qquad |\operatorname{Im}u|\le aR,
\qquad u=z-z_0,
\]

for a fixed sufficiently small \(a>0\). Its period-domain image has diameter at most \(C(a+m/R)\), and \(\|uN\|\le C(a+m/R)\). Hence

\[
\Psi(u)=e^{-uN}\Phi(z_0+u)
\tag{6}
\]

stays in one uniformly bounded affine chart of the compact dual when \(R\ge mR_0\). It satisfies the exact identities

\[
\Psi(u+m)=\Psi(u),
\qquad
\Psi(u+1)=S\Psi(u).
\tag{7}
\]

Choose a fixed affine normalization of its top-line representative \(b(u)\), with \(b(0)=\Omega_*\), where \(\Omega_*\) is the fixed unit top vector. The vector \(b\) is \(m\)-periodic and uniformly bounded. Its Fourier series therefore gives, uniformly for real \(x\),

\[
\|b'(x)\|\le\frac C m e^{-cR/m},
\qquad
\|b(1)-b(0)\|\le\frac C m e^{-cR/m}.
\tag{8}
\]

The actual top representative is \(e^{uN}b(u)\). The horizontal contact equation gives

\[
0=Q(\Omega_*,N\Omega_*+b'(0)),
\qquad
\boxed{\quad
|Q(v,\Omega_*)|^2\le\frac C m e^{-cR/m}.
\quad}
\tag{9}
\]

These formulae keep track of the covering factor. They neither assume an infinite punctured disk nor invoke a nilpotent-orbit constant depending on the particular period map.

## A single top character throughout the deep collar

Fix an upper bound \(m\le M\). In the frame at \(z_0\), the short-circle Schwarz bound puts \(T\) in a bounded neighborhood of the compact stabilizer of \(F_*\). Equation (5) therefore bounds \(S=T e^{-N}\) and its inverse uniformly. The operators \(S^k\), \(0\le k<m\), and all their spectral projectors are uniformly bounded as well. Constants in this section may depend on \(M\).

By (7), \(b(1)\) spans \(S\Omega_*\). Let \(\ell\) be the affine normalizing functional and set \(a=\ell(S\Omega_*)\). This scalar is bounded above and away from zero. Equation (8) gives

\[
\|S\Omega_*-a\Omega_*\|
\le\varepsilon,
\qquad
\varepsilon=\frac{C_M}{m}e^{-cR/m}.
\tag{10}
\]

For each \(m\)-th root of unity \(\lambda\), let

\[
P_\lambda=\frac1m\sum_{k=0}^{m-1}\lambda^{-k}S^k.
\tag{11}
\]

This is the projector to \(\ker(S-\lambda I)\), and is zero if \(\lambda\) is absent from the spectrum. Put \(B=\max_\lambda\|P_\lambda\|\), which is uniformly bounded. There are at most four nonzero projectors. Since their sum is the identity, at least one satisfies \(\|P_\lambda\Omega_*\|\ge1/4\). Applying that projector to (10) gives \(|\lambda-a|\le4B\varepsilon\).

Distinct roots in the spectrum have a positive gap bounded below in terms of \(M\). For sufficiently large \(R/m\), the selected \(\lambda\) is unique. For every other eigenvalue \(\mu\),

\[
(\mu-a)P_\mu\Omega_*=P_\mu(S\Omega_*-a\Omega_*),
\]

so the spectral gap gives

\[
\boxed{\quad
\|\Omega_*-P_\lambda\Omega_*\|
\le\frac{C_M}{m}e^{-cR/m}.
\quad}
\tag{12}
\]

If \(S\) has only one eigenvalue, (12) is immediate. Thus the top line is exponentially close to a single finite-part eigenspace, even though the finite part need not be the identity.

There is one selected eigenvalue for the entire connected central annulus \(\{R(z)\ge mR_1(M)\}/\mathbf Z\). To see this without choosing a global affine lift, use the continuous ratios

\[
\frac{\|P_\lambda\Omega(z)\|_{h_z}}{\|\Omega(z)\|_{h_z}}.
\tag{13}
\]

For sufficiently large \(R_1\), the selected ratio is greater than \(3/4\), and all other ratios are less than \(1/4\). The ratios are invariant under rescaling \(\Omega\), and are unchanged by deck translation because \(P_\lambda\) commutes with \(T\) and the Hodge metric is equivariant. The unique selected eigenvalue is therefore locally constant, and hence constant on the connected deep collar.

This also gives actual finite-character matching for constant top-line component limits. At a fixed sufficiently deep point of either component, compact convergence of the flags and monodromy matrices identifies the selected eigenvalue with that component's finite top character. The characters on the two sides consequently agree in one annular orientation, or are inverse when each puncture uses its own positive peripheral orientation. No bounded transition between the two component frames is required. The conclusion is about the character; it does not identify the two projective top lines.

## Pure finite monodromy controls the whole flag

If \(K=0\), so \(T^m=I\), the same argument applies to every affine coordinate of the full flag without any untwisting. In a frame normalized at the point in question,

\[
\boxed{\quad
\|d\Phi(z)\|_D\le\frac C m e^{-cR(z)/m},
\qquad R(z)\ge mR_0.
\quad}
\tag{13a}
\]

Here the differential is measured against the Euclidean source metric and the fixed invariant period-domain metric. Thus both the outer and middle arrows decay exponentially. The proof uses a fixed affine chart of the full compact-dual flag variety, rather than only the top-line chart; the bounded-chart and Fourier arguments are identical.

This yields actual diameter control in the period domain:

\[
\boxed{\quad
\operatorname{diam}_D
\Phi\bigl(\{z:R\le\operatorname{Im}z\le L-R\}\bigr)
\le C e^{-cR/m},
\qquad R\ge mR_0.
\quad}
\tag{13b}
\]

Indeed \(\Phi(z+m)=\Phi(z)\), so any two points can be joined using an angular segment of length at most \(m\) and a vertical segment inside the central strip. Integrating (13a) along the vertical segment is bounded by twice the integral from \(R\) to infinity of \((C/m)e^{-ct/m}\). The angular segment obeys the same bound. This is a full-flag no-neck conclusion, with distance measured in the complete invariant target metric. It is stronger than equality of finite top characters.

## A real two-plane forbids its own top phase unless the logarithm is tiny

Assume \(N\ne0\). Since \(S\) commutes with \(N=\sigma v v^tJ\),

\[
Sv=s v,\qquad s\in\{1,-1\}.
\tag{14}
\]

Indeed conjugating the rank-one formula gives \((Sv)(Sv)^tJ=vv^tJ\); the real vectors must differ by a sign. If \(m\) is odd, only \(s=1\) is possible.

Suppose that the real eigenspace

\[
W_s=\ker(S-sI)\subset V_{\mathbf R}
\]

has dimension two. If the selected top phase in (12) is \(s\), then

\[
\boxed{\quad
\|N\|_{\mathrm F}\le\frac{C_M}{m}e^{-cR/m},
\qquad
\|K\|_{\mathrm F}\le C_M e^{-cR/m}.
\quad}
\tag{15}
\]

Here all norms are in the frame normalized by the period flag at the point in question. This is a pointwise dichotomy: either the top phase differs from the sign on the vanishing vector, or the rank-one logarithm is exponentially small. It is stronger than the automatic bound \(\|K\|\le Cm/R\).

To prove it, put \(u=P_s\Omega_*\). By (12), \(u\) is close to the fixed polarized vector \(\Omega_*\). The real and imaginary parts of \(u\) are independent and span \(W_s\); otherwise \(u\) would be a complex multiple of a real vector and would have zero polarization norm. Thus \(W_s\) is close to the real polarized top plane \(\langle\operatorname{Re}\Omega_*,\operatorname{Im}\Omega_*\rangle\). On that fixed plane the real-linear map \(q\mapsto Q(q,\Omega_*)\) is an isomorphism to \(\mathbf C\). Consequently, uniformly for all real unit vectors \(q\in W_s\),

\[
|Q(q,\Omega_*)|\ge c_0>0
\tag{16}
\]

once \(R/m\) is sufficiently large. Apply this to \(q=v/\|v\|\). Equation (9) and \(\|N\|_{\mathrm F}=\|v\|^2\) give (15).

The argument explicitly uses \(\dim_{\mathbf R}W_s=2\). For a purely unipotent collar, \(S=I\) and its fixed space has dimension four; the vanishing vector can occupy the middle Hodge plane while the top phase is necessarily one. No contradiction is asserted in that case.

## The mixed order-six node

For the crossing construction,

\[
Q=A^{-1}R,\qquad A^6=I,\qquad [A,R]=I,
\qquad R=I+N_r,
\]

and

\[
Q^6=I+6N_r.
\tag{17}
\]

The finite and logarithmic parts are therefore

\[
S=A^{-1},\qquad N=N_r,
\qquad s=1,
\]

with

\[
\ker(S-I)=F^\perp,
\qquad
\operatorname{Spec}(S|_F)=\{e^{\pi i/3},e^{-\pi i/3}\}.
\tag{18}
\]

The fixed plane \(F^\perp\) has real dimension two. All these identities survive arbitrary simultaneous real symplectic conjugation; the inverse node has the same fixed plane and opposite logarithmic sign.

Hence, if a long \(Q\)-collar has selected top phase one, (15) gives at its central circle

\[
\boxed{\quad
\|\log Q^6\|_{h,\mathrm F}
\le C e^{-cL/12}.
\quad}
\tag{19}
\]

The constants have been renamed; the displayed denominator records \(R=L/2\) and \(m=6\). Since \((Q^6-I)^2=0\), this is also a bound on \(\|Q^6-I\|\). The fixed finite eigenvalues alone do not prevent such contraction. Equation (19) identifies the much stronger contraction rate that the top phase one would require of an actual horizontal collar.

Suppose now that one endpoint component supplies a nonzero normalized limit of \(\log Q^6\). A crossing path with bounded angular increment has hyperbolic length \(O(\log L)\). The Schwarz estimate and Cartan decomposition compare its endpoint and midpoint Hodge norms by powers of \(L\). Thus there are fixed \(a,b>0\) such that

\[
\|\log Q^6\|_{h,\mathrm F}\ge aL^{-b}
\tag{20}
\]

at the midpoint. This is incompatible with (19) as \(L\to\infty\). An extra integer twist acts by a power of \(T\) on the vanishing vector, and (14) shows that it only changes its sign; its norm is unchanged. No bound on a lifted twist is required for (20).

Consequently, in an anchored degenerating \(Q\)-collar, the selected top phase is eventually a primitive sixth root rather than one. Any adjacent constant top-line component limit must have that nontrivial finite character. If its normalized \(Q\)-monodromy becomes semisimple, its polarized top line lies in the nonreal eigenplane \(F_{\mathbf C}\), which is then its outer real Hodge plane. The two possible primitive eigenvalues are further distinguished by the polarization convention; the phase-one exclusion does not need that choice.

This supplies a grading restriction for the exterior side of the mixed node: a proposed constant root with top line in the fixed plane \(F^\perp_{\mathbf C}\) cannot be joined across an anchored shrinking \(Q\)-collar. If both endpoint logarithms vanish and no polynomial lower bound is available, (19) remains only a necessary exponential-smallness condition. Extending the anchor through a larger degenerating tree is a separate question.

More generally, suppose a family of degenerating trees has maximal collar height \(L_{\max}\), and a rank-one mixed edge \(e\) of height \(L_e\) satisfies the phase and two-dimensional-eigenspace hypotheses of (15). If some independent argument supplies, at its midpoint,

\[
\|\log T_e^{m_e}\|_{h,\mathrm F}\ge aL_{\max}^{-b},
\qquad m_e\le M,
\]

then the local estimate forces

\[
\boxed{\quad L_e\le C_M\bigl(1+\log L_{\max}\bigr).\quad}
\tag{21}
\]

This follows by taking logarithms of the polynomial lower bound and the exponential upper bound. In particular, an edge with \(L_e/\log L_{\max}\to\infty\), including a globally longest edge, cannot have that top phase. The statement assumes the polynomial lower bound; it does not establish an arithmetic anchor or propagate one through additional components.
