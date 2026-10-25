# Effective-divisor positivity at a zero-Chern wall limit

Date: 2026-10-25.

Status: complete derivation of a uniform threefold inequality and its application to the actual-wall limit, subject to independent mathematical review. The unrestricted deformation-finiteness problem remains unresolved.

Continuation: [logarithmic discriminant compensation](general-log-discriminant-compensation.md) adds \(3c_2(X)L+2LE^2+(EL^2)^2/L^3\ge0\) for nef and big \(L\) and arbitrary reduced \(E\), complementing the optimized bound below. Its residue correction proves compensation along complete ordinary Atiyah histories when each center is not contained in the support and avoids its old residue cycle, provided the initial weighted logarithmic surface defect is nonnegative. This includes disjoint initial exceptional planes and arbitrary intersection multiplicities. General centers, residue transport and the zero-cost equality case remain unresolved; no general rational selector follows.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\equiv0\), let \(L\) be a nef and big real divisor class, and let \(E\) be a reduced effective divisor. Put

\[
C=c_2(X)L,\qquad
R=\frac{(EL^2)^2}{L^3},\qquad
N=\max\{0,-LE^2\}.
\tag{1}
\]

Then \(C\ge0\), and

\[
\boxed{N^2\le4CN+8CR},
\qquad
N\le2C+\sqrt{4C^2+8CR}.
\tag{2}
\]

The divisor \(E\) need not be smooth, normal, or log canonical. The estimate is uniform in \(X,L,E\); in particular it has no coefficient depending on a log canonical threshold. More precisely, for every \(0<\epsilon<1\),

\[
\epsilon(1-\epsilon)LE^2
\ge -C-2\epsilon^2R.
\tag{3}
\]

The proof constructs ordinary coherent sheaves of symmetric differentials with controlled poles, computes their Chern characters by an exact filtration along the Cartier divisor, and applies slope theory. It does not require an orbifold cover or a logarithmic cotangent sheaf on a singular pair.

There are two applications.

* If \(D\ne0\) is nef, \(c_2(X)D=0\), and \(D^2E=0\), then \(DE^2\ge0\). This includes the square-zero nef case in [the attained-ray argument](general-square-zero-chern-hyperplane.md).
* In the actual-wall setup, assume separately finite second mixed wall moment, \(\operatorname{vol}(D+tH)=o(t)\), and \(\mu(D)=0\). Then the limiting bilinear form satisfies
    \[
    B_D(P,Q)\ge0
    \qquad
    \bigl(P,Q\in\overline{\operatorname{Eff}}(Z)\bigr).
    \tag{4}
    \]

The second assertion strengthens the earlier mixed inequality, whose first argument was required to be movable. Neither assertion proves nef attainment of an arbitrary irrational contact.

## Fractional-pole filtration

First suppose that \(L\) is rational and ample. Fix a rational number \(0<\epsilon<1\). For an integer \(m>0\), write

\[
\mathcal B_m=\operatorname{Sym}^m\Omega_X^1,
\quad
r_m=\binom{m+2}{2},
\quad
a_m=\frac{m(m+1)(m+2)(m+3)}{24},
\tag{5}
\]

and set

\[
d_m=\lfloor\epsilon m\rfloor,
\qquad
k_j=\left\lceil\frac j\epsilon\right\rceil
\quad(1\le j\le d_m),
\qquad k_0=0.
\tag{6}
\]

In particular \(k_j\le m\). All products of differential forms below are symmetric products. On an open set with a local equation \(E=(f)\), define subsheaves of the meromorphic symmetric tensors recursively by

\[
\mathcal G_0=\mathcal B_m,
\qquad
\mathcal G_j
=\mathcal G_{j-1}
+f^{-j}(df)^{k_j}\operatorname{Sym}^{m-k_j}\Omega_X^1.
\tag{7}
\]

