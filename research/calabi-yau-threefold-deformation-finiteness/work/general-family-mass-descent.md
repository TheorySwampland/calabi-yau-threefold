# Rigidity and obstruction in family mass descent

Subsequent update: the [stable-factor reconstruction theorem](general-partner-factor-reconstruction.md) gives an actual equivalence, and hence strict mass descent, for a global injective stable factor family with nonzero three-form and minimal self-Ext dimension outside codimension two. It bypasses the spherical counit estimate under those hypotheses. Global extension, injectivity and divisorial or generic excess deformation remain open; the obstructions below continue to apply to arbitrary factors and twists.

## Result

The new general result is that a generic HN gluing inside one heart has no extension modulus: fixing its two sides determines the simple middle object uniquely. A second result obstructs spherical-functor descent: a spherical functor from a surface to a Calabi–Yau threefold has a twist fixing every image of a source point, so no power of that twist deletes such a stable HN head. Finally, actual curve-ideal equivalences show how pairwise Ext orthogonality can be lost by a factor and restored by the unique extension.

These results do not give a uniform upper bound for optimized point-image mass, and no family of partners with divergent optimized height is constructed. None of the arguments below uses the 2026 stability preprints. Applying the earlier finite-mass-sublevel theorem still requires its full \(K_{\mathrm{num}}\) support and mass–Hom assumptions. No identification of distinguished components under arbitrary equivalences is inferred.

## Generic extension rigidity

Let \(X\) be smooth projective and let \(Y\) be a smooth projective non-uniruled complex variety. Let
\[
\Phi:D^b(Y)\xrightarrow{\sim}D^b(X),\qquad E_y=\Phi(k(y)).
\]
Fix a Bridgeland stability condition \(\sigma\) on \(D^b(X)\). The following assertion is independent of its numerical support lattice.

**Theorem.** Choose \(y\in Y\) outside the union of all rational curves. Suppose an HN cut of \(E_y\) is a short exact sequence in one heart:
\[
0\longrightarrow A\longrightarrow E_y\longrightarrow B\longrightarrow0,
\qquad
\phi_\sigma^-(A)>\phi_\sigma^+(B),
\tag{1}
\]
with \(A,B\ne0\). Then
\[
\operatorname{Hom}(B,A)=0,\qquad
\dim\operatorname{Ext}^1(B,A)
=\dim\operatorname{End}(A)+\dim\operatorname{End}(B)-1.
\tag{2}
\]
For this fixed ordered pair \((A,B)\), there is exactly one isomorphism class of simple middle objects in extensions of the form (1).

The allowed \(y\) form a very general subset. The spaces of maps \(\mathbf P^1\to Y\) have countably many components, and non-uniruledness says that each evaluation image has proper closure. Smooth projective Calabi–Yau varieties are non-uniruled, so the theorem applies to the partners under consideration.

### Proof

Write \(E=E_y\). Phase separation gives \(\operatorname{Hom}(A,B)=0\). A nonzero \(f:B\to A\) would give a nonzero square-zero composite
\[
E\twoheadrightarrow B\xrightarrow{f}A\hookrightarrow E.
\]
The quotient is an epimorphism and the inclusion a monomorphism in the same heart, so the composite really is nonzero. This contradicts \(\operatorname{End}(E)=\mathbf C\). This is the step requiring the common-heart hypothesis.

Put \(V=\operatorname{Ext}^1(B,A)\) and \(G=\operatorname{Aut}(A)\times\operatorname{Aut}(B)\). The tautological extension class gives a perfect family of middle objects over the affine space \(V\). Every member has the same canonical HN cut: the HN phases of \(A\) all exceed those of \(B\). Two middle objects are isomorphic exactly when their extension classes lie in the same \(G\)-orbit.

Let \(\xi\in V\) represent (1). Apply the inverse Fourier–Mukai equivalence to the universal extension family. Its fiber at \(\xi\) is \(k(y)\). On a nonempty open neighborhood \(W\subset V\) of \(\xi\), openness of relative Tor amplitude and flatness makes this inverse family a flat family of length-one sheaves. Up to a base line bundle, it is consequently the point family of a morphism
\[
f:W\longrightarrow Y,\qquad f(\xi)=y.
\tag{3}
\]
This is local openness of the actual point locus; no stability-moduli boundedness is used.

