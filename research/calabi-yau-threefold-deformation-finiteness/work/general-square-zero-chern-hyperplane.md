# Square-zero positivity and the full Chern hyperplane

Date: 2026-10-25. Status: a derived prime-divisor inequality, its global bilinear consequence, and a rational selector allowed to leave the minimal rational envelope. Independent mathematical review remains pending. Actual movable-ray attainment and unrestricted deformation finiteness remain unresolved.

Continuation: [uniform divisor positivity](general-log-pole-wall-positivity.md) proves an inequality for arbitrary reduced effective divisors, recovering the prime-divisor sign here without a smoothness or log-canonicity assumption on the divisor. Its extension to an actual-wall limit additionally requires finite second mixed wall moment, \(\operatorname{vol}(D+tH)=o(t)\), and \(\mu(D)=0\); it does not prove general nef attainment.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold.

**Prime-divisor theorem.** If \(D\) is nef with \(c_2(X)D=0\), then every prime divisor \(E\) satisfies

\[
D^2E=0\quad\Longrightarrow\quad DE^2\ge0.
\tag{1}
\]

Consequently, for every square-zero nef Chern-zero class,

\[
DPQ\ge0
\qquad
\bigl(P,Q\in\overline{\operatorname{Eff}}(X)\bigr).
\tag{2}
\]

This concerns the full pseudoeffective cone, including fixed prime divisors. The bilinear inequality descends through the compatible full-null contraction to the canonical target by total pullback.

There is also a selection criterion on the smooth source. Suppose that \(D\ne0\) has irrational ray, \(D^2=c_2(X)D=0\), and no prime divisor is fully \(D\)-null. Put

\[
K=\ker\bigl(c_2(X):N^1(X)_{\mathbb R}\to\mathbb R\bigr),
\qquad q_D(u,v)=Duv.
\tag{3}
\]

**Full-hyperplane selector.** If \(q_D|_K\) has a positive direction, then \(X\) has a nonzero rational nef Chern-zero class. If \(c_2(X)\ne0\) as a numerical functional, the selected class is nonbig and gives a fibration under accepted semiampleness.

The direction in this criterion can lie outside the smallest rational envelope \(W\) of \(D\). Neither \(c_3(X)\ne0\), \(W^3=0\), nor a nonzero tensor index is assumed. The resulting fibration is not asserted to be the nef reduction of \(D\).

Thus absence of a rational selector in this smooth, prime-free setup forces

\[
q_D(u,u)\le0\qquad(u\in K),
\tag{4}
\]

on the entire rational Chern hyperplane. The older envelope obstruction only imposed this sign on \(W\).

## From a surface class to an attained null ray

Suppose, contrary to (1), that \(D^2E=0\) and \(DE^2<0\). Resolve the normalization of \(E\), and write

\[
\mu:S\longrightarrow E\hookrightarrow X,
\qquad L=\mu^*D.
\tag{5}
\]

The surface class \(L\) is nef. On a smooth projective surface, nef divisor classes belong to the closed cone of curves, by approximation with ample divisor classes. Hence

\[
z=\mu_*L\in\overline{\mathrm{NE}}(X),
\qquad Dz=L^2=D^2E=0,
\qquad Ez=DE^2<0.
\tag{6}
\]

Although \(z\) can be irrational and need not be represented by a single curve, the next extremal ray is actually attained. Fix a sufficiently small rational \(\epsilon>0\) for which \((X,\epsilon E)\) is klt, and an ample Cartier divisor \(H\). Choose a positive rational \(\eta\) so small that

\[
(\epsilon E+\eta H)z<0.
\tag{7}
\]

The log cone theorem gives a decomposition into the part where \(\epsilon E+\eta H\) is nonnegative and finitely many actual extremal rays negative for that functional. This is the usual finite, ample-perturbed region of the cone theorem, not an assertion of local finiteness at an irrational zero boundary. Decompose \(z\) accordingly. Every summand has nonnegative \(D\)-degree, because \(D\) is nef, while their sum has degree zero. At least one of the finitely many negative rays occurs with positive coefficient, by (7); that ray has

\[
D\eta_0=0,
\qquad E\eta_0<0.
\tag{8}
\]

