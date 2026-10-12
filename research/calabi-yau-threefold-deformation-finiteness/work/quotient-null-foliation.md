# Hölder metric on the null face

Date: 2026-10-12. Status: derived analytic strengthening of the residual case; no foliation or nonvanishing theorem is claimed.

The actual non-virtually-cyclic automorphism group supplies an integral relative-interior null class with a positive curvature current having Hölder potentials. Consequently the collapsing Ricci-flat metrics in this class have uniformly bounded normalized potentials. This regularity follows from dynamics and does not require semiampleness.

## Setting

Retain the residual setting of [quotient-null-nonvanishing.md](quotient-null-nonvanishing.md). Thus \(X\) is a smooth projective Calabi–Yau threefold with finite fundamental group,
\[
V=N^1(X)_{\mathbb R},\quad \dim V=4,\quad
F(v)=v^3=c(v)Q(v),\quad c(v)=c_2(X)\cdot v,
\]
and \(W=\ker c\) has dimension three. The quadratic form \(q=Q|_W\) has signature \((1,2)\); write \(B\) for its polarization, with \(B(w,w)=q(w)\). The cone
\[
K=\operatorname{Nef}(X)\cap W
\]
spans \(W\). The image \(\Gamma\) of actual automorphisms in \(\operatorname{GL}(V)\) is not virtually cyclic. The previous argument produces this actual action from the generic cone action; that transfer is an input here.

Polarization gives
\[
uv=\frac{B(u,v)}3c_2(X)\quad(u,v\in W),\qquad uvw=0\quad(u,v,w\in W).
\tag{1}
\]
The first equality holds in real degree-four cohomology as well as numerical curve space: on this threefold \(H^2(X,\mathbb R)=N^1(X)_{\mathbb R}\), and Poincaré duality detects degree-four classes by pairing with \(H^2\).

The earlier result implies that every integral relative-interior class in \(K\) has numerical dimension two, nef dimension three, and no sections in any positive multiple. There is no effective \(c_2\)-null divisor.

## An integral class from one automorphism

Choose a hyperbolic element of \(\Gamma\), represented by an actual automorphism \(g\). After squaring, its eigenvalues on \(V\) are
\[
\lambda,\lambda^{-1},1,1,\qquad \lambda>1.
\]
The action is semisimple. Indeed its action on \(W\) is hyperbolic Lorentzian, and the line \(W^{\perp_Q}\) supplies an invariant complement: its unique vector \(e\) with \(c(e)=1\) is fixed. Put
\[
a=\lambda+\lambda^{-1}\in\mathbb Z,\qquad a>2.
\]
Integrality follows from the characteristic polynomial \((t-1)^2(t^2-at+1)\).

For an integral ample class \(H\), write its eigenspace decomposition as
\[
H=H_0+u_++u_-,\qquad g^*u_\pm=\lambda^{\pm1}u_\pm.
\]
Both \(u_+\) and \(u_-\) are nonzero nef classes, obtained as the limits of \(\lambda^{-n}(g^{\pm n})^*H\). They lie in \(W\), satisfy \(q(u_\pm)=0\), and are on distinct rays of the same positive cone. Therefore \(B(u_+,u_-)>0\). Define
\[
D_g=\bigl(g^*+(g^{-1})^*-2\operatorname{id}\bigr)H
=(a-2)(u_++u_-).
\tag{2}
\]
This is an integral nef class in \(W\), with \(q(D_g)>0\) and \(\nu(D_g)=2\). It need not individually be a relative-interior point of the full cone \(K\).

## Hölder Green current

