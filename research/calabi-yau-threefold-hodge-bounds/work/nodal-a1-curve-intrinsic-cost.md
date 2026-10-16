# Intrinsic deformation and cost for a nodal A1 curve

Batch-thirty-eight advance: [the first-nonzero-order period theorem](crossing-smoothing-period-gap.md) proves G≥max{1−q,2p_a−3} on every actual smoothing in this exact A1 crossing scope. Rational normalization is strictly positive, q=1 is nonnegative, and equality requires p_a=q=1. A rational tree now has loss ℓ≤2δ−3. Extra point pieces and more general enhancement remain separate.

Batch-thirty-seven advance: [the rational-normalization support theorem](rational-normalization-smoothing-sign.md) proves G≥0 on every actual smoothing branch when all normalized curve components are rational, under this note’s no-extra-piece assumptions. Rational trees therefore satisfy ℓ≤2δ−2. Exact neutrality and an elliptic normalized component remain open; a new split-residual double-cover branch is strictly positive by an extra Picard class.

Batch-thirty-six construction: [a rational-star double cover](rational-tree-double-cover-smoothing.md) gives an actual compact p_a=0, four-node smoothing with resolution Hodge pair (7,39). Every smoothing has ℓ+G=6 and G=ρ(Z)−1≥1. This disproves general rational-tree nonsmoothability and first-order leaf pruning, without resolving the remaining low-genus sign problem.

Status: new argument, pending independent review. The sheaf calculation, canonical partial resolution, and conditional-on-existence Euler and gain statements below have complete arguments. Existence of an arbitrary global smoothing, and the neutral classification in arithmetic genus at most one, remain unresolved here.

## Setting

Let \(f:X\to Y\) be a projective crepant resolution, with \(X\) a smooth projective strict Calabi–Yau threefold. Assume that the reduced singular locus \(C\) of \(Y\) is a connected projective nodal curve, that every smooth point of \(C\) has analytic neighborhood

\[
xy=z^2,
\]

with the fourth coordinate along \(C\), and that every node of \(C\) has analytic neighborhood

\[
xy=z^2w^2.
\tag{1}
\]

There are no other singular points. Arbitrary nonlinear analytic overlap maps and global twisting are allowed. In particular, no global ambient hypersurface, transverse coordinate, or retraction onto \(C\) is assumed.

Write

\[
\nu:\widetilde C=\coprod_{i=1}^v\widetilde C_i\longrightarrow C,
\qquad
q=\sum_{i=1}^v g(\widetilde C_i),
\qquad
\delta=\#\operatorname{Sing}C,
\qquad
p=p_a(C)=q+\delta-v+1.
\tag{2}
\]

For an actual projective smoothing with smooth fiber \(Z\), set

\[
\ell=h^{1,1}(X)-h^{1,1}(Z),
\qquad
G=h^{2,1}(Z)-h^{2,1}(X).
\tag{3}
\]

The strict Calabi–Yau hypotheses persist on the smooth fiber: rational singularities give \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), and semicontinuity gives the same vanishings on \(Z\). The canonical line bundle is trivial on nearby fibers.

## Result

There is an intrinsic exact sequence of \(\mathcal O_Y\)-modules, with the outer terms supported on \(C\),

\[
0\longrightarrow \mathcal T^1_C
\longrightarrow \mathcal T^1_Y
\longrightarrow \omega_C^{\otimes2}
\longrightarrow0.
\tag{4}
\]

The left term is one dimensional at each node. Consequently,

\[
h^0(\mathcal T^1_Y)=\delta+h^0(\omega_C^{\otimes2}),
\qquad
\chi(\mathcal T^1_Y)=\delta+3p-3.
\tag{5}
\]

The global blowup \(W=\operatorname{Bl}_C Y\) is crepant and has exactly \(2\delta\) ordinary double points and no other singularities. It admits a projective small resolution \(X'\to W\) related to \(X\) by flops. Thus \(X'\) and \(X\) have the same Hodge numbers.

Every actual smoothing, on every smoothing component, satisfies

\[
\boxed{\chi(X)-\chi(Z)=4(p+\delta-1),\qquad
\ell+G=2(p+\delta-1).}
\tag{6}
\]

