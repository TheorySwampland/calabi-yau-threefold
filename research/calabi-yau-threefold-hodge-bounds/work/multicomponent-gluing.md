# Multicomponent gluing with K3 double locus

Date: 2026-10-12. Status: a cap obstruction for arbitrary finite chains in the stated smooth K3-boundary setup. The unrestricted Hodge problem remains unresolved. The setup below requires smooth projective components, reduced boundaries consisting of disjoint smooth K3 surfaces, and no triple intersections.

## Completed deduction

A connected finite simple normal crossing central fiber satisfying these hypotheses, containing an unchanged Bini–Favale component, must have a chain as its dual graph. Its two end components have one anticanonical K3 boundary each. Every internal component has exactly two boundaries and is birational to a standard \(\mathbb P^1\)-link; the K3 surfaces on the two sides are isomorphic.

This proves that additional components cannot form an arbitrary branching configuration in this setup. It does **not** prove that an internal component is an unchanged projective bundle or that its boundary normal bundles are inverse under the induced K3 isomorphism.

An explicit boundary blowup changes that normal-bundle relation. Repeated blowups can turn an incoming ample inverse-normal class into a big non-nef outgoing class. Nevertheless, restriction of sections across a link preserves a globally generated ample summand of that class. A separate cap argument reduces the resulting big anticanonical divisor to a canonical weak Fano model without assuming that its normal bundle is nef.

Together these arguments exclude every such chain containing the Bini–Favale component \((Y_n,D_n)\) when \(n\ge18\). The same conclusion holds after ordinary blowups along smooth curves contained in its boundary. The conclusion is a necessary-condition obstruction; it does not assert existence of a smoothing when \(n\le17\).

## Disconnected boundary theorem

Let \(V\) be a smooth connected projective threefold and

\[
B=D_1+\cdots+D_r,\qquad K_V+B\sim0,
\]

where the \(D_i\) are disjoint smooth connected K3 surfaces. The pair \((V,B)\) is dlt, and its non-klt locus is precisely \(B\).

