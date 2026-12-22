# Integral nef repair through normal and semismooth members

Date: 2026-11-01. **The unrestricted uniform Hodge bound remains unresolved.** The ninth batch, committed as `7a1fca8`, removes the canonical-singularity hypothesis from the actual integral nef repair. Any integral normal second-subtraction member suffices: Yau's hypersurface-cycle inequality and the actual Cartier intersection budget force every repair curve to avoid all non-Du-Val points. The following batch also reduces negative curves on integral nonnormal members and treats a specified semismooth conductor class. Extra normalization-sheet curves also acquire intrinsic genus and first-derivative bounds, while a Hilbert-polynomial obstruction excludes CY smoothing of the repaired integral image with its inherited polarization. The existence of a suitable member, a genuinely different CY source operation, and a universal Hodge endpoint remain unproved. New deductions await separate mathematical review.

## Target and input

The target is a single integer bounding $h^{1,1}(X)+h^{2,1}(X)$ for every smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No polarization, fibration, degree, or fundamental-group bound is assumed.

[ENTRY.md](../ENTRY.md) was read in full. The [input authority](../input/README.md) governs this exploration. The October 3 numerical-semiampleness paper and its September companion results are adopted in their stated hypotheses and quantifiers. The [previous unit](../../calabi-yau-threefold-hodge-bounds-2/output/result.md), at `535f63b`, and the [source-recovery attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/output/result.md), at `e2eebb6`, are starting points with their recorded evidence status. Their previous pauses and route priorities do not constrain this unit.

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

The new [Cartier trace operation](../work/adjoint-trace-operation.md) supplies an actual alternative. At the terminal $D=K+2M$ endpoint, each $D$-null $K$-negative extremal contraction is an ordinary weight-one point blowdown. After these, the remaining $D$-map is crepant and $M$ descends as a Cartier divisor $H$. The target satisfies $A=K_Z+2H$ and

$$
A^3-4\gamma=K_ZA(A+2H)\ge0.
$$

An integral half-root of the ample adjoint gives a CY target precisely when the canonical support vanishes. Surviving support instead makes the proposed replacement by $A/2$ increase the objective.

In a supplied simultaneous disjoint weighted-point presentation, a divisible nef source trace $mA$ can be divided by $m\ge2$ while rounding down the exceptional weights in their Cartier lattice. This produces an integral nef-big divisor with strictly smaller $J$. For ordinary points,

$$
J_{\mathrm{new}}\le\frac{4m-3}{m^3}J_{\mathrm{old}}\le\frac58J_{\mathrm{old}}.
$$

Thus a minimizing presentation of this type has primitive source trace. The result does not bound that primitive degree or extend the rounding argument to arbitrary infinitely near configurations.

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

## An actual smooth Fano ambient and complete conductor system

The exact even quotient now gives actual simultaneous square relations for changed primitive generators:

$$
z_p^2=F_p\in C_4.
$$

Cross products involve only the unit and the two participating generators, so any selected subset gives a compatible finite birational partial normalization. The actual double-image ideal is generated in degrees at most four. Quartic representatives of the square relations can therefore be varied by its globally generated fourth twist while keeping the source fixed.

If $H$ is ample and $n=h^0(2H)\ge8\Delta+12$, these choices place the unchanged smooth source inside a globally smooth connected finite flat cover

$$
Y\longrightarrow\mathbf P^{n-1},\qquad
\deg(Y/\mathbf P^{n-1})=2^\Delta,
\qquad K_Y=(2\Delta-n)L,\quad L|_X=2H.
$$

Thus $Y$ is Fano. The proof controls the embedding dimension of the nonnormal double image and chooses all branch gradients simultaneously. No disjointness, smoothness, or common trace-free lifting condition on the conductor curves is required. The condition $r-9\Delta\ge2$ already implies the displayed numerical room. The ambient sign group has an orbit of $2^\Delta$ distinct source copies, with trivial stabilizer; it supplies no source quotient. The complete source polarization still has volume $8V$. See [even-source-operation.md](../work/even-source-operation.md).

There is also a complete ideal operation in the ample genus-zero-conductor scope. If the conductor has $k$ connected components and linear-normality deficit $\varepsilon$, then

$$
0\le\varepsilon\le k-1,\qquad
\operatorname{reg}\mathcal I_Z\le\varepsilon+2,
\qquad R_{2n}\twoheadrightarrow H^0(D,2nH)\quad(n\ge\varepsilon+1).
$$

