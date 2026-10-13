# Moderate null current and bounded mean incidence

Date: 2026-10-13. Status: new derived analytic and algebraic consequence using a published exponential-integrability theorem. It removes boundedness of the tested metric from the common-null-disk statement and bounds the mean plaque intersection of an entire quadratic-growth sequence of linear systems. It does not establish a coherent foliation or nonvanishing. Independent review remains pending.

The woven second-Chern current pairs with every positive divisor current, including currents with arbitrary unbounded potentials. Its pairing with a positive current on the null face is zero. For divisors in \(|mD+A|\), the pairing is the same positive number for every \(m\) and every divisor. Thus a family of spaces of sections of dimension of order \(m^2\) has uniformly bounded mean intersection with the null plaques. This gives a direct connection between the measured disks and algebraic linear systems; passing from mean incidence to a uniform bound on individual plaques is the outstanding issue.

## Setting

Let \(X\) be the residual smooth projective strict Calabi–Yau threefold with finite fundamental group, and set
\[
W=\ker\bigl(c_2(X)\cdot-\bigr),\qquad
K=\operatorname{Nef}(X)\cap W.
\]
Choose an integral \(D\in\operatorname{relint}K\) and an ample integral divisor \(A\). The previously established residual properties are
\[
D^3=c_2(X)\cdot D=0,\qquad D^2\ne0,
\qquad H^0(X,mD)=0\quad(m>0).
\tag{1}
\]
By [quotient-null-lamination.md](quotient-null-lamination.md), one actual hyperbolic automorphism supplies positive currents with Hölder potentials and a nonzero woven curve current
\[
T_+,T_-,\qquad R=T_+\wedge T_-,\qquad [R]=\kappa c_2(X),\quad \kappa>0.
\tag{2}
\]
Fix a Kähler form \(\omega\). On a coordinate box \(U\), choose a nonzero closed graphical subcurrent
\[
S=\int [\Gamma_a]\,d\nu(a)\le R|_U,
\tag{3}
\]
with plaques extending across the closure of a smaller box. This is the local woven decomposition already constructed in the cited note. No uniqueness of plaque directions is assumed.

## Exponential integrability