For any \(w\in W\), restrict (3) to the affine line through \(\xi,w\). Its intersection with \(W\) is a nonempty open subset of the line. Properness extends its map to \(\mathbf P^1\). Since no rational curve passes through \(y\), that map is constant. Thus \(f(w)=y\) for every \(w\in W\), and \(W\subset G\cdot\xi\).

The stabilizer of \(\xi\) is \(\operatorname{Aut}(E)=\mathbf C^*\). The canonical cut is preserved by every automorphism, and \(\operatorname{Hom}(B,A)=0\) makes the lift of a compatible pair of automorphisms unique. Hence
\[
\dim(G\cdot\xi)=\dim\operatorname{End}(A)+\dim\operatorname{End}(B)-1.
\]
The orbit contains an open subset of \(V\), proving (2). Every other simple middle object has the same scalar stabilizer, so its orbit also has dimension \(\dim V\) and is open. Irreducibility of \(V\) permits at most one open orbit. This proves uniqueness.

### Consequence and limit

For two stable HN factors, (2) gives
\[
\dim\operatorname{Ext}^1(B,A)=1.
\tag{4}
\]
Thus a generic complete point family cannot move by varying the extension class while holding its stable factors fixed.

If relative HN factor families exist on a nonempty open subset of \(Y\), and their ordered isomorphism classes define a map to parameter spaces, the theorem makes the factor-pair map generically injective. In characteristic zero it is birational onto its image. This conditional statement does not supply relative HN families from fiberwise filtrations.

The theorem does not make either factor a point image or its image an entire moduli component. It also does not apply automatically to an HN filtration whose factors lie in no common heart.

## A spherical twist acts by source dimension

