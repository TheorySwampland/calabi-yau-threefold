# Diameter escape at fixed Chern degree

Date: 2026-10-12.

Status: derived counterexample to a universal diameter bound from integral polarization and bounded $c_2H$, including for simply connected threefolds and primitive very ample polarizations. The underlying threefold is fixed, so this gives no counterexample to Hodge boundedness. It identifies a genuine escape branch of the result in [near-flat-topology.md](near-flat-topology.md).

## Result

There is a fixed simply connected smooth projective Calabi–Yau threefold $X$ with Hodge pair $(36,0)$ and primitive very ample divisors $H_n$, for every integer $n\ge0$, such that

$$
c_2(X)H_n=54,\qquad H_n^3=423+216n.
$$

Let $\widehat g_n$ be the Ricci-flat metric in $c_1(H_n)$ rescaled to Riemannian volume one. There are positive constants $a,b$ such that

$$
\operatorname{diam}(X,\widehat g_n)\sim a n^{1/3}\longrightarrow\infty,
\qquad
\int_X|\operatorname{Rm}_{\widehat g_n}|^2\,dV_{\widehat g_n}
\sim b n^{-1/3}\longrightarrow0.
$$

In particular, no diameter bound depending only on $c_2H$ can hold in this class. Simple connectedness, primitivity, and very ampleness do not remove this obstruction. The same fixed $X$ also has the different sequence from [chern-energy.md](chern-energy.md), with bounded normalized diameter and vanishing energy. Thus the choice of polarization can select either geometric behavior without changing the topology. The complementary example in [rank-one-diameter.md](rank-one-diameter.md) varies complex structure at fixed polarization degree and Picard rank one.

## General fibration mechanism

Let $f:X\to B$ be a morphism with connected fibers from a projective Calabi–Yau threefold to a smooth projective curve, and suppose its general fiber is an abelian surface. Fix a very ample divisor $H_0$ on $X$ and an ample globally generated divisor $A$ on $B$. Put

$$
D=f^*A,\qquad H_n=H_0+nD,\qquad a=DH_0^2>0,
\qquad d_0=H_0^3,\qquad c=c_2(X)H_0.
$$

Then $D^2=0$. For a smooth fiber $F$, the tangent sequence has trivial normal line bundle, so

$$
c_2(X)F=\int_Fc_2(F)=e(F)=0.
$$

Hence $c_2(X)D=0$. Tensoring a very ample line bundle with a globally generated one preserves very ampleness, giving

$$
H_n\text{ very ample},\qquad c_2(X)H_n=c,
\qquad d_n:=H_n^3=d_0+3an.
$$

