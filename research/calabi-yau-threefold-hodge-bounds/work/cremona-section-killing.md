# Killing the Cremona boundary section

Research date: 2026-10-12. The polarized local interface in [cremona-pentagon-interface.md](cremona-pentagon-interface.md) carries one compatible logarithmic one-form. This note removes that form by an allowed boundary-curve blowup disjoint from the chosen interface. The construction remains an actual projective simple-normal-crossing pair and preserves the interface normal bundles and its order-six boundary monodromy.

The modification does not produce a complete semistable Calabi–Yau fibre. It changes the other boundary surfaces, and their normal matching supplies a further obstruction. In particular, vanishing of the supported kernel is not itself a global realization of the negative-definite model in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md).

## Setup

Retain the notation of the Cremona interface note:

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad
C=E_1+L_{12}+E_2+L_{23}+L_{14}=-K_S,
\]

where \(L_{ij}=H-E_i-E_j\), and

\[
H'=2H-E_1-E_3-E_4,
\quad N_1=-H+aE_2,
\quad N_2=-H'+(1-a)E_2.
\tag{1}
\]

The map \(f:S\to Y_1=\operatorname{Bl}_{p_1,p_2}\mathbb P^2\) contracts \(E_3,E_4\). The second toric model \(g:S\to Y_2\) contracts

\[
F_1=L_{13},\qquad F_2=L_{34}.
\]

Using the quotient convention for projective bundles, put

\[
V_i=\mathbb P_S(\mathcal O\oplus N_i^{-1}).
\]

Write \(S_0\subset V_i\) for the quotient-\(\mathcal O\) section and \(S_\infty\subset V_i\) for the other section. Their normals are respectively \(N_i\) and \(-N_i\). The logarithmic boundary is

\[
B_i=S_0+S_\infty+\pi_i^{-1}(C).
\]

The shared section is \(S_0\), with \(N_1+N_2=-C\). The boundary classes of the pentagon span \(\operatorname{Pic}(S)\otimes\mathbb C\), so its logarithmic cotangent bundle \(A=\Omega_S^1(\log C)\) satisfies

\[
H^0(S,A)=H^1(S,A)=0.
\tag{2}
\]

The relative logarithmic sequence on either bundle then gives

\[
H^0(V_i,\Omega_{V_i}^1(\log B_i))\simeq\mathbb C.
\tag{3}
\]

A nonzero form in (3) has nonzero residue on both sections. Equivalently, its relative logarithmic residue is a nonzero constant; on a fibre the two residues have opposite signs.

## Conic centre

Choose a smooth plane conic avoiding all four points, and let \(\Gamma\subset S\) be its strict transform. Choose it generally enough to meet the three line components of \(C\) transversely, away from their intersections and their intersections with the exceptional boundary components. Then

\[
[\Gamma]=2H,\qquad
\Gamma\cdot E_i=0\quad(1\le i\le4),
\qquad \Gamma\cdot C=6.
\tag{4}
\]

Regard \(\Gamma\) as a curve in \(S_\infty\subset V_1\), and blow it up:

\[
b:\widetilde V_1=\operatorname{Bl}_{\Gamma}V_1\longrightarrow V_1.
\tag{5}
\]

Let \(Q\) be the exceptional divisor and let \(\widetilde B_1\) contain only the strict transforms of the old boundary components. The centre lies in precisely one boundary component, meets the others transversely, and avoids intersections of two of those other components. The usual canonical and boundary formulas give

\[
K_{\widetilde V_1}=b^*K_{V_1}+Q,
\qquad
\widetilde B_1=b^*B_1-Q,
\qquad
K_{\widetilde V_1}+\widetilde B_1\sim0.
\tag{6}
\]

The new boundary is simple normal crossing. This is still a component in the original disjoint-centre class of [toric-curve-charge.md](toric-curve-charge.md). Indeed \(\Gamma\) descends to the opposite section of the toric predecessor \(\overline V_1\) over \(Y_1\), and it is disjoint from the two original fibre centres because the conic avoids \(p_3,p_4\). Thus all three blowups can be performed along one disjoint union of allowed curves in \(\overline V_1\).

