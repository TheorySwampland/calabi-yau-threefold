# Logarithmic budgets at a positive-slope wall limit

Date: 2026-10-27. Status: exact infinite-history logarithmic budgets, a uniform averaged bound on exceptional intersection vectors, concentration on rational annihilators of movable-lift differences, and a sharper transverse estimate in the positive-volume-slope branch. An actual lower-dimensional fibration would make the positive-slope class effective; the final section proves this implication without assuming nef attainment. The deductions await independent mathematical review. No implication from zero Chern infimum to zero volume slope, termination of a sparse wall tail, or unrestricted deformation-finiteness conclusion is proved.

## Result

Use the actual divergent-wall setup of [the divergent-face reduction](general-divergent-face-reduction.md). In particular, \(X\) is a smooth strict projective Calabi–Yau threefold, \(0\ne D\in\overline{\operatorname{Mov}}(X)\) is nonbig, \(H\) is integral ample, and

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta>0,
\qquad
\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2=\infty.
\tag{1}
\]

Assume \(\mu(D)=0\). Write

\[
F=\overline{\operatorname{Eff}}(X)\cap\ker\xi_D,
\qquad
G=F\cap\overline{\operatorname{Mov}}(X),
\qquad S=\operatorname{span}_{\mathbb R}G.
\tag{2}
\]

Let \(E\) be any reduced divisor whose prime components lie in \(F\). The logarithmic functionals are

\[
\Theta_E=c_2(X)+\frac23E^2-[Z_E],
\qquad
\Psi_E=c_2(X)+\frac12E^2-[Z_E].
\tag{3}
\]

Take the actual directed history selected by \(D+tH\), and let \(Y_t\) be the smooth model on which \(L_t=(D+tH)_{Y_t}\) is ample. The first conclusions do not require any sign for the initial volume slope.

* Both logarithmic pairings with \(D\) are nonnegative on every smooth marked model, have infimum zero, and equal the sum of the nonnegative costs of the remaining directed history. There is no residue-avoidance, normality, irreducibility, or ordinary-flop assumption.
* Put
    \[
    B(t)=\sum_\beta w_\beta\min(a_\beta,t h_\beta),
    \qquad
    S_E(t)=\sum_\beta W_\beta\min(a_\beta,t h_\beta)(E\beta)^2.
    \tag{4}
    \]
    Then the actual transformed residue cycle satisfies the exact bound
    \[
    \boxed{
    \frac23S_E(t)+L_tZ_{E_{Y_t}}
    \le2B(t)+tHZ_E.
    }
    \tag{5}
    \]
* If \(\operatorname{Bir}(X)\) is finite, let \(E_1,\ldots,E_k\) be all primes in \(F\), put \(K=\operatorname{span}_{\mathbb R}\{E_i\}\), and set
    \[
    e_{i,\beta}=E_i\beta,
    \qquad
    T_\beta=\sum_i e_{i,\beta}^2+
    \left(\sum_i e_{i,\beta}\right)^2.
    \tag{6}
    \]
    For a fixed finite constant \(Z_H\ge0\) depending only on the initial reduced subunions,
    \[
    \boxed{
    \sum_\beta W_\beta\min(a_\beta,t h_\beta)T_\beta
    \le12B(t)+6tZ_H.
    }
    \tag{7}
    \]
    There are cofinally many actual negative wall lines with \(T_\beta\le12\), hence with every \(|E_i\beta|\le3\). Furthermore, for every \(V\in S\cap K\),
    \[
    \boxed{
    \frac{\sum_{V\beta\ne0}w_\beta\min(a_\beta,t h_\beta)}{B(t)}
    \longrightarrow0.
    }
    \tag{8}
    \]
    Thus the normalized Chern tail concentrates on walls annihilating the rational envelope of every possible movable-lift difference. This is concentration, not eventual finite wall support.

Now impose the remaining positive-slope condition

\[
\langle D^2\rangle=\lambda\xi_D,
\qquad\lambda>0,
\qquad
f(t):=\operatorname{vol}(D+tH)=3\lambda t+o(t).
\tag{9}
\]

With \(C_t=c_2(Y_t)L_t\), every reduced \(E\) as above satisfies

\[
\boxed{
\frac{(L_t^2E_{Y_t})^2}{f(t)}=o(C_t),
\qquad
L_t^2E_{Y_t}=o\!\left(\sqrt{tC_t}\right)=o(C_t).
}
\tag{10}
\]

