# The zero-center entropy rigidity interface

Date: 2026-10-16. Status: primary-literature applicability result and a derived conditional exclusion. A genuinely three-dimensional theorem gives an endpoint once the measured center becomes a compact fibered center for a uniformly partially hyperbolic automorphism. The presently available maximal-entropy measure does not supply those hypotheses. An explicit three-torus calculation shows why taking an ergodic component cannot remove this issue.

## Exact input

Use the residual setting and the new [volume entropy theorem](quotient-null-volume-entropy.md). Thus \(X\) is a projective Calabi–Yau threefold with finite fundamental group, \(G\) is the actual non-elementary automorphism group, and the one-point quotient gives a closed pencil whose measurable density is

\[
\ell_x(M)=A_xMA_x^*,\qquad \operatorname{rank}_{\mathbf C}A_x=2
\quad(x\in E).
\tag{1}
\]

The pencil vanishes almost everywhere off the invariant Borel set \(E\), and \(m(E)>0\) for normalized holomorphic volume \(m\). The probability

\[
\nu=\frac{\mathbf1_E m}{m(E)}
\tag{2}
\]

is \(G\)-invariant. For every loxodromic \(g\), with \(d_1(g)=d_2(g)=\lambda_g>1\), it satisfies

\[
h_\nu(g)=h_{\mathrm{top}}(g)=\log\lambda_g,
\qquad
\operatorname{Lyap}_{\mathbf C}(g,\nu)
=\left(\tfrac12\log\lambda_g,0,-\tfrac12\log\lambda_g\right).
\tag{3}
\]

The zero line is the common null line of (1). Neither \(m(E)=1\) nor ergodicity of \(\nu\) is part of this input. The transverse frame in (1) is measurable; the dynamical splitting is not presently a continuous splitting of the tangent bundle on all of \(X\).

## A three-dimensional conditional exclusion

