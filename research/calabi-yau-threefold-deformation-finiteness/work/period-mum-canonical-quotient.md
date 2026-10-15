# The original MUM disappears on its finite cluster

Date: 2026-10-16. Batch 34. Under the accepted [canonical finite-cluster theorem](period-finite-cluster-escape.md), the original positive MUM monodromy tends to the identity in its pure component limit along an unbounded-parameter sequence. The extra input is a sign on the symplectic quotient by its canonical kernel line. This strengthens zero outer energy; it does not claim that every infinite-order node disappears.

## Quotient sign

Let \(N\in\mathfrak{sp}(V,S)\) be a regular nilpotent in dimension four, with positive CY cubic primitive form. Put

\[
\ell=\operatorname{im}N^3=\ker N,
\qquad E=\ell^\perp/\ell.
\]

The induced \(\bar N\) on the symplectic plane \(E\) is nonzero, has square zero, and has **negative** primitive form. Indeed, for a cyclic vector \(v\), the classes of \(Nv,N^2v\) form a basis of \(E\), and

\[
S(Nv,N^2v)=-S(v,N^3v)<0.
\tag{1}
\]

Thus \(S(x,\bar N x)\) is negative semidefinite of rank one. This statement is invariant under real symplectic transport. Its weak inequality remains valid under convergence of normalized quotient operators.

For the actual family, in the standard basis \((e_1,e_2,f_1,f_2)\),

\[
T_n=\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},
\qquad \ell=\mathbf Re_1.
\]

The quotient basis is \((e_2,f_2)\), and its exact induced matrix is

\[
\bar T_n=\begin{pmatrix}1&0\\1&1\end{pmatrix}
=\tau_{f_2}^{-1}.
\tag{2}
\]

In particular the negative sign is independent of \(n\). It is the opposite sign from a nonzero polarized middle conifold with the fixed polarization \(S=-J\).

## Limit theorem

Consider an actual stable sequence with \(n\to\infty\), and the component carrying the original MUM marking. Normalize its period map at a core point, so that its generators converge to a pure polarized CY-type representation. The finite-cluster theorem gives, after a subsequence, one of two exact prelimit alternatives for the whole cluster group:

* It preserves the canonical line \(\ell_j=\operatorname{im}(T_j-I)^3\), acting on that primitive integral line by signs.
* It preserves the canonical Lagrangian plane \(\ker(T_j-I)^2\).

In the plane case the limiting pure component has both Higgs arrows zero by the real-Lagrangian theorem. Its monodromy is compact. The limiting matrix of \(T_j\) is unipotent, so it is the identity.

In the line case take a subsequential limit \(\ell_0\) in the real projective space. The sign character is constant after a further subsequence on the finitely many component generators. The limiting line remains an invariant real line with this character. The fixed-vector argument, applied after a cover of degree at most two, gives zero outer arrow.

If the middle arrow is also zero, compactness again makes the unipotent limit of \(T_j\) the identity. Otherwise the pure variation is the direct sum of a unitary outer real plane \(U\) and a nonconstant irreducible middle symplectic plane \(M\). An invariant real line cannot project nontrivially to the irreducible plane \(M\). Therefore

\[
\ell_0\subset U,
\qquad \ell_0^\perp/\ell_0\simeq M.
\tag{3}
\]

This also resolves the possible quotient-degeneration issue. Choose real symplectic maps tending to the identity which send \(\ell_j\) to \(\ell_0\); a local section of the symplectic action on real projective space supplies them. After this bounded adjustment, all quotient operators act on the fixed symplectic space \(\ell_0^\perp/\ell_0\) and converge to the action of the limiting \(T\) on \(M\).

By (1), every prelimit quotient logarithm has negative semidefinite primitive form. The limiting quotient logarithm consequently has the same weak sign. A nonidentity unipotent at a polarized middle cusp has positive primitive form, so the limiting quotient logarithm must vanish. On \(U\), the limiting \(T\) is both unitary and unipotent, hence also the identity. Thus

\[
\boxed{T_j\longrightarrow I\text{ on the component carrying the original MUM.}}
\tag{4}
\]

The finite-cluster normalizations differ by bounded real symplectic maps. Equation (4) therefore also holds for that transported operator in any of the cluster's bounded core normalizations. This last assertion does not treat \(T\) as a peripheral loop on every component; the polarized-cusp sign was used only on the component where it is an original puncture.

## Consequence for a residual two-conifold MUM branch

Suppose the complementary \(TC^2\) branch in the six-conifold-carrier problem has total middle degree \(1/2\), zero outer arrow everywhere, and boundary limit equal to \(-I\) on the middle plane and \(I\) on the outer plane. These are the residual boundary data of the norm-three root described in the batch-34 analysis. The following is conditional on those data, not an independent classification of all transported \(TC^2\) nodes.

If this four-point branch is unsplit, (4) makes the original \(T\)-puncture an identity point. Its middle logarithmic Higgs arrow has order at least one there. The finite scalar \(-I\) boundary also has logarithmic order at least one. Since \(\deg K_{\log}=2\),

\[
2-2b\ge2,
\]

contradicting \(b=1/2\).

There can be at most one internal edge in a stable four-point branch. If it separates \(T\) and one conifold from the other conifold and the boundary, the \(T\)-component has three punctures. Its limiting \(T\) is the identity. A nonzero positive conifold at the second puncture would force the third monodromy to be its negative inverse, which is incompatible with polarization. Both remaining monodromies are therefore identity. The middle Hodge character at this internal node is one. On the other component, a scalar middle \(-I\) boundary and a unipotent conifold force the internal node to have middle eigenvalue \(-1\), contradicting node Hodge-character matching.

The only remaining topology is therefore

\[
\boxed{\text{a constant root carrying }T\text{ and the external boundary,
with one terminal two-conifold child}.}
\tag{5}
\]

The child node has middle semisimple eigenvalue \(-1\). The positive-pair classification forces absolute pairing two. Its leaf representation is semisimple on its symplectic span, so the node retains its nonzero positive unipotent part after a double cover. The leaf middle degree is \(1/2\); the root has degree zero. This reduces the remaining Hodge topology but does not exclude the resulting infinite-order pair collar.

## Certificate

The new [exact certificate](period-mum-canonical-quotient.py) checks (2), its primitive sign, and a symbolic regular-nilpotent normal form exhibiting (1). The convergence argument is proved above and is not a numerical inference. No prior certificate is rerun.
