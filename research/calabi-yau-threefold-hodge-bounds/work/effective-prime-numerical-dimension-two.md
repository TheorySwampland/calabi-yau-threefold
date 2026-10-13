# A prime divisor producing numerical dimension two

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\sim0\), and let \(N\) be a nef rational Cartier divisor of numerical dimension one. Suppose a prime effective divisor \(B\) satisfies

\[
N\cdot B^2=0,
\qquad
N\cdot B\cdot H>0
\tag{1}
\]

for an ample divisor \(H\). Then there is a finite sequence of projective \(N\)-trivial flops to a smooth projective threefold \(X'\), and a rational number \(t>0\), such that

\[
D=N'+tB'
\quad\text{is nef},
\qquad
\nu(D)=2,
\qquad
N'\cdot D^2=0.
\tag{2}
\]

Here primes denote strict transforms. The sequence is directed by the fixed effective divisor \(B\); no termination assertion for arbitrary flop sequences is used. The second condition in (1) means that the nef restriction of \(N\) to a normalization resolution of \(B\) is numerically nonzero. No normality, ruledness, or foliation hypothesis on \(B\) is required.

If \(X\) is simply connected and \(n(N)=3\), the divisor \(D\) cannot be semiample. The numerical-dimension-two alternative established in [Exceptional surface and deformation](exceptional-surface.md) therefore gives

\[
\boxed{2\le h^{2,1}(X)\le h^{1,1}(X),\qquad e(X)\ge0.}
\tag{3}
\]

In the full residual foliation setting, every algebraic invariant prime divisor satisfies the first equality in (1). Consequently the existence of any algebraic invariant prime with nonzero restricted foliation normal class forces (3). This includes the entire rational compact strong-separatrix branch, as well as the positive-restriction irrational branch. The holonomy order and the normal-extension obstruction of its elliptic fibers are not needed for this implication.

The argument is complete below and remains pending independent review. It neither proves semiampleness of \(N\) nor establishes a uniform Picard-rank bound. The separate problem in which every algebraic invariant prime has numerically trivial restricted normal class remains.

## Primary input

The birational construction uses two precise sources.

* [Fujino, *Fundamental Theorems for the Log Minimal Model Program*, Theorem 1.1(4), (4)(iii), and (5), pp. 728–729](https://ems.press/content/serial-article-files/41145#page=2), supplies projective extremal contractions, integral line-bundle descent along a numerically trivial contracted face, and a rational curve of log anticanonical degree at most \(2\dim X=6\) on each negative ray.
* [Kollár, *Flops*, Theorem 2.4, p. 17, and Theorem 3.5, pp. 20–21](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0027763000001240#page=3), supplies the required flops, preservation of the analytic singularities, and termination for sequences directed by an effective rational Cartier divisor. Projectivity over the contraction base is part of the construction in Proposition 2.2 and its proof.

The Euler consequence uses the already derived numerical-dimension-two theorem in [exceptional-surface.md](exceptional-surface.md). Its inputs are the corrected modern [Liu–Svaldi theorem](https://arxiv.org/html/2010.12233), the good-model construction, and Wilson's persistent-surface classification after general deformation. No stronger nonrational-surface abundance assertion from Wilson's older differential-sheaf argument is used.

## Preparation

Multiply \(N\) by a positive integer so that it is Cartier. This changes neither the hypotheses nor the conclusion: the final coefficient \(t\) can be divided by the same integer. All strict transforms of this integral \(N\) below are Cartier, with exact descent at each contraction.

Since \(\nu(N)=1\),

\[
N^2\equiv0.
\tag{4}
\]

Choose a sufficiently small rational \(\delta>0\) such that \((X,\delta B)\) is klt. A \(B\)-negative extremal ray is a \((K_X+\delta B)\)-negative ray, so it has a projective contraction.

Every irreducible curve of negative \(B\)-degree is contained in \(B\), because \(B\) is effective Cartier. Thus a contraction of a \(B\)-negative ray is birational: a fiber-type contraction would have contracted curves through general points outside \(B\). If such a contraction is divisorial, its exceptional divisor must be \(B\) itself. This is the first place where primeness is used.

## An \(N\)-trivial negative ray cannot contract a divisor

Let

\[
\phi:X\longrightarrow Z
\]

contract a \(B\)-negative extremal ray \(R\) with \(N\cdot R=0\). Fujino's integral descent statement gives a Cartier divisor \(N_Z\) with

\[
N\sim\phi^*N_Z.
\tag{5}
\]

The class \(N_Z\) is nef. Indeed, every curve on \(Z\) is dominated by a curve on \(X\), and (5) compares their degrees.

Suppose that \(\phi\) is divisorial. Its exceptional divisor is \(B\), as just observed. If \(\phi(B)\) is a point, (5) makes \(N|_B\) numerically trivial, contrary to (1).

If \(\phi(B)=\Gamma\) is a curve, the relative degree of \(\mathcal O_X(B)\) on the generic one-dimensional fiber of \(B\to\Gamma\) is strictly negative, since \(-B\) is \(\phi\)-ample. Therefore, as a numerical one-cycle,

\[
\phi_*(B^2)=-c[\Gamma],\qquad c>0.
\tag{6}
\]

This calculation does not assume normality of \(B\) or irreducibility of its geometric generic fiber: it is the pushforward of the first Chern class of \(\mathcal O_X(B)|_B\), whose degree on that generic fiber is negative.

The restriction of (5) to \(B\) is pulled back from \(N_Z|_\Gamma\). Its numerical nontriviality in (1) forces \(N_Z\cdot\Gamma>0\); a degree-zero line bundle on the curve would have numerically trivial pullback. Projection formula and (6) now give

\[
N\cdot B^2
=N_Z\cdot\phi_*(B^2)
=-c(N_Z\cdot\Gamma)<0,
\]

contradicting (1). Thus every \(N\)-trivial \(B\)-negative extremal contraction is small.

## Directed flop and preservation

For any ray just described, perform its \(B\)-directed flop

\[
X\xrightarrow{\phi}Z\xleftarrow{\phi^+}X^+.
\tag{7}
\]

Since \(K_X\sim0\), this is a flop of the underlying threefold and a negative-to-positive modification for the transform of \(B\). Kollár's Theorem 2.4 makes \(X^+\) smooth. Its construction is projective over \(Z\); since \(Z\) is projective, \(X^+\) is projective. Also \(K_{X^+}\sim0\): the volume form agrees on the common complement of codimension two and extends across it.

Define

\[
N^+=(\phi^+)^*N_Z.
\tag{8}
\]

This Cartier divisor is the strict transform of \(N\), because the two agree away from the small exceptional loci. It is nef. On a common resolution, the pullbacks of \(N\) and \(N^+\) agree. Numerical dimension and the nef dimension are consequently preserved. For the latter assertion, a covering family of degree-zero curves on one side has strict transforms through general points on the other side, and the common pullback preserves their degrees.

The mixed intersection in (1) is preserved:

\[
N^+\cdot(B^+)^2=N\cdot B^2=0.
\tag{9}
\]

One way to see this without a local flop formula is to push the two one-cycle classes \(B^2\) and \((B^+)^2\) to \(Z\). They agree away from the finite image of the exceptional curves. Localization for one-cycles shows that the pushed-forward classes agree on \(Z\), since a finite set supports no one-cycle. Pairing with \(N_Z\) proves (9). Equivalently, on a common resolution, all correction divisors lie over those points, where the pullback of \(N_Z\) is numerically trivial.

The nef restriction to \(B^+\) remains numerically nonzero: the restrictions on the two birational surface models have the same pullback on a common resolution. Thus, for every ample \(H^+\),

\[
N^+\cdot B^+\cdot H^+>0.
\tag{10}
\]

The equivalence between nonzero nef restriction and (10) follows by intersecting on a normalization resolution with the pullback of an ample divisor, which is big and nef. The Hodge index theorem excludes zero pairing with a numerically nonzero nef class.

Repeat this operation whenever an \(N\)-trivial \(B\)-negative extremal ray exists. At each stage (1) and (4) still hold, so the preceding exclusion of a divisorial contraction applies again. All modifications remain projective flops of smooth threefolds.

This process terminates by Kollár's Theorem 3.5: every step is directed by the successive strict transform of the same effective prime \(B\). It is a special case of effective-divisor-directed termination, regardless of the choices of the eligible rays. Denote the final model by \(X'\). It satisfies

\[
B'\cdot R<0\quad\Longrightarrow\quad N'\cdot R>0
\tag{11}
\]

for every extremal ray with negative \(B'\)-degree.

## A positive rational nef interval

Choose a rational \(\delta'>0\) such that \((X',\delta'B')\) is klt. The cone theorem gives

\[
\overline{\operatorname{NE}}(X')
=\overline{\operatorname{NE}}(X')_{B'\ge0}
+\sum_j\mathbf R_{\ge0}[C_j],
\tag{12}
\]

where each negative ray has a rational curve generator satisfying

\[
0<-\delta' B'\cdot C_j\le6.
\tag{13}
\]

By (11), \(N'\cdot C_j>0\). Because \(N'\) is Cartier, this is a positive integer, so it is at least one. For every rational \(t\) with \(0<t\le\delta'/6\),

\[
(N'+tB')\cdot C_j
\ge1-\frac{6t}{\delta'}\ge0.
\tag{14}
\]

The same divisor is nonnegative on the first summand of (12), since both \(N'\) and \(B'\) pair nonnegatively there. Hence

\[
N'+tB'\quad\text{is nef for every rational }0<t\le\delta'/6.
\tag{15}
\]

This is why eliminating precisely the \(N\)-trivial negative rays is enough. The integral positive degree on every remaining ray, together with the uniform log length bound, supplies an actual nef interval. No local polyhedrality of the whole nef cone at \(N'\) is assumed.

## Numerical dimension

Put \(D=N'+tB'\). Equations (4) and (9) give

\[
N'\cdot D^2=0,
\qquad
D^3=t^3(B')^3.
\tag{16}
\]

The nef divisor \(D\) cannot be big. Otherwise Kodaira's lemma supplies an ample rational divisor \(A\) and an effective rational divisor \(E\) with \(D\equiv A+E\). Since \(N'\), \(D\), and \(A\) are nef,

\[
N'\cdot D^2
\ge N'\cdot D\cdot A
\ge N'\cdot A^2>0,
\]

contrary to (16). Thus \(D^3=0\).

For an ample divisor \(H'\),

\[
D^2\cdot H'
=2t\,N'\cdot B'\cdot H'
+t^2(B')^2\cdot H'.
\tag{17}
\]

The linear coefficient is strictly positive by (10). After decreasing the positive rational \(t\) in (15), (17) is strictly positive. Hence \(\nu(D)=2\), proving (2). The construction also shows \((B')^3=0\); no assumption on the original cubic \(B^3\) was needed.

## Euler consequence

Assume now that \(X\) is simply connected and \(n(N)=3\). Smooth flops preserve the Hodge numbers and simple connectedness, and the common pullback gives \(n(N')=3\).

If \(D\) were semiample, its connected-fiber morphism would have a surface as base because \(\nu(D)=2\). A general fiber \(F\) is a smooth genus-one curve, and the class \(D^2\) is a positive multiple of its numerical class. Equation (16) gives

\[
N'\cdot F=0.
\]

These fibers cover \(X'\), contradicting \(n(N')=3\). Therefore \(D\) is not semiample. Applying [the numerical-dimension-two alternative](exceptional-surface.md) to \((X',D)\), and then using flop invariance of the Hodge numbers, proves (3).

In particular, at a fixed Picard-rank bound \(\rho(X)\le R\), this entire criterion gives

\[
h^{1,1}(X)+h^{2,1}(X)\le2R.
\tag{18}
\]

This is an Euler-sign mechanism. It does not require deforming an elliptic curve out of \(B\), extending a local first integral, or proving that \(N\) itself is effective.

## Invariant-prime application

Let \(\mathcal F\) be a nondicritical codimension-one foliation with nef normal line bundle \(N=N_{\mathcal F}\), \(\nu(N)=1\), and suppose

\[
N\cdot C_i=0
\tag{19}
\]

for every curve component \(C_i\) of its singular locus. These hypotheses are available in the full canonical residual setting: [the persistent-curve argument](persistent-curve-decomposition.md) gives \(N[C_{\mathrm{sing}}]=0\), and nefness gives (19) component by component.

Take any reduced algebraic invariant prime surface \(B\), and let \(\nu:\overline B\to B\) be its normalization. The established GSV cofactor argument in [Singular invariant surface](singular-invariant-surface.md), equations (12)–(15), gives an effective Cartier divisor \(G\) on \(\overline B\) with

\[
\mathcal O_{\overline B}(G)
\simeq\nu^*\bigl(N\otimes\mathcal O_X(-B)\bigr).
\tag{20}
\]

Its support maps into \(\operatorname{Sing}(\mathcal F)\). To check this last point, take a regular foliation flow box. A reduced invariant hypersurface through a point is the single smooth leaf hypersurface there, and its defining cofactor is a unit. Thus neither a zero of the cofactor nor a nonnormal branch of \(B\) occurs outside the foliation singular locus. This also treats the possible conductor without imposing normality on \(B\).

By (19) and projection formula,

\[
\nu^*N\cdot G=0.
\tag{21}
\]

Every curve component of \(G\) maps finitely onto a singular curve, and its degree is multiplied by that finite degree. On a further resolution, exceptional components map to points and have zero degree as well.

Pair (20) with \(\nu^*N\). Using \(N^2\equiv0\) and (21),

\[
\boxed{N\cdot B^2
=N^2\cdot B-\nu^*N\cdot G
=0.}
\tag{22}
\]

Consequently, if the restriction of \(N\) to a normalization resolution of this invariant prime is numerically nonzero, it satisfies both conditions of (1), and the Euler conclusion (3) follows.

This application needs neither an everywhere-Kupka curve nor a genus-one pencil. It does require an actual algebraic invariant prime; a local or merely formal separatrix does not supply one. It also uses the singular-curve degree condition (19), not just nefness of \(N\).

## Compact strong-separatrix application

There is a second direct way to verify (22) in the previously studied compact branch. In [the rational strong-pencil setting](kupka-genus-one-pencil.md), write

\[
g:T\to A\subset X,
\qquad
L=g^*N\equiv aC_s,\quad a>0,
\qquad
M=g^*A=K_T+\Gamma.
\]

The distinguished elliptic curve has \(C_s^2=K_TC_s=0\), and the full conductor/adjunction divisor \(\Gamma\) has zero intersection with \(C_s\). Hence

\[
N\cdot A^2=L\cdot M
=aC_s\cdot(K_T+\Gamma)=0.
\tag{23}
\]

The rational zero-restriction case was already excluded, so \(L\not\equiv0\). The general criterion therefore yields (3) for the whole rational strong-separatrix branch, including nonminimal resolutions, nonnormal surfaces, returning branches, every distinguished multiple-fiber index, and every elliptic monodromy order.

The same argument applies to a positive-restriction irrational strong surface whenever the established adjunction data give \(L\equiv aC_s\) and \(C_s\Gamma=0\). In the full residual setting, the general invariant-prime argument (20)–(22) already verifies the needed equality without that additional surface description. The [smooth ruled nef shift](weak-ruled-nef-shift.md) is a useful explicit construction on the original model; the present directed-flop criterion removes its smoothness and proportional-normal-class restrictions for the Euler implication.

## Remaining scope

For a residual example with negative Euler characteristic, (22) and the theorem force

\[
N|_{\widetilde B}\equiv0
\quad\text{for every algebraic invariant prime }B,
\tag{24}
\]

where \(\widetilde B\) is a normalization resolution. In particular, a compact everywhere-Kupka saddle-node cannot have a rational algebraic strong closure in that negative-Euler example. The previous zero-restriction irrational section case remains distinct, as does the possibility that the available generic separatrix does not algebraize.

The punctual singularity defect comparison is not used or repaired. The theorem obtains an Euler sign from a global divisor and a sequence of projective birational modifications, rather than from a local defect inequality. No absolute Hodge bound follows without also controlling the remaining geometry and the Picard rank.
