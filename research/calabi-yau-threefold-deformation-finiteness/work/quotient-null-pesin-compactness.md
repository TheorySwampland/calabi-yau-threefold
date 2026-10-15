# Calibrated-curve compactness and a null Brody limit

Date: 2026-10-16. Status: a new compactness alternative using the actual compact residual threefold. Failure of a derivative bound for the calibrated Pesin curves produces an entire Brody curve annihilated by the full pencil and contained in its common support. The residual intersection formula excludes a surface as the Zariski closure of that limit. The remaining alternatives are an isolated common-null rational curve or a Zariski-dense null entire curve. Neither alternative is excluded here, and no open regularity patch is asserted.

## Input

Work in the one-point continuous-quotient branch on the compact projective strict Calabi–Yau threefold \(X\). Use the accepted [full pencil](quotient-null-full-pencil.md), [entire Pesin calibration](quotient-null-pesin-affine.md), and [null-divisor exclusion](quotient-null-nonvanishing.md). Choose an integral future-timelike class \(D\in W\), and put

\[
P=L(D),\qquad J=\operatorname{supp}P.
\tag{1}
\]

The current \(P\) is positive and closed with Hölder continuous local potentials. It has a globally continuous potential relative to a smooth representative of \(D\). All nonzero future pencil members have the same support \(J\). The integral class is nef and satisfies

\[
D^2=\kappa c_2(X),\qquad \kappa>0,
\qquad c_2(X)\cdot S>0
\quad\text{for every prime divisor }S.
\tag{2}
\]

For a prime divisor \(S\), nefness gives \(D^2\cdot S\ge0\). The identity in (2), together with absence of an effective \(c_2\)-null divisor in this residual branch, makes this inequality strict.

Let \(h\) be a fixed smooth Hermitian metric. A Brody curve means a nonconstant entire map \(f:\mathbf C\to X\) with globally bounded \(h\)-derivative. Compactness of \(X\) makes this definition independent of the chosen smooth metric.

## One normalization for every Pesin curve

The entire calibration theorem says that the pullback of each pencil member along every selected typical stable or unstable curve is a constant multiple of Euclidean area. Since \(D\) is timelike, its multiple is strictly positive. Rescaling the entire parameter therefore gives

\[
\gamma^*P=dA,
\qquad
\gamma^*L(M)=q_\gamma(M)dA,
\tag{3}
\]

where \(q_\gamma\) is a linear functional on the fixed three-dimensional source. Let \(\mathcal F\) comprise these maps and all their translations and unitary reparametrizations. All loxodromic elements can be included on the common full-measure set supplied by countability. No ergodic component is selected.

For every fixed \(M\), positivity of the full source cone gives a constant \(C_M\) such that

\[
-C_M P\le L(M)\le C_M P.
\tag{4}
\]

Indeed, in the symmetric-matrix coordinates, \(D\) is positive definite, so \(C_MD\pm M\) are positive semidefinite for sufficiently large \(C_M\). Consequently \(|q_\gamma(M)|\le C_M\), uniformly over \(\mathcal F\).

Every map in \(\mathcal F\) has image in \(J\). If \(\gamma(z_0)\notin J\), a small parameter neighborhood maps into an open set where \(P=0\). Its pullback then vanishes there, contrary to (3).

The common-null condition

\[
f^*P=0
\tag{5}
\]

does not depend on the timelike choice in (1). Equation (4) implies that it is equivalent to \(f^*L(M)=0\) for every source vector \(M\). Pullbacks here are defined by continuous local potentials. In particular, they are defined even when the image lies in an exceptional set for the ambient coefficient densities; no restriction of an almost-everywhere density to a prescribed curve is used.

## Derivative escape produces a null entire curve

**Theorem.** If the derivatives of \(\mathcal F\) are not uniformly bounded, there is a Brody curve \(f:\mathbf C\to X\) such that

\[
\boxed{
f(\mathbf C)\subset J,
\qquad f^*L(M)=0\quad\text{for every }M.
}
\tag{6}
\]