The morphism (5) is an isomorphism on a neighbourhood of the shared section \(S_0\). Its normal bundle, its pentagon boundary, and the inherited logarithmic normal-residue extension are unchanged. In particular, the integral boundary transport at this interface remains

\[
T\oplus1,
\qquad
T=\begin{pmatrix}0&-1\\1&1\end{pmatrix}.
\tag{7}
\]

As in the original note, interpreting this boundary transport as monodromy of a global toric exterior additionally requires the toric-link comparison. The local modification does not supply that comparison.

## Section vanishing

A global logarithmic one-form on \((\widetilde V_1,\widetilde B_1)\) restricts away from \(Q\) to a form on \(V_1\setminus\Gamma\). Since \(\Omega_{V_1}^1(\log B_1)\) is locally free and \(\Gamma\) has codimension two, this form extends uniquely across \(\Gamma\). Hence there is an injection

\[
H^0(\widetilde V_1,\Omega_{\widetilde V_1}^1(\log\widetilde B_1))
\hookrightarrow H^0(V_1,\Omega_{V_1}^1(\log B_1)).
\tag{8}
\]

Let \(\omega\) generate the line on the right. At a general point of \(\Gamma\), choose local coordinates such that \(S_\infty=(z=0)\) and \(\Gamma=(z=t=0)\). Its nonzero section residue gives

\[
\omega=\alpha\,\frac{dz}{z}+\beta,
\qquad \alpha\ne0,
\]

where \(\beta\) is regular at that point. In the blowup chart \(z=tw\), the exceptional divisor is \((t=0)\), and

\[
b^*\omega=\alpha\frac{dt}{t}+\alpha\frac{dw}{w}+b^*\beta.
\]

Thus its residue along \(Q\) is \(\alpha\ne0\). Since \(Q\) is excluded from \(\widetilde B_1\), no nonzero element on the right of (8) gives an allowed form on the blowup. Therefore

\[
\boxed{H^0(\widetilde V_1,\Omega_{\widetilde V_1}^1(\log\widetilde B_1))=0.}
\tag{9}
\]

Restriction of the one-dimensional space on \(V_2\) to \(S_0\) is injective, by its nonzero normal residue. Consequently the compatible-section space on \(\widetilde V_1\cup_{S_0}V_2\) is zero under any inherited logarithmic gluing identification.