The earlier transverse estimate only gave a limit of zero for the first quantity. Formula (10) compares its decay directly with the vanishing Chern degree.

Finally, a nontrivial algebraic fibration on a higher smooth model, with the divisorial positive part of \(D\) numerically trivial on the general fibre, would make \(D\) actually real effective. The accepted real-effective program would then attain a nef semiample model. Thus a surviving positive-slope accumulation class admits no such reduction of dimension less than three. A boundary movable curve class \(\lambda\xi_D\) is not itself the required fibration.

## The logarithmic endpoint is zero

The divergent-face theorem gives, for every reduced support under consideration,

\[
C_t\longrightarrow0,
\qquad
Q_t(E,E):=L_tE_{Y_t}^2\longrightarrow0,
\qquad
R_t(E):=\frac{(L_t^2E_{Y_t})^2}{f(t)}\longrightarrow0.
\tag{11}
\]

The first assertion uses \(\mu(D)=0\); the second uses that every prime in \(F\) is in the radical of \(Q_{\mathcal E}\); the third is the actual transverse estimate. The refined logarithmic inequality retains the effective residue cycle:

\[
0\le L_tZ_{E_{Y_t}}
\le C_t+\frac23Q_t(E,E)+\frac13R_t(E)
\longrightarrow0.
\tag{12}
\]

Therefore

\[
\Theta_{E_{Y_t}}L_t\longrightarrow0,
\qquad
\Psi_{E_{Y_t}}L_t\longrightarrow0.
\tag{13}
\]

No stabilization of the divisor or its residue cycle is used.

## An exact budget for an infinite directed history

Use either logarithmic functional in (3), denoting it temporarily by \(\Phi\). At a directed step \(j\), let

\[
K_j(U)=\Phi_{E_j}U_j-\Phi_{E_{j+1}}U_{j+1},
\qquad d_j=K_j(D).
\tag{14}
\]

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md) gives \(d_j\ge0\) for both choices of \(\Phi\). If the step occurs at parameter \(\tau_j>0\), its wall class \(D+\tau_jH\) descends to the common contraction. Corresponding Chern functionals have equal pairing there. Thus

\[
K_j(D+\tau_jH)=0,
\qquad
b_j:=-K_j(H)=\frac{d_j}{\tau_j}\ge0.
\tag{15}
\]

This formulation also handles a reducible contraction locus. A group of steps at the same parameter may be kept as a finite group; no ordinary decomposition is needed.

For generic positive \(t\), only finitely many wall parameters exceed \(t\), and telescoping gives

\[
\Phi_{E_{Y_t}}L_t
=\Phi_E\cdot D+t\Phi_E\cdot H
-\sum_{\tau_j>t}(d_j-tb_j),
\tag{16}
\]

Each summand \((d_j-tb_j)_+\) increases to \(d_j\) as \(t\downarrow0\). Combining (13) and monotone convergence yields the exact finite budget

\[
\boxed{\Phi_E\cdot D=\sum_jd_j<\infty.}
\tag{17}
\]

In particular, on the selected model,

\[
\boxed{
\Phi_{E_{Y_t}}D_{Y_t}=\sum_{\tau_j\le t}d_j\ge0,
}
\tag{18}
\]

and

\[
\boxed{
\Phi_{E_{Y_t}}L_t
=t\Phi_E\cdot H+
\sum_{\tau_j\le t}d_j+
t\sum_{\tau_j>t}b_j
\ge t\Phi_E\cdot H.
}
\tag{19}
\]

The same argument can start from any smooth marked model and any ample seed there. The finite-energy hyperplane, its supporting face, the radical condition, and \(\mu(D)=0\) persist under a finite seed change. Applying (17) from that seed proves nonnegativity of its pairing with \(D\). Equation (18) tends to zero along the selected path. Hence

\[
\boxed{
\inf_Y\Theta_{E_Y}D_Y
=\inf_Y\Psi_{E_Y}D_Y=0,
\qquad
\Theta_{E_Y}D_Y,\ \Psi_{E_Y}D_Y\ge0
\text{ on every smooth marked }Y.
}
\tag{20}
\]

