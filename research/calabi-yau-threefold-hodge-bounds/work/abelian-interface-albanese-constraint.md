# Abelian interface and endpoint Albanese constraint

Date: 2026-10-27. Status: new general deduction for smooth-component SNC log Calabi–Yau degenerations, pending separate mathematical review. One abelian double surface propagates through the entire central fiber. A strict smoothing then forces the common abelian surface to be isogenous to a product of the two endpoint Albanese elliptic curves. The proof also identifies the effective internal normal defect and excludes big endpoint normals in either direction. It gives neither a global Hodge bound nor a smoothing existence theorem.

## Result

Let $X_0$ be a connected proper simple normal crossing complex threefold with smooth projective irreducible components and

$$
\omega_{X_0}\simeq\mathcal O_{X_0}.
\tag{1}
$$

Suppose one connected double surface is an abelian surface. Then every connected double surface is an abelian surface, all are mutually isomorphic along the incidence graph, there is no triple intersection, and that graph is a path or cycle.

Suppose further that $X_0$ is the central fiber of a projective semistable degeneration with smooth total space and smooth fibers $X_t$ satisfying

$$
H^1(X_t,\mathcal O_{X_t})=H^2(X_t,\mathcal O_{X_t})=0.
\tag{2}
$$

Then the graph is a nontrivial path. Let $V_-$ and $V_+$ be its two endpoint components, and identify the double surfaces with one abelian surface $A$. One has

$$
\boxed{q(V_-)=q(V_+)=1,\qquad
H^2(V_-,\mathcal O_{V_-})=H^2(V_+,\mathcal O_{V_+})=0.}
\tag{3}
$$

Write $E_\pm=\operatorname{Alb}(V_\pm)$, which are elliptic curves. After translations, the boundary restrictions of the Albanese maps are homomorphisms

$$
\alpha_\pm:A\longrightarrow E_\pm,
\qquad
\boxed{(\alpha_-,\alpha_+):A\longrightarrow E_-\times E_+
\text{ is an isogeny}.}
\tag{4}
$$

In particular, a simple abelian surface cannot be a double interface in this setting. The isogeny degree is not bounded by this argument.

Let $N_\pm$ be the normal bundles of the endpoint boundaries, transported to $A$. The internal components have effective integral normal defects $F_i$, and semistability gives

$$
\boxed{N_-\otimes N_+\simeq
\mathcal O_A\!\left(\sum_iF_i\right).}
\tag{5}
$$

Neither $N_\pm$ nor $N_\pm^{-1}$ is big. In particular,

$$
\boxed{c_1(N_-)^2\le0,\qquad c_1(N_+)^2\le0.}
\tag{6}
$$

These conclusions retain arbitrary smooth internal links and all connected double surfaces. No product structure of the endpoint threefolds, no bound on the number of links, and no projective smoothing from local matching data are assumed.

## Propagation

For a component $V$, let $B$ be its full reduced double boundary. Adjunction gives $K_V+B\sim0$. If $A\subset B$ is an abelian boundary component and $B=A+T$, then

$$
K_A+T|_A\sim0.
\tag{7}
$$

The effective divisor $T|_A$ is linearly trivial and hence zero. Thus $A$ is disjoint from every other boundary component. If $T\ne0$, the boundary is disconnected.

