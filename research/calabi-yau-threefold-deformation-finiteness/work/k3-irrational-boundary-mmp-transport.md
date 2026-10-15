# Irrational boundary through a terminal birational step

Date: 2026-10-16.

This note supplies a bridge from the smooth divisorial calculation in [the single-step note](k3-irrational-boundary-divisorial-step.md) to a specified terminal birational step. The numerical identities and the K3 minimal resolution persist. Pseudoeffectivity of the negative normal class does not follow from this transport. No completed minimal model program, termination argument for a chosen sequence, or rank-independent finiteness theorem is claimed.

## Setup

Work over the complex numbers. Let \(X\) be a projective, \(\mathbb Q\)-factorial terminal threefold, and let \(S\) be a prime effective divisor with \(K_X+S\sim0\). Assume that \((X,S)\) is purely log terminal and that the minimal resolution \(\sigma:T\to S\) is a smooth K3 surface. For a nef real divisor class \(D\), assume

\[
D^3=D^2S=DS^2=0,
\qquad
D^2=\lambda DS\ne0,
\qquad \lambda>0.
\tag{1}
\]

Put

\[
f=\sigma^*(D|_S),
\qquad n=\sigma^*(S|_S),
\qquad R=-n.
\tag{2}
\]

Assume that \(f\ne0\) and that its ray contains no nonzero rational class. Then \(f^2=fn=0\), and \(D\) has numerical dimension two. No bound on \(\rho(X)\), \(\rho(T)\), or the rank of the restriction image is imposed.

Consider one \(K_X\)-negative extremal contraction on whose ray \(D\) vanishes. For a divisorial contraction \(X\to X'\), take its usual terminal \(\mathbb Q\)-factorial target. For a small contraction \(X\to Z\), suppose its terminal \(\mathbb Q\)-factorial flip \(X\dashrightarrow X'\) is supplied. Write the descent of \(D\) as \(D=\phi^*D'\) in the divisorial case, and as the pullback of one real Cartier numerical class \(L\) on \(Z\) to both sides in the flipping case. Thus the resulting \(D'\) is nef. The argument below concerns this specified step; it does not assume a rational divisor on the ray of \(D\).

## K3 persistence

The divisor \(S\) cannot be the exceptional divisor of the divisorial contraction. Otherwise \(S'=0\), and pushing forward \(K_X+S\sim0\) gives \(K_{X'}\sim0\). The discrepancy formula would give \(K_X\equiv aS\) for \(a>0\), whereas \(K_X\equiv-S\). This contradicts positivity of the intersection of the nonzero effective divisor \(S\) with the square of an ample class.

Consequently, in either kind of birational step, \(S'\) is a prime divisor. Choose the rational top form whose canonical divisor on \(X\) is \(-S\). Its canonical divisor on \(X'\) is \(-S'\). On a common resolution \(p:W\to X\), \(q:W\to X'\), this gives the crepant equality

