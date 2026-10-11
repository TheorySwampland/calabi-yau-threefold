# Semistable abelian budget

## Status

This note proves a quantitative bound for an abelian surface fibration that is semistable on the original smooth Calabi–Yau threefold. The argument combines primary results in semistable Hodge theory with explicit local calculations. The derived theorem has not received an independent review.

No semistable base change is used. A fibration which becomes semistable only after changing the base or the total space is outside the theorem unless the resulting polarization and canonical bundle satisfy its hypotheses separately.

The subsequent [critical-locus budget](critical-locus-budget.md) gives a different original-model argument for arbitrary abelian-surface fibers: $\rho\le5c_2H+13$ for ample $H$, and $h^{2,1}\le8c_2H+13$ for very ample $H$. It uses the saturated differential and retains the residual critical scheme and multiplicity correction. The sharper identity, Euler sign, and Chern floor sixteen proved in this note remain specific to its semistable hypothesis.

## Theorem

Let \(X\) be a smooth projective complex threefold with
\[
K_X\simeq\mathcal O_X,
\qquad h^1(X,\mathcal O_X)=h^2(X,\mathcal O_X)=0.
\]
Let \(f:X\to\mathbf P^1\) be a surjective morphism with connected fibers whose smooth fibers are abelian surfaces. Assume that every fiber is reduced and has normal crossings: analytically, at every point, the map is one of
\[
t=x,\qquad t=xy,\qquad t=xyz.
\]
The irreducible components of a fiber need not be globally smooth; normal crossings here may include self-identification of branches.

Let \(Z\) be the reduced critical curve of \(f\), and let \(T\) be the total number of triple points of its singular fibers. Then
\[
\boxed{c_2(X)=[Z]\quad\text{in }\operatorname{CH}^2(X)_{\mathbf Q},}
\qquad
\boxed{\int_Xc_3(X)=T\ge0.}
\]
For every ample Cartier divisor \(H\), set \(c=c_2(X)\cdot H\). Then
\[
\boxed{h^{2,1}(X)\le h^{1,1}(X)=\rho(X)\le5c-3.}
\]
If \(H\) is very ample, then additionally
\[
\boxed{c_2(X)\cdot H\ge16.}
\]
In particular, a very ample polarization with \(c_2H=12\) cannot occur in this semistable abelian surface branch.

A semiample nef divisor \(D\) with \(\nu(D)=1\) and \(c_2D=0\) gives an abelian surface fibration after Stein factorization: the base has genus zero, and the general fiber has trivial canonical bundle and Euler number zero. The theorem applies when that fibration already has the stated semistable local form on \(X\).

## Logarithmic cotangent bundle

Let \(\Sigma\subset\mathbf P^1\) be the set of singular values, put \(U=\mathbf P^1\setminus\Sigma\), and write \(B=f^{-1}(\Sigma)\). Endow the source and base with the log structures determined by their boundaries. Set
\[
L=\Omega^1_{X/\mathbf P^1}(\log),
\qquad E=f_*L.
\]
The local diagonal models above make \(L\) a vector bundle of rank two. Its determinant is
\[
\det L
=\omega_X(B)\otimes f^*\omega_{\mathbf P^1}(\Sigma)^{-1}
=\omega_{X/\mathbf P^1}
=f^*\mathcal O_{\mathbf P^1}(2),
\]
because \(B=f^*\Sigma\).

