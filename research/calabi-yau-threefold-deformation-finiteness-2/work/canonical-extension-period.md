# Canonical extension and actual period variation

## Result

The fixed-index canonical section has a strong actual variation of Hodge structure. Its moving-section Higgs pairing spans all primitive \((1,1)\)-cohomology, and its top Hodge bundle over the full linear system is exactly the tangent bundle of that projective space. These statements use the actual Calabi–Yau extension and its Gauss–Manin connection; they do not construct another abstract Hodge lattice.

They nevertheless do not give a primitive-degree bound. On a Lefschetz pencil the top Hodge bundle has degree \(p_g(S)+1\), while the number of critical values is exactly \(24(p_g(S)+1)+2h^{2,1}(X)-2\). Even after removing the order-two local monodromy by a double cover, the weight-two Arakelov inequality is increasingly far from equality as primitive degree grows. Thus maximal-Higgs and equality-case rigidity theorems cannot be deduced from uniqueness of the canonical extension.

No infinite family of actual Calabi–Yau threefolds is constructed. The results below are exact consequences for every actual member of the rank-one class, and identify a remaining geometric condition beyond these period-map inequalities.

## Fixed-index setting

Use [fixed-index-extension](fixed-index-extension.md) as established input, without re-auditing its cone calculation. Let \(X\) be a strict smooth projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) be primitive in its free numerical divisor lattice. Set

\[
m=121,\quad M=mH,\quad
d=H^3,\quad c=c_2(X)H,\quad
v=M^3=m^3d,\quad C=c_2(X)M=mc,
\]

and write \(h=h^{2,1}(X)\). Choose a very general smooth \(S\in|M|\) with \(\operatorname{Pic}(S)\simeq\operatorname{Pic}(X)\). Then

\[
K_S=M|_S,\qquad
p:=p_g(S)=\frac v6+\frac C{12}-1,
\]

and, with \(Q=H^{1,1}(S)_{\mathrm{prim}}\),

\[
q:=\dim Q=\frac{2v}{3}+\frac{5C}{6}-1
=4p+3+\frac C2.
\tag{1}
\]

Primitivity has not been replaced by a freely chosen polarization: \(H\) remains the positive generator and \(v=121^3d\).

The deformation equivalence \(\operatorname{Def}(S)\simeq\operatorname{Def}(X,S)\) gives the tangent sequence

\[
0\longrightarrow H^0(S,K_S)
\longrightarrow H^1(S,T_S)
\longrightarrow H^1(X,T_X)
\longrightarrow0.
\tag{2}
\]

Thus the \(p\) directions moving \(S\) inside a fixed \(X\) and the \(h\) ambient Calabi–Yau directions account for all surface deformations. In particular, existence of the actual extension is locally persistent throughout the surface deformation germ supplied by the fixed-index result. A large-degree exclusion would have to prevent existence of such germs, rather than introduce an extra local formal obstruction at an already existing member.

## Actual Higgs pairing

Choose a nowhere-vanishing holomorphic volume form on \(X\). Adjunction identifies the normal bundle \(N_{S/X}\) with \(K_S\). The normal sequence has extension class

\[
\epsilon\in H^1(S,T_S\otimes K_S^{-1})
\simeq H^1(S,\Omega_S^1\otimes K_S^{-2}),
\]

and this group is one-dimensional by the fixed-index input. Put \(P=H^0(S,K_S)\).

The Kodaira–Spencer class of a moving-section direction \(s\in P\) is \(\epsilon s\). The differential of the period map is contraction with Kodaira–Spencer, so its first Higgs component satisfies

\[
\theta_s(t)=\epsilon(st),\qquad s,t\in P.
\tag{3}
\]

