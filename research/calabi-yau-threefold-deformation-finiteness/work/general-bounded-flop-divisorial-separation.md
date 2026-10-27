# Divisorial separation at bounded flop depth

Date: 2026-10-27. Status: a continuation of the attained smooth prime-free Hessian-gap theorem. The argument separates primitive divisorial walls on every one-flop neighbor with a single seed-dependent neighborhood. It does not prove local finiteness of small walls or unrestricted deformation finiteness. Independent mathematical review remains pending.

## Result

Retain the hypotheses and notation of [divisorial-wall separation](general-divisorial-wall-separation.md): the smooth strict projective Calabi–Yau threefold \(X\) has a nef class \(\alpha\) of numerical dimension two with \(\alpha^2=\kappa c_2(X)\), every prime has positive Chern degree, and its Chern-zero nef face has no nonzero rational point. Fix an integral ample seed class \(H\). Put

\[
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad
R_F=\min_{0\ne v\in F}\operatorname{rank}q_v,
\qquad q_v(A,B)=vAB.
\tag{BD1}
\]

The preceding theorem gives \(R_F\ge4\). For each integer \(k\ge0\) with \(k+2<R_F\), there is one neighborhood of \(\alpha\) in the seed divisor space which meets no supporting hyperplane of a primitive divisorial contraction on any smooth marked model reachable from \(X\) by at most \(k\) projective relative-Picard-number-one flops. In particular, one neighborhood works for the seed and **all one-flop neighbors**.

The paths need not be directed by \(\alpha\), and the neighboring models need not themselves satisfy the seed prime-positivity hypothesis. The assertion uses the seed marking of every wall functional.

## Rank change along a path

For a smooth rank-one flop with primitive curve functional \(\gamma\), the full cubic transformation is

\[
Q_{j+1}(D)=Q_j(D)-T_j(D\gamma_j)^3,
\qquad T_j=\sum_{d>0}d^3n_{j,d}>0.
\tag{BD2}
\]

This is [Wilson, Proposition 2.1 and equation (2.1.1)](https://arxiv.org/pdf/alg-geom/9707008#page=3), using the full multiplicity sum, including a reducible rank-one locus. Polarizing gives, for a fixed marked divisor \(E\),

\[
q_E^{j+1}(A,B)-q_E^j(A,B)
=-T_j(E\gamma_j)(A\gamma_j)(B\gamma_j).
\tag{BD3}
\]

Each update has rank at most one. If the strict transform \(E_k\) is the exceptional prime of a primitive divisorial contraction on the last model, relative Picard number alone gives \(\operatorname{rank}q_{E_k}^k\le2\). Therefore its prime strict transform on the seed satisfies

\[
\operatorname{rank}q_E^0\le k+2.
\tag{BD4}
\]

This uses no normality of the exceptional divisor, smoothness of its image curve, or lower Chern bound for arbitrary primes.

## Transport of the covering curve functional

Choose general contracted curves covering \(E_k\), and let \(\gamma\) denote their functional on the common marked divisor space. Then \(E\gamma<0\). Also

\[
\gamma\in\overline{\operatorname{Mov}}(X)^\vee
\subseteq\operatorname{Nef}(X)^\vee
=\overline{\operatorname{NE}}(X).
\tag{BD5}
\]

Indeed, the strict transform of a movable linear system has no fixed prime on any small model. A general member avoids \(E_k\), and hence does not contain a general covering curve. Its degree on that curve is nonnegative. Approximation gives the inequality for the closed movable cone. The same reasoning works for type II, by choosing covering curves inside its exceptional surface. This is a numerical transport statement; a curve need not have a proper strict transform through every intermediate flop.

## One compact separation constant

The previous theorem proves

\[
\overline{\operatorname{Eff}}(X)\cap c_2(X)^\perp=F.
\tag{BD6}
\]

For \(s<R_F\), the compact slice

\[
\mathcal R_s=
\{E\in\overline{\operatorname{Eff}}(X):H^2E=1,
\ \operatorname{rank}q_E\le s\}
\tag{BD7}
\]

is disjoint from that zero face. Thus \(c_2(X)E\) has a positive uniform minimum on \(\mathcal R_s\), unless the slice is empty. The seed has the unique normalized null Mori class \(\gamma_0=c_2(X)/(Hc_2(X))\). Compactness of \(\mathcal R_s\) and of the curve slice \(H\gamma=1\), exactly as in (DS16)–(DS19), gives \(\eta_s>0\) with

\[
E\gamma\le0,quad E\in\mathcal R_s,quad
0\ne\gamma\in\overline{\operatorname{NE}}(X)
\quad\Longrightarrow\quad
\alpha\gamma\ge\eta_s H\gamma.
\tag{BD8}
\]

Apply this with \(s=k+2\), (BD4), and (BD5). Every transported divisorial wall has a supporting functional satisfying the same lower bound. Since the normalized curve slice is compact, a sufficiently small fixed neighborhood of \(\alpha\) pairs positively with all these functionals. It misses all their supporting hyperplanes, proving the result.

## Scope

The additional depth is obtained from cubic rank change and actual covering curves. It is independent of the [type-III Euler correction](general-type-iii-euler-correction.md) and does not import the earlier unrestricted two-flop shortcut for negative-Chern primes. No bound on arbitrary flop depth or on the number or degree of small walls is proved.