The full source ideal system $\mathcal I_D(2(\varepsilon+2)H)$ is globally generated and becomes a nef-big birational divisor on its principalization. Its section space is exactly the complete ideal system stated. Its volume retains a large multiple of $V$; even a lower-degree ideal transform on a non-CY blowup would still require recovery as a complete Cartier divisor in the CY flop class before invoking the source minimum. See [conductor-tree-operation.md](../work/conductor-tree-operation.md).

The fifth batch determines the actual single-reflection union. A reflected copy meets $X$ in the scheme union $S_p\cup C_p$, with $S_p\in|4H|$ and intersection ideal $z_pI_{C_p}$. The two-copy union and its $S_2$-repair have Euler characteristics

$$
4-\frac{32V+c_2(X)H}{3}<0,
\qquad
-\frac{32V+c_2(X)H}{3}<0,
$$

respectively. Neither admits a proper flat smoothing to a strict CY threefold. There is a different explicit flat root-collapse family with the original Hilbert polynomial and special algebra $A_p\ltimes(B/A_p)$, but its nonzero fibres remain the same polarized source. Every ambient sign-subgroup quotient also preserves the source function field. See [ambient-source-descent.md](../work/ambient-source-descent.md).

The special root-collapse sign also cannot extend fibrewise through an integral polarized smoothing: its anti-invariant Hilbert polynomial has degree one, while a nontrivial involution on an integral threefold gives degree-three anti-invariant growth. The known family only extends that sign together with inversion of its base parameter. Thus it does not supply the ambient involution required below. See [root-collapse-equivariance.md](../work/root-collapse-equivariance.md).

The ambient normal sign now has an exact geometric explanation: the twisted normal bundle is the ramification elementary modification of a globally generated sheaf. Its first nef boundary has nonnegative canonical degree on its entire null face, and its positive dual slopes cannot map to $T_X$. Adjoining redundant polynomial roots can make the determinant more negative while preserving $X$, $H$, and the actual primitive conductor count. Thus these particular contraction and foliation routes need information beyond the ambient sign. See [ambient-normal-geometry.md](../work/ambient-normal-geometry.md).

## The global elliptic Serre bundle

A supplied smooth degree-one elliptic witness with the inherited acyclic normal bundle gives

$$
0\to\mathcal O_X\to\mathcal E\to I_C\to0,
\qquad\det\mathcal E=\mathcal O_X,
\qquad\operatorname{End}(\mathcal E)=\mathbf C[\epsilon]/(\epsilon^2),
\qquad\operatorname{Ext}^{1,2}_X(\mathcal E,\mathcal E)=0.
$$

Both $\mathcal E$ and its endomorphism bundle have vanishing intermediate cohomology in every $H$-twist in the retained quadratic-jet scope. In particular, every positive-degree source system restricts completely to the first infinitesimal neighborhood $V(I_C^2)$. The bundle is slope-semistable but Gieseker unstable, so stable-bundle moduli cannot be substituted for these actual conclusions.

The curve, its reduced base point, and the semiample nef-big polarization persist under small smooth deformations. This does not assert that the polarization remains a global minimum. See [elliptic-serre-operation.md](../work/elliptic-serre-operation.md).

The companion [nefness criterion](../work/elliptic-serre-nef.md) reduces $\mathcal E(H)$-nefness to contact with the finitely many other curves in $\operatorname{Bs}|H I_C|$. It is equivalent to nefness of $\pi^*H-E_C$ on the curve blowup. When $H$ is ample, all marked witnesses are smooth, and the inherited high-volume inequalities hold, exact fibre genus forces minimal gluing and proves this nefness for every witness. The same conclusion holds for a smooth odd-index-lc witness even with singular other witnesses; a singular attachment could occur only for a doubled nontrivial two-torsion normal bundle.

For $V>3$, the resulting nef-big transform has cube $V-3$ and gives $\gamma(X)\le2V-4$, but its adjoint is still $\pi^*H$ and has volume $V$. It is a neutral adjoint operation, not a smaller complete source divisor.

## The second threshold is an actual plane-curve problem

At the marked reduced point of a supplied smooth elliptic witness, its first curve neighborhood has three sections, and their first point jets are an isomorphism. Thus

$$
\boxed{H^0(X,HI_C^2)=H^0(X,H\mathfrak m_p^2),\qquad
\dim H^0(X,HI_C^2)=r-3.}
$$

The subsystem is precisely the hyperplanes through the actual exceptional plane in the raw first image. Its positive-dimensional base is a finite set of curves. The second subtraction is nef exactly when $HD\ge2m_D$ for each other base curve, with $m_D$ its full contact with $C$ on the normalization. This keeps finite-normalization identifications with the plane in the test. See [elliptic-plane-projection.md](../work/elliptic-plane-projection.md) and [elliptic-second-threshold.md](../work/elliptic-second-threshold.md).

