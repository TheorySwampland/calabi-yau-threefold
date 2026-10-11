# Calabi–Yau cap with a holomorphic quotient collar

Status: a complete local argument from the explicitly stated collar hypothesis, using projective compactification, Hartogs extension and the three-dimensional McKay correspondence. This is a progress note, not an independent review of the global metric argument. All Betti numbers below use rational coefficients.

## Statement

Let \(N\) be a smooth complex threefold, with a Kähler form \(\omega\). Let \(W\subset N\) be a compact connected smooth domain with connected boundary. Suppose:

* There are numbers \(0<a<\rho<b\), a finite group \(\Gamma\subset U(3)\) acting freely on \(\mathbb C^3\setminus\{0\}\), and a biholomorphism

    \[
    F:A(a,b)/\Gamma\longrightarrow U\subset N,
    \qquad A(a,b)=\{a<|z|<b\},
    \]

    onto a neighborhood of \(\partial W\), such that

    \[
    \partial W=F(\{|z|=\rho\}/\Gamma),
    \qquad
    U\cap W=F(\{a<|z|\leq\rho\}/\Gamma).
    \tag{1}
    \]

* The canonical bundle is holomorphically trivial on a neighborhood of \(W\).

The side condition in (1) specifies that \(W\) is on the bounded, radially inner side of the collar. It is part of the hypothesis.

Then there is a smooth complete ALE Kähler threefold \(M\), containing \(W\) and biholomorphic to a projective crepant resolution of \(\mathbb C^3/\Gamma\), such that \(W\hookrightarrow M\) is a homotopy equivalence. Moreover \(\Gamma\subset SU(3)\). If \(k(\Gamma)\) denotes the number of conjugacy classes, then

\[
b_1(W)=b_3(W)=b_5(W)=0,
\qquad
b_2(W)=b_4(W)=\frac{k(\Gamma)-1}{2}
\leq\frac{|\Gamma|-1}{2}.
\tag{2}
\]

In particular the weaker bounds \(b_2(W)\leq |\Gamma|-1\) and \(b_3(W)=0\) hold. No metric closeness to the flat metric is required in this statement. A global application must separately produce the exact biholomorphism \(F\) and the side condition (1).

## Annulus potential

Use \(dd^c=i\partial\bar\partial\). A smooth real closed \((1,1)\)-form on a standard annulus in \(\mathbb C^n\), \(n\geq3\), has a smooth real \(dd^c\)-potential on every slightly smaller annulus. If the form is invariant under a finite unitary group, the potential can be chosen invariant.

Here is a proof with the buffer made explicit. Choose concentric annuli

\[
\overline{A_2}\subset A_1,
\qquad
\overline{A_1}\subset A_0,
\]

on which the given form \(\eta\) is defined. Since \(A_0\) retracts onto \(S^{2n-1}\), \(H^2(A_0,\mathbb R)=0\). Hence \(\eta=d\alpha\) for a smooth real one-form \(\alpha\) on \(A_0\). The \((0,2)\)-part of this identity gives \(\bar\partial\alpha^{0,1}=0\).

