# Derived defect comparison

## Status

Update, 2026-10-13: [serre-target-budget.md](serre-target-budget.md) gives a quadratic global bound for the punctual defect at fixed ample Chern pairing. It does not compare the two local lengths or contradict the fixed-node germs below; the missing Euler sign remains open.

There is no local inequality comparing the punctual singular-scheme defect with the cokernel of the persistent class, even for canonical nondicritical germs whose pure singular curve is a fixed reduced node and whose general curve points are all Kupka. The family below has

\[
\lambda=r,\qquad Q=0\qquad(r\ge1),
\]

while the pure curve and the generic transverse logarithmic type remain fixed.

The global vanishing hypotheses nevertheless yield a precise Serre-extension diagram. In the case where every generic curve point is Kupka, they determine a rank-two reflexive sheaf \(V\) with singularity sheaf \(Q\), and a natural morphism from the rank-four Atiyah extension of \(N\) to \(V\) whose cokernel is the original punctual defect. This distinguishes the two lengths and identifies the additional global comparison that remains missing.

These deductions are pending independent review. The local family is not a construction on a compact Calabi–Yau threefold with nonabundant nef normal bundle.

## Global setting

Use the residual setting of [Persistent Kupka curve](persistent-kupka-curve.md). Thus \(X\) is a smooth simply connected projective Calabi–Yau threefold, \(\mathcal F\) is a canonical nondicritical codimension-one foliation, and its normal bundle \(N\) is nonabundant nef of numerical dimension one with \(c_2(X)c_1(N)=0\). The available vanishings are

\[
H^q(X,N^m)=0\qquad(m\ne0).
\]

Write

\[
0\longrightarrow\mathcal F\longrightarrow T_X
\longrightarrow I_Z\otimes N\longrightarrow0,
\qquad
0\longrightarrow T\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_C\longrightarrow0,
\]

where \(C\) is the pure Cohen–Macaulay curve, \(T\) is the maximal zero-dimensional subsheaf, and \(\lambda=\operatorname{length}T\). The persistent class is

\[
\sigma\in H^0(C,M),\qquad M:=\omega_C\otimes N^{-1}|_C.
\]

For the global constructions in the next three subsections, assume that every generic associated point of \(C\) is Kupka. Then

\[
0\longrightarrow\mathcal O_C
\xrightarrow{\sigma}M\longrightarrow Q\longrightarrow0,
\qquad
e(X)=\operatorname{length}Q-\lambda.
\tag{1}
\]

This extra hypothesis is not asserted to hold in the unrestricted residual case.

## Two-term derived object

Compose \(\mathcal O_Z\to\mathcal O_C\) with multiplication by \(\sigma\), and consider the two-term complex

\[
\mathcal D_\sigma=[\mathcal O_Z\longrightarrow M],
\]

with terms in degrees \(-1,0\). Its cohomology sheaves are exactly

\[
\mathcal H^{-1}(\mathcal D_\sigma)=T,
\qquad
\mathcal H^0(\mathcal D_\sigma)=Q.
\tag{2}
\]

Thus \(\mathcal D_\sigma\) is supported at finitely many points in the derived sense, and

\[
\chi(X,\mathcal D_\sigma)=\operatorname{length}Q-\lambda=e(X).
\]

There is a local Koszul description of this map. Trivialize \(N\), choose the holomorphic volume form, and define the local vector field \(\theta\) by

\[
\iota_\theta\operatorname{vol}=d\omega.
\]

Integrability says \(\omega(\theta)=0\). Contraction with \(\theta\) therefore acts on the Koszul complex, and its map from top Koszul cohomology to the preceding cohomology is the map \(\mathcal O_Z\to M\) above, after the natural twists. Changing the local frame alters \(d\omega\) by a multiple of \(\omega\), which is a Koszul boundary, so the induced map is global.

