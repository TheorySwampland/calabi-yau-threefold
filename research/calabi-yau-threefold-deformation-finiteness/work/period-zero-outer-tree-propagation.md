# Character and scale propagation on a zero-outer tree

Date: 2026-10-14. Status: general restrictions on an actual stable degeneration whose entire constant side has zero outer Higgs arrow. They extend beyond the previously excluded three-component tree. The results include trivial top character at every node, full gluing across actual finite-order internal nodes, an unanchored middle-plane constraint at every original conifold cusp, an invariant-line obstruction at anchored rank-one nodes, and an exponential separation of scales forced by the outgoing mixed node. They do not yet exclude every possible tree with several unipotent collars.

## Top characters on an arbitrary rooted subtree

Let \(\mathcal T\) be a connected stable subtree with one outgoing boundary, with original peripheral monodromies all unipotent. Suppose every component limit on \(\mathcal T\) is a polarized real CY-type variation with outer arrow \(\alpha=0\).

On each component, the top Hodge line is then a flat unitary line. Indeed, in

\[
\nabla=D_h+\theta+\theta^\dagger,
\]

the outer arrow kills \(E^{3,0}\), and the adjoint has no term out of the top Hodge position. Hence \(\nabla|_{E^{3,0}}=D_h\). Write \(\chi_{v,e}\in\mathrm U(1)\) for its character on a component peripheral loop.

