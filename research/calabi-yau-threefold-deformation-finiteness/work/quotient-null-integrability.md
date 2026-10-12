# Uniform integrability near the null face

Date: 2026-10-12. Status: new derived consequence of the vanishing-Lelong theorem, with a precise remaining gap for the jet argument. Independent review remains pending.

The residual hypothesis forces a uniform statement stronger than pointwise vanishing of Lelong numbers: normalized positive metrics in a compact part of the null face have uniformly integrable exponentials at every fixed exponent. The same statement holds in a sufficiently small neighborhood of that compact set in the pseudoeffective cone. Consequently effective divisors in \(|A+mD|\), after division by \(m\), have uniformly diverging log canonical thresholds and sublinear maximal multiplicity. These estimates do not produce a section of \(mD\).

## Input

Let \(X\) be the residual smooth projective strict Calabi–Yau threefold with finite fundamental group, and set
\[
W=\ker(c_2(X)\cdot-),\qquad
K=\overline{\operatorname{Eff}}(X)\cap W
 =\operatorname{Nef}(X)\cap W.
\]
The theorem in [quotient-null-lefschetz.md](quotient-null-lefschetz.md) says that every positive closed real \((1,1)\)-current with class in \(K\) has zero Lelong numbers everywhere. Its conclusion concerns every positive representative.

Choose a smooth positive volume form \(dV\), a norm on \(N^1(X)_{\mathbb R}\), and a linear choice \(\alpha\mapsto\theta_\alpha\) of smooth closed real \((1,1)\)-representatives. For a pseudoeffective class \(\alpha\), write
\[
\mathcal P_\alpha
=\{\varphi\in\operatorname{PSH}(X,\theta_\alpha):\sup_X\varphi=0\}.
\]
The finite-dimensional linear choice ensures that \(\theta_{\alpha_j}\to\theta_\alpha\) smoothly whenever \(\alpha_j\to\alpha\).

The analytic input is [Demailly–Kollár, *Semi-continuity of complex singularity exponents and Kähler–Einstein metrics on Fano orbifolds*, Theorem 0.2(2), p.3](https://arxiv.org/pdf/math/9910118#page=3). For locally psh functions converging in \(L^1\), exponentials converge in \(L^1\) at every exponent strictly below the singularity exponent of the limit. Skoda's criterion makes every finite exponent admissible when the limiting potential has zero Lelong numbers. The theorem applies to varying \(\theta_\alpha\)-psh functions by adding local smooth potentials for \(\theta_\alpha\).

## Uniform estimate

**Theorem.** Let \(\Sigma\subset K\) be compact. For every \(p>0\), there exist an open neighborhood \(U_p\) of \(\Sigma\) in \(N^1(X)_{\mathbb R}\) and a constant \(C_p<\infty\) such that
\[
\int_X e^{-2p\varphi}\,dV\le C_p
\quad\text{for every }\alpha\in U_p\cap\overline{\operatorname{Eff}}(X),
\quad\varphi\in\mathcal P_\alpha.
\tag{1}
\]
Both the neighborhood and the constant may depend on \(p\).

**Proof.** If the assertion failed, there would be classes \(\alpha_j\) with \(\operatorname{dist}(\alpha_j,\Sigma)<1/j\) and potentials \(\varphi_j\in\mathcal P_{\alpha_j}\) such that
\[
\int_Xe^{-2p\varphi_j}\,dV>j.
\]
After taking a subsequence, \(\alpha_j\to\alpha_\infty\in\Sigma\). The forms \(\theta_{\alpha_j}\) have a common lower bound by a fixed negative multiple of a Kähler form. Compactness of normalized quasi-psh functions therefore gives a further subsequence with
\[
\varphi_j\longrightarrow\varphi_\infty\quad\text{in }L^1(X),
\qquad
\theta_{\alpha_\infty}+dd^c\varphi_\infty\ge0.
\]
The limit does not collapse to \(-\infty\), by the normalization. Its class lies in \(K\), so the input theorem gives zero Lelong numbers everywhere. Skoda's criterion and a finite coordinate cover give infinite local singularity exponent at every point. Demailly–Kollár then gives
\[
e^{-2p\varphi_j}\longrightarrow e^{-2p\varphi_\infty}
\quad\text{in }L^1(X),
\]
contradicting the unbounded integrals. \(\square\)

In particular, for every fixed \(\alpha\in K\), the analytic alpha invariant defined from \(\mathcal P_\alpha\) is infinite. Equation (1) also implies that these invariants tend to infinity as pseudoeffective classes approach a compact subset of \(K\). This is a qualitative assertion; the argument gives no rate as the distance to \(K\) tends to zero.

## Divisor consequence

Fix an ample integral divisor \(A\) and an integral \(D\in\operatorname{relint}K\). For every effective divisor \(E_m\in|A+mD|\),
\[
T_m=\frac1m[E_m]
\quad\text{has class}\quad D+\frac1mA.
\]
Apply (1) with \(\Sigma=\{D\}\). In local coordinates, a potential of \(T_m\) differs from \(m^{-1}\log|f_m|\) by a smooth function, where \(f_m\) defines \(E_m\). For every fixed \(p>0\) and all sufficiently large \(m\), independently of the choice of \(E_m\),
\[
|f_m|^{-2p/m}\in L^1_{\mathrm{loc}}.
\]
It follows that
\[
\inf_{E\in|A+mD|}m\,\operatorname{lct}(X,E)
\longrightarrow+\infty.
\tag{2}
\]
Here the infimum is over effective divisors, and \(\operatorname{lct}(X,E)\) is the global log canonical threshold. The local analytic integrability criterion agrees with this threshold on the smooth projective variety.

Let
\[
M_m=\sup\{\operatorname{mult}_xE:x\in X,\ E\in|A+mD|\}.
\]
Blowing up a smooth point of the threefold gives
\[
\operatorname{lct}(X,E)\le\frac3{\operatorname{mult}_xE}.
\]
Together with (2), this yields the uniform estimate
\[
M_m=o(m).
\tag{3}
\]
Thus even points and divisors varying with \(m\) cannot acquire multiplicity proportional to \(m\). This is the uniform version of the previously established vanishing of pointwise pseudoeffective thresholds.

## Why the elementary jet argument remains consistent

Kodaira vanishing applies to the ample divisor \(A+mD\). Riemann–Roch and \(D^3=c_2(X)\cdot D=0\) give
\[
h^0(X,A+mD)
=\frac{D^2\cdot A}{2}m^2
 +\frac{D\cdot A^2}{2}m+\chi(X,A).
\tag{4}
\]
At any fixed smooth point, vanishing to order at least \(k\) imposes at most
\[
\operatorname{length}(\mathcal O_{X,x}/\mathfrak m_x^k)
=\binom{k+2}{3}
\]
linear conditions. Thus for every
\[
0<c<(3D^2\cdot A)^{1/3}
\]
and all sufficiently large \(m\), there is a nonzero section of \(A+mD\) vanishing at that point to order at least \(\lfloor cm^{2/3}\rfloor\). The bounds obtained so far are therefore
\[
c\,m^{2/3}+O(1)\le M_m=o(m).
\tag{5}
\]
They are compatible. Neither (1) nor (2) supplies the quantitative rate needed to conflict with the quadratic section growth. Uniform exponential integrability at each fixed exponent also does not give a uniform supremum bound for all positive potentials, smooth semipositivity, or nonvanishing of \(mD\).
