# Nef boundary section lifting

Date: 2026-10-16. Status: a proved boundary reduction and conditional semiampleness criterion. These results do not establish nonvanishing or rationality for every boundary of the actual Fano-blowup ample cone. They identify the missing assertion precisely.

## Setup

Let \(X\) be a smooth projective complex threefold with a smooth anticanonical K3 divisor

\[
S\in|-K_X|,
\qquad n=S|_S.
\tag{1}
\]

The intended application is a sequential blowup of a smooth Picard-one Fano threefold along distinct smooth curves in an anticanonical K3 surface. The strict transform of that surface remains isomorphic to \(S\). In particular, \(H^i(X,\mathcal O_X)=0\) for \(i>0\), since this holds on the Fano threefold and is preserved by these smooth blowups. No rationality of the original Fano threefold is assumed.

Suppose an ample-cone boundary limit gives a nonzero nef real class \(D\) such that

\[
f=D|_S\ne0,
\qquad
f^2=D^2S=0,
\qquad
fn=DS^2=0.
\tag{2}
\]

The [common ample-cone cancellation argument](k3-common-ample-cone-cancellation.md) supplies this type of boundary. When needed below, also assume that the restriction map

\[
\operatorname{NS}(X)_{\mathbf R}
\longrightarrow\operatorname{NS}(S)_{\mathbf R}
\tag{3}
\]

is injective, as in the strict marked Picard-one format under consideration.

## Zero cube

**Proposition.** Every nef class satisfying (2) has \(D^3=0\). No pseudoeffectivity assumption on \(n\) is needed.

**Proof.** Suppose \(D^3>0\), and consider the symmetric form

\[
q_D(B,C)=DBC
\tag{4}
\]

on \(\operatorname{NS}(X)_{\mathbf R}\). It has at most one positive direction, by taking a limit of the Hodge-index forms \(q_{D+\varepsilon A}\), where \(A\) is ample. Since \(q_D(D,D)>0\), the restriction of \(q_D\) to \(D^\perp\) is negative semidefinite. Equation (2) places \(S\) in \(D^\perp\) with square zero. A square-zero vector of a negative-semidefinite form lies in its radical, so \(q_D(S,B)=0\) for all \(B\in D^\perp\). It also pairs to zero with \(D\), and hence with every class.

Taking an ample class \(A\) gives

\[
0=DSA=f(A|_S)>0,
\tag{5}
\]

a contradiction, because \(f\) is nonzero nef. Thus \(D^3=0\). \(\square\)

Consequently the numerical dimension of \(D\) is one or two. This gives a numerical boundary, not a morphism by itself.

## A rational class and one boundary section

Assume now that \(D\) lies on a rational ray, and rescale it to a nef Cartier divisor. The following criterion uses the smooth anticanonical pair directly.

**Proposition.** The divisor \(D\) is semiample if and only if there is an integer \(m>0\) and an effective divisor

\[
E\in|mD|
\qquad\text{with}\qquad S\not\subset\operatorname{Supp}(E).
\tag{6}
\]

Equivalently, one of the restriction maps

\[
H^0(X,\mathcal O_X(mD))
\longrightarrow H^0(S,\mathcal O_S(mf))
\tag{7}
\]

has nonzero image.

**Proof.** Semiampleness supplies a basepoint-free multiple and hence a divisor avoiding \(S\). Conversely, suppose (6). For sufficiently small rational \(\varepsilon>0\), the pair \((X,S+\varepsilon E)\) is log canonical, in fact purely log terminal: on a log resolution of \(S+E\), the positive discrepancy margins for the smooth pair \((X,S)\) remain positive after such a small perturbation, because \(E\) does not contain \(S\). Moreover,

\[
K_X+S+\varepsilon E
\sim_{\mathbf Q}\varepsilon mD
\tag{8}
\]

is nef. The threefold log-abundance theorem makes (8) semiample, and therefore makes \(D\) semiample. \(\square\)

