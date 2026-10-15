# An explicit two-cusp contact model

Date: 2026-10-16. Status: a polarized horizontal CY-type variation on every finite disk with two original infinite conifold cusps, with exact monodromy and singular-value formulae. It has exponentially small second monodromy direction as the outgoing annulus length grows. A separate calculation excludes a particular affine-period attempt to preserve two comparable directions. These are explicit-model statements; the general disk obstruction belongs to [the two-cusp disk argument](period-two-cusp-disk-anchor.md).

## Polarized model on a large disk

Use coordinates \(\Omega=(X_1,X_2,F_1,F_2)^t\), the form

\[
Q((X,F),(Y,G))=X\cdot G-F\cdot Y,
\]

and polarization \(S=-J\). Fix \(R\ge2\), put

\[
s=\frac{i}{2\pi},\qquad
A=\frac{8R^2}{\pi},\qquad
B=\frac{2\log(2R)+3}{\pi},
\]

and, on the universal cover of \(\{|z|<R\}\setminus\{-1,1\}\), set

\[
\begin{aligned}
X_1&=z+1,& X_2&=z-1,\\
F_1&=s\bigl[(z+1)\log(z+1)-z^2/2\bigr]
       +iA/4-iBz/4,\\
F_2&=s\bigl[(z-1)\log(z-1)+z^2/2\bigr]
       -iA/4-iBz/4.
\end{aligned}
\tag{1}
\]

Direct differentiation gives

