# The boundary cost of the cap root

Date: 2026-10-16. Batch 37. Status: an exact boundary Morse cost, a conditional quantitative bound on the inverse small Levi eigenvalue, and an unconditional exponential loss for solving the odd-power section equation. No sign or inverse bound for the second Levi eigenvalue is assumed.

## Conclusion

Keep the actual compact approximant and the additional simple-connectivity and torsion-free hypotheses of [the cap-root theorem](primitive-elliptic-cap-root.md). Write \(C=X\setminus\operatorname{int}K\), \(N=\partial C\), and let \(A^2\cong H|_C\) be its positive holomorphic root. Its normalized curvature is \(\theta=\omega/2\), and

\[
H^0(C^\circ,A^{2r+1})=0,
\qquad
H^0(C^\circ,A^{2r})\cong H^0(X,H^r).
\tag{1}
\]

For a fixed transported model boundary, one Levi eigenvalue stays strictly negative and the second tends to zero. Relative to \(\theta|_{T^{1,0}N}\), write them as \((-a,b)\), where \(a>0\) and \(b\to0\).

If the actual second eigenvalue is negative everywhere, put \(\varepsilon=-b>0\). The strong boundary Morse inequality and (1) force

\[
\int_C\frac{\theta^3}{6}
\le
\int_N\frac{a-3\varepsilon}{6\varepsilon^2}\,d\mu_\theta.
\tag{2}
\]

Here \(d\mu_\theta\) is the positive boundary density specified below. Along the fixed-core compact sequence, (2) implies

\[
\boxed{\int_N\varepsilon^{-2}\,d\mu_\theta
\ge cH^3-C_0.}
\tag{3}
\]

The constants are uniform for sufficiently close approximants of this fixed boundary. If \(b\ge0\) somewhere, the index-one boundary condition needed for this application fails; no finite boundary cost is asserted in that case. Even when \(b<0\) everywhere, the right-hand side of (2) is not uniformly bounded by smooth convergence.

Independently of that sign, the maximal \(L^2\) operator \(\bar\partial\) on odd powers \(A^k\) has zero kernel, but its squared bottom singular value satisfies

\[
\boxed{\lambda_k\le C_1k^3e^{-c_1k}\qquad(k\text{ odd},\ k\gg1).}
\tag{4}
\]

The constants can also be chosen uniformly along the compact sequence, using a ball in a fixed transported collar. Thus positive curvature on the actual Ricci-flat cap does not supply a uniform solution estimate that would contradict (1).

## The boundary convention

Choose a defining function \(\rho\), negative on the cap, and put

\[
\mathcal L=i\partial\bar\partial\rho\big|_{T^{1,0}N},
\qquad
\theta=\frac{iF_A}{2\pi}=\frac\omega2.
\tag{5}
\]

Use the positive boundary density \(d\mu_\theta=|\theta^2\wedge i\partial\rho|/2\). Equivalently, it is the positive density in the boundary Morse formula after factoring out \(\det_\theta(\theta+t\mathcal L)\). With normalized curvature (5), the factor \((2\pi)^{-3}\) in the unnormalized formula is absorbed by rescaling its characteristic parameter.

For a boundary point \(x\), define

\[
\begin{aligned}
T_q(x)&=\{t>0:\operatorname{index}(\theta+t\mathcal L)=q\},\\
I_q(x)&=\int_{T_q(x)}
\left|\det_\theta(\theta+t\mathcal L)\right|\,dt.
\end{aligned}
\tag{6}
\]

The orientation is chosen so that each \(I_qd\mu_\theta\) is nonnegative. Replacing \(\rho\) by \(f\rho\), with \(f>0\) on \(N\), multiplies the Levi eigenvalues and the density by \(f\), while it divides \(I_q\) by \(f\). Thus the integrated costs do not depend on this choice.