Formula (2) does not supply a morphism \(T\to Q\). Since both sheaves have finite support, their higher cohomology vanishes and the hypercohomology of \(\mathcal D_\sigma\) simply retains \(H^0(T)\) in degree \(-1\) and \(H^0(Q)\) in degree zero. A sign or length inequality requires additional input.

## Serre extension

The local-to-global Ext sequence and the vanishings of \(H^1(X,N^{-1})\) and \(H^2(X,N^{-1})\) give an isomorphism

\[
\operatorname{Ext}^1_X(I_C\otimes N,\mathcal O_X)
\simeq
H^0\!\left(X,\mathcal E xt^1(I_C\otimes N,\mathcal O_X)\right)
\simeq H^0(C,M).
\tag{3}
\]

Indeed, \(\mathcal H om(I_C\otimes N,\mathcal O_X)=N^{-1}\), and the local sheaf Ext is \(M\) by codimension-two duality. Consequently \(\sigma\) determines a unique extension class

\[
0\longrightarrow\mathcal O_X
\longrightarrow V
\longrightarrow I_C\otimes N
\longrightarrow0.
\tag{4}
\]

The sheaf \(V\) is torsion-free of rank two and has determinant \(N\). At the generic points of \(C\), \(\sigma\) generates its dualizing module, so the local Serre construction is free there. At closed points, the depth lemma applied to (4) gives depth at least two. Thus \(V\) is reflexive.

Dualizing (4) gives

\[
0\longrightarrow N^{-1}\longrightarrow V^*
\longrightarrow\mathcal O_X
\xrightarrow{\sigma}M
\longrightarrow\mathcal E xt^1(V,\mathcal O_X)
\longrightarrow0.
\]

The middle map factors through \(\mathcal O_C\), and (1) therefore identifies

\[
\boxed{\mathcal E xt^1(V,\mathcal O_X)\simeq Q.}
\tag{5}
\]

In particular, \(Q\) measures the failure of this newly constructed sheaf \(V\) to be locally free. Its Chern classes satisfy

\[
c_1(V)=c_1(N),\qquad c_2(V)=[C],\qquad
c_3(V)=\operatorname{length}Q.
\]

The last equality also follows directly from (4), Riemann–Roch, \(N[C]=0\), and \(\operatorname{length}Q=-2\chi(\mathcal O_C)\).

## Atiyah diagram

Let

\[
q:T_X\longrightarrow I_Z\otimes N\hookrightarrow I_C\otimes N
\]

be the quotient map followed by inclusion. Pull (4) back along \(q\). The resulting sheaf \(A\) fits into

\[
0\longrightarrow\mathcal O_X\longrightarrow A
\longrightarrow T_X\longrightarrow0.
\tag{6}
\]

It is locally free because both end terms are locally free. Its extension class is the image of \(\sigma\) in \(H^1(X,\Omega_X^1)\).

This image is the first Chern class of \(N\), up to the overall convention for the conormal transition functions. One can compute it using local defining forms: their differentiated transition relation has the extra term \(d\log g_{ij}\), and these terms are the Čech cocycle for the extension. Equivalently, dualizing the foliation quotient gives

\[
0\longrightarrow N^{-1}\longrightarrow\Omega_X^1
\longrightarrow\mathcal F^*\longrightarrow M\longrightarrow0;
\]

