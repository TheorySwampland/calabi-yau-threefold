# Realization of a Chern-zero face

**Scope correction (2026-10-27).** By the [type-III Euler correction](general-type-iii-euler-correction.md), the positive-cube implication (3), the universal negative-prime degree list, and the two-flop conclusions below require the terminal type-III contraction to lie in the independently verified classical conic sector, or a separate proof of the required Chern and cubic bounds on the encountered models. Their unrestricted form is withdrawn. Finite numerical independence of negative-Chern primes is unaffected. The later small-fixed-part rational-selection argument does not use this prime bound.

Date: 2026-10-23. Status: derived finite-support, rational-selection, and birational-reduction results; independent mathematical review remains pending. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: [the canonical-target comparison](general-canonical-null-selection.md) proves that the surviving negative-Chern prime in the transverse \(\nu=2\) branch is fully null for the nef class. It therefore strengthens rational selection when no such prime exists. An explicit projective canonical target also has a movable Cartier class of Chern degree \(-16\) and primes with degrees unbounded below, so the smooth Chern induction cannot be extended to its entire movable cone. The singular-curve annihilator remains a narrower open continuation.

Further update: [small-fixed-part rational selection](general-exceptional-chern-correction.md) closes the transverse numerical-dimension-two branch directly on the smooth source. It also removes the negative-prime hypothesis from the positive-quadratic square-zero criterion below. Integral Chern-zero classes with a sufficiently small fixed part on fixed support are nef. The tangent envelope and square-zero case without a positive quadratic direction remain outside these conclusions.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold, and write

\[
F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp.
\]

A nonzero rational point of \(F_X\) is the desired endpoint here. Its class is allowed to be big: the non-big case gives a fibration under accepted semiampleness, and the big case gives the classified birational \(c_2\)-contraction. The following results do not assume an automorphism group.

* All prime divisors with negative Chern degree are numerically independent, so there are at most \(\rho(X)\) of them. More than \(\rho(X)\) distinct primes with nonpositive Chern degree already produce a rational point of \(F_X\).
* Let \(\alpha\in F_X\) have numerical dimension two, and let \(W\) be its minimal rational linear envelope. If \(\alpha^2|_W\ne0\), either \(F_X\) has a nonzero rational point, or a negative-Chern prime divisor can be contracted after at most two \(\alpha\)-trivial flops. The entire space \(W\) descends through these steps.
* Let \(\alpha\in F_X\) have numerical dimension one and irrational ray, and put \(d=\dim W\). Its \(\alpha\)-trivial prime divisors number \(r\le\rho(X)-d\), and all can be removed by a finite crepant sequence preserving \(W\). If equality holds, a rational ample class on the resulting target lifts to a rational nef **big** class in \(F_X\).

The numerical-dimension-two wall statement below is more general than its application to \(F_X\): a prime divisor \(E\) with \(E^3>0\) and \(\alpha^2E=0\) forces an actual \(\alpha\)-null, \(E\)-negative extremal ray for any nef \(\nu=2\) class \(\alpha\).

Two gaps remain explicit. A rational envelope can be tangent to the cubic, with \(\alpha^2W=0\). Also, a crepant divisorial contraction generally leaves the smooth category, so it does not by itself justify induction using the smooth Chern statements.

## Finite negative support

**Proposition.** The numerical classes of distinct prime divisors \(E\) satisfying \(c_2(X)E<0\) are linearly independent. In particular, their number is at most \(\rho(X)\).

Suppose a finite selection were dependent. Since their classes are rational, there is a rational dependence. Split its positive and negative coefficients and clear denominators to obtain

\[
A\equiv B,
\qquad A,B>0,
\qquad \operatorname{Supp}A\cap\operatorname{Supp}B
\text{ has no prime component}.
\tag{1}
\]