These are logarithmic envelopes obtained from actual reflexive transport. For \(\Psi\), a zero cost forces the old contracted curves into the reduced support by the general compensation theorem. An infinite convergent sum in (17) can nevertheless have infinitely many positive summands. No eventual-zero conclusion follows from (17) or (20).

## The averaged intersection budget

The exact Chern boundary formula gives

\[
C_t=t\,c_2(X)H+2B(t).
\tag{21}
\]

Since \(E\in\operatorname{rad}Q_{\mathcal E}\), the actual cubic formula gives

\[
Q_t(E,E)=tHE^2-S_E(t).
\tag{22}
\]

Apply (19) to \(\Theta\). Substituting (21)–(22) and

\[
\Theta_EH=c_2(X)H+\frac23HE^2-HZ_E
\]

cancels all fixed Chern and square terms, leaving exactly (5). For \(\Psi\), the same calculation gives (5) with coefficient \(1/2\) in place of \(2/3\); the rank-three discriminant supplies the stronger averaged bound.

In particular, if the initial reduced divisor is smooth, then \(Z_E=0\), and

\[
\sum_\beta W_\beta\min(a_\beta,t h_\beta)(E\beta)^2
\le3\sum_\beta w_\beta\min(a_\beta,t h_\beta).
\tag{23}
\]

This does not prohibit a large individual incidence. It requires its contribution to be paid for by the rest of the actual Chern tail.

For the full finite list of primes, apply (5) to every reduced subunion \(E_A=\sum_{i\in A}E_i\), including the empty set, and put

\[
Z_H=2^{-k}\sum_{A\subseteq\{1,\ldots,k\}}HZ_{E_A}.
\tag{24}
\]

For every integer vector \(e=(e_1,\ldots,e_k)\),

\[
2^{-k}\sum_A\left(\sum_{i\in A}e_i\right)^2
=\frac14\left(\sum_i e_i^2+\left(\sum_i e_i\right)^2\right).
\tag{25}
\]

Average (5), discard the nonnegative transformed residue terms, and use (25). This proves (7), with a constant independent of the number of primes.

The wall set is infinite, and every \(w_\beta h_\beta\) is a positive integer. Hence

\[
\frac{B(t)}t
=\sum_\beta w_\beta\min(a_\beta/t,h_\beta)
\longrightarrow\infty.
\tag{26}
\]

Also \(W_\beta\ge w_\beta\). If every sufficiently late wall had \(T_\beta>12\), integrality would give a uniform strict gap above 12. A fixed finite prefix contributes only \(O(t)\). Equations (7) and (26) would then be incompatible. There are therefore cofinally many walls with \(T_\beta\le12\). This finite lattice set is stronger than a coordinate bound on that subsequence, but it is not a bound for all sufficiently late walls.

More quantitatively, for every \(R>0\),

\[
\boxed{
\sum_{T_\beta>R}w_\beta\min(a_\beta,t h_\beta)
\le\frac{12}{R}B(t)+\frac{6t}{R}Z_H.
}
\tag{27}
\]

## Concentration on the rational annihilator

Take \(V\in S\cap K\), writing \(V=\sum_i v_iE_i\) with arbitrary real coefficients. The stronger movable-face moment gives

\[
\sum_\beta W_\beta h_\beta(V\beta)^2<\infty.
\tag{28}
\]

For a fixed \(R\), the values \(\sum_i v_ie_i\) for integral vectors satisfying \(\sum e_i^2\le R\) form a finite set. Any nonzero value has a positive minimum absolute size. Since \(W_\beta h_\beta\ge1\), (28) implies that only finitely many walls can have both \(T_\beta\le R\) and \(V\beta\ne0\).

Those finitely many walls contribute \(O(t)\) to the numerator of (8). The remainder lies in \(T_\beta>R\), so (26)–(27) give

\[
\limsup_{t\downarrow0}
\frac{\sum_{V\beta\ne0}w_\beta\min(a_\beta,t h_\beta)}{B(t)}
\le\frac{12}{R}.
\]

Let \(R\to\infty\). This proves (8).

Let \(W(V)\) be the smallest rational subspace containing \(V\). Each wall pairing is rational, so \(V\beta=0\) is equivalent to annihilation of all of \(W(V)\). Thus (8) gives concentration on a rational annihilator, even when the lift direction itself is irrational. For a finite basis of \(S\cap K\), the union bound gives the corresponding simultaneous statement. If one such \(V\) has full rational rank in \(K\), the Chern mass concentrates on walls satisfying \(E_i\beta=0\) for every \(i\).