This observation removes the finite-monodromy restriction from the scalar matching argument for these top lines. Their limiting Chern holonomies are exactly their flat line holonomies even when the full rank-four peripheral matrix has a unipotent part. The [Chern identity and no-neck estimate](period-node-hodge-holonomy.md#degenerating-variation) therefore give

\[
\chi_{v,e}\chi_{w,e}=1
\tag{1}
\]

at every internal edge, using the positive peripheral orientation on each component. This assertion uses an actual degenerating sequence; it does not follow from independently specified component representations.

For every original unipotent puncture, the top character is one. On any component the product of all peripheral characters is one. Multiply these relations over a rooted subtree; internal factors cancel by (1). Its single outgoing top character must be one. Applying this successively to all branches proves

\[
\boxed{\text{Every internal node and the outgoing boundary have top character }1.}
\tag{2}
\]

In particular, (2) holds for every all-zero-outer stable tree on the constant side \(H=(W,D,S,U,V,Q)\), independently of its branch sizes or braids. Its five original punctures are conifolds, so the outgoing \(Q\)-character is also one.

## Finite edges glue the entire flag

Assume an internal node has actual monodromy \(T_j\) satisfying \(T_j^m=I\), with \(m\) uniformly bounded. This means finite order before taking component limits, not merely a finite semisimplified limit after a nonzero logarithm disappears.

The [finite-cover collar estimate](period-quasi-unipotent-collar.md#pure-finite-monodromy-controls-the-whole-flag) gives

\[
\|d\Phi_j\|_D\le\frac C m e^{-cR/m},
\qquad
\operatorname{diam}_D\Phi_j(\{R\le y\le L_j-R\})
\le Ce^{-cR/m}.
\tag{3}
\]

Thus the central collar has vanishing diameter in the complete invariant period-domain metric, not only vanishing energy. Relative normalizations at the two component basepoints remain bounded: the maps on fixed truncated component neighborhoods converge, and the remaining central diameter is bounded by (3). Passing to a subsequence identifies the two limiting flags at the node. Their top lines and outer real planes agree in this common limiting frame.

Consequently each connected cluster of components joined only by such finite edges has one common limiting outer plane when all its outer arrows vanish. The component representations on that cluster preserve this plane.

If all internal edges of the constant \(H\)-side have actual finite order, this already gives a contradiction. In a common root frame all five geometrically based conifold matrices remain bounded, and their limiting matrices preserve the same outer plane. Yet their full group is absolutely irreducible and integral before taking the limit. The following elementary trace argument shows that such a bounded limit is still absolutely irreducible, even if the geometric markings braid without bound.

For a tuple of four-by-four matrices whose generated algebra is \(\operatorname{Mat}_4(\mathbf R)\), words of length at most fifteen span that algebra. The spaces spanned by words of successive lengths strictly increase until they stabilize, and stabilization already gives the entire generated algebra. Choose sixteen words forming a basis. The trace Gram determinant

\[
\det\bigl(\operatorname{tr}(w_aw_b)\bigr)_{1\le a,b\le16}
\tag{4}
\]

is nonzero because the trace pairing on the full matrix algebra is nondegenerate. For an integral tuple it is a nonzero integer. There are only finitely many choices of the sixteen words from the bounded word-length list, so one choice works on a subsequence. Bounded convergence of the generator matrices gives convergence of (4); its limit has absolute value at least one. The limiting words still span the full matrix algebra, and hence the limiting tuple cannot preserve a proper plane.

The [constant group \(H\)](period-crossing-building.md#dense-constant-group) is Zariski dense in \(\operatorname{Sp}_4\), so its associative algebra is the full matrix algebra. Changing geometric peripheral marking still generates the same group. Therefore

\[
\boxed{\text{An all-zero-outer }H\text{-tree cannot have only actual finite-order internal nodes.}}
\tag{5}
\]

This proof uses bounded relative frames along finite edges, together with integrality. It does not require a fixed tuple of short generators or a bound on braid complexity.

## An original conifold needs no surviving anchor

An original puncture supplies an infinite cylinder, rather than a finite plumbing cylinder. This distinction eliminates the lower-bound hypothesis for its vanishing direction.

Consider an original conifold puncture on a component whose limiting top line is the constant polarized line \(L_0\). Choose a period-one cusp coordinate \(z=x+iy\), \(y>0\), with monodromy

\[
T_j=I+\sigma v_jv_j^tJ,\qquad v_j\ne0.
\]

Use a real symplectic frame normalized at a fixed point of the component core, and identify the cusp fiber along a path of bounded hyperbolic length to a fixed cutoff circle. Such coordinates and paths can be chosen uniformly in a convergent stable component. The monodromy may converge to the identity in this frame; no lower bound on \(\|v_j\|\) is assumed.

The [rank-one estimate](period-rank-one-collar.md#the-contact-equation-eliminates-the-outer-nilpotent-motion) applies with \(R=y\). The complete cusp density is \(1/y\), so [Hodge-norm comparison](period-constant-zero-outer-exclusion.md#polynomial-comparison-of-hodge-norms) bounds the distortion from the fixed frame to depth \(y\) by a fixed power of \(y+1\). Consequently the top line \(L_j(y)\), in the fixed frame, has Fubini–Study speed at most

\[
C(y+1)^k e^{-cy}.
\]

It has a projective limit \(L_{\infty,j}\) as \(y\to\infty\), with a uniform tail estimate

\[
d_{\mathrm{FS}}\bigl(L_j(Y),L_{\infty,j}\bigr)
\le Ce^{-c'Y}.
\]

At depth \(y\), take an \(h_j(y)\)-unit vector \(\Omega_j(y)\) spanning the top line. Symplectic invariance translates the contact estimate in its Hodge-normalized frame into

\[
|Q(v_j,\Omega_j(y))|\le Ce^{-cy},
\qquad
\|\Omega_j(y)\|_{\mathrm{core}}\ge C^{-1}(y+1)^{-k},
\]

after changing \(c\). Dividing by the second quantity and then taking \(y\to\infty\), for each fixed \(j\), proves the exact relation

\[
\boxed{\ Q(v_j,L_{\infty,j})=0.\ }
\]

The order of these operations matters: no division by \(\|v_j\|\) occurs before taking this infinite-cusp limit. Now component convergence at each fixed \(Y\), followed by the uniform tail estimate and \(Y\to\infty\), gives \(L_{\infty,j}\to L_0\). We may therefore divide the exact relation by \(\|v_j\|_{\mathrm{core}}\). Every subsequential unit direction \(a\) satisfies

\[
Q(a,L_0)=0.
\]

Since \(a\) is real, it is also orthogonal to \(\overline{L_0}\). The real outer plane underlying \(L_0\oplus\overline{L_0}\) is symplectic, so its symplectic orthogonal is precisely the real middle plane. Thus

\[
\boxed{\text{Every normalized original conifold direction limits into its component's middle plane.}}
\]

This holds even when that conifold matrix contracts arbitrarily fast in the component frame. It uses neither a surviving adjacent node nor the integral collar anchor. It does not assert that several such normalized directions remain linearly independent: their wedge may still tend to zero. Finite internal collars still require the anchor or scale condition stated below, because their depth cannot tend to infinity with the variation index fixed.

## An invariant vanishing line cannot occupy the outer factor

Suppose an edge has rank-one unipotent logarithm, and an endpoint has constant limiting top line \(L_0\). The [ghost-direction theorem](period-constant-zero-outer-exclusion.md#a-surviving-rank-one-direction) forces its normalized vanishing direction into the root middle plane whenever the opposite component retains the node. The [integral collar anchor](period-integral-collar-anchor.md#the-scale-consequence) gives the same conclusion, without an adjacent retained node, if

\[
L_{e,j}/\log M_{\mathcal T,j}\longrightarrow\infty
\tag{6}
\]

inside an applicable full-rank subtree. A uniformly bounded finite cover gives the same statement for a rank-one power of a quasi-unipotent node.

There is a useful algebraic way to contradict this conclusion. Suppose the vanishing line is invariant under the whole endpoint subgroup, with real character \(\eta\) taking values in \(\{1,-1\}\). In normalized coordinates, for each chosen endpoint generator,

\[
B_{a,j}v_j=\eta_a v_j,
\qquad B_{a,j}\longrightarrow B_{a,0}.
\tag{7}
\]

Every unit subsequential limit of \(v_j\) therefore carries \(\eta\) in the limiting component representation. If the limiting middle factor has no real \(\eta\)-eigenline, all such vectors lie in its outer factor. This contradicts the analytic conclusion that the direction must be middle.

The hypothesis on the middle factor holds, for example, for an irreducible nonconstant elliptic middle system, or for a finite elliptic middle factor with a nonreal eigenvalue on at least one generator. Thus (7) supplies an obstruction for many component groups, not only the particular commuting pair \((A,R)\). It also specifies what is required: an invariant line in the endpoint representation and an available anchor. No conclusion is asserted when the middle factor itself carries the same real character.

## A mixed node forces a scale hierarchy

Let an edge have a uniformly bounded power

\[
T_e^{m_e}=I+K_e,\qquad K_e^2=0,\quad\operatorname{rank}K_e=1,
\]

and let its finite part be \(S_e=T_e\exp(-K_e/m_e)\). Suppose the logarithm's real vanishing line is fixed by \(S_e\), and \(\ker(S_e-I)\) has real dimension two.

For an all-zero-outer tree, (2) makes the selected top character one. The [finite-phase dichotomy](period-quasi-unipotent-collar.md#a-real-two-plane-forbids-its-own-top-phase-unless-the-logarithm-is-tiny) then forces, at the collar center,

\[
\|K_e\|_h\le Ce^{-cL_e/m_e}.
\tag{8}
\]

The [integral minor anchor](period-integral-collar-anchor.md#an-integral-minor-cannot-disappear-exponentially) supplies the opposing polynomial lower bound. For an internal edge of the constant side this implies

\[
\boxed{\ L_{e,j}\le C\log M_{H,j}+C'.\ }
\tag{9}
\]

In particular, such a mixed rank-one edge cannot be the longest internal constant-side collar when the internal tree degenerates. This remains true if its unipotent part vanishes in both neighboring component limits.

For the outgoing node \(Q=A^{-1}R\), its sixth power is \(I+6N_r\), its finite fixed plane has dimension two, and its top character is one by (2). The localized anchor at the center of its boundary collar gives

\[
\boxed{\ L_{Q,j}\le C\log\max(M_{H,j},L_{Q,j})+C'.\ }
\tag{10}
\]

If \(L_{Q,j}\to\infty\), it follows that internal constant-side collars must become exponentially longer than the outgoing one. For sufficiently large \(j\), the maximum in (10) cannot be \(L_{Q,j}\), and hence

\[
M_{H,j}\ge \exp\bigl(cL_{Q,j}-C''\bigr).
\tag{11}
\]

Thus the outgoing mixed collar cannot itself carry the largest scale of an all-zero-outer constant tree. The remaining problem must occur at a faster internal unipotent collar. Purely unipotent finite part \(S=I\) has a four-dimensional fixed space, so the two-plane phase dichotomy does not apply to it. Rank-two logarithms require their own local contact estimate. These are explicit remaining cases, rather than an assumption that all independently normalized flags already glue.