\[
Q(\Omega,\Omega')=0.
\tag{2}
\]

Thus \(F^3=\mathbf C\Omega\) and \(F^2=\langle\Omega,\Omega'\rangle\) define a horizontal symplectic flag. The vectors are independent because the determinant of their \(X\)-coordinates is two.

The top polarization norm is the single-valued function

\[
H=iQ(\Omega,\bar\Omega)
=A-B|z|^2+
\frac{|z+1|^2\log|z+1|+|z-1|^2\log|z-1|-\operatorname{Re}z^2}{\pi}.
\tag{3}
\]

It is strictly positive on the entire disk. To check this uniformly, write \(r=|z|\) and \(r_\pm=|z\pm1|\). Since \(r_+^2+r_-^2=2r^2+2\) and

\[
u^2\log\!\left(\frac{u}{2R}\right)\ge-\frac{2R^2}{e}
\qquad (u\ge0),
\]

equation (3) gives

\[
\pi H
\ge (4-4/e)R^2+2\log(2R)>0.
\tag{4}
\]

Moreover,

\[
H_{z\bar z}
=\frac{\log|z^2-1|+2}{\pi}-B
\le-\frac1\pi<0.
\tag{5}
\]

The Hermitian Gram matrix of \(\Omega,\Omega'\) has upper-left entry \(H>0\) and Schur complement

\[
H_{z\bar z}-\frac{|H_z|^2}{H}<0.
\]

Hence \(F^2\) has the required signature \((1,1)\), with positive top line and negative middle line. Equations (2), (4), and (5) prove actual horizontality and polarization throughout the stated disk, not only in an asymptotic region.

Continuing around \(-1\) sends \(F_1\mapsto F_1-X_1\), and continuing around \(1\) sends \(F_2\mapsto F_2-X_2\). These are the positive primitive transvections \(I+N_{f_1}\) and \(I+N_{f_2}\), where \(N_v=vv^tJ\). They commute and their vanishing vectors are independent. Thus the disk carries the fixed integral local system with total logarithm

\[
N=N_{f_1}+N_{f_2},\qquad N^2=0,\qquad\operatorname{rank}N=2.
\tag{6}
\]

The original punctures are present all the way to infinite cusp depth. In particular, \(H\) extends as a positive \(C^1\) function across both punctures: the only nonsmooth terms are of the form \(|q|^2\log|q|\). Its first derivative is bounded there, so filling these cusps creates no boundary term in an integration of \(\partial\bar\partial\log H\).

## Exact suppression at the component center

At \(z=0\), choose \(\log1=0\) and \(\log(-1)=i\pi\). Put

\[
D=B-2/\pi=\frac{2\log(2R)+1}{\pi}>0.
\]

Then \(H=A\), \(H_z=0\), and \(H_{z\bar z}=-D\). The real outer and middle planes determined by \(\Omega(0)\) and \(\Omega'(0)\) are symplectically orthogonal. Directly,

\[
N\operatorname{Re}\Omega=-\frac4A\operatorname{Im}\Omega,
\quad N\operatorname{Im}\Omega=0,
\]

\[
N\operatorname{Re}\Omega'=\frac4D\operatorname{Im}\Omega',
\quad N\operatorname{Im}\Omega'=0.
\]

Each real and imaginary pair has equal Hodge norm and is orthogonal. The two nonzero singular values in this Hodge metric are consequently

\[
\boxed{\quad \sigma_1(N)=\frac4D,\qquad
\sigma_2(N)=\frac4A=\frac{\pi}{2R^2}.\quad}
\tag{7}
\]

Also \(|\alpha(0)|^2=D/A\to0\). The outgoing annulus \(2<|z|<R\) has conformal height \(L=(2\pi)^{-1}\log(R/2)\), so the exact second singular value at the fixed component center is \((\pi/8)e^{-4\pi L}\). Thus this construction supplies genuine original cusps and an arbitrarily long outgoing annulus, but it does not supply the polynomial second-direction behavior of the earlier [finite-annulus model](period-positive-rank-two-collar.md). No claim about a prescribed exterior component or a global smoothing is made.

## An affine attempt with comparable leading periods fails

There is a natural different contact curve whose leading invariant periods are proportional to \((1,i)\). Set

\[
X=(q,i(q-1)),\qquad
F=(s q\log q+s,\;si(q-1)\log(q-1))+iC X,
\tag{8}
\]

where \(C\) is an arbitrary constant real symmetric two-by-two matrix. The contact equation holds exactly, and the two cusp monodromies are again positive independent commuting transvections. Nevertheless, no choice of \(C\) makes (8) polarized on \(\{|q|<4\}\setminus\{0,1\}\).

For the proof, put \(\alpha=2\pi C_{11}\), \(\beta=2\pi C_{12}\), \(\gamma=2\pi C_{22}\), and \(q=x+iy\). Its top norm satisfies

\[
h=\pi iQ(\Omega,\bar\Omega)
=|q|^2\log|q|+|q-1|^2\log|q-1|
+x+\alpha|q|^2+\gamma|q-1|^2-2\beta y.
\tag{9}
\]

Positivity near the two cusps forces \(\gamma>0\) and \(\alpha>-1\). Equality is impossible: after the linear term is forced to vanish by positivity in every direction, the negative \(|q|^2\log|q|\) term would dominate. Positivity at \(q=\pm i\) further gives

\[
2|\beta|<\log2+\alpha+2\gamma.
\tag{10}
\]

For every \(|q|=4\), use \(|q-1|\ge3\) in (9), followed by (10) and \(\alpha>-1\). This yields

\[
\begin{aligned}
h(q)-\gamma
&>16\log4+9\log3-4-4\log2+12\alpha\\
&>16\log4+9\log3-16-4\log2>13.29.
\end{aligned}
\tag{11}
\]

On the other hand, polarization would imply \(-\partial\bar\partial\log h\ge0\). The positive cusp limits make \(\log h\) continuously superharmonic after filling both punctures. Its minimum principle contradicts \(h(0)=\gamma<\min_{|q|=4}h(q)\). For an open disk, the same argument uses a circle with radius slightly below four.

This last obstruction concerns precisely (8), including every constant real symmetric correction \(C\). It does not classify arbitrary holomorphic corrections or arbitrary horizontal period maps.
