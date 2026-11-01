# Rigidity and isolation from projective canonical transitions

Date: 2026-11-01. Status: a structural consequence of polarized separatedness, awaiting independent review. No nonexistence theorem for a strict CY threefold with \((h^{1,1},h^{2,1})=(1,0)\), and no uniform degree or diameter bound, is claimed.

## Result

A rigid smooth strict projective CY threefold cannot be the smooth fiber of a genuine projective degeneration whose central fiber is a normal canonical variety with trivial canonical sheaf. With a fixed relatively ample line bundle, the family becomes the constant polarized family after a finite base change near the special point.

If the rigid threefold also has Picard number one, it cannot be the source of a nontrivial projective birational contraction. Such a hypothetical deformation class is therefore isolated from genuine projective extremal transitions with normal canonical CY center, in either direction. This limits transition-based production of the missing classes; it does not bound or exclude the classes themselves.

## Separatedness input

The exact ordinary-literature input is [Hashizume–Hattori, *On boundedness and moduli spaces of K-stable Calabi–Yau fibrations over curves*, Geometry & Topology 29 (2025), Proposition 4.4, printed pp. 1657–1658](https://msp.org/gt/2025/29-3/gt-v29-n3-p09-p.pdf#page=39).

It applies to two polarized \(\mathbf Q\)-Gorenstein families over an affine curve that are polarized-isomorphic away from one point. If both log canonical divisors are nef over the curve, one special fiber is klt and the other is lc, the punctured isomorphism extends over the point. The proposition concerns arbitrary relative dimension and does not require the varieties in the families to themselves be fibrations over curves. We use it with zero boundary.

Their Notation 4.3 specifies that the polarizations agree up to a line bundle from the base. Definition 2.21 and Remark 2.22 state the \(\mathbf Q\)-Gorenstein and base-change conventions. Corollary 4.5 gives finiteness of the automorphism group of a polarized klt pair with nef log canonical divisor.

## Canonical degeneration

**Theorem 1.** Let \(f:(\mathcal X,\mathcal L)\to C\) be a flat projective family over a smooth connected complex curve with a marked point \(0\). Assume:

* \(\mathcal L\) is a fixed \(f\)-ample line bundle.
* The fibers over \(C^\circ=C\setminus\{0\}\) are smooth connected strict CY threefolds.
* One such smooth fiber \(X\) is rigid, meaning \(H^1(X,T_X)=0\), equivalently \(h^{2,1}(X)=0\).
* The scheme-theoretic special fiber \(X_0\) is normal and connected, has canonical singularities, and satisfies \(\omega_{X_0}\simeq\mathcal O_{X_0}\).

After shrinking around \(0\), there is a finite base change \(\widetilde C\to C\), with \(\widetilde C\) smooth, for which the basechanged polarized family is isomorphic to \((X,H)\times\widetilde C\), up to a line bundle from \(\widetilde C\). In particular \(X_0\simeq X\) and the special fiber is smooth.

**Proof.** In a smooth projective strict CY family the Hodge number \(h^{2,1}\) is constant. Contraction with a nonvanishing holomorphic three-form identifies \(H^1(T)\) with \(H^1(\Omega^2)\), so every smooth fiber is infinitesimally rigid. Local deformation theory therefore makes the smooth family locally constant. The relative polarization is locally constant as well: \(H^1(\mathcal O)=H^2(\mathcal O)=0\) makes extension of a line bundle locally unique and unobstructed.

Thus the polarized family on \(C^\circ\) is an isotrivial family with structure group \(\operatorname{Aut}(X,H)\). This group is finite, by the cited Corollary 4.5, or by the usual finiteness of polarized automorphisms together with \(H^0(T_X)=H^0(\Omega_X^2)=0\). The relative polarized Isom scheme is the corresponding finite étale torsor. A finite étale cover of \(C^\circ\) consequently trivializes the polarized family. Normalizing \(C\) in that cover supplies a finite map from a smooth curve \(\widetilde C\), and a polarized isomorphism to the product away from the finitely many points over \(0\).

It remains to check the extension hypotheses. A canonical variety is Cohen–Macaulay; the assumed trivial canonical sheaf makes \(X_0\) Gorenstein. The smooth fibers are Gorenstein too. A flat family with Gorenstein geometric fibers is a Gorenstein morphism, so \(\omega_{\mathcal X/C}\) is invertible and restricts to \(\omega_{X_t}\) on every fiber; see [Stacks Project, §48.25, Lemmas 48.25.3, 48.25.8, 48.25.10](https://stacks.math.columbia.edu/tag/0C02). Hence this is a \(\mathbf Q\)-Gorenstein family and

\[
K_{\mathcal X/C}\equiv_C0.
\tag{1}
\]

These facts persist after the finite base change: the fibers remain the same normal Gorenstein varieties, and the relative dualizing bundle commutes with base change. The total space is normal because the base and all geometric fibers are normal. The product family has the same properties. Its special fiber is smooth, hence klt, while the basechanged special fiber is canonical, hence klt and in particular lc.

Apply Proposition 4.4 to the basechanged family and \((X,H)\times\widetilde C\), separately near each point over \(0\). The polarized isomorphism extends across every such point. The extensions agree with the given isomorphism on their common punctured domain, so they glue. This proves the asserted product statement and therefore the special-fiber isomorphism. ∎

The fixed relative polarization is essential to this application of separatedness. The theorem does not address arbitrary flat degenerations with nonnormal or noncanonical center, nor unpolarized birational replacements that fail to carry a relatively ample extension of the selected polarization. In particular, rigidity does not prevent metric degeneration obtained by varying Kähler classes on a fixed higher-rank variety; Picard number one removes that freedom only after volume normalization. It does not assert that all degenerations of a rigid projective variety are trivial.

## Rank-one endpoint

**Lemma 2.** If \(X\) is a smooth projective threefold with \(\rho(X)=1\), it has no surjective connected-fiber morphism to a positive-dimensional normal projective variety other than an isomorphism.

**Proof.** Let \(g:X\to Z\) be such a morphism and choose ample Cartier \(A\) on \(Z\). Then \(g^*A\) is a nonzero nef numerical class. Since \(\rho(X)=1\), it is a positive multiple of an ample class and is itself ample. If \(\dim Z<3\), its cube is zero, a contradiction. If \(\dim Z=3\), connected fibers make \(g\) birational; any non-isomorphic proper birational morphism to a normal target contracts a curve, contradicting ampleness of \(g^*A\). ∎

**Corollary 3.** A smooth strict projective CY threefold with \(\rho(X)=1\) and \(h^{2,1}(X)=0\) cannot be either endpoint of a genuine projective extremal transition

\[
X_{\rm res}\longrightarrow Z\rightsquigarrow X_{\rm sm},
\tag{2}
\]

where the left arrow is a non-isomorphic projective crepant birational morphism and the right arrow comes from a projective flat smoothing over a smooth curve with normal canonical central fiber \(Z\) and \(\omega_Z\simeq\mathcal O_Z\).

If \(X=X_{\rm res}\), Lemma 2 forbids the left arrow. If \(X=X_{\rm sm}\), Theorem 1 forces \(Z\simeq X\), so the proposed singular smoothing is not genuine. Moreover, a projective crepant birational morphism between smooth varieties is an isomorphism: crepancy excludes exceptional divisors, and a small projective birational morphism to a smooth, hence \(\mathbf Q\)-factorial, target is impossible. Smooth projective deformation before or after the transition does not change this conclusion: a connected smooth family through a rigid member is isotrivial.

This includes conifold transitions and permits nonisolated canonical singularities at the proposed center. The conclusion concerns projective transitions with the stated normal canonical center, not analytic contractions followed by non-Kähler smoothing.

## Consequence for the finiteness strategy

The lemma identifies a precise sector that a universal transition argument would have to exclude or include among its seeds. Proving connectivity to fibered geometries by genuine projective canonical transitions would itself rule out a rank-one rigid class; such connectivity cannot simply be assumed as a method for bounding that class.

Likewise, degeneration criteria for a fixed deformation class cannot select a uniformly thick representative across distinct rigid classes. A rigid class has no complex-structure variation, and Picard number one leaves only rescaling of its Kähler class. The existence of a universal normalized diameter bound, an ample degree bound, or the nonexistence of the Hodge pair \((1,0)\) remains outside the present argument.