The logarithmic Hodge–de Rham spectral sequence degenerates at its first page, its Hodge terms are locally free, and it computes the canonical extended Hodge filtration of the smooth family. Primary statements covering the log setting are [Illusie–Kato–Nakayama, Corollary 7.2, p.39](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms120101.pdf#page=39) and [Fujisawa–Nakayama, Definition 1.1 and Theorem 1.4(2), pp.2–3](https://arxiv.org/pdf/2307.03961#page=3). Their definition is local and therefore covers the normal crossing models used here. For the classical simple normal crossing formulation, see [Fujino, Theorems 3.1–3.2, pp.466–467](https://www.math.kyoto-u.ac.jp/~fujino/Higher.pdf#page=14), based on Steenbrink's construction.

Consequently, \(E\) is the rank-two \(F^1\) bundle of the canonical extension of \(R^1f_{U*}\mathbf C\). Also,
\[
f_*\det L=f_*\omega_{X/\mathbf P^1}=\mathcal O_{\mathbf P^1}(2)
\]
is the extended \(F^2\) line of \(R^2f_{U*}\mathbf C\).

Cup product gives an isomorphism of variations of Hodge structure
\[
\bigwedge^2R^1f_{U*}\mathbf C\simeq R^2f_{U*}\mathbf C,
\]
since every smooth fiber is an abelian surface. This does not require a section of \(f\). All local monodromies are unipotent, so the Deligne extension is compatible with tensor and exterior powers: its residue remains nilpotent under these operations. The extended Hodge filtration is functorial and compatible with cup product. Taking its highest Hodge piece therefore gives the natural isomorphism
\[
\det E\xrightarrow{\ \sim\ }f_*\det L=\mathcal O_{\mathbf P^1}(2).
\]

Consider evaluation \(f^*E\to L\). Its determinant is the composite
\[
f^*\det E\longrightarrow f^*f_*\det L\longrightarrow\det L.
\]
Both arrows are isomorphisms: the first was just proved, and the second is evaluation for the pulled-back line bundle \(f^*\mathcal O(2)\). Thus evaluation is everywhere invertible, and
\[
\boxed{L\simeq f^*E.}
\]
This proves the needed pullback statement directly on the original model; it does not assert that the model is a chosen toroidal compactification.

## Critical curve calculation

Differentiating \(f\) gives the exact sequence
\[
0\longrightarrow L^\vee\longrightarrow T_X
\xrightarrow{df}f^*T_{\mathbf P^1}
\longrightarrow\mathcal O_Z\otimes f^*T_{\mathbf P^1}
\longrightarrow0.
\]
The statement can be checked in the three local models. For \(t=xy\), the Jacobian ideal is \((x,y)\), and the kernel is generated by
\[
x\partial_x-y\partial_y,\qquad\partial_z.
\]
For \(t=xyz\), the Jacobian ideal is
\[
(xy,xz,yz),
\]
which is the reduced union of the three coordinate axes. The kernel is generated by
\[
x\partial_x-y\partial_y,\qquad x\partial_x-z\partial_z.
\]
These are precisely the relative logarithmic tangent fields. In particular, \(Z\) is a reduced curve, smooth except for ordinary spatial triple points.

Since \(L^\vee=f^*E^\vee\), the classes of both vector bundles on the ends come from the base curve. Their Chern characters in degree at least two vanish. The twist \(f^*T_{\mathbf P^1}|_Z\) is trivial on each disjoint fiberwise part of \(Z\). Hence in the Grothendieck group,
\[
[T_X]=[f^*E^\vee]+[f^*T_{\mathbf P^1}]-[\mathcal O_Z].
\]
Taking the degree-two Chern character and using \(c_1(X)=0\) gives
\[
-c_2(X)=\operatorname{ch}_2(T_X)
=-\operatorname{ch}_2(\mathcal O_Z)=-[Z].
\]
The degree-three part gives
\[
\frac12\int_Xc_3(X)=-\int_X\operatorname{ch}_3(\mathcal O_Z)
=-\chi(\mathcal O_Z),
\]
where the final equality follows from Riemann–Roch and \(c_1(X)=0\).

For an ample integral \(H\), if \(e\) denotes the number of irreducible components of \(Z\), positivity and integrality give
\[
e\le\sum_{C\subset Z}H\cdot C=c_2(X)\cdot H=c.
\]
No very ampleness is needed for this inequality.

## Local adjunction and Euler number

Let \(F\) be a singular fiber. Since \(K_X\simeq\mathcal O_X\) and \(F\) is a fiber, \(\omega_F\simeq\mathcal O_F\). On the normalization of \(F\), the canonical divisor plus its conductor is therefore trivial.

Let \(C\) be an irreducible component of the critical curve, let \(C^\nu\) be its normalization, and let \(n_C\) count the preimages on \(C^\nu\) of triple points, counting each local branch. Adjunction to the conductor gives
\[
\boxed{2g(C^\nu)-2+n_C=0.}
\]
This remains valid if the two local surface branches are globally exchanged: normalization of the conductor gives an étale double cover of \(C^\nu\), possibly disconnected, and the same degree identity descends by dividing by two. In the local model \(xyz=0\), each conductor branch acquires exactly one marked point at the triple point.

Thus each normalized critical component is either elliptic with no triple-point preimages, or rational with exactly two. Let \(e_{\mathrm{rat}}\) count the rational normalized components. Since every triple point has three branches,
\[
2e_{\mathrm{rat}}=3T.
\]
The normalization quotient of the local ring of three coordinate axes has length two. Therefore
\[
\chi(\mathcal O_Z)
=\sum_C\chi(\mathcal O_{C^\nu})-2T
=e_{\mathrm{rat}}-2T=-\frac T2.
\]
The critical curve calculation now yields
\[
\boxed{\int_Xc_3(X)=T.}
\]
In particular, \(T\) is even, and the Calabi–Yau Euler formula gives
\[
h^{2,1}(X)=\rho(X)-\frac T2\le\rho(X).
\]
This derivation does not need a classification of all Kulikov fiber configurations.

## Picard rank calculation

Write \(s=|\Sigma|\), and let \(r_p\) be the number of irreducible surface components of \(f^{-1}(p)\). The graph recording the components of a connected normal crossing fiber is connected. Each edge is represented by an irreducible double-curve component; self-intersection edges are allowed. Thus
\[
\sum_{p\in\Sigma}(r_p-1)\le e,
\qquad s\le e.
\]
The second inequality holds because every singular reduced normal crossing fiber has a nonempty double locus.

Put \(V=R^1f_{U*}\mathbf Q\), a local system of rank four. The global invariant cycle theorem identifies \(H^0(U,V)\) with the image of \(H^1(X,\mathbf Q)\) in the cohomology of a smooth fiber. Therefore
\[
H^0(U,V)=0.
\]
See [Deligne, Théorie de Hodge II, Theorem 4.1.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). In particular, \(s>0\): a local system on \(\mathbf P^1\) would be constant. Since \(U\) has the homotopy type of a graph,
\[
\dim H^1(U,V)=-\chi(U,V)=4s-8.
\]

Let \(X_U=f^{-1}(U)\). The Leray spectral sequence of the smooth proper map \(X_U\to U\) has only columns zero and one, so
\[
0\longrightarrow H^1(U,V)\longrightarrow H^2(X_U,\mathbf Q)
\longrightarrow H^0(U,R^2f_{U*}\mathbf Q)\longrightarrow0.
\]
The image of \(H^2(X,\mathbf Q)\) on a smooth abelian surface has dimension at most four, because all classes on \(X\) have Hodge type \((1,1)\) and an abelian surface has \(h^{1,1}=4\). It follows that
\[
\dim\operatorname{im}\bigl(H^2(X,\mathbf Q)\to H^2(X_U,\mathbf Q)\bigr)
\le4+(4s-8).
\]

Localization says that the kernel of this restriction is spanned by the classes of the irreducible components of the deleted fibers. There are \(\sum r_p\) such classes. The \(s\) total fibers are linearly equivalent, giving \(s-1\) independent relations among these generators. Hence
\[
\dim\ker\bigl(H^2(X,\mathbf Q)\to H^2(X_U,\mathbf Q)\bigr)
\le1+\sum_{p\in\Sigma}(r_p-1).
\]
Combining the estimates,
\[
\rho(X)=b_2(X)
\le4s-3+\sum_{p\in\Sigma}(r_p-1)
\le5e-3\le5c-3.
\]
Without the invariant-cycle refinement, the weaker bound \(5c+1\) follows merely from \(\dim H^0(U,V)\le4\). Thus the main fixed-Chern-degree mechanism is the critical-curve identity and localization, rather than a bound on the polarization degree of the generic abelian surface.

## Very ample lower bound

Let \(j:U\hookrightarrow\mathbf P^1\), and let \(T_p\) denote monodromy on \(V\) around \(p\in\Sigma\). Write
\[
t_p=\operatorname{rank}(T_p-I).
\]
For a semistable weight-one variation, \(N_p=\log T_p\) satisfies \(N_p^2=0\). It is infinitesimally symplectic, so its image is isotropic in a four-dimensional symplectic space. Consequently
\[
0\le t_p=\operatorname{rank}N_p\le2.
\]

The elementary constructible-sheaf Euler formula is
\[
\chi(\mathbf P^1,j_*V)
=4(2-s)+\sum_p\dim V^{T_p}
=8-\sum_p t_p.
\]
Its zeroth cohomology vanishes by global invariant cycles. Its second cohomology also vanishes: the exact sequence from \(j_!V\) to \(j_*V\) has a skyscraper quotient, so
\[
H^2(\mathbf P^1,j_*V)=H_c^2(U,V)
\simeq H^0(U,V^\vee)^\vee=0,
\]
using the polarization \(V\simeq V^\vee\) over \(\mathbf Q\). Therefore
\[
\boxed{\sum_p t_p=8+\dim H^1(\mathbf P^1,j_*V)\ge8.}
\]
In particular there are at least four singular fibers.

Now suppose that \(H\) is very ample, and put \(d_p=H\cdot Z_p\), where \(Z_p\) is the critical curve in the fiber over \(p\).

If there are no triple points in this fiber, local adjunction shows that every component of \(Z_p\) is a smooth elliptic curve. Such a curve has degree at least three in a projective embedding, so \(d_p\ge3\).

If there is a triple point, then \(d_p\ge4\). Indeed, the multiplicity of \(Z_p\) at that point is three. A reduced projective curve of total degree at most three with this multiplicity must be three lines through that point: equality between degree and multiplicity forces every component to be a line through the point, as seen by linear projection. Each of these lines would have only one triple-point preimage, contradicting the adjunction identity \(2g-2+n_C=0\).

Finally, \(t_p=2\) forces the presence of a triple point. If \(N_p\) has rank two on \(H^1\), its induced operator on \(H^2=\bigwedge^2H^1\) has nonzero square. Explicitly, for independent \(a_i=N_pb_i\),
\[
N_p^2(b_1\wedge b_2)=2a_1\wedge a_2\ne0.
\]
The semistable weight spectral sequence and monodromy weight theorem then give a nonzero weight-zero piece in the limiting \(H^2\). Without triple strata, the dual complex is a graph and this weight-zero piece vanishes. A precise primary source covering ordinary normal crossings is [Fujisawa, Theorem 1.2, Remark 4.8, and equations (5.14)–(5.16)](https://arxiv.org/pdf/2011.00926). Equivalently, its residue decomposition has no terms of filtration degree at least two when all strata of order at least three are empty; its monodromy weight identification therefore forces \(N_p^2=0\).

It follows in every case that \(d_p\ge2t_p\): for \(t_p\le1\) the degree is at least three, and for \(t_p=2\) it is at least four. Summing gives
\[
c_2(X)\cdot H=\sum_p d_p\ge2\sum_p t_p\ge16.
\]
This excludes Chern degree twelve without an assumption about maximal Higgs fields or the existence of a section.

The same local degree estimate gives \(s\le c/3\). Substituting this into the Picard estimate above improves the very ample version to
\[
\boxed{h^{2,1}(X)\le\rho(X)\le\left\lfloor\frac{7c}{3}\right\rfloor-3.}
\]

## Scope of the reduction

The theorem gives explicit Hodge bounds at fixed ample \(c_2H\) in the original semistable abelian surface branch. Its stronger lower bound uses very ampleness only for the degree of embedded critical curves.

The unresolved extension is to fibers that are nonreduced or not normal crossings on the original smooth Calabi–Yau threefold. A semistable reduction generally changes the canonical bundle, the base, and the polarization. The pullback evaluation and degree budget above cannot be transported back through that procedure without a separate comparison theorem.