There is also a conditional global consequence. If these components occur in a complete degeneration of the original class, then the connected positive piece containing \(\widetilde V_1\) has no global logarithmic one-form. The injective boundary restrictions proved in [boundary-section-rank.md](boundary-section-rank.md) propagate vanishing from this component. The statement survives the controlled logarithmic subdivision used there. If the entire positive union is connected, its kernel term \(u_1=h^0(P',F'_1|_{P'})\) is therefore zero. Existence of such a completion is not asserted.

## Common polarization

The local projectivity is preserved by an ambient blowup. Start from

\[
W=\mathbb P_S(\mathcal O\oplus N_1^{-1}\oplus N_2^{-1}),
\]

which contains \(V_1\) and \(V_2\) as two transverse projective-line subbundles. The curve \(\Gamma\subset V_1\) is disjoint from \(V_2\), because it lies on \(S_\infty\). Blow up \(W\) along this curve. Its strict transforms are exactly \(\widetilde V_1\) and the unchanged \(V_2\), meeting transversely in the original \(S_0\).

Let \(\mathcal H\) be the common very ample line bundle supplied by the original construction. For sufficiently large \(r\),

\[
\widetilde{\mathcal H}=b_W^*\mathcal H^{\otimes r}\otimes\mathcal O_{\widetilde W}(-Q_W)
\tag{10}
\]

is very ample. Its restrictions give an actual common very ample polarization on the modified pair, agreeing along \(S_0\). Thus section killing does not require abandoning local projectivity or the original type of polarization.

Its logarithmic Chern charge is finite and positive by the effective-curve formula in [toric-curve-charge.md](toric-curve-charge.md). It should not be identified with the original charge four: both the new centre and the change of polarization affect the value. Once the displayed local construction and (10) are fixed, this charge is a fixed integer independent of any proposed genus parameter for a future exterior.

## Endpoint repair and new obstruction

Blowing up a curve contained in \(S_\infty\) leaves that surface itself isomorphic to \(S\), but subtracts the curve from its normal bundle. Its new normal on the first component is

\[
L=-N_1-\Gamma=-H-aE_2.
\tag{11}
\]

It now satisfies

\[
L\cdot F_1=L\cdot F_2=-1.
\tag{12}
\]

The candidate normal on a component with the second toric blowdown is

\[
L'=-H'+(a+1)E_2,
\qquad L'\cdot F_j=0,
\qquad L+L'=-C.
\tag{13}
\]

This repairs the unused endpoint's immediate two-curve normal-degree obstruction. Equation (13) is a normal-matching calculation, not a completion of all faces.

Indeed consider one of the three vertical boundary surfaces over \(L_{12},L_{23},L_{14}\). Before the conic blowup it is a toric ruled surface over \(\mathbb P^1\). Afterwards it is blown up at two distinct smooth points of its \(S_\infty\) boundary section. Its normal in \(\widetilde V_1\) is the pullback of its old normal, because \(\Gamma\) was not contained in this vertical divisor. On the class \(f\) of a ruling fibre it consequently has degree

\[
N_{\widetilde D/\widetilde V_1}\cdot f=0.
\tag{14}
\]

The normal on an opposite component in the original disjoint-centre class also descends to its toric surface model. This remains true if that component hosts additional curves in the face: each hosted curve avoids all puncture points produced by the other centres, because the original centres are disjoint. Its contribution to the normal is therefore the pullback of a divisor on the original toric surface. In particular the normal has degree zero on that side's internal exceptional curves.

The aligned matching theorem of [surface-blowdown-matching.md](surface-blowdown-matching.md) now applies: both point blowups on the displayed side lie on a single boundary ray line, and normal matching with any opposite original-component toric model requires that same ruling degree to be \(-1\). Thus (14) rules out a completion with this conic-modified component left unchanged in the original disjoint-centre class. This argument does not itself address further modifications of this component.

For the fixed choice \(a=2\), [pentagon-completion-obstruction.md](pentagon-completion-obstruction.md) proves more: arbitrary further allowed centres that remain jointly disjoint in the same toric predecessor and preserve \(S_0\) cannot repair this conic-modified component. The face over \(L_{23}\) has a protected positive section and normal \(-f\), and its possible toric exceptional systems are incompatible with those data. That theorem also excludes every single unused-section centre that repairs this endpoint, but leaves a specific two-centre alternative outside its scope.

There is a separate polarization restriction in [pentagon-polarization-obstruction.md](pentagon-polarization-obstruction.md). The unchanged pentagon has \(H^1(S,E|_S)=0\). Whenever its full toric link is naturally identified with the proposed exterior meridian, this forces the global polarization to have zero restriction on that meridian. For the order-six mapping-torus family this makes the supported cup form zero, while relative-to-ordinary injectivity forces its supported kernel to vanish. Hodge index then excludes every positive-genus member.

That exterior comparison cannot simply be carried over to this modification. Its three changed vertical surfaces have nonzero logarithmic Euler characteristic, so they cannot be boundary surfaces of toric neighboring components. Their neighbors in any completion would be positive, and they occur in the link of the shared pentagon. The original full toric-link condition is therefore lost. A loop in the complement of the enlarged positive union requires a new comparison with the unchanged boundary transport (7).

The construction establishes a precise local result: the compatible one-form can be killed, the selected order-six interface survives, common ampleness survives, and one endpoint normal defect is repaired. The changed vertical faces and the actual comparison between the pentagon and the toric exterior remain independent conditions for a complete realization.
