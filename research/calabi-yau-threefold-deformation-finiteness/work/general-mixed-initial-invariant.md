# Actual negative weights and a mixed initial invariant

Date: 2026-10-27. Status: positive-semidefiniteness and strict positive cube for the actual negative part, a global bundle realizing different initial coefficients on disjoint support sectors, and a relative toric obstruction to the current subboundary certificate family. The mixed construction gives positivity on the full closed constrained movable cone; the companion plane-rigidity theorem closes its rational effective equality case. These deductions await independent mathematical review. The general initial sign and real boundary equality with surviving plane weights remain open; the relative obstruction is not asserted to occur on a compact strict Calabi–Yau threefold.

## Result

Use the rational exact shared setup on a smooth projective Calabi–Yau threefold:

\[
L=P_0+N,\qquad N=N_\sigma(L)\ge0,\qquad
E=\operatorname{Supp}N=\bigcup_i E_i,\qquad L|_E\equiv0.
\tag{MI1}
\]

The finite directed smooth-flop history and common endpoint are the established inputs from [canonical compensation](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class) and [shared exceptional contraction](general-shared-exceptional-selection.md). They are available for rational \(\mathbb Q\)-effective initial \(L\). All intermediate support is treated by its reduced strict transform.

The actual weights obey

\[
\boxed{
M_N:=(NE_iE_j)_{i,j}\succeq0,
\qquad N\ne0\Longrightarrow N^3>0.
}
\tag{MI2}
\]

Thus arbitrary positive weights on a crepant exceptional configuration are not interchangeable with the actual \(\sigma\)-negative coefficients.

There is also a globally defined reflexive-sheaf substitute for a fractional component-dependent determinant twist. For any reduced subboundary \(A\subseteq E\), put \(B=E-A\), and define

\[
\boxed{
J_{E,A}=\Theta_E-\frac1{15}B^2,
\qquad
\Theta_E=c_2(X)+\frac23E^2-[Z_E].
}
\tag{MI3}
\]

It is a positive multiple of a normalized discriminant of one globally defined reflexive sheaf. Every directed smooth-flop cost of \(J_{E,A}\) is nonnegative, and so is its common-endpoint pairing. Consequently

\[
\boxed{c_2(X)L\ge N J_{E,A}.}
\tag{MI4}
\]

Suppose initially \(A\) and \(B\) are disjoint. The construction preserves the original rank-three pairing on \(A\), while using coefficient \(3/5\) on \(B\). In particular, if \(A\) consists of pairwise disjoint exceptional planes and \(B\) is any selected collection of rational conic components in an \(A_1/V_4\) Hilbert resolution, including self-incidences, then

\[
\boxed{
N J_{E,A}\ge\frac45\sum_{E_i\subset B} n_i\ge0,
\qquad N=\sum_i n_iE_i.
}
\tag{MI5}
\]

More generally, the plane sector may be replaced by any disjoint sector for which the actual pairing \(N_A\Theta_A\ge0\) is already known: its contribution is retained unchanged. This is a way to combine initial-sign results, not a classification of the possible exceptional support.

For the stated plane and rational-conic sectors, the [complete plane-history rigidity theorem](general-scalar-cotangent-rigidity.md) additionally proves that rational effective Chern-zero equality makes the original total class nef. Its application is given below. The general protected-sector variant alone has no such equality conclusion.

The quadratic correction does not establish a general initial sign by itself. In fact (MI2) gives

\[
N J_{E,A}\le N\Theta_E.
\tag{MI6}
\]

Its value is a fixed, globally realizable certificate with a simple componentwise lower bound. The relative example below has positive-definite \(M_N\) and negative pairing for every logarithmic subboundary, so the remaining general implication cannot be inferred merely from these local and numerical conditions.

## What exactness adds to the weights

For an integral divisor \(D\) supported on \(E\), the rank-two bundle \(\mathcal O_X\oplus\mathcal O_X(D)\) has normalized discriminant \(-D^2/4\). Its [general smooth-flop transport](general-reflexive-flop-compensation.md) is nonnegative. At the common endpoint, \(D\) is supported on the full exceptional divisor and its square pairs nonpositively with the nef pullback \(P_r\), by negative definiteness of every generic transverse exceptional lattice. Hence

\[
-P_0D^2\ge-P_rD_r^2\ge0.
\]

