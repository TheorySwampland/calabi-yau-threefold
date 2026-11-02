# Counting the ordinary dual contribution

Date: 2026-11-01. Status: a new conditional arithmetic transfer lemma, awaiting independent review. The ordinary dual counting contribution is controlled through the weighted cube-free estimate of Bonolis–Browning–Glas–Wang. The other geometric and arithmetic hypotheses of their localized argument remain separate.

## Result

The [Gauss-map result](core-gauss-map.md) makes the projective dual of a core cubic in at least ten variables a geometrically integral hypersurface. Its rational points are Zariski dense, so the extra Zariski-codimension conclusion in Bonolis–Browning–Glas–Wang, Proposition A.13, cannot hold for the ordinary conormal component of the whole cubic.

There is nevertheless an adequate counting replacement. If \(G\) defines the dual hypersurface and \(d=\deg G\ge2\), then its affine cone satisfies the coefficient-uniform estimate

\[
\#\{v\in\mathbf Z^n:G(v)=0,\ |v-v_0|\le L,\ v\equiv b\pmod m\}
\ll_{n,d,\varepsilon}
\left(1+\frac Lm\right)^{n-2+1/d+\varepsilon}.
\tag{1}
\]

For ten variables, substituting (1) into the ordinary \((j,k)=(1,1)\) branch of the BBGW cube-free argument produces the term

\[
D^7T^{8+1/d+\varepsilon},\qquad T=1+L/m.
\tag{2}
\]

After writing \(x=T/D^{1/3}\), its main powers obey

\[
D^7T^{8+1/d}
=D^{29/3+1/(3d)}x^{8+1/d}
\ll D^{59/6}(x+x^9).
\tag{3}
\]

This is the same envelope already used in BBGW Proposition 10.9. Consequently, **if the remaining stratification and exponential-sum hypotheses are available**, adding this ordinary dual piece does not worsen that proposition's final weighted cube-free bound. A lower bound \(d\ge4\) and a dimension-growth theorem are unnecessary; Pila's uniform affine estimate is sufficient.

The transfer statement concerns the ordinary dual branch only. In particular it does not silently replace uses of the global assumption \(Y(\mathbf Q)=\varnothing\) elsewhere in BBGW.

## Uniform affine count

