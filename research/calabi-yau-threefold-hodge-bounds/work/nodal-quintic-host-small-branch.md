# Nodal quintic host and its small branch

Research date: 2026-10-14. These new deductions are pending independent review. This note treats a genuinely different two-block Schoen source, built from a stable plane bundle with $c_1=3,c_2=4$. It proves a new 83-node mechanism, a 57-node small face of relative Picard rank two, and the exact three-class closure of a reached double-cover branch. It does not claim the full closure of the rank-three source: its determinant-flop phase is left open.

## Result and scope

Let $A=\mathbf P^2$, and let $E$ be the rank-two bundle with general resolution

\[
0\longrightarrow\mathcal O_A(-1)
\xrightarrow{(\ell,q_1,q_2)}
\mathcal O_A\oplus\mathcal O_A(1)^{\oplus2}
\longrightarrow E\longrightarrow0.
\tag{1}
\]

Write $M=\mathbf P_A(E)$ in the quotient convention, let $\xi$ be tautological, and let $A$ also denote the pulled-back plane class. On $M\times\mathbf P^2_B$, let

\[
S=(\xi+B)\cap(\xi+2B)
\tag{2}
\]

be a general complete intersection. It is actually reached from Schoen by the blocks $(5,7)+(4,2)$: ten preliminary flops, followed by 43 nodes of exceptional rank 16. Thus its Hodge pair is $(3,46)$.

The three small facets of $S$ have respectively 38, 55, and two nodes. Their smoothings have the following geometric descriptions.

| Supporting facet | Smoothing | Hodge pair |
| --- | --- | --- |
| $\langle A,B\rangle$ | Bicubic | $(2,83)$ |
| $\langle\xi,A\rangle$ | Double cover $Q\to M$ branched in $|4\xi|$ | $(2,100)$ |
| $\langle\xi,B\rangle$ | $(H+B)\cap(H+2B)\subset V_5\times\mathbf P^2$ | $(2,47)$ |

Here $V_5$ is the smooth quintic del Pezzo threefold with $-K_{V_5}=2H$. The two-node flop gives another source $S^+$ over the other small resolution $M^+$ of the nodal $V_5$. It has an additional 83-node small wall, smoothing to the already known double cover of $\mathbf P^1\times\mathbf P^2$ branched in bidegree $(4,6)$, with Hodge pair $(2,128)$.

The edge $\mathbf R_{\geq0}\xi$ of the nef cone of $S$ is itself a small face: it contracts 57 nodes with exceptional rank two and smooths directly to

\[
Y\longrightarrow V_5,\qquad \operatorname{Branch}(Y/V_5)\in|4H|,
\qquad (h^{1,1},h^{2,1})(Y)=(1,101).
\tag{3}
\]

The same rank-two face occurs on $S^+$.

The branch beginning with the double cover $Q$ is completely closed under arbitrary smooth projective deformation, projective flops, and forward small smoothings. If $Q^+\to M^+$ is its two-curve flop, then its exact closure is

\[
\boxed{\{\mathcal D(Q),\mathcal D(Q^+),\mathcal D(Y)\}.}
\tag{4}
\]

All three classes are distinct. In particular, the two $(2,100)$ phases are distinguished by the factor multiplicities of their cubic intersection forms. The primitive polarization on $Y$ has cube ten, so $Y$ does not belong to the ordinary quintic deformation class despite having Hodge pair $(1,101)$.

## Actual Schoen source

The bundle in (1) is globally generated and has $c_1(E)=3A$, $c_2(E)=4A^2$. A general section has four reduced zeros and gives

\[
0\longrightarrow\mathcal O_A\longrightarrow E
\longrightarrow I_Z(3)\longrightarrow0.
\tag{5}
\]

One can choose $Z$ to be four general base points of a cubic pencil: four points in general position form a single projective-linear orbit, and such a zero scheme occurs for a general section of (1). On $B$, use $E_B=\mathcal O_B(1)\oplus\mathcal O_B(2)$ and two general pencil base points. Cubic pencil sections lift in both distinguished-section sequences because $H^1(\mathcal O_{\mathbf P^2})=0$.

