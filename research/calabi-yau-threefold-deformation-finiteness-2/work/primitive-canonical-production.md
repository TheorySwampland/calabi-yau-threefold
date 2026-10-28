# Primitive cap production and local deformation

Author: Lacia. Date: 2026-10-28. Status: an actual primitive cap and a local deformation theorem; new deductions await independent review.

## Result

There is a smooth, simply connected strict Calabi–Yau threefold \(X\), with

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad
H^3=10,\qquad
\operatorname{Br}(X)\simeq\mathbf Z/2,
\tag{1}
\]

that occurs as an anticanonical divisor in a smooth Fano fourfold \(W\), with normal bundle exactly the primitive \(H\). Its full section-ring cone has an actual strictly negative-weight smoothing. Thus nontrivial Brauer group, a non-lci primitive cone, and failure of 2-connectivity of its link do not by themselves obstruct even a smooth primitive cap.

Moreover, every sufficiently small polarized deformation of this \(X\) still admits a smooth primitive cap. This conclusion covers the full local Calabi–Yau deformation space, not just a chosen construction format.

The geometric source is the degree-ten Fano fourfold of Ottem–Rennemo. The double-quintic-symmetroid Calabi–Yau and its Brauer group already occur in the retained [primitive-link note](primitive-link-singularity.md). The new implication here is its smooth cap, the resulting negative smoothing, and cap production over its entire local deformation neighborhood.

No general existence theorem for primitive canonical caps is proved. Local openness does not show that every required deformation class meets the cap locus. For the original numerical finiteness goal, one capped representative in each class would suffice; cap existence on every individual fiber is a stronger target.

## An actual smooth cap with torsion

