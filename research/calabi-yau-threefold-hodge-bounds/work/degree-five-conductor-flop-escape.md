# Degree-five conductor flop escape

Batch-thirty-nine completion of the nonnormal branch: [the connected one-defect theorem](connected-conductor-one-defect-escape.md) constructs an actual projective smoothing factor also when r=N+3, by a three-node circuit or a connected nonordinary pair after conductor and line flops. Thus the remaining connected case identified below is now closed within the same hypotheses. Normal weak degree five and global reachability remain open.

The nonnormal degree-five endpoint admits a more precise geometric reduction than its Pfaffian presentation alone suggests. Under the relative-nef single point-prime hypotheses, an ordinary anticanonical small factor has exactly two exceptional curves on the surface. One conductor type always escapes after projective flops. The other escapes when the total restriction map has full rank.

The remaining nonnormal possibility has a connected double-cover conductor and exactly one missing restriction direction. Normal weak degree-five surfaces remain outside this result. The deductions below are new research arguments pending separate mathematical review.

## Hypothesis and conclusion

Let \(f:X\to Y\) be a projective crepant birational contraction from a smooth projective Calabi–Yau threefold with \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Assume:

1. \(E\) is the unique exceptional prime, \(f(E)=p\), and \(f^{-1}(p)=E\) set-theoretically.
2. The other exceptional fibres are \(N\) pairwise disjoint ordinary \((-1,-1)\)-curves over distinct nodes, disjoint from \(E\).
3. \(-E\) is \(f\)-nef and \(E^3=5\).

Let \(q:X\to Z\to Y\) be the small contraction defined by relative multiples of \(-E\), as in [the anticanonical-filtration bridge](low-degree-anticanonical-filtration-escape.md). If \(q\) is not an independent-node contraction, that bridge already gives an actual projective small transition. Hence suppose that \(q\) contracts independent ordinary nodes.

The Cartier descent in that bridge gives an integral Gorenstein del Pezzo surface

\[
\bar E\subset Z,\qquad E=q^*\bar E,\qquad K_{\bar E}^2=5.
\tag{1}
\]

Suppose \(\bar E\) is nonnormal. Write

\[
r=\rho(X/Y)
 =\dim\operatorname{im}
 \left(
 N^1(X)_\mathbb Q
 \longrightarrow N^1(E)_\mathbb Q\oplus\mathbb Q^N
 \right),
\tag{2}
\]

where the last coordinates are degrees on the old nodal curves.

Then the following conclusions hold.

* **Two-branch conductor.** Some smooth projective flop model of \(X\) has a primitive point contraction of a nonnormal degree-seven del Pezzo surface, followed by a projective smoothing.
* **Connected double-cover conductor.** One has \(N+3\le r\le N+4\). If \(r=N+4\), some smooth projective flop model has a small contraction with a connected three-curve fibre. Its target is nonordinary and has a projective smoothing.

Consequently, failure of every actual projective transition on every flop model leaves only

\[
\text{connected conductor type},\qquad
\rho(E)=4,\qquad r=N+3.
\tag{3}
\]

This is not a claim that the residual case exists, or that it is nonsmoothable. Its restriction map has a one-dimensional defect. The full-rank persistent obstruction proved earlier for a **smooth** degree-five surface is preserved; the present full-rank escape concerns a different, nonnormal surface.

## Surface classification

Use the notation \(\mathbb F_a\) with negative section \(S\), fibre \(F\), and \(S^2=-a\). Reid's classification of integral nonnormal Gorenstein del Pezzo surfaces, recalled in [Gross, proof of Theorem 5.2](https://arxiv.org/pdf/alg-geom/9506022#page=38), has two non-cone possibilities in degree five:

| Type | Normalization of \(\bar E\) | Conductor upstairs | Map to the double line \(\Gamma\) | Anticanonical pullback |
| --- | --- | --- | --- | --- |
| A | \(\mathbb F_1\) | \(S\) | connected degree-two map | \(S+3F\) |
| B | \(\mathbb F_3\) | \(S\cup F_0\) | each component maps isomorphically | \(S+4F\) |

In type B the two conductor components meet, and their intersection lies over the single special point of the double line. In type A there are two ordinary pinch points. The normalization map has differential-rank-drop scheme of total length two in both types. Gross computes this directly, including the type-B local parametrization

\[
(u,v)\longmapsto (u+v,uv,uv^2).
\tag{4}
\]