[Filipazzi–Svaldi, *On the connectedness principle and dual complexes for generalized pairs*, Theorem 1.1](https://arxiv.org/abs/2010.08018) applies to a projective morphism with connected fiber, relatively trivial log canonical class, and disconnected non-klt locus. It gives exactly two connected components and a dlt model birational to a standard \(\mathbb P^1\)-link after an étale base change. Apply it over \(\operatorname{Spec}\mathbb C\), with zero moduli part. The local étale base change contributes no extension of the algebraically closed ground field.

Consequently \(r\leq2\). When \(r=2\), the pair is birational to a standard link. The two distinguished sections in that link are isomorphic to its base, and the original boundary components map birationally to them. Hence \(D_1\) and \(D_2\) are birational smooth projective K3 surfaces and therefore are isomorphic.

This is a birational statement. It does not identify the original threefold with a smooth split projective bundle, or preserve the embeddings of the two K3 surfaces.

## Consequence for the dual graph

Let \(X_0=\bigcup_vV_v\) be a connected projective simple normal crossing threefold with \(\omega_{X_0}\simeq\mathcal O_{X_0}\). Suppose all double surfaces are smooth K3s and there are no triple intersections. The boundary

\[
B_v=\sum_{w\neq v}V_v\cap V_w
\]

is a disjoint union of K3 surfaces, and adjunction gives \(K_{V_v}+B_v\sim0\). Each connected double surface is counted as one graph edge, including multiple edges between the same two vertices.

The disconnected-boundary theorem bounds every vertex degree by two. Thus a finite connected dual graph is a path or a cycle. An unchanged Bini–Favale pair has one boundary component, so its vertex has degree one. A central fiber containing it must therefore be a path, with the Bini–Favale component at one end. This conclusion does not require a separate argument about cohomology of the smoothing.

More generally, in a proper flat algebraic semistable degeneration with strict CY₃ smooth fiber, a cycle is excluded by \(H^1\). The normalization sequence gives

\[
h^1(X_0,\mathcal O_{X_0})
=b_1(\Gamma)+\sum_vh^1(V_v,\mathcal O_{V_v}),
\]

since \(H^1(D,\mathcal O_D)=0\) for every double K3. Cohomology and base change for a Du Bois family identify this dimension with the zero value on the smooth fiber; see [Du Bois, *Complexe de de Rham filtré d'une variété singulière*, Théorème 4.6, printed page 69](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf). The components and smooth fibers are Du Bois in this semistable setup.

## Normal class through a modified link

Start with

\[
P=\mathbb P_S(\mathcal O_S\oplus H),
\]

over a projective K3 surface \(S\). Its two sections \(S_+\) and \(S_-\) have normal classes \(H\) and \(-H\), and

\[
K_P+S_++S_-=0.
\]

Blow up a smooth curve \(C_+\subset S_+\), or a smooth curve \(C_-\subset S_-\). The strict transforms of the sections remain isomorphic to \(S\), because blowing up a Cartier divisor on a surface does not change the surface. The threefold blowup has

\[
K_{\widetilde P}+\widetilde S_++\widetilde S_-=0.
\]

The normal classes become

\[
N_+=H-C_+,\qquad N_-=-H-C_-.
\]

Thus their sum is \(-C_+-C_-\), rather than zero. The modified pair still satisfies all the smooth projective, disjoint K3, and log Calabi–Yau hypotheses above. This supplies a concrete counterexample to exact inverse-normal propagation on the original components.

If the incoming matching normal is \(A\), choose \(H=A+C_+\). The outgoing normal is then

\[
-A-C_+-C_-.
\]

Across a chain built from these boundary blowups, the outgoing **inverse** normal therefore changes by

\[
A\longmapsto\varphi_*A+C,
\qquad C\geq0.
\]

This cumulative formula is proved for the indicated construction class. The disconnected-boundary theorem alone does not supply it for every birational standard link. The section argument below proves the weaker propagation statement needed for a cap obstruction, without asserting that successive effective corrections increase.

## Explicit loss of nefness

On the Bini–Favale boundary, use

\[
R^2=-2,\qquad R\cdot F=2,\qquad F^2=0,\qquad
L_n=R+(n+1)F.
\]

Here \(R\) is the smooth rational curve above the negative section of \(\mathbb F_1\), and \(F\) is the ruling pullback. Repeat the boundary blowup along the strict transform of \(R\), on the outgoing side of a link, \(m\) times. The outgoing inverse normal is

\[
M_{n,m}=L_n+mR.
\]

Each blowup is along a smooth curve; the boundary stays a smooth K3 and the two boundaries stay disjoint. Nevertheless,

\[
M_{n,m}\cdot R=2(n-m).
\]

For \(m>n\), this class is not nef. Its raw square is

\[
M_{n,m}^2
=-2(m+1)^2+4(m+1)(n+1),
\]

which is negative when \(m>2n+1\). On the other hand, \(M_{n,m}\) remains big, because it is an ample class plus an effective divisor.

This shows exactly why one cannot carry the earlier equality \(L_n^2=4n+2\) through arbitrary modified links and then call the last cap weak Fano. A large big class on a K3 can have negative self-intersection because of its fixed part. Its volume and its raw square are different invariants.

The example concerns the individual link and its normal class. It does not assert that the entire modified chain admits compatible ample classes or a projective smoothing.

## Section transport through an arbitrary link

Let \((V,D_0+D_\infty)\) be any smooth projective link as above, and write \(N_i=\mathcal O_{D_i}(D_i)\). Identify the two K3 surfaces through the birational standard link. Since \(V\) is birational to a \(\mathbb P^1\)-bundle over a K3 surface, \(q(V)=0\).

The exact sequence for \(D_\infty\), with constants restricting isomorphically, gives

\[
H^1(V,\mathcal O_V(-D_\infty))=0.
\]

Restricting \(\mathcal O_V(D_0-D_\infty)\) to \(D_0\) therefore gives an isomorphism

\[
r_0:H^0(V,D_0-D_\infty)\xrightarrow{\sim}H^0(D_0,N_0).
\]

Restriction to the other boundary gives an injection

\[
r_\infty:H^0(V,D_0-D_\infty)\hookrightarrow H^0(D_\infty,-N_\infty).
\]

Indeed, its kernel is \(H^0(V,D_0-2D_\infty)=0\): this divisor has degree \(-1\) on the generic \(\mathbb P^1\) ruling. To justify using that degree on the original model, resolve the rational ruling to the smooth K3 base. Every divisor exceptional over the smooth threefold \(V\) is uniruled, and consequently cannot dominate the K3 base. Such divisors are vertical and do not affect the generic fiber calculation.

Moreover, ratios of any two nonzero sections of \(D_0-D_\infty\) belong to the function field of the base: the line bundle has degree zero on the generic \(\mathbb P^1\), where its nonzero global sections differ by constants. Hence \(r_\infty r_0^{-1}\) preserves section ratios under the K3 identification.

Suppose now

\[
N_0=A+E,
\qquad A\text{ globally generated},\quad E\ge0.
\]

Transport the subsystem \(s_EH^0(A)\subset H^0(N_0)\). The equality of ratios identifies its image with \(qH^0(A)\), where \(q\) is a rational section of \((-N_\infty)\otimes A^{-1}\). Global generation of \(A\) forces \(q\) to be regular at every point: locally choose a section of \(A\) that does not vanish, and divide its transported section by it. Thus

\[
\boxed{-N_\infty=A+E',\qquad E'\ge0.}
\]

The new correction \(E'\) need not be compared with \(E\). The conclusion preserves the same globally generated summand \(A\), transported through the K3 isomorphism. In particular, ampleness, \(A^2\), and \(h^0(A)\) are preserved along the entire chain. A detailed derivation is in [the link note](multicomponent-link.md).

## Cap obstruction for the whole chain

For an unchanged bridge chain, the previous proof applies: the final cap has an ample normal \(L_n\), is weak Fano, and forces \(n\leq17\).

For an arbitrary chain of smooth links, the section transport lemma shows that a putative last cap \(Z\) must contain a smooth anticanonical K3 divisor \(S\) with

\[
N_{S/Z}\simeq L_n+C,\qquad C\geq0.
\]

Here \(L_n\) denotes its transport through the successive K3 isomorphisms. It is ample and globally generated. The normal class need not be nef, as the explicit example above shows.

The [big cap argument](big-cap-obstruction.md) proves, under precisely these hypotheses,

\[
L_n^2\le\operatorname{vol}_Z(-K_Z)\le72,
\qquad h^0(S,L_n)+1\le h^0(Z,-K_Z)\le39.
\]

The proof first establishes \(q(Z)=0\), then lifts the globally generated subsystem to show that \(-K_Z\) is big with volume at least \(L_n^2\). A smooth anticanonical member supplies a canonical log pair; a small klt perturbation makes \(Z\) of Fano type. The anticanonical MMP preserves the canonical log pair and produces a canonical weak Fano model. [Jiang–Zhang–Zou, Theorem 1.1](https://arxiv.org/html/2510.06856v1#S1) then supplies both bounds. Canonical singularities of the target are proved in the cap note rather than inferred from bigness.

Using \(L_n^2=4n+2\) and \(h^0(L_n)=2n+3\), either inequality gives

\[
\boxed{n\le17.}
\]

Thus no finite semistable chain in this smooth disjoint-K3-boundary class can contain an unchanged Bini–Favale component with \(n\ge18\). Blowing up that initial component along boundary curves changes its normal from \(-L_n\) to \(-L_n-C_0\), with \(C_0\ge0\), so the same transport and cap obstruction still apply.

## Scope

The argument permits arbitrary smooth internal links satisfying the displayed log Calabi–Yau hypotheses. It does not require those links to be obtained by a prescribed sequence of boundary blowups. It does require matching normal bundles, as imposed by a semistable smoothing with smooth total space, and a one-boundary end component.

The argument does not cover triple intersections, double surfaces other than K3s, singular components or singular caps, or alterations that change the stated boundary type. It also does not bound all topological changes at a fixed value of \(n\).

Finally, compatible polarizations must be carried across the complete chain. The existence of separate projective components and matching normal bundles does not imply a projective glued central fiber or a projective smoothing. The restriction-map criterion and examples where this fails are recorded in [the projectivity note](log-gluing-projectivity.md).