The next normal lifting defect is exactly $H^1(X,\operatorname{Sym}^3\mathcal E(H))$. The third symmetric power is never ACM in all twists: its untwisted intermediate cohomology has dimension $h^0(C,\operatorname{Sym}^2N^*)\ge1$. Thus the previously proved ACM statement for $\mathcal E$ and its endomorphisms does not extend automatically to the needed next neighborhood.

The sixth batch nevertheless proves complete third-neighborhood restriction in every degree $n\ge4$, using products of actual first-normal lifts. The remaining obstruction dimensions decrease under multiplication by the marked degree-one section. Their total graded dimension is at most nine, or twelve for the doubled two-torsion normal type. In the split normal sector with rank-two evaluated quadratic image, the entire obstruction is one chain $\mathbf C[\sigma]/(\sigma^\ell)$ with $1\le\ell\le3$. Actual global endomorphism commutators further restrict the longest three-torsion case to a pencil containing a pure quadratic generator. See [elliptic-positive-lifting.md](../work/elliptic-positive-lifting.md).

The new [global endomorphism calculation](../work/elliptic-endomorphism-algebra.md) proves that a nonzero degree-one quadratic-normal image supplies a general regular trace-free endomorphism $K$ with a finite lci zero scheme of length $V+4$. There is exactly one degree-one source section through that zero scheme, namely $u=\operatorname{tr}(JK)$. The determinant differential has kernel precisely $\mathbf C[J,K]$; its local fibre is the actual unipotent conjugation orbit and preserves $u$. In the Picard-one primitive sector, a nonzero second-vanishing source section gives a genuine quadratic spectral field extension. Its eigenline hypersurface has canonical class pulled back from $H$ and canonical cube $2V$, so this spectral construction does not supply a CY source. Transverse zero points give nodes; reducedness is not inferred for every lci zero scheme.

A globally nilpotent lift with nonzero normal restriction would instead force an actual rigid effective divisor decomposition $H=2A+B$ with $AC=0$ and $BC=1$. Its component through $C$ is smooth along that curve and has elliptic self-intersection zero. This is impossible in the Picard-one minimum-selector sector. A pure quadratic normal term alone does not make its lift globally nilpotent. See [elliptic-nilpotent-eigenline.md](../work/elliptic-nilpotent-eigenline.md).

The subsequent [surface-singularity calculation](../work/spectral-canonical-member.md) shows why spectral regularity does not finish the member problem: a generically nonnormal base curve can lie where the spectral cover is étale. A different actual atomicity argument does constrain integral lci multiple-base curves. If $U_2\subset H^0(HI_D^m)$, $r\ge8$, and $\rho_D$ is the actual restriction rank to $D$, then

$$
\frac{m(m+1)}6\left(3HD-(2m+1)(p_a(D)-1)\right)\ge\rho_D.
$$

In particular a double base requires $3HD-5p_a(D)+5\ge\rho_D$. This excludes a base-disjoint source curve mapping birationally to a smooth plane quartic or higher-degree smooth plane curve. Curves meeting the original base retain an extra degree term, and rational, elliptic, non-lci, and isolated-singularity cases remain.

In the ample smooth genus-saturated scope, every contracted threshold-two obstruction has degree and contact one. Each selected elliptic component has at most two attachments in its normalized fibre, located by the determinant of its first normal evaluation. Certain elliptic attachments force equality of the two second-order subsystems and coincidence of their raw exceptional planes. Higher-degree obstructions belong to the extra normalization-curve sector over the raw plane. See [elliptic-plane-curve.md](../work/elliptic-plane-curve.md).

In the more specific single-base-point sector, additional contracted fibres are actual rational degree-one curves transverse to $C$ at $p$; the presence of one forces $\epsilon(H;C)=1$. An actual quartic leading form with an ordinary triple point at the tangent of $C$ bounds the $(-1,-1)$ rational walls by three. Other rational normal types are not included in that count. A global lc cubic residual, or an actual Du Val second-subtraction member with no fixed prime, supplies a projective contraction and a relative anti-canonical program. Local inverse Francia flips retain an index-two correction; local lc calculations alone do not supply the global boundary. See [elliptic-wall-trace.md](../work/elliptic-wall-trace.md).

## A normal exceptional plane gives the second threshold

The actual quadratic point jets supply a new geometric criterion. A common zero normal direction forces a whole nonnormal line in the raw exceptional plane: the raw map loses its transverse differential along that line, while the small normalized map is an isomorphism at a general point. In particular, every additional contracted fibre through $p$ forces the line joining its tangent direction to that of $C$ into the raw nonnormal locus.

