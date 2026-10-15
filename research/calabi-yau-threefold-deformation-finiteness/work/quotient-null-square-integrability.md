# A fractional square root and a conditioning tail

Date: 2026-10-16. Status: new unconditional estimates for the actual invariant Green square. Its positive coefficient square root belongs to ambient fractional \(W^{s,2}\), with no rank-conditioning truncation. Consequently the square density belongs to \(L^{1+\varepsilon}\), and the condition number of the pencil has a positive power moment with respect to the actual square measure. The invariant center also has uniform weighted derivative moments over the whole group. These estimates do not supply an open smooth patch or a lower density bound.

## Accepted input and notation

Use the exact Bedford–Taylor/classical equality and the full coefficient estimate in [the null-Lagrangian note](quotient-null-pencil-null-lagrangian.md). On a coordinate ball write

\[
P_A=(U,V,C),\qquad A=(a,b),
\]
\[
U=i a\wedge\bar a,\qquad
V=i b\wedge\bar b,\qquad
C=i(a\wedge\bar b+b\wedge\bar a).
\tag{1}
\]

The actual pencil takes values in the rank-two congruence cone on its measurable carrier \(E\), and is zero outside \(E\). Put \(S=U+V\). For one fixed normalization of the invariant square,

\[
R=U\wedge V=(U\wedge V)_{\mathrm{pt}},\qquad S^2=2R.
\tag{2}
\]

In a fixed unitary coordinate frame, write

\[
w=a\wedge b\in\Lambda^2\mathbf C^3,
\qquad \mathcal R=ww^*,
\qquad \rho=\operatorname{tr}\mathcal R=\|w\|^2.
\tag{3}
\]

Thus \(\mathcal R\) is the Hermitian coefficient tensor of the actual current \(R\). With the exterior-form conventions of the cited note,

\[
R\wedge h_0=\rho\,dV_0.
\tag{4}
\]

Let \(0<\alpha\le1\) be a common Hölder exponent for a finite basis of local pencil potentials. Fix \(K>3/2\). The accepted exterior quadratic form \(q_K\) satisfies, for every \(0<s<\alpha/2\),

\[
\iint_{B\times B}
\frac{q_K(P(x)-P(y))}{|x-y|^{6+2s}}\,dx\,dy<\infty
\tag{5}
\]

on smaller coordinate balls. No \(L^2\) estimate for the full pencil is assumed.

## A square-root estimate with no conditioning

For \(w\in\Lambda^2\mathbf C^3\), define

\[
Z(w)=
\begin{cases}
ww^*/\|w\|,&w\ne0,\\
0,&w=0.
\end{cases}
\tag{6}
\]

This is the positive Hermitian square root of \(ww^*\). It is unchanged by multiplying \(w\) by a unit complex number, so the common phase ambiguity in \(a,b\) disappears.

**Lemma.** For arbitrary \(A=(a,b)\), \(B=(c,d)\), including degenerate matrices, set \(w=a\wedge b\), \(z=c\wedge d\). Then

\[
\boxed{
\|Z(w)-Z(z)\|_F^2
\le2\min_{|u|=1}\|w-uz\|^2
\le2q_K(P_A-P_B).
}
\tag{7}
\]

**Proof.** Suppose first \(w\ne0\). Choose a unitary coordinate frame adapted to the plane spanned by \(a,b\), so \(w=r e_{12}\), \(r=\|w\|\). The first square sum in the accepted secant inequality gives

\[
q_K(P_A-P_B)
\ge (r-|z_{12}|)^2+|z_{13}|^2+|z_{23}|^2
=\|w\|^2+\|z\|^2-2|\langle w,z\rangle|.
\tag{8}
\]

The quadratic form is invariant under this simultaneous unitary coordinate change. The last expression is \(\min_{|u|=1}\|w-uz\|^2\). If \(w=0\), the same accepted square sum directly gives the bound \(q_K(P_A-P_B)\ge\|z\|^2\).

For \(r=\|w\|>0\), \(t=\|z\|>0\), put

\[
c=\frac{|\langle w,z\rangle|}{rt}\in[0,1].
\]

Direct calculation gives

\[
\|Z(w)-Z(z)\|_F^2=r^2+t^2-2rt c^2,
\]
\[
2(r^2+t^2-2rt c)
-(r^2+t^2-2rt c^2)
=(r-t)^2+2rt(1-c)^2\ge0.
\tag{9}
\]

The zero cases are immediate from (6). Equations (8)–(9) prove (7). \(\square\)

## Ambient fractional regularity of the actual square

**Theorem.** The positive coefficient square root of the actual invariant square satisfies

\[
\boxed{Z=\mathcal R^{1/2}\in W^{s,2}_{\mathrm{loc}}\qquad
(0<s<\alpha/2).}
\tag{10}
\]