The annulus \(A_1\) has vanishing \(L^2\) Dolbeault cohomology in degree \((0,1)\) when \(n\geq3\). This is the round-ball special case of Chakrabarti–Harrington, Theorem 2.4, in [A modified Morrey–Kohn–Hörmander identity and applications](https://arxiv.org/pdf/1811.03715). The form \(\alpha^{0,1}|_{A_1}\) is \(L^2\), because \(\alpha\) is smooth on a neighborhood of \(\overline{A_1}\). Thus there is an \(L^2\) function \(f\) with \(\bar\partial f=\alpha^{0,1}\). Interior elliptic regularity for the scalar \(\bar\partial\)-operator makes \(f\) smooth on \(A_1\).

Because \(\alpha\) is real,

\[
\eta
=\partial\bar\partial f+\bar\partial\partial\bar f
=i\partial\bar\partial(2\operatorname{Im}f).
\]

Therefore \(\phi=2\operatorname{Im}f\) is the desired potential; restrict it to \(A_2\) when smoothness on a closed annular slab is needed. Averaging \(\phi\) over \(\Gamma\) preserves \(dd^c\phi=\eta\), so it descends to the quotient. Apply this to \(F^*\omega\).

This argument uses \(n\geq3\) exactly at the \((0,1)\)-vanishing step. It does not assume that an annulus is Stein.

## Complex extension

Retain the open complex manifold

\[
U_W=\operatorname{int}W\cup U
\]

and glue it to the standard exterior \(\{|z|>a\}/\Gamma\) along \(U\simeq A(a,b)/\Gamma\), using \(F\). The result is a complex manifold \(M\). The gluing is Hausdorff: at the lower radial endpoint only the cap chart is present, while at the upper radial endpoint only the exterior chart is present. Equivalently, choose any sphere strictly inside the collar and attach its outward cylinder using the given buffered complex chart.

By (1), as a smooth manifold \(M\) is \(W\) with the product collar

\[
(S^5/\Gamma)\times[\rho,\infty)
\]

attached along its boundary. Radially retracting that collar gives a strong deformation retraction \(M\to W\). In particular \(M\) is connected and has exactly one end.

Shrink the original collar if necessary so that it remains in the neighborhood where \(K_N\) is trivial; there is still room both inside and outside \(\partial W\). The construction only needs this smaller collar.

## Kähler extension

Choose radii

\[
\rho<r_1<r_2<b
\]

with closed neighborhoods contained in an annulus carrying the potential \(\phi\) obtained above. Since \(\omega=dd^c\phi>0\), \(\phi\) is strictly plurisubharmonic there.

Fix \(\delta>0\). Choose \(C>0\) so large that

\[
C(r_2^2-r_1^2)
>
\max_{|z|=r_2}\phi-
\min_{|z|=r_1}\phi+4\delta.
\]

Then choose a constant \(A\) so that, with \(q(z)=C|z|^2+A\),

\[
q<\phi-2\delta\quad\text{on }|z|=r_1,
\qquad
q>\phi+2\delta\quad\text{on }|z|=r_2.
\tag{3}
\]

The inequalities persist on small open shells around those spheres. Let \(\chi_\delta:\mathbb R\to\mathbb R\) be smooth and convex, with \(|\chi_\delta'|\leq1\), and \(\chi_\delta(t)=|t|\) for \(|t|\geq\delta\). Define

\[
\operatorname{Max}_\delta(u,v)
=\frac{u+v+\chi_\delta(u-v)}2.
\]

The Levi form of this expression is the sum of

\[
\frac{1+\chi_\delta'(u-v)}2\,dd^cu,
\qquad
\frac{1-\chi_\delta'(u-v)}2\,dd^cv,
\]

and a nonnegative rank-one form. The first two coefficients are nonnegative and add to one. Consequently the regularized maximum of two strictly plurisubharmonic functions is strictly plurisubharmonic.

Put \(\psi=\operatorname{Max}_\delta(\phi,q)\) on the intervening annulus. By (3), \(\psi=\phi\) near the inner sphere and \(\psi=q\) near the outer sphere. Define a form on \(M\) by

\[
\widetilde\omega=
\begin{cases}
\omega,&\text{on the cap and up to the inner shell},\\
dd^c\psi,&\text{between the two shells},\\
C\,dd^c|z|^2,&\text{outside the outer shell}.
\end{cases}
\tag{4}
\]

The exact equalities near the interfaces make (4) a smooth closed positive form. It equals the original Kähler form on a neighborhood of \(W\). The resulting metric is complete because it is exactly a positive constant multiple of the Euclidean quotient metric outside a compact set. A constant rescaling of the exterior coordinates puts it in the standard ALE normalization; the group representation is unchanged. Thus \(M\) satisfies the ALE Kähler hypothesis with every positive decay rate.

Uniform estimates for \(C,A,\phi\), or for the transition metric, are unnecessary for this qualitative topological conclusion.

## Determinant

Let \(\Omega\) be the nowhere-vanishing holomorphic three-form on a neighborhood of \(W\). Pull it back to the covering annulus:

\[
F^*\Omega=f(z)\,dz_1\wedge dz_2\wedge dz_3.
\]

Here \(f\) is holomorphic and nowhere zero. Hartogs extension extends both \(f\) and \(1/f\) across the missing inner ball. Their product remains one by analytic continuation, so the extension satisfies \(f(0)\neq0\). Invariance of the pulled-back form gives

\[
f(\gamma z)\det\gamma=f(z).
\]

This identity extends across the ball; evaluating at zero gives \(\det\gamma=1\) for every \(\gamma\in\Gamma\). Thus \(\Gamma\subset SU(3)\).

This argument extends the ratio inward across a ball. It neither asserts nor needs an extension of that ratio toward infinity.

## Projective contraction

The exact complex structure at infinity allows a direct identification of the affine base. Only the compactification and contraction part of the ALE classification is needed here.

Extend the \(\Gamma\)-action to \(\mathbb P^3\) by

\[
[z_0:z]\longmapsto[z_0:\gamma z],
\]

and put \(\overline Z=\mathbb P^3/\Gamma\), with divisor \(D_\infty=\{z_0=0\}/\Gamma\). Glue the standard neighborhood of \(D_\infty\) to the exact exterior of \(M\). This gives the divisorial compactification \(X=M\cup D\) appearing in Hein–Răsdeaconu–Şuvaina, [On the classification of ALE Kähler manifolds](https://arxiv.org/pdf/1610.05239), Theorem 2.2. In our exact setting its neighborhood of \(D\) is the specified neighborhood in \(\overline Z\).

Their Proposition 2.11 makes \(X\) projective. Proposition 2.12 constructs a birational morphism

\[
\varphi:X\longrightarrow X'
\]

using a sufficiently divisible multiple of \(D\), where \(X'\) is normal, \(\varphi\) is an isomorphism near \(D\), and \(D'=\varphi(D)\) is ample and \(\mathbb Q\)-Cartier. Including the section whose zero set is \(D\) in the defining linear system shows that \(\varphi^{-1}(D')=D\) set-theoretically. Hence

\[
Y=X'\setminus D'
\]

is a normal affine threefold, and \(q=\varphi|_M:M\to Y\) is a projective birational morphism that is an isomorphism outside a compact set. These conclusions use Section 2 of the paper, before its deformation argument.

## Affine identification

Choose \(R\) sufficiently large that \(q\) is an isomorphism on the standard end \(\{r>R\}/\Gamma\), and that the complement of its image is a compact subset \(K\subset Y\). Thus

\[
Y\setminus K\simeq(\mathbb C^3\setminus\overline B_R)/\Gamma
\]

is connected. A normal affine variety is a normal Stein space. By Merker–Porten, [The Hartogs extension theorem on \((n-1)\)-complete complex spaces](https://arxiv.org/pdf/0704.3216), Theorem 2.2, every holomorphic function on \(Y\setminus K\) extends uniquely to \(Y\); the theorem applies because Stein spaces are \(1\)-complete.

Choose invariant polynomials \(p_1,\ldots,p_s\) generating \(\mathbb C[z_1,z_2,z_3]^\Gamma\). Their restrictions to the standard end extend to holomorphic functions on \(Y\). Every polynomial relation between them continues to hold by the identity theorem. They therefore define a holomorphic map

\[
G:Y\longrightarrow Z=\mathbb C^3/\Gamma
\]

that agrees exactly with the exterior coordinate identification.

The map \(G\) is proper: a sequence leaving every compact subset of \(Y\) eventually lies in the standard end and has \(r\to\infty\), so its image leaves every compact subset of \(Z\). Each fiber of \(G\) is compact and analytic in the Stein space \(Y\), hence is zero-dimensional. Thus \(G\) is finite. Outside a sufficiently large compact set it is an isomorphism, so it is birational. Since \(Z\) is normal, \(G\) is an isomorphism.

To make the algebraic and projective conclusion explicit, the composite \(Gq:M\to Z\) agrees with the standard coordinates near infinity. It extends across \(D\), by the identity in the fixed compactification chart, to a holomorphic map

\[
\overline\pi:X\longrightarrow\overline Z.
\]

Both spaces are projective, so the graph form of Chow's theorem makes \(\overline\pi\) algebraic. Its restriction over \(Z\) is therefore a projective algebraic birational morphism

\[
\pi:M\longrightarrow Z=\mathbb C^3/\Gamma.
\]

This proves the required resolution statement without using a splitting of a section ring, a deformation of the affine cone, or Schlessinger rigidity. As a shorter alternative, the same resolution statement is Corollary B of the arXiv version of Hein–Răsdeaconu–Şuvaina, or Corollary 2 of the [published version, IMRN 2021, pages 10957–10980](https://doi.org/10.1093/imrn/rnz376).

## Crepancy

We now work with the projective birational morphism

\[
\pi:M\longrightarrow Z=\mathbb C^3/\Gamma.
\]

Every compact positive-dimensional irreducible analytic subvariety of \(M\) lies in the interior of \(W\). Indeed, if such a subvariety met the region \(r\geq\rho\), its radial coordinate would attain its largest value there. The strictly plurisubharmonic function \(r^2\) would then have a local maximum on a positive-dimensional analytic germ, which the maximum principle forbids. In particular every compact curve contracted by \(\pi\) lies in the original cap. This also deals with exceptional fibers over smooth points, should a nonminimal resolving model initially contain them.

The canonical bundle of \(M\) is trivial near \(W\), and therefore

\[
K_M\cdot C=0
\]

for every curve contracted by \(\pi\). One may alternatively obtain this from the deformation retraction: \(c_1(K_M)|_W=0\) implies \(c_1(K_M)=0\in H^2(M,\mathbb Z)\).

As \(\Gamma\subset SU(3)\), \(K_Z\) is Cartier and trivial. Using compatible canonical divisors, write

\[
K_M=\pi^*K_Z+D,
\]

where \(D\) is \(\pi\)-exceptional. Both \(D\) and \(-D\) are \(\pi\)-nef, because \(D\cdot C=0\) for all contracted curves. The negativity lemma applied to each sign gives \(D\leq0\) and \(D\geq0\), hence \(D=0\). For the precise lemma, see Kollár–Mori, Lemma 3.39; its statement also appears as Lemma 11.60 in Kollár's author manuscript [Families of varieties of general type](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook-final.pdf).

Thus \(\pi\) is crepant. Crepancy is obtained by relative numerical triviality and negativity; no holomorphic continuation of the original volume form to the new infinite end is assumed.

## Cohomology

Ito–Reid, [The McKay correspondence for finite subgroups of \(SL(3,\mathbb C)\)](https://arxiv.org/pdf/alg-geom/9411010), Corollary 1.5, Theorem 1.6 and Section 4.1, gives for a projective smooth crepant resolution:

\[
b_{2j}(M)=\#\{\text{conjugacy classes of age }j\},
\qquad
H^{\mathrm{odd}}(M,\mathbb Q)=0.
\tag{5}
\]

For a nonidentity \(g\in\Gamma\), freeness away from zero means none of its three eigenvalues equals one. Write its eigenvalues as \(e^{2\pi i\theta_1},e^{2\pi i\theta_2},e^{2\pi i\theta_3}\), where \(0<\theta_j<1\). The determinant condition says

\[
\operatorname{age}(g)=\theta_1+\theta_2+\theta_3\in\{1,2\},
\qquad
\operatorname{age}(g^{-1})=3-\operatorname{age}(g).
\]

Inversion therefore pairs the nonidentity conjugacy classes of age one with those of age two. Both sets have cardinality \((k(\Gamma)-1)/2\). Combining (5) with the deformation retraction \(M\simeq W\) proves (2).

The group of order one is included: then \(b_2(W)=b_3(W)=0\). The conclusion concerns rational cohomology; no claim about torsion or a uniform diffeomorphism type is needed.
