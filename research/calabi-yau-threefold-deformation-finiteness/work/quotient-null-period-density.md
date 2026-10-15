# An invariant plurisubharmonic period density

Date: 2026-10-16. Status: new scalar and meromorphic-tensor consequences on any already existing smooth invariant carrier. The invariant density has a plurisubharmonic logarithm, and the derived symmetric tensor removes the period monodromy. The scalar eliminates the varying-period case under an additional ergodicity input. No such ergodicity input, extension across the rough boundary, or new smooth patch is proved here.

## Definition and invariance

Let \(O\) be the invariant saturation of an existing smooth nondegenerate patch. Use the notation and accepted conclusions of [smooth flatness](quotient-null-smooth-flatness.md):

\[
A=\alpha\wedge\beta,\qquad
d\alpha=\eta\wedge\alpha+\zeta\wedge\bar\alpha,
\qquad
d\beta=\eta\wedge\beta+\zeta\wedge\bar\beta,
\tag{1}
\]

with flat connection, and

\[
g^*A=e^{2i\theta_g}A,
\qquad g^*\zeta=e^{2i\theta_g}\zeta.
\tag{2}
\]

Let \(\Omega\) be the nowhere-vanishing holomorphic volume form. The actual action on \(\Omega\) is by constants of absolute value one. Define

\[
\boxed{
f=\left|\frac{A\wedge\zeta}{\Omega}\right|^2\ge0,
\qquad
\sigma=i\zeta\wedge\bar\zeta.
}
\tag{3}
\]

The common phase in a local coframe multiplies \(A\wedge\zeta\) by a unit factor, so \(f\) is globally defined on \(O\). Equations (2) imply

\[
\boxed{f\circ g=f.}
\tag{4}
\]

Up to a fixed positive normalization, \(f\) is the density of \(R\wedge\sigma\) relative to holomorphic volume, where \(R=U\wedge V\) is the invariant square. This interpretation does not require a global mass bound for \(R\wedge\sigma\).

## Local holomorphic formula

On a simply connected flat chart, use the accepted normal form

\[
\alpha_j=\frac{e^{i\theta}(da_j+\lambda d\bar a_j)}
{\sqrt{1-|\lambda|^2}},
\qquad
\zeta=\frac{e^{2i\theta}d\lambda}{1-|\lambda|^2},
\tag{5}
\]

where \(\lambda\) is holomorphic with values in \(\mathbb D\). Put

\[
W_j=a_j+\lambda\bar a_j,
\qquad
J=\frac{dW_1\wedge dW_2\wedge d\lambda}{\Omega}.
\tag{6}
\]

The \(W_j\) and \(J\) are holomorphic. Since terms containing \(d\lambda\) disappear when wedged with \(d\lambda\), equations (5)–(6) give the exact identity

\[
A\wedge\zeta
=\frac{e^{4i\theta}}{(1-|\lambda|^2)^2}
dW_1\wedge dW_2\wedge d\lambda.
\]

Consequently

\[
\boxed{f=\frac{|J|^2}{(1-|\lambda|^2)^4}.}
\tag{7}
\]

In particular, \(f\) is real analytic, including at its zeros. With \(dd^c=i\partial\bar\partial\), on \(\{J\ne0\}\) one has

\[
\boxed{dd^c\log f=4\sigma.}
\tag{8}
\]

Indeed,

\[
dd^c\log(1-|\lambda|^2)
=-\frac{i\,d\lambda\wedge d\bar\lambda}
{(1-|\lambda|^2)^2}=-\sigma,
\]

and \(\log|J|^2\) is pluriharmonic away from its zero set. If \(J\) is not identically zero, the distributional version is

\[
\boxed{dd^c\log f=4\sigma+2\pi[\operatorname{div}J]\ge0.}
\tag{9}
\]

Here the coefficient is the usual Poincaré–Lelong normalization for \(dd^c=i\partial\bar\partial\). Thus \(\log f\), with value \(-\infty\) at its zeros, is plurisubharmonic on that chart. Since \(f\) itself is globally defined, these local functions and positive currents agree on overlaps.

## The zero alternative

The actual recurrence conclusion says

\[
\zeta(E^+)=\zeta(E^-)=0
\quad\text{almost everywhere},
\qquad
T^{1,0}X=E^+\oplus K^{1,0}\oplus E^-.
\tag{10}
\]

Because \(\alpha,\beta\) are independent, \(A\wedge\zeta=0\) is equivalent to \(\zeta|_K=0\). If \(f\) vanishes on a nonempty open subset of \(O\), equations (10) therefore give \(\zeta=0\) almost everywhere on that subset. Smoothness and full support of the actual invariant volume give \(\zeta=0\) everywhere there.

