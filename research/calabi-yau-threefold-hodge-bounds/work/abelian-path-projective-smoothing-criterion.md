# Abelian path projective smoothing criterion

Date: 2026-10-27. Status: completed application of the modern normal crossing smoothing theorem and a Picard gluing argument, pending separate mathematical review. For a strict abelian path with exact normal matching, compatible rational ample classes on the actual components suffice for a projective semistable smoothing. No additional vanishing of the irregularity of the normalization is needed. This sharpens the construction interface; it supplies neither an unbounded projective family nor a uniform Hodge bound.

## Result

Let $X_0$ be a connected proper simple normal crossing complex threefold with smooth projective components, no triple intersection, and incidence graph a nontrivial path. Suppose that all double surfaces are abelian, that

$$
\omega_{X_0}\simeq\mathcal O_{X_0},
\qquad
H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0,
\tag{1}
$$

and that the normal bundles match exactly across every double surface $A_e$:

$$
N_{A_e/V_v}\otimes N_{A_e/V_w}\simeq\mathcal O_{A_e}.
\tag{2}
$$

Then the following are equivalent.

* The variety $X_0$ is projective.
* There are ample rational divisor classes $P_v\in N^1(V_v)_{\mathbf Q}$ whose restrictions agree across every actual edge:

$$
P_v|_{A_e}=P_w|_{A_e}\quad\text{in }N^1(A_e)_{\mathbf Q}.
\tag{3}
$$

When these conditions hold, $X_0$ admits a projective semistable smoothing with smooth total space and smooth connected nearby fibers $X_t$ satisfying

$$
\boxed{K_{X_t}\simeq\mathcal O_{X_t},\qquad
H^1(X_t,\mathcal O_{X_t})=H^2(X_t,\mathcal O_{X_t})=0.}
\tag{4}
$$

The numerical equalities in (3) are imposed edge by edge on the restrictions of actual ample classes of the components. They do not assert that all such restrictions become one constant ample class after transporting the distinct interfaces to an abstract abelian surface through internal links.

