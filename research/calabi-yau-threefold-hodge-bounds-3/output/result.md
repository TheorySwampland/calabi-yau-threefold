# Exact even conductor and the remaining global minimum

Date: 2026-11-01. **The unrestricted uniform Hodge bound remains unresolved.** The third batch, continuing from `358bd80`, identifies the full even normalization quotient in the reduced genus-one witness sector and proves that its inverse conductor is exactly the reduced union of the actual witness curves. Independently, a whole-ideal formula excludes every pure-ideal subtraction at a normalized terminal adjoint-nef endpoint. The new deductions await separate mathematical review.

## Target and input

The target is a single integer bounding $h^{1,1}(X)+h^{2,1}(X)$ for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, fibration, degree, or fundamental-group bound is assumed.

[ENTRY.md](../ENTRY.md) was read in full. The [input authority](../input/README.md) governs this exploration. The October 3 numerical-semiampleness paper and its September companion results are adopted in their stated hypotheses and quantifiers. The [previous unit](../../calabi-yau-threefold-hodge-bounds-2/output/result.md), at `535f63b`, and the [source-recovery attempt](https://github.com/ACACIA0047/research-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/output/result.md), at `e2eebb6`, are starting points with their recorded evidence status. Their previous pauses and route priorities do not constrain this unit.

## A canonical integer controls adjoint volume

Let $T$ be smooth projective and birational to $X$, let $M$ be integral nef-big, and use the effective canonical divisor $K_T^\Omega$ of the transported volume form. Put

$$
a=M^3,\qquad b=K_T^\Omega M^2.
$$

Fujita approximation and the mixed-intersection inequality give

$$
\boxed{a\le\operatorname{vol}(K_T+M)\le\frac{(a+b)^3}{a^2}.}
$$

Thus $b=0$ gives equality with the nef cube. More generally, bounded $b$ closes the inherited small-cube adjoint frontier. This measures the remaining canonical contribution without assuming that the adjoint is nef.

The new birational invariant

$$
\boxed{\gamma(X)=\min_{T,M}\bigl(2M^3+K_TM^2\bigr)}
$$

is an attained positive even integer. If $\beta$ denotes the inherited minimum adjoint volume, then

$$
\beta(X)\le(\gamma(X)-1)^3.
$$

A bound for $\gamma$ would therefore imply birational boundedness and the requested Hodge bound through the inherited transfer theorem. This sufficient route is stronger than the Hodge proposition. There is also an exact section-space interpretation:

$$
h^0(T,K_T+2M)-2h^0(T,K_T+M)=M^3+\frac{K_TM^2}{2}.
$$

Choose a $\gamma$-minimizer with smallest nef cube. Ordinary-point extraction preserves $2a+b$ while lowering $a$, so the inherited point-production argument still yields

$$
M^3=1\quad\text{or}\quad 2\le M^3\le26,\qquad H^0(T,M)=0.
$$

The new normalization has a stronger extraction restriction. If $\pi:T'\to T$ blows up a smooth curve $C$, $E$ is exceptional, and $\pi^*M-wE$ is nef-big for an integer $w\ge1$, then

$$
\boxed{g(C)=1,\qquad MC=K_TC=\deg N_{C/T}=0.}
$$

Every such extraction preserves both minimized quantities. All nef-big point extractions are excluded. The proof combines the exact blowup identities, nefness on the exceptional ruled surface, and nonuniruledness to exclude rational centres. These restrictions do not produce an extractable centre or a uniform bound for $\gamma$. Contracting existing canonical support also need not decrease the invariant. The full proof and the distinction from a normalization inside the $\beta$-minimizing set are in [adjoint-cube.md](../work/adjoint-cube.md).

The earlier [singular-centre calculation](../work/singular-center-extraction.md) retained an exact normalization-conductor correction. The third batch now treats every actual codimension-at-least-two ideal on a smooth model. If $N=\pi^*M-F$ is its integral nef-big transform, $R=K_W-\pi^*K_T$, and $Z=-\pi_*F^2$, then

$$
M^3-N^3=MZ+FN^2>0,
\qquad
J(W,N)-J(T,M)=-(K_T+2M)Z-\mathcal Q,
\qquad\mathcal Q\ge0.
$$

The sign follows from the actual Rees-discrepancy bound $r_E\le2v_E(I)$, with the stronger curve-centred bound, and does not require nef intermediate transforms. Strictness follows from the equality case of Khovanskii–Teissier. Thus no nontrivial ideal subtraction is possible at cube one. The discrepancy argument extends through terminal index-one covers; after Fujita's polarization-preserving normalization with $K+2M$ nef, it excludes every nontrivial final-nef-big ideal subtraction at the global minimum. The earlier null elliptic possibilities are therefore numerical necessary conditions that cannot actually occur. A scoped projective flop repair also closes a one-curve zero-canonical-charge sector. See [compound-adjoint-operation.md](../work/compound-adjoint-operation.md).

The global minimum condition cannot be replaced by the resulting local numerical properties. Inside every fixed strict CY birational class, a general net construction gives nef divisors with $M^3=1$, $h^0(M)=3$, one reduced base point, and $K_T+2M$ nef, while $K_TM^2$ and the adjoint volume are arbitrarily large. These are nonminimal candidates on models of a fixed source, not an unbounded-Hodge family. The construction also rules out a uniform birational multiple of the unmodified $M$ in that broader scope. Fujita's valid terminal adjoint-nef normalization and this obstruction are recorded in [small-degree-adjunction.md](../work/small-degree-adjunction.md).

## Quadratic generation isolates the source defect

In the inherited actual minimum-selector, finite-curvilinear-base, small ordinary-graph branch, the half-canonical Cohen–Macaulay module $N$ is generated in degrees zero and two, for $r=h^0(X,H)\ge6$:

$$
\boxed{N=S\cdot N_0+S\cdot N_2.}
$$

The proof uses its inherited self-duality and the last-linear-syzygy theorem on the integral first-image coordinate ring. It does not give $N$ an algebra structure or assume the normalized first image is Cohen–Macaulay.

For reduced complete base of length $\Delta$, this makes the exceptional-plane image sheaf generated by linear plane data. If $\mathcal R=R^1b_*\mathcal O$ and $\lambda=\ell(\mathcal R)$, there is an exact sequence

$$
\boxed{0\longrightarrow\mathcal M\longrightarrow\mathcal R
\longrightarrow\bigoplus_{p\in J}\mathbf C_{z_p}\longrightarrow0,
\qquad \lambda=|J|+\ell(\mathcal M),\quad |J|\le\Delta.}
$$

Here $\mathcal M$ is supported only where distinct actual exceptional planes meet in the normalization. Every bad point on a single plane has defect length one. If those planes are disjoint, the entire defect is a sum of at most $\Delta$ residue-field modules.

A separate finite-projection argument controls plane intersections by $\lambda\le\Delta^5$, without a lower bound on the volume-to-base-length ratio. The inherited linear bounds remain stronger in their stated large-volume range and also allow thick curvilinear base. The structural isolation of $\mathcal M$ is the main new information in that range. The proof, exact comparison, and the obstruction from $H^1(Y,B)$ to inferring $\lambda=\Delta$ are in [source-recovery.md](../work/source-recovery.md).

## The complete even ring has few quadratic generators

The new [quadratic recovery theorem](../work/quadratic-recovery-geometry.md) works with the actual complete graph divisor $Q=2P-E$, where $P$ is the source pullback and $E$ is the ordinary exceptional divisor. Its entire base is a subscheme of $E$. Above an original curvilinear base point of length $k_p$, it is empty or one curvilinear section of length $\ell_p\le k_p$. Put $\ell_{\mathrm{vis}}=\sum_p\ell_p\le\Delta$.

On the source this gives a specified extension $B'\supset B_0$ of length $\Delta+\ell_{\mathrm{vis}}$. Quadratic sections have restriction rank exactly $\Delta$ there, and actual cubic products repair the missing layer. More substantially, write $R_n=H^0(X,nH)$. In the inherited finite-curvilinear, free-double, birational-first-image scope,

$$
\boxed{\dim\operatorname{coker}\bigl(\operatorname{Sym}^2R_2\longrightarrow R_4\bigr)
\le\ell_{\mathrm{vis}}\le\Delta.}
$$

The complete even ring $R^{(2)}=\bigoplus_{n\ge0}R_{2n}$ is generated as a module over $\operatorname{Sym}R_2$ by its unit and these degree-two generators. This is a statement about the complete source ring, rather than only the half-canonical module.

If every original base point is reduced and has an integral arithmetic-genus-one degree-one witness $C$ with the marked point $p$ smooth and $H|_C=\mathcal O_C(p)$, its tangent direction is exactly the visible point in its exceptional plane. The witness may be singular elsewhere. Under the inherited inequalities $r-9\Delta\ge2$ and $d=V-\Delta>8\Delta$, the whole source defect now satisfies

$$
\boxed{\mathcal R\simeq\bigoplus_p\mathbf C_{z_p},\qquad
\lambda=\Delta,\qquad\mathcal M=0.}
$$

Coincident images $z_p$ and arbitrary fibre attachments are allowed; no conormal or clean-fibre hypothesis is added. The same argument gives positive-twist vanishing on the normalized first image and independent quadratic normal jets at every base point. The complete even-ring formula becomes

$$
\boxed{\dim\operatorname{coker}\bigl(\operatorname{Sym}^2R_2\longrightarrow R_4\bigr)=\Delta,}
$$

with the missing classes identified by tangent first jets. The distinct degree-four multiplication of the half-canonical module into the canonical module has cokernel dimension $3\Delta$. These are different multiplication maps.

The inherited degree-one witness theorem only gives arithmetic genus at most one. Rational witnesses remain outside this equality theorem; the general upper bound on the even generator count still applies.

Resolving the base of $Q$ still gives a codimension-$\Delta$ subsystem of $|2H|$. It does not supply a new complete minimum selector or a smaller source volume. Also, $2H$ is not section-atomic, so the earlier generator theorem for a primitive minimum cannot be transferred to this even ring without a new argument.

## The entire even normalization quotient is now explicit

Write $\mathcal B=\bigoplus_{j\ge0}R_{2j}$, $S=\operatorname{Sym}R_2$, $C=\mathbf C[R_2]$, and $Q_{\mathrm{even}}=\mathcal B/C$. Throughout the retained finite-curvilinear scope, the projective support of $Q_{\mathrm{even}}$ has dimension at most one. Half-canonical generation puts the normalized first-image chart ring inside the quadratic-image chart ring; away from the finite small-contraction centres, the latter is a normal localization. Thus no divisorial normalization defect survives in the double image, without a Picard-rank or genus-one assumption.

When the complete base is reduced and every marked point has the arithmetic-genus-one witness specified above, actual restriction gives distinct lines $\ell_p$ in the quadratic image. The complete even-ring quotient is

$$
\boxed{Q_{\mathrm{even}}\simeq
\bigoplus_{p\in B_0}(S/I_{\ell_p})(-2).}
$$

This is an equality of the full graded module, including the affine vertex. It leaves no additional curve, point, thickness, or extension term. The proof uses the actual degree-five identity $R_5/(R_1R_4)=H^0(B_0,5H)$ to extend the tangent-generator relations to every quadratic coordinate. No Picard-rank assumption or additional volume-ratio inequality is needed. In particular, the third batch removes the preceding ratio assumptions from the exact even-generator count $g_{\mathrm{even}}=\Delta$; the first-image Artin-defect equality $\lambda=\Delta$ still retains its stated hypotheses.

The target conductor is exactly the reduced union of the lines, and its full scheme inverse in the normal ample model is exactly the reduced union of the embedded witness curves. Their finite gluing-defect sheaves agree, including at intersections. If $H$ is ample and the earlier high-volume inequalities hold, every connected target conductor has arithmetic genus zero; its inverse is a corresponding minimally glued configuration of genus-one curves. The ample hypothesis is retained for this last fibre-cohomology step.

The image ring has depth three and regularity four when $\Delta>0$. Its canonical module is the full even normalization; its unique deficiency module is the unshifted sum of the line rings. The exact algebra is in [even-normalization-geometry.md](../work/even-normalization-geometry.md), and the double-cover, inverse-conductor, and gluing proofs are in [even-conductor-line.md](../work/even-conductor-line.md).

For rational witnesses, reduced-point jets allow only the normal types $\mathcal O(a)\oplus\mathcal O(-2-a)$ with $a=-1,0,1$. An isolated rational first-image fibre has zero Artin defect and complete quadratic conic restriction. A genuinely rational ample-model witness with rank-two quadratic restriction instead gives a nonnormal line and requires at least two even generators; consequently $\Delta=1$ excludes that ramified rational branch. These alternatives do not exclude the remaining conic branch. See [rational-witness-geometry.md](../work/rational-witness-geometry.md).

## Elliptic geometry controls formal thickness

For a reduced local-complete-intersection fibre $F$ in a smooth graph, vanishing

$$
H^1(F,\operatorname{Sym}^m(I_F/I_F^2))=0\qquad(m\ge1)
$$

makes the full defect stalk a residue-field module of dimension $h^1(F,\mathcal O_F)$. Formal functions controls all infinitesimal thickenings, so the full scheme fibre need not be reduced.

This gives defect length one for a supplied smooth elliptic degree-one witness through one reduced base point. It also applies to a nodal elliptic core with rational trees under explicit positive-conormal conditions, including some fibres meeting several exceptional planes.

For a smooth elliptic witness with split normal bundle $P\oplus P^{-1}$, an actual lc residual boundary at an odd index $j>2$ forces $P$ to have odd torsion order $3\le n\le j$. The second batch retains the next coefficient's evaluation defect, so the normal-invariant dimensions telescope. When all base points are reduced and have the required smooth witnesses, the resulting source-curve degree budget is

$$
\sum HC_i\le12\Delta\qquad\text{if }r/\Delta\ge32.
$$

This is a curve budget, not the volume of a movable source divisor. The exact telescoping inequality and mixed-base version are in [elliptic-first-integral.md](../work/elliptic-first-integral.md); the formal-thickness and torsion results are in [elliptic-torsion.md](../work/elliptic-torsion.md). The displayed numerical range also satisfies the preceding exact-defect theorem's inherited inequalities.

In the same minimum-selector setting, finite normal holonomy of order $n$ together with infinite Ueda type produces a covering family of curves of $H$-degree $n$. The inherited covering inequality then gives

$$
H^3\le27n^3.
$$

Consequently the cubic-lc three-torsion branch with $H^3\ge730$ must have finite Ueda type. Nonzero obstruction classes are compatible with the Calabi–Yau volume form; no bound on their first nonzero order is proved. See [elliptic-formal-neighborhood.md](../work/elliptic-formal-neighborhood.md).

The new [actual point-jet calculation](../work/elliptic-obstruction-geometry.md) identifies the first quadratic Ueda class with an invariant fourth-order residue of each actual cubic section. Two independent cubic forms with vanishing residues kill that first class. A squarefree cubic leading form makes the residual pair lc near the witness regardless of that residue. Formal neighborhoods preserving both a squarefree cubic first integral and a volume form can have arbitrarily late finite Ueda obstruction; this is a formal diagnostic, with no claim of projective CY realization. A global multiplication constraint on the actual residues remains necessary.

## A spectral route produces a source prime

Suppose a biregular automorphism has one simple Salem factor of degree greater than two on $N^1(X)_{\mathbf Q}$, with only cyclotomic complementary factors. Let $u,v$ be its reciprocal nef eigenvectors. If $c_2(X)\ne0$, the new orbit argument gives an effective prime $E$ with $c_2(X)E<0$, unless $uv$ is positively proportional to $c_2(X)$.

In the proportional remainder, the rational Salem space $W$ has a Lorentzian form $Q$ satisfying

$$
ab=Q(a,b)c_2(X)\quad(a,b\in W),\qquad c_2(X)W=0.
$$

The negative prime enters the inherited contraction program with its endpoint and Hodge-cost gaps retained. The Lorentz description does not itself supply a rational nef divisor. This route requires the stated automorphism and leaves the Picard-one, finite-automorphism case untouched. See [nef-geometry.md](../work/nef-geometry.md).

In the proportional remainder, the action on the cyclotomic complement is now proved finite. After a power, it is the identity. The natural orbit subtraction $A_n=(g^n)^*H+(g^{-n})^*H-2H$ then lies exactly in $W$, with $A_n^3=c_2(X)A_n=\chi(X,A_n)=0$. Thus a hidden polynomial term from a Jordan block cannot supply nonvanishing. A more general equality subtraction has a constant Euler value and still needs geometric positivity and higher-cohomology control. See [chern-null-orbit.md](../work/chern-null-orbit.md).

## A direct Hodge budget avoids counting transition steps

For an actual chain in the specified small-transition, smooth-del-Pezzo type-II, and smooth ruled genus-at-least-two type-III scopes, use $P(X)=h^{1,1}(X)+2h^{2,1}(X)$. The nonordinary small-contraction rank and the stated divisorial steps need no positive charge. If the endpoint has Hodge sum at most $B_0$, then

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)
\le2B_0-1+\sum_i(r_{C,i}-2q_{N,i})_+.}
$$