The external input is the log-abundance theorem for projective log canonical threefolds, for example Fujino, [*Abundance theorem for semi log canonical threefolds*, Theorem A.2, pp. 530–531](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf), Duke Math. J. 102 (2000), 513–532, DOI [10.1215/S0012-7094-00-10237-2](https://doi.org/10.1215/S0012-7094-00-10237-2). It applies to the adjoint divisor in (8), after the effective section in (6) has been obtained; it does not itself produce that section for an arbitrary nef \(D\).

## Numerical dimension one

**Corollary.** Under (2), if \(D\) is rational and \(\nu(D)=1\), then

\[
D\text{ is semiample}
\quad\Longleftrightarrow\quad
H^0(X,\mathcal O_X(mD))\ne0
\text{ for some }m>0.
\tag{9}
\]

**Proof.** Let \(A\) be ample. Numerical dimension one gives \(D^2A=0\). If an effective \(E\sim mD\) contained \(S\), write \(E=cS+E'\), with \(c>0\) and \(E'\) effective. Nefness implies \(DAE'\ge0\), whereas

\[
0=mD^2A=DAE
\ge cDAS=c\,f(A|_S)>0.
\tag{10}
\]

Thus every effective multiple automatically avoids \(S\), and the preceding proposition applies. \(\square\)

If this nonvanishing holds, the semiample morphism, after Stein factorization, is a surface fibration \(g:X\to C\). The general fiber \(Y\) is smooth, and adjunction gives

\[
-K_Y=S|_Y,
\qquad K_Y^2=0.
\tag{11}
\]

The divisor \(S|_Y\) is nonzero because \(f\ne0\). In the Fano-blowup format the base \(C\) is \(\mathbf P^1\), since \(X\) is rationally connected. Equation (11) does not assert that \(Y\) is rational: elliptic ruled surface fibers are not excluded by these arguments. The [ten-line example](k3-ten-line-nef-boundary.md) records an actual surface-fibration boundary, so numerical dimension one cannot simply be ruled out.

## Numerical dimension two

If \(\nu(D)=2\), ordinary effectivity of a multiple does not by the preceding argument exclude \(S\) as a fixed component. The exact sufficient-and-necessary condition remains (6), or equivalently nonzero image in (7).

If this condition holds, the semiample morphism has the form \(g:X\to B\), with connected fibers and \(\dim B=2\). The image \(g(S)\) is a curve: it cannot be a point because \(f\ne0\), and it cannot be a surface because \(f^2=0\). A general fiber of \(g\) lies away from \(S\), so it is a smooth connected curve with trivial canonical bundle. Thus \(g\) is a genus-one fibration.

If restriction (3) is injective, then

\[
\rho(B)=1.
\tag{12}
\]

Indeed, pullback identifies \(N^1(B)_{\mathbf R}\) with a subspace of \(N^1(X)_{\mathbf R}\), while its restrictions to \(S\) all factor through the curve \(g(S)\), giving an image of dimension at most one. Injectivity of (3) gives \(\rho(B)\le1\), and projectivity gives equality.

## Irrational ray

An irrational restriction ray \(\mathbf R_{>0}f\) cannot arise from a semiample morphism of this kind, even if semiampleness for a real class is interpreted as pullback of an ample real class. Such a morphism would map \(S\) to a curve, and its restriction would be a positive real multiple of an integral fiber class on \(S\). Hence its restriction ray would be rational.

Under the injectivity in (3), the rays of \(D\) and \(f\) are rational simultaneously, since restriction is an injective map defined over \(\mathbf Q\). Thus a fibration argument for the general real limit first needs a rationality argument. Passing to nearby rational ample classes does not establish rationality or semiampleness of the limiting ray.

## The remaining extension problem

For rational \(D\), the precise obstruction is visible in

\[
\begin{aligned}
H^0(X,\mathcal O_X(mD))
&\longrightarrow H^0(S,\mathcal O_S(mf))\\
&\xrightarrow{\delta_m}
H^1(X,\mathcal O_X(K_X+mD)),
\end{aligned}
\tag{13}
\]

coming from the anticanonical restriction sequence. The criterion is that \(\delta_m\) have a nonzero kernel for at least one \(m\). On the K3 surface, the nonzero integral nef isotropic class \(f\) is a positive multiple \(kF\) of a primitive elliptic fiber class, so

\[
h^0(S,\mathcal O_S(mf))=mk+1.
\tag{14}
\]

The existence of these sections on \(S\) does not show that they extend to \(X\).

Neither the usual big-divisor vanishing theorem nor the usual basepoint-free theorem applies automatically. The class \(D\) has zero cube. Also, if a curve \(\Gamma\subset S\) satisfies \(f\Gamma=0\) and \(n\Gamma<0\), then for every \(a>0\),

\[
(aD-K_X)\Gamma=(aD+S)\Gamma=n\Gamma<0,
\tag{15}
\]

so the usual nef-adjoint hypothesis fails. The Fano-blowup description by itself supplies no argument here that \(\delta_m\) is noninjective.

Riemann–Roch also stops short of nonvanishing. In the present format, the conditions in (2) and \(D^3=0\) give

\[
\chi(X,\mathcal O_X(mD))
=1+\frac{D\,c_2(X)}{12}m.
\tag{16}
\]

Without controlling higher cohomology, this is not a lower bound for \(h^0(X,mD)\).

The established conclusion is therefore a zero-volume nef boundary, together with the exact conditional fibration statements above. A complete unequal-coefficient argument still needs rationality and the appropriate nonvanishing, or a different way to control the compatible ample cones. Even a semiample boundary alone does not furnish a bounded common polarization: the extension of sections and the gluing compatibility are separate requirements.
