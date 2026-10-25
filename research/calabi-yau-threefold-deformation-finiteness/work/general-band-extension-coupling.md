# The normalized extension class of the band cokernel

Date: 2026-10-25. Status: canonical middle-layer evaluation, cohomological injections, and an exact compatibility equation with the actual spherical coupling. These deductions await independent review. They do not eliminate the fixed cokernel, split its remaining extension class, or give new mass descent below the optimized original family.

Continuation: [the global cohomology budget](general-global-cohomology-budget.md) uses the genuine HN orthogonality to make \(\operatorname{coker}[H^0(V)\to H^0(F)]\) surject onto \(H^2(E)\), and derives higher-cohomology restrictions on \(F\). These conditions exclude actual rank-two candidates with arbitrarily large normalized multiplicity that still satisfy the extension compatibility below. No multiplicity bound or optimized mass descent has been proved.

The trivial lowest layer found in the preceding batch normalizes the middle layer more strongly than an abstract three-term complex would allow. Its maps from the transverse bundle are exactly the maps supplied by the actual universal tail quotient. Serre duality detects those maps on first cohomology. The remaining Postnikov class, however, is coupled to the bundle's genuine deformation obstruction tensor, and need not pull back to zero.

## Setup and dependency

Use the [global band-kernel geometry](general-band-kernel-geometry.md), with the actual global triangle
\[
A_y\longrightarrow k(y)\longrightarrow B=R[3],
\qquad a-1<\beta=\phi(B)<a=\phi(A_y),
\tag{1}
\]
on the smooth projective strict Calabi–Yau threefold \(Y\). Write \(O=\mathcal O_Y\), and assume the simple transverse-bundle branch:
\[
O\longrightarrow R\longrightarrow V[-1]
\xrightarrow{\alpha}O[1],
\qquad \operatorname{End}(V)=\mathbf C,
\qquad V\in\mathcal P((a-1,a)).
\tag{2}
\]
Here \(\alpha\in\operatorname{Ext}^2(V,O)\) is nonzero. The established spherical cohomology gives
\[
H^1(V)=\mathbf C,\qquad H^2(V)=H^3(V)=0,
\qquad W=H^0(V)=\operatorname{Hom}(V,B).
\tag{3}
\]
In particular, \(\operatorname{Hom}(V,O)=\operatorname{Ext}^1(V,O)=0\), and Serre duality identifies \(\operatorname{Ext}^2(V,O)=\mathbf C\alpha\) and \(\operatorname{Ext}^3(V,O)=W^\vee\).

Let \(D\ne0\) be the actual cokernel of \(f:V\to B\otimes W^\vee\) in \(\mathcal H_a=\mathcal P((a-1,a])\). Retain
\[
N=\operatorname{Hom}(B,D),\quad n=\dim N,
\qquad E=\mathcal H^{-2}(D),\quad F=\mathcal H^{-1}(D).
\tag{4}
\]
The preceding theorem gives \(\mathcal H^{-3}(D)=O\otimes N\), \(E\ne0\), and a coherent quotient \(q:V\twoheadrightarrow F\). The universal map \(B\otimes N\twoheadrightarrow D\) has kernel \(I\in\mathcal P((a-1,\beta])\). For
\[
D'=\operatorname{Cone}(O[3]\otimes N\longrightarrow D),
\]
the triangle \(V[2]\otimes N\to D'\to I[1]\) is an actual HN cut, and \(D'\) has coherent cohomology \(E\) in degree minus two and \(F\) in degree minus one.

All stability and global-presentation assumptions remain external conditional categorical inputs. Nothing here asserts their existence for every geometric partner or enlarges the research unit's accepted geometric input.

## The middle map is a complete evaluation

