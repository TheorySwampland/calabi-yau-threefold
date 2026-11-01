# Integral metric class and the nef obstruction

Date: 2026-11-01. Status: new deductions and conditional higher-rank criteria, awaiting independent review. The unrestricted deformation-finiteness problem remains unresolved.

## Setting

Let \(X_i\) be smooth projective members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md), now with arbitrary Picard number. Choose Ricci-flat Kähler forms with \(\int_{X_i}\omega_i^3=1\) and a common diameter bound. Suppose their compact noncollapsed metric limit \(Z\) admits a continuous map \(F:Z\to\mathbf P^N\) that is holomorphic on the smooth Kähler convergence region \(U\).

Use the [integral map construction](metric-projective-limit.md) to obtain smooth maps \(F_i:X_i\to\mathbf P^N\), with a uniform derivative bound, and put

\[
\alpha_i=F_i^*\Omega,\qquad [\Omega]=c_1(\mathcal O_{\mathbf P^N}(1)).
\tag{1}
\]

The maps can be chosen by a diagonal sequence of regular cores exhausting \(U\). Their derivatives have one bound independent of the core, while their restrictions to each fixed regular core converge smoothly to \(F\). In particular, for one constant \(C\),

\[
d\alpha_i=0,\quad [\alpha_i]\in H^2(X_i,\mathbf Z),\quad
|\alpha_i|_{g_i}\le C,\quad
\|\alpha_i^{0,2}\|_{L^p}\longrightarrow0\quad(1\le p<\infty).
\tag{2}
\]

For the last assertion, the type error tends to zero on each fixed regular core. On its complement it is uniformly bounded, and the complement's volume can be made arbitrarily small. The same argument shows that the negative eigenvalue part of \(a_i=\alpha_i^{1,1}\), as a Hermitian form, tends to zero in every finite \(L^p\).

The exponential sequence, using \(H^1(X_i,\mathcal O)=H^2(X_i,\mathcal O)=0\), supplies a holomorphic line bundle \(L_i\) with \(c_1(L_i)=[\alpha_i]\). This does not assert that \(F_i\) is holomorphic or that \(L_i\) is nef.

## Small curve annihilation

**Proposition 1.** There is \(c>0\), independent of \(i\), such that every integral algebraic curve \(C_i\subset X_i\) with

\[
\int_{C_i}\omega_i<c
\]

satisfies \(L_i\cdot C_i=0\). More generally,

\[
|L_i\cdot C_i|
=\left|\int_{C_i}\alpha_i\right|
\le C'\int_{C_i}\omega_i.
\tag{3}
\]

**Proof.** The uniform norm bound in (2), restricted to the tangent planes of the curve's smooth locus, gives (3), since a complex curve is calibrated by \(\omega_i\). Its singular points do not affect the integral. The left side is an integer. Take any \(c<1/C'\). ∎

Thus the transferred integral class cannot have negative degree on a sequence of curves whose normalized areas tend to zero. This applies to actual shrinking curves, including a bubble curve when its area on the original approximant tends to zero. It does not infer small area from small ambient diameter or small six-dimensional volume alone. A curve may carry substantial area inside a region of small ambient volume, and high degree or multiplicity can defeat such an inference.

The elementary statement also distinguishes the transferred class from an arbitrary divisor transformed through a flop. A strict transform can be negative on the flopping curve; a class admitting the uniform representatives (2) must instead vanish once that curve's area becomes sufficiently small.

## Positive cube without nefness

Suppose additionally that \(dF\) has complex rank three at some point of \(U\), as it does for a projective embedding of an actual projective analytic limit. The same core-and-small-volume argument gives

\[
\int_{X_i}\alpha_i^3\longrightarrow
\int_U F^*\Omega^3>0,
\qquad
\left|\int_{X_i}\alpha_i^3\right|\le C_1.
\tag{4}
\]

The integral on the right is finite because \(F\) is Lipschitz for the limit metric. Consequently \(1\le L_i^3\le C_1\) for all sufficiently large \(i\). This conclusion is an integral topological cube bound. It does not, by itself, imply that \(L_i\) is big or nef when the Picard number exceeds one.