This is the standard geometric infinitesimal-period formula; see Carlson–Green–Griffiths–Harris, [*Infinitesimal variations of Hodge structure (I)*](https://publications.ias.edu/sites/default/files/infinitesI.pdf), §1 and the hypersurface-section discussion in §3. Here (3) also follows directly by tensoring the normal extension by \(K_S\):

\[
0\longrightarrow\Omega_S^1
\longrightarrow T_X|_S\otimes K_S
\longrightarrow K_S^2
\longrightarrow0.
\tag{4}
\]

Let

\[
\delta:H^0(S,2K_S)\longrightarrow H^1(S,\Omega_S^1)
\]

be its connecting map. Then \(\theta_s(t)=\delta(st)\), so the moving-section Higgs map factors as

\[
\operatorname{Sym}^2P
\xrightarrow{\ \mathrm{multiplication}\ }
H^0(S,2K_S)
\xrightarrow{\ \delta\ }
Q.
\tag{5}
\]

Both arrows together are surjective onto \(Q\). For the second arrow, the sequence

\[
0\longrightarrow T_X\longrightarrow T_X(M)
\longrightarrow T_X|_S\otimes K_S\longrightarrow0
\]

and the fixed-index vanishings give

\[
H^1(S,T_X|_S\otimes K_S)\simeq H^2(X,T_X),
\]

whose dimension is \(\rho(X)=1\). Since \(H^1(S,2K_S)=0\), the cokernel of \(\delta\) has dimension one. By Serre duality, the transpose of the map from \(H^1(\Omega_S^1)\) to this cokernel is restriction of the ambient \((1,1)\)-class. Consequently the image is precisely its intersection-orthogonal complement \(Q\). The first arrow in (5) is surjective because the canonical embedding is projectively normal.

Thus actual geometry supplies

\[
\operatorname{Sym}^2H^{2,0}(S)\twoheadrightarrow
H^{1,1}(S)_{\mathrm{prim}},
\tag{6}
\]

rather than merely an arbitrary horizontal tangent subspace.

The same computation gives

\[
\dim\ker\delta
=h^0(2K_S)-q
=\frac v2-\frac{3C}{4}+1.
\tag{7}
\]

These dimensions grow with the primitive degree. The fact that \(\epsilon\) spans one extension group does not bound the rank of multiplication by \(\epsilon\): its source \(H^0(2K_S)\) is itself growing.

Horizontality also has a precise tensor consequence. The intersection pairing on \(Q\), together with (3), gives

\[
\mathcal C(s,t,u,w)
=\bigl(\theta_s(t),\theta_u(w)\bigr).
\]

Symmetry of (3), polarization, and \(\theta\wedge\theta=0\) make this a symmetric four-tensor on \(P\). This is a necessary integrability identity for the actual Gauss–Manin system. No assertion is made that an arbitrary tensor satisfying it comes from an algebraic surface or extends to a period map.

## Universal Hodge bundle

Let

\[
\mathbb P=|M|=\mathbb P\bigl(H^0(X,M)\bigr)
\simeq\mathbb P^p,
\]

and let \(f:\mathcal S\to\mathbb P\) be the universal divisor in \(X\times\mathbb P\). Its relative dualizing sheaf is the restriction of \(M\boxtimes\mathcal O_{\mathbb P}(1)\). Universal adjunction gives

\[
0\longrightarrow\mathcal O_{X\times\mathbb P}
\longrightarrow M\boxtimes\mathcal O_{\mathbb P}(1)
\longrightarrow\omega_{\mathcal S/\mathbb P}
\longrightarrow0.
\]

Push forward to \(\mathbb P\), using \(H^1(X,\mathcal O_X)=0\). One obtains

\[
0\longrightarrow\mathcal O_{\mathbb P}
\longrightarrow H^0(X,M)\otimes\mathcal O_{\mathbb P}(1)
\longrightarrow f_*\omega_{\mathcal S/\mathbb P}
\longrightarrow0.
\]

This is the Euler sequence. Therefore

\[
f_*\omega_{\mathcal S/\mathbb P}\simeq T_{\mathbb P}.
\tag{8}
\]

On the smooth-divisor locus, the left side is the genuine top Hodge bundle \(E^{2,0}\). Formula (8) also gives its natural extension over the full linear system.

Restrict to a pencil \(\ell\simeq\mathbb P^1\). Then

\[
E^{2,0}|_\ell
\simeq\mathcal O_{\mathbb P^1}(2)
\oplus\mathcal O_{\mathbb P^1}(1)^{\oplus(p-1)},
\qquad
\deg E^{2,0}|_\ell=p+1.
\tag{9}
\]

This positive bundle has growing rank but slope tending to \(1\). Uniqueness of the projective extension concerns \(\epsilon\), not the rank of this Hodge bundle.

## Lefschetz discriminant

Take a Lefschetz pencil of the sections in the given embedding. Let \(N\) be the number of its nodal critical values. The base curve is the complete intersection of two members of \(|M|\), so adjunction gives genus \(1+v\). Blowing up that curve changes the Euler characteristic by \(-2v\). Since a nodal surface has Euler characteristic one less than a smooth fiber,

\[
N=2e(S)-\bigl(e(X)-2v\bigr)
=4v+2C+2h-2.
\tag{10}
\]

Using \(p+1=v/6+C/12\), this becomes

\[
\boxed{\ N=24(p+1)+2h-2.\ }
\tag{11}
\]

Equivalently, the degree of the dual discriminant is \(c_3(J_1M)=4v+2C-e(X)\). This is positive in the present situation, so the embedding is not dual defective; a general pencil gives the usual one-node critical fibers.

Equation (11) is an identity for actual geometry. A hypothetical sequence with unbounded primitive \(d\) necessarily has both unbounded Hodge rank \(p\) and unbounded discriminant complexity \(N\). Bounding only the ambient deformation dimension \(h\) would leave both growth parameters unbounded.

## Exact Arakelov comparison

The node monodromy on the surface's middle cohomology is a Picard–Lefschetz reflection of order two. The number \(N\) is even. Let

\[
\pi:B\longrightarrow\mathbb P^1
\]

be a double cover branched at the \(N\) critical values. Then

\[
2g(B)-2=N-4.
\tag{12}
\]

The pulled-back variation has trivial local monodromy at the branch points and extends there as a polarized variation. This is the finite-monodromy case of the period-map extension theorem; see Schmid, [*Variation of Hodge structure: the singularities of the period mapping*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf). Locally, the same conclusion follows from the simultaneous resolution of the \(A_1\) surface singularity after \(t=s^2\).

The top Hodge extension is \(\pi^*E^{2,0}\). The vanishing class is of limiting type \((1,1)\), and the simultaneous resolution preserves holomorphic two-forms, so there is no correction to this top Hodge bundle at the branch points. Consequently

\[
\deg E_B^{2,0}=2(p+1).
\tag{13}
\]

Viehweg–Zuo, [*Numerical bounds for semi-stable families of curves or of certain higher dimensional manifolds*, arXiv:math/0504542v2](https://arxiv.org/pdf/math/0504542), Lemma 4, gives for a weight-two polarized variation over the complete curve \(B\)

\[
\deg E_B^{2,0}\leq p\,\deg\Omega_B^1.
\]

Here no global projective simultaneous resolution is required: Lemma 4 is a statement about the extended polarized variation itself. Substituting (11)–(13), its exact numerical content is

\[
2(p+1)\leq p(N-4)
=p(24p+18+2h).
\tag{14}
\]

The difference between right and left is

\[
24p^2+16p+2hp-2>0.
\]

As \(d\to\infty\), one has \(p\to\infty\), and

\[
\frac{\deg E_B^{2,0}}
{p\,\deg\Omega_B^1}
=
\frac{2(p+1)}{p(24p+18+2h)}
\longrightarrow0.
\tag{15}
\]

Thus the inequality does not even approach equality in the hypothetical large-degree regime. The same lemma characterizes equality by maximal Griffiths–Yukawa coupling. Consequently such maximality, and the rigidity consequences requiring it, cannot follow from the one-dimensional extension space. The two conditions concern different maps.

The top Hodge bundle in (13) is ample, so its top Hodge part has no unitary direct summand of degree zero. Even this actual absence of a flat top factor does not make (14) close to maximality.

## Remaining geometric condition

The actual section family satisfies more than the earlier lattice and abstract reflection data: it has the complete deformation sequence (2), the surjective primitive Higgs pairing (6), the global Hodge bundle (8), and the exact discriminant identity (11). These remain compatible with hypothetical unbounded primitive degree. The standard Arakelov curvature bound is explicitly insufficient because the base genus after killing finite monodromy grows with the discriminant, while the rank of the top Hodge bundle also grows.

This does not exclude a stronger geometric theorem. A successful period-theoretic obstruction would need an additional estimate tying the actual horizontal period map, its integral monodromy, or its section-ring multiplication to \(d\) with a constant independent of the growing Hodge rank and discriminant. No such estimate is supplied by the one-dimensional extension class, by formal unobstructedness, or by the cited Arakelov equality theorem.

In particular, the calculation does not replace actual geometric realization by arbitrary horizontal integral manifolds. It computes necessary identities on an existing Calabi–Yau extension and shows exactly why one promising global curvature theorem fails to turn those identities into a uniform primitive-degree bound.
