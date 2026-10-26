# Divisorial reduction at a divergent-energy Chern contact

Date: 2026-10-25.

Status: a new estimate for the actual complete-intersection curves and an actual finite divisorial reduction of the divergent-energy face. The deductions await independent mathematical review. The unrestricted deformation-finiteness problem remains unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(0\ne D\in\overline{\operatorname{Mov}}(X)\) be nonbig, and let \(H\) be an integral very ample seed class. Use the actual negative-wall data

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta>0,
\qquad W_\beta>0.
\tag{1}
\]

Suppose that the second mixed wall moment diverges:

\[
\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2=\infty.
\tag{2}
\]

The [divergent-energy theorem](general-cubic-wall-attainment.md) supplies a finite-energy hyperplane

\[
\mathcal E_D=\left\{U:\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)^2<\infty\right\},
\tag{3}
\]

its normal \(\xi_D\), normalized by \(\xi_D(H)=1\), and the negative-semidefinite form

\[
Q_{\mathcal E}(U,V)=D_XUV+
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)(V\beta)
\qquad(U,V\in\mathcal E_D).
\tag{4}
\]

In particular \(D\in\operatorname{rad}Q_{\mathcal E}\). The following conclusions strengthen that theorem.

* The normal \(\xi_D\) is nonnegative on the entire pseudoeffective cone. Thus
    \[
    F=\overline{\operatorname{Eff}}(X)\cap\mathcal E_D
    \tag{5}
    \]
    is a proper exposed face containing \(D\).
* On the actual smooth model \(Y_t\) where \(L_t=(D+tH)_{Y_t}\) is ample, every \(U\in\mathcal E_D\) satisfies
    \[
    \boxed{\quad
    \frac{(L_t^2U_{Y_t})^2}{L_t^3}\longrightarrow0.
    \quad}
    \tag{6}
    \]
    This estimate requires neither a zero Chern infimum nor zero initial volume slope.
* If, in addition, \(\mu(D)=0\), then
    \[
    \boxed{\operatorname{span}_{\mathbb R}F
    \subseteq\operatorname{rad}Q_{\mathcal E}.}
    \tag{7}
    \]
* If \(\operatorname{Bir}(X)\) is finite, the actual prime divisors in \(F\) are a finite list \(E_1,\ldots,E_k\) with independent numerical classes. A finite crepant program contracts exactly these primes to a projective \(\mathbb Q\)-factorial canonical threefold \(T\). The descended supporting face is entirely movable and contains no nonzero actually effective class. This cone-theoretic reduction does not require \(\mu(D)=0\); that additional hypothesis makes \(Q_{\mathcal E}\) descend through the reduction.

No assumption \(\operatorname{vol}(D+tH)=o(t)\) is made here. Both alternatives for its initial slope remain possible in the argument. Unlike the finite-energy reduction, this result does not assert that the movable face is a single ray or that its movable lifts are unique.

## The full pseudoeffective supporting face

Write

\[
Q_t(U,V)=L_tU_{Y_t}V_{Y_t}
=L_{t,X}UV+S_t(U,V),
\tag{8}
\]

where

\[
S_t(U,V)=\sum_{a_\beta>th_\beta}
W_\beta(a_\beta-th_\beta)(U\beta)(V\beta).
\tag{9}
\]

The accepted divergent-energy calculation gives

\[
S_t(H,H)\longrightarrow\infty,
\qquad
\frac{S_t(H,-)}{S_t(H,H)}\longrightarrow\xi_D.
\tag{10}
\]

Fix any prime divisor \(E\) on \(X\). Choose a general prime member of \(|H|\) different from \(E\). Their strict transforms remain distinct Cartier prime divisors on every smooth \(Y_t\). Their intersection is an effective curve cycle, so

\[
Q_t(H,E)=L_tH_{Y_t}E_{Y_t}\ge0.
\tag{11}
\]

Divide by \(S_t(H,H)\). The seed term in (8) is bounded and disappears, while (10) identifies the limit as \(\xi_D(E)\). Thus \(\xi_D(E)\ge0\) for every prime. Nonnegative linear combination and closure give

\[
\xi_D\in\overline{\operatorname{Eff}}(X)^\vee.
\tag{12}
\]

Since \(\xi_D(H)=1\), this functional is nonzero. Its kernel is \(\mathcal E_D\), and (5) follows. This argument uses actual intersections of strict transforms; it does not infer pseudoeffectivity from the Chern-positive cone.

## A transverse complete-intersection estimate

The established first-moment and boundary-volume identities give