A positive closed current is *locally moderate* when its trace measure has a uniform local exponential-integrability estimate for each compact family of plurisubharmonic functions. The relevant primary result is [Dinh–Nguyen–Sibony, *Exponential estimates for plurisubharmonic functions and stochastic dynamics*, JDG 84 (2010), Theorem 1.1, p.466](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/827-JDG-84-3-A2-dinh.pdf#page=2): wedging a locally moderate current with a positive \((1,1)\)-current having Hölder local potentials preserves local moderateness. The preceding discussion on the same page defines an intersection whenever the new local potential is integrable for the trace measure.

**Proposition.** The trace measure
\[
\mu_R=R\wedge\omega
\]
is locally moderate. Every quasi-plurisubharmonic function is locally integrable for \(\mu_R\). The same statements hold for \(S\wedge\omega\).

**Proof.** Smooth positive volume is locally moderate by the usual exponential-integrability estimate. Start with the smooth positive closed current \(1\) and apply the theorem successively to \(T_+\) and \(T_-\). This makes \(R\) locally moderate. Adding a smooth function to a plurisubharmonic function does not affect local integrability. Finally, \(0\le S\wedge\omega\le R\wedge\omega\), so the exponential estimate passes to \(S\). \(\square\)

This is stronger than the earlier observation that \(R\) has no mass on pluripolar sets. A measure can avoid every pluripolar set without integrating every quasi-plurisubharmonic function.

## Every positive null metric is harmonic along almost every plaque

**Theorem.** Let \(P\) be any positive closed real \((1,1)\)-current on \(X\). Its potential-defined product \(P\wedge R\) exists, is positive, and satisfies
\[
\int_XP\wedge R=\kappa\,c_2(X)\cdot[P].
\tag{4}
\]
In particular,
\[
[P]\in W\quad\Longrightarrow\quad P\wedge R=0.
\tag{5}
\]
No bounded-potential or zero-Lelong hypothesis on \(P\) is needed.

**Proof.** Write \(P=\theta+dd^c\varphi\), where \(\theta\) is smooth closed and \(\varphi\) is globally quasi-plurisubharmonic. The proposition makes \(\varphi R\) a current. Define
\[
P\wedge R:=\theta\wedge R+dd^c(\varphi R).
\tag{6}
\]
Locally this is \(dd^c(pR)\) for a plurisubharmonic potential \(p\) of \(P\). Decreasing smooth local regularizations of \(p\), together with trace integrability, show that (6) is positive. Stokes' theorem and (2) give (4). Positivity and zero total mass prove (5). \(\square\)

**Corollary.** For every prescribed finite or countable family \(\{P_j\}\) of positive closed currents whose classes belong to \(W\), almost every plaque in (3) has harmonic restrictions of the local potentials of every \(P_j\). In particular those restrictions are everywhere finite on the plaque, even if the ambient potentials are unbounded.

**Proof.** Trace integrability passes from \(R\) to \(S\) and \(R-S\). Positivity of the potential-defined products therefore gives
\[
0\le P_j\wedge S\le P_j\wedge R=0.
\tag{7}
\]
Let \(p_j\) be a local plurisubharmonic potential. Fubini gives trace integrability of \(p_j|_{\Gamma_a}\) on almost every plaque and, for compactly supported test functions, the distributional identity
\[
P_j\wedge S
=\int (\iota_a)_*\bigl(dd^c(p_j|_{\Gamma_a})\bigr)\,d\nu(a).
\tag{8}
\]
Every integrand is a positive measure. Equation (7) makes it zero for almost every \(a\). The subharmonic restriction is then harmonic and finite, and not identically minus infinity. Intersect the full-measure sets over the countable family and a countable exhaustion of the plaques. \(\square\)

The previous bounded-metric result thus extends to arbitrary singular positive metrics on the null face. For each prescribed countable family, the chosen plaques avoid its polar loci completely. The exceptional set of plaques can still depend on that family.

## Uniform mean estimate for almost-positive currents

Let \(\alpha\in W\), \(\varepsilon>0\), and let \(T\) be closed of class \(\alpha\), with local quasi-plurisubharmonic potentials and
\[
T\ge-\varepsilon\omega.
\]
Apply (4) to the positive current \(P=T+\varepsilon\omega\). One obtains the exact identity
\[
\int_X(T+\varepsilon\omega)\wedge R
=\varepsilon M_\omega,
\qquad M_\omega:=\kappa c_2(X)\cdot[\omega]>0.
\tag{9}
\]
Thus every relatively compact box \(U'\Subset U\) satisfies
\[
\int \left(\int_{\Gamma_a\cap U'}(T+\varepsilon\omega)\right)d\nu(a)
\le\varepsilon M_\omega.
\tag{10}
\]
The restrictions are defined for almost every plaque by trace integrability. In particular, the measure of plaques on which the inner integral is larger than \(\delta>0\) is at most \(\varepsilon M_\omega/\delta\).

For any prescribed sequence \(T_n\in\alpha_n\in W\), \(T_n\ge-\varepsilon_n\omega\), with \(\sum_n\varepsilon_n<\infty\), Tonelli's theorem gives
\[
\sum_n\int_{\Gamma_a\cap U'}(T_n+\varepsilon_n\omega)<\infty
\quad\text{for almost every }a.
\tag{11}
\]
Hence those plaque integrals tend to zero. This also holds simultaneously for any prescribed countable family of such sequences. It includes almost-positive currents with analytic singularities, rather than just the positive bounded currents in the original construction.

Equation (10) is uniform over the test current before choosing a plaque. It does not put the supremum over all test currents inside the plaque integral. That distinction remains essential for the maximal numerical foliation.

## A linear system of quadratic size has bounded mean incidence

**Theorem.** For every effective divisor \(E_m\in|mD+A|\),
\[
\int_X[E_m]\wedge R=\kappa c_2(X)\cdot A=:M_A,
\tag{12}
\]
independently of \(m\) and the chosen divisor. Almost every plaque is not contained in \(E_m\), and
\[
\int \#\bigl(E_m\cap\Gamma_a\cap U'\bigr)\,d\nu(a)\le M_A,
\tag{13}
\]
where the intersections are counted with multiplicity. Meanwhile
\[
h^0(X,mD+A)
=\frac{D^2A}{2}m^2+\frac{DA^2}{2}m
 +\frac{A^3}{6}+\frac{c_2(X)\cdot A}{12}.
\tag{14}
\]
In particular, the leading coefficient in (14) is positive.

**Proof.** The logarithmic local potentials of \([E_m]\) are integrable for \(R\). Equation (4) and \(c_2(X)\cdot D=0\) prove (12). Since \(S\wedge\omega\) has no mass on \(E_m\), plaques contained in it form a set of zero transverse measure. On every other plaque where the logarithmic potential is integrable, Poincaré–Lelong identifies its curvature with the discrete intersection divisor. Applying (8) to this potential, and then using positivity and \(S\le R\), proves (13).

The divisor \(mD+A\) is ample. Kodaira vanishing, \(K_X\simeq\mathcal O_X\), Riemann–Roch, and (1) give (14). Since \(D\) is nef of numerical dimension two, \(D^2A>0\). \(\square\)

For a prescribed sequence \(E_m\), (13) and Markov's inequality show that, for every \(\eta>0\),
\[
\#(E_m\cap\Gamma_a\cap U')=o(m^{1+\eta})
\quad\text{for almost every }a.
\tag{15}
\]
Indeed, for any fixed positive \(\delta\), the sum of the measures of the sets where the count exceeds \(\delta m^{1+\eta}\) is finite. Apply Borel–Cantelli and then use a countable sequence \(\delta\to0\). This conclusion does not require independence. It concerns each prescribed divisor sequence, and not the section maximizing vanishing order separately at each plaque.

## Exact next bridge

The algebraic use of these statements is now precise. On a plaque with Zariski-dense image, restriction of \(H^0(X,mD+A)\) is injective. Its dimension is of order \(m^2\); linear algebra can choose a nonzero section vanishing to order at least \(h^0(X,mD+A)-1\) at a specified point of that plaque. Such a section depends on the plaque. Equation (13) only bounds its mean incidence when the section is fixed first.

A sufficiently uniform zero estimate over this changing section would force a kernel for restriction, and hence an algebraic closure of the plaque smaller than \(X\). The required estimate is not supplied by moderateness: in an arbitrary measured parameter space, a family of nonnegative functions can have uniformly small integrals while its pointwise supremum is large everywhere, by moving a narrow peak. No claim is made that this elementary example is realized by the present divisors; it shows why an extra geometric estimate is necessary.

This is also the precise surviving issue in the numerical-foliation approach. The new estimates remove the arbitrary-singular-metric integrability gap and give the almost-positive tests a uniform mean bound. They do not exchange an uncountable supremum with averaging over plaques, extend measured tangents to a coherent holomorphic object, or control transverse families as required in Eckl's definition. A useful next target is therefore a section-uniform plaque zero estimate exploiting the actual automorphism action, rather than another regularization of the individual metrics.