[Berman, Theorem 6.6 and Remark 1.2](https://arxiv.org/pdf/math/0402104), gives the strong inequality through degree one when the boundary has two negative Levi eigenvalues. In the present positive-curvature case it reads

\[
\liminf_{k\to\infty}k^{-3}
\bigl(h^0(C,A^k)-h^1(C,A^k)\bigr)
\ge
\int_C\frac{\theta^3}{6}
+\int_N(I_0-I_1)\,d\mu_\theta.
\tag{7}
\]

The cohomology in (7) uses forms smooth up to the boundary. Its degree-zero part vanishes for odd \(k\) by (1), whether or not every interior section extends smoothly. Applying (7) along odd integers makes its left side nonpositive, so the right side must be nonpositive.

## The two eigenvalue calculation

Choose a \(\theta\)-unitary frame of the complex tangent plane. First suppose

\[
\theta=I_2,\qquad
\mathcal L=\operatorname{diag}(-a,-\varepsilon),
\qquad 0<\varepsilon\le a.
\tag{8}
\]

Then \(T_0=(0,a^{-1})\) and \(T_1=(a^{-1},\varepsilon^{-1})\). Direct integration gives

\[
\begin{aligned}
I_0
&=\int_0^{1/a}(1-at)(1-\varepsilon t)\,dt
=\frac{3a-\varepsilon}{6a^2},\\
I_1
&=\int_{1/a}^{1/\varepsilon}(at-1)(1-\varepsilon t)\,dt
=\frac{(a-\varepsilon)^3}{6a^2\varepsilon^2},\\
I_1-I_0&=\frac{a-3\varepsilon}{6\varepsilon^2}.
\end{aligned}
\tag{9}
\]

Combining (7) and (9) proves (2). In particular, the conformal case \(a=\varepsilon\) would make its right side negative and is impossible for this cap root. More generally, any uniformly bounded total cost in (2) would bound the cap volume.

For a fixed model truncation, smooth Kähler convergence gives uniform constants

\[
0<a_0\le a\le a_1,
\qquad
\int_K\omega^3\le V_0,
\qquad
\int_C\frac{\theta^3}{6}
=\frac{H^3-\int_K\omega^3}{48}.
\tag{10}
\]

Since \((a-3\varepsilon)/(6\varepsilon^2)\le a_1/(6\varepsilon^2)\), (2) and (10) imply (3), with for example \(c=(8a_1)^{-1}\) and \(C_0=V_0/(8a_1)\).

This is an inverse-eigenvalue requirement, not a lower bound for \(\varepsilon\). If an additional estimate \(\varepsilon\ge\kappa>0\) held, the bounded boundary measure would turn (3) into an upper bound for \(H^3\). The available convergence gives the opposite type of information: \(\|\varepsilon\|_\infty\to0\) whenever the second eigenvalue remains negative.

## The null and mixed-sign case

Without assuming a sign for the second eigenvalue, put

\[
\mathcal L=\operatorname{diag}(-a,b),\qquad b\ge0.
\tag{11}
\]

The index-zero interval is still \((0,a^{-1})\), with the finite value

\[
I_0=\frac{3a+b}{6a^2}.
\tag{12}
\]

But \(T_1=(a^{-1},\infty)\), and

\[
I_1=\int_{1/a}^{\infty}(at-1)(1+bt)\,dt=\infty.
\tag{13}
\]

At the model value \(b=0\), the integrand already grows linearly. Approaching this value from below gives \(I_1\sim a/(6\varepsilon^2)\). Thus small smooth changes of the null Levi direction do not produce a uniformly bounded index-one cost. If the sign changes, the standard condition \(Z(1)\) fails at those points; (7) is unavailable, rather than an estimate with an omitted term.

The degree-zero condition \(Z(0)\) does hold because one Levi direction is negative. It controls a finite index-zero boundary contribution and the corresponding weak section upper bound. It does not yield the degree-one estimate needed to produce sections from the positive interior volume.

## An actual odd-power approximate section

The following argument uses the actual cap bundle and requires no boundary Levi sign. Choose a coordinate ball \(B\Subset C^\circ\) and a holomorphic frame \(e\) of \(A\) there. Write \(|e|^2=e^{-\varphi}\). Multiplication by the exponential of a holomorphic polynomial removes the constant, linear, and purely holomorphic quadratic terms of \(\varphi\), so positivity gives, after shrinking \(B\),

\[
c_2|z|^2\le\varphi(z)\le C_2|z|^2.
\tag{14}
\]

Take a smooth cutoff \(\chi\), supported in \(B\) and equal to one on a smaller ball. For odd \(k\), extend

\[
s_k=\chi e^{\otimes k}
\tag{15}
\]

by zero to the cap. It belongs to the domain of the maximal \(L^2\) operator \(D_k=\bar\partial\). The lower Gaussian bound on its norm and the positive minimum of \(\varphi\) on \(\operatorname{supp}\bar\partial\chi\) give

\[
\|s_k\|_2^2\ge c_3k^{-3},
\qquad
\|D_ks_k\|_2^2\le C_3e^{-c_3k}.
\tag{16}
\]

The distributional kernel of \(D_k\) consists of \(L^2\) holomorphic sections and is zero by (1). Therefore

\[
\lambda_k=
\inf_{0\ne s\in\operatorname{Dom}D_k}
\frac{\|D_ks\|_2^2}{\|s\|_2^2}
\le C_4k^3e^{-c_4k},
\tag{17}
\]

which proves (4). If the range is closed, the unique inverse on the range satisfies

\[
\|D_k^{-1}\|\ge
C_5^{-1}k^{-3/2}e^{c_5k}.
\tag{18}
\]

If the range is not closed, this inverse is already unbounded. No discreteness or spectral-gap hypothesis is needed for (17).

For the compact sequence, choose \(B\) inside a fixed model annulus outside \(K\). Smooth convergence and the fixed curvature \(\omega_j/2\) provide uniformly controlled local potentials and frames on this contractible ball. Hence the constants in (14)–(18) can be uniform for all sufficiently large \(j\). This uniformity is local and does not control the geometry of the remote cap.

## Why Ricci-flatness does not close the estimate

On \(A^k\)-valued \((0,1)\)-forms, the Kähler \(\bar\partial\) identity has a positive bulk curvature term proportional to \(k\). Ricci-flatness removes the Ricci contribution. The Neumann boundary term still contains the Levi form, so its component in the negative direction has the wrong sign. A positive interior term alone does not control this boundary trace.

The same issue is visible in the model characteristic family. In an \(\omega\)-unitary frame, its two eigenvalues, up to a common positive normalization, are

\[
\left(\frac k2-at,\frac k2\right).
\tag{19}
\]

For every \(t>k/(2a)\) it has index one. The positive curvature in the elliptic direction does not truncate this unbounded range of characteristic parameters. Equation (19) is the local mechanism behind (13), not an assertion that all these model modes are global harmonic forms on the cap.

Finally, the [APS index congruence](primitive-elliptic-cap-spin-index.md) uses a different boundary problem. Its boundary condition mixes the even Dolbeault degrees, so a positive twisted spin index cannot be identified with a space of holomorphic odd-power sections. Neither that index nor the bulk Ricci-flat identity currently supplies an upper bound incompatible with (18).

Thus the remaining geometric requirement is explicit: a finite degree-one boundary estimate controlling the null Levi direction, or another actual cap estimate that overcomes the odd-sector loss. Smooth pointed convergence, positive root curvature, and the retained Chern budget have not yet supplied it.