Moreover,

\[
\ell\le \rho(X/Y)\le v+\delta,
\qquad
\boxed{G\ge 3p-q-3\ge2p-3.}
\tag{7}
\]

Here \(\rho(X/Y)=\rho(X)-\rho(Y)\). In particular, \(p\ge2\) forces \(G\ge1\) on every smoothing component. For \(p=1\) and rational normalization, \(G\ge0\). These assertions require no genericity assumption on the smoothing arc and no assertion that a first-order section integrates.

## Intrinsic equation line

Let \(I\) be the ideal of the reduced singular curve in \(Y\). The bundle

\[
V=I/I^2
\]

has rank three on \(C\). At a node one can use the generators \(x,y,g=zw\). In a local smooth fourfold ambient space these form a regular sequence; the equation of \(Y\) is quadratic to first nonzero order in that ideal:

\[
F=xy-g^2.
\]

The kernel of \(\operatorname{Sym}^2V\to I^2/I^3\) is an intrinsic line bundle \(R\), generated locally by this quadratic relation. Its nondegenerate Hessian gives

\[
V^*\simeq V\otimes R^{-1},
\qquad
(\det V)^2\simeq R^3.
\tag{8}
\]

Adjunction in a local ambient smooth fourfold gives, compatibly on overlaps,

\[
\omega_Y|_C\simeq\omega_C\otimes\det V\otimes R^{-1}.
\tag{9}
\]

After choosing the global Calabi–Yau volume form, this says \(\det V\simeq\omega_C^{-1}\otimes R\). Substitution in (8) yields

\[
R\simeq\omega_C^{-2}.
\tag{10}
\]

The quotient of the hypersurface deformation module by \(I\) is the dual equation line. Hence

\[
\mathcal T^1_Y/I\mathcal T^1_Y\simeq R^{-1}\simeq\omega_C^2.
\tag{11}
\]

The construction uses only the intrinsic conormal bundle, quadratic relation, and volume form. It therefore includes the equation-line transition factors that a global-coordinate presentation would hide.

## Point term and its transition

At a crossing, the Jacobian presentation gives

\[
\mathcal T^1_Y
\simeq
\frac{\mathbb C\{z,w\}}{(zw^2,z^2w)}\,F^*.
\tag{12}
\]

Multiplication by \(I\) leaves precisely the one dimensional submodule generated by \(zwF^*\); both \(z\) and \(w\) annihilate it. The quotient is the nodal curve ring times the equation dual. Away from crossings this submodule vanishes.

The identification of this point term with \(\mathcal T^1_C\) is intrinsic, rather than a choice of a scalar at each node. In an ambient presentation the Hessian identifies the normal bundle of \(C\) with the linear part of the equation-valued conormal bundle. Quotienting by the image of ambient vector fields identifies the cokernel defining \(\mathcal T^1_C\) with \(I\mathcal T^1_Y\).

Here is the scalar transition check. Allow

\[
F=xy-cg^2,
\qquad c\in\mathcal O_C^\times.
\]

On an overlap write \(g'=\alpha g\) modulo the other two conormal directions and \(F'=\lambda F\). The quadratic coefficient becomes

\[
c'=\lambda c/\alpha^2.
\]

The point basis \(gF^*\) transforms by \(\alpha/\lambda\), whereas the nodal smoothing normal basis \(g^*\) transforms by \(\alpha^{-1}\). The Hessian map is

\[
g^*\longmapsto-2c\,gF^*.
\]

Indeed,