Since \(LD^2=0\), this is \(ND^2\ge0\). Continuity gives all real supported \(D\), proving the matrix statement in (MI2).

If \(N^3=0\), apply the same argument to a multiple of \(N\). Its initial pairing is zero, so every local cost vanishes. Rank-two equality makes \(N_jC=0\) on every contracted curve. A first center contained in the support would instead have \(N_jC=-P_jC>0\), since the total class is null there. Every center must therefore lie outside the support; effectivity and \(N_jC=0\) make it disjoint from the support. This persists along the history. At the nef endpoint the total class is still null on the support and nonnegative on every other curve, so it is nef. Its exact negative part must vanish, a contradiction. This proves the strict cube assertion.

The full proofs and their equality hypotheses are recorded in [the actual-weight intersection theorem](general-partitioned-log-bundle.md#the-intersection-form-of-the-actual-negative-part). No cubic-zero assumption on \(L\) is used.

## The globally realized mixed coefficient

Let

\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\,df/f\right)^{**},
\qquad
\mathcal W=\operatorname{Sym}^{[3]}\mathcal F_E\otimes\mathcal O_X(-A),
\]

\[
\mathcal H=\mathcal W^{\oplus2}\oplus\mathcal O_X^{\oplus5}.
\tag{MI7}
\]

