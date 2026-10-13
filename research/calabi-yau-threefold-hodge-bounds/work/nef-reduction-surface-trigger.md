# A surface trigger for nef reduction

Date: 2026-10-14. Status: new conditional deduction, pending independent review. The surface normalization mechanism is established in [singular invariant surface](singular-invariant-surface.md); its geometric part applies to arbitrary prime divisors, without a foliation.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\sim0\), and let \(D\) be a nef rational Cartier divisor with \(\nu(D)=2\). Suppose that a prime divisor \(B\subset X\) satisfies

\[
D^2B=0
\tag{1}
\]

and its normalization is not uniruled. Then

\[
\boxed{n(D)=2.}
\tag{2}
\]

Consequently \(D\) is numerically equivalent to a semiample rational divisor. If \(H^1(X,\mathcal O_X)=0\), then \(D\) itself is semiample and defines a fibration with two-dimensional image.

The same semiampleness conclusion holds for a nef rational Cartier divisor \(D_Y\) on a projective canonical threefold \(Y\) with a projective smooth crepant model \(g:X\to Y\), provided \(K_X\sim0\), \(H^1(X,\mathcal O_X)=0\), \(\nu(D_Y)=2\), and there is a prime \(B_Y\) with non-uniruled normalization and \(D_Y^2B_Y=0\). In particular it applies to the reduced \(\mathbf Q\)-factorial canonical targets considered in [canonical null restriction](canonical-null-restriction.md).

No Chern-nullity hypothesis is needed for this theorem. No extremality, contractibility, normality, or foliation invariance is assumed for the initial prime \(B\).

## Intersection sign

Write \(q_D(U,V)=DUV\). As a limit of ample Hodge forms, \(q_D\) has at most one positive eigenvalue. For an ample \(H\),

\[
q_D(H,H)>0,\qquad
q_D(D,D)=D^3=0,\qquad
q_D(D,H)=D^2H>0.
\]

Thus the nondegenerate quotient of \(q_D\) is Lorentzian and the image of \(D\) is a nonzero isotropic vector. Its orthogonal space is negative semidefinite. Condition (1) therefore implies

\[
DB^2\leq0.
\tag{3}
\]

The normalization calculation below supplies the opposite sign and controls every negative curve of \(B\).

## Normalization and effective error

Let \(\eta:\overline B\to B\) be the normalization and let \(\mu:T\to\overline B\) be the minimal resolution of the normal surface. Put \(h=\eta\circ\mu\). The resolution here is minimal; an arbitrary resolution does not supply the sign of the exceptional error used below.

Because \(B\) is Cartier in the smooth \(X\), it is Gorenstein and adjunction gives \(K_B\sim B|_B\). Finite duality gives an effective conductor divisor \(C\) on \(\overline B\) with

\[
\eta^*K_B=K_{\overline B}+C.
\tag{4}
\]

The sum on the right is Cartier; its separate summands need not be \(\mathbf Q\)-Cartier. Let \(C_T\) be the strict transform. With compatible canonical divisors, write

\[
K_T+C_T=h^*K_B+A,
\tag{5}
\]

where \(A\) is \(\mu\)-exceptional. For each exceptional irreducible curve \(E\), minimality and adjunction imply

\[
K_TE=2p_a(E)-2-E^2\geq0.
\]

Indeed the exceptional intersection matrix is negative definite, and minimality excludes a smooth rational exceptional curve of self-intersection \(-1\). Since \(C_T\) is effective and contains no exceptional component, \(C_TE\geq0\). Thus \(A\) is relatively nef, and the surface negativity lemma gives \(A\leq0\). Consequently

\[
h^*K_B=K_T+C_T+Z,\qquad Z=-A\geq0.
\tag{6}
\]