Equivalently, absence of a nonconstant common-null Brody curve in \(J\) supplies a uniform derivative bound for this whole normalized family and hence its normality.

**Proof.** Translation invariance of \(\mathcal F\) gives a sequence \(\gamma_n\) with

\[
\|\gamma_n'(0)\|_h\longrightarrow\infty.
\]

Here is the affine version of the usual Brody reparametrization argument; the classical statement is recalled in [Duval, *Sur le lemme de Brody*, Introduction](https://arxiv.org/pdf/math/0701050#page=1). On the closed unit disk choose \(z_n\) maximizing

\[
(1-|z|)\|\gamma_n'(z)\|_h.
\]

Write

\[
b_n=\|\gamma_n'(z_n)\|_h,
\qquad R_n=\tfrac12(1-|z_n|)b_n.
\tag{7}
\]

Then \(b_n\to\infty\), \(R_n\to\infty\), and

\[
f_n(w)=\gamma_n(z_n+w/b_n),
\qquad |w|<R_n,
\tag{8}
\]

satisfies \(\|f_n'(0)\|_h=1\) and \(\|f_n'\|_h\le2\). To see the latter bound, on \(|z-z_n|<(1-|z_n|)/2\) the factor \(1-|z|\) is at least \((1-|z_n|)/2\), while the maximized product does not exceed its value at \(z_n\).

Compactness of \(X\), Arzelà–Ascoli, and a diagonal extraction give locally uniform convergence to an entire holomorphic map \(f\). In local holomorphic charts the convergence also holds for derivatives, so \(\|f'(0)\|_h=1\) and \(\|f'\|_h\le2\). The image is in the closed set \(J\).

By (3),

\[
f_n^*P=b_n^{-2}dA\longrightarrow0.
\tag{9}
\]

This convergence identifies the actual pullback of \(P\). On a sufficiently small parameter disk, the limiting map and all large \(f_n\) have image in one chart with a continuous plurisubharmonic potential \(u\) for \(P\). Uniform continuity gives \(u\circ f_n\to u\circ f\) locally uniformly; applying \(dd^c\) proves \(f_n^*P\to f^*P\). Hence (5) holds. Equation (4) now proves (6).

If a uniform derivative bound holds, compactness of the target makes every sequence in \(\mathcal F\) have a locally uniformly convergent subsequence. This proves the last assertion. \(\square\)

The argument does not keep a prescribed target base point: the image of \(z_n\) can move even if the original maps all pass through one point at parameter zero. It would be incorrect to conclude that a derivative blowup based at a typical point produces a null entire curve through that same point. Only containment in the common closed support is automatic.

## A big restriction excludes a null entire curve

**Lemma.** Let \(Y\) be smooth and projective, let \(A\) be a big line bundle, and suppose \(P_A\in c_1(A)\) is a positive closed current with continuous potentials. There is no Zariski-dense entire map \(f:\mathbf C\to Y\) satisfying \(f^*P_A=0\).

**Proof.** By the defining Kodaira decomposition of a big line bundle, for some \(m>0\) one has

\[
mA=H+F,
\tag{10}
\]

with \(H\) ample and \(F\) effective. Choose a smooth positive representative \(\omega_H\). Relative to \(mP_A\), the current \(\omega_H+[F]\) has a global potential \(u\) which is bounded above and is finite off \(F\): using smooth metrics, \(u\) is a logarithm of the norm of the defining section of \(F\), minus a continuous function and a smooth function. Thus

\[
mP_A+dd^cu=\omega_H+[F].
\tag{11}
\]

Zariski density says \(f(\mathbf C)\not\subset F\). Pulling back (11) gives

\[
dd^c(u\circ f)=f^*\omega_H+[f^*F]\ge f^*\omega_H.
\tag{12}
\]

The composition is a bounded-above subharmonic function on \(\mathbf C\), not identically \(-\infty\). Liouville's theorem makes it constant, so \(f^*\omega_H=0\). Positivity of \(\omega_H\) forces \(f\) to be constant, a contradiction. \(\square\)

Continuity of \(P_A\)'s potentials has two roles: it defines every pullback in (11), and it leaves the relative logarithmic potential \(u\) bounded above. No pointwise identification of a current density along \(f\) is required.

## The residual algebraic alternative

**Theorem.** Every nonconstant entire map \(f:\mathbf C\to X\) satisfying \(f^*P=0\) has one of the following Zariski closures:

* A common-null algebraic curve, which is smooth rational, isolated in its Chow component, and has finite orbit under the full automorphism group.
* All of \(X\).

In particular, a surface cannot be its Zariski closure.

**Proof.** Let \(Z\) be the Zariski closure. If \(Z\) is a prime divisor, resolve it by \(\pi:\widetilde Z\to Z\). A nonconstant entire map with dense image in \(Z\) lifts holomorphically to \(\widetilde Z\): realize a projective resolution by successive blowups, and use that every nonzero ideal pulled back to a smooth curve is locally principal. The lifted image remains Zariski dense.

The line bundle \(\pi^*(D|_Z)\) is nef and

\[
\bigl(\pi^*(D|_Z)\bigr)^2
=D^2\cdot Z
=\kappa c_2(X)\cdot Z>0.
\tag{13}
\]

A nef line bundle of positive square on a smooth projective surface is big. The current \(\pi^*(P|_Z)\), defined by its continuous local potentials, represents this class and pulls back to zero along the lift. The preceding lemma is a contradiction.

If \(Z\) is an irreducible curve, lift to its normalization. A positive degree for \(D|_Z\) would make this restriction ample and hence big; the same lemma again gives a contradiction. Nefness therefore gives \(D\cdot Z=0\). The [common-null curve theorem](quotient-null-curve.md) identifies such a curve as smooth rational, proves its Chow isolation, and proves its finite full-automorphism orbit. A zero-dimensional closure would make \(f\) constant. The remaining possibility is \(Z=X\). \(\square\)

Applied to (6), this yields the global compactness alternative

\[
\boxed{
\begin{gathered}
\text{Unbounded derivatives of normalized actual Pesin curves}\\
\Longrightarrow
\text{a common-null Brody curve in }J,\\
\text{with rational-curve closure or Zariski closure }X.
\end{gathered}}
\tag{14}
\]

If the interior class \(D\) is strictly nef, the rational alternative is absent. Then any failure of normality produces a Zariski-dense common-null Brody curve in the common Green support.

Conversely, every existing common-null rational curve does carry a nonconstant common-null Brody parametrization: pullback of \(P\) to that compact curve is positive of total mass \(D\cdot C=0\), hence zero, and the usual affine parametrization of \(\mathbf P^1\) has bounded derivative in a smooth metric. This does not prove that the actual Pesin family degenerates toward it; it explains why the rational alternative cannot be erased by compactness alone.

## Exact scope

The already established finite kernel of the cohomological action excludes an infinite family of automorphisms with one fixed action on \(W\); see [group rigidity](quotient-null-group-rigidity.md#the-actual-group-has-rank-one). It does not bound derivatives along elements whose cohomological norms grow. The argument above handles such a possible escape geometrically, using compactness and continuous potentials rather than an unproved quantitative properness estimate for the automorphism group.

The algebraic exclusion uses the complete residual identity \(D^2=\kappa c_2(X)\) and the absence of effective \(c_2\)-null divisors. Finite fundamental group alone would not give (13). These global restrictions are why a two-dimensional algebraic escape locus is unavailable in the actual residual setting.

There is presently no argument excluding a Zariski-dense entire map annihilated by \(P\). Also, even a normal calibrated family can have limits with ramification, and normality alone does not identify a holomorphic center distribution or produce full uniformly laminar boxes. Thus (14) supplies a precise new global obstruction to center control, not a proof of an open regularity patch or of algebraicity of the measured center.
