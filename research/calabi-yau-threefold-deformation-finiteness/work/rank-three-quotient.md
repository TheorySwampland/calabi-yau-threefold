# A rank-three quotient criterion

Date: 2026-10-12. Status: a derived sufficient condition for deformation finiteness with bounded finite fundamental group. This is a restricted extension of Wilson's rank-three argument, not a general rank-three theorem.

## Statement

Fix a rank-three lattice \(\Lambda\), an integral cubic form \(\mu\), an integral linear form \(c\), and a positive integer \(B\). Assume that:

* The plane cubic \(F=\{\mu=0\}\subset\mathbb P(\Lambda_{\mathbb R})\) is smooth, with irreducible Hessian.
* The linear form \(c\) is nonzero at each of the three real inflexion points of \(F\).

Consider smooth strict Calabi–Yau threefolds \(X\) with
\[
|\pi_1(X)|\le B,\qquad
(\operatorname{Pic}(X)/\operatorname{tors},\mu_X,c_X)
\simeq(\Lambda,\mu,c).
\tag{1}
\]
Require that a general representative of the local deformation class satisfies both geometric conditions:

* Every rigid non-movable prime divisor \(E\) has \(E^3\le0\).
* Every nonbig effective mobile integral divisor \(\Delta\) has \(\Delta^3\ge0\).

**Proposition.** These threefolds occupy finitely many smooth deformation classes.

A convenient stronger version of the second geometric condition is
\[
\mu\ge0\quad\text{on }\overline{\operatorname{Mov}}(X).
\tag{2}
\]
In particular, (2) holds if \(\overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X)\). The condition is imposed at a general representative; this note does not assert that it is invariant under arbitrary deformation.

Combined with [the finite quotient numerical reduction](finite-quotient.md), this proposition controls all quotient-rank-three members satisfying these conditions, whenever their simply connected covers occupy finitely many deformation classes. The covers themselves may have higher Picard rank.

## The finite-class construction

The primary input is [Wilson, *The topology of Calabi–Yau threefolds with Picard number three*, Theorem 0.2 and the beginning of §5](https://arxiv.org/html/2202.05202v6#S5). The paper's stated theorem uses a simply connected convention. The part needed here is its numerical construction before the big/nonbig case division.

Under the cubic and rigid-divisor hypotheses, that construction chooses an integral class \(D\) and an integer \(m>0\), from the fixed forms, for which
\[
|mD|=|\Delta|+\sum_i r_iE_i,\qquad h^0(X,\Delta)>1,
\tag{3}
\]
and gives finitely many possible free classes \([\Delta]\). The \(E_i\) are the rigid primes occurring in this one fixed part; no global bound on the total number of rigid primes is assumed.

The boundedness mechanism within the construction is concrete. One has
\[
c(\Delta)\ge0,\quad D^2\Delta\ge0,\qquad
c(E_i)\ge0,\quad D^2E_i>0.
\tag{4}
\]
The fixed totals \(mc(D)\) and \(mD^3\) bound \(c(E_i)\), \(D^2E_i\), and the positive multiplicities \(r_i\). If the supporting classes \(E_i\) nevertheless had unbounded norm, normalization would produce a limiting direction annihilated by both \(c\) and \(D^2\). The construction chooses \(D\) so that this permitted common-kernel direction has positive cubic, contradicting \(E_i^3\le0\). This gives finiteness of the supporting lattice classes and hence of \([\Delta]\).

The passage to (1) uses the same replacements already established in [the rank-two extension](quotient-family.md#a-rank-two-extension-with-torsion). The free lattice supports all numerical cone calculations. The common exponent
\[
N=\operatorname{lcm}(1,\ldots,B)
\tag{5}
\]
kills Picard torsion whenever an integral relation is converted to an actual linear equivalence. Actual line-bundle lifts are used in Riemann–Roch and vanishing. Finite fundamental group excludes \(c=0\). The local rigid-divisor deformation arguments do not require simple connectedness.

The portion of Wilson's proof used here is real cubic geometry, numerical positivity, Nakayama decomposition, and these effectivity arguments. Its discussion of Wall's topological classification is not an input to (3).

## Turning a nonbig class into an actual fibration

If the known class \(\Delta\) in (3) is big, the big-movable argument gives finitely many deformation classes; its finite-fundamental-group scope is explained in [the preceding note](quotient-family.md#geometric-input).

Suppose that \(\Delta\) is nonbig. Run \(\Delta\)-directed flops to a smooth minimal model \(Y\) on which the transform \(\Delta_Y\) is nef. It remains effective and nonbig, because flops identify its section ring. Effective nef semiampleness follows from [threefold log abundance](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf). Therefore
\[
\Delta_Y^3=0.
\tag{6}
\]

For every nontrivial directed flop, the cubic formula gives a strictly positive increment:
\[
\Delta_{\mathrm{new}}^3
=
\Delta_{\mathrm{old}}^3
-
(\Delta_{\mathrm{old}}\cdot\eta)^3
\sum_{d>0}n_dd^3
>
\Delta_{\mathrm{old}}^3,
\tag{7}
\]
because \(\Delta_{\mathrm{old}}\cdot\eta<0\). Our additional condition \(\Delta_X^3\ge0\), together with (6), excludes every such step. Hence \(\Delta\) is already nef on \(X\).

The semiample map defined on \(X\) is nonconstant, since \(h^0(X,\Delta)>1\), and has base dimension one or two by nonbigness. Thus \(X\) itself admits a fibration. Apply [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8), which bounds all fibered Calabi–Yau threefolds in the required smooth strict scope.

There are only finitely many classes (3); the big case has finite deformation image and the remaining case lies in the bounded fibered collection. Passing back from a general local representative preserves the input's deformation class. This proves the proposition.

## Why the extra condition matters

Wilson's published Theorem 0.3 leaves a possible exception for birationally elliptic threefolds. An actual fibration on a flopped model does not, by itself, place every original smooth model in a bounded fibered family.

The nonnegative-cube hypothesis resolves that distinction here by proving that no \(\Delta\)-negative flop is needed. In rank two, a separate two-dimensional cone argument handles certain negative-cube movable classes. That argument is not automatically valid in rank three. Accordingly, this note retains the explicit geometric hypothesis and does not claim that the birationally elliptic exception has been removed in general.