[Ottem–Rennemo, with Kollár's appendix, *Fano varieties with torsion in the third cohomology group*, arXiv:2309.10793v2, Proposition 4.2](https://arxiv.org/pdf/2309.10793v2#page=12), constructs a smooth Fano fourfold \(W\) with

\[
\operatorname{Pic}(W)=\mathbf Z[A],\qquad
-K_W=A,\qquad
A^4=10,\qquad
H^3(W,\mathbf Z)\simeq\mathbf Z/2.
\tag{2}
\]

The same proposition gives \(h^{3,1}(W)=9\). In the construction, \(W\) is the inverse image of a general codimension-nine linear section of the quintic symmetric rank locus \(Z_{4,5}\subset\mathbf P^{14}\), under its natural double cover \(W_{4,5}\to Z_{4,5}\). The divisor \(A\) is the pullback of the hyperplane class. It is therefore globally generated, in addition to being ample.

Choose a general smooth member

\[
X\in|A|,\qquad H=A|_X.
\tag{3}
\]

Bertini supplies smoothness. Adjunction gives \(K_X=0\). From

\[
0\longrightarrow K_W\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_X\longrightarrow0
\tag{4}
\]

and Fano vanishing with Serre duality, one gets

\[
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

The ample-divisor Lefschetz theorem gives \(\operatorname{Pic}(W)\simeq\operatorname{Pic}(X)\). Thus \(H\) is the actual primitive generator, and \(H^3=A^4=10\). A smooth Fano variety is simply connected; Lefschetz gives \(\pi_1(X)=\pi_1(W)=0\).

Kollár's [Appendix, Claim A.4](https://arxiv.org/pdf/2309.10793v2#page=19), computes

\[
H_2(W,\mathbf Z)\simeq\mathbf Z\oplus\mathbf Z/2.
\tag{5}
\]

Integral Lefschetz identifies \(H_2(X,\mathbf Z)\) with (5). The universal coefficient theorem and the exponential sequence therefore give

\[
\operatorname{Br}(X)
\simeq \operatorname{Tor}H^3(X,\mathbf Z)
\simeq \operatorname{Hom}(\operatorname{Tor}H_2(X,\mathbf Z),\mathbf Q/\mathbf Z)
\simeq\mathbf Z/2.
\tag{6}
\]

In the symmetric-matrix construction, adding the one extra hyperplane in (3) gives the double cover of a quintic symmetroid in \(\mathbf P^4\). This is the double-quintic-symmetroid sector used in the retained link example. The cap is obtained by taking one fewer linear section. It is not obtained by assuming a cyclic finite free cover of a smooth Fano threefold.

## The primitive negative smoothing

Let \(z\in H^0(W,A)\) cut out \(X\), and use the full section ring

\[
B=R(W,A)=\bigoplus_{m\ge0}H^0(W,mA),\qquad \deg z=1.
\]

The restriction sequence and Kodaira vanishing give, in the original integral grading,

\[
B/(z)\simeq R(X,H).
\tag{7}
\]

Indeed, for \(m\ge1\),

\[
H^1(W,(m-1)A)
=H^1(W,K_W+mA)=0.
\]

The ring \(B\) is a domain and is torsion free, hence flat, over \(\mathbf C[z]\). Consequently

\[
\operatorname{Spec}B\longrightarrow\mathbf A^1_z
\tag{8}
\]

has central fiber the primitive affine section cone and fiber at \(z=1\) equal to the smooth affine complement \(W\setminus X\). Since the parameter has degree one, this is an actual strictly negative-weight smoothing. This is exactly the converse direction of the frozen [graded extension theorem](primitive-cone-graded-extension.md), with all its Cartier and full-ring hypotheses satisfied. It does not require \(H\) to be very ample or normally generated.

The retained integral link calculation gives

\[
\pi_2\bigl(\operatorname{Link}C_a(X,H)\bigr)
\simeq\operatorname{Tor}H_2(X,\mathbf Z)
\simeq\mathbf Z/2.
\tag{9}
\]

Thus this isolated cone is not an isolated local complete intersection, whose four-dimensional link would be 2-connected. Nevertheless (8) smooths it. The link conclusion and the smoothing concern the same primitive polarization. This does not assert that every possible Brauer group or every non-lci cone admits such a cap.

## Local production from a smooth cap

**Theorem.** Let \(W\) be a smooth projective Fano fourfold and \(X\subset W\) a smooth anticanonical divisor. Let \(H=(-K_W)|_X\). The local image of

\[
\operatorname{Def}(W,X)\longrightarrow\operatorname{Def}(X,H)
\tag{10}
\]

is smooth of codimension \(h^{2,1}(W)\). The local fibers have dimension \(h^{3,1}(W)\). In particular, if \(b_3(W)=0\), the map is smooth and its image contains a neighborhood of \(X\). Every sufficiently small polarized deformation of \(X\) then has a smooth anticanonical Fano cap with the transported normal bundle \(H\).

The assertion permits the ambient \(W\) to deform. It does not say that every deformation of \(X\) remains embedded in one fixed fourfold.

**Proof.** The logarithmic tangent sequence is

\[
0\longrightarrow T_W(-X)
\longrightarrow T_W(-\log X)
\longrightarrow T_X
\longrightarrow0.
\tag{11}
\]

[Iacono, *Deformations and obstructions of pairs \((X,D)\)*, arXiv:1302.1149v5, Theorem 3.3](https://arxiv.org/pdf/1302.1149v5#page=11), identifies the pair deformation functor with the logarithmic tangent deformation problem. Since \(K_W+X=0\), [Corollary 4.5](https://arxiv.org/pdf/1302.1149v5#page=14) makes its deformations unobstructed.

Contraction with a nonzero logarithmic volume form identifies (11) with the residue sequence

\[
0\longrightarrow\Omega_W^3
\longrightarrow\Omega_W^3(\log X)
\longrightarrow\Omega_X^2
\longrightarrow0.
\tag{12}
\]

In particular,

\[
T_W(-X)\simeq T_W\otimes K_W\simeq\Omega_W^3.
\tag{13}
\]

The connecting map on \(H^1(\Omega_X^2)\) is the Hodge component of the Gysin map

\[
i_*:H^3(X,\mathbf C)\longrightarrow H^5(W,\mathbf C).
\tag{14}
\]

This map is surjective. Weak Lefschetz makes \(i^*:H^3(W,\mathbf C)\to H^3(X,\mathbf C)\) injective, and (14) is its Poincaré-dual transpose. Surjectivity holds on each Hodge component. Thus (12) yields the exact sequence

\[
0\longrightarrow H^{3,1}(W)
\longrightarrow H^1(W,T_W(-\log X))
\longrightarrow H^{2,1}(X)
\longrightarrow H^{3,2}(W)
\longrightarrow0.
\tag{15}
\]

The initial zero uses \(H^{2,0}(X)=0\). The final zero records surjectivity of the Gysin component, not vanishing of the next logarithmic cohomology group. Hard Lefschetz gives \(h^{3,2}(W)=h^{2,1}(W)\).

There are no infinitesimal automorphisms of the pair:

\[
H^0(X,T_X)=H^{2,0}(X)=0,\qquad
H^0(W,T_W(-X))=H^{3,0}(W)=0,
\]

so (11) gives \(H^0(W,T_W(-\log X))=0\). The pair therefore has a smooth universal local deformation base. The boundary has a smooth universal base by Bogomolov–Tian–Todorov and the same absence of infinitesimal automorphisms. Moreover, \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) makes its line bundle \(H\) extend uniquely in local deformations, so the polarized and unpolarized local bases agree.

After shrinking these bases, nearby ambients remain smooth Fano, and nearby boundaries remain smooth anticanonical. For the last assertion, the class of \(K_W+X\) is constant in the smooth family and its central value is zero, while \(H^1(\mathcal O_W)=H^2(\mathcal O_W)=0\). The normal line bundle on the boundary is the unique transported \(H\).

The same sequence (15) consequently computes the differential at every nearby pair. Its rank and kernel dimension are constant because the Hodge numbers of the two smooth proper families are constant. The holomorphic constant-rank theorem gives the smooth image germ of codimension \(h^{2,1}(W)\) and fibers of dimension \(h^{3,1}(W)\). When \(b_3(W)=0\), this is a submersion onto an open neighborhood.

Equivalently, in that case (13) gives the vanishing of the relative obstruction group

\[
H^2(W,T_W(-X))=H^{3,2}(W)=0.
\tag{16}
\]

Thus compatible infinitesimal lifts exist, and the preceding smooth-map argument supplies actual nearby caps. ∎

## Application and limit

For the fourfold in (2), \(H^3(W,\mathbf Z)\) is torsion, so \(b_3(W)=0\), while \(h^{3,1}(W)=9\). The theorem therefore gives a full local neighborhood of the degree-ten polarized Calabi–Yau in which every member admits a smooth primitive cap, with nine-dimensional local fibers of the cap-to-boundary map. Simple connectivity, primitive Picard group and the torsion group in (6) persist in this smooth neighborhood.

Each such cap gives the negative smoothing (8) by the same full-section-ring construction. This produces actual primitive caps beyond the cyclic-cover mechanism and shows that the retained Brauer-two obstruction to lci singularities is compatible with negative smoothability.

The argument is local on the deformation base. It establishes an open cap locus, not that this locus is closed, and not that every member of the entire deformation component has a cap. Singular canonical caps require their own deformation theory; the smooth logarithmic tangent calculation is not being extended to them without additional hypotheses.

These qualifications must be separated from the weaker global target needed for finiteness. If one member of an exact Picard-one smooth projective deformation class has a compatible canonical Gorenstein Fano cap, the frozen [cap theorem](primitive-cone-fano-extension.md#the-remaining-canonical-production-question) and BAB give a dimension-only upper bound for its primitive cube. That cube is constant throughout the class: integral parallel transport preserves the cubic form and its primitive positive generator, and the same holds through every finite chain allowed by the problem. Thus the numerical bound transfers to all members of that class even if cap existence itself is not transported. In particular the class already meeting the degree-ten construction has primitive cube ten throughout.

More generally, a capped representative with any ample normal line bundle of uniformly bounded cube gives an \(\eta\) bound on its exact deformation class through the retained spectrum theorem recorded in [source](../source.md). Producing one such representative in every required class would settle the corresponding selector problem. The genuinely missing global production is therefore reaching every required class, rather than proving closedness of the cap locus inside a class already reached. Local openness alone gives no such coverage. Neither a simply connected primitive example without a canonical cap nor a construction reaching every required class has been obtained here.