This is an ambient Sobolev statement, including pairs crossing \(E\) and its complement and pairs with arbitrarily different condition numbers.

**Proof.** First,

\[
\|Z\|_F^2=\rho\in L^1_{\mathrm{loc}},
\tag{11}
\]

because \(R\) is a positive current with the coefficient density (3). Apply (7) to the two coefficient values in (5). It bounds the full Gagliardo seminorm of \(Z\), proving (10).

The assertion is independent of a chosen smooth local frame. For a bounded invertible linear map \(T\), the induced transformation on rank-one square roots is

\[
Z(w)\longmapsto Z(Tw).
\]

The preceding comparison gives

\[
\|Z(Tw)-Z(Tz)\|_F
\le\sqrt2\|T\|\min_{|u|=1}\|w-uz\|
\le\sqrt2\|T\|\,\|Z(w)-Z(z)\|_F.
\tag{12}
\]

For a smooth varying frame \(T(x)\), add and subtract \(Z(T(x)w(y))\). The extra term is bounded by \(C|x-y|\,\|w(y)\|\). Its fractional integral is finite for \(s<1\) by (11). Thus fixed smooth metrics and a finite atlas give the intrinsic global version of (10) on compact \(X\), using a common Hölder exponent. \(\square\)

There is an exact separation of amplitude and direction. On \(E\), let \(\Pi\) be the rank-one orthogonal projection onto \(\mathbf Cw\), so \(Z=\sqrt\rho\,\Pi\). In a fixed local unitary frame,

\[
\boxed{
\|Z(x)-Z(y)\|_F^2
=|\sqrt{\rho(x)}-\sqrt{\rho(y)}|^2
+\sqrt{\rho(x)\rho(y)}\,\|\Pi(x)-\Pi(y)\|_F^2.
}
\tag{13}
\]

When one density vanishes, the second term is defined to be zero. Hence \(\sqrt\rho\in W^{s,2}\), and the projective direction has the corresponding weighted fractional energy with no conditioning restriction. Contraction by the nowhere-vanishing holomorphic volume form identifies the line \(\mathbf Cw\) with the common center line in \(T_X\).

The metric-dependent root itself is not generally invariant under the automorphism group. The invariant object is the original current \(R\), or its tensor obtained using the holomorphic volume form.

## Higher integrability and a density tail

**Corollary.** Locally, and globally after choosing a common exponent on a finite atlas,

\[
\boxed{
\rho\in L^p,
\qquad 1\le p<\frac6{6-\alpha}.
}
\tag{14}
\]

**Proof.** In real dimension six, fractional Sobolev embedding gives

\[
W^{s,2}\hookrightarrow L^{6/(3-s)}.
\]