Let $Z_{\mathrm{nn}}$ be the raw nonnormal locus. If $\dim(Z_{\mathrm{nn}}\cap\Pi_p)\le0$, the evaluated quadratic image must have rank two; the doubled two-torsion and indecomposable normal types are excluded. In the retained ample smooth genus-saturated scope, those two independent coefficients exclude attachments to $C$ and every other contracted fibre on its actual plane. Extra normalization branches over isolated points are disjoint from $C$. Therefore

$$
\boxed{\dim(Z_{\mathrm{nn}}\cap\Pi_p)\le0
\quad\Longrightarrow\quad\epsilon(H;C)\ge2.}
$$

This gives the actual nef divisor $Q=\pi^*H-2E$, with $Q^3=V-12$, $K_WQ^2=4$, and adjoint volume $V-3$ when $V>12$. No degree-one lifting vanishing is assumed. See [elliptic-ruled-quadric.md](../work/elliptic-ruled-quadric.md) and [elliptic-surface-existence.md](../work/elliptic-surface-existence.md).

If the raw image is normal near the whole plane, a general member of $|Q|$ is also smooth and integral, except when the normal line has exact order four and the actual quadratic image is the diagonal pencil. The proof handles the actual base derivatives on the exceptional ruled surface and at every other original base point. The exception concerns smoothness only; the nef conclusion still holds. In particular the odd-three-torsion normal sector has no such exception. Positive-dimensional raw nonnormal loci, rather than an assumed genericity of members, now locate the remaining curve-wall problem in this scope.

## The raw normalization is an actual endomorphism ring

Let $C_{\mathrm{raw}}=\mathbf C[R_1]$, let $N$ be the actual half-canonical module, and let $A_{\mathrm{norm}}$ be the complete normalized first-image section ring. Then

$$
\boxed{A_{\mathrm{norm}}=\operatorname{End}_{C_{\mathrm{raw}}}(N),\qquad
(A_{\mathrm{norm}})_j=\{a\in N_j:aq\in N_{j+2}\}}
$$

for one appropriately chosen actual $q\in N_2$. These equalities include the affine vertex and retain the full curvilinear base. The trace $N\operatorname{Hom}_{C_{\mathrm{raw}}}(N,C_{\mathrm{raw}})$ equals the normalization conductor outside the finite positive-fibre images. On that open set the normalization is also one actual blowup of the fractional half-canonical module.

If $g$ is the number of quadratic module generators, the actual presentation gives conductor annihilators of degrees at most $g+2$. Their restrictions to an exceptional plane detect its positive-dimensional nonnormal locus through their common divisor, or through their all vanishing identically. In the retained reduced genus-one sector, the normalization algebra is generated over $\operatorname{Sym}R_1$ in degrees $0,2,3$. The common-divisor test is explicit, but no universal vanishing or bound independent of the source is proved. The finite modification retains the old pullback polarization. See [first-image-endomorphism.md](../work/first-image-endomorphism.md).

The new [conductor-curve theorem](../work/first-image-conductor-curve.md) separates the geometry further. Generic whole-plane nonnormality is equivalent to zero quadratic point jets or a coincident actual plane image. Otherwise conductor curves consist of at most two ramification lines, intersections with other planes, and genuine extra source-curve branches. A reduced relation matrix has one binary cubic row and $g-2$ linear rows; its plane common divisor $f$ satisfies $\deg f\le g+1$ and $\deg f-\operatorname{mult}_qf\le g-2$. Nonlinear components therefore retain actual source curves rather than being unidentified normalization support.

## The negative curve has an absolute contact budget

In the split non-two-torsion, smooth genus-saturated sector, assume the actual quadratic-normal image has dimension at least two and exclude the specified order-four diagonal pencil. Two general members of $Q=\pi^*H-2E$ have complete-intersection cycle of $E$-degree four. Any fixed horizontal ruled section has $E$-degree zero. Hence