These are genuine reflexive sheaves on the smooth threefold; no cube root of \(\mathcal O_X(A)\) is required. The [Schur construction](general-subboundary-schur-invariant.md#the-rank-twenty-five-certificate) computes

\[
\operatorname{rk}\mathcal W=10,\quad
c_1(\mathcal W)=10B,\quad
\mathfrak d_{10}(\mathcal W)=15\Theta_E,\quad
\operatorname{rk}\mathcal H=25,
\]

\[
\boxed{\frac1{30}\mathfrak d_{25}(\mathcal H)
=\Theta_E-\frac1{15}B^2=J_{E,A}.}
\tag{MI8}
\]

The general reflexive theorem supplies the local sign for this sheaf. At the common endpoint \(B\) is an exceptional subcycle, so \(B^2P_r\le0\); the existing \(\Theta_E\) endpoint is nonnegative. This proves the endpoint sign and (MI4).

On every model the exact functional is

\[
J_{E,A}
=c_2(X)+\frac23A^2+\frac43AB+\frac35B^2-[Z_E].
\tag{MI9}
\]

The cross term is retained after the sectors meet under flops. Only on the initial model do we use \(A\cap B=\varnothing\). There \(Z_E=Z_A+Z_B\), so the restriction to \(A\) is \(\Theta_A\) and the restriction to \(B\) is \(\Psi_{3/5,B}\).

For a plane \(S\subset A\), adjunction gives \(c_2(X)S=-6\) and \(S^3=9\), hence \(J_{E,A}S=0\). For a rational conic prime in \(B\), the [normalization and selected-boundary formula](general-conic-resolution-boundary.md#an-arbitrary-selected-exceptional-support) gives \(\Psi_{3/5,B}E_i\ge4/5\). Summing with the actual coefficients proves (MI5).

This also explains the determinant twist: on a plane, \(\mathcal F_E|_S\simeq\mathcal O_S(-1)^{\oplus3}\), so the cubic symmetric power followed by \(\mathcal O_X(-A)\) makes \(\mathcal W|_S\) trivial. Adding trivial summands then preserves the zero discriminant on that plane.

## Rational equality on the original target

Let \(f:X\to Y\) be the initial mixed resolution. Take a rational effective movable class \(D\) on \(Y\) which annihilates all conic image curves, and put \(L=f^*D\). Then \(L\) is null on every initial exceptional prime. If \(c_Y(D)=c_2(X)L=0\), inequality (MI5) forces every conic coefficient of the actual negative part to vanish. Thus \(N\) is supported only on some of the disjoint planes.

There is a projective contraction of precisely those planes. Choose an ample divisor \(H\) on \(X\), and write \(H|_{Q_i}=d_i h_i\) on each selected plane. The rational divisor

\[
R=H+\sum_{Q_i\subset\operatorname{Supp}N}\frac{d_i}{3}Q_i
\tag{MI9a}
\]

is nef and big. Its restriction to each selected plane is zero, while every curve outside them has positive degree: the ample term is positive and the plane divisors have nonnegative intersection with such a curve. The basepoint-free theorem, or its relative version over \(Y\), gives a projective crepant contraction \(g:X\to Y_A\) of exactly those planes. The original \(f\) factors as \(f=h\circ g\), and \(L=g^*(h^*D)\).

If \(N\ne0\), the [plane-history theorem, equation (SC3)](general-scalar-cotangent-rigidity.md#result) now applies to this partial target and the same exact negative part. It proves that \(L\) is nef, contradicting \(N\ne0\). If \(N=0\), the empty-boundary case of the general strictness theorem and the finite movable-part history already give nefness under zero Chern degree. Consequently

\[
\boxed{
D\text{ rational effective movable},\quad
DC_i=0\ \forall i,\quad c_Y(D)=0
\ \Longrightarrow\
N_\sigma(f^*D)=0,\quad f^*D\text{ nef},\quad D\text{ nef}.
}
\tag{MI9b}
\]

Every retained annihilator equation stays on the original \(D\). The finite-history input is available because \(L\) is rational and effective.

This is a global equality argument. The [scalar-weight obstruction](general-canonical-reflexive-selector.md#the-scalar-weight-obstruction) still permits a local zero-cost step meeting the plane sector; the normalized rank-twenty-five sheaf is not being declared strictly positive at every such step. The companion rigidity theorem instead identifies the original partial canonical target with its common nef endpoint.

## Subboundary selection is the present general criterion

The [partitioned-bundle theorem](general-partitioned-log-bundle.md) allows arbitrary direct sums of the logarithmic sheaves \(\mathcal F_C\) for reduced subcollections \(C\subseteq E\). Every such bundle has nonnegative local costs and common-endpoint pairing.

For SNC initial support, these constructions reduce to

\[
J_p=c_2(X)+\frac12\sum_i p_iE_i^2
+\frac16\left(\sum_i p_iE_i\right)^2,
\qquad 0\le p_i\le1.
\tag{MI10}
\]

The inclusion probabilities \(p_i\) are realized by finite sums of actual logarithmic sheaves. The Hessian of \(N J_p\) is \(M_N/3\), so (MI2) makes this optimization convex. Its maximum is attained at a subset vertex:

\[
\boxed{\max_{p\in[0,1]^s}NJ_p
=\max_{C\subseteq E}N\Theta_C.}
\tag{MI11}
\]

The corresponding domination by one subboundary remains valid for arbitrary reduced support, using the full subset-variance formula in that note. Subtracting any nonnegative combination of supported divisor squares also cannot increase the initial pairing, by (MI2).

Thus the current family reduces the general initial problem to a geometric question about the actual weights: must some reduced subboundary have nonnegative \(N\Theta_C\)? Neither taking more logarithmic blocks nor making the quadratic correction arbitrarily large proves this.

## The mixed ambient error

Let \(f:X\to Y\) have the disjoint initial plane and rational-conic sectors above. For a rational effective movable class \(D\) on \(Y\), let \(L=f^*D\) and let \(E=\operatorname{Supp}N_\sigma(L)\); choose \(A\) to be its plane subcollection and \(B\) its conic subcollection. The total class need not be null on the exceptional support.

Write \(J_{E,A}=c_2(X)+Q_{E,A}\). The same telescoping identity, retaining the initial correction, is

\[
c_Y(D)
=N J_{E,A}
+J_{\mathrm{end}}P_{\mathrm{end}}
+\sum_j K_j
-LQ_{E,A}.
\tag{MI12}
\]

All terms before the last are nonnegative. Plane squares push to points, and the initial cross term vanishes. At a selected generic \(A_1\) curve \(C_i\), the exceptional square pushes to \(-2C_i\), while the residue is supported over enhancement points. Therefore

\[
f_*Q_{E,A}=-\frac65\sum_{E_i\subset B}[C_i],
\]

\[
\boxed{
c_Y(D)\ge
\frac45\sum_{E_i\subset B}n_i
+\frac65\sum_{E_i\subset B}DC_i
\ge-\frac65\sum_i(-DC_i)_+.
}
\tag{MI13}
\]

The last sum is over the fixed finite list of all initial conic image curves. Its bound is independent of which subcollection occurs in the actual negative part.

Rational effective movable classes are dense in the closed movable cone. Passing to the limit gives the last inequality in (MI13) on that entire cone. In particular,

\[
\boxed{
c_Y(D)\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y)
\text{ with }DC_i=0\text{ for every conic image curve}.
}
\tag{MI14}
\]

This uses ambient approximation and a uniform error; it does not assume rational approximation within the constrained face. The [conic boundary-selection note](general-conic-null-rational-selection.md) gives the corresponding full equality argument when no plane sector remains.

In a zero-Chern constrained limit, (MI13) makes every conic negative-part coefficient tend to zero. It does not eliminate the plane coefficients: their \(J\)-pairings are zero and their ordinary \(c_2\)-pairings are negative. The rational finite-history argument proving (MI9b) is not asserted to persist at this real boundary. Thus real mixed-sector equality-to-nef remains separate from (MI14).

## A realized relative obstruction to the current certificate family

The [relative toric obstruction](general-relative-initial-defect-obstruction.md) constructs an actual relative divisorial asymptotic fixed part in the canonical four-weight flop with weights \((1,5;-2,-4)\). On a crepant resolution of its old isolated quotient point \(\frac15(1,1,3)\), the two compact exceptional surfaces are

\[
S\simeq\mathbb F_3,\qquad T\simeq\mathbb P^2,
\qquad N=S+2T.
\]

The intersection and Chern data are

\[
S^3=8,\quad T^3=9,\quad S^2T=1,\quad ST^2=-3,
\qquad c_2S=-4,\quad c_2T=-6,
\]

\[
\boxed{
M_N=
\begin{pmatrix}10&-5\\-5&15\end{pmatrix}\succ0,
\qquad N^3=50,\qquad c_2N=-16.
}
\tag{MI15}
\]

The complete section module of the Cartier class of weight \(-20m\) has exact divisorial fixed part \(mS+2mT\), so these are realized relative coefficients, rather than assigned positive numbers. The total pullback is null on both compact surfaces.

The movable part is already nef on the entire fixed support: \(P|_S=5f\) and \(P|_T=5H\), for the ruling fiber and line classes respectively. Two explicit ordinary flops, each with \(P\)-degree \(-5\), reach the simultaneous crepant endpoint on the opposite GIT chamber. Thus neither a missing relative endpoint nor a preliminary negative curve inside the support accounts for the initial sign failure.

Nevertheless all four subboundary values are negative:

\[
\boxed{
N\Theta_\varnothing=-16,\qquad
N\Theta_S=-\frac{28}{3},\qquad
N\Theta_T=-6,\qquad
N\Theta_{S+T}=-1.
}
\tag{MI16}
\]

By the positive-definite matrix and (MI11), every logarithmic-subset mixture is negative there. Every further subtraction of a nonnegative supported square also fails. The example therefore rules out deriving the desired initial sign from local quotient geometry, relative actual fixed weights, and the known quadratic constraints alone.

The combined compensation remains favorable in this example: the two ordinary steps have total half-Chern cost \(10\), so their full Chern cost plus the initial compact contribution is \(20-16=4>0\). The full-boundary logarithmic costs total \(35/3\), which also pays the initial value \(-1\). These are compactly supported differences, not assigned global Chern degrees on the nonproper threefold.

This is a noncompact relative Calabi–Yau wall model. No compact strict Calabi–Yau realization with the same absolute \(\sigma\)-negative part is claimed. It is not a counterexample to the research proposition or to a possible global initial-sign theorem. The precise remaining alternatives are an additional global restriction excluding such actual absolute data, or a reflexive invariant outside the present logarithmic-subboundary and negative-square family.

Continuation on 2026-10-27: [the asymptotic shared-compensation theorem](general-canonical-escape-cost.md) handles every quotient starting target by a different invariant tower, rather than requiring a favorable fixed-rank initial logarithmic sign. Its quartic bulk coefficient dominates the cubic exceptional error. The [exact escape ledger](general-escape-moment-budget.md) retains ordered curve debts, and [a complete one-flop relative example](general-forced-escape-compensation.md#an-actual-relative-negative-raw-ledger) shows that even initial Chern plus raw smooth-flop cost can be negative until the endpoint ADE correction is included. Equality-to-nef for arbitrary support is still not supplied by the asymptotic theorem.