the connecting image of \([d\omega]\) is represented by \(d\log g_{ij}\). This is the cocycle calculation in [Massri–Molinuevo–Quallbrunn, proof of Proposition 3.8](https://arxiv.org/pdf/1909.00724). Hence (6) is the Atiyah extension of \(N\), with a harmless sign change in the kernel identification if needed. Denote it by \(A_N\).

Since \(I_C/I_Z\simeq T\), the other projection from the pullback gives the exact sequence

\[
\boxed{
0\longrightarrow\mathcal F\longrightarrow A_N
\longrightarrow V\longrightarrow T\otimes N\longrightarrow0.
}
\tag{7}
\]

Its dual counterpart is

\[
\boxed{
0\longrightarrow V^*\longrightarrow A_N^*
\longrightarrow\mathcal F^*\longrightarrow Q\longrightarrow0.
}
\tag{8}
\]

To verify (8), put \(B=\operatorname{im}(A_N\to V)\). A finite-length sheaf on a smooth threefold has no sheaf Ext in degrees below three, so \(B^*=V^*\) and \(\mathcal E xt^1(B,\mathcal O_X)=\mathcal E xt^1(V,\mathcal O_X)=Q\). Dualize \(0\to\mathcal F\to A_N\to B\to0\).

Thus the two lengths have different sheaf-theoretic meanings:

* \(\lambda\) is the length of the cokernel of the natural morphism \(A_N\to V\).
* \(\operatorname{length}Q\) is the singularity length of its target \(V\), equivalently the cokernel length in the dual sequence (8).

The first transverse Bott jet provides a related interpretation: [Fazoli, Proposition 4.4](https://arxiv.org/pdf/2509.13510) identifies its projection image with the persistent ideal times the conormal line. Its projective-space instability theorem is not being applied to the present Calabi–Yau variety. The complete diagram (3)–(8) follows directly from the stated cohomology vanishings and duality.

## Local family

Fix an irrational number \(a\), for example \(a=\sqrt2\), and let \(r\ge1\). On the germ \((\mathbf C^3,0)\), put

\[
g=x^r+yz,
\qquad
\eta=\frac{dg}{g}-a\frac{dx}{x},
\qquad
\omega=xg\eta=x\,dg-a g\,dx.
\]

Explicitly,

\[
\omega=A\,dx+xz\,dy+xy\,dz,
\qquad
A=(r-a)x^r-a yz.
\tag{9}
\]

The form is integrable because \(\eta\) is closed. Its coefficient ideal has height two, so it defines a saturated codimension-one foliation with no divisorial zero.

### Pure curve and point defect

In \(R=\mathbf C\{x,y,z\}\), the singular ideal and its unmixed curve ideal are

\[
J=(A,xz,xy),\qquad I_C=(x,yz).
\]

The quotient \(R/I_C\) is the same reduced nodal curve for every \(r\). In \(R/J\), the relation

\[
yz=\frac{r-a}{a}x^r
\]

shows that \(T=I_C/J\) is generated by \(x\). Its relations are \(yx=zx=0\) and \(x^{r+1}=0\), and it has basis

\[
x,x^2,\ldots,x^r.
\]

Thus

\[
\operatorname{length}T=r.
\tag{10}
\]

This is an embedded defect at the node, not an isolated singular component disjoint from the curve.

### Persistent cokernel

Differentiating (9) gives

\[
d\omega=(1+a)(z\,dx\wedge dy+y\,dx\wedge dz).
\tag{11}
\]

With volume form \(dx\wedge dy\wedge dz\), this corresponds to the Koszul cycle

\[
s=(0,-y,z).
\]

The first Koszul homology for \((A,xz,xy)\) is generated by \([s]\), with exact annihilator \((x,A)=(x,yz)\). Here is a direct computation. The Koszul boundaries are generated by

\[
k_1=(xy,0,-A),\qquad
k_2=(xz,-A,0),\qquad
k_3=(0,xy,-xz).
\]

For any syzygy \(Ap+xzq+xyt=0\), reduction modulo \(x\) gives \(p=xh\). Dividing the relation by \(x\) and then reducing modulo \((y,z)\) gives \(h\in(y,z)\). Writing \(h=yv+zw\) shows that the syzygy is a combination of \(k_1,k_2,s\). Moreover,

\[
xs=-k_3,\qquad As=yk_2-zk_1.
\]

Conversely, if \(\ell s=h k_1+k k_2+j k_3\), its first coordinate gives \(yh+zk=0\), so \(h=zv\), \(k=-yv\). The second coordinate then gives \(\ell=-Av-jx\). This proves the asserted exact annihilator, and hence

\[
H_1(K(J))\simeq R/(x,yz)\cdot[s].
\]

By Koszul duality this is the canonical module of \(C\), up to the local trivial line factors. Equation (11) says that \(\sigma\) is a unit times its generator. Therefore

\[
\boxed{Q=0,\qquad\lambda=r.}
\tag{12}
\]

At every nonzero point of either branch of \(C\), (11) is nonzero, so both branches are generically Kupka. At the origin it vanishes. Thus \(Q=0\) does not detect every non-Kupka point on a singular reduced curve.

### Canonicity and nondicriticalness

Let \(B=(x=0)+(g=0)\). The pair \((\mathbf C^3,B)\) is log canonical near the origin. Indeed, adjunction to the smooth divisor \((x=0)\) gives the reduced crossing \((yz=0)\). Apply [Kawakita, inversion of adjunction theorem](https://arxiv.org/pdf/math/0511254), p. 1, published in Inventiones Mathematicae 167 (2007), 129–133.

Now let \(E\) be an exceptional divisor with centre in \(B\). The logarithmic residue of the pulled-back form \(\eta\) is

\[
\operatorname{ord}_E(g)-a\operatorname{ord}_E(x).
\]

It is nonzero: its two orders are nonnegative integers, at least one is positive, and \(a\) is irrational. Consequently \(\mu^*\omega\) vanishes along \(E\) to exactly order

\[
\operatorname{ord}_E(xg)-1.
\]

The foliation discrepancy is therefore

\[
a(E;\mathcal F)
=a(E;\mathbf C^3)-\operatorname{ord}_E(xg)+1
=A(E;\mathbf C^3,B)\ge0.
\tag{13}
\]

Away from \(B\), the foliation is regular. This proves canonicity. The same nonzero residue makes every exceptional divisor over a singular point invariant: at its general point, a saturated defining form is a nonzero multiple of \(dt\) modulo \(t\). Hence these germs are nondicritical as well.

There is also an elementary log-resolution check for the pair. Blow up \((x,y)=0\). In the chart \(x=yu\), its reduced total transform is

\[
y\,u\,(z+y^{r-1}u^r)=0,
\]

which has simple normal crossings. In the other chart \(y=xv\), it is

\[
x\,(vz+x^{r-1})=0.
\]

For \(r>1\), this is the same pair with exponent reduced by one; for \(r=1\), it is already simple normal crossings. Each blowup is log crepant, since its canonical discrepancy is one and the centre has boundary multiplicity two. Iteration gives the same log-canonicity conclusion used in (13).

### Fixed transverse data

At a general point of either branch, \(x\) and \(g\) are transverse coordinates. The defining closed form there is always

\[
\frac{dg}{g}-a\frac{dx}{x},
\]

independently of \(r\). In particular, the two transverse eigenvalues have fixed ratio \(a\), and their Baum–Bott residue is

\[
\frac{(1+a)^2}{a}.
\]

Thus the unbounded embedded length is invisible to the reduced curve, its generic transverse type, its generic residue, and \(Q\). Taking even \(r\) also respects the parity of the total defect required by the global Calabi–Yau Euler calculation.

## Consequence for the global comparison

The family rules out a functorial local injection \(T\hookrightarrow Q\), a pointwise inequality \(\operatorname{length}T\le\operatorname{length}Q\), and any such local bound determined only by the displayed curve and transverse data. In the Serre description, the target \(V\) is locally free for this family, while the cokernel of the morphism from the local Atiyah extension can have arbitrary length.

It does not rule out a global inequality on the residual Calabi–Yau threefold. The global nonabundance and nefness assumptions are absent from the local construction. A global closed rational defining form is already excluded in [Closed form cover exclusion](closed-form-cover-exclusion.md); the closed logarithmic description used here is only a description of the germ.

The global acyclicity has been fully used in (3) to identify and uniquely select the Serre extension. It does not make either \(I_C\otimes N\) or \(V\) acyclic, and it does not make the morphism \(A_N\to V\) surjective. A successful global comparison must control the degeneracy of that morphism, or impose another condition excluding or compensating the embedded local configurations above. No such bound is established here.