Let
\[
g:V\otimes N\longrightarrow E
\tag{5}
\]
be the middle coherent-cohomology map of \(B\otimes N\to D\). Restrict the connecting map \(D'\to O[4]\otimes N\) to \(E[2]\). It gives
\[
e\in\operatorname{Ext}^2(E,O\otimes N).
\tag{6}
\]

**Proposition.** With the normalization determined by \(\alpha\),
\[
\boxed{\operatorname{Hom}(V,E)\simeq N,
\qquad g^*e=\alpha\otimes\operatorname{id}_N.}
\tag{7}
\]
Thus \(g\) is the complete universal \(\operatorname{Hom}(V,E)\)-evaluation, not a chosen subspace of that evaluation.

Apply \(\operatorname{Hom}(V[2],-)\) to \(O[3]\otimes N\to D\to D'\). The vanishings
\[
\operatorname{Hom}(V[2],D)=\operatorname{Hom}(V[1],D)=0,
\qquad\operatorname{Ext}^1(V,O)=0
\]
give an isomorphism
\[
\operatorname{Hom}(V[2],D')
\xrightarrow{\sim}\operatorname{Ext}^2(V,O)\otimes N.
\tag{8}
\]
The standard truncation \(E[2]\to D'\to F[1]\), together with negative Ext vanishing between coherent sheaves, identifies its source with \(\operatorname{Hom}(V,E)\). Compatibility with \(B\otimes N\to D\) identifies the composite from \(V[2]\otimes N\) with \(\alpha\otimes\operatorname{id}_N\). This proves (7).

Serre duality and the nonzero pairing of \(\alpha\) with \(H^1(V)\) now give a split injection
\[
\boxed{H^1(V)\otimes N\longhookrightarrow H^1(E).}
\tag{9}
\]
Its retraction is the map \(H^1(E)\to H^3(O)\otimes N\) induced by \(e\), after normalizing \(H^1(V)\to H^3(O)\) to the identity. In particular \(h^1(E)\ge n\).

There is also an injection
\[
\boxed{\operatorname{Ext}^1(V,E)\longhookrightarrow W^\vee\otimes N.}
\tag{10}
\]
Indeed, the standard truncation gives \(\operatorname{Ext}^1(V,E)\hookrightarrow\operatorname{Hom}(V[1],D')\), and \(\operatorname{Hom}(V[1],D)=0\) injects the latter group into \(\operatorname{Ext}^3(V,O)\otimes N\). These statements control actual sheaves and actual extension maps. They do not say that \(g\) is a coherent monomorphism, epimorphism, or isomorphism.

## The remaining class remembers the spherical obstruction tensor

Let
\[
\xi\in\operatorname{Ext}^2(F,E)
\tag{11}
\]
be the standard truncation class of \(D'\). Write \(\pi:B\to V[2]\) for the morphism in the spherical triangle. The full universal map \(f\) gives
\[
\gamma=(\pi\otimes\operatorname{id}_{W^\vee})f
\in\operatorname{Ext}^2(V,V)\otimes W^\vee.
\tag{12}
\]
This tensor is not an arbitrary extension parameter. The [symmetric coupling](general-inverse-tail-bundle-selection.md) identifies the exact sequence
\[
W^\vee\xrightarrow{\kappa}W
\xrightarrow{\pi_*}\operatorname{Ext}^2(V,V)\longrightarrow0.
\tag{13}
\]
The tensor \(\gamma\) is exactly the universal tensor of the quotient map \(\pi_*\). To see the exact sequence directly, apply \(\operatorname{Hom}(V,-)\) to \(O[3]\to B\to V[2]\); the terminal group \(\operatorname{Ext}^4(V,O)\) vanishes. The first map is the Serre-dual transpose of \(\kappa\), which equals \(\kappa\) under the established symmetric identification.

The original quotient \(B\otimes W^\vee\to D\) factors through the complete evaluation by a linear map \(c:W^\vee\to N\). Its middle cohomology map is
\[
h=g\circ(\operatorname{id}_V\otimes c):V\otimes W^\vee\longrightarrow E.
\]
Naturality of standard truncation for the actual map \(\operatorname{Cone}(f)\to D\) gives
\[
\boxed{q^*\xi=h_*\gamma
\quad\text{in }\operatorname{Ext}^2(V,E).}
\tag{14}
\]
Both sides use the same cone convention. The two upper coherent layers of \(\operatorname{Cone}(f)\) are \(V\otimes W^\vee\) and \(V\), and their truncation class is (12); this proves the compatibility without discarding the lowest layer.

Thus pulling \(\xi\) back along the coherent quotient \(q\) is not known to kill it. Its pullback is the image of the actual deformation obstruction tensor \(\operatorname{coker}\kappa\). Generic invertibility of the pointwise coupling does not imply that this cokernel vanishes.

## Serre duality leaves a genuine extension freedom

Let \(C=\tau^{\le-2}D\) be the fixed bottom prefix, so
\[
O[3]\otimes N\longrightarrow C\longrightarrow E[2]
\xrightarrow{e}O[4]\otimes N.
\tag{15}
\]
Building an object with remaining cohomology \(F\) in degree minus one asks for a morphism \(F\to C\), equivalently an extension of \(F[1]\) by \(C\). The exact sequence
\[
\operatorname{Ext}^3(F,O\otimes N)
\longrightarrow\operatorname{Hom}(F,C)
\longrightarrow\operatorname{Ext}^2(F,E)
\longrightarrow\operatorname{Ext}^4(F,O\otimes N)=0
\tag{16}
\]
shows that every class in \(\operatorname{Ext}^2(F,E)\) lifts over this fixed prefix. The last vanishing is Serre dual to a negative Ext group from \(O\) to the coherent sheaf \(F\). The ambiguity is the image of
\[
\operatorname{Ext}^3(F,O\otimes N)=H^0(F)^\vee\otimes N,
\tag{17}
\]
modulo the preceding Yoneda map from \(\operatorname{Ext}^1(F,E)\).

This is an existence statement for Postnikov extensions, not a realization theorem for the required HN cokernel. A lifted object need not lie in \(\mathcal P((\beta,a])\), admit the required heart epimorphism, or satisfy (14). It establishes the exact limit of an argument using Serre duality and the three coherent layers alone: there is no further degree-four obstruction that would force \(\xi=0\).

## The adjoint preserves the normalized obstruction

Let \(\mathsf A\) be the head Fourier–Mukai functor, \(\mathsf A(k(y))=A_y\). Its established adjoint is
\[
\mathsf A^\dagger(D)
=\operatorname{Cone}\bigl(O\otimes R\operatorname{Hom}(R,D)\to D\bigr).
\tag{18}
\]
The actual cokernel satisfies \(\operatorname{Ext}^{0,1}(D,B)=0\). For degree zero this follows from phases. For degree one, put \(I_0=\operatorname{im}_{\mathcal H_a}(f)\): universality identifies \(\operatorname{Hom}(I_0,B)\) with \(\operatorname{Hom}(V,B)=W\), and the sequence \(0\to I_0\to B\otimes W^\vee\to D\to0\), together with sphericality, gives the vanishing.

Consequently \(R\operatorname{Hom}(B,D)\) is concentrated in degrees zero and one. Put \(M=\operatorname{Ext}^1(B,D)\). After canceling the bottom term \(O[3]\otimes N\), (18) has the presentation
\[
O[2]\otimes M\longrightarrow D'\longrightarrow\mathsf A^\dagger(D).
\tag{19}
\]
The first map factors through \(E[2]\). It induces an injective map of coherent sheaves \(O\otimes M\hookrightarrow E\). Indeed, the all-point head test gives Tor amplitude bounded below by minus three for \(\mathsf A^\dagger(D)\), and bounded below by minus two outside the finite set of \(A_y\) occurring in the phase-\(a\) piece of \(D\). Its degree-minus-three cohomology is therefore the generically zero kernel of \(O\otimes M\to E\); that kernel is torsion-free and hence zero.

Write \(\bar E=E/(O\otimes M)\). The adjoint has coherent cohomology \(\bar E\) in degree minus two and \(F\) in degree minus one. Strict Calabi–Yau vanishing gives
\[
\boxed{\operatorname{Hom}(V,\bar E)=N,
\qquad H^1(\bar E)=H^1(E).}
\tag{20}
\]
The first equality uses \(\operatorname{Hom}(V,O)=\operatorname{Ext}^1(V,O)=0\); the second uses \(H^1(O)=H^2(O)=0\). The same two vanishings for \(O\) show that \(e\) descends uniquely to \(\bar e\in\operatorname{Ext}^2(\bar E,O\otimes N)\). Thus the normalized \(\alpha\)-evaluation and the split first-cohomology injection survive the adjoint operation. Its known diagonal summand does not supply a retraction \(\bar E\to V\otimes N\) or a vanishing of the pushed-forward \(\xi\).

## Splitting the other section has the opposite outcome

For the separate lower-band kernel, retain \(H\to L\to K\), with \(L=T_B^{-1}O[2]\), \(H\) above \(\beta\), and \(K\) at or below \(\beta\). Put \(K'=T_BK\), \(H'=T_BH\), \(E_K=\mathcal H^{-2}(K')\), and \(F_K=\mathcal H^{-1}(K')\). The canonical section is \(O\to E_K\).

An ordinary retraction \(p:E_K\to O\) lifts to a derived retraction \(K'\to O[2]\) only if
\[
p_*\xi_K=0\quad\text{in }\operatorname{Ext}^2(F_K,O)
\simeq H^1(F_K)^\vee,
\tag{21}
\]
where \(\xi_K\) is the standard two-layer extension class. The known \(\operatorname{Hom}(F_K,O)=0\) does not control this obstruction. Moreover, a derived retraction would give \(K'\simeq O[2]\oplus H'[1]\), hence \(K\simeq L\oplus H[1]\). Phase separation forces \(H=0\) and \(K=L\). It would not force \(K=0\).

The unresolved problem is therefore still an actual stability and mass problem. The new normalization fixes the middle evaluation, detects it on cohomology, and retains the precise spherical contribution to the remaining extension. No proved step converts those constraints into a smaller equivalence presentation, and the unrestricted categorical or geometric finiteness conclusion remains open.
