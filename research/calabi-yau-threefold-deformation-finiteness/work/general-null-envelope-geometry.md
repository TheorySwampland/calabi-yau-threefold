# Positive Chern degree forces a rational square-zero ray

Date: 2026-10-22. Status: new derived general theorem with a complete argument; independent review remains pending. The original deformation-finiteness problem remains unresolved.

## Result

**Theorem.** Let \(X\in\mathcal C\), and let \(0\ne\alpha\in N^1(X)_{\mathbb R}\) be nef. If

\[
\alpha^2=0,\qquad c_2(X)\alpha>0,
\tag{1}
\]

then \(\mathbb R\alpha\) is a rational line. On using the accepted semiampleness input, \(\alpha\) is a positive real multiple of a semiample rational class defining a K3 fibration

\[
f:X\longrightarrow\mathbb P^1.
\tag{2}
\]

Consequently every irrational real nef square-zero ray has \(c_2(X)\alpha=0\), using nonnegativity of \(c_2(X)\) on the nef cone. In particular, a nonfibered member has no square-zero nef class of positive Chern degree.

The new step supplies vanishing for suitable integral approximants by restricting them to one fixed ample surface. It does not require the approximants themselves to be nef or movable on \(X\). This removes the thin relative-nef intersection left unresolved in [the rational-envelope note](general-rational-envelope.md).

## The section-growth input

