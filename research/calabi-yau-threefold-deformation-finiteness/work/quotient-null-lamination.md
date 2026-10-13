# A woven second-Chern current and common null disks

Date: 2026-10-12. Status: new derived dynamic mechanism with a complete argument; no global holomorphic foliation or compact null curve is obtained.

The residual hyperbolic automorphism has individually laminar Green currents even though its dynamical degrees satisfy \(d_1=d_2>1\). Their product has a separate construction as a limit of smooth complete-intersection curves whose tangent-lift volumes are controlled. This proves that the product is a woven curve current on the \(c_2\) ray. Its local curve plaques are simultaneously harmonic for every member of any prescribed countable family of bounded-potential positive currents whose classes lie in the Chern-null hyperplane.

## Setting

Use the residual setting and the notation of [quotient-null-foliation.md](quotient-null-foliation.md). Thus \(X\) is a smooth projective strict Calabi–Yau threefold with finite fundamental group, \(K_X\simeq\mathcal O_X\), and
\[
V=H^2(X,\mathbb R)=N^1(X)_{\mathbb R},\qquad
W=\ker\bigl(c_2(X)\cdot-\bigr).
\]
The intersection cubic factors as \(F=cQ\), where \(c(v)=c_2(X)\cdot v\), and \(q=Q|_W\) has signature \((1,2)\). If \(B\) is its polarization, then
\[
uv=\frac{B(u,v)}3c_2(X)\qquad(u,v\in W).
\tag{1}
\]

Choose an actual hyperbolic automorphism \(g\), replacing it by a positive power as in the preceding note. Its action on \(V\) is semisimple, with eigenvalues
\[
\lambda,\lambda^{-1},1,1,\qquad \lambda>1.
\tag{2}
\]
Fix a very ample divisor \(H\), and decompose its class as
\[
H=H_0+u_++u_-,\qquad
g^*H_0=H_0,\qquad g^*u_\pm=\lambda^{\pm1}u_\pm.
\tag{3}
\]
Both \(u_\pm\) are nonzero nef future-null classes in \(W\), and \(B(u_+,u_-)>0\). Write
\[
\kappa=\frac{B(u_+,u_-)}3>0.
\tag{4}
\]

Let \(\theta\) be a Fubini–Study form in \(c_1(H)\). The earlier Green-current construction gives
\[
\alpha_n=\lambda^{-n}(g^n)^*\theta\longrightarrow T_+,\qquad
\beta_n=\lambda^{-n}(g^{-n})^*\theta\longrightarrow T_-,
\tag{5}
\]
with convergence of suitable local potentials uniformly. The limits have Hölder potentials and satisfy
\[
[T_\pm]=u_\pm,\qquad T_\pm^2=0,\qquad
R:=T_+\wedge T_-\ne0,\qquad [R]=\kappa c_2(X).
\tag{6}
\]
These facts are already proved in the preceding note; the new issue is the geometric structure of these currents.

## The norm on total cohomology

The curvature criterion used below is normalized by the operator norm on total cohomology, not only on \(H^{1,1}\). That distinction matters because \(d_1=d_2=\lambda\).

**Lemma.** A norm on \(H^*(X,\mathbb C)\) can be chosen for which
\[
\|(g^n)^*\|=\lambda^n\qquad(n\ge0).
\tag{7}
\]

**Proof.** The strict Calabi–Yau assumptions give \(H^1=H^5=0\). Consequently all of \(H^3\) is primitive: the Lefschetz operator maps it into the zero group \(H^5\). The intersection pairing and the Hodge decomposition therefore give a positive-definite Hodge Hermitian form on \(H^3\), preserved by \(g^*\). Its powers are unitary on this summand. The action on \(H^4\) is dual to that on \(H^2\), hence is semisimple with the same eigenvalue moduli as (2). The action on \(H^0\) and \(H^6\) is the identity. Choose orthonormal eigenbases on the even-degree summands and the invariant Hodge norm on \(H^3\). Their orthogonal direct sum gives (7). \(\square\)

The action on total cohomology is not simple in the sense of the main theorem of de Thélin–Dinh: the eigenvalue \(\lambda\) occurs in both \(H^2\) and \(H^4\). We use their individual propositions, whose hypotheses are weaker.

## Individual laminarity