In a flat chart, \(\zeta=0\) means \(d\lambda=0\). Holomorphic continuation, with the constant disk transformations on overlapping flat charts, shows that \(\zeta\) then vanishes on the connected component of \(O\).

Hence every connected component has one of two alternatives:

* \(\zeta\equiv0\) and \(f\equiv0\).
* \(\zeta\not\equiv0\); then \(f\) is not identically zero on any chart, its zero set is a locally analytic divisor or is empty, and \(\log f\) is globally plurisubharmonic on that component with the curvature (9).

In the second alternative, \(f\) cannot be constant on any nonempty open set. A positive constant would contradict (8), because \(f>0\) implies \(\zeta\ne0\), while an open zero set was just excluded. The local real-analyticity is stronger than mere smoothness, but is asserted only inside the already established smooth carrier.

## An ergodic consequence

**Proposition.** If the actual finite volume restricted to an invariant smooth carrier \(O\) is ergodic for an acting element or for the whole group, then

\[
\boxed{\zeta=0\text{ on }O.}
\tag{11}
\]

Consequently the null line is holomorphic, and locally a unitary phase turns \(\alpha,\beta\) into closed holomorphic one-forms.

**Proof.** The measurable invariant function \(f\) is constant almost everywhere by ergodicity; its finiteness, rather than integrability, suffices. Smoothness and full support make it constant everywhere on \(O\). A positive constant is impossible by (8), so the constant is zero. The zero alternative and recurrence give (11). The final assertion is the accepted implication \(\zeta=0\), \(d\eta=0\) from [the central-obstruction statement](quotient-null-smooth-flatness.md#remaining-central-obstruction). \(\square\)

A slightly more local statement does not require the entire carrier to be ergodic. If a connected component with \(\zeta\not\equiv0\) has positive-volume intersection with an invariant measurable set on which the restricted volume is ergodic, then \(f\) equals a constant on a positive-volume subset of that connected component. A real-analytic function with such a level set is identically constant on the component, contradicting the second alternative. Thus the varying-period region cannot contain a positive-volume ergodic component of the restricted actual volume. It may still admit an ergodic decomposition whose individual components have zero ambient volume.

No global ergodicity or countability of positive-volume ergodic components has been established in the residual problem. This proposition therefore isolates an additional input that would remove central torsion, rather than supplying that input.

## A canonical meromorphic transverse tensor

There is a further actual consequence that removes the flat-frame monodromy from a derived tensor. Differentiate (4): the finite smooth covector \(df\) is invariant. Apply the accepted recurrence lemma to \(df\). It vanishes on \(E^+\) and \(E^-\) almost everywhere. On \(\{f>0\}\), the holomorphic hyperplane field

\[
\mathcal H=\ker d\lambda=\ker\zeta
\]

agrees almost everywhere with \(E^+\oplus E^-\). Smoothness and full support therefore imply

\[
df|_{\mathcal H}=0
\quad\text{everywhere on }\{f>0\}.
\tag{12}
\]

In (7), \(\lambda\) is constant along these plaques. Since \(J\ne0\), equation (12) and holomorphicity give \(dJ|_{\mathcal H}=0\). Locally,

\[
J=j(\lambda)
\tag{13}
\]

for a holomorphic function of one variable. The identity \(dJ\wedge d\lambda=0\) extends holomorphically across the zero set of \(J\).

Now define on a varying-period component

\[
\boxed{
\mathfrak q=\frac{d\lambda\otimes d\lambda}{J}.
}
\tag{14}
\]

This is a globally defined meromorphic section of \(\operatorname{Sym}^2\Omega_O^1\), rather than a tensor on a chosen flat cover. To check this assertion exactly, a constant change of flat primitive has the form

\[
a'_j=u a_j+v\bar a_j+c_j,
\qquad |u|^2-|v|^2=1.
\]

Put \(k=\bar u-\bar v\lambda\). Then

\[
\lambda'=\frac{u\lambda-v}{k},\qquad
W'_j=\frac{W_j}{k}+c_j+\lambda'\bar c_j,
\qquad d\lambda'=k^{-2}d\lambda.
\tag{15}
\]

Terms proportional to \(d\lambda\) disappear from the threefold wedge, so

\[
dW'_1\wedge dW'_2\wedge d\lambda'
=k^{-4}dW_1\wedge dW_2\wedge d\lambda,
\qquad J'=k^{-4}J.
\tag{16}
\]

Equations (15)–(16) prove that (14) is unchanged. The fixed global matrix parameter of the pencil is used here: changes of local factors have only the common phase, while the flat-frame changes have the common \(SU(1,1)\) form above.

If \(g^*\Omega=c_g\Omega\), the actual action also applies the constant real row matrix \(S_g\) with determinant one. Its determinant disappears from the same wedge, giving

\[
\boxed{g^*\mathfrak q=c_g\mathfrak q,
\qquad |c_g|=1.}
\tag{17}
\]

On any simply connected chart in \(\{f>0\}\), choose a square root of the nonvanishing function \(j\). Then

\[
\gamma=\frac{d\lambda}{\sqrt{j(\lambda)}}
\quad\text{is a closed holomorphic one-form},
\qquad \gamma\otimes\gamma=\mathfrak q.
\tag{18}
\]

Thus the period foliation has a transverse Euclidean structure there, with sign changes between local square roots. Its positive transverse form is

\[
\boxed{i\gamma\wedge\bar\gamma=
\frac{\sigma}{\sqrt f}.}
\tag{19}
\]

It is closed by (12), and its transverse curvature is zero by (7) and (13). This statement permits branching and poles at the zero divisor of \(J\). It does not give a global holomorphic one-form on the compact threefold.

## A pole inside the smooth carrier collapses a divisor

**Proposition.** Let \(B\) be a prime polar divisor of \(\mathfrak q\) inside a varying-period component of \(O\). Then, at a generic smooth point of \(B\), the restriction of the positive pencil member \(P=U+V\) to \(B\) has rank at most one. In particular,

\[
P^2|_B=0.
\tag{20}
\]

**Proof.** Work in one flat chart. A pole of (14) lies in \(\{J=0\}\). The identity \(dJ\wedge d\lambda=0\) implies that \(\lambda\) is constant along \(B\): where \(d\lambda\ne0\), use \(\lambda\) as one coordinate and write \(J=j(\lambda)\); where \(d\lambda\) vanishes generically along \(B\), the constancy is immediate. Let \(z=0\) define \(B\) near a generic point, and write

\[
\lambda-\lambda_0=z^\ell h,
\qquad \ell\ge1,\quad h|_B\ne0.
\]

The smallest vanishing order among the coefficients of \(d\lambda\) is \(\ell-1\). If \(k=\operatorname{ord}_B J\), a pole in (14) requires

\[
k>2(\ell-1).
\tag{21}
\]

If \(dW_1\wedge dW_2|_B\) were nonzero, wedging with \(d\lambda\) and using the nonvanishing volume form would give exactly \(k=\ell-1\), contrary to (21). Thus \(dW_1\wedge dW_2|_B=0\). Since \(d\lambda|_{TB}=0\), formula (5) shows that the two restricted pencil factors are proportional to \(dW_1|_{TB}\) and \(dW_2|_{TB}\). They are dependent, proving (20). \(\square\)

If such a local divisor continues to a prime divisor \(\overline B\subset X\) and (20) holds on a Zariski-open subset of \(\overline B\), the accepted continuous-potential restriction lemma gives \(D^2\cdot\overline B=0\). The actual strict divisor positivity excludes that possibility. An arbitrary closure in the rough boundary need not be analytic, and a Zariski-open continuation has not been proved.

The tensor \(\mathfrak q\) is therefore a canonical meromorphic continuation target with a precise restriction on its existing poles. No coefficient bound near the rough boundary follows from (14): it divides by \(J\), and the available square-density estimates provide no reciprocal bound or control of \(d\lambda\).

## Boundary limitation

The scalar \(\log f\) gives a concrete positive-curvature object whose continuation would be useful: any global plurisubharmonic extension to the compact manifold would be constant and would rule out the varying-period alternative. Neither the accepted fractional regularity of \(R\) nor continuity of the original pencil potentials bounds \(\zeta\), which involves the derivative of the smooth factors. They therefore do not currently supply local boundedness above, finite mass, or a removable singularity theorem for \(\log f\) at an arbitrary rough boundary.

The [Hartogs shell theorem](quotient-null-hartogs-filling.md) does extend the actual pencil through a specified kind of nonanalytic hole. It does not show that all of the rough boundary has that geometry. The period-density calculation and the shell theorem give two precise continuation targets; neither is a justification for assuming that the full rough locus is analytic or negligible.

## Thirty-fifth-batch continuation

The actual Hölder potential gives [condition-independent flat-ball estimates](quotient-null-flat-cauchy-estimate.md): on a radius-r ball in the flat locus, \(D^kP\) is bounded by a constant times \(r^{\alpha-2-k}\), and \(\log f\) grows at most logarithmically in inverse distance to the boundary. A [weighted Stokes calculation](quotient-null-period-boundary-flux.md) shows that nonconstant period forces collar mass at least \(ct^2/(1+\log(r_0/t))\), hence infinite inverse-square boundary-distance moment of the common-square current. Finite total mass is compatible with this necessary flux. No initial flat ball, boundary covering bound or extension theorem follows yet.