Here $r_C$ and $q_N$ are the cyclic nodal rank and relation rank of the actual small step. The signed formula can retain credits from other steps. Bounded fundamental circuit size gives a further bound without any dependence on chain length or polarization volume.

No universally available path, endpoint bound, or circuit-excess bound has been produced. Smooth deformations of a Picard-one strict CY remain Picard one and supply no outgoing projective contraction. Integral local Hodge data and full local Torelli also admit arbitrary degree-three rank abstractly; geometric realization is not asserted. The exact chain hypotheses, proof, and endpoint obstruction are in [direct-hodge-reduction.md](../work/direct-hodge-reduction.md).

The new [nodal-geometry theorem](../work/nodal-circuit-geometry.md) separates part of this route from the elliptic conductor: with the stated small ample contraction, cubic embedding, and actual odd-index lc residual, a smooth elliptic degree-one witness is disjoint from every nodal exceptional curve. Descended node functions force a normal root of multiplicity at least $(j+1)/2$, contradicting the odd-index lc bound. Remote circuits remain uncontrolled. The same note shows that changing projective rulings or making a sufficiently small deformation of one complete circuit target cannot shorten that circuit; a different global contraction or degeneration is required.

## Remaining general step

No uniform bound for $\gamma$, actual source-volume recovery, or counterexample sequence has been obtained. The source-recovery results still retain the inherited finite-base and small-graph hypotheses; they do not cover every CY threefold without further reduction.

The most concrete new global object is the reduced conductor pinching, with its full graded normalization quotient and inverse curves known in the stated sector. A successful continuation must turn this geometry into a smaller complete source divisor or an absolute invariant bound. The canonical route now requires a change of divisor trace, rather than a more complicated pure-ideal subtraction. Rational or thick-base witnesses, actual finite Ueda residues, and remote circuit/endpoint control remain separate gaps. The [continuation record](../work/continuation.md) preserves the exact entry points and unresolved dependencies. The original research goal remains active.