Both sides are nonzero: an effective nonzero divisor has positive degree against the square of an ample divisor. Numerical equivalence differs from linear equivalence by torsion on a strict Calabi–Yau threefold, as recalled in [the semiampleness reduction](general-semiample-reduction.md#numerical-equivalence-and-torsion). Thus \(mA\sim mB\) for some positive integer \(m\).

These two effective representatives generate a pencil with no fixed divisor. Therefore \([A]\) is movable. But \(c_2(X)A<0\), contradicting the established [nonnegativity of the Chern functional on the closed movable cone](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef). \(\square\)

The same proof gives a useful strengthening. If a dependence uses primes with \(c_2E\le0\), then the movable class in (1) has \(c_2A\le0\). Nonnegativity forces equality, and the established Chern-zero movable theorem makes \(A\) nef. Consequently

\[
F_X\cap N^1(X)_{\mathbb Q}=\{0\}
\quad\Longrightarrow\quad
\{E\text{ prime}:c_2(X)E\le0\}
\text{ is numerically independent}.
\tag{2}
\]

This concerns arbitrary prime divisors, without first making them exceptional on another model. It strengthens the actual-contraction selection mechanism in [Uehara, Lemma 0.1 and Corollary 1.11](https://arxiv.org/pdf/math/0312498): infinitely many nonpositive-Chern divisorial walls already force a rational null class, but infinitely many walls are unnecessary once a numerical dependence is available.

### Positive cube of a negative-Chern prime

In the restricted terminal sector specified in the scope correction, we may use

\[
c_2(X)E<0\quad\Longrightarrow\quad E^3>0.
\tag{3}
\]

Here is a deduction from the [prime-divisor Chern bound and contraction formulas](general-exceptional-selection.md#a-uniform-lower-bound-for-a-prime-divisor). Riemann–Roch makes \(c_2E\) even, and that bound gives \(c_2E\ge-6\). An \(E\)-directed program cannot end with \(E\) nef while its Chern degree is negative. It reaches a divisorial contraction after smooth \(E\)-negative flops. Its terminal exceptional divisor has type II or genus-zero type III and satisfies

\[
2E_{\mathrm{end}}^3+c_2E_{\mathrm{end}}=12,
\qquad c_2E_{\mathrm{end}}\in\{-6,-4,-2\}.
\tag{4}
\]

At a preceding flop, put \(m=-E\eta\in\mathbb Z_{>0}\). In the usual local multiplicity notation, the Chern loss divided by two and the cubic gain are respectively

\[
b=m\sum_{d>0}d\,n_d,
\qquad a=m^3\sum_{d>0}d^3n_d\le b^3.
\tag{5}
\]

The total Chern budget is at most two. If the terminal degree is \(-6\), its cube is nine and the total cubic gain is at most eight. If it is \(-4\), its cube is eight and the gain is at most one. If it is \(-2\), there is no preceding gain. Thus the original cube is positive in every case. In particular, every negative-Chern prime has degree \(-6,-4\), or \(-2\), and its directed program needs at most two flops before a divisorial contraction.

## Integral approximation and a movable class

Let \(0\ne\alpha\in F_X\) be nef and non-big, and let

\[
W\subseteq N^1(X)_{\mathbb R}
\]

be the smallest rational linear subspace containing \(\alpha\). Since the Chern functional is rational and vanishes on \(\alpha\), it vanishes on all of \(W\).

Assume first that \(\nu(\alpha)=2\) and

\[
\alpha^2|_W\ne0.
\tag{6}
\]

If the ray of \(\alpha\) is rational, the desired selection is already available. Otherwise use the free lattice \(\Lambda=W\cap N^1(X)_{\mathbb Z}\). Minimality of \(W\) says that no nonzero integral character of \(W/\Lambda\) vanishes on \(\alpha\). The continuous flow \(t\alpha\) is therefore dense in this torus; its positive tails are dense as well.

Fix a smooth very ample surface \(S\in|H|\). The class \(\alpha|_S\) is nef and big. It has a neighborhood in \(W\) consisting entirely of classes whose restrictions to \(S\) are nef and big. To verify the nef assertion, choose a Kodaira decomposition

\[
\alpha|_S\equiv A+G,
\qquad A\text{ ample real},\quad G\ge0.
\]

Away from the finitely many components of \(G\), small perturbations of \(A\) preserve positive curve intersections. On a component \(C\) with \(\alpha C>0\), positivity persists by continuity. If \(\alpha C=0\), the rational functional \(u\mapsto uC\) annihilates all of \(W\), so perturbations inside \(W\) keep that intersection zero. Bigness persists by openness.

Choose \(v\in W\) with \(\alpha^2v>0\). A point \(\alpha+sv\), with \(s>0\) small, belongs to this neighborhood. Shrink to a bounded relatively open set \(U\subset W\), with compact closure, such that for some \(c>0\)

\[
u|_S\text{ is nef and big},
\qquad \alpha^2u\ge c
\quad(u\in U).
\tag{7}
\]

Let \(\varepsilon_j\downarrow0\). Density of the positive flow tails gives integral classes

\[
D_j=t_j\alpha+\delta_j\in\Lambda,
\qquad \delta_j\in\varepsilon_jU,
\qquad t_j\longrightarrow\infty,
\tag{8}
\]

where \(t_j\) can be chosen arbitrarily large relative to \(\varepsilon_j^{-1}\). The sign in (8) follows by asking \(t_j\alpha\) to enter the image of \(-\varepsilon_jU\) in the torus. In particular, \(\delta_j\to0\) is an **absolute** numerical error, and \(c_2(X)D_j=0\) exactly.

The restriction \(D_j|_S\) is nef and big. Also

\[
D_j+H=t_j\alpha+(H+\delta_j)
\]

is ample for large \(j\). Kodaira vanishing on \(X\), Kawamata–Viehweg vanishing on \(S\), and

\[
0\longrightarrow\mathcal O_X(D_j)
\longrightarrow\mathcal O_X(D_j+H)
\longrightarrow\mathcal O_S(K_S+D_j|_S)
\longrightarrow0
\]

give \(H^2(X,D_j)=0\). Positive ample degree gives \(H^3(X,D_j)=H^0(X,-D_j)=0\). Finally,

\[
D_j^3
=3t_j^2\alpha^2\delta_j
 +3t_j\alpha\delta_j^2+\delta_j^3
\longrightarrow+\infty
\tag{9}
\]

after choosing \(t_j\) sufficiently large. Riemann–Roch therefore yields

\[
h^0(X,D_j)\ge\chi(X,D_j)=D_j^3/6\longrightarrow\infty.
\tag{10}
\]

### Excluding the finite negative support

Let \(\mathcal E_-\) be the finite set of negative-Chern prime divisors. If \(E\in\mathcal E_-\) has \(\alpha^2E>0\), its multiplicity \(a_{E,j}\) in any effective representative of \(D_j\) obeys

\[
0\le a_{E,j}\le
\frac{\alpha^2D_j}{\alpha^2E}
=\frac{\alpha^2\delta_j}{\alpha^2E}
\longrightarrow0.
\tag{11}
\]

The numerator controls the multiplicity because \(\alpha^2\) is nonnegative on every effective divisor. The multiplicities are integers, so \(E\) disappears altogether for large \(j\). Finiteness of \(\mathcal E_-\) makes this simultaneous for every member having positive \(\alpha^2\)-degree.

Suppose that no member has zero \(\alpha^2\)-degree. Write the complete linear system as

\[
|D_j|=B_j+|M_j|,
\]

with \(B_j\) its fixed divisor. Every component of \(B_j\) has nonnegative Chern degree, while the movable class \(M_j\) has nonnegative Chern degree by the established theorem. Their sum has degree zero, hence

\[
c_2(X)M_j=c_2(X)B_j=0.
\tag{12}
\]

For large \(j\), (10) gives at least two sections, so \(M_j\ne0\). The Chern-zero movable theorem makes \(M_j\) nef on the original \(X\). This proves the selection criterion

\[
\left.
\begin{array}{c}
\nu(\alpha)=2,\quad c_2\alpha=0,\quad \alpha^2W\ne0,\\
\alpha^2E>0\text{ for every prime }E\text{ with }c_2E<0
\end{array}
\right\}
\Longrightarrow
F_X\cap N^1(X)_{\mathbb Q}\ne\{0\}.
\tag{13}
\]

No growth estimate for arbitrary numerical-dimension-two section spaces is used. The argument constructs its own vanishing sequence and uses integral fixed multiplicities.

## Attainment of a null contraction wall

**Wall lemma.** Let \(\alpha\) be any real nef class of numerical dimension two on a smooth projective Calabi–Yau threefold. If a prime divisor \(E\) satisfies

\[
E^3>0,\qquad \alpha^2E=0,
\tag{14}
\]

then there is an \(\alpha\)-null, \(E\)-negative extremal ray. Its contraction is birational.

Take a resolution \(p:S\to E\) of the normalization and put

\[
L=p^*(\alpha|_E),\qquad M=p^*(E|_E).
\]

Then \(L\) is nef, \(L^2=0\), and \(M^2=E^3>0\). We first have

\[
LM=\alpha E^2\le0.
\tag{15}
\]

For an explicit limiting Hodge-index argument, let \(A_\epsilon=\alpha+\epsilon H\) be ample. The class \(\alpha\) has positive square for the form \(A_\epsilon(-)(-)\). Hodge index gives

\[
A_\epsilon E^2
\le\frac{(A_\epsilon E\alpha)^2}{A_\epsilon\alpha^2}
=\epsilon\frac{(\alpha EH)^2}{\alpha^2H}.
\]

Letting \(\epsilon\downarrow0\) proves (15).

If \(L\ne0\), the surface Hodge index theorem and \(M^2>0\) make the inequality strict. Normalization adjunction gives

\[
K_S=M-C+\sum_i a_iF_i,
\tag{16}
\]

where \(C\ge0\) is the strict transform of the conductor and the \(F_i\) are exceptional over the normalization. The coefficients \(a_i\) need not have a prescribed sign. Since \(LF_i=0\),

\[
LK_S=LM-LC<0.
\tag{17}
\]

Formula (16) does not assume that \(E\) is normal or semi-log-canonical. A prime Cartier divisor in smooth \(X\) is Gorenstein, and the conductor formula for its dualizing sheaf is [Kollár, Duality and normalization, §4, (48.1) and Lemma 50](https://arxiv.org/pdf/1811.00042v2). Pulling that equality to a resolution gives (16).

A nonzero nef real class on a smooth surface with square zero and negative canonical intersection spans a rational ruling ray. Here is the needed surface argument. Regard \(L\) as a curve class in the closed effective cone. Its exposed face \(L^\perp\) contains a \(K_S\)-negative extremal ray by the surface cone theorem. Contract an \(L\)-null \((-1)\)-curve whenever the contraction is birational. The class \(L\) descends, remains nonzero and square-zero, and its canonical intersection remains negative. Picard number decreases, so this process reaches a Mori fibration. The target cannot be a point, since a nonzero nef class on the resulting Picard-rank-one surface has positive square. Thus the target is a curve, and \(L\equiv aF\), with \(a>0\) and \(F\) the fiber class of the composed ruling on \(S\).

A general ruling fiber avoids the exceptional curves of \(p\) as components and satisfies

\[
LF=0,\qquad MF=(LM)/a<0.
\]

Its image is an \(\alpha\)-null, \(E\)-negative curve in \(X\).

If instead \(L=0\), the divisor \(E\) is not nef. Otherwise its positive cube would make it nef and big; a Kodaira decomposition would imply \(\alpha^2E>0\), contrary to (14). An \(E\)-negative curve therefore exists, lies in \(E\), and is automatically \(\alpha\)-null.

Choose a small rational \(\epsilon>0\) for which \((X,\epsilon E)\) is klt. The cone theorem, applied to the exposed \(\alpha\)-null face containing the curve just obtained, gives an \(E\)-negative extremal ray in that face. Its contraction cannot have fiber type, since an effective divisor cannot be negative on a family of curves covering \(X\). If it is divisorial, its exceptional divisor is \(E\); otherwise it is small. This proves the wall lemma. \(\square\)

### A short divisorial reduction

Now assume \(c_2(X)E<0\) and \(\alpha^2E=0\). By (3), the wall lemma applies. If the first contraction is small, flop it. Since the wall is \(\alpha\)-trivial, \(\alpha\) descends to the common target and pulls back to a nef class on the flopped model. The equality \(\alpha^2E=0\) persists.

Each such flop decreases the negative even integer \(c_2E\) by at least two, while the lower bound \(-6\) remains valid. The transformed \(E\) still has positive cube by (3), so the wall lemma applies again. After at most

\[
\frac{c_2(X)E+6}{2}\le2
\tag{18}
\]

small steps, the attained contraction must be divisorial and contracts \(E\).

Every contracted ray annihilates the entire minimal rational envelope \(W\), because its rational intersection functional vanishes on \(\alpha\). Thus all of \(W\) descends through the flops and the divisorial contraction. The target is projective, \(\mathbb Q\)-factorial and canonical with trivial canonical divisor, and its Picard number is one smaller. It need not be smooth or terminal.

Combining (13) and (18) gives the precise numerical-dimension-two alternative: if \(\alpha^2W\ne0\), either a rational Chern-zero nef class is obtained on \(X\), or an actual crepant divisorial reduction preserving \(W\) is available after at most two flops. This is an attained contraction wall, rather than a limit of numerical wall inequalities.

## Square-zero divisor saturation

Suppose now that \(\alpha^2=0\) and the ray of \(\alpha\) is irrational. Let \(d=\dim W\ge2\), and fix rational ample \(H\). Write \(q_H(u,v)=Huv\).

The restriction of \(q_H\) to \(W\) is nondegenerate Lorentzian. Indeed, if \(W\subset\alpha^{\perp_{q_H}}\), the radical of the restricted form would be exactly \(\mathbb R\alpha\). Its rational Gram matrix would make this line rational. Otherwise, choose \(w\in W\) with \(q_H(\alpha,w)\ne0\). The plane spanned by \(\alpha,w\) is Lorentzian, and its orthogonal complement is negative definite. This proves the assertion and shows that \(W^{\perp_{q_H}}\) is negative definite.

For every prime divisor \(E\) with \(\alpha|_E\equiv0\), the rational functional \(u\mapsto HEu\) annihilates \(\alpha\), and hence all of \(W\). Thus every such \(E\) belongs to \(W^{\perp_{q_H}}\). Their classes are independent. A dependence would give disjoint-support nonzero effective divisors \(A\equiv B\) in this negative definite space, whereas

\[
q_H(A,A)=q_H(A,B)\ge0.
\]

Consequently all \(\alpha\)-trivial primes form a finite set \(E_1,\ldots,E_r\), with

\[
r\le\rho(X)-d.
\tag{19}
\]

Set \(B=\sum_iE_i\) and run the terminating MMP for \((X,\epsilon B)\), with small positive rational \(\epsilon\). The real-class descent argument from [the null-divisor contraction theorem](general-null-contraction.md#a-crepant-minimal-model-program) applies unchanged: every negative curve lies in the support of \(B\), is \(\alpha\)-trivial, and therefore annihilates \(W\). The class and the entire rational space descend through divisorial steps and through the common targets of flips. Let \(\beta\) and \(W_Y\) denote their descendants on the final projective \(\mathbb Q\)-factorial canonical model \(Y\).

The effective final transform \(B_Y\) is nef. For ample \(H_Y\),

\[
\beta^2H_Y=0,
\qquad \beta B_YH_Y=0.
\tag{20}
\]

Hodge index on a resolution of an ample surface section makes the two nef classes proportional. Since \(B_Y\) is rational and the ray of \(\beta\) remains irrational, \(B_Y\equiv0\). Effectivity forces \(B_Y=0\). Exactly the original \(r\) divisors have therefore been contracted, and

\[
\rho(Y)=\rho(X)-r,
\qquad \dim W_Y=d.
\tag{21}
\]

There is no \(\beta\)-trivial prime divisor on \(Y\): its strict transform would be an \(\alpha\)-trivial prime on \(X\), one of the divisors already contracted. The descended ray remains irrational and has numerical dimension one.

If the bound (19) is saturated, then \(W_Y=N^1(Y)_{\mathbb R}\). Choose an ample rational divisor \(A_Y\). Pull it back through the divisorial steps and reverse the flips across their \(W\)-trivial walls. This produces a rational nef and big class \(A_X\in W\). When \(c_2(X)\alpha=0\), minimality of \(W\) gives

\[
c_2(X)A_X=0.
\tag{22}
\]

Thus saturation realizes the desired big rational point on the original smooth threefold. No Chern-class formula on the singular target is required. Failure of this mechanism leaves the strict deficit \(r<\rho(X)-d\); after contraction the unresolved class has no divisorial null locus and its rational envelope remains a proper subspace of \(N^1(Y)_{\mathbb R}\).

## A square-zero approximation criterion

The finite-support argument also gives a companion to (13). Suppose \(\alpha^2=0\), \(c_2\alpha=0\), and the ray is irrational. If

\[
\text{some }w\in W\text{ has }\alpha w^2>0,
\qquad
\alpha EH>0\text{ for every prime }E\text{ with }c_2E<0,
\tag{23}
\]

then \(F_X\) has a nonzero rational point.

To construct the required vanishing sequence, first choose the sign of \(w\) so that \(\alpha Hw>0\). This is possible because the form \(\alpha(-)(-)\) has at most one positive direction and \(\alpha H^2>0\). Adding a sufficiently large multiple of \(\alpha\) leaves \(\alpha w^2>0\) unchanged and makes \(w^2H>0\), \(wH^2>0\). Approximate within the open set of these inequalities to take \(w\) rational. Then \(w|_S\) is big by surface Riemann–Roch.

The Kodaira-decomposition argument in [the rational-envelope surface construction](general-null-envelope-geometry.md#an-open-set-of-nef-and-big-surface-restrictions) supplies a small \(s>0\) and a relatively open bounded set \(U\subset W\) around \(\alpha+sw\) such that every \(u|_S\) is nef and big. Shrink it so that \(\alpha u^2\ge c>0\). The same torus approximation as (8) gives integral \(D_j=t_j\alpha+\varepsilon_ju_j\), with

\[
D_j^3=3t_j\varepsilon_j^2\alpha u_j^2
 +\varepsilon_j^3u_j^3\longrightarrow+\infty
\]

by choosing \(t_j\varepsilon_j^2\to\infty\). The same restriction sequence gives \(H^2(X,D_j)=0\), and hence at least two sections for large \(j\).

Replace \(\alpha^2\) in (11) by the nonnegative curve functional \(\alpha H\). Since \(\alpha^2H=0\),

\[
a_{E,j}\le
\frac{\alpha HD_j}{\alpha HE}
=\frac{\alpha H\delta_j}{\alpha HE}\longrightarrow0.
\tag{24}
\]

Condition (23) excludes every negative-Chern fixed prime, and (12) again gives a nonzero rational movable, hence nef, Chern-zero class.

Without the second condition in (23), only the finitely many negative-Chern primes on which \(\alpha\) is numerically trivial can remain. Those are among the divisors removed in the preceding section. Their removal alone does not prove that all relevant sections descend without fixed vanishing at the contraction centers: a pulled-back line bundle can have every section vanishing along an exceptional divisor. The established \(H^2\)-vanishing does not exclude this \(H^1\) obstruction.

## Remaining reduction

The new results turn two parts of rational selection into concrete geometry. A dependence among nonpositive-Chern primes supplies a movable pencil. A transverse numerical-dimension-two envelope either supplies a rational class or reaches a divisorial contraction after at most two flops. In numerical dimension one, saturation of the divisorial null locus supplies a rational big class directly.

Existence of a nonzero rational Chern-zero nef class, and separately existence of a big such class, is preserved by the [integral-height Wilson folding used in the deformation reduction](general-semiample-reduction.md#deformation-invariance-of-fiberedness): the reflections preserve both the Chern functional and the cubic. Thus rational selection may be attempted on a very general smooth deformation and transported back. This does not assert termination of the same folding process for an irrational class.

What remains is the tangent-envelope branch, the strict null-divisor deficit, and continuation after the attained contractions on canonical targets. No argument above supplies the smooth Chern nonnegativity, prime bound, and rational-section extraction on every such singular target. These results therefore give actual contractions and additional rational endpoints, rather than a completed induction proving unrestricted deformation finiteness.