The actual determinant and ruling construction of [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) applies. The diagonal blocks contain $5\cdot7+4\cdot2=43$ nodes, and their exceptional rank is $(5+7-1)+(4+2-1)=16$. The cross blocks have sizes ten and 28; with the left-incidence convention on $\mathbf P(E)$, the ten-node block is flopped. Varying the free tensor coefficient reaches the full section space of $E\boxtimes E_B$, and its incidence is exactly (2). Hence this is geometric reachability, not an identification by Hodge numbers.

## Host geometry

Base and bundle automorphisms put a general presentation (1) into the form

\[
(\ell,q_1,q_2)=(x_0,x_1^2,x_2^2).
\tag{6}
\]

Indeed, normalize $\ell=x_0$, use additions of $x_0$ times linear forms to remove the remaining $x_0$ terms in the quadrics, and normalize the resulting base-point-free pencil of binary quadratics by its two branch points. This also exhibits an open automorphism orbit in the presentation space.

The projective bundle $M$ is the divisor $\eta+A$ in $\mathbf P_A(\mathcal O\oplus\mathcal O(1)^2)$, and

\[
-K_M=2\xi,\qquad
(\xi^3,\xi^2A,\xi A^2,A^3)=(5,3,1,0),\qquad
\operatorname{Nef}(M)=\langle\xi,A\rangle_{\geq0}.
\tag{7}
\]