The exact conductor and negativity argument, including arbitrary nonnormal primes, is recorded in [the normalization calculation](singular-invariant-surface.md#导子与极小解消), with the finite-duality input from the [Stacks Project](https://stacks.math.columbia.edu/tag/0BUK).

The assumption on \(\overline B\) makes \(T\) non-uniruled. Let \(p:T\to T_0\) be its smooth minimal model. Then \(K_{T_0}\) is nef and \(K_T=p^*K_{T_0}+E_0\), with \(E_0\geq0\). Equation (6) becomes

\[
M:=h^*(B|_B)=P+E,
\qquad
P=p^*K_{T_0}\ \text{nef},\qquad
E=E_0+C_T+Z\geq0.
\tag{7}
\]

Set \(L=h^*(D|_B)\), which is nef. Equations (3) and (7) give

\[
0\geq DB^2=L M=L P+L E\geq0.
\tag{8}
\]

All terms in the final sum are nonnegative, so

\[
DB^2=0,\qquad LP=0,\qquad LE_i=0
\quad\text{for every component }E_i\text{ of }E.
\tag{9}
\]

If an irreducible curve \(\Gamma\subset X\) satisfies \(B\Gamma<0\), it lies in \(B\). Choose an irreducible curve \(\widetilde\Gamma\subset T\) dominating it. Projection formula gives

\[
M\widetilde\Gamma
=\deg(\widetilde\Gamma/\Gamma)\,B\Gamma<0.
\]

By (7), this forces \(\widetilde\Gamma\) to be a component of \(E\), and (9) then gives \(D\Gamma=0\). There are only finitely many such image curves. This proves both facts needed for the birational step:

\[
\boxed{\text{Every }B\text{-negative curve is }D\text{-trivial, and there are finitely many.}}
\tag{10}
\]

## Directed flop

Choose a small rational \(\epsilon>0\) such that \((X,\epsilon B)\) is klt, and run its MMP. By (10), a negative extremal contraction has exceptional locus contained in finitely many curves, so it is small. Since \(K_X\sim0\), its flip is a flop. The smooth threefold flop theorem keeps the new model smooth and projective, with trivial canonical bundle.

Each contracted ray is \(D\)-trivial. Contraction descent therefore identifies the transforms of \(D\) as pullbacks of the same rational Cartier divisor from the contraction base. The transform remains nef, and the common pullback preserves

\[
\nu(D)=2,\qquad D^2B=0,\qquad DB^2=0.
\tag{11}
\]

The normalization of the transformed prime remains birational to \(\overline B\), hence non-uniruled. The argument (4)–(10) applies afresh at every step. Termination of the MMP directed by the fixed effective boundary gives finitely many such flops and a smooth model \(X'\) on which the transform \(B'\) is nef. Threefold log abundance makes \(B'\) semiample.

These are precisely the birational inputs of [the surface flop argument](singular-invariant-surface.md#负交曲线与-flop): [Kollár, *Flops*, Theorem 2.4](https://doi.org/10.1017/S0027763000001240) for smoothness, [Kawamata, *Termination of log flips for algebraic 3-folds*](https://doi.org/10.1142/S0129167X92000308) for termination, and [Keel–Matsuki–McKernan, *Log abundance theorem for threefolds*](https://doi.org/10.1215/S0012-7094-94-07504-2), with its [correction](https://arxiv.org/abs/math/0302360), for the effective nef boundary. Abundance is applied to \(\epsilon B'\), not to the original possibly noneffective \(D\).

## Covering null curve

The nonzero effective nef divisor \(B'\) is not big. Otherwise Kodaira's lemma and nefness would imply \(D'(B')^2>0\), contradicting (11). Explicitly, write \(B'\equiv A+F\) with \(A\) ample and \(F\geq0\); then

\[
D'(B')^2\geq D'B'A\geq D'A^2>0.
\]

Let \(f:X'\to T\) be the connected-fibre morphism given by \(B'\). Its image has dimension one or two.

If \(\dim T=2\), a general fibre is a curve and its \(D'\)-degree is zero by \(D'(B')^2=0\). These curves cover \(X'\).

If \(\dim T=1\), a general fibre \(F\) is a smooth surface with trivial canonical bundle, hence a K3 or abelian surface. Since \(B'\) is proportional to the fibre class, \((D'|_F)^2=0\) follows from \((D')^2B'=0\). If \(D'|_F\equiv0\), all curves in \(F\) have degree zero. Otherwise a rational nef square-zero class on a K3 surface gives an elliptic fibration; on an abelian surface its numerical class comes from an elliptic quotient. In either case curves of \(D'\)-degree zero cover the general fibre, and therefore pass through very general points of \(X'\).

It follows that \(n(D')\leq2\). A covering family of null curves transports through the \(D\)-trivial flops, so \(n(D)\leq2\). Since \(\nu(D)=2\leq n(D)\), equality follows.

[Chaudhuri, *An inductive approach to generalized abundance using nef reduction*, Corollary 3(1), printed p. 418](https://www.numdam.org/item/10.5802/crmath.420.pdf#page=3), applied to \(K_X=0\), zero boundary and a Cartier multiple of \(D\), gives numerical equivalence to a semiample rational divisor. If \(H^1(X,\mathcal O_X)=0\), numerically trivial line bundles are torsion. Taking a further multiple converts numerical equivalence to linear equivalence and proves semiampleness of \(D\).

## Canonical target and remaining scope

For the asserted extension, put \(\widetilde D=g^*D_Y\) and let \(\widetilde B\) be the strict transform of \(B_Y\). Projection formula gives

\[
\widetilde D^{\,2}\widetilde B=D_Y^2B_Y=0.
\]

The normalizations of \(\widetilde B\) and \(B_Y\) are birational, so the former is not uniruled. Apply the smooth theorem to \(X,\widetilde D,\widetilde B\). Semiampleness descends to \(D_Y\): for a Cartier multiple, \(g_*\mathcal O_X=\mathcal O_Y\) identifies section spaces, and generation of the pullback at a point above \(y\) supplies a section nonzero at \(y\).

Thus a nonsemiample residual divisor of numerical dimension two can have a prime with \(D_Y^2B_Y=0\) only if its normalization is uniruled. This assertion concerns square-zero restriction, which is weaker than \(D_Y|_{B_Y}\equiv0\). Removing all primes with numerically trivial restriction does not remove the remaining uniruled primes with nonzero square-zero restriction. The theorem neither contracts those remaining surfaces nor bounds the span of the active small rays.