\[
-2c'g'(F')^*
=\alpha^{-1}(-2c\,gF^*).
\tag{13}
\]

Thus the equation-line factor cancels. General conormal changes are handled by the same Hessian map; (13) displays its surviving one dimensional quotient. This proves (4).

Since a skyscraper sheaf has no higher cohomology, (4) gives the first identity in (5). Riemann–Roch on the connected Gorenstein nodal curve gives

\[
\chi(\omega_C^2)=\deg(\omega_C^2)+1-p=3p-3,
\]

which proves the second identity. One must not replace \(h^0(\omega_C^2)\) by \(3p-3\) without an additional hypothesis: in general

\[
h^0(\omega_C^2)=3p-3+h^0(\omega_C^{-1}),
\tag{14}
\]

and unstable rational components can contribute to the last term.

## Canonical partial resolution

Blow up the global ideal \(I\). At (1), the chart associated with \(x\) has \(g=xh\) and \(y=xh^2\). Its equation is

\[
xh=zw.
\tag{15}
\]

There is one ordinary double point at its origin. The \(y\)-chart supplies a second ordinary double point. The \(g\)-chart is smooth: writing \(x=ga,y=gb\) gives \(ab=1\). The two nodes are distinct points of the exceptional conic. At a smooth point of \(C\), the same blowup is the minimal resolution of the transverse A1 surface, times the curve. Hence there are exactly \(2\delta\) nodes.

The exceptional divisor is the conic defined by the nondegenerate quadratic relation in the projective normal cone. Its fiber over every point of \(C\) is a smooth \(\mathbb P^1\). Its total space need not be smooth at the nodes of the base. The local charts also show that the blowup is crepant; both sides are Gorenstein and the volume form pulls back without a zero or a pole. Thus \(W\) is projective, terminal, and has trivial canonical bundle.

For completeness, obtain an adapted smooth model without assuming that the original \(f\) factors through this blowup. Take a projective small \(\mathbb Q\)-factorialization \(U\to W\), available for a terminal threefold. Both \(U\) and \(X\) are projective \(\mathbb Q\)-factorial terminal minimal models in the same birational class. The threefold flop theorem connects them by flops, and a flop preserves their analytic singularity types. Since \(X\) is smooth, \(U\) is smooth. Put \(X'=U\). The same theorem preserves the rational Hodge structures, so replacing \(X\) by \(X'\) changes none of (3). These are the specific uses of [Kollár, Theorem 2.4, Theorem 4.9 and Corollary 4.12](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf).

Over a node of \(C\), the adapted resolution has the strict transform of the exceptional conic and one small-resolution curve at each of its two nodal points. These three rational curves form a chain. Therefore

\[
\chi(X)-\chi(Y)
=\chi(C\setminus\operatorname{Sing}C)(2-1)
 +\delta(4-1)
=\chi(C)+2\delta
=2-2p+3\delta.
\tag{16}
\]

This calculation does not assert that \(W\), or \(Y\), is smoothable.

## The higher tangent image

Use the adapted resolution from the previous section, and write \(f':X'\to Y\). The key sheaf identity is

\[
R^1f'_*T_{X'}\simeq\nu_*\omega_{\widetilde C}.
\tag{17}
\]

Here the canonical sheaf on the normalization has regular differentials at the preimages of nodes; it is not the pullback of the dualizing sheaf with its possible logarithmic poles.

To define the map in (17), use the volume form to identify \(T_{X'}\) with \(\Omega^2_{X'}\). Restrict a two-form to the normalization of each exceptional divisor and apply the relative trace along its rational fibers. This gives a canonical morphism to \(\nu_*\omega_{\widetilde C}\). The normalized divisors are smooth: this is immediate off the crossings and follows from the explicit small resolutions of (15) at a crossing. The construction is also valid when the two local branches belong to one global component of \(C\).

Here is a local proof that the map is an isomorphism, including at a crossing. Each choice of small resolution of the two nodes of (15) gives a toric crepant resolution of (1). Its toric diagram is the rectangle of width two and height one. There are six boundary rays: four original corner divisors and two exceptional divisors, one over each normalized branch. The dual toric Euler sequence is