The cone and contraction input is [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1](https://arxiv.org/pdf/0909.4445). Fiber type is impossible: an effective divisor has nonnegative degree on every curve not contained in it, whereas contracted curves in a fiber-type extremal contraction cover \(X\).

If the contraction is small, perform its smooth flop. The nef class descends through the contraction and pulls back nef on the other side. Equal pullbacks, or the standard flop correction formulas with \(D\eta_0=0\), preserve

\[
c_2D=0,
\qquad D^2E=0,
\qquad DE^2<0.
\tag{9}
\]

The transform of \(E\) remains prime, so the same construction supplies another attained ray. These steps are flips for the fixed initial klt pair \((X,\epsilon E)\). Every such threefold sequence terminates; one may use [Das–Hacon, Theorem 3.19, PDF p. 13](https://arxiv.org/pdf/2306.11708), which includes arbitrary choices of these log flips. No bound on \(c_2E\), no fixed degree of the curves, and no rationality of \(D\) is required.

Since (6) always supplies another negative ray while (9) holds, a divisorial step must occur. Its exceptional prime is \(E\): its contracted curves cover the exceptional divisor and must all lie in \(E\).

## The Chern contradiction at the contraction

Write the resulting contraction as

\[
f:X'\longrightarrow Y,
\qquad D'=f^*\beta,
\tag{10}
\]

where \(\beta\) is nef and \(Y\) is canonical with numerically trivial canonical class. The accepted [transverse ADE Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) gives

\[
0=c_2(X')D'
=\widehat c_2(Y)\beta+\sum_C\kappa_C\,\beta C,
\qquad \kappa_C>0.
\tag{11}
\]

For a generic transverse quotient surface germ, \(\kappa_C\) is the Euler number of its exceptional resolution fiber minus the reciprocal of the local group order. In particular it is strictly positive along a curve produced by this crepant divisorial contraction. Orbifold Chern nonnegativity for nef classes is [Graf–Kirschner, Proposition 6.9](https://arxiv.org/pdf/1701.04749). Thus every term on the right of (11) is nonnegative, and \(\beta C=0\) on every singular curve.

If \(f(E)\) is a point, \(D'|_E\) is numerically trivial. If its image is a curve, that image is a singular curve of the crepant target, and (11) again makes \(D'|_E\) numerically trivial. In either case \(D'E^2=0\), contradicting (9). This proves (1).

Notice that the argument ends at the first divisorial step. It uses no unproved Chern positivity for movable classes on a singular target.

## Positivity on the full pseudoeffective cone

Now assume \(D^2=0\). Equation (1) gives \(DE^2\ge0\) for every prime \(E\). For distinct primes \(E,F\), their intersection is an effective curve cycle, so nefness gives \(DEF\ge0\). Bilinearity proves (2) for effective real divisors, and continuity proves it for their closed cone.

Let \(g:Z\to Y\) be the smooth crepant source of the [full-null canonical reduction](general-square-zero-null-contraction.md), and let \(D_Z=g^*\beta\). Null flops preserve the square-zero and Chern-zero conditions, so (2) applies on \(Z\). Total pullback sends a pseudoeffective Cartier class to a pseudoeffective class. Therefore

\[
\beta PQ=D_Z(g^*P)(g^*Q)\ge0
\qquad
\bigl(P,Q\in\overline{\operatorname{Eff}}(Y)\bigr).
\tag{12}
\]

Equivalently, the map \(P\mapsto\beta P\) sends the pseudoeffective divisor cone into its dual curve cone. This transport uses total pullback, and does not identify the strict transform of a movable divisor with its total pullback.

## A direction outside the envelope

Return to the smooth setup of the full-hyperplane selector. Absence of fully null primes supplies a smooth ample surface \(S\) containing no \(D\)-null curve, by the [fixed-point incidence argument](general-null-incidence-selection.md#a-family-through-one-point). Thus \(D|_S\) is strictly nef. Put \(H=[S]\).

Suppose \(q_D|_K\) has a positive direction. The form \(q_D\) has exactly one positive eigenvalue: it is a limit of the Lorentz forms \(q_{D+\delta H}\), and \(DH^2>0\). Choose a rational \(w\in K\) with

\[
Dw^2>0,
\qquad DHw>0,
\tag{13}
\]

reversing its sign to orient it toward \(H\). For small \(s>0\), the class \(D+sw\) has

\[
H(D+sw)^2>0,
\qquad D(D+sw)^2=s^2Dw^2>0.
\tag{14}
\]

Both are open conditions, so a nearby rational \(v\in K\) satisfies them and has \(DHv>0\). Its restriction to \(S\) is big by surface Riemann–Roch. Write \(v|_S=B+G\), with \(B\) ample and \(G\ge0\). Strict nefness of \(D|_S\), together with the finite support of \(G\), makes \((D+\tau v)|_S\) ample for small \(\tau>0\), exactly as in [the auxiliary surface construction](general-square-zero-surface-selection.md#an-ample-restriction-inside-the-envelope). Its \(q_D\)-square is positive. A final rational perturbation and scaling therefore give an integral class \(u\in K\) such that

\[
u|_S\text{ is ample},
\qquad Du^2>0.
\tag{15}
\]

This construction occurs in the full rational space \(K\). It does not require that \(u\) belong to \(W\).

## Fixed displacement and a moving part

Choose integral classes \(\lambda_j\in W\) by ordinary lattice rounding, so that

\[
\lambda_j=t_jD+\delta_j,
\qquad t_j\longrightarrow\infty,
\qquad \delta_j\in B
\tag{16}
\]

for one compact subset \(B\subset W\). Since \(W\subset K\), these classes have Chern degree zero. Scale the fixed integral \(u\) in (15) once more so that, uniformly for \(\delta\in B\),

\[
D(u+\delta)^2\ge c>0,
\qquad
(u+\delta)|_S-aH|_S\text{ is ample},
\tag{17}
\]

where \(a\) is the fixed-surface vanishing constant for \(\mathcal O_X\). This is possible because the first expression has a positive quadratic leading term under scaling of \(u\), and \(u|_S\) is ample.

Set \(L_j=u+\lambda_j\). These are integral classes in \(K\). Their restrictions satisfy the [iterated hyperplane vanishing criterion](general-square-zero-surface-selection.md#hyperplane-vanishing-without-a-global-positivity-hypothesis), so

\[
H^2(X,L_j)=H^3(X,L_j)=0.
\tag{18}
\]

Riemann–Roch and \(D^2=0\) give

\[
h^0(X,L_j)\ge\chi(X,L_j)
=\frac{t_j}{2}D(u+\delta_j)^2+O(1)
\longrightarrow\infty.
\tag{19}
\]

All errors are uniform because \(\delta_j\) stays in the fixed compact set. No rate of Diophantine approximation is used, and the displacement \(u\) outside \(W\) stays fixed rather than tending to zero.

Write the complete linear system as a fixed divisor plus a system without fixed divisors:

\[
L_j=F_j+M_j.
\tag{20}
\]

For large \(j\), the integral movable class \(M_j\) is nonzero because \(h^0(L_j)>1\). Every prime divisor on \(X\) has nonnegative Chern degree: by [the negative-prime theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null), a negative-Chern prime would be fully \(D\)-null, contrary to the hypothesis. The Chern functional is also nonnegative on the movable cone. Therefore

\[
0=c_2(X)L_j=c_2(X)F_j+c_2(X)M_j,
\qquad
c_2(X)F_j\ge0,\quad c_2(X)M_j\ge0,
\tag{21}
\]

and \(c_2(X)M_j=0\). The established [movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) makes \(M_j\) nef.

If the Chern functional is nonzero, its nonnegativity on all effective primes extends to the pseudoeffective cone and makes it strictly positive on the big cone. Thus \(M_j\) is nonbig. Accepted semiampleness yields a fibration. If the Chern functional is identically zero, a rational ample class already supplies a rational nef Chern-zero class. This proves the full-hyperplane selector. \(\square\)

## Remaining boundary

The bilinear theorem (2) transports to the reduced canonical target, but the moving-part step (21) has only been proved here on the smooth source with no fully null prime. Absence of such primes on the canonical target does not automatically make its transported Chern functional nonnegative on every prime. For an effective target divisor, total pullback can contain exceptional primes with negative Chern degree, and the strict transform need not have the same Chern pairing. Extending (21) would require actual control of this exceptional correction; it is part of the shared compensation problem.

Even in the smooth prime-free setup, the new selector does not exclude (4). Global positivity on pseudoeffective pairs and nonpositivity on the rational Chern hyperplane can coexist at an irrational boundary ray. Neither statement provides a nef endpoint for the original movable radical ray. The remaining input is therefore a geometric selector in this full-hyperplane nonpositive case, or an independent attainment mechanism, not a missing approximation rate inside the old envelope.

Continuation (2026-10-27): the [general reflexive theorem](general-reflexive-flop-compensation.md) closes local compensation for arbitrary smooth flops. With the matching second-Chern-character functional, the [initial-defect theorem](general-initial-log-defect-selection.md) proves rational Chern nonnegativity and equality-to-nef for the A₁/V₄ quotient sector while retaining the original singular-curve annihilators. Arbitrary canonical exceptional support and production of a rational effective class inside the specified irrational null face remain outside this result.

Continuation (2026-10-27): the [conic closed-cone theorem](general-conic-null-rational-selection.md) now settles positivity and real equality-to-nef on the full constrained movable cone for A₁/V₄ targets. It also confines potentially negative fixed-prime pullback corrections to rational conic components with at most one enhancement branch. The actual valuation coefficients of those fixed primes are not bounded by their image-curve degrees, so the fixed-part removal step here is still not automatic.
