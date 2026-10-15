# Restriction injectivity through an anticanonical flip

Date: 2026-10-16.

The restriction map to the anticanonical K3 surface remains injective after a \(K\)-negative flip. The reason is that every flipped curve lies in the effective anticanonical divisor on the target. This removes the restriction-injectivity and zero-normal endpoint gaps left open in [the terminal transport note](k3-irrational-boundary-mmp-transport.md). Preservation of pseudoeffectivity of the negative normal class remains a separate question.

## Setup

Let

\[
X\xrightarrow{\pi}Z\xleftarrow{\pi^+}X^+
\tag{1}
\]

be a projective extremal \(K_X\)-negative flipping contraction and its flip. Assume that \(X\) is \(\mathbb Q\)-factorial and terminal. The target \(X^+\) is again \(\mathbb Q\)-factorial and terminal. Let \(S\subset X\) be a prime effective divisor with \(K_X+S\sim0\), and let \(S^+\) be its strict transform. Assume that both divisors are normal. Then \(S^+\sim-K_{X^+}\).

Take a smooth projective surface \(T\) resolving the induced birational map \(S\dashrightarrow S^+\), with morphisms \(\sigma:T\to S\) and \(\sigma^+:T\to S^+\). Define

\[
r:N^1(X)_{\mathbb R}\longrightarrow N^1(T)_{\mathbb R},
\quad H\longmapsto\sigma^*(H|_S),
\]

\[
r^+:N^1(X^+)_{\mathbb R}\longrightarrow N^1(T)_{\mathbb R},
\quad H^+\longmapsto(\sigma^+)^*(H^+|_{S^+}).
\tag{2}
\]

Changing the common resolution does not change either kernel. A K3 hypothesis or a distinguished nef class is unnecessary for the kernel statement.

We use the standard numerical descent for an extremal contraction and preservation of Picard number under a flip. These follow from the contraction theorem and [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, §3.7, Proposition 3.37](https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/cone-theorems/709F6311379EA9A5E6EAF73AD4B7FB09). In particular,

\[
\rho(X^+)=\rho(X)=\rho(Z)+1.
\tag{3}
\]

All arguments below concern numerical real Cartier classes; no assertion that an arbitrary real class is an actual line bundle is needed.

## Numerical descent on the flipped side

Choose any curve \(C^+\) contracted by \(\pi^+\). The pullback image \((\pi^+)^*N^1(Z)_{\mathbb R}\) is contained in the hyperplane of classes with zero intersection against \(C^+\). By (3) it has codimension one. Intersection against \(C^+\) is a nonzero functional, since an ample class on \(X^+\) has positive degree there. Therefore

\[
(\pi^+)^*N^1(Z)_{\mathbb R}
=\{H^+:H^+C^+=0\}.
\tag{4}
\]

This dimension argument supplies the required descent on the side where \(K_{X^+}\) is relatively ample. It does not apply a \(K\)-negative base-point-free theorem on that side.

## Kernel statement

**Proposition.** Under the identification of the two pullback copies of \(N^1(Z)_{\mathbb R}\), one has

\[
\ker r^+
\simeq
\ker r\cap\pi^*N^1(Z)_{\mathbb R}.
\tag{5}
\]

Consequently,

\[
\dim\ker r^+\le\dim\ker r,
\qquad
r\text{ injective }\Longrightarrow r^+\text{ injective}.
\tag{6}
\]

**Proof.** For every curve \(C^+\) contracted by \(\pi^+\), relative ampleness of \(K_{X^+}\) gives

\[
S^+C^+=-K_{X^+}C^+<0.
\tag{7}
\]

An effective rational Cartier divisor has nonnegative intersection with any curve not contained in its support. Thus every such \(C^+\) is contained in \(S^+\).

Take \(H^+\in\ker r^+\). Pullback of numerical divisor classes by a resolution of a normal surface is injective, so \(H^+|_{S^+}\) is numerically trivial. Equation (7) then implies \(H^+C^+=0\), and (4) gives a unique \(G\in N^1(Z)_{\mathbb R}\) with \(H^+=(\pi^+)^*G\).

Set \(H=\pi^*G\). The two morphisms \(T\to Z\) induced by \(S\to Z\) and \(S^+\to Z\) agree on a dense open set and hence everywhere. Consequently,

\[
r(H)=r^+(H^+)=0.
\tag{8}
\]

This gives the injection from the left side of (5) to the right. Conversely, if \(H=\pi^*G\in\ker r\), the same equality shows that \((\pi^+)^*G\in\ker r^+\). This proves (5). Since \(\pi^*N^1(Z)_{\mathbb R}\) is a hyperplane, the kernel dimension decreases by either zero or one. \(\square\)

The argument is directed: it uses negativity of \(S^+\) on the flipped curves. It makes no analogous claim for an arbitrary birational map or for an arbitrary effective divisor.

## Divisorial compatibility

For a divisorial contraction \(\phi:X\to X'\) that does not contract \(S\), let \(S'=\phi(S)\). Pullback and restriction commute on a common resolution of \(S\to S'\). Thus

\[
\phi^*(\ker r')
=\ker r\cap\phi^*N^1(X')_{\mathbb R}.
\tag{9}
\]

In particular, injectivity also passes through this step. The [terminal transport note](k3-irrational-boundary-mmp-transport.md) shows that a prime anticanonical divisor in the stated terminal setup cannot itself be contracted by a \(K\)-negative divisorial contraction. Combining (5) and (9), initial injectivity persists through every specified finite sequence of the terminal divisorial contractions and flips considered there.

## Nonzero normal class

Now impose the K3 boundary setup of that note. Thus the minimal resolutions are identified with one smooth K3 surface \(T\), a nef class \(D_i\) restricts to a fixed nonzero irrational isotropic class \(f\), and the normal class is

\[
n_i=\sigma_i^*(S_i|_{S_i}),
\qquad fn_i=0.
\tag{10}
\]

Suppose the initial ambient restriction map is injective. The proposition and (9) make every subsequent restriction map injective. Since \(S_i\) remains a nonzero effective divisor, its numerical class is nonzero: for any ample \(A_i\), one has \(A_i^2S_i>0\). Hence

\[
n_i\ne0.
\tag{11}
\]

The class \(n_i\) is rational. The Hodge index theorem on \(T\), together with irrationality of the ray of \(f\), therefore gives

\[
n_i^2<0.
\tag{12}
\]

Thus a zero-normal endpoint is impossible in this setup, including after flips. At any stage where \(-n_i\) is pseudoeffective, it is automatically nonzero; the conditional ray argument in the transport note then supplies another \(D_i\)-trivial, \(K_{X_i}\)-negative extremal ray, and its fiber-type obstruction forces the next contraction to be birational.

This conclusion still depends on pseudoeffectivity at that stage. The normal updates add effective root cycles to \(n_i\), so they may subtract needed coefficients from \(-n_i\). The present proposition does not settle that coefficient problem or assert a complete iteration.