Xu–Zhang, [*On Holomorphic partially hyperbolic systems*, Definition 1.1 and Theorem 1.3](https://arxiv.org/html/2401.04310v2), show that a holomorphic fibered partially hyperbolic automorphism of a compact complex threefold is a holomorphic skew product over a linear automorphism of a complex two-torus. They require uniform partial hyperbolicity with a global continuous splitting, and a compact center foliation whose quotient is a topological manifold. Remark 1.4 gives holomorphic distributions under uniformly compact centers, but retains fiberedness for the torus-base conclusion.

**Conditional exclusion.** No automorphism of \(X\), including iterates and lifts to connected finite étale covers, can be fibered partially hyperbolic.

**Proof.** Write \(Y\) for \(X\) or the indicated finite cover. Its fundamental group is finite. The cited theorem would supply a holomorphic center fibration

\[
p:Y\longrightarrow B,
\qquad B\text{ a complex two-torus}.
\tag{4}
\]

The connected-fiber homotopy sequence gives

\[
\pi_1(Y)\twoheadrightarrow\pi_1(B)\simeq\mathbf Z^4,
\tag{5}
\]

which is impossible. \(\square\)

The remaining bridge is uniform domination and expansion/contraction on a global continuous splitting, plus a compact center fibration. Equation (3) supplies only measurable asymptotic rates on \(E\); neither required upgrade follows from it.

## Why the higher-dimensional hyperkähler theorem does not transfer

Jang's [*Kummer Rigidity for Hyperkähler Automorphisms*, Theorem 1 and §1.5](https://arxiv.org/html/2109.06722) assumes a projective hyperkähler manifold and that its entire canonical volume is a maximal-entropy measure. Its Kummer conclusion is described by a birational contraction to a finite torus quotient. The paper explicitly distinguishes this measure hypothesis from mere absolute continuity. Proposition 4(c), Lemma 6, and §2.5 use a big and nef Green sum to obtain a nondegenerate Ricci-flat metric off an analytic null locus, together with a strict dynamical-degree peak and nonzero Lyapunov exponents.

There are three independent failures of this interface here:

* The odd-dimensional \(X\) has no everywhere nondegenerate holomorphic two-form.
* Equation (2) may be a proper restriction of canonical volume.
* For the residual Green classes \(\alpha_\pm\), the nef sum \(D=\alpha_++\alpha_-\) satisfies \(D^3=0\). It is not big. The transverse rank-two density cannot be used as a nondegenerate threefold metric, and the missing direction is exactly the zero exponent in (3).

Thus even proving \(E\) conull would leave the symplectic and noncollapsing metric hypotheses unavailable. Transplanting the cited Ricci-flat/Jensen argument requires a new collapsing or transverse argument; the established higher-dimensional theorem itself does not provide one.

## Why uniqueness cannot supply ergodicity

De Thélin–Dinh, [*Dynamics of automorphisms on compact Kähler manifolds*, Introduction and Theorem 1.2](https://arxiv.org/html/1009.5796), prove uniqueness of the maximal-entropy measure under a simple action on the whole Hodge cohomology ring. Their condition requires a unique simple eigenvalue of maximal modulus and forces a single strict dynamical-degree peak. In §5 the Lyapunov estimates use the strictly positive neighboring degree ratios.

Our spectrum is instead

\[
d_0=1<d_1=d_2=\lambda>d_3=1.
\tag{6}
\]

The repeated maximum in two different cohomological degrees already prevents that simple action, irrespective of simplicity within \(H^{1,1}\). Taking an iterate preserves the equality in (6). This theorem therefore gives no uniqueness or ergodicity conclusion for (2).

The following example shows a stronger obstruction to the proposed shortcut of selecting an absolutely continuous ergodic component.

## A common-measure model with singular ergodic component

Let \(C_0,C\) be elliptic curves, let \(A=C_0^2\), and put

\[
Y=A\times C.
\]

The non-elementary group \(\Gamma=\mathrm{SL}_2(\mathbf Z)\) acts through its standard integer matrices on \(A\) and trivially on \(C\). Write \(m_A,m_C\) for Haar probability measures. For any Borel set \(F\subset C\) with \(m_C(F)>0\), the probability

\[
\nu_F=m_A\otimes\frac{\mathbf1_Fm_C}{m_C(F)}
\tag{7}
\]

is \(\Gamma\)-invariant and absolutely continuous with respect to volume on \(Y\).

If \(g\in\Gamma\) is hyperbolic and its expanding eigenvalue has modulus \(r>1\), its complex tangent eigenvalue moduli on \(Y\) are \(r,r^{-1},1\). Directly on the exterior powers,

\[
d_1(g)=d_2(g)=r^2,
\qquad
\operatorname{Lyap}_{\mathbf C}(g,\nu_F)
=(\log r,0,-\log r).
\tag{8}
\]

Haar measure on \(A\) has entropy \(2\log r\), as also follows from the smooth volume entropy formula. The identity action on \(C\) has zero entropy. The product formula and the cohomological entropy bound consequently give

\[
h_{\nu_F}(g)=2\log r=h_{\mathrm{top}}(g).
\tag{9}
\]

These statements hold for the same \(\nu_F\) for every hyperbolic element, with an actually constant transverse derivative representation.

Nevertheless, the ergodic components of \(\nu_F\) for every such \(g\) are

\[
m_A\otimes\delta_c,
\qquad c\in F.
\tag{10}
\]

Indeed, \(g\) is ergodic on \((A,m_A)\): an invariant square-integrable function has constant Fourier coefficients along the dual \(g\)-orbits, and all nonzero character orbits are infinite because no eigenvalue of \(g\) is a root of unity. Square summability forces every nonconstant coefficient to vanish. Since the center coordinate is fixed, this proves (10). These are also the ergodic components for the whole \(\Gamma\)-action, because ergodicity for one element implies ergodicity for the group on each fiber. Every measure in (10) is singular with respect to six-dimensional volume.

For \(F=C\), this example also has a globally smooth closed rank-two pencil: take the real symmetric constant Hermitian forms on \(C_0^2\) and pull them back to \(Y\). Its full carrier is \(Y\), and its common null line is \(TC\). Thus even a common maximal-entropy volume and a smooth constant transverse pencil do not imply ergodicity or absolutely continuous ergodic components.

For proper \(F\), (7) illustrates only the entropy and measure hypotheses. It is not the carrier measure of this closed pencil. In particular, multiplying its transverse forms by \(\mathbf1_F(c)\) generally destroys closedness: for a nonzero constant transverse form \(\alpha\), distributionally

\[
d(\mathbf1_F\alpha)=d\mathbf1_F\wedge\alpha,
\]

and vanishing would force \(\mathbf1_F\) to be constant almost everywhere on connected \(C\). Neither version is a residual counterexample: \(Y\) has infinite fundamental group and \(c_2(Y)=0\).

## Consequence for the next bridge

The measured center must be handled before importing a theorem that assumes uniform hyperbolicity, a strict degree peak, or an ergodic absolutely continuous probability. The Xu–Zhang theorem supplies one precise sufficient geometric bridge and a direct contradiction with the residual topology. The torus calculation shows that simultaneous maximality for a non-elementary group and a constant transverse cocycle do not, by themselves, eliminate the center or make ergodic decomposition preserve absolute continuity. Closedness and the residual Calabi–Yau geometry remain additional information that a successful argument must use.