\[
\sum_{\beta\in J_D}W_\beta a_\beta^2h_\beta<\infty,
\qquad
D_X^3+\sum_{\beta\in J_D}W_\beta a_\beta^3=0.
\tag{13}
\]

Define the limiting curve functional

\[
\ell(U)=D_X^2U-
\sum_{\beta\in J_D}W_\beta a_\beta^2(U\beta).
\tag{14}
\]

The series converges absolutely because the effective seed orientations satisfy \(|U\beta|\le C_Uh_\beta\). It is the limit of the actual curve functionals \(L_t^2\), hence is nonnegative on pseudoeffective divisors. The preceding divergent-energy theorem gives

\[
\ell|_{\mathcal E_D}=0,\qquad \ell(H)\ge0.
\tag{15}
\]

Put \(f(t)=L_t^3=\operatorname{vol}(D+tH)\). Call a wall a head wall if \(a_\beta>th_\beta\), and a tail wall otherwise. Expanding the actual cubic and using (13)–(14) gives the exact identity

\[
\begin{aligned}
f(t)
={}&3t\ell(H)+3t^2D_XH^2+t^3H^3\\
&+\sum_{\mathrm{tail}}W_\beta
   (3t a_\beta^2h_\beta-a_\beta^3)\\
&+\sum_{\mathrm{head}}W_\beta
   (3t^2a_\beta h_\beta^2-t^3h_\beta^3).
\end{aligned}
\tag{16}
\]

Every displayed term is nonnegative: \(D\) is pseudoeffective and \(H\) is ample. On a tail wall, \(a_\beta\le th_\beta\), and on a head wall the reverse strict inequality holds. Consequently

\[
\boxed{
f(t)\ge
2\sum_{\mathrm{tail}}W_\beta a_\beta^3
+2t^2\sum_{\mathrm{head}}W_\beta a_\beta h_\beta^2.
}
\tag{17}
\]

By (2), the head sum tends to infinity. In particular,

\[
\frac{f(t)}{t^2}\longrightarrow\infty,
\qquad \frac{t}{\sqrt{f(t)}}\longrightarrow0.
\tag{18}
\]

Now fix \(U\in\mathcal E_D\), write \(u_\beta=U\beta\), and put

\[
K_U=\sum_{\beta\in J_D}W_\beta a_\beta u_\beta^2<\infty.
\tag{19}
\]

The actual polarized cubic and \(\ell(U)=0\) give

\[
\begin{aligned}
L_t^2U_{Y_t}
={}&2tD_XHU+t^2H^2U
+\sum_{\mathrm{tail}}W_\beta a_\beta^2u_\beta\\
&+\sum_{\mathrm{head}}W_\beta
  (2t a_\beta h_\beta-t^2h_\beta^2)u_\beta.
\end{aligned}
\tag{20}
\]

The fixed seed terms divided by \(\sqrt{f(t)}\) tend to zero by (18). For the tail, Cauchy–Schwarz and (17) imply

\[
\frac{\left|\sum_{\mathrm{tail}}W_\beta a_\beta^2u_\beta\right|}
{\sqrt{f(t)}}
\le\frac1{\sqrt2}
\left(\sum_{\mathrm{tail}}W_\beta a_\beta u_\beta^2\right)^{1/2}
\longrightarrow0.
\tag{21}
\]

For the head, choose any fixed finite set of wall lines \(A\). Its contribution in (20) is \(O(t)\), hence negligible after division by \(\sqrt{f(t)}\). On the remaining head walls,

\[
0<2t a_\beta h_\beta-t^2h_\beta^2
\le2t a_\beta h_\beta.
\]

Another Cauchy–Schwarz estimate gives

\[
\begin{aligned}
&\frac{\left|\sum_{\mathrm{head}\setminus A}W_\beta
 (2t a_\beta h_\beta-t^2h_\beta^2)u_\beta\right|}
 {\sqrt{f(t)}}\\
&\quad\le\sqrt2
\left(\sum_{\beta\notin A}W_\beta a_\beta u_\beta^2\right)^{1/2}.
\end{aligned}
\tag{22}
\]

The right side can be made arbitrarily small because (19) converges. First let \(t\downarrow0\), then exhaust the wall set by finite \(A\). Equations (20)–(22) prove (6).

## Vanishing on every effective direction of the face

