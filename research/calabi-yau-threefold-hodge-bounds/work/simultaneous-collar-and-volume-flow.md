# Simultaneous collar and volume flow

Batch-thirty-eight advance: [the collar extension theorem](collar-extension-and-analytic-metric-obstruction.md) turns extension of the common projective line on the full active support into a D²-degree-zero tangent subsheaf. One real-analytic semipositive interior metric forces such extension and contradicts smooth strict stability. Neither that analytic metric nor the original smooth-collar hypothesis has been obtained.

Batch-thirty-seven comparison: [the explicit abelian model and quotient theorem](two-collar-abelian-model-and-quotient-obstruction.md) realize compact recurrent orbits even with locally Lipschitz potentials for every positive current. Its flow is already global, its cone is transcendental and q=3. An actual finite volume-preserving abelian-threefold quotient with q=0 and no square-null prime is instead rigid for an invariant rank-two class. Neither model supplies the endpoint’s missing smoothness or global structure.

This batch36 note derives a common complete holomorphic flow from two isotropic collar structures and the Calabi–Yau volume form. It also derives a new obstruction on their joint transverse period group. The extra smoothness hypothesis remains explicit: the two chosen rational boundary classes each have at least two distinct smooth semipositive representatives. No implication from zero Lelong numbers or current nonrigidity to this hypothesis is asserted.

The arguments below are complete deductions from the accepted endpoint and collar inputs, pending independent review. They do not yield a bound on the Lorentz radical.

## Input

Use the accepted smooth simply connected projective Calabi–Yau threefold \(X\), its crepant map \(g:X\to Y\), and the nef Cartier class \(D\) downstairs. Write \(D_X=g^*D\), and fix a nowhere-vanishing holomorphic three-form \(\Omega\) on \(X\). The accepted Lorentz cone \(\mathcal C\subset W\) satisfies

\[
ab=Q(a,b)D^2,
\qquad abc=0\quad(a,b,c\in W),
\tag{1}
\]

and distinct nonzero future isotropic classes have positive \(Q\)-pairing. The accepted geometric endpoint excludes \(D^2\)-null prime divisors on \(Y\). Its nonexceptional \(D\)-null curves are isolated smooth elliptic curves in the reduced Chow space; in particular, they do not occur in a nonconstant local family.

Choose distinct rational future isotropic rays \(a_1,a_2\), with pullbacks \(\alpha_i=g^*a_i\), and assume that each \(\alpha_i\) has two smooth semipositive representatives. The preceding collar construction supplies a connected regular compact level and a collar

\[
h_i:N_i\longrightarrow I_i,
\qquad \theta_i=2\partial h_i,
\tag{2}
\]

where \(I_i\) is a bounded open interval, \(h_i\) is proper and pluriharmonic, and \(dh_i\ne0\). The collar closure lies inside a slightly larger collar. Choose a smooth cutoff \(\chi_i\), positive throughout \(I_i\) and vanishing to infinite order at its endpoints. After absorbing normalization constants, the form

\[
\beta_i=\chi_i(h_i)\,i\theta_i\wedge\overline{\theta_i}
\tag{3}
\]

extends smoothly by zero to \(X\), is closed and semipositive, and has class \(t_i\alpha_i\) for \(t_i>0\).