$$
\boxed{\sum_D a_Dm_D\le4,\qquad
\sum_{QD'<0}HD\le7.}
$$

Here $a_D$ is the actual intersection multiplicity and $m_D$ the normalization contact with $C$; extra normalization-sheet curves are included. The order-four fixed vertical fibre keeps its explicit multiplicity correction and is not included in this degree bound.

A repeated negative base curve would consume the whole four-unit contact budget and have degree and contact one. The [base-curve adjunction theorem](../work/elliptic-base-curve-adjunction.md) excludes it when $V>10$: blowing up the forced double rational curve produces an actual integral surface with an elliptic curve of square zero, orthogonal to a Cartier class of square $V-10>0$, contradicting Hodge index. The order-four case is handled separately by its moving crossing points. Thus no negative base curve is generically repeated in the stated two-dimensional quadratic-image sector.

For contracted degree-one rational walls through $p$, the exact first-normal image has dimension $j_D-2$, and $j_D\ge3$. A nonsquare point quadratic forces normal type $(-1,-2)$ upstairs and makes a general member smooth along the whole wall. In the one-axis pencil, an ordinary wall has exact $j_D=3$ and only a Du Val point at the fixed crossing. The other normal types have explicit rank thresholds $4$ and $5$; lower-rank finite derivative residues and zero-contact base curves remain. These refine the local member geometry. The ninth-batch repair below needs only global normality, so isolated noncanonical residues no longer impose a separate repair gate.

The ninth-batch [extra-sheet calculation](../work/bounded-conductor-branch.md) uses atomicity on $D$ and $C\cup D$ to bound the normalization genus plus intrinsic singularity away from $C$ by three, or two for a nonlinear plane image. An actual weighted Wronskian in $H^0(X,6H)$ bounds the total first-derivative residue away from $C$ by $38$. This includes generic-rank-one derivative systems and does not bound higher formal width. For a smooth strict transform with two generic normal directions, at most two residue units remain. The sole double-residue case has $d=7$, contact four, and normal bundle $\mathcal O(-3)^{\oplus2}$ upstairs; an actual point-blowup/Hodge-index argument excludes its possible triple point when $V\ge16$, without requiring global normality.

The next [normalization-conductor reduction](../work/nonnormal-negative-curve.md) is stronger for any given integral member that is generically smooth along its negative curves. Finite duality and the minimal exceptional intersection matrix give an effective integral correction $K_{\widetilde S}=f^*K_S-Z$, including the nonexceptional conductor. The same Hodge inequality forces every such negative curve to have source degree and contact exactly one. There are at most two: two disjoint $(-2)$-curves avoiding $Z$, or a unique $(-1)$-curve meeting $Z$ once. Higher-degree extra-sheet curves are excluded without global normality. An unmarked degree-one rational line can remain, since subtracting contact with $C$ is different from subtracting the original complete base conditions.

## A normal surface supplies an integral nef repair

Write $W=\operatorname{Bl}_C X$, $M=\pi^*H_X-E$, and $Q=\pi^*H_X-2E$. Suppose $M$ is nef, $V=H_X^3>45$, and there is an **actual integral normal** $S\in|Q|$. No canonical or log canonical singularity assumption is required. On the minimal resolution put

$$
H_S=f^*(M|_S),\qquad K_{\widetilde S}=H_S-Z_K,\qquad
B=f^*(E|_S).
$$

Here $Z_K$ is effective and integral, $H_S^2=V-5=s>40$, $B^2=-1$, and $H_SB=3$. Both Cartier pullbacks are orthogonal to every exceptional cycle. Hodge index and adjunction make the strict transform of a negative curve rational, with $(D^2,Z_KD)=(-2,0)$ or $(-1,1)$.

The second case cannot occur. For the fundamental cycle $Z_f$ of an encountered non-Du-Val point, set $d=-Z_f^2$. Yau's hypersurface theorem gives $Z_K\ge(d-2)Z_f$, forcing $DZ_f=1$ and $d\in\{2,3\}$. The projection of $B$ to the negative definite span of $D,Z_f$ then costs $d/(d-1)\ge3/2$, while its entire available negative norm is only $1+9/s<3/2$. Thus every actual negative curve avoids the non-Du-Val locus. The precise source and local calculation are in [canonical-cycle-curve.md](../work/canonical-cycle-curve.md).

Every blowup is consequently a local Du Val operation. The centre is a smooth rational curve; its full ideal cycle on one fixed minimal resolution is effective, integral, has square $-2$, and gives the usual reflection of $B$. Noncanonical germs remain unchanged. A finite negative definite lattice makes the process terminate without a bound on the number of operations. The resulting smooth projective model $T$ carries an integral normal nef-big divisor $A$ satisfying

$$
\boxed{A^3=V-12,\qquad K_TA^2=4,\qquad
K_T+A=g^*M,\qquad \operatorname{vol}(K_T+A)=V-3.}
$$

The complete degree-one section space and complete adjoint ring are preserved, and $\gamma(X)\le2V-20$. The [normal-member theorem](../work/elliptic-normal-surface-repair.md) supersedes the member restriction in the earlier [Du Val repair](../work/elliptic-du-val-repair.md). Arbitrary crepant extraction through noncanonical points would not justify it: a smooth-curve blowup through a surface point of multiplicity at least three has nonnormal strict transform, and even multiplicity-two examples can require new surface-resolution blowups. The actual intersection exclusion is what avoids those failures.

An integral normal member still has to exist. Once it does, its isolated noncanonical singularities are no longer an additional gate. The repaired divisor remains on a non-CY blowup, so its smaller adjoint volume is not yet a smaller complete CY source polarization.

The tenth batch extends this to a specified **semismooth** nonnormal class. Assume the nonnormal locus consists of smooth disjoint double curves avoiding the original $E$, with only ordinary double crossings and pinch points along them; away from those curves the member is normal. In this scope a negative curve either avoids the conductor and undergoes the previous $(-2)$ repair, or is the unique normalization $(-1)$-curve meeting the conductor once. The latter has a smooth ambient image: an ordinary crossing requires one curve blowup, and a pinch requires two. Both [local repair blocks](../work/pinch-wall-repair.md) preserve the same cube, canonical charge, complete adjoint, and degree-one section space.

Each conductor block lowers the affected downstairs conductor degree by one. This loss cannot exhaust the degree: if its initial degree is $d>0$, its full normalized inverse image $F_n$ after $n$ blocks has

$$
H_SF_n=2d,\qquad B_nF_n=2n,\qquad F_n^2\ge-d-4-n.
$$

Together with $B_n^2=-1$ and $H_SB_n=3$, Hodge index rules out $n=d+1$ for $H_S^2>40$. Thus each conductor has at most $d$ such blocks and always has nonnegative degree. Between the finitely many normalization changes, the fixed-surface root lattice terminates the ordinary repairs. The [conductor termination theorem](../work/conductor-reflection-lattice.md) consequently gives the same final invariants displayed above for this actual semismooth member. It does not assume a bound for its conductor degree or the total number of blowups. Higher multiple curves, singular conductor, and worse nonnormal points remain outside the theorem.

There is also a sharper local boundary test. In the split non-two-torsion sector, an actual quadratic-normal image of dimension at least two gives a reduced simple-normal-crossing general restriction to the exceptional ruled surface, with at most two crossings. If the ambient member is normal nearby, those crossings give only Du Val $A_n$ points. This includes the order-four diagonal case at the canonical level and does not require rank-two point evaluation. Nonnormality near the ruled surface must then arrive along an ambient base curve through one of those crossings. See [elliptic-quadratic-boundary.md](../work/elliptic-quadratic-boundary.md).

The new [low canonical charge calculation](../work/low-canonical-adjoint-descent.md) determines the whole canonical-support ring under $L=K_T+A$: it is unchanged through the rational reflections and is the complete ring of the original elliptic ruled surface. In positive degree $m$ it has exactly $m(m+1)$ sections and no higher cohomology. The actual source-adjoint deficit is

$$
h^0(X,mH)-h^0(T,K_T+mA)=2m^3-m^2.
$$

The semiample $K_T+2A$ contraction is crepant, descends the nef divisors as Cartier divisors, and retains at most five canonical-support primes. In the stated rational-exceptional scope its middle intersection cohomology is $H^3(X)\oplus H^1(C)(-1)$, independent of reflection count. See [repaired-adjoint-contraction.md](../work/repaired-adjoint-contraction.md).

Pushing the unchanged divisor trace to any smooth CY flop model recovers the original complete ring $R(X,H)$ and volume $V$. An $A$-trivial crepant sequence also preserves $K_TA^2=4$ and cannot end with numerically trivial canonical class. Thus ordinary trace-preserving recovery is now explicitly excluded as the missing volume decrease: a genuinely different integral trace or another global comparison is necessary.

The ninth-batch [transition obstruction](../work/canonical-charge-transition.md) extends this limitation beyond ordinary birational recovery. For a reduced integral polarized central image $Z$, let $P$ be the actual pulled-back polarization on its resolution and $d\ge0$ the polarized degree of its normalization-defect surface cycle. Any smooth polarized general fibre $G$ satisfies

$$
K_GB_G^2=K_TP^2+2d.
$$

The positive canonical charges of $A$, $L$, and every nonzero nonnegative combination exclude a CY smoothing, without assuming a $\mathbf Q$-Gorenstein total family. A reducible cap can cancel the quadratic Hilbert coefficient, but the actual standard normal-cone cap restores the lost cube and the entire original Hilbert polynomial. Every smooth CY smoothing of that standard cap is a deformation of $X$, so its Hodge numbers are unchanged. Canonical ribbons and higher primitive curvilinear CY thickenings are also excluded as proposed connected-smoothing mechanisms. A different central geometry is still needed.

The [local conductor calculation](../work/elliptic-conductor-repair.md) records what happens outside the actual normal-member budget: blowing up a line on a cubic simple-elliptic cone creates a reduced elliptic conductor double-covering $\mathbf P^1$, with four pinch points. One further curve blowup gives a smooth two-component integral boundary preserving the adjoint, with cube change $-4$ and canonical-charge change $+4$. This is a controlled local replacement, not a global nef-repair theorem, and the original cone wall is excluded by the actual intersection budget above.

## An ambient involution gives a different CY field

The intrinsic elliptic ruled surface has a polarized involution covering $c\mapsto2p-c$ and interchanging the normal summands. Its extension to the source is an additional global requirement. In the order-three normal sector, the first Ueda shear class already has to satisfy $a=-\lambda^3b$ for the chosen normal interchange; a one-sided nonzero class forbids that extension. Higher extension and algebraization conditions remain. The ruling itself cannot extend to an elliptic-base rational map of a strict CY, and covers branched only in canonical exceptional support reduce to étale source covers. See [ruled-symmetry-extension.md](../work/ruled-symmetry-extension.md) and [canonical-ruling-extension.md](../work/canonical-ruling-extension.md).

Suppose an actual involution $\tau$ of $X$ with this action is supplied, together with $\tau^*H\simeq H$. It is symplectic. Blow up its disjoint fixed curves $F_i$ and take the quotient; the result is a smooth strict projective CY threefold $Y$. If $\varepsilon_i$ is the chosen linearization character of $H$ on $F_i$, then

$$
q^*A=\pi^*H-\sum_{\varepsilon_i=-1}E_i
$$

is the pullback of an actual Cartier divisor on $Y$. Its complete section space is $R_1^+$, of dimension at least two by the reduced base-point first jets. Remove the actual fixed divisor of $|A|$ to obtain a nonzero movable Cartier divisor $M$. That fixed divisor is supported only on negative-character branch divisors; on the source blowup its removal changes their weights from one to positive odd integers.

The [movable quotient repair](../work/quotient-movable-repair.md) runs a terminating $M$-MMP. Movability excludes divisorial contractions, and Cartier flops in dimension three preserve smoothness. It therefore gives a smooth CY $Y^+$ with a nonzero semiample Cartier divisor $M^+$ satisfying

$$
\boxed{(M^+)^3=\operatorname{vol}(M)<V/2.}
$$

The strict inequality follows before the flop program by comparing the actual corrected trace with a small nef subtraction from the ample source polarization. It does not use the nonnef cube as volume. Zero cube gives a genuine CY fibration; positive cube gives a nef-big polarization. **Initial nefness and raw-image normality are no longer hypotheses of this field operation.** The actual polarized ambient involution remains required.

For the unmodified trace when it is nef, the direct exact formula is still

$$
\boxed{A^3=\frac12\left[V-\sum_{\varepsilon_i=-1}
\bigl(3HF_i-2g(F_i)+2\bigr)\right]<\frac V2.}
$$

In that direct nef case, the elliptic witness becomes an actual $(-1,-1)$ rational null curve. A positive-character fixed component also supplies a projective crepant ruled-divisor contraction, with Cartier descent and the usual genus contribution to middle intersection cohomology. The [finite nefness criterion](../work/quotient-nef-criterion.md) proves that, under raw normality and smooth genus saturation, only invariant elliptic fibre components with negative section character can obstruct this unmodified trace. Every rational and exceptional-bundle test passes automatically; with one reduced base point the bad elliptic list is empty.

The exact Hodge comparison is

$$
s(X)=2s(Y)-2\rho^++2\rho^--k-3\sum_i g(F_i),
\qquad s=h^{1,1}+h^{2,1}.
$$

Here $k$ counts fixed curves and $\rho^\pm$ are the two eigenspace dimensions in $H^2(X,\mathbf Q)$. Flops preserve $s(Y)$, so $Y$ can be replaced by $Y^+$ in this formula. In Picard rank one, $k\ge2$, $h^{1,1}(Y^+)=1+k\ge3$, and $s(X)\le2s(Y^+)-4$. Thus the zero-cube branch gives a uniform bound from the known fibred sector. The positive-cube branch does not give an absolute bound under arbitrarily many iterations, and Picard rank at least three does not itself prove a fibration. The ambient involution has not been constructed universally. The direct quotient and Hodge formulas are in [primitive-trace-geometry.md](../work/primitive-trace-geometry.md).

## A connected elliptic centre has a neutral nef operation

For an actual connected configuration of $m$ selected smooth elliptic witnesses in the stated minimal-gluing scope, the reduced centre is a nodal chain or a single ordinary triple-axis configuration. An explicit smooth principalization retains the complete ideal and has $K_T=E$. Its simultaneous first subtraction is genuinely nef and satisfies

$$
\boxed{M=P-E,\qquad M^3=V-m-2,\qquad K_TM^2=2,
\qquad K_T+M=P.}
$$

Its adjoint volume is unchanged. Doubling the whole centre does not repair the single-curve obstruction: for $m\ge3$ a valence-two ruled exceptional prime is fixed, so there is no integral doubled member; for $m=2$, a Du Val doubled member requires $V\le8$. The construction retains the node/triple distinction and does not replace a connected centre by a union joined through omitted rational bridges. See [elliptic-connected-center.md](../work/elliptic-connected-center.md).

## A deformation removes a wall only when an actual map is nonzero

For a transverse contact between the persistent elliptic witness and a degree-one $(-1,-1)$ rational wall, both curves have unique lifts under small smooth ambient deformation. Their incidence has an actual equation given by the determinant of the evaluation of the restricted Serre bundle. Its differential is

$$
\tau:H^1(X,T_X)\longrightarrow T_pX/(T_pC+T_pD).
$$

The target is one-dimensional. Nonzero $\tau$ proves generic separation; the equivalent cross-Ext Bockstein and Atiyah restriction map are explicit in [elliptic-wall-deformation.md](../work/elliptic-wall-deformation.md). No universal nonvanishing is proved, and rigid sources remain outside this deformation mechanism. Moving the intersection away from the marked base point is insufficient: the two curves must become disjoint to remove this wall.

The dual incidence class is now specified by a unique global Ext residue lift and a meromorphic conormal Gysin pairing. A concrete all-order persistence mechanism is also proved: an actual smooth rational surface containing the elliptic curve as a nontrivial-normal anticanonical curve, with $K_S^2=0$, and containing the rational wall as a $(-1)$-curve. An effective-boundary MMP then flops at most nine individual curves and contracts the rational surface crepantly. Its source Hodge cost is exactly one, with the endpoint middle intersection Hodge number unchanged. This requires the actual surface; vanishing incidence has not been shown to produce it, and no smoothing of the endpoint is asserted. See [elliptic-incidence-class.md](../work/elliptic-incidence-class.md).

An actual fixed-source smoothing of the nodal union does produce an algebraic prime surface swept by degree-two elliptic curves. When $H^2S>4$, evaluation is generically birational. On the normalization, the exact cost of other returning branches is

$$
SD=-1+B_{\mathrm{cond}}D_0.
$$

In Picard rank one, writing $S\equiv aH$ and $B_{\mathrm{cond}}=bD_0+B'$ forces $B'D_0=a+b+1\ge b+2$. A proper-family no-return condition removes this conductor correction and supplies an actual negative source prime. In the retained small-graph scope, such an integrated union smoothing also forces a divisorial raw nonnormal locus. Separate normal acyclicity does not control return members, and vanishing incidence does not prove that the fixed-source smoothing exists. See [elliptic-surface-recovery.md](../work/elliptic-surface-recovery.md).

In the single-base-point sector, the [degree-two boundary theorem](../work/elliptic-return-conductor.md) now proves that only the original $C\cup D$ can contain the rational tail $D$, even allowing nonreduced boundary and embedded points. The remaining inverse image of $D$ is a finite return scheme, and

$$
SD=-1+\ell(Z_{\mathrm{ret}}),\qquad
\ell(Z_{\mathrm{ret}})=a+1\quad\text{in Picard rank one}.
$$

At each return parameter its Artin algebra has at most two DVR invariant factors. Their exponents and the number of parameters remain unbounded by the current argument. Split non-two-torsion normal data also excludes doubled-$C$ boundary at every deformation order. These results remove returning whole copies of $D$, but do not eliminate the finite parameter-contact correction.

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

The second-threshold obstruction has bounded total source degree in the stated quadratic-image sector, and repeated negative curves are excluded. Any actual integral normal member admits finite nef repair, even with arbitrary isolated noncanonical hypersurface points. The specified semismooth class with smooth disjoint conductor also admits the same repair. Existence of a member in either class remains unresolved; higher multiple base curves, singular conductor and worse nonnormal points are the remaining member gate. Return conductor has an exact finite-length interpretation, but parameter multiplicities are uncontrolled. The actual polarized involution now suffices for a smaller semiample CY trace after fixed-part removal and smooth flops; its global existence remains unproved, and the root-collapse sign cannot supply it through an equivariant integral smoothing. Unchanged trace recovery still restores $V$, and the direct Hodge route still lacks a universal bounded endpoint. The [continuation record](../work/continuation.md) preserves these dependencies. The unrestricted proposition remains unresolved. Owner's approximately-one-percent weekly-quota threshold has been reached; the tenth natural batch is complete and recorded for the requested goal pause. All subagent assignments have finished.