These conclusions do not show that the exceptional span misses \(S\), nor that the nonzero wall support of \(V\) is finite. A sparse set of increasingly large exceptional intersection vectors is not excluded by (27)–(28).

## The positive-slope transverse improvement

Assume (9). Set

\[
m_\beta(t)=W_\beta\min(a_\beta/t,h_\beta),
\qquad M_E(t)=\sum_\beta m_\beta(t)(E\beta)^2
=\frac{S_E(t)}t.
\tag{29}
\]

By (5), after discarding the nonnegative residue term,

\[
M_E(t)\le3\frac{B(t)}t+\frac32HZ_E
=O(C_t/t).
\tag{30}
\]

Here \(C_t/t\to\infty\) by (21) and (26). The actual polarized cubic and \(\langle D^2\rangle(E)=0\) give

\[
\frac{L_t^2E_{Y_t}}t
=2DHE+tH^2E+
\sum_\beta m_\beta(t)(E\beta)b_\beta(t),
\tag{31}
\]

where

\[
b_\beta(t)=
\begin{cases}
2a_\beta-th_\beta,&a_\beta>th_\beta,\\
a_\beta,&a_\beta\le th_\beta.
\end{cases}
\qquad |b_\beta(t)|\le2a_\beta.
\tag{32}
\]

The first wall moment is finite:

\[
\sum_\beta W_\beta h_\beta a_\beta^2<\infty,
\qquad m_\beta(t)\le W_\beta h_\beta.
\tag{33}
\]

If \(M_E(t)\) stays bounded, Cauchy–Schwarz makes the right side of (31) bounded. If \(M_E(t)\to\infty\), split the series at a fixed finite set. That finite part divided by \(\sqrt{M_E(t)}\) tends to zero; the complementary part divided by \(\sqrt{M_E(t)}\) has absolute value at most

\[
2\left(\sum_{\beta\text{ outside the finite set}}
W_\beta h_\beta a_\beta^2\right)^{1/2}.
\tag{34}
\]

Exhausting the wall set shows that the square of (31) is \(o(M_E(t))\) in the divergent case. Together with (30) and \(C_t/t\to\infty\), both cases give

\[
\left(\frac{L_t^2E_{Y_t}}t\right)^2=o(C_t/t).
\tag{35}
\]

Since \(f(t)\sim3\lambda t\), equation (35) proves (10). The final equality there uses \(t/C_t\to0\).

The second normal used in the zero-slope refinement does not vanish on this branch. Indeed, on \(S\) write

\[
\Gamma_H(U,V)=\sum_\beta W_\beta h_\beta(U\beta)(V\beta),
\qquad
\eta_D(U)=HDU-\Gamma_H(D,U).
\tag{36}
\]

Then \(HD^2=\Gamma_H(D,D)+\lambda\). For nonzero \(U\in G\), \(HU^2\ge\Gamma_H(U,U)\ge0\). Hodge index and Cauchy–Schwarz give \(\eta_D(U)>0\): when \(HU^2>0\), the positive gap \(\lambda\) makes the inequality strict; when \(HU^2=0\), \(\Gamma_H(U,U)=0\) while the positive Hodge vector \(D\) has \(HDU>0\). Thus this normal has no nonzero movable zero class to select in the positive-slope case.

## An algebraic reduction would force effectivity

The following implication uses actual global geometry and does not require a Chern hypothesis.

**Lemma.** Let \(D\) be a nonbig closed movable real class on a smooth projective threefold, with \(\langle D^2\rangle\ne0\). Suppose a smooth birational model \(p:W\to X\) has a surjective morphism with connected fibres \(f:W\to S\), where \(\dim S<3\), such that

\[
P_\sigma(p^*D)|_F\equiv0
\quad\text{on the general fibre }F.
\tag{37}
\]

Then \(D\) is numerically represented by an effective real divisor.