\[
p^*(K_X+S)=q^*(K_{X'}+S')=0.
\tag{3}
\]

In particular, \((X',S')\) is purely log terminal, and \(S'\) is normal. Adjunction makes the surface pair klt; see [Fujino, *Adjunction for purely log terminal pairs*, §2, p. 3](https://www.math.kyoto-u.ac.jp/~fujino/adjunction-for-plt.pdf#page=3).

Here the different is zero because a terminal threefold is smooth in codimension two. The Cartier assertion can be checked without assuming that \(S'\) itself is Cartier on \(X'\): on \(V=S'\cap X'_{\mathrm{reg}}\), hypersurface adjunction and the actual equality \(K_{X'}+S'=0\) give \(\omega_V\simeq\mathcal O_V\). The complement \(S'\setminus V\) is finite. The reflexive canonical sheaf therefore extends as \(\omega_{S'}\simeq\mathcal O_{S'}\); this is the reflexive extension property in [Stacks, Lemma 31.13.12](https://stacks.math.columbia.edu/tag/0EBJ).

A klt surface with Cartier canonical divisor is canonical, since its discrepancies are integers greater than \(-1\). Such surface singularities are Du Val; see [Reid, *The Du Val singularities*, p. 2, footnote 1, and Theorem 2.1](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf). Its minimal resolution is a K3 surface birational to \(T\), and hence is isomorphic to \(T\). We use this identification and write \(\sigma':T\to S'\).

The pullback of \(D'|_{S'}\) is the same class \(f\). In particular, the irrational ray is preserved. This statement uses the common pullback of \(D\) and \(D'\), not a putative identification of the entire ambient nef cones.

## Divisorial transport

Let \(E\) be the exceptional divisor and \(a>0\) its discrepancy. Then

\[
D=\phi^*D',
\qquad S=\phi^*S'-aE.
\tag{4}
\]

Projection gives \(D^2E=0\). The curve identity in (1) then gives \(DSE=0\). Since \(D(\phi^*S')E=0\), equation (4) also gives

\[
DE^2=0.
\tag{5}
\]

Pushing forward the curve identity and expanding the triple products proves

\[
D'^3=D'^2S'=D'S'^2=0,
\qquad
D'^2=\lambda D'S'\ne0.
\tag{6}
\]

The nonzero square follows from birational invariance of the numerical dimension of a nef class under pullback. This proof uses rational Cartier intersections and applies to the specified terminal divisorial step without the smooth-source classification.

## Flip transport

Let \(X\to Z\leftarrow X'\) be the small contraction and its flip. On a common smooth resolution set

\[
A=p^*D=q^*D',
\qquad
\Delta=p^*S-q^*S'.
\tag{7}
\]

Every component of \(\Delta\) maps to a flipping point of \(Z\). Indeed, the two threefolds are isomorphic away from the small exceptional loci, which in dimension three map to finitely many points. Since \(A\) comes from \(Z\), its restriction to each such component is numerically trivial. Therefore

\[
A\Delta=0\quad\text{in }N_1(W)_{\mathbb R}.
\tag{8}
\]

The numerical curve identity in (1) lifts to

\[
A^2=\lambda A p^*S.
\tag{9}
\]

To justify this lift, test the difference against pullbacks of divisors on \(X\) and against \(p\)-exceptional divisors. The first intersections vanish by (1); the second vanish by projection. These classes span \(N^1(W)_{\mathbb R}\), because \(X\) is \(\mathbb Q\)-factorial. Equations (8)–(9) give \(A^2=\lambda A q^*S'\), and pushing forward by \(q\) gives the curve identity on \(X'\).

The cubic and the mixed triple intersections also agree. In particular,

\[
A\bigl((p^*S)^2-(q^*S')^2\bigr)
=A\Delta(p^*S+q^*S')=0.
\tag{10}
\]

Thus all of (6), including numerical dimension two, holds after the flip. No effectivity assertion about \(-S'|_{S'}\) enters this calculation.

## Finite root configuration

The rational subspace of \(\operatorname{NS}(T)_{\mathbb R}\) spanned by \(\operatorname{NS}(T)_{\mathbb Q}\cap f^\perp\) is negative definite. The Hodge index theorem first makes its form negative semidefinite, with possible radical contained in \(\mathbb Rf\). If the rational subspace had nonzero radical, its rational Gram matrix would have a nonzero rational kernel vector, putting a rational vector on \(\mathbb Rf\), contrary to irrationality.

Every irreducible curve \(\Gamma\) with \(f\Gamma=0\) consequently has \(\Gamma^2=-2\), by adjunction on the K3 surface. There are only finitely many such curves: their integral classes have square \(-2\) in a negative definite lattice, and each negative-square irreducible class has at most one effective representative. Their intersection graph is a disjoint union of finite ADE configurations.

This is a rank-independent finiteness statement on the fixed surface. It does not bound ambient Picard rank or identify every divisor class perpendicular to \(D^2\) with the anticanonical class.

## Normal update

Write \(n'=\sigma'^*(S'|_{S'})\) on the same K3 surface \(T\). In the divisorial case, restricting (4) and pulling back to \(T\) gives

\[
n'=n+aB_T,
\qquad B_T\ge0,
\qquad fB_T=0,
\tag{11}
\]

where \(B_T\) is the rational total transform of \(E|_S\). Thus

\[
R'=-n'=R-aB_T.
\tag{12}
\]

The subtraction in (12) is the precise point at which effectivity can be lost. For a smooth source, the [single-step note](k3-irrational-boundary-divisorial-step.md) proves preservation for a point center, and for a curve center \(C\subset X'\) whenever \((-K_{X'})C\ge0\). Its exact coefficient criterion also allows some negative-degree cases. Those conclusions do not by themselves classify terminal-source divisorial contractions.

There is an analogous monotonicity in the flipping case. On the common resolution, the usual discrepancy comparison for a \(K\)-negative flip gives

\[
F=p^*K_X-q^*K_{X'}\ge0,
\qquad q^*S'-p^*S=F.
\tag{13}
\]

One can see the sign directly from the negativity lemma: the difference is \(q\)-exceptional, and its negative is \(q\)-nef because \(K_X\) is negative over the flipping contraction. Take \(W\) to be a log resolution so that the strict transform \(S_W\) is smooth. Restrict (13) to \(S_W\) and push forward by its morphism \(r:S_W\to T\). Since \(F\) does not contain \(S_W\), this proves

\[
n'-n=r_*(F|_{S_W})\ge0.
\tag{14}
\]

The right side is perpendicular to \(f\), by the transported identities. It is therefore supported on the finite root configuration above. Equations (11) and (14) give monotonicity of the normal class, but subtract an effective class from its negative. They do not imply that \(R'\) is pseudoeffective.

## Conditional next ray

Suppose at one terminal stage that \(R=-n\) is pseudoeffective and nonzero. Its rational surface Zariski decomposition is \(R=P+N\), with \(P\) nef and \(N\) effective. Because \(fR=0\), one has \(fP=fN=0\). Two orthogonal nef classes on a surface, one of them nonzero and isotropic, are proportional. Since \(P\) is rational and \(f\) has irrational ray, \(P=0\). Hence \(R\equiv N\), where \(N\ne0\) is an effective rational divisor supported on the finite root configuration. For rationality of the Zariski decomposition, see [Fujita, *Zariski decomposition and canonical rings of elliptic threefolds*, Remark 1.20](https://www.jstage.jst.go.jp/article/jmath1948/38/1/38_1_19/_pdf#page=7).

Negative definiteness gives a component \(\Gamma\) with \(N\Gamma<0\). It cannot be exceptional for \(\sigma\), since the pullback class \(n\) has degree zero on such a curve. For \(C=\sigma(\Gamma)\subset S\subset X\), projection therefore gives

\[
DC=0,
\qquad K_XC=N\Gamma<0.
\tag{15}
\]

The cone theorem yields a \(K_X\)-negative extremal ray inside \(D^\perp\). For clarity, choose an ample class \(H\) and \(\varepsilon>0\) with \((K_X+\varepsilon H)C<0\), and use the finite cone decomposition for this perturbed class. Nefness of \(D\) forces every component occurring in the decomposition of \([C]\) to lie in \(D^\perp\), and at least one negative extremal component occurs.

This provides a next ray conditional on the nonzero pseudoeffective negative normal class. It supplies no such ray when that condition has been lost.

## Fiber contraction obstruction

A \(D\)-trivial, \(K_X\)-negative extremal contraction cannot be of fiber type. If \(D=\phi^*L\) for \(\phi:X\to Z\), numerical dimension two forces \(\dim Z=2\) and \(L^2>0\). A general fiber \(F\) satisfies \(S F=-K_XF>0\). Thus \(S\to Z\) is generically finite of positive degree, and

\[
D^2S=\deg(S\to Z)L^2>0,
\tag{16}
\]

contradicting (1). This obstruction is independent of the sign of the normal class.

## Conditional local flop

There is a useful local model for the smooth curve case omitted by the sufficient sign condition. Suppose that \(X\to X'\) is the blowup of \(C\subset S'\), that the induced K3 map is an isomorphism, and that \(S'C=-1\). Then \(C\simeq\mathbb P^1\), and the normal sequence splits as

\[
N_{C/X'}\simeq\mathcal O_{\mathbb P^1}(-2)\oplus\mathcal O_{\mathbb P^1}(-1).
\tag{17}
\]

The exceptional divisor is \(\mathbb F_1\). Its negative section \(e\) is disjoint from \(S\), and \(N_{e/X}\simeq\mathcal O(-1)\oplus\mathcal O(-1)\). If a projective small flopping contraction of this curve is available, the ordinary flop changes the exceptional divisor to \(\mathbb P^2\). The K3 surface is unchanged, its intersection with that plane is a line, and adjunction makes the plane's normal bundle \(\mathcal O_{\mathbb P^2}(-2)\). These are the local data of a smooth-source type \(E5\) divisor.

The projective flopping contraction is an additional global hypothesis. The local normal bundle does not establish extremality or projectivity of such a contraction, and no subsequent global contraction of the plane is asserted here.

## Remaining boundary

The proved bridge consists of K3 persistence, numerical transport through either specified terminal birational step, a finite fixed root configuration, the exact normal update, a conditional next negative ray, and exclusion of a fiber contraction.

The missing ingredient for iteration is preservation or re-establishment of pseudoeffectivity of \(-n\), including the negative-degree curve case and terminal-source contractions. Monotonicity of \(n\) has the wrong direction to provide this automatically. Injectivity of the ambient restriction map descends through a divisorial contraction by pullback; its preservation through a general flip has not been proved here. Without that additional control, \(n=0\) is another unexcluded endpoint of this argument. These are gaps in the proposed extension, not examples showing that the desired global conclusion fails.

The separate [birational section filtration note](k3-birational-section-filtration.md) treats a mechanism for carrying effectivity information from an ample sequence. Combining it with the present bridge still requires its explicit hypotheses at every step. No claim about an arbitrary terminal MMP, its endpoint, or higher-rank deformation finiteness follows from this note alone.

## Thirty-fourth-batch continuation

The [flip restriction theorem](k3-flip-restriction-injectivity.md) proves injectivity persists through the specified flips and divisorial steps, and excludes a zero terminal normal class in the irrational-boundary setting. For a smooth bad-curve contraction, the [exceptional-surface calculation](k3-bad-curve-contraction.md) shows that only its original ruling is K-negative; the possible other boundary contraction is K-trivial and nonterminal, not a replacement flop. Point contraction preserves pseudoeffectivity of the projected normal. Curve contraction still subtracts the uncontracted center. A [fixed K3 with only two null roots](k3-finite-root-unbounded-degree.md) has unbounded polarization degree against those roots, so finite null-root support alone does not preserve bounded restriction data through that update. The independent [pseudoeffective-normal degree lemma](k3-pseudoeffective-normal-degree.md) narrows the initial first Fano to volumes two and four under its reduced-center and opposite-center assumptions; it does not repair every MMP step.
