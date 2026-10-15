# Levi level period and flat holonomy

Batch-thirty-five extension: [the collar divisor and extension obstruction](levi-collar-divisor-and-extension-obstruction.md) proves that every nonexceptional prime meets a regular level and that neither compatible side connection nor the transverse closed one-form extends globally meromorphically. Its projective blowup-product model prevents a finite-holonomy inference from coarse topology. The extra two-smooth-representative hypothesis is retained.

Status: batch34 exploration. The deductions below are complete arguments pending independent review. They exclude a specific topological configuration of the smooth-variation branch; they do not establish smooth representatives or bound the Lorentz radical.

The main conclusion is the following. Suppose a noneffective rational square-zero class on the simply connected Calabi–Yau source has two distinct smooth semipositive representatives. Every connected regular Koike level then has dense leaves, and at least one of its two complementary sides has infinite compatible unitary holonomy. In particular, the two sides cannot both have vanishing first real cohomology.

This identifies where the obstruction survives simple connectedness: in the first cohomology of the complementary open sets, which can be nonzero even though the compact manifold is simply connected.

## Scope and input

Work on the smooth simply connected projective source \(X\), of complex dimension \(n=3\), with a nonzero rational boundary class

\[
\alpha=c_1(L),\qquad \alpha^2=0.
\]

Clear denominators when needed so that \(L\) is an honest line bundle. It is assumed to be noneffective in every positive power. This note additionally assumes

\[
\#\operatorname{SP}(\alpha)>1,
\]

where \(\operatorname{SP}(\alpha)\) consists of smooth closed semipositive \((1,1)\)-forms in \(\alpha\). This extra hypothesis is not inferred from nonrigidity of positive currents.

The accepted batch33 consequence of Koike's theorem puts this situation in the essential-set alternative. On a connected open set \(U\subset X\), there is a nonconstant pluriharmonic function \(h\) with compact interior bands. The foliation is defined by \(\partial h\), and smooth semipositive representatives of \(\alpha\) annihilate its leaves. The primary input is Theorem 1.3 of Koike, [*Holomorphic foliation associated with a semi-positive class of numerical dimension one*](https://arxiv.org/html/2110.04864v2).

Only that input, elementary Kähler intersection theory, and the constructions proved below are used. No partner artifact, unproved regularization assertion, or harmonic semipositivity assumption enters.

## A collar carrying the null class

Let \(M\) be one connected component of a regular level \(h^{-1}(c)\). Properness of interior bands gives a collar

\[
N\simeq M\times(c-\varepsilon,c+\varepsilon)
\]

on which \(h\) is the interval coordinate and has no critical points.

Choose a smooth nonnegative function \(\chi\) supported strictly inside this interval, with integral one. Let \(F\) be a smooth function with \(F''=\chi\), with \(F'=0\) near the lower end and \(F'=1\) near the upper end. Define on \(N\)

\[
\beta=dd^cF(h)
     =\chi(h)\,dh\wedge d^ch,
\]

and extend \(\beta\) by zero to \(X\). This is a nonzero smooth closed semipositive form. Its square vanishes.

For \(\theta\in\operatorname{SP}(\alpha)\), both \(\theta\) and \(\beta\) annihilate the complex hyperplanes \(\ker\partial h\) on the collar. Therefore

\[
\theta\wedge\beta=0.
\]

The Hodge index form \(q_\omega(A,B)=AB[\omega]^{n-2}\) has Lorentz signature. The nonzero nef classes \(\alpha\) and \([\beta]\) are null and orthogonal for this form, so

\[
[\beta]=t\alpha,\qquad t>0. \tag{1}
\]

Thus each connected regular level component, considered separately, supports the entire null ray through a collar.

## Separation and the cohomology quotient

The hypersurface \(M\) is compact, connected, oriented, and two-sided. Since \(H^1(X,\mathbb R)=0\), it separates \(X\): otherwise a loop crossing \(M\) once would pair nontrivially with its Poincaré dual.

Choose connected open sets \(A,B\) containing the lower and upper sides, respectively, with

\[
X=A\cup B,\qquad A\cap B=N.
\]

They may be chosen to have the homotopy types of compact manifolds with boundary.

Extend \(F(h)\) from \(N\) as its lower constant to the rest of \(A\), and extend \(F(h)-h\) as its upper constant to the rest of \(B\). Denote the resulting smooth functions by \(\varphi_A,\varphi_B\). Then