Write $\widetilde\omega_t$ for the Ricci-flat Kähler form in the class $D+tH_0$. The hypotheses of [Gross–Tosatti–Zhang, Theorem 1.1](https://arxiv.org/pdf/1304.1820) apply: the total space is projective with a nowhere vanishing holomorphic volume form, the base is a smooth curve, and the general fiber is an abelian variety. Their result gives Gromov–Hausdorff convergence of $(X,\widetilde g_t)$, as $t\to0$, to a compact metric space homeomorphic to $B$. Its diameter is a number $\delta>0$, and continuity of diameter under this convergence yields

$$
\operatorname{diam}(X,\widetilde g_t)\longrightarrow\delta.
$$

The Ricci-flat form in $H_n$ is $\omega_n=n\widetilde\omega_{1/n}$, by uniqueness in its Kähler class. Using the convention $dV=\omega^3/6$, the volume-one form and metric are

$$
\widehat\omega_n=\lambda_n\omega_n,\qquad
\widehat g_n=\lambda_n n\widetilde g_{1/n},
\qquad \lambda_n=\left(\frac6{d_n}\right)^{1/3}.
$$

Consequently

$$
\operatorname{diam}(X,\widehat g_n)
=\lambda_n^{1/2}n^{1/2}\operatorname{diam}(X,\widetilde g_{1/n})
\sim\delta\left(\frac6{3a}\right)^{1/6}n^{1/3}.
$$

Let $\kappa_3>0$ denote the convention-dependent Chern–Weil constant, so that for any Ricci-flat Kähler threefold,

$$
\int_X|\operatorname{Rm}_{g_\omega}|^2\,dV_{g_\omega}
=\kappa_3\,c_2(X)[\omega].
$$

Then

$$
\mathscr E_n:=\int_X|\operatorname{Rm}_{\widehat g_n}|^2\,dV_{\widehat g_n}
=\kappa_3c\left(\frac6{d_n}\right)^{1/3}
\sim\kappa_3c\left(\frac6{3a}\right)^{1/3}n^{-1/3}.
$$

When $c>0$, the two quantities have the precise combined asymptotic

$$
\mathscr E_n\operatorname{diam}(X,\widehat g_n)
\longrightarrow\kappa_3c\delta\sqrt{\frac6{3a}}>0.
$$

These scaling formulas are deductions from the fibration theorem; they do not require a restriction on singular-fiber type.

## Simply connected realization

Use Beauville's threefold $X$, the crepant resolution of $E^3/\mu_3$, where $E=\mathbf C/(\mathbf Z+\mathbf Z\zeta_3)$ and the action is diagonal. Its projectivity and simple connectedness are stated in [Lee–Oguiso, Theorem 2.1](https://arxiv.org/pdf/math/0703315). In the notation of [Filippini–Garbagnati, §1.3–1.4 and Proposition 3.5](https://arxiv.org/pdf/1102.1854), the integral divisors $F_i,M$ satisfy

$$
F=F_1+F_2+F_3,\qquad 3M=\sum_{j=1}^{27}B_j,
\qquad H_0=2F-M\text{ very ample},
$$

$$
F^3=54,\qquad F^2M=FM^2=0,\qquad M^3=9,
\qquad c_2(X)=2\sum_{j=1}^{27}[\ell_j],
$$

where the $B_j\simeq\mathbf P^2$ are exceptional and $\ell_j\subset B_j$ are lines. Also $F_i\ell_j=0$ and $M\ell_j=-1$. The Hodge pair is $(36,0)$.

The first projection descends to a morphism

$$
f:X\longrightarrow E/\mu_3\simeq\mathbf P^1.
$$

For a point of $E/\mu_3$ outside the three branch values, its inverse image before quotienting is the disjoint union of three copies of $E^2$, permuted transitively by $\mu_3$. The resulting fiber of $f$ is one copy of $E^2$. The generic fiber is connected, so Stein factorization shows all fibers are connected. The divisor $F_1$ is a general fiber, hence

$$
D=F_1=f^*\mathcal O_{\mathbf P^1}(1).
$$

For completeness, $F_i^2=0$ because each comes from the corresponding base curve. Since $F^3=54$, this gives $F_1F_2F_3=9$. The inherited classes restrict trivially to the exceptional planes, so

$$
DH_0^2=F_1(2F-M)^2
=4F_1F^2=8F_1F_2F_3=72.
$$

Now define $H_n=H_0+nF_1$. The preceding general calculation gives

$$
H_0^3=8F^3-M^3=423,
\qquad H_n^3=423+216n,
\qquad c_2(X)H_n=54.
$$

Moreover $H_n\ell_j=1$ for every $j$, so every $H_n$ is primitive in the integral divisor lattice. It is very ample for every $n\ge0$ because $F_1$ is globally generated. As an additional numerical check, Riemann–Roch and Kodaira vanishing give

$$
h^0(X,H_n)=\frac{423+216n}{6}+\frac{54}{12}=75+36n.
$$

The metric asymptotics specialize to

$$
\operatorname{diam}(X,\widehat g_n)\sim\delta\,36^{-1/6}n^{1/3},
\qquad
\mathscr E_n\sim54\kappa_3\,36^{-1/3}n^{-1/3},
\qquad
\mathscr E_n\operatorname{diam}(X,\widehat g_n)\longrightarrow9\kappa_3\delta.
$$

## Consequence for the boundedness route

Bounded integral $c_2H$ does not recover the diameter hypothesis of [near-flat-topology.md](near-flat-topology.md), even on simply connected threefolds. The counterexample already has abelian surface fibers, so it is compatible with the separate fibered boundedness route and with the more quantitative theorem in [semistable-abelian-budget.md](semistable-abelian-budget.md) when that theorem's additional hypotheses hold.

An affirmative general strategy therefore needs to control the topology of a diameter-escaping sequence directly, obtain additional structure, or find a different geometric representative with bounded Chern degree and controlled geometry. The abelian fibration supplies structure in this example, whereas [rank-one-diameter.md](rank-one-diameter.md) shows that diameter escape does not generally force an algebraic fibration on the individual member. This note only excludes a diameter bound for every polarization of bounded Chern degree; it does not exclude the existence of a better choice on each threefold.