\[
0\longrightarrow\mathcal O^{\oplus3}
\longrightarrow\bigoplus_{a=1}^{6}\mathcal O(D_a)
\longrightarrow T_{X'}\longrightarrow0.
\tag{18}
\]

The standard sequence is [Cox–Little–Schenck, Theorem 8.1.6](https://web.ma.utexas.edu/users/ikmartin/pages/additional-pages/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf), here dualized on the smooth toric resolution. Rational singularities give \(R^if'_*\mathcal O_{X'}=0\) for \(i>0\). For each boundary divisor, adjunction and the volume form give

\[
0\longrightarrow\mathcal O_{X'}
\longrightarrow\mathcal O_{X'}(D_a)
\longrightarrow\omega_{D_a}
\longrightarrow0.
\tag{19}
\]

The four corner divisors map birationally to the four smooth coordinate planes in (1). Grauert–Riemenschneider vanishing gives \(R^1f'_*(\omega_{D_a})=0\) for them. Each of the two remaining divisors maps to a smooth branch disc with connected rational fibers and \(R^1p_*\mathcal O_D=0\). Relative duality gives

\[
R^1p_*\omega_D\simeq\omega_{\text{branch}}.
\tag{20}
\]

Applying higher direct images to (18) and (19) thus gives precisely the direct sum of the two regular branch canonical modules, with no point torsion.

This module calculation also identifies the canonical trace map, so it controls the overlap maps. In the Euler sequence, the map from the summand \(\mathcal O(D_a)\) to the normal bundle of \(D_b\) vanishes for \(a\ne b\): the corresponding invariant vector field is tangent to \(D_b\), and its possible pole lies only along \(D_a\). For \(a=b\), this map is the normal restriction \(\mathcal O(D_a)\to\mathcal O_{D_a}(D_a)\). After contraction with the volume form, it is the quotient map in (19). The induced higher-direct-image map is therefore diagonal and an isomorphism. The analogous calculation for the product A1 resolution holds along the smooth stratum. Since restriction and trace are intrinsic, these local isomorphisms glue and prove (17), regardless of the nonlinear overlap maps.

In particular,

\[
\chi(R^1f'_*T_{X'})
=\chi(\omega_{\widetilde C})
=q-v
=p-\delta-1.
\tag{21}
\]

Only the adapted model is needed in this argument. No invariance of the sheaf \(R^1f_*T_X\) under arbitrary flops is asserted.

## Euler constraint for every smoothing

The local complete intersection cotangent complex of \(Y\) is represented by \(\Omega_Y\) in degree zero: in a local hypersurface presentation its conormal differential is injective because \(Y\) is integral and generically smooth. Thus \(\Omega_Y\) is perfect, and its derived dual has cohomology \(T_Y\) in degree zero and \(\mathcal T^1_Y\) in degree one. Serre duality with \(\omega_Y\simeq\mathcal O_Y\) gives

\[
\chi(\Omega_Y)=-\chi(T_Y)+\chi(\mathcal T^1_Y).
\tag{22}
\]

Extension of reflexive two-forms and the volume form give \(f'_*T_{X'}=T_Y\). The extension statement is [Greb–Kebekus–Kovács–Peternell, Theorem 1.4](https://sites.math.washington.edu/~kovacs/2013/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf); canonical singularities are klt here. A further log resolution can be used to apply that theorem, without changing the pushforward of regular forms. Fibers of \(f'\) have dimension at most one, so Leray gives

\[
\chi(T_{X'})=\chi(T_Y)-\chi(R^1f'_*T_{X'}).
\tag{23}
\]

Now take any actual smoothing. The relative cotangent complex is perfect near its central fiber, and its restriction is \(\Omega_Y\) in the derived category; on a smooth fiber it is \(\Omega_Z\). Constancy of the Euler characteristic of a perfect complex in a proper flat family gives

\[
\chi(\Omega_Y)=\chi(\Omega_Z)=-\frac{\chi(Z)}2.
\tag{24}
\]

Likewise \(\chi(\Omega_{X'})=-\chi(X')/2=-\chi(T_{X'})\). Combining (22)–(24), (5), and (21) yields

\[
\begin{aligned}
\frac{\chi(X)-\chi(Z)}2
&=\chi(\mathcal T^1_Y)-\chi(R^1f'_*T_{X'})\\
&=(\delta+3p-3)-(p-\delta-1)\\
&=2(p+\delta-1).
\end{aligned}
\tag{25}
\]

For strict Calabi–Yau threefolds, \(\chi=2(h^{1,1}-h^{2,1})\), so (25) is exactly (6). This proof uses the perfect cotangent complex of an actual family, rather than a global hypersurface Milnor-class formula whose gluing hypotheses would need separate justification.

## Relative curve rank and positive gain

On the adapted model, choose one generic exceptional fiber class \(F_i\) over each normalized component. All generic fibers over that component have the same numerical class. At each crossing the exceptional fiber has three components, so its local curve space has rank three. The two adjacent generic fiber classes specialize to linearly independent classes in that local space; this follows either from the rectangle fan or from the two distinct branch rulings in (15). Consequently, after adjoining all generic classes, a crossing adds at most one generator. This remains true at a self-node: the two local generic classes may have the same global image, which imposes a relation rather than adding a generator. All curves contracted by \(f'\) lie in these fibers. Hence

\[
\rho(X/Y)=\rho(X'/Y)\le v+\delta.
\tag{26}
\]

Line bundles on \(Y\) extend to a smoothing because \(H^2(Y,\mathcal O_Y)=0\). The restriction map on their rational numerical classes is injective. One way to see injectivity is to take an integral relation whose restriction is torsion on the smooth fiber. After taking a power, its restriction is trivial. Semicontinuity supplies nonzero sections of both the central line bundle and its inverse; since \(Y\) is integral and projective, this makes the central bundle trivial as well. Here \(H^1(\mathcal O)=0\) identifies a numerically trivial bundle with a torsion class up to the irrelevant finite torsion. Apply this to a finite basis of \(\operatorname{Pic}(Y)\otimes\mathbb Q\). Thus

\[
\rho(Z)\ge\rho(Y),
\qquad
\ell\le\rho(X/Y).
\tag{27}
\]

Using (6), (26), and (2),

\[
\begin{aligned}
G
&\ge 2(p+\delta-1)-(v+\delta)\\
&=2p+\delta-v-2\\
&=3p-q-3.
\end{aligned}
\tag{28}
\]

The dual graph of a connected nodal curve has first Betti number \(p-q\ge0\), proving the second inequality in (7). In particular, an actual smoothing with prescribed gain \(G\) must satisfy \(p\le(G+3)/2\) whenever \(p\ge2\).

## Remaining global obstruction

The local-to-global deformation sequence still contains the map

\[
\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\longrightarrow H^0(\mathcal T^1_Y)
\longrightarrow H^2(T_Y).
\tag{29}
\]

Neither its surjectivity nor higher-order integrability follows from (4). A point-supported first-order class can require higher-order curve deformation terms in any smoothing that realizes it. The existence of the partial resolution \(W\) likewise does not prove that its \(2\delta\) nodes satisfy the global full-support relation needed for a nodal smoothing.

The remaining low-genus cases are precisely visible in the inequality:

* If \(p=1\) and \(q=0\), the dual graph has one cycle, \(v=\delta\), and every actual smoothing has \(G\ge0\). Equality would force \(\ell=\rho(X/Y)=2\delta\) and \(\rho(Z)=\rho(Y)\). This note does not show that such equality is impossible or deformation-neutral.
* If \(p=1\) and \(q=1\), the dual graph is a tree and the general estimate is only \(G\ge-1\). Smooth elliptic centers without crossings have a stronger neutral theorem, but transporting that theorem through arbitrary attached rational branches requires another argument.
* If \(p=0\), the curve is a rational tree. The present Euler and rank constraints alone do not decide smoothability or the sign of the gain.

For an actual smoothing there is also the general tangent-space ceiling

\[
\dim\operatorname{Ext}^1(\Omega_Y,\mathcal O_Y)
\le h^{2,1}(X)+\delta+h^0(\omega_C^2),
\tag{30}
\]

because \(H^1(T_Y)\) injects into \(H^1(T_{X'})\) by Leray. A separately constructed smoothing attaining this ceiling can force regularity of the full deformation base by the dimension-exhaustion argument. Such an attaining smoothing is additional global evidence; it is not furnished by the local equation.

The aligned Schoen construction in [the preceding example note](crossed-schoen-contraction.md) supplies attained cases with \(p=1\), but its special global fibration and explicit smoothing are not imported as assumptions here. The present result supplies intrinsic twists and an Euler cost for arbitrary gluing, and an all-component positive-gain theorem for \(p\ge2\). It leaves the existence and low-genus equality obstruction explicit.
