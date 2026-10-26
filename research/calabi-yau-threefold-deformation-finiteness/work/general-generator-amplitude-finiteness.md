# Generator complexity and finite partner sublevel

Date: 2026-10-27. Status: a finite-sublevel theorem for actual smooth projective Fourier–Mukai partners using only one vector-bundle generator. The new amplitude argument removes the stability assumptions from this conclusion. The deductions await independent mathematical review. No uniform upper bound on the height is proved.

## Setting and result

Let \(X\) be a smooth connected projective complex variety of dimension \(n\ge1\), and let \(G\) be a vector bundle that classically generates \(D^b(X)\). Put

\[
q_G(E)=\sum_{j\in\mathbf Z}\dim\operatorname{Ext}^j_X(G,E).
\tag{1}
\]

For a smooth connected projective Fourier–Mukai partner \(Y\), define

\[
B_G(Y)=
\min_{\Phi:D^b(Y)\xrightarrow{\sim}D^b(X)}
\max_{y\in Y}q_G\bigl(\Phi(\mathcal O_y)\bigr).
\tag{2}
\]

This is the same integer height as in the [fixed-generator comparison](general-birational-family-mass-control.md#a-discrete-height-from-an-inverse-image-bundle). Equivalently, if \(F_\Phi=\Phi^{-1}G\), its inner quantity is

\[
\max_{y\in Y}\sum_j
\dim H^j\bigl(Li_y^*F_\Phi^\vee\bigr).
\tag{3}
\]

**Theorem.** For every integer \(B\ge1\),

\[
\boxed{
\#\{Y/\!\simeq:B_G(Y)\le B\}<\infty.
}
\tag{4}
\]

No Bridgeland stability condition, support property, mass–Hom estimate, or Calabi–Yau hypothesis is needed. The conclusion counts actual isomorphism classes, including distinct smooth models in one birational class.

The new step is a bound on cohomological amplitude from total generator complexity and indecomposability. The rest uses the established moduli theorem and the [finite proper-open lemma](general-whole-family-mass-bound.md#a-finite-proper-open-lemma).

## A finite diagonal construction bounds cohomology count

For a nonzero bounded complex \(E\), write

\[
\ell(E)=\#\{i:\mathcal H^i(E)\ne0\},
\qquad
\operatorname{amp}(E)=
\max\{i:\mathcal H^i(E)\ne0\}
-\min\{i:\mathcal H^i(E)\ne0\}.
\tag{5}
\]

Set \(\ell(0)=0\). For a triangle \(A\to B\to C\to A[1]\), its long exact cohomology sequence gives

\[
\ell(C)\le\ell(A)+\ell(B).
\tag{6}
\]

Indeed, the cohomological support of \(C\) is contained in the union of that of \(B\) and a translate by \(-1\) of that of \(A\). A shift preserves \(\ell\), a finite direct sum is subadditive for \(\ell\), and a direct summand cannot have larger \(\ell\).

The vector bundle

\[
P=G^\vee\boxtimes G
\]

is a compact generator on \(X\times X\). Here duality preserves classical generation, and the external-product assertion is [Bondal–Van den Bergh, arXiv:math/0204218v2, Lemma 3.4.1](https://arxiv.org/pdf/math/0204218v2#page=15). Their Theorem 2.1.2 puts the perfect diagonal \(\mathcal O_\Delta\) in the thick closure of \(P\).

Fix one finite construction of \(\mathcal O_\Delta\) from shifts, finite sums, cones and direct summands of \(P\). Expand repeated uses into a finite expression and let \(N\ge1\) be its number of occurrences of \(P\). This integer depends only on the chosen construction and \((X,G)\).

Apply the integral-transform functor with these kernels to \(E\). The diagonal returns \(E\), while one occurrence of \(P\) returns

\[
G\otimes_{\mathbf C}\operatorname{RHom}_X(G,E).
\tag{7}
\]

Since a bounded complex of vector spaces splits into its cohomology and \(G\) is a vector bundle, (7) has at most \(q_G(E)\) nonzero cohomological degrees. Applying (6) through the fixed construction proves

\[
\boxed{\ell(E)\le Nq_G(E).}
\tag{8}
\]

This counts nonzero cohomology sheaves; it does not bound their ranks. Cancellation in the hypercohomology of \(G^\vee\otimes E\) does not invalidate (8), because the proof reconstructs \(E\) from its actual total generator Hom complex.

## An indecomposable complex has no large cohomology gap

**Lemma.** If \(E\ne0\) is indecomposable, consecutive nonzero cohomological degrees differ by at most \(n-1\). In particular,

\[
\boxed{
\operatorname{amp}(E)
\le(n-1)(\ell(E)-1)
\le(n-1)(Nq_G(E)-1).
}
\tag{9}
\]

For \(n=1\), the first assertion means that there can be only one nonzero cohomology sheaf.

**Proof.** Suppose \(a<b\) are consecutive nonzero cohomological degrees and \(b-a\ge n\). The truncation triangle is

\[
A=\tau_{\le a}E\longrightarrow E\longrightarrow
D=\tau_{\ge b}E\longrightarrow A[1].
\tag{10}
\]

Its end terms are nonzero. Serre duality on the smooth projective \(n\)-fold gives

\[
\operatorname{Hom}(D,A[1])^*
\simeq
\operatorname{Hom}\bigl(A,D\otimes\omega_X[n-1]\bigr).
\tag{11}
\]

The first argument on the right lies in \(D^{\le a}\), while the second lies in \(D^{\ge b-n+1}\subset D^{\ge a+1}\). Standard truncation orthogonality makes (11) zero. Thus (10) splits, contradicting indecomposability. Summing the allowed consecutive gaps gives (9). \(\square\)

Because \(G\) is locally free, if \(E\) has cohomology in \([u,v]\), then

\[
\operatorname{RHom}_X(G,E)
\text{ has cohomology only in }[u,v+n].
\]

Consequently every nonzero indecomposable \(E\) with \(q_G(E)\le B\) satisfies

\[
\boxed{
\operatorname{width}\operatorname{RHom}_X(G,E)
\le J_B:=(n-1)(NB-1)+n.
}
\tag{12}
\]

For the threefold problem, \(J_B=2NB+1\). Neither numerical K-theory nor an HN filtration enters this estimate.

## One shift for a complete point family

Let \(\Phi\) have perfect kernel \(\mathcal P\) on \(X\times Y\), and suppose

\[
q_G(E_y)\le B\quad\text{for all }y,
\qquad E_y=\Phi(\mathcal O_y).
\tag{13}
\]

Each \(E_y\) is simple and therefore indecomposable. The complex

\[
\mathcal Q=
Rp_{Y*}\bigl(p_X^*G^\vee\otimes\mathcal P\bigr)
\tag{14}
\]

is perfect on \(Y\), and its derived fiber at \(y\) is \(\operatorname{RHom}_X(G,E_y)\). Smooth connected \(Y\) is irreducible. Choose a degree \(j_0\) in which the generic fiber of (14) has nonzero cohomology. Such a degree exists because \(G\) is a generator.

Upper semicontinuity of perfect-fiber cohomology implies

\[
\dim H^{j_0}(Li_y^*\mathcal Q)
\ge\dim H^{j_0}(\mathcal Q_\eta)>0
\quad\text{for every }y\in Y.
\tag{15}
\]

Combining (12) and (15) puts every fiber's nonzero degrees in

\[
[j_0-J_B,j_0+J_B].
\tag{16}
\]

Replace the entire equivalence by \(\Phi[j_0]\). In the resulting family all generator Ext groups vanish outside \([-J_B,J_B]\), and each has dimension at most \(B\). This is one common shift, chosen from the generic member; no pointwise shift is used.

## Finite moduli and actual partner finiteness

Define the finitely supported bound

\[
\nu(j)=
\begin{cases}
B,&-J_B\le j\le J_B,\\
0,&\text{otherwise}.
\end{cases}
\tag{17}
\]

[Toën–Vaquié, *Moduli of objects in dg-categories*, published 2007 version, Proposition 3.20 and Corollary 3.31](https://www.numdam.org/item/10.1016/j.ansens.2007.05.001.pdf#page=48) give a finite-type open part of perfect-complex moduli from these generator Ext bounds. Restrict to simple objects with no negative self-Ext and remove scalar automorphisms. Their Corollary 3.22 gives a finite-type algebraic space \(\mathcal M_B\). It contains every fiber of every family normalized above.

The point family of an equivalence gives an open immersion

\[
Y\lhook\joinrel\longrightarrow\mathcal M_{\mathrm{simp}}(X).
\tag{18}
\]

Indeed, the locus of flat length-one sheaves is \(Y\times B\mathbf G_m\), an open substack of the simple universally gluable perfect-complex stack on \(Y\). The Fourier–Mukai equivalence transports that open substack to \(X\), and removal of scalar automorphisms gives (18). All its closed points lie in the open \(\mathcal M_B\), so the entire map factors through \(\mathcal M_B\).

Its image is a proper open subspace isomorphic to the original \(Y\). By the [finite proper-open lemma](general-whole-family-mass-bound.md#a-finite-proper-open-lemma), a finite-type algebraic space has only finitely many such open subspaces. This proves (4), even when the simple-object space is nonseparated.

The moduli and generator results cited here are established sources. Estimates (8)–(12), their common-shift application, and the resulting removal of the stability hypothesis are the deductions made here. No claim is made that the cited sources state (4) in this form.

## Attainment and the remaining uniform bound

For a fixed equivalence, (3) has bounded nonnegative integral values because \(F_\Phi\) is perfect and \(Y\) is quasicompact. These values are nonzero because \(G\) generates. Their maximum exists. The nonempty set of these maxima over equivalences has a least positive integer, so both extrema in (2) are attained.

It follows unconditionally that

\[
\boxed{
\begin{gathered}
\text{finitely many smooth projective partners of }X\text{ up to isomorphism}\\
\Longleftrightarrow
\sup_{Y\sim_{\mathrm{FM}}X}B_G(Y)<\infty.
\end{gathered}
}
\tag{19}
\]

The same equivalence holds after restricting to the smooth projective models in a fixed Calabi–Yau threefold birational class. Threefold flop equivalences place those models in one Fourier–Mukai class. The finite values of (2) prove the forward implication; (4) proves the reverse.

Where a stability condition satisfying the earlier mass–Hom hypotheses exists, the comparison with whole-family mass remains valid. Those hypotheses are no longer needed for (4) or (19).

No uniform upper bound in (19) has been obtained. The constant \(N\) belongs to a fixed \((X,G)\), and the integer \(B_G(Y)\) remains optimized over equivalences of the whole point family. Neither fixed generic rank nor a bound for a single point bounds it. The [locally free selector obstruction](general-locally-free-selector-obstruction.md) also shows that, for a suitable fixed generator, zero odd-Ext cost cannot occur on a distinct birational model. The universal primitive-volume problem and the required nonzero uniform complexity bound remain unresolved.

For strict Calabi–Yau threefolds, the [relative generator theorem](general-relative-generator-finiteness.md) extends this method to a source varying in a fixed finite-type smooth projective family. A uniform height bound then gives finitely many classes for the exact smooth projective deformation relation. The extension uses a uniform relative diagonal construction and algebraic deformation of the entire Fourier–Mukai kernel; it does not assert actual partner isomorphism finiteness as the source varies.