The coherent-cohomology hypothesis in (1) has an explicit endpoint criterion. By the [abelian-interface calculation](abelian-interface-albanese-constraint.md#exact-condition-along-a-path), it is equivalent to both endpoint caps having $h^2(\mathcal O)=0$ and to their restriction lines in $H^1(A,\mathcal O_A)$ being complementary. Thus it is available for the rational endpoint configuration in the [product cover reduction](rational-abelian-chain-product-cover.md).

## Numerical polarization gluing

Write $V_0,\ldots,V_s$ for the components in path order and $A_i=V_{i-1}\cap V_i$. The internal components are birational standard $\mathbf P^1$-links over the abelian interfaces. In particular, restriction to either boundary is an isomorphism

$$
\operatorname{Pic}^0(V_i)\xrightarrow{\sim}\operatorname{Pic}^0(A_i)
\qquad(0<i<s),
\tag{5}
$$

after the corresponding identifications. This is an isomorphism of abelian varieties, not only an isomorphism of tangent spaces: the birational ruling identifies the Albanese variety with the abelian base, and either boundary maps isomorphically to that base.

For an endpoint, the anticanonical sequence gives $q=1+h^2(\mathcal O)$. Under (1), both endpoints therefore have $q=1$. Their pullback maps on $\operatorname{Pic}^0$ have one-dimensional images, whose tangent lines are the two complementary restriction lines. Consequently the sum map, after transport along the internal links,

$$
\operatorname{Pic}^0(V_0)\times\operatorname{Pic}^0(V_s)
\longrightarrow\operatorname{Pic}^0(A)
\tag{6}
$$

is an isogeny and, in particular, surjective.

Take classes satisfying (3), multiply by a common denominator, and choose ample line bundles $L_i$ on the components. On a complex abelian variety a numerically trivial line bundle is algebraically trivial. Thus the discrepancy of the restrictions at each edge is

$$
\delta_i=L_{i-1}|_{A_i}\otimes(L_i|_{A_i})^{-1}
\in\operatorname{Pic}^0(A_i).
\tag{7}
$$

The restriction-difference map

$$
\prod_{i=0}^s\operatorname{Pic}^0(V_i)
\longrightarrow\prod_{i=1}^s\operatorname{Pic}^0(A_i)
\tag{8}
$$

is surjective. Indeed, eliminate the internal variables recursively using (5); the sole remaining equation is solved by (6). Choose $M_i\in\operatorname{Pic}^0(V_i)$ that cancel all discrepancies in (7). The bundles $L_i\otimes M_i$ remain ample and have isomorphic restrictions along every double surface.

They glue to a line bundle $L_0$ on $X_0$. One can either use the exact sequence of units for the normalization or glue the bundles directly along chosen restriction isomorphisms. There is no triple-overlap cocycle to impose. The normalization is finite and surjective, and the pullback of $L_0$ is ample on each component. Hence $L_0$ is ample by [Stacks, Lemma 30.17.2, tag 0B5V](https://stacks.math.columbia.edu/tag/0B5V). This proves the nontrivial implication in the projectivity criterion. The converse follows by restricting an ample bundle on $X_0$.

## Semistable smoothing

For a simple normal crossing variety without triple intersections, the sheaf of local first-order smoothing parameters is

$$
\mathcal T^1_{X_0}:=\mathcal E xt^1(\Omega_{X_0},\mathcal O_{X_0}),
\qquad
\mathcal T^1_{X_0}|_{A_e}
\simeq N_{A_e/V_v}\otimes N_{A_e/V_w}.
\tag{9}
$$

Therefore (2) gives $\mathcal T^1_{X_0}\simeq\mathcal O_{\operatorname{Sing}X_0}$, and one may choose a nowhere-zero smoothing section on every connected double surface.

[Felten–Filip–Ruddat, *Smoothing toroidal crossing spaces*, Theorem 1.1](https://arxiv.org/pdf/1908.11235#page=2), applies to a proper normal crossing space with effective anticanonical class when $\mathcal T^1$ is globally generated and the singular locus is projective. Here the anticanonical section is the nonvanishing section supplied by $\omega_{X_0}\simeq\mathcal O_{X_0}$, and the singular locus is a disjoint union of projective abelian surfaces. Their construction permits the nowhere-zero section in (9), giving the local smoothing model

$$
xy=t
\tag{10}
$$

along every double surface. In particular the total space is smooth along the central fiber. The formal construction and its passage to a convergent deformation are given in their Section 13; the local model and its dependence on the smoothing section are described on their page 2.

This theorem applies directly despite the positive irregularity of the components. An application of the older smoothing criterion that requires $H^1(\mathcal O_{X_0^\nu})=0$ would fail for these abelian paths; that extra hypothesis is absent from the theorem used here.

## Extending the polarization

Let $X_n$ be the $n$th infinitesimal thickening in the formal smoothing. Flatness identifies the square-zero ideal of $X_n\subset X_{n+1}$ with $\mathcal O_{X_0}$. The units sequence gives

$$
H^1(X_0,\mathcal O_{X_0})
\longrightarrow\operatorname{Pic}(X_{n+1})
\longrightarrow\operatorname{Pic}(X_n)
\longrightarrow H^2(X_0,\mathcal O_{X_0}).
\tag{11}
$$

This is the usual first-order Picard sequence; see [Stacks, Lemma 37.4.1, tag 0C6R](https://stacks.math.columbia.edu/tag/0C6R). Both outside groups vanish by (1). The ample line bundle $L_0$ therefore extends compatibly, and its isomorphism class extends uniquely, to every order. After Artinian GAGA when starting with analytic thickenings, [Grothendieck's algebraization theorem, Stacks, Theorem 30.28.4, tag 089A](https://stacks.math.columbia.edu/tag/089A), algebraizes the polarized formal family to a projective family over $\mathbf C[[t]]$.

For a complex one-parameter family, embed this polarized formal family using a sufficiently high power of its polarization and apply Artin approximation in the corresponding Hilbert scheme. Preserve its first-order smoothing section. The resulting algebraic curve germ has the same central fiber and nowhere-zero local smoothing parameter, so (10) and smoothness of the total space along $X_0$ persist. Shrinking the curve germ removes any remaining singularity away from the central fiber. This is also the polarized version of the formal-to-convergent passage in the cited smoothing construction.

The relative dualizing sheaf is invertible and restricts to $\mathcal O_{X_0}$. Formula (11), now using the vanishing of its left term, makes its restriction trivial at every infinitesimal order. Compatible trivializations can be chosen because global units lift. Formal existence then gives a trivial relative dualizing bundle for the projective formal family. Equivalently, in the resulting complex family, upper semicontinuity gives $h^1(\mathcal O)=h^2(\mathcal O)=0$ near zero; connectedness and constancy of $\chi(\mathcal O)=0$ give $h^3(\mathcal O)=1$. Relative duality and base change then extend the nonvanishing central canonical section to a nonvanishing relative section after shrinking. This proves (4).

## Consequence for the remaining branch

The exact conditions to realize a candidate strict abelian path are now explicit: the actual smooth log Calabi–Yau components, exact line-bundle normal matching (2), the endpoint cohomology condition, and compatible ample classes (3). Numerical normal matching by itself does not give (2), and positive squares of boundary or fiber classes do not give actual component ampleness.

For a collection meeting these hypotheses, a separate unknown smoothing obstruction should no longer be listed. In particular, an unbounded family of such genuinely projective paths would yield an unbounded family of strict projective Calabi–Yau smoothings once its topological growth is proved. The present note constructs no such family. The [Mori reduction](rational-abelian-cap-mori-reduction.md) and its remaining full ample-cone constraints still determine whether the unbounded numerical configurations are geometrically realizable.