\[
\beta=dd^c\varphi_A=dd^c\varphi_B,\qquad
\varphi_A-\varphi_B=h\quad\text{on }N. \tag{2}
\]

Put

\[
\eta=d^ch|_M.
\]

It is a closed nowhere-vanishing real one-form on \(M\); the regularity of \(h\) gives nonvanishing in the transverse direction \(J\nabla h\). Its kernel is the tangent distribution of the complex leaves inside \(M\).

The de Rham description of the Mayer–Vietoris connecting homomorphism, with its sign chosen by (2), gives

\[
\delta[\eta]=[\beta]=t\alpha. \tag{3}
\]

In particular, \(\delta[\eta]\neq0\). Rational cohomology has the exact segment

\[
0\longrightarrow
H^1(A,\mathbb Q)\oplus H^1(B,\mathbb Q)
\longrightarrow H^1(M,\mathbb Q)
\xrightarrow{\ \delta\ }H^2(X,\mathbb Q).
\tag{4}
\]

The zero at the left uses \(H^1(X,\mathbb Q)=0\). It does not imply that either of the two side groups vanishes.

## Discrete period forces semiampleness

Define the transverse period group

\[
\Gamma_M=\left\{\int_\gamma\eta:
\gamma\in H_1(M,\mathbb Z)\right\}\subset\mathbb R.
\]

**Proposition 1.** If \(\Gamma_M\) is discrete, then \(L\) is semiample.

The group cannot be zero: a nowhere-vanishing exact one-form on compact \(M\) would be the differential of a real function without a critical point. Thus discreteness means \(\Gamma_M=\lambda\mathbb Z\) for some \(\lambda>0\).

The holomorphic closed one-form \(2\partial h\) on \(N\) has purely imaginary periods, proportional to the periods of \(d^ch\). After a nonzero real scaling, its periods lie in \(2\pi i\mathbb Z\). Exponentiating local holomorphic primitives therefore gives a globally defined holomorphic function

\[
g\colon N\longrightarrow\mathbb C^*
\]

with

\[
\log|g|=\kappa h+\text{constant},\qquad \kappa\neq0.
\]

Because \(dh\neq0\), \(g\) is a submersion. Every fiber is contained in a compact level of \(h\), so the fibers are compact. The image is an annulus: on each connected compact level, the map to the corresponding circle is a submersion and hence surjective.

Two nearby fibers \(E_0,E_1\) are disjoint compact complex hypersurfaces in \(X\), with the same integral cohomology class by local topological triviality. They may be disconnected; each total fiber is still an effective Cartier divisor. Since \(H^1(X,\mathcal O_X)=0\), the exponential sequence makes their line bundles isomorphic:

\[
\mathcal O_X(E_0)\simeq\mathcal O_X(E_1).
\]

Their defining sections have no common zero, so \(\mathcal O_X(E_0)\) is basepoint free. Moreover,

\[
[E_0]^2=0,\qquad
\alpha[E_0][\omega]^{n-2}=0,
\]

the latter because \(E_0\) is tangent to \(\ker\partial h\). The Hodge index form again gives

\[
[E_0]=q\alpha,\qquad q>0.
\]

Rationality makes \(q\) rational. Clearing denominators and cohomology torsion, and again using \(H^1(X,\mathcal O_X)=0\), identifies a positive power of \(L\) with a positive power of \(\mathcal O_X(E_0)\). Therefore \(L\) is semiample.

No abundance theorem is required.

## Flat metric on each side

By (1), there is a smooth Hermitian metric on \(L\) with curvature \(\beta/t\), after fixing the standard curvature normalization. The \(\partial\bar\partial\)-lemma supplies it from any initial metric.

Subtracting \(\varphi_A/t\), respectively \(\varphi_B/t\), from its local curvature weights gives Hermitian metrics of zero curvature on \(L|_A\) and \(L|_B\). Thus they define unitary characters

\[
\chi_A\colon\pi_1(A)\to U(1),\qquad
\chi_B\colon\pi_1(B)\to U(1).
\]

These are the flat structures supplied by the collar construction; no assertion is made about arbitrary flat metrics on the same holomorphic restrictions.

**Proposition 2.** If both \(\chi_A\) and \(\chi_B\) have finite image, then \(L\) is semiample.

Choose a positive power killing both characters. It has parallel holomorphic frames \(e_A,e_B\) on the two sides. On \(N\), their ratio is a nowhere-vanishing holomorphic function \(g=e_A/e_B\). Equation (2), applied to the flat metric weights, gives

\[
\log|g|=\kappa h+\text{constant}
\]