Let \(B,X\) be smooth projective, with \(X\) a Calabi–Yau threefold. Let \(F:D^b(B)\to D^b(X)\) be spherical, with left and right adjoints \(L,R\). Use the unshifted conventions
\[
C=\operatorname{Cone}(\mathrm{id}\to RF),\qquad
T=\operatorname{Cone}(FR\to\mathrm{id}).
\]
The spherical identities are \(R\simeq CL\) and \(TF\simeq FC[1]\); see Addington, [*New derived symmetries of some hyperkähler varieties*](https://content.algebraicgeometry.nl/2016-2/2016-2-011.pdf), §§2.1–2.3.

Serre adjunction gives \(R=S_BLS_X^{-1}\). Taking right adjoints of \(R=CL\), and using that \(C\) commutes with \(S_B\), yields \(S_XFC\simeq FS_B\). Since \(S_X=[3]\),
\[
TF\simeq FS_B[-2].
\tag{5}
\]
Consequently, if \(d=\dim B\) and \(A=F(k(z))\ne0\), then
\[
T(A)\simeq A[d-2].
\tag{6}
\]
Pairwise orthogonality of the family \(F(k(z))\) is not required.

**Surface-source obstruction.** If \(d=2\), every \(T^n\) fixes \(A\). Suppose \(A\) is stable and is the top factor of an HN triangle
\[
A^{\oplus m}\longrightarrow E\longrightarrow Q,\qquad
m>0,\quad \phi_\sigma^+(Q)<\phi_\sigma(A).
\]
Then \(\operatorname{Hom}(A,E)\ne0\), whereas \(\operatorname{Hom}(A,Q)=0\). For every \(n\in\mathbf Z\),
\[
\operatorname{Hom}(A,T^nE)
\cong\operatorname{Hom}(T^{-n}A,E)
\cong\operatorname{Hom}(A,E)\ne0.
\]
Therefore \(T^n(E)\not\simeq Q\) for all integers \(n\). This excludes literal deletion of the head, not mass reduction that retains it. Formula (6) shifts source point images by \(-2\) for a point source and \(-1\) for a curve source; a surface source gives no phase shift.

### The exact mass estimate

More generally, suppose the HN-head morphism \(A=F(M)\to E\) has adjoint \(u:M\to RE\), and put \(K=\operatorname{Cone}(u)\). The octahedral axiom gives
\[
F(K)\longrightarrow Q\longrightarrow T(E).
\]
The triangle inequality for mass implies
\[
m_\sigma(T(E))
\le m_\sigma(E)-m_\sigma(A)+m_\sigma(F(K)).
\tag{7}
\]
Thus \(m_\sigma(F(K))<m_\sigma(A)\) is a sufficient descent estimate. Sphericality alone does not establish it. Identifying the HN inclusion with a counit would amount to controlling this error object \(K\), rather than merely constructing a spherical functor.

## Rank-one realization and the adjoint gap

Let \(X\subset\mathbf P^4\) be a smooth quintic, and \(i:D\hookrightarrow X\) a smooth hyperplane section. Then \(\rho(X)=1\), while \(i_*\) is spherical with twist
\[
T_{i_*}=(-)\otimes\mathcal O_X(D).
\tag{8}
\]
This supplies a positive-dimensional spherical source without a fibration of \(X\). Postcomposing with \(T_{\mathcal O_X}\) gives another spherical functor
\[
U=T_{\mathcal O_X}\circ i_*,\qquad U(k(d))=I_d[1],
\]
whose source point images have full support on \(X\). Full support therefore does not force a geometric fibration.

The surface-source obstruction also occurs for an actual unstable point image. In the standard double-tilt convention, choose
\[
\alpha=\beta=1,\qquad a=1,\qquad b=0,
\]
and
\[
Z(E)=-\operatorname{ch}_3^\beta(E)
+aH^2\operatorname{ch}_1^\beta(E)
+i\left(H\operatorname{ch}_2^\beta(E)
-\frac{\alpha^2H^3}{2}\operatorname{ch}_0^\beta(E)\right).
\]
These parameters satisfy Li's quintic existence theorem, [*On stability conditions for the quintic threefold*](https://arxiv.org/html/1810.03434), Theorem 1.3. The object \(\mathcal O_X[1]\) is tilt-stable of tilt slope zero. Thus \(\mathcal O_X[2]\) belongs to the second heart and has negative real central charge. Explicitly,
\[
Z(k(d))=-1,\qquad Z(\mathcal O_X[1])=\frac{25}{6}.
\]
Therefore \(k(d)\) is stable of phase \(1\), while \(\mathcal O_X[1]\) is semistable of phase \(0\). The tilt and point-stability inputs are Bayer–Macrì–Stellari, [*The Space of Stability Conditions on Abelian Threefolds, and on some Calabi–Yau Threefolds*](https://arxiv.org/abs/1410.1585), Corollary 3.11 and Proposition 8.14. Consequently,
\[
k(d)\longrightarrow I_d[1]\longrightarrow\mathcal O_X[1]
\tag{9}
\]
is an HN triangle. Here \(I_d[1]=T_{\mathcal O_X}(k(d))\) is an actual point image, and \(k(d)=i_*(k(d))\) belongs to the surface functor image. No power of (8) deletes this head. For a quintic the four-dimensional Chern-character lattice is the full numerical lattice up to finite index, so no quotient-lattice support issue is being hidden.

This is failure of that specific operation, not of optimized mass selection: \(T_{\mathcal O_X}^{-1}\) returns the original point. Across the entire threefold point family the heads vary in dimension three; the fixed surface \(D\) captures only the heads indexed by \(d\in D\). Also, the phase gap in (9) is exactly one, so this example is not an application of the common-heart theorem above.

There is also an exact failure of automatic strict mass decrease at these same parameters. Choose instead a smooth \(D_2\in|2H|\). The shifted line bundle \(\mathcal O_X(2H)[1]\) lies in the second heart with charge \(-25/6\), so it is semistable of phase \(1\). Both outer terms of
\[
k(x)\longrightarrow I_x(2H)[1]\longrightarrow\mathcal O_X(2H)[1]
\]
have phase \(1\), making the middle term semistable. For the spherical divisor twist \(T_{D_2}=(-)\otimes\mathcal O_X(2H)\),
\[
m_\sigma(T_{D_2}(I_x[1]))=\frac{31}{6}=m_\sigma(I_x[1]).
\]
For \(x\in D_2\), the image of the surface functor contains the actual stable HN head, yet its twist preserves mass. This is an equality at the displayed stability condition; no neighborhood assertion is needed.

If a factor family descends as \(A_y=S_{f(y)}\otimes L_y\) along a proper morphism \(f\), its functor factors through \(Rf_*(-\otimes L)\). That pushforward is not automatically an adjoint of the family functor \(S\). A factorization available only on an open subset also requires extension before defining such a global functor. The counit required for a spherical twist is extra data. The full-support example \(U\) makes the distinction explicit: for \(x\notin D\),
\[
R_U(k(x))\simeq\mathcal O_D(D)[1].
\]
Indeed, \(T_{\mathcal O_X}^{-1}(k(x))|_D\simeq\mathcal O_D[2]\), and \(i^!=Li^*(-)\otimes\mathcal O_D(D)[-1]\). The adjoint image is supported on the whole surface, rather than at a point \(f(x)\).

## What orthogonality allows for a curve factor

Assume an actual equivalence has point images \(I_{C_y}\), where the \(C_y\) are smooth connected genus-\(g\) curves. Work at a member for which the Hilbert family is a smooth open three-dimensional family, so \(h^0(N_{C_y/X})=3\). Consider
\[
\mathcal O_{C_y}[-1]\longrightarrow I_{C_y}\longrightarrow\mathcal O_X.
\tag{10}
\]
The sheaf \(\mathcal O_{C_y}\) is Simpson-stable. No Bridgeland chamber making (10) an HN triangle is assumed here.

The extension is unique:
\[
\operatorname{Ext}^1(\mathcal O_X,\mathcal O_C[-1])
=H^0(C,\mathcal O_C)=\mathbf C.
\]
Yet its varying factor is not point-like for \(g>0\):
\[
0\longrightarrow H^1(C,\mathcal O_C)
\longrightarrow\operatorname{Ext}^1_X(\mathcal O_C,\mathcal O_C)
\longrightarrow H^0(C,N_{C/X})\longrightarrow0,
\]
so its \(\operatorname{Ext}^1\) dimension is \(g+3\). The extra \(g\) directions include the relative Picard variety. For a degree-zero line bundle on a smooth integral curve, a nonzero section forces triviality. Hence existence of (10) selects a Brill–Noether locus in the larger stable-sheaf family. The unique extension can reconstruct the point family without making its varying factor an entire moduli component.

For distinct members \(C,D\), full faithfulness gives \(R\operatorname{Hom}(I_C,I_D)=0\). Connectedness and strict Calabi–Yau cohomology give
\[
R\Gamma(I_C)\simeq H^1(\mathcal O_C)[-2]\oplus\mathbf C[-3].
\]
Apply \(\operatorname{Hom}(I_C,-)\) to the ideal sequence of \(D\), and use Serre duality. This identifies
\[
\operatorname{Ext}^1(I_C,\mathcal O_D)\simeq H^1(\mathcal O_C)^\vee.
\]
Applying \(\operatorname{Hom}(-,\mathcal O_D)\) to the ideal sequence of \(C\) now gives
\[
0\longrightarrow\operatorname{Ext}^1(\mathcal O_C,\mathcal O_D)
\longrightarrow H^1(\mathcal O_D)
\xrightarrow{u_{C,D}}H^1(\mathcal O_C)^\vee
\longrightarrow\operatorname{Ext}^2(\mathcal O_C,\mathcal O_D)
\longrightarrow0.
\tag{11}
\]
The preceding degree-zero map is an isomorphism because \(I_C\to\mathcal O_D\) is nonzero for distinct integral curves. The degree-zero and degree-three Ext groups between \(\mathcal O_C,\mathcal O_D\) vanish.

If \(C\cap D\) has scheme length \(\ell\), restrict the local Koszul complex of \(C\hookrightarrow X\) to the discrete valuation ring of \(D\). Its first and second Ext modules both have length \(\ell\). Their support is finite, so
\[
\dim\operatorname{Ext}^1(\mathcal O_C,\mathcal O_D)
=\dim\operatorname{Ext}^2(\mathcal O_C,\mathcal O_D)=\ell,
\qquad
\operatorname{corank}(u_{C,D})=\ell\le g.
\tag{12}
\]
Thus orthogonality of ideal point images permits nonzero pairwise Ext groups between their curve factors, cancelled by (11), and gives the geometric intersection bound (12). No generic-disjointness claim is needed: jumping fibers of the universal-curve evaluation map can invalidate a naive incidence-dimension argument.

## Selection gap

At a very general point, HN gluing in one heart supplies exactly one simple middle object for the fixed pair. A mass argument must therefore change the factor data through an actual equivalence; varying extension parameters does not give generic descent.

A surface-source twist can fix the proposed head, and a three-dimensional curve-factor image can be a Brill–Noether locus with extra deformation directions and nonzero pairwise Ext. The uniform error estimate in (7), or another reconstruction mechanism producing actual equivalences, remains missing. The optimized-height bound is unproved.