The remaining nonnormal degree-five possibility is a projective cone over a nodal or cuspidal rational curve of degree five. Its vertex has surface embedding dimension five. It cannot be a Cartier divisor in a smooth or ordinary-nodal threefold, whose local embedding dimension is at most four. Thus it is excluded by (1). The same embedding-dimension observation excludes the degree-five elliptic cone if one separately considers the normal classification.

These facts use the classification in [Reid, Theorem 1.1 and §1.3](https://arxiv.org/pdf/alg-geom/9404002#page=4). No normality inference is made from flop intersection numbers.

## The two anticanonical nodes

Every singular point of \(Z\) lying on \(\bar E\) is an ordinary node. It must lie on an ordinary double-crossing point of the conductor.

Indeed, \(\bar E\) is smooth off its conductor, whereas a Cartier surface through a threefold node has embedding dimension at least three. At a pinch point, the surface quadratic term has rank one. The same is true at the special point (4), whose equation may be written

\[
z^2-xyz+y^3=0.
\]

Since these surface germs have embedding dimension three, their Cartier equation in a node would have a nonzero linear term. Restricting a nondegenerate four-variable quadratic form to a hyperplane has rank at least two. Thus neither special surface point can lie at an ambient node.

At an ordinary crossing, suitable analytic coordinates give the pair

\[
Z:\ xy-zw=0,\qquad
\bar E:\ w=0.
\tag{5}
\]

One small resolution blows up one of the two normalization branches at the point over the node and leaves the other branch unchanged. The other small resolution reverses that choice. For example, in coordinates

\[
x=as,\quad z=at,\quad w=bs,\quad y=bt,
\]

the pullback of \(w=0\) is \(bs=0\). Its normalized branch \(b=0\) is the blowup of the \((x,z)\)-plane, while the other branch is unchanged. Their conductor is still smooth and maps isomorphically to the original double line near this point.

It follows that the normalization \(\widetilde E\) of \(E\) is obtained from the scroll in the table by blowing up one conductor preimage for each node of \(Z\) on \(\bar E\). Write their number as \(k\). The points are distinct and avoid the special conductor points. There is no new differential-rank-drop contribution at these blowups, by (5).

Relative vanishing from the filtration bridge gives \(\chi(\mathcal O_E)=1\). Riemann–Roch and adjunction yield

\[
c_2(X)\cdot E=12-2E^3=2.
\]

For the normalization map \(i:\widetilde E\to X\), the differential degeneracy scheme still has length two. Porteous's formula gives

\[
\begin{aligned}
2
 &= c_2(i^*T_X-T_{\widetilde E})\\
 &= c_2(X)\cdot E
    +K_{\widetilde E}^2-c_2(\widetilde E)\\
 &=2+(8-k)-(4+k)
 =6-2k.
\end{aligned}
\tag{6}
\]

Therefore

\[
k=2.
\tag{7}
\]

This is the weak-surface version of Gross's pinch-point calculation. The blowups are essential: directly imposing the ample-surface degree-seven conclusion on \(E\) would be incorrect.

In type A, \(\widetilde E=\operatorname{Bl}_{P_1,P_2}\mathbb F_1\), with both points on \(S\). They are distinct and are not the two preimages of one point of \(\Gamma\). In type B the two points initially lie on either conductor component. Because the \(N+2\) nodes of \(q\) are independent, their two resolutions may be chosen independently by projective flops over \(Z\). We may therefore place both type-B blowups on \(S\), away from \(S\cap F_0\).

## Picard rank and projectivity

The normalization-conductor gluing sequence computes the rational Picard group.

In type A, the map \(\operatorname{Pic}(\Gamma)_\mathbb Q\to\operatorname{Pic}(S')_\mathbb Q\) is multiplication by two and hence an isomorphism. Every rational line-bundle class on \(\widetilde E\) therefore descends after a multiple. Thus

\[
\rho(E)=\rho(\widetilde E)=4.
\tag{8}
\]

In type B, descent requires that the degrees on \(S'\) and \(F_0'\) agree. This is one independent rational condition on the rank-four Picard group of the normalization. Hence

\[
\rho(E)=3.
\tag{9}
\]

There is no extra connected Picard contribution: \(H^1(E,\mathcal O_E)=0\), and the conductor in both cases has only constant global units.

The \(N+2\) nodal curves of \(q\) have independent global numerical classes. The divisor \(E\) has degree zero on all of them and nonzero degree on other curves in its point fibre. Consequently

\[
N+3\le r\le \rho(E)+N.
\tag{10}
\]

Type B therefore has automatic full restriction rank \(r=N+3\). Type A has the two possibilities in the statement.

We repeatedly use the following precise projectivity principle. If the restriction map in (2) has full rank, any rational nef functional on the actual surface curve cone, together with assigned nonnegative values on the disjoint old nodal curves, comes from a global rational divisor. It is \(f\)-nef. Relative base point freeness, followed by a sufficiently ample pullback from \(Y\), gives the corresponding projective contraction. The ordinary flops below are performed only after this functional has been supplied.

After a flop, if the whole relative curve cone has exactly \(r\) displayed generators and spans \(N_1(X/Y)\), those generators are linearly independent. An arbitrary nonnegative functional on them is then available. This is the basis argument used below; it is not an assumption that every locally contractible curve is projectively contractible.

## Type B escape

Choose the two anticanonical small resolutions so that both normalization blowups lie on \(S\subset\mathbb F_3\). Denote the exceptional curves by \(A_1,A_2\), and the strict transforms of their fibres by \(L_1,L_2\).

The curves \(L_i\) avoid the entire conductor. They are disjoint \((-1)\)-curves in the smooth locus of \(E\), with \(K_E\cdot L_i=-1\). Their normal bundles in \(X\) are therefore \(\mathcal O(-1)^{\oplus2}\).

Let \(u\) be the generic ruling-curve class. On \(E\),

\[
[A_i]+[L_i]=u,\qquad [\Gamma]=u.
\tag{11}
\]

The latter equality follows from the unmodified conductor fibre \(F_0\), which maps isomorphically to \(\Gamma\). The surface cone is generated by \(A_1,A_2,L_1,L_2\). This follows from the cone of \(\operatorname{Bl}_2\mathbb F_3\): its negative section maps to \(\Gamma\), and the other extremal curves are these four curves.

Assign degree one to \(u,A_1,A_2\). Equation (11) assigns degree zero to \(L_1,L_2\), and positive degree to every remaining surface ray. Assign positive degree to all old nodal curves. Full rank from (10) makes this an actual projective small contraction of \(L_1\cup L_2\).

Flop these two curves. On the normalization, each operation is the elementary transformation that blows down the strict fibre through a point of the negative section. Thus

\[
\operatorname{Bl}_2\mathbb F_3
\longrightarrow \mathbb F_5.
\]

The conductor becomes the negative section of square \(-5\) together with an unmodified fibre. The strict transform \(E_7\) is precisely the nonnormal degree-seven type-B del Pezzo surface. The transformation takes place away from the conductor, so its gluing is unchanged. Its rational Picard rank is one.

Over the original \(Y\), the new fibre consists of \(E_7\) and the two flopped external curves; the \(N\) old nodal fibres remain. The cone is generated by the one surface ray, the two external rays and the \(N\) old nodal rays. These are \(N+3=r\) generators, so they form a basis.

Set the surface value to zero and all other values positive. This gives a primitive projective point contraction of \(E_7\), with no other exceptional fibre. By [Gross, Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43), its target has a projective smoothing: the exceptional surface is neither \(\mathbb P^2\) nor \(\mathbb F_1\).

Thus type B cannot occur at an endpoint with no actual transition on any projective flop model.

## Type A conductor flop

Now assume type A and full rank \(r=N+4\). Write \(A_1,A_2\) for the normalization exceptional curves, \(L_1,L_2\) for the corresponding strict fibres, and \(S'\) for the strict negative section. The surface cone is generated by

\[
\Gamma,\ A_1,\ A_2,\ L_1,\ L_2,
\qquad
[A_1]+[L_1]=[A_2]+[L_2]=u.
\tag{12}
\]

Here \(S'\to\Gamma\) has degree two. The cone assertion follows from the negative-curve cone of \(\operatorname{Bl}_2\mathbb F_1\); no other curve ray is needed.

The smooth curve \(\Gamma\simeq\mathbb P^1\) has \(E\cdot\Gamma=-1\). Its normal bundle in \(X\) is ordinary:

\[
N_{\Gamma/X}\simeq\mathcal O(-1)^{\oplus2}.
\tag{13}
\]

To see this, write \(N_{\Gamma/X}=\mathcal O(a)\oplus\mathcal O(-2-a)\), with \(a\ge-1\). Since \(E\) has multiplicity two along \(\Gamma\), its leading transverse equation is a section of

\[
\operatorname{Sym}^2N_{\Gamma/X}^{\vee}
\otimes\mathcal O_\Gamma(E).
\]

If \(a\ge0\), the coefficient of one square would lie in \(\mathcal O(-2a-1)\) and vanish identically. The generic binary quadratic would split over \(\mathbb C(\Gamma)\). That contradicts the connected degree-two normalization conductor. Thus \(a=-1\).

There is a nef surface functional vanishing only on \(\Gamma\), positive on the other rays of (12). For example, on the normalization use a nef supporting class for its negative section, positive on \(A_i,L_i\). Full restriction rank makes it a global projective small contraction. Flop \(\Gamma\).

Blowing up the double line normalizes the type-A surface, including its two pinch points. In the common blowup of the ordinary flop, the normalized conductor has degree two over the old exceptional curve and degree one over the new exceptional curve. Concretely, its class on the exceptional \(\mathbb P^1\times\mathbb P^1\) is \(\mathcal O(1,2)\), with these projection degrees. The second blowdown therefore identifies it isomorphically with the new curve and embeds the normalized surface smoothly.

Consequently the strict transform is

\[
E_6\simeq\operatorname{Bl}_{P_1,P_2}\mathbb F_1,
\qquad E_6^3=6.
\tag{14}
\]

The new flopped curve is the negative section \(S'\), now a \((-3)\)-curve on this smooth surface. This is the inverse of the contained-\((-3)\)-curve mechanism recorded in the previous batch; it does not claim that unit-intersection flops always preserve normality.

## Type A common face

The two curves \(A_i\) on the smooth surface (14) are disjoint \((-1)\)-curves. The restriction map remains full rank. One can see this directly on relative curve classes: if \(g=[\Gamma]\) before the conductor flop, the new surface classes include

\[
-g,\quad [A_1]+g,\quad [A_2]+g,\quad u+g,
\]

an invertible rational change of the old four-dimensional surface span. The old nodal classes are unchanged.

The pullback of an ample divisor under \(E_6\to\mathbb F_1\) exposes exactly these two exceptional curves. Full rank gives their projective ordinary flops. The new surface is \(\mathbb F_1\), and the two flopped curves are external. Each meets the negative section, because each \(A_i\) met \(S'\) before the flop.

At this stage the whole relative cone over \(Y\) is generated by the two rays of \(\mathbb F_1\), the two external curves and the \(N\) old nodes. There are \(N+4=r\) generators, hence a basis. A nonnegative functional vanishing only on the negative section gives its projective ordinary flop.

The resulting surface is \(\mathbb P^2\). Let \(T\) denote the new external curve obtained from the negative section, and let \(B_1,B_2\) be the strict transforms of the previous two external curves. Both \(B_i\) meet \(T\). This incidence follows in the common blowup: a curve meeting the flopped section transversely meets the exceptional quadric and hence the new exceptional curve after the other ruling is contracted.

The fibre over \(p\) now consists of \(\mathbb P^2\) and the three external curves \(T,B_1,B_2\). All other fibres are the old nodes. Thus the whole relative cone is generated by

\[
[\text{line in }\mathbb P^2],\quad [T],\quad [B_1],\quad [B_2],
\quad [C_1],\ldots,[C_N].
\tag{15}
\]

Again the number of generators is \(N+4=r\), so they form a basis. Assign positive degree to the line and the old nodes, and zero degree to \(T,B_1,B_2\). Relative base point freeness gives a projective small contraction of precisely the three external curves.

Their union is connected because \(T\) meets both \(B_i\). The resulting singular fibre therefore cannot be the small resolution of an ordinary node, whose exceptional fibre is one smooth \(\mathbb P^1\). The small target has a nonordinary isolated Gorenstein terminal singularity and no ordinary-node obstruction. Namikawa's smoothing criterion, in the form used in [the nodal-coloop theorem](nodal-coloop-flop-obstruction.md), gives a projective smoothing.

This proves the full-rank type-A escape. The common-face exposure is justified by (15) and the exact relative rank, rather than inferred from the three curves being locally floppable.

## Residual geometry

Under failure of every actual transition on every projective flop model, type B and full-rank type A have now been excluded. The only nonnormal degree-five possibility left by this argument is type A with \(r=N+3\).

Its normalized surface is \(\operatorname{Bl}_2\mathbb F_1\), its conductor is the strict negative section of square \(-3\), and its conductor map is a connected double cover of \(\mathbb P^1\) with two branch points. The anticanonical contraction has exactly two independent zero-degree ordinary curves on \(E\), in addition to the old nodes.

The missing restriction direction matters. Without full rank, a surface-nef functional need not extend to a global divisor, and the basis argument at (15) is unavailable. This note does not extend that common-face exposure to the one-defect case.

The argument also does not handle a normal weak degree-five surface, produce the relative-nef single-prime geometry from the general global Chern selector, or establish an absolute Picard bound. It does give actual global escape in the two specified nonnormal branches and a concrete one-dimensional restriction obstruction for the remaining one.