Apply this componentwise to \(Z\), then use \(\rho=\|Z\|_F^2\). Thus \(\rho\in L^{3/(3-s)}\). Letting \(s<\alpha/2\) proves (14). A direct primary statement of the embedding is [Di Nezza–Palatucci–Valdinoci, Theorems 6.5 and 6.7](https://arxiv.org/pdf/1104.4345#page=46); multiplication by a cutoff permits its use on each smaller ball. \(\square\)

In particular, for every such \(p>1\), the actual square measure \(d\mu_R=\rho\,dm\), relative to any fixed smooth volume \(m\), satisfies

\[
\mu_R(A)\le\|\rho\|_{L^p(m)}m(A)^{1-1/p},
\tag{15}
\]
\[
\mu_R(\{\rho>T\})
\le T^{1-p}\int\rho^p\,dm.
\tag{16}
\]

Fixed smooth volume forms and trace metrics give uniformly comparable positive density norms on compact subsets, so the exponent range is unchanged. The equality in (2) is essential for identifying this improved density with the full actual Bedford–Taylor square, rather than just its classical lower bound.

## A power moment for bad conditioning

Fix the same smooth background metric and source basis. Let \(\lambda_1\ge\lambda_2>0\) be the nonzero eigenvalues of \(S\) on \(E\), and write

\[
\tau=\lambda_1+\lambda_2\in L^1,
\qquad \rho=\lambda_1\lambda_2,
\qquad \chi=\frac{\tau^2}{\rho}\ge4.
\tag{17}
\]

Harmless fixed normalization factors in \(\rho\) can be absorbed in the constants below. Define \(\chi\) arbitrarily on the zero set of \(\rho\).

**Proposition.** With respect to the actual square measure,

\[
\boxed{
\chi\in L^\beta(\mu_R)
\qquad\left(0<\beta<\frac{\alpha}{6+\alpha}\right).
}
\tag{18}
\]

**Proof.** Choose \(p>1\) in (14). For

\[
0<\beta\le\frac{p-1}{2p-1}<\frac12,
\]

Hölder's inequality gives

\[
\begin{aligned}
\int\chi^\beta\,d\mu_R
&=\int_E\tau^{2\beta}\rho^{1-\beta}\,dm\\
&\le
\left(\int_E\tau\,dm\right)^{2\beta}
\left(\int_E\rho^{(1-\beta)/(1-2\beta)}\,dm\right)^{1-2\beta}
<\infty.
\end{aligned}
\tag{19}
\]

The exponent on \(\rho\) is at most \(p\) precisely under the displayed constraint. Taking \(p\) up to \(6/(6-\alpha)\), without including that endpoint, gives (18). \(\square\)

Consequently

\[
\mu_R(\{\chi>T\})\le C_\beta T^{-\beta}.
\tag{20}
\]

This directly controls the accepted conditioning sets. Put

\[
\theta=\frac{s_{\min}(A)^2}{\|A\|_F^2}
=\frac{\lambda_2}{\tau}\in(0,1/2].
\]

Then \(\chi=1/[\theta(1-\theta)]\). Thus failure of
\(s_{\min}(A)\ge\kappa\|A\|_F\) implies \(\chi>\kappa^{-2}\), and

\[
\boxed{
\mu_R(E\setminus E_\kappa)
\le C_\beta\kappa^{2\beta},
\qquad 0<\beta<\frac{\alpha}{6+\alpha}.
}
\tag{21}
\]

The conditioning constant is not made uniform on a ball. Instead, (21) is a polynomial bound for the square mass of the part where it is small. It uses the actual \(L^1\) trace of \(S\), the new \(L^p\) density of \(R\), and their exact determinant relation.

## A uniform weighted center derivative moment

There is also an actual dynamical consequence. Let \(m\) be normalized holomorphic volume, and choose a smooth Hermitian metric with this volume, absorbing the fixed convention factor in the norm of the holomorphic three-form \(\Omega\). On \(E\), choose a measurable phase and define \(V\) by

\[
\iota_V\Omega=a\wedge b.
\tag{22}
\]

Then \(V\) spans the common center \(\mathcal K\), and

\[
\rho=\|V\|_h^2
\tag{23}
\]

is a density of the same type as (14), with the convention normalized as in (23). The invariant square and the unit-modulus action on \(\Omega\) give

\[
Dg_xV_x=u_g(x)V_{gx},\qquad |u_g(x)|=1.
\tag{24}
\]

This is also the established invariant center-metric identity from [the measurable coframe](quotient-null-ac-coframe.md#the-derivative-cocycle-and-a-null-metric). Let

\[
J_{\mathcal K}(g,x)
=\|Dg_x|_{\mathcal K_x}\|_h^2.
\]

Equations (23)–(24) give the exact scalar relation

\[
\rho(x)J_{\mathcal K}(g,x)=\rho(gx).
\tag{25}
\]

Since \(g\) preserves \(m\) and \(E\), for every \(p\) in (14),

\[
\boxed{
\int_E\rho(x)^pJ_{\mathcal K}(g,x)^p\,dm(x)
=\int_E\rho^p\,dm,
\qquad g\in G.
}
\tag{26}
\]

Thus the weighted moment is uniformly bounded over the entire group, not just over iterates of one loxodromic element.

For \(\nu=m|_E/m(E)\), every \(\delta>0\), and \(T>0\), Markov's inequality yields

\[
\sup_{g\in G}
\nu\{J_{\mathcal K}(g,\cdot)>T\}
\le
\nu\{0<\rho<\delta\}
+\delta^{-p}T^{-p}\int_E\rho^p\,d\nu.
\tag{27}
\]

Because \(\rho>0\) almost everywhere for \(\nu\), first choosing \(\delta\) small and then \(T\) large proves uniform tightness of the center derivative norms. The additional content of (14) is the power \(p>1\) in the quantitative second term. No ergodicity is used. The trace measure \(\mu_R\) itself has not been declared invariant; the change of variables in (26) uses invariant holomorphic volume.

## Remaining limitation

Equations (10), (14), and (21) are ambient or weighted estimates valid for the actual current, without assuming a neighborhood of good conditioning. They do not give a reciprocal-density moment. For example, converting (21) to an estimate in invariant volume only gives

\[
m(E\setminus E_\kappa)
\le m(\{0<\rho<\delta\})
+\delta^{-1}C_\beta\kappa^{2\beta},
\tag{28}
\]

and no rate for the first term has been established. The moment in (18) is weighted by \(\rho\); it is not an unweighted moment of the reciprocal conditioning parameter.

The center derivative restriction in (26) also does not control the component of a transverse derivative in the center direction. Such a component is exactly what is needed to control ambient derivatives of the calibrated curve families. Finally, \(s<\alpha/2\le1/2\) in (10) supplies neither \(W^{1,2}\) regularity of the center projection nor a vanishing Dolbeault defect. These distinctions prevent the new estimates from being substituted directly for the whole-ball conditioning hypothesis in [the mean-excess theorem](quotient-null-pencil-calibration.md#mean-excess-regularity).