Now assume \(\mu(D)=0\). The [real Chern boundary formula](general-chern-chamber-selection.md#real-boundary-formula) gives

\[
C_t=c_2(Y_t)L_t\longrightarrow0.
\tag{23}
\]

It requires no finite second moment: dominated convergence uses the already established summability of \(\sum_\beta w_\beta a_\beta\).

Let \(E\) be a prime divisor with class in \(F\). Its strict transform is reduced on every \(Y_t\). Set

\[
R_t(E)=\frac{(L_t^2E_{Y_t})^2}{f(t)},
\qquad
N_t(E)=\max\{0,-L_tE_{Y_t}^2\}.
\tag{24}
\]

By (6), \(R_t(E)\to0\). The [uniform reduced-divisor pole inequality](general-log-pole-wall-positivity.md) applies on each changing smooth model and yields

\[
N_t(E)\le2C_t+\sqrt{4C_t^2+8C_tR_t(E)}\longrightarrow0.
\tag{25}
\]

The restricted forms \(Q_t|_{\mathcal E_D}\) converge to \(Q_{\mathcal E}\). Therefore \(Q_{\mathcal E}(E,E)\ge0\). Its negative semidefiniteness forces

\[
E\in\operatorname{rad}Q_{\mathcal E}.
\tag{26}
\]

For a closed movable class \(M\in F\), one also has \(Q_t(M,M)\ge0\): approximate \(M\) by movable rational systems and intersect two general members with the ample \(L_t\). Passing to the limit and again using negative semidefiniteness gives

\[
F\cap\overline{\operatorname{Mov}}(X)
\subseteq\operatorname{rad}Q_{\mathcal E}.
\tag{27}
\]

This last assertion does not require (23). For an arbitrary \(A\in F\), its divisorial Zariski decomposition

\[
A=P_\sigma(A)+N_\sigma(A)
\tag{28}
\]

has pseudoeffective summands, with \(P_\sigma(A)\) closed movable and \(N_\sigma(A)\) an effective divisor. Since \(F\) is exposed by a nonnegative functional, both summands lie in \(F\), and every prime component of \(N_\sigma(A)\) lies there as well. Equations (26)–(27) place both summands in \(\operatorname{rad}Q_{\mathcal E}\). This proves (7).

## The actual finite divisorial reduction

For the cone-theoretic reduction, assume (2) and finiteness of \(\operatorname{Bir}(X)\). The assumption \(\mu(D)=0\) is needed only for the statements about the descended quadratic form. When it holds, write

\[
d=\dim\operatorname{rad}Q_{\mathcal E}.
\tag{29}
\]

The previously proved controlled-class exclusion says

\[
\mathcal E_D\cap\overline{\operatorname{Mov}}(X)
\cap\operatorname{Eff}(X)=\{0\},
\tag{30}
\]

where \(\operatorname{Eff}\) is the unclosed cone of actually effective real divisors. The proof and accepted local chamber input are unchanged.

The actual contraction in [the finite radical-face argument](general-radical-face-attainment.md) uses an exposed pseudoeffective face and absence of nonzero actually effective movable classes in that face. Equations (5) and (30) supply these ingredients independently of the Chern infimum. The additional radical containment (7) is used to preserve the quadratic form, which is defined on \(\mathcal E_D\); this suffices because the face and every contracted direction lie in that hyperplane. The construction gives

\[
\begin{aligned}
F\cap\operatorname{Eff}(X)
&=\sum_{i=1}^k\mathbb R_{\ge0}[E_i],\\
F&=\bigl(F\cap\overline{\operatorname{Mov}}(X)\bigr)
+\sum_{i=1}^k\mathbb R_{\ge0}[E_i],
\qquad k\le\dim\operatorname{span}F-1\le\rho(X)-2.
\end{aligned}
\tag{31}
\]

For clarity, the independence and contraction are actual geometric steps. A rational numerical dependence among primes in \(F\), after clearing denominators and the finite numerical-to-linear torsion, would produce two linearly equivalent effective divisors with disjoint supports. Their pencil would be a nonzero actually effective movable class in \(F\), contradicting (30). Thus all such prime classes are independent and there are finitely many. For \(E_{\mathrm{red}}=\sum_iE_i\), independence gives \(|mE_{\mathrm{red}}|=\{mE_{\mathrm{red}}\}\) and \(\kappa(E_{\mathrm{red}})=0\). The accepted good threefold log minimal-model program for a small rational boundary \(\epsilon E_{\mathrm{red}}\) contracts all and only those prime components. Its other steps are small, and every step is crepant.

Let \(\pi:N^1(X)_{\mathbb R}\to N^1(T)_{\mathbb R}\) denote the resulting numerical quotient. Every contracted prime is killed by \(\xi_D\), so the supporting functional descends. If \(\mu(D)=0\), every contracted prime also lies in \(\operatorname{rad}Q_{\mathcal E}\), and the form descends as well:

\[
\xi_T\circ\pi=\xi_D,
\qquad
\mathcal E_T=\ker\xi_T,
\qquad
Q_T\text{ on }\mathcal E_T\quad\text{if }\mu(D)=0,
\tag{32}
\]

with, in that zero-Chern case,

\[
\operatorname{rank}Q_T=\operatorname{rank}Q_{\mathcal E},
\qquad
\dim\operatorname{rad}Q_T=d-k.
\tag{33}
\]

At a divisorial step, a pseudoeffective class downstairs has pseudoeffective total pullback upstairs, and the exceptional class is annihilated by the supporting functional. Hence the current face maps onto the next exposed face. Small modifications preserve these divisor cones. Thus

\[
\pi(F)=F_T:=\overline{\operatorname{Eff}}(T)\cap\mathcal E_T.
\tag{34}
\]

Pushing forward (31) kills the entire fixed part, so

\[
\boxed{
F_T\subseteq\overline{\operatorname{Mov}}(T),
\qquad F_T\cap\operatorname{Eff}(T)=\{0\}.}
\tag{35}
\]

The second assertion follows because a prime in \(F_T\) would lift to an actual prime in \(F\); all primes in the latter face are on the contracted list. The transformed \(D_T\) is nonzero and movable. Indeed, at a divisorial step one has \(D_Y=f^*D_{Y'}-mE\) with \(m\ge0\), by intersection with curves covering the exceptional divisor. If \(D_{Y'}=0\), the nonzero movable pseudoeffective class \(D_Y\) would be a nonpositive multiple of an effective divisor, which is impossible. The proper supporting face makes \(D_T\) nonbig. Since the kernel of \(\pi\) is the \(k\)-dimensional span of the contracted primes and \(\pi(D)\ne0\), this proves the bound in (31). If \(\mu(D)=0\), (7) additionally gives \(D_T\in\operatorname{rad}Q_T\) and \(k\le d-1\).

## The two slope alternatives

The functional \(\ell\) in (14) is the boundary positive product \(\langle D^2\rangle\), expressed in the common divisor space. Since it annihilates the hyperplane \(\mathcal E_D\) and is nonnegative on \(H\),

\[
\ell=\ell(H)\xi_D,
\qquad
f(t)=3\ell(H)t+o(t).
\tag{36}
\]

Thus either the initial volume slope is zero, or it is positive and

\[
\mathcal E_D=\ker\langle D^2\rangle.
\tag{37}
\]

The transverse estimate (6) and actual reduction (35) apply to both cases; with \(\mu(D)=0\), so does the radical containment (7). They do not force \(\ell(H)=0\).

Nor does the reduction identify the movable face with a single ray. For a movable \(U\in F\), nonnegativity of \(Q_t(U,U)\) does yield \(\sum_\beta W_\beta h_\beta(U\beta)^2<\infty\). However, the expansion of \(L_t^2U\) may retain a term \(2t\lim_{t\downarrow0}Q_t(H,U)\). In the zero-slope divergent branch, this term need not be negligible compared with \(\sqrt{t f(t)}\). The division-by-\(t\) argument used for the finite-energy single-ray theorem therefore does not follow from (6).

No unique movable lift, target positive-product identity, or target wall system is asserted. The remaining object is an actual canonical target with a movable noneffective supporting face; producing a controlled class in that face, excluding the positive-slope alternative, or controlling the divergent energy remains a further geometric step.

The continuation [Geometry and volume of a reduced movable face](general-reduced-face-geometry.md#result) proves \(\widetilde q(T)=0\) for this finite-birational-group target with its nonzero exposed movable face containing no nonzero effective class, without assuming \(\mu(D)=0\) or zero initial slope. It transfers \(\operatorname{vol}_T(D_T+tA)/t^2\to\infty\) for every big \(A\), with any number of exceptional primes. If \(D\) has full rational rank and exactly one prime is contracted, the movable lift is unique and linear and the initial slope transfers; a zero source slope then gives target volume \(o(t)\), excluding nefness on every projective \(\mathbb Q\)-factorial small modification. Irrational lift differences with several exceptional primes, selection of a rational or effective face class, and the implication from \(\mu(D)=0\) to zero slope remain unresolved.

Continuation (2026-10-27): under the separate zero-initial-slope hypothesis, the [refined-face theorem](general-null-tail-attainment.md) chooses a relatively exposed subface before contraction. Its movable part is a single ray, and contracting only its fixed primes gives a target with unique movable lifts and no nef small modification. No zero-Chern-infimum, rational-rank, simple-center or residue-avoidance premise is used in that theorem. It changes the target and does not settle the positive-slope branch.