We use the already established [linear section-growth theorem](general-rational-envelope.md#linear-section-growth-gives-a-rational-ray): if \(X\) is a smooth projective threefold with \(H^1(X,\mathcal O_X)=0\), \(\alpha\ne0\) is real nef with \(\alpha^2=0\), and integral Cartier divisors satisfy

\[
[D_j]=t_j\alpha+\delta_j,
\qquad t_j\longrightarrow\infty,
\qquad\delta_j\longrightarrow0
\quad\text{in }N^1(X)_{\mathbb R},
\tag{3}
\]

then a positive value of \(\limsup h^0(X,D_j)/t_j\) forces the ray of \(\alpha\) to be rational. The error in (3) is absolute numerical error.

For an irrational ray, that theorem gives \(h^0(X,D_j)=o(t_j)\) for every sequence (3). Riemann–Roch under (1) instead gives

\[
\chi(X,D_j)
=\frac{c_2(X)\alpha}{12}t_j+o(t_j),
\tag{4}
\]

because

\[
D_j^3=3t_j\alpha\delta_j^2+\delta_j^3=o(t_j).
\]

Thus a sequence (3) with \(H^2(X,D_j)=0\) would force a contradiction. The following construction produces exactly such a sequence whenever the ray is irrational.

## A big surface restriction in the rational envelope

Fix a smooth ample integral divisor \(H\subset X\), and write \(S=H\). Let \(W\subset N^1(X)_{\mathbb R}\) be the smallest rational vector subspace containing \(\alpha\). Assume for contradiction that \(\mathbb R\alpha\) is irrational.

Consider the rational intersection form

\[
q_H(u,v)=Huv.
\tag{5}
\]

It has signature \((1,\rho(X)-1)\), while \(q_H(\alpha,\alpha)=0\) and \(\alpha H^2>0\). If \(W\subset\alpha^{\perp_{q_H}}\), the restriction \(q_H|_W\) would be negative semidefinite with radical exactly \(\mathbb R\alpha\). Since both the form and \(W\) are rational, its one-dimensional radical would be rational, a contradiction.

There is therefore \(b\in W\) with \(q_H(\alpha,b)>0\), after changing its sign if necessary. For small \(u>0\), the class \(\alpha+ub\) has positive \(q_H\)-square and positive \(H^2\)-degree. Rational classes are dense in \(W\), so choose \(w\in W_{\mathbb Q}\) with

\[
w^2H>0,\qquad wH^2>0.
\tag{6}
\]

The rational class \(w_S=w|_S\) is big on the surface. This follows directly from surface Riemann–Roch: after clearing denominators, its positive square gives quadratic Euler-characteristic growth, while \(h^2(S,mw_S)=0\) for large \(m\), since \((K_S-mw_S)\cdot H|_S<0\). Thus \(h^0(S,mw_S)\) has positive quadratic growth.

Choose a Kodaira decomposition

\[
w_S\equiv A+E,
\qquad A\text{ ample rational},
\qquad E=\sum_{i=1}^r e_iC_i\ge0.
\tag{7}
\]

Only finitely many integral curves \(C_i\) occur. This is ordinary surface effectivity; no representative of \(w\) on \(X\) is claimed effective.

The rational envelope controls precisely the possible zero intersections. For any integral curve \(C\subset S\subset X\), the functional \(x\mapsto xC\) is rational on \(N^1(X)_{\mathbb R}\). Hence

\[
\alpha C=0\quad\Longrightarrow\quad xC=0
\text{ for every }x\in W.
\tag{8}
\]

Otherwise its rational kernel inside \(W\) would be a proper rational subspace containing \(\alpha\).

## An open set of nef and big surface restrictions

If \(wC_i<0\), then \(\alpha C_i>0\) by (8). Choose \(s>0\) strictly below all the finitely many positive thresholds

\[
\frac{\alpha C_i}{-wC_i}
\qquad\text{for indices with }wC_i<0,
\tag{9}
\]

and put \(L=\alpha+sw\in W\).

For a curve \(C\) not contained in \(\operatorname{Supp}E\),

\[
L_SC=\alpha_SC+sAC+sEC>0,
\tag{10}
\]

because \(\alpha_S\) is nef, \(A\) is ample, and \(EC\ge0\). On a component \(C_i\), condition (9) handles negative \(wC_i\). If \(wC_i\ge0\), both terms in \(LC_i=\alpha C_i+swC_i\) are nonnegative. Thus \(L_S\) is nef.

Also \(\alpha_Sw_S>0\): the nef nonzero isotropic class \(\alpha_S\) and the positive-square class \(w_S\) in the same positive component have positive intersection by surface Hodge index. Consequently

\[
L_S^2=2s\alpha_Sw_S+s^2w_S^2>0,
\tag{11}
\]

so \(L_S\) is big.

More is true: \(L\) has a neighborhood relative to \(W\) all of whose restrictions are nef and big. This can be checked without any local cone theorem. For \(\eta\in W\) sufficiently small, \(sA+\eta|_S\) is ample. For curves outside \(\operatorname{Supp}E\), write

\[
(L+\eta)|_S
=(sA+\eta|_S)+(\alpha_S+sE).
\tag{12}
\]

The first term has positive curve degree; the second has nonnegative degree on those curves. On the finitely many \(C_i\) with \(LC_i>0\), positivity persists after shrinking the neighborhood. If \(LC_i=0\), the strict choice in (9) implies

\[
\alpha C_i=wC_i=0.
\]

Equation (8) then gives \(\eta C_i=0\) for every \(\eta\in W\). Thus these remaining inequalities hold identically on \(W\). Positive square is an open condition, so all restrictions remain big as well.

We have proved the following geometric fact:

**Surface-restriction lemma.** If \(\alpha\) is an irrational real nef square-zero ray on a smooth projective threefold, its rational envelope contains a nonempty bounded relatively open set \(U\subset W\) such that

\[
u|_S\text{ is nef and big for every }u\in U.
\tag{13}
\]

The lemma does not assert that \(U\) meets the nef cone of the threefold. Its proof uses the finite effective support in the surface decomposition (7), which is the new geometric input.

## Integral approximation with the correct sign

Let \(\Lambda=W\cap N^1(X)_{\mathbb Z}\), using the free numerical divisor lattice. Since \(W\) is rational, \(\Lambda\) is a full lattice in \(W\).

The continuous flow \(t\mapsto t\alpha\bmod\Lambda\) is dense in \(W/\Lambda\). Indeed, an integral character vanishing on the flow is a rational linear form on \(W\) annihilating \(\alpha\); minimality of \(W\) makes that character zero. The positive half-flow, and each of its tails, are dense as well: recurrence in a compact torus approximates any negative-time point by positive times.

Choose positive \(\epsilon_j\to0\). The image of \(-\epsilon_jU\) is a nonempty open subset of the torus. Choose a time \(t_j>j\) in its inverse image. There is then \(\delta_j\in\epsilon_jU\) such that

\[
t_j\alpha+\delta_j\in\Lambda.
\tag{14}
\]

This sign is essential: the torus target is \(-\epsilon_jU\), whereas the approximation error lies in \(+\epsilon_jU\). Take an integral Cartier divisor \(D_j\) representing the class in (14). Boundedness of \(U\) gives \(\delta_j\to0\), so (3) holds.

By (13), \(\delta_j|_S\) is nef and big. Therefore

\[
D_j|_S=t_j\alpha_S+\delta_j|_S
\quad\text{is nef and big.}
\tag{15}
\]

On the threefold, \(H+\delta_j\) is ample for large \(j\), because \(\delta_j\to0\). Adding the nef class \(t_j\alpha\) preserves ampleness, so

\[
D_j+H\quad\text{is ample on }X.
\tag{16}
\]

Equations (15)–(16), rather than nefness of \(D_j\) on \(X\), are the properties needed for vanishing.

## Vanishing and the contradiction

Adjunction gives \(K_S=H|_S\), since \(K_X\simeq\mathcal O_X\). Use

\[
0\longrightarrow\mathcal O_X(D_j)
\longrightarrow\mathcal O_X(D_j+H)
\longrightarrow\mathcal O_S(K_S+D_j|_S)
\longrightarrow0.
\tag{17}
\]

The last term has vanishing first cohomology by Kawamata–Viehweg vanishing and (15). The middle term has vanishing second cohomology by (16) and \(K_X\simeq\mathcal O_X\). The required standard vanishing statement is recorded in [Fujino, Fundamental theorems for the log minimal model program, §3.1](https://arxiv.org/pdf/0909.4445). The cohomology sequence of (17) gives

\[
H^2(X,D_j)=0.
\tag{18}
\]

For large \(j\), \(h^3(X,D_j)=h^0(X,-D_j)=0\), since \(H^2D_j=t_jH^2\alpha+o(1)>0\). Riemann–Roch (4) and (18) now yield

\[
h^0(X,D_j)=\chi(X,D_j)+h^1(X,D_j)
\ge\frac{c_2(X)\alpha}{12}t_j+o(t_j).
\tag{19}
\]

The coefficient is positive. The section-growth theorem therefore makes the ray of \(\alpha\) rational, contradicting the standing irrationality assumption. This proves the rationality assertion in the theorem.

There is no requirement that the surface \(S\) used here also be the very general surface used in the proof of the section-growth theorem. Construct the sequence using the fixed \(S\), then apply that theorem with its independently chosen ample surface. The numerical hypothesis \(\alpha^2=0\) and the convergence in (3) are independent of either choice.

## Fibration

Choose a nonzero rational nef class on the now rational ray. The accepted numerical-semiampleness input, with the torsion argument from [the semiampleness reduction](general-semiample-reduction.md), makes it semiample. Its numerical dimension is one, so its Stein-factorized morphism has a curve as base. The base is \(\mathbb P^1\), because \(H^1(X,\mathcal O_X)=0\).

A general smooth connected fiber has trivial canonical bundle and is a K3 or an abelian surface. The fiber class is a positive rational multiple of \(\alpha\), so its Chern degree is positive. Its Chern degree equals its topological Euler characteristic, which is \(24\) for a K3 surface and zero for an abelian surface. Therefore the general fiber is K3, proving (2).

This also supplies the positive mass sought in the earlier notes: the current of integration over a fiber, rescaled to the class \(\alpha\), has positive divisorial Lelong number. Positive mass is obtained after proving rationality; it is not an extra hypothesis of the argument.

## Local finiteness away from zero Chern degree

**Corollary.** Fix \(X\in\mathcal C\), an ample integral divisor \(H\), and \(\epsilon>0\). There are only finitely many real nef square-zero rays whose normalized representative \(\alpha\), with \(H^2\alpha=1\), satisfies \(c_2(X)\alpha\ge\epsilon\).

By the theorem, each such ray has a primitive integral nef generator \(P\) and defines a K3 fibration. A general connected fiber has numerical class \(F=mP\) for an integer \(m>0\). Since \(c_2(X)F=24\),

\[
0<c_2(X)P=\frac{24}{m}\le24,
\qquad
H^2P
=\frac{c_2(X)P}{c_2(X)\alpha}
\le\frac{24}{\epsilon}.
\tag{20}
\]

The Chern pairing with \(P\) is integral, so \(m\) in fact divides \(24\). More directly, the last bound places all \(P\) in a compact nef slice containing only finitely many integral numerical classes. This proves the corollary.

It follows that any infinite sequence of distinct K3-fibration rays on a fixed \(X\), normalized by \(H^2\alpha=1\), can accumulate only where

\[
\alpha^2=0,\qquad c_2(X)\alpha=0.
\tag{21}
\]

If \(c_2(X)\) is strictly positive on the nonzero nef cone, its minimum on the compact normalized nef slice is positive. In that case the number of numerical K3-fibration rays on \(X\) is finite. No bound for their number uniform over varying threefolds is asserted.

## Remaining scope

The positive-Chern, numerical-dimension-one branch is therefore resolved by this derived theorem, subject to independent review. It enters the already accepted fibered collection. The Chern-zero branch remains: the actual irrational nef square-zero class in [the quotient construction](general-null-effectivity.md#an-actual-bounded-sequence-with-a-noneffective-limit) has \(c_2(X)\alpha=0\) and is consistent with the theorem. Numerical dimension two, and the general deformation-finiteness question, remain outside the conclusion.