The required primary dynamic input is [Dinh–Sibony, *Green currents for holomorphic automorphisms of compact Kähler manifolds*, Corollary 3.5 and Remark 3.6, p.20](https://arxiv.org/pdf/math/0311322#page=20). It gives positive closed eigen-currents with Hölder potentials for positive-entropy automorphisms. Here the expanding eigenspace is one-dimensional, so applying it to \(g\) and \(g^{-1}\), and rescaling, gives
\[
[T_\pm]=u_\pm,\qquad g^*T_\pm=\lambda^{\pm1}T_\pm.
\tag{3}
\]

There is also a direct proof of the needed regularity in this spectral situation. Choose a smooth closed real representative \(\theta_+\) of \(u_+\), and a smooth real \(v_+\) with
\[
g^*\theta_+=\lambda\theta_++dd^cv_+.
\]
Then
\[
\varphi_+=\sum_{j\ge0}\lambda^{-j-1}v_+\circ g^j
\tag{4}
\]
converges uniformly. If \(M\ge1\) is a Lipschitz constant for \(g\), its series of \(\alpha\)-Hölder seminorms converges whenever \(0<\alpha\le1\) and \(M^\alpha<\lambda\). Thus \(\varphi_+\) is Hölder and
\[
T_+=\theta_++dd^c\varphi_+
\]
is an eigen-current.

To see positivity directly, choose smooth representatives of the other eigenspace components so that their sum with \(\theta_+\) is a Kähler representative of \(H\). Under normalized pullback \(\lambda^{-n}(g^n)^*\), the potential coming from the fixed component has sup norm \(O(n\lambda^{-n})\); that from the contracting component has sup norm \(O(\lambda^{-n})\). The expanding component converges to (4). Hence \(T_+\) is the weak limit of positive forms. The same construction with \(g^{-1}\) gives \(T_-\).

It follows from (2) that
\[
T_g=(a-2)(T_++T_-)
\tag{5}
\]
is a positive closed current with Hölder potentials in the integral class \(D_g\). Equivalently, the corresponding line bundle has a singular Hermitian metric whose local weights are Hölder and whose curvature is semipositive. Every positive tensor power has trivial multiplier ideal.

## An integral relative-interior class

**Proposition.** There is an integral \(D\in\operatorname{relint}K\) which admits a positive closed current with Hölder potentials. In fact three linearly independent integral nef classes in \(W\) can be chosen with this property, so their positive span is an open simplicial cone inside \(K\).

**Proof.** The span of the \(\Gamma\)-orbit of the timelike vector \(D_g\) is all of \(W\). Otherwise this invariant span has dimension one or two and contains a timelike vector. In dimension one the group fixes a timelike ray and its discrete integral image is finite. In dimension two its orthogonal complement is a negative line; after passing to finite index the group embeds in a discrete subgroup of \(O(1,1)\), which is virtually cyclic. Both contradict the hypothesis on \(\Gamma\).

Choose actual automorphisms \(h_1,h_2,h_3\) such that
\[
D_i=h_i^*D_g\quad(1\le i\le3)
\]
are linearly independent. Each is integral and nef and has the positive Hölder representative \(h_i^*T_g\). Their sum
\[
D=D_1+D_2+D_3
\tag{6}
\]
is an interior point of their full-dimensional simplicial cone, hence a relative-interior point of \(K\). The finite sum of the three currents remains Hölder, after choosing the smallest of their Hölder exponents. \(\square\)

This argument is valid separately on every member on which the actual non-virtually-cyclic group has been established.

## A positive representative of the second Chern class

All the currents in this note have locally bounded potentials, so their Bedford–Taylor products are defined, positive, and represent the products of their cohomology classes. By (1),
\[
T_+^2=T_-^2=0.
\tag{7}
\]
Indeed each positive \((2,2)\)-current in (7) has zero cohomology class and therefore zero mass against a Kähler form. On the other hand
\[
R_g=T_+\wedge T_-\ne0,\qquad
[R_g]=\frac{B(u_+,u_-)}3c_2(X),\qquad g^*R_g=R_g.
\tag{8}
\]
Thus the \(c_2\) ray has a nonzero positive closed dynamic representative. Moreover
\[
T_g^2=2(a-2)^2R_g,\qquad T_g^3=0.
\tag{9}
\]

More generally, take any finite collection of Green currents obtained from actual hyperbolic automorphisms or their pullbacks. Every triple wedge is zero, since it is a positive measure with total mass given by a cubic product of three classes in \(W\). For a positive sum \(T\) representing the class (6),
\[
T^3=0,\qquad T^2\ne0.
\tag{10}
\]
Distinct future null eigenclasses have nonzero pairwise products. These are statements about currents and their products; (10) does not assert the existence of a smooth differential form of rank two.

If \(C\) is a \(D\)-null curve, pull the metric on \(D\) back to the normalization of \(C\). Its curvature is a positive measure of total mass \(D\cdot C=0\), so it is identically zero. The restricted metric is flat. For the sum in (6), each summand likewise restricts to zero curvature on this curve.

## Uniform potential in the collapsing Ricci-flat family

Fix a smooth representative \(\alpha\) of \(D\) and a Kähler form \(\omega\). Normalize the Ricci-flat metrics by
\[
\omega_\varepsilon=\alpha+\varepsilon\omega+dd^c\phi_\varepsilon,
\qquad \sup_X\phi_\varepsilon=0.
\]
Then
\[
\sup_{0<\varepsilon\le\varepsilon_0}\|\phi_\varepsilon\|_{L^\infty(X)}<\infty.
\tag{11}
\]
This follows from [Tosatti, *Semipositive line bundles and (1,1)-classes*, Theorem 4.4](https://arxiv.org/html/2309.00580v1#S4.SS2): for a fixed smooth Monge–Ampère density and any nef class, boundedness of a positive potential is equivalent to a uniform sup norm bound for these normalized solutions. The theorem applies to the Ricci-flat density without a semiampleness assumption. Equation (5), followed by (6), supplies its hypothesis.

The same conclusion holds for every class in the positive simplicial cone constructed above. This is a genuine additional regularity condition on the residual geometry.

## Remaining geometric step

The new analytic data are a rational interior class with a Hölder semipositive metric, an invariant positive \(c_2\)-current, and the uniform estimate (11). One still needs a theorem turning these data, together with the non-elementary actual automorphism action, into either nonvanishing or an algebraic family of null curves.

The usual smooth Monge–Ampère kernel argument is not supplied by Hölder potentials. Products in (10) do not define a smooth rank-two distribution or a holomorphic foliation. Smoothness cannot be inferred merely from the Green construction: the same [Tosatti survey, Theorem 3.9 and its discussion](https://arxiv.org/html/2309.00580v1#S3.SS5) describes K3 Green classes with Hölder potentials that admit no smooth semipositive representative.

Trivial multiplier ideals make hard Lefschetz available without an ideal correction, but do not by themselves force a section in this Euler-zero setting. No contradiction is obtained from (11) alone.

There is a direct local obstruction to inferring a common holomorphic foliation from the wedge identities alone. On the unit ball \(U\subset\mathbb C^3\), choose
\[
\frac1{\sqrt3}<b<\frac1{\sqrt2},\qquad
v_i(z)=\max\{\operatorname{Re}z_i-b,0\},\qquad S_i=dd^cv_i.
\]
These are positive closed currents with Lipschitz potentials. Each \(S_i^2=0\). Every pairwise product is nonzero because the corresponding two supporting real hypersurfaces meet inside \(U\). The triple product is zero because \(3b^2>1\) makes the intersection of all three supports empty. Nevertheless no nonzero holomorphic line field annihilates all three currents: if \(\sum f_i\partial/\partial z_i\) is a local holomorphic generator, annihilating \(S_i\) forces \(f_i\) to vanish on the open real hypersurface \(\{\operatorname{Re}z_i=b\}\); holomorphic uniqueness and continuation then force \(f_i\equiv0\). The same argument applies off the analytic singular set of a saturated holomorphic rank-one subsheaf. This example is neither compact nor dynamical; it isolates the additional global input a foliation argument needs.

## A separate recent source lead

A new October 3, 2026 preprint, *Numerical Semiampleness of Nef Adjoint Divisors*, claims a theorem that would independently remove the residual case. Its [Theorem 5.1, source `geometry.tex`](https://github.com/openai/math/blob/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/geometry.tex) has these hypotheses: \(n\ge2\), the inductive assertions \((P_j)\) for \(j<n\), a projective \(\mathbb Q\)-factorial terminal complex \(n\)-fold with \(K_X\sim0\), and a nef Cartier divisor \(L\) with \(n(L)=n\). Its claimed conclusion is that \(L\) is big. In our dimension-three situation, the asserted conclusion \(n(D)=3\Rightarrow D^3>0\) would immediately contradict the residual \(D^3=0\).

This is recorded as an unverified new claim, not used in any proof above. Its new argument uses moving-center jet estimates, a two-slot projective-bundle construction in Proposition 5.3, and a Frobenius determinant comparison in [Theorem 6.1, `frobenius.tex`](https://github.com/openai/math/blob/main/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/frobenius.tex). Several moving-center inputs come from a companion log-abundance manuscript. A focused source read has not independently established that package.