for a nonzero real constant \(\kappa\). Its logarithmic derivative has integral imaginary periods. Hence \(\Gamma_M\) is discrete, and Proposition 1 applies.

This also makes explicit why a vanishing real Chern class on an open side is insufficient: it produces a unitary flat line bundle, but does not force its unitary character to have finite image.

## A topological exclusion

**Corollary 3.** If

\[
H^1(A,\mathbb R)=H^1(B,\mathbb R)=0,
\]

then \(L\) is semiample.

Indeed, (4) makes \(\delta\) injective. It is a rational linear map, and (3) places \(\delta[\eta]\) on the rational ray \(\mathbb R_{>0}\alpha\). Therefore \([\eta]\) is a positive real multiple of a rational class. Its periods form a discrete subgroup of \(\mathbb R\), so Proposition 1 applies.

Equivalently, because the sides have finite CW type, vanishing first real cohomology makes their first integral homology finite. Every unitary character of either side then has finite image, so Proposition 2 also applies.

This excludes, in particular, any proposed regular level whose two complementary sides are simply connected, have finite fundamental groups, or are both rationally acyclic in degree one.

## Necessary behavior at the noneffective endpoint

Since semiampleness is excluded, every connected regular Koike level satisfies the following.

* \(\Gamma_M\) is nondiscrete, hence dense in \(\mathbb R\).
* At least one of the compatible unitary characters \(\chi_A,\chi_B\) has infinite image.
* At least one of \(H^1(A,\mathbb R),H^1(B,\mathbb R)\) is nonzero.
* Every leaf of the induced codimension-one real foliation on \(M\) is dense in \(M\).

For the last assertion, choose a smooth vector field \(V\) on \(M\) with \(\eta(V)=1\). Its flow is complete and preserves \(\eta\). On the universal cover, write the lifted form as \(dq\). The lifted flow gives a product

\[
\widetilde M\simeq q^{-1}(0)\times\mathbb R,
\]

and \(q^{-1}(0)\) is connected. Deck transformations shift the second coordinate by the periods in \(\Gamma_M\). The preimage of a leaf contains exactly the levels in one translate of \(\Gamma_M\), so dense periods imply dense leaves.

Taking dimensions in (4) gives the exact formula

\[
b_1(M)=b_1(A)+b_1(B)+\dim_{\mathbb Q}\operatorname{im}\delta.
\]

Since \(\delta[\eta]\neq0\), the last summand is at least one. Thus

\[
b_1(M)\geq b_1(A)+b_1(B)+1\geq2. \tag{5}
\]

A regular level with \(b_1(M)=1\) therefore also excludes the noneffective branch.

## Where the irrationality survives

Normalize \(v=[\eta]/t\), so \(\delta v=\alpha\). Because \(\delta\) is rational, there is \(v_0\in H^1(M,\mathbb Q)\) with \(\delta v_0=\alpha\). Consequently

\[
v=v_0+k,\qquad
k\in\operatorname{im}
\bigl(H^1(A,\mathbb R)\oplus H^1(B,\mathbb R)\bigr).
\tag{6}
\]

At the noneffective endpoint, \(v\) cannot be rational, since rational periods would give Proposition 1. Equation (6) locates the necessary irrational component in the side cohomology.

The elementary model

\[
\delta(x)=\delta(y)=0,\qquad \delta(z)=\alpha,\qquad
v=z+\sqrt2\,x+\sqrt3\,y
\]

shows the precise limitation of the rational quotient argument: its image is integral while its periods can be dense. This is a model of the cohomology calculation, not a construction of a Calabi–Yau endpoint.

There is also a local geometric reason not to assume finite holonomy automatically. On an allowed elliptic ADE product germ \(E\times S\), choose a nontorsion unitary flat line bundle \(P\in\operatorname{Pic}^0(E)\). Its pullback to \(E\times S\), and to the crepant product resolution, has zero curvature and infinite unitary holonomy. The local canonical and crepant conditions therefore permit this phenomenon. This does not assert that such a bundle extends to the global endpoint.

## What remains

The new exclusion is concrete: a smooth-variation branch with two first-cohomology-trivial sides, or with finite compatible unitary holonomy on both sides, forces an effective semiample rational boundary class.

The endpoint assumptions have not yet shown either condition. Simple connectedness applies to \(X\), while the obstruction in (6) lives on its complementary open subsets. The general zero-Lelong current family from batch33 still supplies no smooth representatives to which this collar construction could be applied.