The primary input is [Pila, *Density of integral and rational points on varieties*, Astérisque 228 (1995), Theorem A, printed p. 183](https://www.numdam.org/item/AST_1995__228__183_0.pdf#page=2). For an irreducible affine variety of dimension \(a\) and degree \(d\) in fixed affine space, it gives

\[
N(B)\ll_{a,d,n,\varepsilon}B^{a-1+1/d+\varepsilon}.
\tag{4}
\]

The constant is independent of the coefficients of the defining equations; the subpower factor in the published formulation has been absorbed into \(B^\varepsilon\).

To apply this uniformly to translated boxes and congruence classes, choose an integer vector \(c\equiv b\pmod m\) with \(|c-v_0|\le m/2\), using the maximum norm. Write

\[
v=c+mw.
\]

Then \(w\in\mathbf Z^n\) and \(|w|\le L/m+1/2\). The polynomial \(G(c+mw)\) defines an affine variety of the same dimension \(n-1\), degree \(d\), and geometric integrality as \(G\). Thus (4) gives (1), uniformly in \(v_0,b,m,L\). There is no coefficient-height penalty depending on the center or modulus.

For the core application, \(d\ge2\) is automatic. If the dual hypersurface had degree one, it would be a hyperplane; its projective dual would be a point, contradicting biduality with the positive-dimensional cubic \(Y\). No assertion about the possibility of dual degree three is needed.

## Transfer premise

The arithmetic framework and notation below are those of [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, §10](https://arxiv.org/html/2610.08226v2#S10). The preprint is an ordinary input.

The conditional transfer assumes the following data.

* The homogeneous strata \(Z_j\), their geometric dimension bounds, the finite-field prime and prime-square estimates, and the polynomial exceptional-prime factors are available as in the cited argument.
* Outside one additional ordinary dual subset \(\mathcal O_{\mathbf Q}\subset\{G=0\}(\mathbf Q)\setminus\{0\}\), the rational-frequency partition and its counting inputs retain the estimates used there.
* The additional subset belongs to the ordinary \((P_1,Q_1)\) branch. Its reductions obey that branch's local estimates, including its deeper-stratum congruence conditions. The low-degree reassigned subset \(U_1=P_0\cap Q_1\) is kept separate and retains its original dimension bound.

These assumptions isolate the precise counting change. The pointwise estimates in Proposition 10.2 are retained where used, but its old whole-\(Q_1\) counting estimate is not asserted for the enlarged ordinary dual. Equation (1) replaces it on \(\mathcal O_{\mathbf Q}\).

## Small exceptional radical

Use BBGW's parameters

\[
T=1+L/m,\qquad H=2+|v_0|+L+m,
\]

and their decomposition in Lemma 10.7. For the ordinary branch \(j=k=1\), the small-radical condition is

\[
R_{3,3}(d_0,v)\le T,
\]

where \(d_0\) denotes the cube-free modulus, to distinguish it from the fixed dual degree \(d\). In the proof, put \(r=R_{3,3}(d_0,v)\), write its associated cube-free factor as \(c=d_1d_2^2\), and note that \(r=d_1d_2\).

The residue-class count used in that proof has the form

\[
(T/r)^{n-j-2+B_{j,k}+\varepsilon}.
\]

For the additional ordinary dual piece, (1) replaces the original value \(B_{1,1}=1/2\) by

\[
B_{1,1}=1+1/d.
\tag{5}
\]

This change must be carried through the divisor weights, rather than treated as a free extra factor of \(T\). The exact prime exponents in the proof of [Lemma 10.7](https://arxiv.org/html/2610.08226v2#S10.SS2), after (10.21), become

\[
\begin{aligned}
a_p&=\frac{1-h_p}{2}-\frac1d
-\delta_{\{n-5,n-4\}}(h_p),\\
b_p&=-1-\frac1d
-\delta_{\{n-5,n-4\}}(\ell_p),
\end{aligned}
\tag{6}
\]

where \(h_p,\ell_p\ge3\), and \(\delta_A(t)\) is the indicator of membership in \(A\). Both exponents are at most \(-1-1/d\). Consequently the double divisor sum is bounded after absorbing a sufficiently small \(\varepsilon\):

\[
\sum_{d_1d_2\le T}(d_1d_2)^{-1-1/d+\varepsilon}
\ll_{d,\varepsilon}1.
\tag{7}
\]

The resulting additional contribution is therefore

\[
\ll_{F,\varepsilon}
(DH)^\varepsilon D^{(n+4)/2}T^{n-2+1/d}.
\tag{8}
\]

The bound holds on the dyadic exceptional-weight blocks used in the source; summing those blocks changes only the absorbable subpower factor. This proves (2) when \(n=10\).

## Large exceptional radical

In the complementary [Lemma 10.8](https://arxiv.org/html/2610.08226v2#S10.SS2), the geometric sieve is invoked with a coarser rational-point exponent \(\alpha=n-j\). For the ordinary branch \(j=1\), this is \(n-1\). Equation (1) supplies

\[
n-2+1/d\le n-3/2<n-1.
\]

Thus the same sieve hypothesis is valid, and the ordinary part of Lemma 10.8 keeps its stated output. The finite-field dimensions and exceptional-prime bounds used with the sieve are among the transfer premises above; they are not supplied by Pila's theorem.

The stronger counting assertion for all of \(Q_1\) in Proposition 10.2 cannot simply be retained. Its other relevant use in Lemma 10.7 is the reassigned branch \(j=0,k=1\), which equals \(U_1\). That subset is separate from the additional ordinary dual and retains its direct dimensional estimate by hypothesis. This separation avoids invoking an unavailable estimate for the entire dual cone.

## Ten-variable envelope

In the proof of [Proposition 10.9](https://arxiv.org/html/2610.08226v2#S10.SS2), BBGW scale the box parameter by \(x=T/D^{1/3}\). The additional term (8), for \(n=10\), satisfies (3), because

\[
\frac{29}{3}+\frac{1}{3d}\le\frac{59}{6},
\qquad
1\le8+1/d\le9,
\qquad
x^{8+1/d}\le x+x^9.
\]

The first inequality holds for every \(d\ge2\). Constants absorb the harmless range \(1/2\le D<1\). Therefore the source's same \(D^{59/6}(x+x^9)\) bound controls the enlarged ordinary contribution. Its ensuing weighted estimate is unchanged: the supremum over each residue class is treated exactly as in that proof, and the alternative bound using the total weight retains the assumed pointwise exponential-sum estimate.

This establishes the conditional transfer through Proposition 10.9. The subsequent mixed-modulus argument receives the same cube-free input, provided its separate squarefull, cubefull, localization, and geometric hypotheses have also been established.

## Remaining interface

The completed core deductions now supply arithmetic goodness and semistability, and [core-gauss-map.md](core-gauss-map.md) supplies generic full Hessian rank. The present note replaces the ordinary dual counting loss. These facts do not alone verify every use of \(Y(\mathbf Q)=\varnothing\) in BBGW. In particular:

* **Arbitrary rational restriction in §4.** Proposition 4.1 constructs rational spaces \(M_v=(T_v\widehat Z)^{\perp}\) and applies singular-locus bounds to the restricted cubic \(F|_{M_v}\). The original absence of all rational cubic zeros controls every such restriction. A core's inherited cone and semistability argument applies to a rational section containing an ample class; the arbitrary \(M_v\) need not contain one. Nonvanishing of the restriction and the required singular-locus bound must be justified separately. The absence of rational null lines gives nonvanishing when \(\dim M_v\ge2\), but it does not itself supply the restricted singular-locus estimate.
* **Rational exceptional hyperplane in §4.** The conclusions in Corollary 4.4 about the rational points of \(B_{n-6}\) and emptiness of \(B_{n-5}(\mathbf Q)\) feed the deepest rational strata in §10. Generic Gauss nondefectivity does not establish those conclusions for exceptional rational hyperplanes. Positive-dimensional special contact fibers over singular dual points are not automatically linear spaces to which the null-line theorem can be applied.
* **Arbitrary second-moment subspace in §9.** Lemma 9.2 uses the original no-rational-zero assumption on a binary restriction to establish geometric integrality of a generic affine fiber, and Lemma 9.1 needs the result for arbitrary rational codimension-two frequency spaces. A pure-cube restriction can arise from a rational flex line: \(\Phi(v,v,w)=\Phi(v,w,w)=0\) gives \(F(tv+sw)=s^3F(w)\). The absence of a rational null line excludes \(F(w)=0\), not this pure-cube case. A new fiber-integrality or second-moment argument must therefore handle that possibility, rather than presume it absent. Choosing a generic space is insufficient for this use.
* **Complete localization.** Once the remaining geometric inputs are available, the squarefull and cubefull averages, small-prime localization, singular-series positivity, and chosen real support still have to be assembled with their exact hypotheses. The supporting dual patch gives useful geometric separation, while the present counting lemma treats the ordinary dual contribution even without high-oscillation decay. Neither statement is itself a full localized asymptotic.

The new count is a positive replacement for one specific obstruction. No rank-nine theorem, universal ample-degree bound, or unrestricted deformation-finiteness conclusion is claimed here.
