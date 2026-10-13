# Logarithmic parameter decay on the null plaque

## Result

The actual Ricci-flat parameter estimates imply that its logarithmic potential velocity becomes constant along the measured null plaques in averaged logarithmic time. This follows from the existing \(O(t)\) plaque variance of the potential, together with the new one-sided acceleration bound; no regularity of the ambient measurable line is assumed.

Use the residual Calabi–Yau setting, and write
\[
\omega_t=\theta_D+t\omega+dd^c\phi_t,\qquad
P=\theta_D+dd^c\phi_P,\qquad
R=P^2.
\]
Here \(D\) is the fixed relative-interior null class, \(P\) has Hölder potentials, \(R\) is laminar, and \(P\wedge R=0\). Normalize \(\phi_t\) to have zero mean against the fixed Calabi–Yau probability measure. Put
\[
\psi_t=\phi_t-\phi_P,\qquad
v_t=t\partial_t\phi_t,\qquad
u_t=t^2\partial_t^2\phi_t.
\tag{1}
\]

The actual estimates in [quotient-null-ricci-parameter.md](quotient-null-ricci-parameter.md) give
\[
\|\phi_t\|_\infty+\|v_t\|_\infty\le M,\qquad
u_t\le M
\quad(0<t<t_0),
\tag{2}
\]
after enlarging \(M\). These use the established bounded potentials and bounded diameter of the Ricci-flat family. The quantitative null-current energy estimate in [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md#quantitative-energy-near-the-face) gives
\[
\int_Xd\psi_t\wedge d^c\psi_t\wedge R\le Ct.
\tag{3}
\]

Fix one uniformly laminar local subcurrent \(S\le R\), represented by graph disks
\[
S=\int[\iota_a(\Delta)]\,d\nu(a),
\]
with finite transverse measure on the chosen smaller box. For a fixed \(0<r<1\), let \(dA_r\) be normalized area measure on \(\Delta_r\), and define
\[
\mathcal V_t=
\int\int_{\Delta_r}
\left|v_t(\iota_a(z))-
\int_{\Delta_r}v_t(\iota_a(w))\,dA_r(w)\right|^2
dA_r(z)\,d\nu(a).
\tag{4}
\]

**Theorem.** For this fixed box and \(r\), there are constants \(C_r,T_r>0\) such that
\[
\boxed{\displaystyle
\int_0^T\mathcal V_t\,\frac{dt}{t}
\le C_rT^{1/3}}
\qquad(0<T<T_r).
\tag{5}
\]
In particular, the plaque variance of the logarithmic parameter velocity is integrable at the collapsing end in logarithmic time. For every \(\varepsilon>0\),
\[
\int_{\{0<t<T:\,\mathcal V_t>\varepsilon\}}\frac{dt}{t}
\le \frac{C_r}{\varepsilon}T^{1/3}.
\tag{6}
\]
The constants depend on the chosen box; no uniform control over all boxes is asserted.

## Temporal variation estimate

Set \(s=\log t\) and
\[
F(s,x)=\psi_{e^s}(x),\qquad V(s,x)=v_{e^s}(x).
\]
Although \(\phi_P\) is only Hölder, it is independent of \(s\). Thus
\[
F_s=V,\qquad V_s=v_{e^s}+u_{e^s}\le 2M,\qquad |V|\le M.
\tag{7}
\]
For every interval \(I=[a,b]\) of length at most three,
\[
\int_I|V_s(s,x)|\,ds
\le 2\int_I(V_s)_+\,ds+|V(b,x)-V(a,x)|
\le 12M+2M.
\tag{8}
\]
Consequently \(V(\,\cdot\,,x)\) has uniformly bounded variation on every such interval, with a bound independent of \(x\) and of its position near \(s=-\infty\).

For \(0<h<1/2\), put
\[
D_hF(s,x)=\frac{F(s+h,x)-F(s,x)}h.
\]
On an interval \(I\) of length one, whose enlargement by \(h\) lies in the parameter range, Fubini and (8) give
\[
\begin{aligned}
\int_I|D_hF(s,x)-V(s,x)|\,ds
&\le \frac1h\int_0^h\int_I
|V(s+\rho,x)-V(s,x)|\,ds\,d\rho\\
&\le C h.
\end{aligned}
\tag{9}
\]
Both \(D_hF\) and \(V\) have absolute value at most \(M\), so
\[
\int_I|D_hF(s,x)-V(s,x)|^2\,ds\le Ch.
\tag{10}
\]
This is the step for which the new one-sided acceleration estimate is essential. Bounded potentials alone do not bound the variation of their parameter derivative.

## Plaque interpolation

Let
\[
d\eta(a,z,w)=d\nu(a)\,dA_r(z)\,dA_r(w),\qquad
f(s,a,z,w)=F(s,\iota_a(z))-F(s,\iota_a(w)).
\]
The disk Poincaré inequality, (3), and the uniform graph geometry imply
\[
\int|f(s,a,z,w)|^2\,d\eta\le C_re^s.
\tag{11}
\]
The equality between pairwise square difference and twice the variance identifies
\[
\int|f_s(s,a,z,w)|^2\,d\eta=2\mathcal V_{e^s}.
\tag{12}
\]

Take \(I=[S-1,S]\). Applying (10) to each of the two plaque points and integrating against the finite measure \(\eta\) yields
\[
\int_I\int|f_s-D_hf|^2\,d\eta\,ds\le C_rh.
\tag{13}
\]
On the other hand, (11) gives
\[
\begin{aligned}
\int_I\int|D_hf|^2\,d\eta\,ds
&\le \frac2{h^2}\int_I\int
\bigl(|f(s+h)|^2+|f(s)|^2\bigr)\,d\eta\,ds\\
&\le C_r\frac{e^S}{h^2}.
\end{aligned}
\tag{14}
\]
Equations (12)–(14) imply
\[
\int_{S-1}^{S}\mathcal V_{e^s}\,ds
\le C_r\left(h+\frac{e^S}{h^2}\right).
\tag{15}
\]
Choose \(h=e^{S/3}\) for \(S\) sufficiently negative. Then
\[
\int_{S-1}^{S}\mathcal V_{e^s}\,ds\le C_re^{S/3}.
\tag{16}
\]
Summing (16) over the intervals \([S-j-1,S-j]\), \(j\ge0\), proves (5). Chebyshev's inequality gives (6). \(\square\)

## Simultaneous meaning

The accepted transverse-pair coverage supplies countably many uniformly laminar carriers covering the trace measure of \(R\) almost everywhere. Applying (5) to each fixed carrier gives its own tail estimate. A diagonal selection therefore gives a sequence \(t_j\downarrow0\) for which the velocity variance tends to zero on every member of any prescribed countable carrier cover.

More explicitly, given finitely many boxes and \(\varepsilon>0\), the logarithmic measure of times below \(T\) at which at least one of their variances exceeds \(\varepsilon\) tends to zero as \(T\downarrow0\). Each interval \([\log T-1,\log T]\) still has length one, so sufficiently small such intervals contain a time at which every one of those finitely many variances is at most \(\varepsilon\). Choosing successively more boxes and smaller \(\varepsilon\) produces the sequence.

This proves decay for the velocity along the measured plaques. It does not bound its transverse Hessian, the Ricci-flat harmonic endomorphism \(B_t=\omega_t^{-1}(t\dot\omega_t)\), or the ambient derivatives of a spectral projector. In particular, it does not upgrade the measured line to a coherent holomorphic subsheaf. Those are separate regularity requirements.