[Lehmann, *Numerical triviality and pullbacks*, Theorem 5.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf#page=11) gives higher smooth models \(\phi:Y\to X\), \(g:Y\to S'\), and a pseudoeffective real divisor \(B\) on the smooth base, such that

\[
P_\sigma(\phi^*D)\equiv P_\sigma(g^*B).
\tag{38}
\]

For a surface base, write its Zariski decomposition \(B=P+N\). We first justify the useful exact identity

\[
P_\sigma(g^*B)=g^*P.
\tag{39}
\]

Since \(g^*P\) is nef and \(g^*N\ge0\),

\[
M:=P_\sigma(g^*B)=g^*P+R,
\qquad 0\le R\le g^*N.
\]

Choose an ample class \(A\) on \(Y\), and set \(T=g_*(R\cdot A)\). It is an effective curve cycle supported on \(\operatorname{Supp}N\). For each component \(C_i\) of \(N\), movability of \(M\), effectivity of \(g^*C_i\), and \(PC_i=0\) give

\[
0\le M\cdot g^*C_i\cdot A=T\cdot C_i.
\tag{40}
\]

Negative definiteness of the intersection matrix of \(\operatorname{Supp}N\) forces \(T=0\): otherwise \(T^2<0\), whereas (40) makes \(T^2\ge0\). Hence every component of \(R\) is \(g\)-exceptional. [Lehmann, Lemma 2.14](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/trivmorph.pdf#page=6) then gives

\[
R\le N_\sigma(g^*P+R)=N_\sigma(M)=0,
\]

proving (39).

If the base has dimension at most one, its pseudoeffective class is nef and its pullback has square zero. If the base is a surface but \(P^2=0\), the same is true of \(g^*P\). Equations (38)–(39), invariance of positive products on removing the negative part, and birational pushforward would then force \(\langle D^2\rangle=0\). Thus the base must be a surface and \(P^2>0\).

A nef real surface class of positive square is big, hence has an effective real representative. Pull that representative back to \(Y\) and push it to \(X\). Since \(D\) is closed movable, the negative part of \(\phi^*D\) is \(\phi\)-exceptional, so the resulting effective divisor represents \(D\). This proves the lemma.

For a Calabi–Yau threefold, the [accepted actual-real-effectivity program](general-wall-attainment.md#actual-real-effectivity) now reaches a nef real semiample model. This is incompatible with the infinite negative actual wall set in (1), by the accepted attainment criterion, even without a birational-group assumption. Under finite birational group, the local chamber theorem additionally excludes general chamber accumulation at that effective class. Consequently every surviving class in (9) fails (37) for every lower-dimensional algebraic reduction on a higher model.

This formulation uses numerical triviality on an actual general fibre. It does not identify positive-product numerical dimension with the dimension of a reduction map. In particular, the single movable curve class \(\langle D^2\rangle=\lambda\xi_D\), even when it is rational, does not establish (37).

## Remaining mechanism

The new reflexive compensation supplies an infinite-history budget, not merely a finite-history inequality. It gives cofinal bounded exceptional intersection vectors and asymptotic concentration on rational annihilators without the former residue-avoidance hypothesis. The positive-volume-slope assumption strengthens the scale of the transverse error, but it does not change convergence of positive costs into finite support.

The exact remaining alternatives are to eliminate the sparse charged wall set by further geometry, to obtain an algebraic reduction satisfying (37), or to prove a new relation forcing \(\lambda=0\). The finite rational-history equality theorem on an \(A_1/V_4\) canonical target does not supply any of these inputs: its rational effectivity and initial numerical-triviality conditions still have to be produced. No contradiction is inferred merely from failure of nef attainment.

Continuation on 2026-10-27: [the conductor criterion](general-sparse-wall-rigidity.md) upgrades cofinal incidence control to eventual bounded integral incidence if the global sections of each fixed prime's normalization conductor quotient stay bounded. Under full rational rank, strong moments then give unique movable lifts. Failure would require cubic conductor spikes on walls carrying asymptotically zero Chern mass. The compact comparison with unbounded conductor has infinite birational group, and no finite-group conductor bound or termination is proved. Independently, [arithmetic null selection](general-arithmetic-null-cone-selection.md) shows that a high-rank nonfibered nef null ray requires infinitely many actual contraction walls in every neighborhood.

Continuation on 2026-10-27: [the horizontal conic estimate](general-horizontal-conic-escape.md) proves 0<DF≤6(−DE²)+2c₂D for an actual normal primitive type-III horizontal escape, using arbitrary smooth rank-one flop spectra. Recurrent escapes along one selected history force ruling degrees to zero. Explicit local models show why fixed crepant valuations and a fixed normalization do not give termination after the target changes.