The tautological morphism contracts exactly one curve $\Gamma$, the quotient $\mathcal O$ section above $\{x_0=0\}$. Its normal bundle is $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. Its image $M_0$ is the one-nodal quintic del Pezzo threefold. The bundle and uniqueness descriptions agree with [Takagi–Zucconi, §1.2, Propositions 1.2.1–1.2.2](https://doi.org/10.1017/nmj.2017.23), after twisting their normalized bundle by $\mathcal O(2)$.

The pencil $|\xi-A|$ resolves after the flop of $\Gamma$. Put $L=\xi-A$. The other host is

\[
M^+=\{z_0w_0+s w_1^2+t w_2^2=0\}
\subset\mathbf P_{\mathbf P^1_{[s:t]}}
(\mathcal O\oplus\mathcal O(1)^{\oplus3}),
\qquad [M^+]=2\eta-L.
\tag{8}
\]

Here $\eta$ is tautological and is the marked transform of $\xi$. The displayed equation shows that the total threefold is smooth, while its quadric-surface fibration has two singular fibers. Its nef cone is $\langle\eta,L\rangle$, and $\eta^3=5$, $\eta^2L=2$, $L^2=0$. This model and its small contraction are also [Xie, §3, Proposition 3.3](https://arxiv.org/html/2108.03186#S3). Xie's Lemma 3.2 realizes $M_0$ as a codimension-three linear section of $\operatorname{Gr}(2,5)$; moving the linear section smooths it to $V_5$.

On $\Gamma\times B$, the equations (2) restrict to a line and a conic on $B$. They meet at two transverse points. Thus the host flop induces exactly two ordinary curve flops on $S$, and the flopped source is

\[
S^+=(\eta+B)\cap(\eta+2B)\subset M^+\times B.
\tag{9}
\]

## Small face on the original host

The classes $\xi,A,B$ are nef. Their three dual exceptional curve rays establish

\[
\operatorname{Nef}(S)=\langle\xi,A,B\rangle_{\geq0}.
\tag{10}
\]

For the determinant facet $\langle A,B\rangle$, the rank-zero count is

\[
4\cdot9+9\cdot2-2\cdot4\cdot2=38.
\tag{11}
\]

General tensor coefficients are transverse to the rank strata, so the target is a 38-node bicubic with the usual incidence small resolution. The opposite resolution is the phase

\[
C=Z(\mathcal O_{\mathbf P_B(E_B)}(1)\boxtimes E)
\subset\mathbf P_B(E_B)\times A.
\tag{12}
\]

This phase is the open boundary of the present exploration; its later flop graph is not classified here.

For $\langle\xi,A\rangle$, forget $B$. A linear equation and a conic in $B$ give a degree-two Stein cover of $M$, branched in $|4\xi|$. The three coefficients of the linear equation vanish at $\xi^3=5$ points, yielding five exceptional conics. After blowing up those five points on the host, write $l$ for the pullback of $\xi$ and $c=l-\sum E_i$. The remaining exceptional lines have count

\[
\int(l^3+3l^2c+6lc^2+4c^3)=5+15+30=50,
\tag{13}
\]

since $l^3=l^2c=lc^2=5$ and $c^3=0$. This is the top Chern class of $\operatorname{Sym}^2K^*\otimes\mathcal O(l)$ for the kernel of the normalized linear equation. All 55 fibers are disjoint $(-1,-1)$ curves, with the standard binary-quadratic node model. The line and conic degrees are one and two against $B$, but their numerical span has rank one. Perturbing the branch gives the smooth $Q$ in the table and the Hodge calculation $46+55-1=100$.

For $\langle\xi,B\rangle$, the map induced from $M\to M_0$ contracts exactly the two curves above $\Gamma$. The line and conic equations have independent derivatives in the $B$ directions at their intersection, so the image is locally the host node. Moving the linear-section host $M_0$ to $V_5$ and extending the two sections yields the smooth complete intersection in the table. Extension follows from the vanishing of higher cohomology of $H$ on these del Pezzo hosts. This is a two-node, rank-one transition, so its Hodge pair is $(2,47)$.

Finally, the edge $\xi$ is big: its cube on $S$ is ten. Its Stein contraction is the composition of the 55-node double-cover contraction with the two-node host contraction. The 55 exceptional fibers avoid $\Gamma$ by generality; the branch is nonzero at the host node. The resulting double cover of $M_0$ therefore has precisely $55+2=57$ ordinary nodes. All exceptional loci are curves. The two numerical rays are independent, so this is a small contraction of relative Picard rank two. Smoothing the host and branch gives (3), with $h^{2,1}=46+57-2=101$. The other two nef edges, $A$ and $B$, have cube zero. Thus (10) has no unlisted small face.

## The 83-node wall

The nef cone of $S^+$ is

\[
\operatorname{Nef}(S^+)=\langle\eta,L,B\rangle_{\geq0}.
\tag{14}
\]

The facets $\langle\eta,L\rangle$ and $\langle\eta,B\rangle$ are again the 55-node and two-node contractions. The new facet $\langle L,B\rangle$ projects to $Z=\mathbf P^1\times B$. Each fiber is the intersection of a quadric surface in $\mathbf P^3$ with two hyperplanes, so the Stein cover has degree two.

Put $V=\mathcal O_Z\oplus\mathcal O_Z(L)^{\oplus3}$. The two hyperplanes are a map $\mathcal O(-B)\oplus\mathcal O(-2B)\to V$. Its rank-one locus has class

\[
c_3\bigl(V-\mathcal O(-B)-\mathcal O(-2B)\bigr)=21LB^2.
\tag{15}
\]

At these 21 points, the common plane cuts the quadric in a smooth conic. There are no rank-zero points.

When the two hyperplanes are independent, their intersection is a line; a positive-dimensional fiber occurs exactly when that line is contained in the quadric. On $G=\operatorname{Gr}_Z(2,V)$, with rank-two quotient bundle $U$, the line incidence is the zero scheme of

\[
U(B)\oplus U(2B)\oplus\operatorname{Sym}^2U(-L).
\tag{16}
\]

For Chern roots $a,b$ of $U$, its top Chern polynomial is

\[
(a+B)(b+B)(a+2B)(b+2B)(2a-L)(a+b-L)(2b-L).
\tag{17}
\]

The $B^2$ coefficient at $L=0$ is $8s_{(4,1)}+36s_{(3,2)}$, whose Grassmann pushforward is $36c_1(V)=108L$. The coefficient of $LB^2$ is $-4s_{(4)}-30s_{(3,1)}-46s_{(2,2)}$, whose pushforward is $-46$. Hence (17) integrates to $108-46=62$.

The 62 lines and 21 conics avoid the two singular quadric fibers: fixing one of their base points reduces the incidence dimension below zero for general equations. At a line, elimination of the hyperplanes leaves a binary quadratic whose three coefficients vanish transversely. At a conic, eliminate the nonzero hyperplane; the remaining hyperplane restricts to a binary quadratic on the smooth conic, and rank-drop transversality again makes its three coefficients independent. Both cases give normal bundle $\mathcal O(-1)^2$ and an ordinary node in the Stein target. The rank alternatives above exhaust all positive-dimensional fibers, and no surface fiber occurs. Thus the new wall has exactly

\[
62+21=83
\tag{18}
\]

nodes. All exceptional curves have $L=B=0$, so their numerical rank is one; their degrees against $\eta$ are respectively one and two. These curves, the two reverse host-flop curves, and the 55 curves of the other facet supply the three dual inequalities proving (14).

The Stein double cover is flat and has trivial canonical class, so its branch has class $-2K_Z=(4,6)$. Varying the full branch system gives a projective smoothing, with Hodge pair $(3-1,46+83-1)=(2,128)$. This is the same connected smooth double-cover family already identified and closed in [schoen-forward-small-closure.md](schoen-forward-small-closure.md). That prior argument establishes full deformation completeness and absence of small contractions; consequently it also admits no initial projective flop. No reclassification of that endpoint is needed here.

The edge $\eta$ repeats the 57-node, rank-two contraction to the double cover of $M_0$. The edges $L,B$ are fiber-type, so the three facets and this edge exhaust the small faces of (14).

## Infinite marked chamber

The two double-cover walls on $S^+$ are actual self-flops: the deck involution exchanges the two local small resolutions of each binary-quadratic node. Their marked actions are

\[
\iota_B^*B=3\eta-B,\qquad
\iota_\eta^*\eta=5L+6B-\eta,
\tag{19}
\]

with the other two generators fixed in each case. The first equality is the norm calculation for the linear-and-conic intersection on $B$. For the second, with $\pi:\mathbf P_Z(V)\to Z$,

\[
f_*\eta
=\pi_*\bigl[\eta(2\eta-L)(\eta+B)(\eta+2B)\bigr]
=2c_1(V)+6B-L=5L+6B.
\tag{20}
\]

The norm identity is $\eta+\iota_\eta^*\eta=f^*f_*\eta$ away from codimension two and hence in the divisor group. In the quotient by $L$, the product of the two reflections has eigenvalues $8\pm3\sqrt7$ and infinite order. Because automorphisms permute the primitive extremal rays of the nef orthant, its powers give infinitely many marked chambers. They return the same abstract $S^+$ at these two walls; a diagram modulo abstract isomorphism must therefore be distinguished from the full marked chamber graph. This observation does not close the remaining wall leading to (12).

## Exact double-cover subclosure

For a smooth branch in $|4\xi|$ avoiding the contracted host curve, the cover $Q\to M$ has two disjoint inverse-image curves over $\Gamma$, both with normal bundle $\mathcal O(-1)^2$. The two contractions are numerically proportional, and

\[
\operatorname{Nef}(Q)=\langle\xi,A\rangle_{\geq0}.
\tag{21}
\]

Indeed, its Picard rank is two by the 55-node transition, so finite pullback identifies its real divisor space with that of $M$ and both preserves and reflects nefness. The $A$ boundary is the genus-one fibration obtained by double covering the $\mathbf P^1$ fibers with four branch points. The $\xi$ boundary contracts the two curves and smooths to $Y$.

Flopping both curves gives $Q^+\to M^+$, the double cover with the corresponding branch in $|4\eta|$. Its nef cone is $\langle\eta,L\rangle$ by the same finite-pullback argument. The $L$ boundary is a K3 fibration, because its fibers double cover quadric surfaces with branch of bidegree $(4,4)$. The $\eta$ boundary flops back to $Q$ and has the same two-node smoothing to $Y$. There are no other small walls. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013) exhausts these two abstract minimal models for a general fixed branch. Picard rank one makes every smooth deformation of $Y$ terminal under projective small contractions and flops.

Both covers have Hodge pair $(2,100)$, but they are not smoothly deformation equivalent. The cubic forms on their real divisor spaces are

\[
(a\xi+bA)^3=10a^3+18a^2b+6ab^2
=2a(5a^2+9ab+3b^2),
\tag{22}
\]

\[
(a\eta+bL)^3=10a^3+12a^2b
=2a^2(5a+6b).
\tag{23}
\]

The first has three distinct linear factors over $\mathbf C$; the second has a repeated factor. No invertible linear change of variables identifies them. Smooth deformation preserves the cubic cup-product form, proving that $\mathcal D(Q)\ne\mathcal D(Q^+)$.

The pullback $D$ of $H$ to $Y$ has $D^3=2H^3=10$. If $D$ were divisible by an integer $q>1$ in the free part of the Picard lattice, then $q^3$ would divide ten, which is impossible. Thus $D$ is primitive. An ordinary quintic has primitive cubic value five; preservation of the integral cubic form separates its deformation class from $\mathcal D(Y)$.

## Full deformation scope

The fixed host $M$ is rigid. To see this directly, let $W=\mathbf P_A(\mathcal O\oplus\mathcal O(1)^2)$ and write $M\in|\eta+A|$. The relative Euler sequence gives $H^1(T_W)=0$ and $h^0(T_W)=18$. The twist $T_W(-\eta-A)$ is acyclic: its relative Euler terms involve $\mathcal O_W(-\eta-A)$ and pullbacks of $\mathcal O_A(-1)\oplus\mathcal O_A(-2)^2$, and its base tangent term is fiberwise $\mathcal O_{\mathbf P^2}(-1)$. The normal space has dimension $h^0(\eta+A)-1=15-1=14$. The open orbit established in (6) makes the normal map from ambient vector fields surjective. Therefore $H^1(T_M)=0$ and $h^0(T_M)=18-14=4$.

The family (2) fills its full Calabi–Yau deformation space. Its two equation spaces have dimensions 21 and 42. Normal restriction subtracts one scalar from the first, and one scalar plus the three linear multiples of the first equation from the second, giving $h^0(N)=20+38=58$. The negative tangent-Koszul terms associated with a single equation are acyclic because either the host has a fiberwise $\mathcal O_{\mathbf P^1}(-1)$ factor or the $B$ factor is $\mathcal O(-1)$ or $\mathcal O(-2)$. The final term is $T_{M\times B}\otimes K_{M\times B}$, whose cohomology occurs only in degree four by Serre duality and the diagonal Hodge diamond. Hence $H^1(T_{M\times B}|_S)=0$ and $h^0(T_{M\times B}|_S)=4+8=12$. The polynomial Kodaira–Spencer map is surjective of rank $58-12=46$. Full local completeness of (9) follows by full-germ persistence of the two-curve Calabi–Yau flop, as recorded in [birational-deformation-transport.md](birational-deformation-transport.md).

For $Q$, cyclic-cover deformation theory gives an anti-invariant contribution

\[
H^1(T_M\otimes K_M)\cong H^2(\Omega_M^1)^*=0.
\tag{24}
\]

The invariant contribution is the deformation of the branch pair; since $H^1(T_M)=0$, branch sections generate it. This is the decomposition in [Cynk–van Straten, Propositions 2.1–2.2](https://arxiv.org/pdf/math/0303329). The projective-bundle Hilbert calculation gives $h^0(4\xi)=105$, so the branch Kodaira–Spencer rank is $105-1-4=100$. Thus the double-cover family is locally complete. The family of its two-curve flops is full at $Q^+$ by the same Calabi–Yau flop-germ theorem; no identification of the two global deformation-class labels is inferred from that local germ correspondence.

Apply [birational-deformation-transport.md](birational-deformation-transport.md), equations (1)–(2), to this full family and its two enumerated models. Every birational class and small-smoothing class available anywhere in $\mathcal D(Q)$ or $\mathcal D(Q^+)$ is already visible on a sufficiently general cover. The two-node target has a unique smooth projective smoothing class by [small-smoothing-class.md](small-smoothing-class.md). The explicit smoothing of the nodal del Pezzo host and its branch identifies that class with (3). This proves the exact whole-class closure (4), including arbitrary deformation and flop interleavings.

## Remaining boundary

The rank-three source result is deliberately scoped. The determinant flop (12) is an actual reached model with stable-bundle geometry on $\operatorname{Bl}_p\mathbf P^3\times\mathbf P^2$. Its later flop graph, and the complete closure of the $(2,47)$ endpoint, have not been settled in this note. The new results are the explicit host-flop mechanism, the 83-node wall, the 57-node rank-two face, and the exact subclosure (4). The closed $(2,128)$ endpoint and the bicubic endpoint retain their previously established deformation-class meanings. None of these calculations bounds the entire Schoen closure with arbitrary interspersed flops.
