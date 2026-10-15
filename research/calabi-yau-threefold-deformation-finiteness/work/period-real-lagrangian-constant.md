# A real invariant Lagrangian forces a constant CY period map

Date: 2026-10-16. Batch 33. Let a polarized real variation of Hodge structure on a smooth algebraic curve have weight three and Hodge numbers \((1,1,1,1)\). If its real monodromy representation preserves a real Lagrangian plane, both Higgs arrows vanish. In particular its outer energy is zero. This strengthens the earlier [complex-Lagrangian statement](period-reducible-energy-stratum.md#subgroup-consequence): a complex invariant Lagrangian alone need not make the period map constant.

The proof does not assume that the given real plane is a sub-Hodge structure or is preserved by the Hodge circle. A constant multiplicity Hodge structure controls all real invariant planes at once.

## Reduction to the outer-only case

Write the Higgs arrows as \(\alpha,\beta,\alpha^\vee\), and let \(L\subset V_{\mathbf R}\) be a flat real Lagrangian plane. Its complexification is a proper complex invariant subspace. The [reducibility dichotomy](period-reducible-energy-stratum.md#reducibility-dichotomy) gives

\[
\alpha=0\quad\text{or}\quad\beta=0.
\tag{1}
\]

If \(\alpha=0\) and \(\beta\ne0\), the local system splits into a unitary real outer plane and a nonunitary, complex-irreducible real middle plane. The middle factor occurs once and is symplectically nondegenerate. Semisimplicity implies that a complex invariant plane either contains that middle factor or lies entirely in the outer factor. Both possibilities are nondegenerate, so neither is Lagrangian. This is the complex-Lagrangian argument in the cited note.

It remains to exclude

\[
\alpha\ne0,\qquad \beta=0.
\tag{2}
\]

In this case there are two conjugate, irreducible complex rank-two subsystems,

\[
V_{\mathbf C}=W\oplus\overline W,
\qquad
W=E^{3,0}\oplus E^{2,1},
\qquad
\overline W=E^{1,2}\oplus E^{0,3}.
\tag{3}
\]

Both remain irreducible after finite étale covers. This follows either from the two-line Higgs-chain stability argument or from the irreducible-factor decomposition used in the earlier note.

## Real multiplicity and polarization

The complex rank-two subsystem \(L_{\mathbf C}\) is irreducible, because every irreducible constituent of (3) has dimension two. It is isomorphic to \(W\) or \(\overline W\). Since \(L_{\mathbf C}\) is the complexification of a real representation, it is also isomorphic to its conjugate. Consequently

\[
W\simeq\overline W.
\tag{4}
\]

Put \(U=L\), considered only as a real representation. Then \(U_{\mathbf C}\) is irreducible and

\[
V_{\mathbf R}\simeq U\otimes M_{\mathbf R},
\qquad \dim_{\mathbf R}M_{\mathbf R}=2,
\qquad \operatorname{End}_{\Gamma}(U)=\mathbf R.
\tag{5}
\]

Here \(M_{\mathbf R}\) is a constant multiplicity space. The existence of \(L\) supplies a real form of the complex irreducible factor; a quaternionic factor therefore cannot arise in this case.

The decomposition theorem for polarized variations, used in the [earlier irreducible-factor argument](period-reducible-energy-stratum.md#reducibility-dichotomy), equips the irreducible factor and its constant multiplicity space with compatible polarized Hodge structures. One may pass to a finite étale cover and shift their weights in opposite directions. The two nonzero arrows in (3) are copies of one rank-two arrow. The consecutive Hodge positions in each copy, together with the four Hodge numbers of \(V\), then give

\[
U\text{ of weight one and types }(1,0),(0,1),
\qquad
M\text{ of weight two and types }(2,0),(0,2).
\tag{6}
\]

Equivalently, the two constant multiplicity lines shift the same consecutive pair of Hodge positions by two. Their being complex conjugates gives the real weight-two structure displayed in (6). No grading is imposed on the initially specified subspace \(L\).

Let \(S_U\) be the alternating polarization of \(U\). Schur's lemma expresses the given alternating polarization of \(V\) as

\[
S=S_U\otimes B,
\tag{7}
\]

where \(B\) is a nondegenerate symmetric form on the real multiplicity space. Polarization of its Hodge types \((2,0),(0,2)\) makes \(B\) definite: the two types have the same Weil sign, and real and imaginary parts of a nonzero \((2,0)\)-vector span \(M_{\mathbf R}\). The overall sign depends on the polarization convention and is irrelevant to definiteness.

Every invariant real plane in the isotypic representation (5) has the form \(U\otimes\ell\) for a real line \(\ell\subset M_{\mathbf R}\). If \(m\) generates \(\ell\), its restricted polarization is

\[
S|_{U\otimes\ell}=B(m,m)S_U.
\tag{8}
\]

Definiteness gives \(B(m,m)\ne0\). Thus every such plane is symplectically nondegenerate, contradicting the assumed Lagrangian plane. This excludes (2).

## Consequence

The only possibility is

\[
\boxed{\alpha=\beta=0.}
\tag{9}
\]

The period map is constant and the monodromy preserves its polarized flag. Finite monodromy is not asserted without an additional integral lattice: a constant real polarized variation can have infinite compact monodromy. Passing to a finite étale cover during the proof does not weaken (9), since nonzero Higgs arrows remain nonzero after pullback.

The result applies to the real isotropic orbit plane produced on a MUM finite-edge cluster by the [isotropic-orbit argument](period-finite-cluster-escape.md#isotropic-orbit-theorem). Together with the fixed-part argument for an invariant rational line, it makes every component of that cluster have zero outer energy.