Also, \(\alpha_i|_{N_i}=0\) in real de Rham cohomology. For example, \(\beta_i\) is \(dd^c\) of a smooth function of \(h_i\) on the collar. These inputs are the accepted consequences of the two-smooth-representative case of [Koike's theorem](https://arxiv.org/html/2110.04864v2).

## Complete flow on an overlap

**Proposition 1.** Some connected component \(U\) of \(N_1\cap N_2\) carries a nonzero complete holomorphic vector field \(V\) defined by

\[
\iota_V\Omega=\theta_1\wedge\theta_2.
\tag{4}
\]

Its complex flow \(\Phi:\mathbb C\times U\to U\) preserves \(h_1,h_2,\Omega\), and every orbit has compact closure in \(U\).

**Proof.** For a Kähler form \(\omega\) on \(X\),

\[
\int_X\beta_1\wedge\beta_2\wedge\omega
=t_1t_2Q(a_1,a_2)\,D_X^2\cdot[\omega]>0.
\tag{5}
\]

Thus \(\theta_1\wedge\theta_2\) is nonzero somewhere in the overlap. The volume form identifies holomorphic vector fields with holomorphic two-forms, so (4) defines \(V\), nonzero on at least one component \(U\).

Linear algebra gives \(\theta_i(V)=0\). Since \(V\) has type \((1,0)\), this implies \(V(h_i)=0\), and therefore both real vector fields \(\operatorname{Re}V,\operatorname{Im}V\) preserve the two real functions. The map

\[
h=(h_1,h_2):U\longrightarrow I_1\times I_2
\tag{6}
\]

is proper. Indeed, the preimage of a compact subset is closed in the intersection of two compact collar bands; a component of the overlap is closed relative to that overlap. Both real flows therefore remain in compact subsets of \(U\) and are complete. They commute because \(V\) is holomorphic. Their combined flow is a holomorphic \(\mathbb C\)-action.

Finally,

\[
\mathcal L_V\Omega
=d(\iota_V\Omega)
=d(\theta_1\wedge\theta_2)=0.
\tag{7}
\]

Each orbit lies in a compact fiber of (6), proving the remaining claims. \(\square\)

No regularity of a joint fiber was needed for completeness. The vector field may have zeros where the two holomorphic conormals become dependent.

Every pair of regular levels in the chosen collars intersects. Otherwise two sufficiently small disjoint neighborhoods of those levels would support collar representatives whose product vanishes, contradicting (5). This statement alone does not assert connectedness of the intersection.

## Invariance of the whole positive-current cone

**Proposition 2.** For every \(a\in\mathcal C\) and every closed positive \((1,1)\)-current \(T\) in \(g^*a\),

\[
\iota_VT=\iota_{\overline V}T=0
\quad\text{on }U,
\qquad
\Phi_z^*T=T\quad(z\in\mathbb C).
\tag{8}
\]

**Proof.** Only the two smooth collar factors are multiplied with \(T\). Their product is a positive measure, and its mass is

\[
\int_XT\wedge\beta_1\wedge\beta_2
=t_1t_2\,g^*a\cdot\alpha_1\cdot\alpha_2=0.
\tag{9}
\]

It therefore vanishes. Where \(V\ne0\), choose coordinates adapted to the two independent conormals. Equation (9) says that the coefficient measure of \(T\) in the remaining complex direction is zero. Positivity and the Cauchy–Schwarz inequality for the matrix of coefficient measures then make all mixed coefficients involving that direction zero. This is precisely the contraction assertion. On the zero set of \(V\), multiplication of an order-zero current by the zero vector contributes nothing, so the assertion holds on all of \(U\).

Cartan's formula, applied to currents, now gives

\[
\mathcal L_VT=d(\iota_VT)+\iota_V(dT)=0,
\tag{10}
\]

and likewise for \(\overline V\). Completeness gives invariance under the entire action. \(\square\)

The other classes in the cone need not have smooth representatives. They need not have bounded potentials or zero Lelong numbers either. Proposition 2 uses positivity, closedness, the cohomological triple-product identity, and two smooth collar factors.

There is also a consequence for the previously obtained family of currents with minimal singularities.

**Corollary 3.** If \(T_0,T_1\) are currents with minimal singularities in the same class in \(\mathcal C\), their bounded potential difference is invariant under the flow on \(U\), as an \(L^\infty\) function.

**Proof.** Write \(T_1-T_0=dd^cu\), where \(u\) is bounded because the two currents have the same minimal singularity type. Proposition 2 makes its leafwise Laplacian zero. In flow boxes this is the distributional harmonic equation in the complex flow parameter. Convolve along the \(\mathbb C\)-action with a smooth approximate identity. Fubini's theorem is applicable because the action preserves the finite measure \(i^{9}\Omega\wedge\overline\Omega\) on \(U\). The convolutions are bounded entire harmonic functions along almost every complete orbit, and hence are constant along it by Liouville's theorem. Letting the convolution scale tend to zero proves the claimed \(L^\infty\) invariance. \(\square\)

Thus nonuniqueness of minimal currents, when present, is transverse to this common flow. This is not a regularization theorem and does not make any of the currents smooth.

## Compact orbit obstruction

**Proposition 4.** A nonconstant compact orbit of \(V\) cannot meet the locus where \(g\) is an isomorphism.

**Proof.** A compact nonconstant orbit is an embedded elliptic curve \(E\), and \(V\) has no zeros on it. The two forms \(\theta_i\) are independent along \(E\) and vanish on \(TE\). On a sufficiently small tubular neighborhood retracting onto \(E\), all their periods vanish. They therefore have single-valued holomorphic primitives \(f_1,f_2\).

The map \(F=(f_1,f_2)\) is a submersion along \(E\). After shrinking the neighborhood and the target, the compact fiber component \(E\) belongs to a proper holomorphic submersion onto a bidisc. This gives a nonconstant local family of compact elliptic curves \(E_s\) in \(U\).

Since \(\alpha_i|_U=0\), both \(\alpha_i\cdot E_s=0\). The class \(\alpha_1+\alpha_2\) is an interior point of the future cone, so

\[
\alpha_1+\alpha_2-\varepsilon D_X
\]

is nef for some \(\varepsilon>0\). Hence \(D_X\cdot E_s=0\). If the original orbit meets the isomorphism locus, nearby members do also, and their images form a nonconstant local family of \(D\)-null curves on \(Y\). This contradicts the accepted isolation of those curves. \(\square\)

In particular, every nonstationary orbit through the isomorphism locus is biholomorphic to \(\mathbb C\) or \(\mathbb C^*\), with compact, nonalgebraic closure in \(U\) in the following precise sense: no compact algebraic curve contained in \(U\) can contain it. Such a curve would be \(D_X\)-null; its nonexceptional image is an elliptic curve, on whose normalization a nonzero holomorphic vector field has a compact orbit, contradicting Proposition 4.

The argument does not exclude compact orbits lying entirely in the exceptional locus, nor does it assert that an orbit is dense in all of its joint level.

## Joint period obstruction

Choose a regular value of the proper map (6), and a connected compact fiber component \(K\) containing a point where \(V\ne0\) in the isomorphism locus. Such a choice exists: the nonzero locus is open and nonempty, and the proper map is a submersion there. Sard's theorem allows the value to avoid all critical values. Define

\[
\eta_i=\operatorname{Im}\theta_i|_K,
\qquad
\Gamma_K=
\left\{
\left(\int_\gamma\eta_1,\int_\gamma\eta_2\right):
\gamma\in H_1(K,\mathbb Z)
\right\}\subset\mathbb R^2.
\tag{11}
\]

The forms \(\eta_i\) are closed. Orient the regular fiber using the map \(h\). Up to a fixed sign,

\[
\eta_1\wedge\eta_2\wedge\omega|_K
\tag{12}
\]

is nonnegative, and is strictly positive where \(V\ne0\). This follows by writing

\[
i\theta_i\wedge\overline{\theta_i}
=2\,dh_i\wedge\operatorname{Im}\theta_i
\]

and comparing the positive six-form in (5) with the oriented base form \(dh_1\wedge dh_2\). Consequently

\[
\int_K\eta_1\wedge\eta_2\wedge\omega\ne0.
\tag{13}
\]

In particular \([\eta_1],[\eta_2]\) are independent in \(H^1(K,\mathbb R)\), and \(\Gamma_K\) spans \(\mathbb R^2\).

**Proposition 5.** The group \(\Gamma_K\) is not discrete.

**Proof.** Suppose it is discrete. By the spanning assertion it is a rank-two lattice \(\Lambda\). Properness and regularity permit a small rectangular neighborhood \(B\) of the chosen value for which a neighborhood \(U_K\) of \(K\) is a proper smooth bundle over \(B\), with connected fibers and \(U_K\simeq K\times B\). Thus its first homology is that of \(K\).

The periods of the closed holomorphic pair \((\theta_1,\theta_2)\) on \(U_K\) lie in \(i\Lambda\), because their real parts are the exact forms \((dh_1,dh_2)\). Integration gives a holomorphic map

\[
F:U_K\longrightarrow\mathbb C^2/i\Lambda,
\qquad
\operatorname{Re}F=(h_1,h_2)+\text{constant}.
\tag{14}
\]

View the target as the tube over \(B\). The map is proper: the real projection of a compact target set is compact in \(B\), and \(h|_{U_K}\) is proper. Its complex rank is two at the chosen nonzero point of \(V\). Therefore nearby regular fibers contain compact complex curves, moving in a nonconstant local holomorphic family and meeting the isomorphism locus.

Both \(\alpha_i\) have degree zero on these curves, so the interior-cone argument in Proposition 4 makes them \(D_X\)-null. Their images contradict the accepted isolation of the nonexceptional \(D\)-null curves. \(\square\)

This is stronger than the earlier obstruction for each period group separately. A lattice in \(\mathbb R^2\) can have dense projections onto both coordinate axes, so dense individual periods do not imply Proposition 5. What is proved here is nondiscreteness of the joint group, not density in all of \(\mathbb R^2\); its closure could have a one-dimensional identity component.

## Compatibility of additional collar directions

Suppose more rational isotropic classes have the same two-smooth-representative property, giving collars with forms \(\theta_j\). On any triple overlap,

\[
\theta_i\wedge\theta_j\wedge\theta_k=0.
\tag{15}
\]

Indeed, the product of their three smooth positive collar representatives has zero cohomological mass by (1), and is therefore pointwise zero. The cutoff factors are positive on the overlap.

Thus all available conormals span a complex space of dimension at most two at each common point. Where that dimension is two, the vector fields

\[
\iota_{V_{ij}}\Omega=\theta_i\wedge\theta_j
\tag{16}
\]

define the same holomorphic line distribution. These local vector fields commute on their common domains. To see this, write \(V_{kl}=fV_{ij}\) where \(V_{ij}\ne0\). Both preserve \(\Omega\), so

\[
0=\operatorname{div}_{\Omega}(fV_{ij})=V_{ij}(f),
\qquad
[V_{ij},V_{kl}]=0.
\tag{17}
\]

Holomorphic continuation handles the remaining points. Proposition 2 also makes every positive current in the entire Lorentz cone horizontal and invariant for each of these local flows.

These are local compatibility statements for directions, not linear relations between global current representatives. The transition factors \(f\) can vary transversely, the collar domains need not cover \(X\), and their joint essential sets need not be analytic. Therefore the finite-current compatibility rank argument from the earlier batch cannot yet be applied.

## Failure of a proper holomorphic quotient

There is one further exact obstruction. The component \(U\) in Proposition 1 is not holomorphically convex.

Every holomorphic function on \(U\) is constant along each orbit, since its restriction to the entire orbit map is bounded by its values on the compact orbit closure. If \(U\) were holomorphically convex, its Remmert reduction would place every orbit in a compact analytic fiber. For a point with \(V\ne0\) in the isomorphism locus, an irreducible positive-dimensional component of that fiber containing the orbit cannot be a surface: a compact surface \(E\subset U\) has \(\alpha_1|_E=0\), so

\[
0=\alpha_1D_XE=Q(a_1,D)D_X^2E,
\tag{18}
\]

contradicting the exclusion of nonexceptional square-null primes. It cannot be a curve either, by Proposition 4 and the elliptic nature of nonexceptional \(D\)-null curves. A three-dimensional compact component would be open and closed in \(X\), which is impossible for this collar domain. This is the contradiction.

The analytic input is precisely the proper Stein quotient in the Remmert reduction theorem; its construction and the characterization of its fibers by holomorphic functions are recalled in [Mongodi, Section 2](https://arxiv.org/html/1903.08104v1#S2). No algebraic extension of the collar coordinates is used.

## Remaining implication

Two smooth isotropic collar structures already force a nontrivial complete volume-preserving complex flow, shared by every positive current in the Lorentz cone. Their active compact joint levels have nondiscrete joint periods, and the overlap cannot be reduced properly to a Stein space. Additional smooth boundary classes give commuting local generators of the same line direction wherever they overlap.

The missing step is to turn this local, recurrent, nonalgebraic flow into an ambient geometric object that is forbidden on the simply connected Calabi–Yau threefold, or to force suitable collar representatives in the first place. Neither step follows here. In particular, abundance of rational isotropic rays for a large radical does not imply that those rays possess the required smooth representatives or that the local flow extends across their essential sets.