[Filipazzi–Svaldi, Theorem 1.1 and Definition 2.21](https://arxiv.org/html/2010.08018v3#S1.Thmtheorem1.1), applied over the complex point, give exactly two connected boundary components, a plt pair, and a birational standard $\mathbf P^1$-link. Since the original pair is smooth SNC and already dlt, it is itself plt. Its reduced boundary components are therefore pairwise disjoint, so $T$ is a single smooth connected surface $A'$. The link identifies $A'$ birationally with $A$, while adjunction gives $K_{A'}\sim0$. A smooth projective surface birational to an abelian surface and with trivial canonical bundle is the same minimal surface; the induced birational map is an isomorphism.

Propagation through the connected incidence graph now gives only abelian double surfaces, no triple strata, and degree at most two at every vertex. The graph is a finite path or cycle. This is the abelian version of [the K3 propagation argument](k3-interface-propagation.md); the surface minimality step is valid in both cases.

Every internal component is birational to $A\times\mathbf P^1$. Its restriction maps to either boundary identify its holomorphic forms of degrees one and two with those of $A$. One can see the compatibility on a common smooth resolution of the birational ruling: the strict boundaries dominate the base isomorphically, and pullback and birational invariance of holomorphic forms give the required identifications. Hence

$$
h^1(V_i,\mathcal O_{V_i})=2,\qquad
h^2(V_i,\mathcal O_{V_i})=1,
\tag{8}
$$

with both boundary restrictions isomorphisms in each degree.

## Cohomology of one endpoint

Let $V$ be any smooth connected projective threefold with a smooth anticanonical abelian divisor $A$. Put $p=h^2(V,\mathcal O_V)$. Since $K_V=-A$, one has $h^3(V,\mathcal O_V)=h^0(V,-A)=0$.

The exact sequence

$$
0\longrightarrow\omega_V\longrightarrow\mathcal O_V
\longrightarrow\mathcal O_A\longrightarrow0
\tag{9}
$$

and Serre duality give $\chi(\mathcal O_A)=2\chi(\mathcal O_V)$. The left side is zero, so

$$
\boxed{q(V)=p+1.}
\tag{10}
$$

The map on global constants in (9) is an isomorphism. Therefore $H^1(V,\omega_V)$ injects into $H^1(V,\mathcal O_V)$, and its dimension is $p$. Consequently restriction to the boundary has a one-dimensional image:

$$
\begin{aligned}
\ell_V&:=\operatorname{im}\bigl(H^1(V,\mathcal O_V)
\longrightarrow H^1(A,\mathcal O_A)\bigr),\\
\dim\ell_V&=1,\qquad
\dim\ker\bigl(H^1(V,\mathcal O_V)\to H^1(A,\mathcal O_A)\bigr)=p.
\end{aligned}
\tag{11}
$$

The connecting map $H^2(A,\mathcal O_A)\to H^3(V,\omega_V)$ is Serre dual to the restriction of constants, and is an isomorphism. Thus

$$
H^2(V,\mathcal O_V)\longrightarrow H^2(A,\mathcal O_A)
\quad\text{is zero}.
\tag{12}
$$

Equations (10)–(12) apply to every smooth anticanonical abelian cap, before any degeneration or strictness hypothesis.

## Exact condition along a path

For a proper algebraic semistable family, structure-sheaf cohomology is unchanged between the SNC and smooth fibers. The precise input is [Du Bois, Theorem 4.6 and Example 4.7, printed p. 69](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf#page=30): smooth and normal crossing fibers satisfy his criterion for local freeness and base change of every $R^i\pi_*\mathcal O$. Thus (2) implies $H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0$. Upper semicontinuity alone would not suffice.

The normalization sequence is

$$
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\bigoplus_v\mathcal O_{V_v}
\longrightarrow\bigoplus_e\mathcal O_{A_e}
\longrightarrow0.
\tag{13}
$$

Its degree-zero part injects $H^1(\Gamma,\mathbf C)$ into $H^1(X_0,\mathcal O_{X_0})$, excluding a cycle. Since an interface exists, the remaining path has two distinct endpoints.

There is a useful exact formula that does not assume (2). For any such abelian path, transport the endpoint lines in (11) to a common $H^1(A,\mathcal O_A)$, and put $p_\pm=h^2(V_\pm,\mathcal O_{V_\pm})$. Then

$$
\boxed{
h^1(X_0,\mathcal O_{X_0})
=h^2(X_0,\mathcal O_{X_0})
=p_-+p_++\dim(\ell_{V_-}\cap\ell_{V_+}).
}
\tag{14}
$$

Indeed the graph incidence map on constants is surjective for a path. Eliminate the internal component summands from the next restriction-difference map using (8). The remaining degree-one map is

$$
H^1(V_-,\mathcal O_{V_-})\oplus H^1(V_+,\mathcal O_{V_+})
\longrightarrow H^1(A,\mathcal O_A),
\qquad (u,v)\longmapsto u-v.
\tag{15}
$$

Its kernel has dimension $p_-+p_++\dim(\ell_{V_-}\cap\ell_{V_+})$. Its cokernel has dimension $\dim(\ell_{V_-}\cap\ell_{V_+})$, because both lines have dimension one in a two-dimensional space.

In degree two, every endpoint restriction is zero by (12). The internal one-dimensional summands form the incidence map for the interior of a path and inject into the edge summands. Thus the kernel of the degree-two restriction-difference map consists exactly of the endpoint spaces of total dimension $p_-+p_+$. The long exact sequence of (13) proves (14).

This also proves the converse cohomological statement: the path has $H^1(\mathcal O)=H^2(\mathcal O)=0$ exactly when $p_-=p_+=0$ and the two endpoint lines are distinct. This is a condition on the central fiber; it is not a criterion asserting smoothability.

Under (2), formula (14) proves (3) and the complementarity of the two lines. Hodge theory identifies their conjugates with the pullback lines of holomorphic one-forms from the endpoint Albanese elliptic curves. The product map in (4) therefore has an isomorphism on holomorphic cotangent spaces. A homomorphism between abelian surfaces with full-rank derivative is surjective with finite kernel, proving the isogeny assertion.

The endpoint Albanese morphisms have additional known structure: [Bernasconi–Filipazzi–Patakfalvi–Tsakanikas, arXiv:2407.17260v4, Theorem 1.5](https://arxiv.org/html/2407.17260v4#S1.Thmtheorem1.5), applies to $(V_\pm,A)$ because $K_{V_\pm}+A\sim0$. They are flat contractions with reduced fibers and semi-log canonical fiber pairs. This theorem does not assert that the endpoint pairs are isotrivial or products, and no such assertion is used here.

## Internal action and normal defect

Let $V$ be an internal component, with its two abelian boundaries $A_0,A_\infty$. The automatic action argument of [the localization note](link-localization.md#automatic-multiplicative-group-action) extends as follows. Birational linking gives $h^{2,0}(V)=1$, and a generator $\sigma$ restricts to a nowhere-zero holomorphic two-form on both boundaries by (8). If $\Omega$ is a logarithmic volume form with poles on $A_0+A_\infty$, then

$$
\iota_v\Omega=\sigma,
\qquad
H^0\bigl(V,T_V(-A_0-A_\infty)\bigr)\simeq H^0(V,\Omega_V^2)
\tag{16}
$$

defines a one-dimensional space of vector fields vanishing on the boundary. The derivative of $v$ on each boundary normal line is a nonzero constant. The identity component of the automorphism group fixing the boundary pointwise is consequently a one-dimensional algebraic group with a nontrivial character to $\mathbf G_m$, hence is $\mathbf G_m$. It preserves $\Omega$, since $d\sigma=0$.

The two boundary surfaces are its divisorial source and sink with normal weights $+1,-1$. Their open Białynicki–Birula cells are $\operatorname{Tot}(N_0)$ and $\operatorname{Tot}(N_\infty)$. These assertions follow from [Occhetta–Romano–Solá Conde–Wiśniewski, Theorem 2.4 and Remark 3.2](https://arxiv.org/pdf/1911.12129#page=6), with no rationality hypothesis on the fixed surfaces.

The valuation proof in [the divisor-budget note](link-divisor-budget.md#two-open-line-bundles) now applies over $A$. Its needed ingredients are the two open normal line bundles, the identified smooth base with a nowhere-zero two-form, and the logarithmic volume form. They do not require $q(A)=0$. In particular, if $u,v$ are the two generic fiber coordinates, then $uv=f$ for a rational section of $N_0\otimes N_\infty$. Every vertical prime of either line-bundle compactification persists on $V$, because all of that compactification except the opposite infinity divisor lies in the common open cell. A zero of $f$ would give that same prime a center inside the opposite zero section, contradicting uniqueness of its center on the common open. Hence $f$ has only poles, and

$$
N_0\otimes N_\infty\simeq\mathcal O_A(-F),
\qquad F=-\operatorname{div}(f)\ge0.
\tag{17}
$$

For completeness, the divisor count also transports. An extra prime of $V$ over a normal-line compactification has discrepancy zero for the smooth log pair. It cannot be centered at a boundary point, whose discrepancy is positive, and is centered at a curve $C$ in the opposite boundary. At its generic point the zero-discrepancy valuations have weights $(a,1)$ in the boundary-normal and curve-transverse parameters. There is one such valuation for each positive integer $a$, obtained by repeated blowups at the strict-boundary intersection. If $F=\sum_Cm_CC$, the second common open cell forces $a\le m_C$.

Let $c$ be the number of interior fixed curves, $G$ the sum of their genera, and $2p$ the number of isolated fixed points. The two possible signs of the isolated-point weights occur equally often by Poincaré duality. The attracting divisor of each fixed curve is one of the extra divisors just counted; its invariant function field is that of the normalization of its center $C$. Therefore

$$
c+p\le\sum_Cm_C,
\qquad
G\le\sum_Cm_Cg(\widetilde C).
\tag{18}
$$

The equality between extra divisor count and $c+p$ follows from the degree-two Białynicki–Birula formula and a common smooth resolution. For smooth projective birational varieties, both the Picard-rank difference and the second-Betti difference count the exceptional prime classes on such a resolution. No identification of the full second cohomology with algebraic classes is needed.

In the abelian case the exact Poincaré polynomial is

$$
P_V(t)=(1+t^2)(1+t)^4
+\sum_{j=1}^ct^2(1+2g_jt+t^2)+p(t^2+t^4).
\tag{19}
$$

Consequently

$$
\boxed{b_2(V)=7+c+p,\qquad b_3(V)=8+2G,
\qquad e(V)=2(c+p-G).}
\tag{20}
$$

For any integral ample $H$ on $A$, put $T=H\cdot F$. Adjunction, Hodge index, and (18) give

$$
\boxed{c+p\le T,\qquad
G\le T+\frac{T^2}{2H^2}.}
\tag{21}
$$

Indeed $g(\widetilde C)\le1+C^2/2\le1+(HC)^2/(2H^2)$, while $\sum m_C(HC)^2\le(\sum m_C HC)^2$. The surface $A$ has no rational curves, but that additional fact is not needed for the upper bound.

Normal matching across a double surface in a semistable family with smooth total space identifies the two normals as inverses. Multiplying (17) along the path gives (5), with the indicated positive sign for the total defect.

## Endpoint normal obstruction

Let $A\subset V$ be any smooth anticanonical abelian divisor and put $N=\mathcal O_A(A)$. Then

$$
\boxed{N\text{ is not big}.}
\tag{22}
$$

To prove this, recall that every effective divisor on an abelian variety is nef: translate it to avoid a given curve and compute the unchanged numerical intersection. If $N$ were big, Kodaira's lemma would write a positive multiple as an ample divisor plus an effective divisor, making that multiple, and hence $N$, ample.

The effective divisor $A$ would then be nef on $V$. It has nonnegative intersection with every curve outside itself, and its restriction to every curve inside itself is the ample class $N$. Moreover $A^3=N^2>0$, so $A$ is nef and big. Kawamata–Viehweg vanishing applied to $K_V+A\sim0$ gives $H^1(V,\mathcal O_V)=0$, contradicting (10). This uses the usual nef-big vanishing theorem of [Kawamata, *A Generalization of Kodaira–Ramanujam's Vanishing Theorem*, Math. Ann. 261 (1982), 43–46](https://doi.org/10.1007/BF01456407).

Now consider an endpoint of the semistable path. If $N_-^{-1}$ were big, it would be ample on $A$. Equation (5) would express $N_+$ as the tensor product of that ample line bundle and an effective line bundle, hence as an ample line bundle. This contradicts (22). Interchanging the endpoints proves that neither inverse is big.

Finally, on an abelian surface a divisor class of positive square has one of its two signs in the ample cone. One elementary verification uses Riemann–Roch: $\chi(nN)=n^2N^2/2>0$, so at least one of $nN,-nN$ is effective; that sign is nef by translation and, having positive square, is ample by Hodge index and the fact that every curve on an abelian surface has nonnegative square. Thus positive square would make $N$ or $N^{-1}$ big, proving (6).

## Remaining interface

The endpoint identity (10) explains why the K3 cap argument cannot be imported: abelian caps are necessarily irregular. In fact their normal bundle cannot be big at all, whereas the K3 argument obtains bounded canonical weak Fano caps from a big normal subsystem.

The internal contribution in (20) is controlled once the total effective defect has bounded degree against a compatible ample class. No such absolute degree bound is proved here. The inequalities $N_\pm^2\le0$ and the isogeny (4) do not bound the endpoint Betti numbers, the isogeny degree, the indefinite normal classes, or the effective sum in (5).

Nor do the coherent-cohomology criterion (14), normal matching, and separate projectivity of the components imply a projective smoothing. Compatible ample classes and the actual log deformation problem remain necessary inputs. An argument declaring all endpoint Albanese fibrations isotrivial would also require an additional theorem beyond the locally stable result cited above.

The new conclusion is a general exclusion of simple abelian interfaces and of big endpoint normals in either direction, together with an exact description of the surviving coherent-cohomology and internal-topology terms. It does not produce an unbounded sequence of strict projective Calabi–Yau threefolds or settle their unrestricted Hodge-sum bound.
