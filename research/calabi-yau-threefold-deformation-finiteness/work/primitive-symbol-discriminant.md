# The forced singularity of a full-rank defect symbol

Date: 2026-10-13. Status: a new nonemptiness theorem and exact degeneracy count for the full-rank symbols remaining after [rank-two-symbol-exclusion.md](rank-two-symbol-exclusion.md). No degree bound is proved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with primitive very ample \(H\),

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad c_2(X)H=12,
\qquad d=H^3,
\qquad q=h^{2,1}(X).
\]

Suppose

\[
\sigma\in H^0(X,\operatorname{Sym}^2T_X\otimes A),
\qquad c_1(A)=aH\text{ in rational cohomology},
\qquad a\ge1,
\]

is nowhere zero and has generic tensor rank three. A torsion factor in \(A\) is permitted. Let \(Z\) be the scheme where its tensor rank is at most one, defined locally by the two-by-two minors of the symmetric matrix.

Then

\[
\boxed{Z\ne\varnothing.}
\tag{1}
\]

Its localized intersection class has degree

\[
\boxed{4a^3d+48a-8+8q>0.}
\tag{2}
\]

If \(Z\) is zero-dimensional, this is its scheme-theoretic length. In particular, for the two twists remaining under everywhere-rank-nine second-jet evaluation,

| Twist | Length when \(Z\) is zero-dimensional |
| --- | --- |
| \(a=1\) | \(4d+40+8q\) |
| \(a=2\) | \(32d+88+8q\) |

The determinant divisor \(B=(\det\sigma=0)\), of numerical class \(3aH\), is necessarily singular. Under transversality to the rank-one stratum, every point of \(Z\) is an ordinary double point of \(B\), and the displayed number counts those points. Additional determinant singularities along the rank-two stratum are not excluded.

The conclusion concerns degeneration of the **tensor rank** of \(\sigma\). It does not force the second-jet evaluation rank to drop below nine: a rank-one symmetric tensor can remain nonzero.

## Relative Veronese calculation

Here is a derivation of the symmetric degeneracy class that avoids treating an expected codimension as automatic. Put \(T=T_X\), and use the convention that \(\mathbf P(E)\) parametrizes lines in \(E\). Write

\[
\pi:\mathbf P(\operatorname{Sym}^2T)\longrightarrow X,
\qquad \xi=c_1(\mathcal O_{\mathbf P(\operatorname{Sym}^2T)}(1)).
\]

The relative Veronese embedding

\[
v:\mathbf P(T)\longrightarrow\mathbf P(\operatorname{Sym}^2T)
\]

has image exactly the nonzero tensors of rank one. Its codimension is three. If \(\zeta=c_1(\mathcal O_{\mathbf P(T)}(1))\), then \(v^*\xi=2\zeta\).

Since \(c_1(T)=0\), the universal degree-three class of this image has the form

\[
[v(\mathbf P(T))]
=u\xi^3+v_2\pi^*c_2(T)\xi+v_3\pi^*c_3(T).
\tag{3}
\]

The splitting principle gives

\[
c_1(\operatorname{Sym}^2T)=0,
\qquad c_2(\operatorname{Sym}^2T)=5c_2(T),
\qquad c_3(\operatorname{Sym}^2T)=7c_3(T).
\]

The projective-bundle formula, with \(s(E)=c(E)^{-1}\), gives

\[
\pi_*\xi^5=1,\qquad
\pi_*\xi^6=0,\qquad
\pi_*\xi^7=-5c_2(T),\qquad
\pi_*\xi^8=-7c_3(T).
\]

Apply \(\pi_*\) to (3) after multiplying respectively by \(\xi^2,\xi^4,\xi^5\). The same pushforwards computed on \(\mathbf P(T)\) are

\[
4,\qquad -16c_2(T),\qquad -32c_3(T).
\]

It follows that

\[
u=4,\qquad -20+v_2=-16,\qquad -28+v_3=-32.
\]

Therefore

\[
\boxed{
[v(\mathbf P(T))]
=4\bigl(\xi^3+\pi^*c_2(T)\xi-\pi^*c_3(T)\bigr).
}
\tag{4}
\]

This is the rank-three instance of the symmetric degeneracy formula; here it has been derived directly from projective-bundle pushforwards.

## Pullback by the symbol

Because \(\sigma\) is nowhere zero, it defines a section

\[
s_\sigma:X\longrightarrow\mathbf P(\operatorname{Sym}^2T)
\]

corresponding to the line subbundle \(A^{-1}\subset\operatorname{Sym}^2T\). Hence \(s_\sigma^*\xi=c_1(A)\). Pulling back the regular-embedding class (4) gives

\[
4\bigl(c_1(A)^3+c_1(A)c_2(X)-c_3(X)\bigr).
\tag{5}
\]

The refined intersection class is supported on \(Z=s_\sigma^{-1}(v(\mathbf P(T)))\). If \(Z\) were empty, the class would be zero. But its integral is

\[
4\bigl(a^3d+12a-(2-2q)\bigr)
=4a^3d+48a-8+8q>0.
\]

This proves (1), without any assumption that the rank-one locus has its expected dimension.

If \(Z\) is zero-dimensional, the intersection has the expected codimension three. The relative Veronese embedding is a regular embedding, so its pullback to the smooth threefold is a local complete intersection of dimension zero. The refined intersection class is then the fundamental zero-cycle, and (2) is its length. If \(Z\) has a curve or divisorial component, (2) remains the degree of the localized class; it must not be read as the length or degree of that positive-dimensional scheme.

## Determinant singularity

At a point of \(Z\), the symbol has rank one rather than zero. After a local change of frame and completing the square, its matrix can be written in the form

\[
\begin{pmatrix}
u&0&0\\
0&f&g\\
0&g&h
\end{pmatrix},
\qquad u\text{ a unit}.
\tag{6}
\]

The rank-one locus is locally cut out by \(f,g,h\), while the determinant divisor has equation

\[
u(fh-g^2)=0.
\tag{7}
\]

Its differential vanishes wherever \(f=g=h=0\). Thus \(Z\) lies in the singular locus of \(B\), proving that \(B\) cannot be smooth.

If the section is transverse to the rank-one stratum at such a point, \(f,g,h\) are local coordinates on \(X\). Equation (7) is then the ordinary double point \(fh-g^2=0\). Transversality is an additional hypothesis; it has not been deduced from the jet interpretation of \(\sigma\).

## Remaining mechanism

The low-rank exclusion leaves only full-rank symbols of twist one or two when second-jet evaluation has constant rank nine. The present calculation shows that their determinant divisors cannot be smooth and, under expected codimension, must contain a number of rank-one degenerations growing linearly with \(d\).

No upper bound on that degeneracy count has been proved. The calculation is therefore a restriction on the geometry of a hypothetical symbol, not a contradiction. A rank-one degeneration point also supplies no local contradiction to second-jet rank nine: the principal symbol remains a nonzero quadratic, so the prolonged scalar differential equation still has the expected principal-symbol rank there. The new global differential relations in [primitive-prolongation-obstruction.md](primitive-prolongation-obstruction.md) must supply information beyond this degeneracy class if they are to bound the degree.