These expressions glue without any smoothness assumption on \(E\). To see this, replace \(f\) by \(f'=uf\), where \(u\) is a unit. In the expansion of

\[
(uf)^{-j}(u\,df+f\,du)^{k_j},
\]

the leading term is \(u^{k_j-j}f^{-j}(df)^{k_j}\). A term with \(\ell\ge1\) factors \(f\,du\) has pole order \(j-\ell\). If \(\ell<j\), then

\[
k_j-\ell
\ge \left\lceil\frac{j-\ell}{\epsilon}\right\rceil
=k_{j-\ell},
\tag{8}
\]

so this term belongs to \(\mathcal G_{j-\ell}\subseteq\mathcal G_{j-1}\). If \(\ell\ge j\), it is regular. Applying the same calculation to \(u^{-1}\) proves equality of the local definitions. The resulting \(\mathcal G_j\) are coherent and torsion free, with

\[
\mathcal B_m\subseteq\mathcal G_j
\subseteq\mathcal B_m(jE).
\tag{9}
\]

Let \(i:E\hookrightarrow X\). The successive quotient has the exact description

\[
\boxed{
\mathcal G_j/\mathcal G_{j-1}
\simeq
i_*\!\left(
\operatorname{Sym}^{m-k_j}(\Omega_X^1|_E)
\otimes\mathcal O_E((j-k_j)E)
\right).
}
\tag{10}
\]

Here is the local injectivity needed for (10), including at the singular locus. In a regular local ring \(A\) of \(X\), the ring \(A/(f)\) is reduced and Cohen–Macaulay, and consequently has no embedded associated prime. Because the ground field has characteristic zero and \(E\) is reduced, the linear polynomial represented by \(df\) in the symmetric algebra of \(\Omega_X^1|_E\) is nonzero at the generic point of each component of \(E\). It is therefore a nonzerodivisor in that symmetric algebra. Multiplication by \((df)^{k_j}\) is injective modulo \(f\).

Now \(\mathcal G_{j-1}\subseteq f^{-j+1}\mathcal B_m\). If a local expression \(f^{-j}(df)^{k_j}s\) belongs to \(\mathcal G_{j-1}\), then \((df)^{k_j}s\) is divisible by \(f\), and the preceding injectivity implies that \(s\) is divisible by \(f\). Conversely,

\[
f^{-j+1}(df)^{k_j}
\operatorname{Sym}^{m-k_j}\Omega_X^1
\subseteq\mathcal G_{j-1},
\]

because \(k_j\ge k_{j-1}\). Thus the kernel is exactly multiplication by \(f\) in the source. The transition factor of the quotient is \(u^{k_j-j}\), which is the transition factor of \(\mathcal O_E((j-k_j)E)\) in the local generator \(f^{k_j-j}\). This proves (10) as a global sheaf isomorphism.

## Chern-character calculation

Since \(K_X\equiv0\), the first Chern class of \(\Omega_X^1\) vanishes in real cohomology. The symmetric-power identities give, numerically,

\[
c_1(\mathcal B_m)=0,
\qquad
\operatorname{ch}_2(\mathcal B_m)=-a_m c_2(X).
\tag{11}
\]

For completeness, apply the splitting principle with Chern roots \(x_1+x_2+x_3=0\). The coefficient of \(\operatorname{ch}_2(\Omega_X^1)=-c_2(X)\) in \(\operatorname{ch}_2(\operatorname{Sym}^m\Omega_X^1)\) is

\[
\sum_{p+q+r=m}(p^2-pq)
=\frac{m(m+1)(m+2)(m+3)}{24}=a_m.
\]

Set

\[
s_j=\binom{m-k_j+2}{2},
\qquad
S_m=\sum_{j=1}^{d_m}s_j,
\qquad
T_m=\sum_{j=1}^{d_m}
s_j\left(j-k_j-\frac12\right).
\tag{12}
\]

The Chern character of each quotient in (10) can be computed on \(X\), without a Riemann–Roch formula on singular \(E\). For \(\ell=m-k_j\) and \(q=j-k_j\), use the Cartier restriction sequence

\[
0\longrightarrow
\operatorname{Sym}^{\ell}\Omega_X^1((q-1)E)
\longrightarrow
\operatorname{Sym}^{\ell}\Omega_X^1(qE)
\longrightarrow
i_*\!\left(
\operatorname{Sym}^{\ell}(\Omega_X^1|_E)
\otimes\mathcal O_E(qE)
\right)
\longrightarrow0.
\tag{13}
\]

Its degree-one and degree-two characters are respectively

\[
s_j E,
\qquad
s_j\left(j-k_j-\frac12\right)E^2.
\tag{14}
\]

Let \(\mathcal F_m=\mathcal G_{d_m}^{**}\). The inclusion into the locally free sheaf \(\mathcal B_m(d_mE)\) extends to the reflexive hull, so

\[
\mathcal B_m\subseteq\mathcal F_m
\subseteq\mathcal B_m(d_mE).
\tag{15}
\]

The quotient \(\mathcal F_m/\mathcal G_{d_m}\) is supported in codimension at least two. Its degree-two Chern character is the effective codimension-two cycle given by its generic lengths; denote this cycle by \(Z_m\). Summing (14) therefore gives

\[
\begin{aligned}
\operatorname{rk}\mathcal F_m&=r_m,\\
c_1(\mathcal F_m)&=S_m E,\\
\operatorname{ch}_2(\mathcal F_m)
&=-a_m c_2(X)+T_mE^2+[Z_m].
\end{aligned}
\tag{16}
\]

In particular \([Z_m]L\ge0\). A singularity of \(E\) introduces no uncontrolled negative error into this calculation.

The required asymptotics follow from Riemann sums. With \(x=j/(\epsilon m)\), one has \(k_j=mx+O(1)\), and hence

\[
\begin{aligned}
\frac{S_m}{m^3}
&\longrightarrow
\frac\epsilon2\int_0^1(1-x)^2\,dx
=\frac\epsilon6,\\
\frac{T_m}{m^4}
&\longrightarrow
-\frac{\epsilon(1-\epsilon)}2
\int_0^1x(1-x)^2\,dx
=-\frac{\epsilon(1-\epsilon)}{24}.
\end{aligned}
\tag{17}
\]

Together with \(a_m/m^4\to1/24\) and \(d_m/m\to\epsilon\), these imply

\[
\frac{T_m}{a_m}\longrightarrow-\epsilon(1-\epsilon),
\qquad
\frac{d_mS_m}{2a_m}\longrightarrow2\epsilon^2.
\tag{18}
\]

## Slope estimate

The Ricci-flat metric in the ample class of \(L\) makes \(\Omega_X^1\), and therefore every \(\mathcal B_m\), Hermite–Einstein of slope zero. In particular \(\mathcal B_m\) is slope polystable for the polarization \((L,L)\). The metric existence is [Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation, I*](https://doi.org/10.1002/cpa.3160310304); the implication from the Hermite–Einstein condition to polystability is [Kobayashi, *Curvature and stability of vector bundles*](https://doi.org/10.3792/pjaa.58.158). Rational scaling of an ample polarization does not affect semistability.

Write \(e=EL^2\ge0\), and use slope \(\mu_L(\mathcal A)=c_1(\mathcal A)L^2/\operatorname{rk}\mathcal A\). The two inclusions in (15) imply the following bounds on every Harder–Narasimhan slope of \(\mathcal F_m\):

\[
0\le\mu_i\le d_me.
\tag{19}
\]

For the lower bound, take any torsion-free quotient \(\mathcal F_m\twoheadrightarrow\mathcal Q\). The image of \(\mathcal B_m\) in \(\mathcal Q\) has the same rank as \(\mathcal Q\), because \(\mathcal F_m/\mathcal B_m\) is torsion. As a torsion-free quotient of a slope-zero semistable sheaf, that image has nonnegative degree. The remaining torsion quotient contributes an effective first Chern class, so \(c_1(\mathcal Q)L^2\ge0\). Apply this to the last Harder–Narasimhan quotient. For the upper bound, every subsheaf of \(\mathcal F_m\) is a subsheaf of the polystable sheaf \(\mathcal B_m(d_mE)\), whose slope is \(d_me\). Apply this to the first Harder–Narasimhan term.

Let the semistable Harder–Narasimhan quotient \(\mathcal Q_i\) have rank \(r_i\), and put \(u_i=c_1(\mathcal Q_i)L^2=r_i\mu_i\). The Bogomolov–Gieseker inequality and the Hodge index theorem give

\[
2\operatorname{ch}_2(\mathcal Q_i)L
\le\frac{c_1(\mathcal Q_i)^2L}{r_i}
\le\frac{u_i^2}{r_iL^3}.
\tag{20}
\]

The required version of Bogomolov–Gieseker holds for torsion-free slope-semistable sheaves in characteristic zero; see [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11). Additivity of the Chern character, (19), and \(\sum_i u_i=S_me\) imply

\[
\begin{aligned}
2\operatorname{ch}_2(\mathcal F_m)L
&\le\frac1{L^3}\sum_i r_i\mu_i^2\\
&\le\frac{d_me}{L^3}\sum_i r_i\mu_i\\
&=d_mS_m\frac{e^2}{L^3}
=d_mS_mR.
\end{aligned}
\tag{21}
\]

Using the nonnegative correction in (16), this yields

\[
-a_mC+T_mLE^2\le\frac{d_mS_m}{2}R.
\tag{22}
\]

Divide by \(a_m\) and let \(m\to\infty\). Equation (18) proves (3) for rational \(\epsilon\), and continuity proves it for every \(0<\epsilon<1\).

The same Bogomolov–Gieseker argument applied to \(\Omega_X^1\), whose first Chern class vanishes, gives \(C\ge0\). Approximate any nef and big real \(L\) by rational ample classes. All expressions in (1) and (3) are continuous while \(L^3>0\), so (3) and \(C\ge0\) hold in the asserted generality.

If \(N=0\), (2) is immediate. If \(N>0\), rewrite (3) as

\[
\epsilon N-\epsilon^2(N+2R)\le C.
\tag{23}
\]

Its left side is maximized at

\[
\epsilon=\frac{N}{2(N+2R)}\in(0,1/2],
\]

where it equals \(N^2/[4(N+2R)]\). This proves (2).

## Attained-ray corollary

Let \(0\ne D\) be nef on \(X\), suppose \(c_2(X)D=0\), and let \(E\) be a prime divisor with \(D^2E=0\). Choose an ample class \(H\) and apply (2) to \(L_t=D+tH\). Then

\[
C_t=t\,c_2(X)H=O(t),
\qquad
L_t^2E=2tDHE+t^2H^2E=O(t).
\tag{24}
\]

The denominator of \(R_t\) has order determined by the numerical dimension of \(D\):

\[
\begin{array}{c|c|c}
\nu(D)&L_t^3&R_t\\ \hline
1&3DH^2t^2+O(t^3)&O(1)\\
2&3D^2Ht+O(t^2)&O(t)\\
3&D^3+O(t)&O(t^2).
\end{array}
\tag{25}
\]

The indicated leading coefficient is positive in each row. Thus \(R_t\) stays bounded, and (2) gives \(\max\{0,-L_tE^2\}\to0\). Passing to the limit proves

\[
\boxed{DE^2\ge0.}
\tag{26}
\]

In particular, if \(D^2\equiv0\) and \(c_2(X)D=0\), (26) applies to every prime divisor. Distinct prime divisors intersect in an effective curve cycle, so nefness gives \(DEF\ge0\) for distinct primes \(E,F\). Bilinearity and closure then give \(DPQ\ge0\) for arbitrary pseudoeffective divisor classes \(P,Q\). This supplies a proof of attained square-zero copositivity without a contraction or an orbifold comparison.

## Actual-wall application

Use the smooth marked Calabi–Yau threefold setup of [the global chamber-selection argument](general-global-chamber-selection.md). Let \(Z\) be the seed model, let \(0\ne D\in\overline{\operatorname{Mov}}(Z)\) be nonbig, and fix an ample class \(H\) on \(Z\). For the actual negative wall set \(J_D\), write

\[
a_\beta=-D\beta>0,
\qquad h_\beta=H\beta>0,
\qquad
W_\beta=\sum_{d>0}d^3n_\beta(d),
\qquad
w_\beta=\sum_{d>0}d\,n_\beta(d).
\tag{27}
\]

Assume all three of the following hypotheses:

* The second mixed wall moment is finite:
    \[
    M_2=\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2<\infty.
    \tag{28}
    \]
* The inward volume has zero first-order slope:
    \[
    \operatorname{vol}(D+tH)=o(t)
    \qquad(t\downarrow0).
    \tag{29}
    \]
* The Chern infimum over smooth marked models is zero:
    \[
    \mu(D):=\inf_Yc_2(Y)D_Y=0.
    \tag{30}
    \]

These hypotheses are separate. In particular, the argument here does not derive (30) from (28) and (29), or derive (29) from (30).

The finite moment defines the invariant form

\[
B_D(U,V)=D_ZUV+
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)(V\beta).
\tag{31}
\]

For generic \(t>0\), choose the smooth marked model \(Y_t\) on which \(L_t=(D+tH)_{Y_t}\) is ample. The established finite-moment and zero-slope calculation gives

\[
\begin{aligned}
Q_t(U,V)&:=L_tU_{Y_t}V_{Y_t}\longrightarrow B_D(U,V),\\
L_t^2E_{Y_t}&=2tB_D(H,E)+o(t),\\
L_t^3&=3bt^2+o(t^2),
\qquad b=B_D(H,H)>0.
\end{aligned}
\tag{32}
\]

These are equations (7), (16), and (17) of the cited global argument. If there is a negative wall, positivity of \(b\) follows from its positive wall contribution and \(D_ZH^2\ge0\). If there is no negative wall, \(D\) is already nef and nonzero, so \(D_ZH^2>0\); the same expansion follows by ordinary intersection theory.

There is also a Chern limit along these changing models. The [real boundary formula](general-chern-chamber-selection.md#real-boundary-formula) gives

\[
\begin{aligned}
C_t:=c_2(Y_t)L_t
&=c_2(Z)(D+tH)
-2\sum_{\beta\in J_D}w_\beta(a_\beta-th_\beta)_+,\\
C_t&\longrightarrow\mu(D)=0.
\end{aligned}
\tag{33}
\]

Indeed, \(\sum_\beta w_\beta a_\beta<\infty\) is part of that formula, and its terms dominate \(w_\beta(a_\beta-th_\beta)_+\). Thus dominated convergence applies without requiring a first mixed Chern moment or a bounded inward Chern derivative.

Fix any prime divisor \(E\) on \(Z\). Its strict transform \(E_{Y_t}\) is a reduced prime Cartier divisor on every smooth \(Y_t\), although it can be singular or nonnormal. Equations (32) show that

\[
R_t:=\frac{(E_{Y_t}L_t^2)^2}{L_t^3}
\longrightarrow
\frac{4B_D(H,E)^2}{3b}<\infty.
\tag{34}
\]

The uniformity of (2) is decisive because both the model and the singularities of the transformed divisor can vary with \(t\). It gives

\[
\max\{0,-L_tE_{Y_t}^2\}
\le2C_t+\sqrt{4C_t^2+8C_tR_t}
\longrightarrow0.
\tag{35}
\]

Since \(L_tE_{Y_t}^2\to B_D(E,E)\), one obtains

\[
B_D(E,E)\ge0
\qquad\text{for every prime divisor }E.
\tag{36}
\]

If \(E\ne F\) are prime divisors on \(Z\), their strict transforms remain distinct. Their proper intersection on the smooth threefold \(Y_t\) is an effective curve cycle. Consequently

\[
L_tE_{Y_t}F_{Y_t}\ge0,
\qquad
B_D(E,F)\ge0.
\tag{37}
\]

Every effective real divisor is a finite nonnegative linear combination of prime divisors. Equations (36) and (37), followed by continuity on the closure of the effective cone, prove (4).

## Scope

Finite birational group is not used in the uniform inequality or in this wall-limit copositivity conclusion. The estimate removes the possible negative self-intersection of a prime divisor in the limit even when its transforms have uncontrolled singularities and the Chern infimum is not attained.

It does not produce a rational class in \(\overline{\operatorname{Eff}}(Z)\cap\operatorname{rad}B_D\), does not prove that this face has an effective generator, and does not show that \(D\) becomes nef on one smooth marked model. The actual-wall conclusion is conditional on all of (28), (29), and (30). Turning these constraints into nef attainment or deformation finiteness still requires a further argument.