The two exact primary inputs are [de Thélin–Dinh, *Dynamics of automorphisms on compact Kähler manifolds*, Proposition 3.1 and Proposition 2.4](https://arxiv.org/html/1009.5796#S3):

* For a holomorphic automorphism of a compact Kähler manifold and a smooth submanifold \(M\), every limit of its pullbacks normalized by the norm on total cohomology is woven. Proposition 3.1 has no simple-action hypothesis.
* A woven positive closed \((1,1)\)-current is laminar if its potentials are integrable against the current and its self-product is zero.

**Proposition.** Both \(T_+\) and \(T_-\) are laminar.

**Proof.** Choose a smooth divisor \(H_a\in|H|\), and write
\[
[H_a]=\theta+dd^cu_a,\qquad u_a\in L^1(X).
\tag{8}
\]
A nonzero holomorphic volume form \(\Omega\) satisfies \(g^*\Omega=\zeta\Omega\), with \(|\zeta|=1\): integration of \(\Omega\wedge\overline\Omega\) proves the modulus assertion. Thus the associated smooth positive volume form \(dV\) is \(g\)-invariant, and
\[
\bigl\|\lambda^{-n}u_a\circ g^n\bigr\|_{L^1(dV)}
=\lambda^{-n}\|u_a\|_{L^1(dV)}\longrightarrow0.
\tag{9}
\]
Equations (5), (8), and (9) give
\[
\lambda^{-n}(g^n)^*[H_a]\longrightarrow T_+.
\tag{10}
\]
By (7) and Proposition 3.1, \(T_+\) is woven. Its Hölder potentials satisfy the integrability hypothesis, and \(T_+^2=0\) by (6). Proposition 2.4 makes it laminar. Apply the same argument to \(g^{-1}\) for \(T_-\). \(\square\)

This proves individual laminarity without a uniqueness theorem for the measure of maximal entropy or a strict inequality between \(d_1\) and \(d_2\).

## A curve approximation to the product

Individual laminarity and bounded potentials do not, by themselves, identify a mixed Bedford–Taylor product with intersections of its chosen plaques. We therefore construct \(R\) directly from algebraic curves.

For hyperplanes \(a,b\) in the projective embedding defined by \(H\), put
\[
A_n=(g^n)^*H,\qquad B_n=(g^{-n})^*H,\qquad
C_n(a,b)=g^{-n}(H_a)\cap g^n(H_b).
\tag{11}
\]
For almost every fixed pair \((a,b)\), every \(C_n(a,b)\) is a smooth complete-intersection curve. Indeed, Bertini gives a Zariski-open full-measure set for each \(n\), and there are countably many \(n\).

**Proposition.** For almost every fixed pair \((a,b)\), with respect to the product Fubini–Study probability measure on the hyperplane parameter spaces,
\[
\lambda^{-2n}[C_n(a,b)]\longrightarrow R.
\tag{12}
\]

**Proof.** Use normalized hyperplane potentials
\[
u_a(x)=\log\frac{|\ell_a(Z(x))|}{\|a\|\,\|Z(x)\|}\le0,
\qquad [H_a]=\theta+dd^cu_a.
\tag{13}
\]
Unitary invariance of Fubini–Study measure gives a finite constant \(c_N\), independent of \(x\), such that
\[
\mathbb E_a|u_a(x)|=c_N.
\tag{14}
\]
Define
\[
\begin{aligned}
v_n(a)&=\lambda^{-n}u_a\circ g^n,&
S_n(a)&=\lambda^{-n}[g^{-n}(H_a)]
       =\alpha_n+dd^cv_n(a),\\
w_n(b)&=\lambda^{-n}u_b\circ g^{-n},&
U_n(b)&=\lambda^{-n}[g^n(H_b)]
       =\beta_n+dd^cw_n(b).
\end{aligned}
\tag{15}
\]
All these scalar potentials are nonpositive. The masses of \(\alpha_n,\beta_n,S_n(a),U_n(b)\), measured against a fixed Kähler form \(\omega\), are uniformly bounded; for the divisor currents the mass depends only on their cohomology class.

For pairs with proper intersection, the Poincaré–Lelong formula on the divisor gives
\[
\lambda^{-2n}[C_n]-\alpha_n\wedge\beta_n
=dd^c\bigl(v_n(a)U_n(b)\bigr)
+dd^c\bigl(w_n(b)\alpha_n\bigr).
\tag{16}
\]
The necessary integrability holds almost surely by the following estimate. Independence of \(a,b\), (14), and the uniform mass bound imply
\[
\begin{aligned}
\mathbb E_{a,b}\int_X|v_n(a)|\,U_n(b)\wedge\omega^2
&+\mathbb E_{a,b}\int_X|w_n(b)|\,\alpha_n\wedge\omega^2\\
&\le C\lambda^{-n}.
\end{aligned}
\tag{17}
\]
The right side is summable. Tonelli's theorem therefore gives, for almost every fixed pair, convergence to zero of the two nonnegative integrals in (17).

For any smooth \((1,1)\)-test form \(\eta\), its \(dd^c\) is bounded in absolute value by a constant times \(\omega^2\) on positive \((1,1)\)-currents. Testing (16) against \(\eta\) is consequently bounded by a constant depending on \(\eta\) times those two integrals. Thus the left side of (16) converges to zero as a current. The uniform local-potential convergence in (5) gives
\[
\alpha_n\wedge\beta_n\longrightarrow T_+\wedge T_-
\]
by Bedford–Taylor continuity under uniform convergence. This proves (12). \(\square\)

The conclusion is an almost-everywhere assertion for the parameter measure. The proof does not identify its exceptional set as a countable union of algebraic subsets.

## The tangent-lift bound

For a smooth curve \(C\subset X\), its tangent lift
\[
\widetilde C=\{(x,T_xC):x\in C\}\subset\mathbb P(T_X)
\tag{18}
\]
uses the projectivization parametrizing lines. If \(\zeta=c_1(\mathcal O_{\mathbb P(T_X)}(1))\), then
\[
\zeta\cdot\widetilde C=\deg K_C.
\tag{19}
\]
Indeed the tautological line restricts to \(T_C\). For sufficiently large fixed \(m\), the class
\[
\zeta+m\pi^*H
\tag{20}
\]
is ample and has a Kähler representative on \(\mathbb P(T_X)\).

**Proposition.** The current \(R\) is woven.

**Proof.** Fix one pair for which (12) holds and all \(C_n\) are smooth. From (1), (3), and (4),
\[
\lambda^{-2n}[C_n]=\lambda^{-2n}A_nB_n
\longrightarrow u_+u_-=\kappa c_2(X)
\]
in cohomology. Hence
\[
H\cdot C_n\asymp\lambda^{2n}.
\tag{21}
\]
Here \(H\cdot c_2(X)>0\).

Adjunction and \(K_X\simeq\mathcal O_X\) give
\[
\deg K_{C_n}=(A_n+B_n)A_nB_n.
\tag{22}
\]
The first square is
\[
A_n^2=(g^n)^*(H^2),
\]
whose norm in \(H^4\) is \(O(\lambda^n)\) by (7); also \(\|B_n\|=O(\lambda^n)\). Therefore \(A_n^2B_n=O(\lambda^{2n})\), and the same argument treats \(A_nB_n^2\). Thus (22) is \(O(\lambda^{2n})\). Equations (19)–(22) show
\[
\operatorname{vol}(\widetilde C_n)=O(\lambda^{2n})
=O\bigl(\operatorname{vol}(C_n)\bigr).
\tag{23}
\]

The tangent-lift criterion is [de Thélin–Dinh, Theorem 2.2](https://arxiv.org/html/1009.5796#S2), citing [de Thélin, *Un critère de laminarité locale en dimension quelconque*](https://arxiv.org/abs/math/0512028). It says that limits of normalized smooth submanifold currents are woven when the tangent-lift volume is bounded by the submanifold volume. Restrict (23) to coordinate charts; on any chart where the normalized limit is nonzero, the local volume has the same order along suitable relatively compact domains. The global lift-volume bound controls the corresponding local Grassmannian lift. Applying the criterion and (12) proves that \(R\) is woven. \(\square\)

This conclusion is obtained without asserting that the particular laminar representations of \(T_+\) and \(T_-\) intersect geometrically. Nor is laminarity of the resulting \((2,2)\)-current asserted.

## A simultaneous harmonic disk

**Theorem.** Let \(\{P_j\}_{j\ge1}\) be any prescribed finite or countable family of positive closed \((1,1)\)-currents with locally bounded potentials and with classes in \(W\). There is a nonzero local woven graph subcurrent of \(R\) whose almost every curve plaque is harmonic for the local potentials of every \(P_j\).

In particular, this applies to the three Hölder currents representing the linearly independent integral classes \(D_1,D_2,D_3\) constructed in [quotient-null-foliation.md](quotient-null-foliation.md#an-integral-relative-interior-class).

**Proof.** Since \(P_j\) has locally bounded potentials, \(P_j\wedge R\) is a well-defined positive measure. Its total mass is
\[
\int_XP_j\wedge R
=\kappa\,c_2(X)\cdot[P_j]=0.
\tag{24}
\]
Consequently \(P_j\wedge R=0\) for every \(j\).

The local graphical description of a woven current, [de Thélin–Dinh, Proposition 2.1](https://arxiv.org/html/1009.5796#S2), supplies a nonzero positive local subcurrent
\[
S=\int[\Gamma_a]\,d\nu(a)\le R|_U
\tag{25}
\]
on a small cube \(U\). Shrinking the cube and selecting a nonzero graph family if necessary, its plaques extend across the smaller cube's closure; thus their integration currents, and \(S\), are closed on \(U\). This is a local selection of uniformly controlled graphs, not an assertion of uniform laminarity of \(R\).

Let \(p_j\) be a locally bounded plurisubharmonic potential of \(P_j\) on \(U\). Positivity and (24) give
\[
0\le P_j\wedge S\le P_j\wedge R=0.
\tag{26}
\]
Boundedness permits Fubini and distributional differentiation in (25):
\[
P_j\wedge S
=\int (\iota_a)_*
  \bigl(dd^c(p_j|_{\Gamma_a})\bigr)\,d\nu(a).
\tag{27}
\]
Every integrand is positive. Thus \(dd^c(p_j|_{\Gamma_a})=0\) for almost every plaque. Intersecting these full-measure sets over the countable index \(j\) proves simultaneous harmonicity. Restricting any such plaque to a small coordinate disk gives a nonconstant holomorphic disk with the asserted property. \(\square\)

The argument uses bounded potentials essentially at the restriction and product step. The previously proved vanishing of Lelong numbers for arbitrary positive currents does not, by itself, supply that boundedness.

## The remaining global step

The resulting disks are local analytic curves. Their continuation need not be compact, of finite total area, or algebraic. Woven plaques can meet one another, and the construction does not extend their tangent directions to a coherent rank-one subsheaf of \(T_X\). Hence it gives neither a global holomorphic foliation nor a covering algebraic family of null curves.

The genus bound has the same order as the curve area; their ratio is not shown to tend to zero. It therefore supplies no Ahlfors or parabolic-leaf conclusion and no entire curve.

There is also no atomic curve extraction in this construction: \(R=T_+\wedge T_-\) has locally bounded input potentials, and its trace measure \(R\wedge\omega\) does not charge pluripolar sets. In particular, it does not acquire an integration-current atom on an algebraic curve merely from its woven representation. A new compactness, continuation, or algebraization argument is still needed to turn the common local harmonic disks into one of the projective null curves studied in [quotient-null-curve.md](quotient-null-curve.md).

## Subsequent development

[Canonical current](quotient-null-canonical.md) and [canonical square](quotient-null-canonical-square.md) construct an approach-independent, equivariant boundary current and its normalized \(c_2\)-square. [Woven square](quotient-null-woven-square.md) extends the curve-approximation mechanism to every bounded positive representative in an integral or rational nef class of numerical dimension two. In particular, the canonical square has common null plaques for any prescribed countable collection of bounded positive null currents. Every supported canonical-square plaque meeting a supported Green hypersurface is contained in it as a germ; two transverse such hypersurfaces therefore determine its tangent at that point.

This comparison does not prove that canonical mass is carried by the transverse Green intersections. It supplies neither moderation nor mutual absolute continuity with the orbit square, and it does not promote the canonical woven current to a laminar current or a coherent foliation. The complementary [obstacle](quotient-null-boundary-obstacle.md), [nonzero-defect](quotient-null-boundary-regularity.md), and [multiplier](quotient-null-ricci-multiplier.md) results constrain the canonical current through its Ricci-flat origin but do not close that geometric gap.