**Conditional nef criterion.** Suppose that whenever infinitely many \(L_i\) are not nef, one can pass to such a subsequence and choose negative curves \(C_i\) with \(L_i\cdot C_i<0\) and \(\int_{C_i}\omega_i\to0\). Then \(L_i\) is nef for all sufficiently large \(i\). If the rank-three hypothesis of (4) also holds, these bundles are nef and big, and

\[
\eta(X_i)\le L_i^3\le C_1.
\tag{5}
\]

Indeed, Proposition 1 contradicts the proposed sequence of negative curves. A nef line bundle with positive top self-intersection is big. The missing geometric assertion is precisely the production of a small-area negative witness. Neither the projective map construction nor small volume of the omitted singular neighborhood establishes it.

## Correction to holomorphic curvature

There is nevertheless a uniform analytic improvement over merely having a topological integral class.

**Proposition 2.** On every compact Kähler manifold with \(H^{0,2}=0\), a smooth closed real two-form \(\alpha\) admits a cohomologous smooth real \((1,1)\)-form \(\theta\) such that

\[
\|\theta-\alpha\|_{L^2}\le C_2\|\alpha^{0,2}\|_{L^2},
\qquad \Lambda\theta=\Lambda\alpha,
\tag{6}
\]

where \(C_2\) is a numerical constant. No uniform lower bound for a positive Hodge eigenvalue is needed.

**Proof.** Closedness implies \(\bar\partial\alpha^{0,2}=0\). Choose the solution \(\beta\in A^{0,1}\) of

\[
\bar\partial\beta=\alpha^{0,2}
\]

that is orthogonal to \(\ker\bar\partial\). Such a solution exists by \(H^{0,2}=0\), is smooth by Hodge theory, and satisfies \(\bar\partial^*\beta=0\). Also \(\partial^*\beta=0\) for bidegree reasons. The Kähler equality \(\Delta_\partial=\Delta_{\bar\partial}\) therefore gives

\[
\|\partial\beta\|_2^2
=\|\bar\partial\beta\|_2^2
=\|\alpha^{0,2}\|_2^2.
\tag{7}
\]

Set

\[
\theta=\alpha-d(\beta+\overline\beta).
\tag{8}
\]

Its \((0,2)\) and \((2,0)\) parts vanish, and it remains real, closed and cohomologous to \(\alpha\). Equation (7) bounds every bidegree component of the correction, proving the first part of (6). The commutator identity \([\Lambda,\partial]=i\bar\partial^*\), together with \(\Lambda\beta=0\), gives \(\Lambda\partial\beta=0\); the conjugate identity gives the same for \(\bar\partial\overline\beta\). Pure-type \((0,2)\) and \((2,0)\) terms have zero contraction. This proves the trace identity. ∎

These are the standard Kähler identities and Hodge solution, applied here to the transferred class; see [Demailly, *Analytic Methods in Algebraic Geometry*, (4.5)–(4.6), printed p. 30](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf). When the class is integral, the \(\partial\bar\partial\)-lemma identifies \(\theta\), with the usual normalization, as the Chern curvature of a Hermitian metric on the holomorphic line bundle with that class.

Applied to (2), this gives curvatures \(\theta_i\) of \(L_i\) with

\[
\|\theta_i-\alpha_i\|_2\longrightarrow0,
\qquad |\Lambda\theta_i|\le C_3.
\tag{9}
\]

The construction controls the differentiated solution even if the \(L^2\) norm of \(\beta_i\) itself is large. Thus an unproved uniform inverse estimate for the one-form Laplacian is not needed for (9).

## Cubic concentration

Equation (9) does not give a uniform \(L^3\) bound for the curvature correction. This distinction matters in complex dimension three because holomorphic Morse inequalities integrate cubic determinants over sets of specified curvature index.

For a numerical illustration, take Hermitian eigenvalues

\[
(-M,-M,2M+1)
\]

on a set of volume \(M^{-p}\), where \(2<p<3\). The trace is one, the squared norm integral is \(O(M^{2-p})\to0\), and the determinant integral is asymptotic to \(2M^{3-p}\to\infty\). There are two negative eigenvalues. This shows that small \(L^2\) norm and bounded trace alone do not control the index-two cubic integral omitted from the \(q=1\) strong Morse inequality.

This is only a pointwise analytic-data example. It is not a construction of closed curvature forms on the sequence, of a fixed cohomology class, or of Calabi–Yau threefolds. In particular, it does not disprove a better geometric estimate for the actual \(\theta_i\).

