# Projective ordinary-triple transition from a toric prism

Status: complete construction, pending independent review. Batch 26, 2026-10-16. This completes the two specific gaps in [toric-prism-ordinary-triple-candidate.md](toric-prism-ordinary-triple-candidate.md): a projective global fan is now given by an exact rational certificate, and all three local charts of the special member are checked below. The original candidate is retained as the historical statement of the gap. No unbounded family of reflexive polytopes or Calabi–Yau threefolds is asserted.

## Result

There is a smooth projective strict Calabi–Yau threefold $X_0$ and a projective small contraction

\[
f_0:X_0\longrightarrow Y_0
\]

with exactly one singular point on $Y_0$, analytically equivalent to

\[
uv=zt(z+t).
\tag{1}
\]

Its exceptional fiber is a chain of two rational curves whose homology classes are globally independent. The target admits a projective smoothing $Y_0\rightsquigarrow X'$. The Hodge pairs are

\[
\boxed{(h^{1,1},h^{2,1})(X_0)=(95,3),\qquad
(h^{1,1},h^{2,1})(X')=(93,4).}
\tag{2}
\]

Thus the Hodge sum decreases by one in an actual one-point transition. In particular, the coefficient two in the node-free weighted inequality of [cdv-terminal-nonnodal-budget.md](cdv-terminal-nonnodal-budget.md) is globally sharp: this example has $r=2$ and $g=1$.

The source also has a smooth deformation whose projective small contraction has exactly three nodes with exceptional classes $\alpha,\beta,\alpha+\beta$. This is an actual three-node circuit. Its full-support relation is used below to establish smoothing of the one-point target; the existence of a formal local relation alone is not the argument.

## Global fan

Use the reflexive polytope $\Delta\subset N_{\mathbf R}$, $N=\mathbf Z^4$, in the candidate note:

\[
h\le1,\quad-h\le1,\quad h-a\le1,\quad a\le1,
\quad h-b\le1,\quad h-c\le1,\quad b+c\le1.
\tag{3}
\]

The prism facet $F=\{h=1\}$ has vertices

\[
A_i=(0,p_i,1),\qquad B_i=(1,p_i,1),\qquad
(p_0,p_1,p_2)=((0,0),(1,0),(0,1)).
\]

The [coherent fan proof](toric-prism-coherent-fan.md), [exact fan script](prism-ordinary-triple-fan.sage), and [retained certificate](prism-ordinary-triple-fan-certificate.json) specify two complete projective fans $\Sigma_V\to\Sigma_W$ refining the face fan of $\Delta$. Both use all 119 boundary lattice rays. The certificate includes every maximal cone, all rational height data, exact global support inequalities, and the containment of every refined cone in a cone of the partial fan. The resulting projective toric morphism is denoted

\[
\pi:V\longrightarrow W.
\]

The properties needed here, proved by that certificate, are as follows.

* The cone over $F$ is not subdivided in $\Sigma_W$. Its fixed point is $P\in W$.
* Every cone of $\Sigma_W$ of dimension at most three is regular except the three cones over the square faces of $F$.
* The only nonsimplicial maximal cones of $\Sigma_W$ are the prism cone and three pyramids on those square faces. Every maximal cone other than the prism lies in an original facet different from $F$.
* The fan $\Sigma_V$ is simplicial and regular in dimensions at most three. Its only nonregular maximal cones are three cones of determinant two, all outside $F$.
* Over $F$, the maximal cones of $\Sigma_V$ are the unimodular cones over

\[
T_1=A_0A_1A_2B_0,\qquad
T_2=A_1A_2B_0B_1,\qquad
T_3=A_2B_0B_1B_2.
\tag{4}
\]

The complete cone counts in dimensions one through four are $(119,705,1170,584)$ for $W$ and $(119,708,1178,589)$ for $V$. In $V$, 586 maximal cones are unimodular and three have determinant two. These counts concern new fan computations; the earlier lattice and Hodge enumeration was not rerun.

All rays lie on original facets at lattice height one. Consequently both toric refinements are crepant, $-K_W$ and $-K_V$ are Cartier and globally generated, and the anticanonical sections are the eight monomials listed in the candidate note. The morphism $\pi$ has no exceptional divisor because the two fans have the same rays. Possible exceptional surfaces lie above the three toric singular curves or above the exceptional fixed points just listed.

## Local equation

The affine chart of $W$ at $P$ is

\[
U_P=\operatorname{Spec}\mathbf C[u,v,z,t,w]/(uv-ztw).
\tag{5}
\]

The five characters are $u=(1,0,0,0)$, $v=(-1,0,0,1)$, $z=(0,1,0,0)$, $t=(0,0,1,0)$, and $w=(0,-1,-1,1)$. The anticanonical sections restrict to

\[
G_s=s+A u+B v+C z+D t+E w+F_1uv+F_2(uv)^2.
\tag{6}
\]

Choose the coefficients generally, with $CDE\ne0$ and with every coefficient corresponding to an original facet other than $F$ nonzero. The special target is $Y_0=\{G_0=0\}\subset W$.

Eliminating $w$ using $E\ne0$ gives the hypersurface equation

\[
Euv+zt\bigl(Au+Bv+Cz+Dt+F_1uv+F_2(uv)^2\bigr)=0.
\tag{7}
\]

The quadratic part in $(u,v)$ is nondegenerate. The critical $(u,v)$ are both divisible by $zt$, since their equations have invertible linear part and nonconstant terms divisible by $zt$. The holomorphic Morse lemma with parameters therefore puts (7) in the form

\[
UV+zt\bigl(Cz+Dt+ztH(z,t)\bigr)=0.
\tag{8}
\]

The three plane branches are smooth and have distinct tangent directions. They can be straightened simultaneously: write the third branch as $za(z,t)+tb(z,t)$ with $a,b$ units, and replace $(z,t)$ by $(za,tb)$. Absorbing the resulting unit into $U$ gives (1). In particular, its exceptional component count and Milnor number are $(n,\mu)=(2,4)$.

## Smoothness on the full exceptional fiber

The following charts come from the dual bases of the precise three tetrahedra (4). They cover all of $\pi^{-1}(U_P)$, not just a neighborhood of one intersection point.

On the chart for $T_1$, use coordinates $(u,z,t,x)$ with

\[
w=ux,\qquad v=ztx.
\]

The pulled-back equation is

\[
Au+Bztx+Cz+Dt+Eux+F_1uztx+F_2(uztx)^2=0.
\tag{9}
\]

The fiber over $P$ is $u=z=t=0$, with $x$ arbitrary. Along it the derivatives with respect to $z$ and $t$ are $C$ and $D$, so the special member is smooth there.

On the chart for $T_2$, use coordinates $(\lambda,t,w,\eta)$ with

\[
v=t\lambda,\qquad u=w\eta,\qquad z=\lambda\eta.
\]

The equation becomes

\[
Aw\eta+Bt\lambda+C\lambda\eta+Dt+Ew
+F_1wt\lambda\eta+F_2(wt\lambda\eta)^2=0.
\tag{10}
\]

The fiber is $t=w=0$, $\lambda\eta=0$. The four derivatives, ordered as $(t,w,\lambda,\eta)$, restrict to

\[
(D+B\lambda,\ E+A\eta,\ C\eta,\ C\lambda).
\tag{11}
\]

They cannot all vanish: if either $\lambda$ or $\eta$ is nonzero, one of the last two entries is nonzero; at their common origin the first two entries are $D,E$. Thus the special member is smooth along both affine components and their intersection.

On the chart for $T_3$, use coordinates $(z,v,\theta,w)$ with

\[
t=v\theta,\qquad u=z\theta w.
\]

The equation is

\[
Az\theta w+Bv+Cz+Dv\theta+Ew
+F_1z\theta wv+F_2(z\theta wv)^2=0.
\tag{12}
\]

The fiber is $z=v=w=0$, with $\theta$ arbitrary. The $z,w$ derivatives are $C,E$. This proves smoothness on the remaining end chart. The two affine axes in (10), completed by (9) and (12), form a chain of two $\mathbf P^1$s.

## Global smoothness and contraction

The subsystem $s=0$ of the anticanonical system on $W$ has base locus exactly $P$. Indeed it removes the single monomial associated with the dual vertex of $F$. On any other orbit, its anticanonical dual face contains another vertex, whose section is nonzero on that orbit. The cone over $F$ was left intact, so no other orbit maps to its fixed point. Pulling back to $V$, the base locus is exactly $\pi^{-1}(P)$.

The only singularities of $V$ are its three nonregular fixed points. Each lies over an original facet different from $F$. At such a point the monomial for that facet vertex is nonzero, and its coefficient was chosen nonzero. Thus the special member avoids all singular points of $V$. Bertini applies away from $\pi^{-1}(P)$, while (9)–(12) prove smoothness along the entire base locus. Hence a general special member $X_0=\{\pi^*G_0=0\}$ is globally smooth.

For the target, every fixed point outside $P$ is similarly avoided. The only remaining ambient singular strata of $W$ are the three curves associated with the square faces of $F$. The restriction of $-K_W$ to each such toric curve has degree one: its dual edge joins the vertex for $F$ to one other polar vertex and has lattice length one. In the chart (5), these are the $z$-, $t$-, and $w$-axes. Equation (6) with $s=0$ meets each only at $P$, because $C,D,E$ are nonzero; the opposite toric endpoint has the nonzero other facet coefficient. Thus $Y_0$ is smooth away from $P$ by Bertini, and its only singularity is (1).

It follows that $f_0:X_0\to Y_0$ is a projective small resolution. Above $P$ its fiber is the two-curve chain. All other possible exceptional loci of $\pi$ either lie over avoided fixed points or over the three singular curves, which meet $Y_0$ only at $P$. No exceptional surface survives on $X_0$.

Adjunction gives $K_{X_0}\simeq\mathcal O_{X_0}$. The smooth locus of the anticanonical parameter space on $V$ contains $X_0$ and a general MPCP Calabi–Yau member. It is a nonempty open subset of an irreducible projective space, so the two are joined by a smooth projective deformation. In particular, $H^1(X_0,\mathcal O)=H^2(X_0,\mathcal O)=0$. This also justifies using the retained general-member Hodge computation for $X_0$.

## Global rank

Let $\alpha$ and $\beta$ be the two exceptional curves corresponding to the interior walls $A_1A_2B_0$ and $A_2B_0B_1$, respectively. The wall relations are

\[
A_0+B_1-A_1-B_0=0,
\qquad
A_1+B_2-A_2-B_1=0.
\tag{13}
\]

All adjacent cones are unimodular, so these are the toric divisor intersection vectors. In particular, the global toric divisors $D_{A_0}$ and $D_{B_2}$ restrict to divisors on the smooth threefold $X_0$ with

\[
\begin{array}{c|cc}
&\alpha&\beta\\\hline
D_{A_0}&1&0\\
D_{B_2}&0&1
\end{array}.
\tag{14}
\]

The ambient divisors are Cartier near $X_0$, since $X_0$ avoids the isolated quotient points of $V$. Thus (14) is a genuine global intersection computation. It proves independence in $H_2(X_0,\mathbf Q)$ and relative Picard rank $r=2$.

## Three-node deformation

For sufficiently small general $s\ne0$, the resolved member $X_s$ remains smooth. The target $Y_s$ meets the three singular axes of $W$ at

\[
z=-s/C,\qquad t=-s/D,\qquad w=-s/E,
\]

respectively. Each is an ordinary double point: the ambient singularity along the corresponding punctured axis is an ordinary node times a smooth curve, and (6) is transverse to that curve. All three occur in $U_P$ when $s$ is small. The degree-one restriction and the preceding global avoidance argument exclude further singular points.

Under the smooth identification of the resolved neighborhoods, the three exceptional classes are

\[
\begin{array}{c|c|c}
\text{axis}&\text{square relation}&\text{curve class}\\\hline
t&A_0+B_1-A_1-B_0&\alpha\\
w&A_1+B_2-A_2-B_1&\beta\\
z&A_0+B_2-A_2-B_0&\alpha+\beta
\end{array}.
\tag{15}
\]

For example, above the $z$-axis the middle chart has $t=w=0$ and $\lambda\eta=z$. Its general exceptional fiber specializes to the union of the two central components. The other two fibers specialize to the individual end components. Equivalently, their local classes follow by adding the wall relations. The resolved Milnor neighborhood has $H_2\simeq\mathbf Q^2$, and the restrictions of the two divisors in (14) form a dual basis, so these local equalities also hold in the global homology after inclusion.

Consequently the three classes have rank two and the full-support relation

\[
[C_z]-[C_t]-[C_w]=0.
\tag{16}
\]

The nodal target is a projective Calabi–Yau threefold with a smooth projective small resolution. The Friedman smoothing theorem, including unobstructedness, therefore gives a smoothing of every such $Y_s$. The exact criterion is recorded in [Rollenske–Thomas, Theorems 1.2–1.3](https://arxiv.org/pdf/0810.0141#page=2). In this application every node has nonzero coefficient in (16).

## Smoothing of the one-point target

For clarity, smoothability of $Y_0$ is established globally; it is not inferred just from the local ordinary-triple equation.

Choose a sufficiently large fixed power $L$ of an ample line bundle on $W$, giving compatible embeddings of the family $Y_s$ in one projective space. Choose the power so that $L|_{Y_s}$ is very ample with $H^1(Y_s,L)=0$ throughout a neighborhood of $s=0$. The singularities are rational, and the small resolutions are strict Calabi–Yau, so $H^1(Y_s,\mathcal O)=H^2(Y_s,\mathcal O)=0$ for all these fibers.

For each $s\ne0$, the chosen polarization extends over the nodal smoothing: the obstruction to extending a line bundle lies in $H^2(Y_s,\mathcal O)=0$. Its extension is ample near the central fiber. Vanishing of $H^1(Y_s,L)$ allows a basis of sections to extend, realizing the smoothing as an embedded deformation with the same Hilbert polynomial and ambient projective space.

Let $\mathcal H$ be that Hilbert scheme. It is of finite type and has finitely many irreducible components. The union $\mathcal H_{\mathrm{sm}}^{\mathrm{cl}}$ of components meeting the smooth-scheme locus is closed. The Hilbert points of every sufficiently small general $Y_s$, $s\ne0$, lie in this union by the preceding projective smoothing. Their limit $[Y_0]$ therefore lies in it too. Choose a component through $[Y_0]$ whose smooth-scheme locus is nonempty. A curve in that component through $[Y_0]$, with generic point in its smooth locus, gives a projective smoothing of $Y_0$ after normalization of the base curve.

The nearby smooth fibers are strict Calabi–Yau. One can check this locally on the Hilbert scheme: the Gorenstein locus is open around $Y_0$; its canonical section extends because $H^1(Y_0,\omega_{Y_0})=H^1(Y_0,\mathcal O)=0$, and remains nowhere zero after shrinking. The vanishings of $H^1$ and $H^2$ of the structure sheaf are open as well. Thus the curve can be chosen with smooth strict Calabi–Yau generic fiber. This completes the global smoothing argument.

## Hodge number and limitation

The retained lattice computation gives $l(\Delta)=120$, the sum of facet-interior counts $20$, and $l(\Delta^*)=8$. The polar has only its seven vertices and its origin as lattice points; in particular its proper faces have no interior lattice points. Both codimension-two correction sums vanish. [Batyrev, Corollary 4.5.1](https://arxiv.org/pdf/alg-geom/9310003#page=28) gives

\[
(h^{1,1},h^{2,1})(X_0)=(120-5-20,8-5)=(95,3).
\]

For the actual one-point transition, $n=2$, $\mu=4$, and $r=2$. The standard small-transition homology formula gives $g=(n+\mu)/2-r=1$, proving (2). The source Hodge sum $98$ decreases to $97$, while $h^{1,1}+2h^{2,1}=101$ is unchanged.

This realizes the positive-loss local type but does not give growing starting rank. There are finitely many four-dimensional reflexive polytopes up to lattice isomorphism; [Batyrev, Theorem 4.1.12](https://arxiv.org/pdf/alg-geom/9310003#page=20) already proves the required finiteness. Coefficient variation in this fixed anticanonical family preserves the smooth source Hodge numbers.

There is also a structural limitation stronger than fixed-polytope finiteness. Suppose an actual nodal contraction consists of $q$ disjoint local prism blocks of this kind and has no other nodes. It has $N=3q$ nodes, with one full-support relation on each disjoint block. Those $q$ relation vectors are linearly independent regardless of additional global identifications. Therefore

\[
r\le2q,\qquad g=3q-r\ge q,\qquad r\le2g.
\tag{17}
\]

Thus $h^{1,1}+2h^{2,1}$ is nondecreasing for these nodal transitions too. Along any chain made entirely of such transitions, smooth projective deformations and flops permitted between them, bounded terminal Hodge numbers bound the starting Picard rank exactly as in the node-free terminal-budget theorem. Replicating independent prism blocks cannot create unbounded rank with bounded terminal deformation dimension. A mechanism for the residual problem must create nodal span with fewer independent relations relative to its rank, rather than merely more copies of this three-node circuit.
