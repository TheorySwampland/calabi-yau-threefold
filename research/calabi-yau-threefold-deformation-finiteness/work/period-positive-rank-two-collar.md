# A positive rank-two horizontal collar with polynomial decay

Date: 2026-10-14. Status: an explicit polarized horizontal VHS on a finite annulus. Its rank-two square-zero monodromy is the product of two positive commuting primitive integral transvections after a real symplectic change of frame. Both endpoint limits are constant polarized flags, and its total outer energy tends to zero. Nevertheless, its second monodromy singular value is of order \(L^{-1}\), not exponentially small in the collar length \(L\). The construction does not include the two original conifold punctures of a pair leaf and is not a smoothing of that three-punctured component.

## Explicit map

Use

\[
J=\operatorname{diag}(J_2,J_2),\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
S=-J,
\]

and the reference Hodge vectors

\[
\Omega=(1,i,0,0)^t,\qquad
\eta=(0,0,1,-i)^t,\qquad
F_*^3=\mathbf C\Omega,\quad
F_*^2=\langle\Omega,\eta\rangle.
\]

The Hermitian form \(iQ(\cdot,\overline{\cdot})\) is diagonal on this two-plane, with values \(2,-2\). Put

\[
B=\operatorname{diag}(1,-1),\qquad
K_0=\begin{pmatrix}I_2&B\\B&I_2\end{pmatrix},\qquad
N_0=JK_0.
\tag{1}
\]

Then \(K_0\) is positive semidefinite of rank two, \(N_0^2=0\), and

\[
N_0\Omega=N_0\eta=i(\Omega-\eta).
\tag{2}
\]

Fix \(0<c<1/2\), set \(a=c/L\), and on \(S_L=\{0<\operatorname{Im}z<L\}\) define

\[
\Phi_L(z)=e^{azN_0}F_*,\qquad
\Omega_L(z)=(1+iaz)\Omega-iaz\eta.
\tag{3}
\]

The two-plane \(F^2\) is constant. The top derivative belongs to it, so the full flag map is horizontal; the other transversality condition follows from the constancy of \(F^2\) and symplectic duality. Its top polarization is

\[
iQ(\Omega_L(z),\overline{\Omega_L(z)})
=2(1-2a\operatorname{Im}z)>0.
\tag{4}
\]

Since the fixed \(F^2\) has Hermitian signature \((1,1)\), its orthogonal complement to the positive top line is a negative line. Thus (3) lies in the CY-type period domain everywhere on the strip, with the required opposite outer and middle polarization signs. Its annular monodromy is

\[
T_L=e^{aN_0}=I+aN_0.
\tag{5}
\]

## Energy and singular value

Write \(t=1-2ay\). At \(z=iy\), a normalized Hodge frame on \(F^2\) is

\[
\widehat\Omega=
\frac{(1-ay)\Omega+ay\eta}{\sqrt t},\qquad
\widehat\eta=
\frac{ay\Omega+(1-ay)\eta}{\sqrt t}.
\]

The signs of their Hermitian norms are \(+2,-2\), and they are orthogonal. In this frame,

\[
aN_0\widehat\Omega=aN_0\widehat\eta
=\frac{ia}{t}(\widehat\Omega-\widehat\eta).
\]

Thus the two nonzero singular values of the logarithm, in the Hodge metric at the period flag, and the Higgs coefficients are

\[
\boxed{\quad
\sigma_1(aN_0)=\sigma_2(aN_0)=\frac{2a}{1-2ay},
\qquad
|\alpha|=\frac a{1-2ay},\qquad \beta=0.
\quad}
\tag{6}
\]

The same formula holds for every real part of \(z\), since \(e^{axN_0}\) is real symplectic. With circumference one, the unnormalized outer-arrow energy is exactly

\[
\int_0^1\int_0^L |\alpha|^2\,dy\,dx
=\frac{a^2L}{1-2aL}
=\frac{c^2}{L(1-2c)}\longrightarrow0.
\tag{7}
\]

Any fixed Chern–Weil convention multiplies this by a fixed constant. The other outer arrow has the same norm, and the middle arrow vanishes. At the midpoint,

\[
\sigma_2(aN_0)=\frac{2c}{L(1-c)}.
\tag{8}
\]

In particular, neither \(\sigma_2\) nor \(\|\Lambda^2(aN_0)\|\) is exponentially small in \(L\).

For every bounded source coordinate near the first end, \(\Phi_L(z)\to F_*\). Near the second end, write \(z=iL+w\) with bounded \(w\); then

\[
\Phi_L(iL+w)\longrightarrow e^{icN_0}F_*,
\qquad
F_\infty^3=\mathbf C\bigl((1-c)\Omega+c\eta\bigr).
\tag{9}
\]

Both limits are constant polarized flags and hence have zero outer arrow. They are distinct. Thus adding constant zero-outer endpoint limits does not restore an exponential estimate for the positive rank-two case.

## Fixed integral monodromy

The vectors

\[
u=(0,1,0,1)^t,\qquad v=(-1,0,1,0)^t
\]

are independent primitive integral vectors with \(Q(u,v)=0\), and

\[
N_0=N_u+N_v,\qquad
N_w=ww^tJ,
\qquad
I+N_0=(I+N_u)(I+N_v).
\tag{10}
\]

Let \(\mathcal L=\langle u,v\rangle\), a real Lagrangian plane, and let \(P_{\mathcal L}\) and \(P_{J\mathcal L}\) be the Euclidean orthogonal projections. Define

\[
g_a=\sqrt a\,P_{\mathcal L}+a^{-1/2}P_{J\mathcal L}.
\tag{11}
\]

This is real symplectic, and \(g_aN_0g_a^{-1}=aN_0\). Consequently

\[
\widehat\Phi_L(z)=g_a^{-1}\Phi_L(z)
\]

is a polarized horizontal period map with the fixed integral monodromy \(I+N_0\) on the standard lattice \(\mathbf Z^4\). Returning to the frame \(g_a\) recovers (3). Thus the polynomial behavior is not an artifact of allowing unrelated monodromy conjugacy classes or of omitting an integral local system.

This countermodel concerns a collar and its constant local endpoint limits. It supplies no maps on the pair-of-pants component with two original positive conifold cusps, no prescribed period data on neighboring components, and no global tree smoothing. Those additional puncture and component constraints remain available for excluding the proposed two-conifold branch. The [indefinite rank-two estimate](period-indefinite-collar.md) does not extend to the positive-semidefinite case under the collar hypotheses alone.