There is a useful conditional analytic upgrade. If, in addition to the rank-three hypothesis of (4), the correction satisfies

\[
\|\theta_i-\alpha_i\|_{L^3}\longrightarrow0,
\tag{10}
\]

then \(L_i\) is big for all sufficiently large \(i\), with uniformly bounded volume. To see this, the bounded forms \(a_i=\alpha_i^{1,1}\) have negative part tending to zero in \(L^3\). Their positive parts \(b_i\) are therefore bounded semipositive Hermitian forms with \(\|\theta_i-b_i\|_3\to0\). Cubic determinants are continuous in this norm: their difference is bounded pointwise by a dimensional constant times

\[
|\theta_i-b_i|\bigl(|\theta_i|^2+|b_i|^2\bigr),
\]

whose integral tends to zero by Hölder. On the set where \(\theta_i\) has at least two negative eigenvalues, its determinant integral tends to zero as well: for a semipositive matrix \(b_i\), the eigenvalue perturbation bound makes the absolute determinant of \(\theta_i\) on this set at most a dimensional constant times the same expression. Thus (4) implies

\[
\int_{X_i(\theta_i,\le1)}\theta_i^3>c_0>0
\]

for large \(i\). The strong holomorphic Morse inequality then gives bigness. The weak inequality for \(h^0\), and the uniform \(L^3\) bound for \(\theta_i\), give a uniform upper bound for \(\operatorname{vol}(L_i)\). Here each asymptotic inequality is applied on its own \(X_i\); uniformity of its remainder in \(i\) is unnecessary. See [Demailly, *Analytic Methods in Algebraic Geometry*, §8.A, inequalities (8.2) and Corollary (8.3)](https://www-fourier.ujf-grenoble.fr/~demailly/manuscripts/analmeth_book.pdf).

Even this conditional bigness conclusion does not make \(L_i\) nef on the original model, so it does not yet give (5). A birational nef replacement would leave the original-model chamber issue, unless an actual nefness or suitable model-selection argument is supplied.

## Smooth core consequence

The [canonical-core reduction](nef-rank-reduction.md) identifies a sector where the last chamber issue disappears. Suppose a smooth \(X\) has no nontrivial contraction, either birational or onto a lower-dimensional base. Then every nonzero effective Cartier divisor \(D\) is ample.

Indeed, if \(D\) were not nef, choose \(\varepsilon>0\) small enough that \((X,\varepsilon D)\) is klt. Since \(K_X\sim0\), the cone and contraction theorem supplies a \((K_X+\varepsilon D)\)-negative extremal contraction, contradicting the assumption. Thus \(D\) is nef. Accepted numerical semiampleness then makes its nonzero numerical class ample: a semiample numerical representative otherwise defines a forbidden contraction. No uniform choice of \(\varepsilon\) is needed.

Consequently every big line bundle on such a smooth core is ample, by applying the statement to a nonzero effective multiple. If all \(X_i\) in the conditional \(L^3\) argument are smooth cores, its bounded-volume big \(L_i\) are therefore ample and do give a uniform \(\eta(X_i)\) bound on the original varieties. This includes possible smooth higher-rank cores with wholly irrational nef boundary. It does not assert that every smooth member is a core or that its singular contraction target is covered by the smooth metric argument.

## Remaining geometric input

The integral-map route now has two precise higher-rank continuations. One can show that any negative curve has a witness whose normalized area tends to zero, allowing integrality to force nefness directly. Alternatively, one can improve the curvature correction to cubic-integrable control, obtain bounded-volume big bundles by holomorphic Morse inequalities, and then address the remaining chamber problem. The current argument proves neither missing step.

One potentially useful analytic input is [Cheeger–Naber, Theorem 7.20, printed p. 1145](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf): under their noncollapsed bounded-Ricci hypotheses, scalar functions with bounded value and Laplacian have local Hessian \(L^q\) control for every \(q<4\). This range passes the cubic threshold. The correction in (8), however, differentiates a one-form; that scalar theorem does not directly provide (10). A realization through controlled scalar potentials would be additional work.

The rank-one theorem remains stronger because every integral two-class is a multiple of the ample generator; its positive mixed period already determines that multiple's sign. At higher rank, positivity of one mixed period and of a topological cube cannot replace control of the cone of curves.
