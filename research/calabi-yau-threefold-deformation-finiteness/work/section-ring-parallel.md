# Parallel continuation and its present obstruction

## Result

There is an exact central parallel Kustin–Miller presentation whose regular hyperplane section is
\[
K_{7,8}=\partial C_4(7)\#\partial C_4(8).
\]
It uses the degree-five and degree-six cyclic centers in the same one-variable extension of the degree-21 ring. Thus central unprojection compatibility does not obstruct this next connected sum. However, neither exclusive-edge insertion center in the opposite block lifts along the Huneke–Ulrich path used for the degree-26 smoothing in [section-ring-continuation.md](section-ring-continuation.md). A divisibility obstruction occurs at order two and survives finite ramification and moving center equations.

A relative Hom lemma isolates the remaining positive problem: once a suitable simultaneous deformation of the two Gorenstein centers exists, their unprojection maps can be corrected compatibly without changing their central values. The missing construction is therefore a new simultaneous base-and-center deformation. No smoothing of \(K_{7,8}\), iteration for arbitrary connected sums, or general nonsmoothability is proved here.

## Exact central presentation

Use the coordinates of [section-ring-hu.md](section-ring-hu.md), with cyclic orders
\[
(a,b,c,d,u,v),\qquad(a,b,c,d,r,q,p)
\]
and common removed facet \(abcd\). Set \(A=ac\), \(B=bd\), and
\[
\begin{split}
R_0&=\mathbf C[K_{6,7}][z],\\
I_{K_{6,7}}&=((u,v)(p,q,r),Au,Bv,Bp,Ar,Aq,Bq,adq,bpr,cpr,AB).
\end{split}
\tag{1}
\]
All coordinates, including the single shared auxiliary \(z\), have degree one. The ring \(R_0\) is Gorenstein of dimension five and \(a\)-invariant \(-1\).

The two centers and their degree-one Hom generators are
\[
\begin{aligned}
J_1&=(p,q,r,ac,ad,bd,zb,zc),\\
&\phi_1(zb)=uvb,\qquad\phi_1(zc)=uvc,\\[2mm]
J_2&=(u,v,ac,ad,ar,bd,br,cr,zb,zc,zd),\\
&\phi_2(zb)=pqb,\qquad\phi_2(zc)=pqc,\qquad\phi_2(zd)=pqd.
\end{aligned}
\tag{2}
\]
Each map is zero on the other displayed generators. These are the cyclic edge-unprojection maps already justified in [section-ring-unprojection.md](section-ring-unprojection.md), after rotating the two block orders. The quotients are respectively the cycle rings
\[
(z,a,b,c,d)[u,v],\qquad(z,a,b,c,d,r)[p,q].
\]
Thus they are four-dimensional Gorenstein rings with \(a\)-invariant \(-2\), degrees five and six, and Hilbert numerators \(1+3s+s^2\) and \(1+4s+s^2\).

The cross-image conditions hold exactly:
\[
\phi_1(J_1)\subset(u,v)\subset J_2,\qquad
\phi_2(J_2)\subset(p,q)\subset J_1.
\tag{3}
\]
Both compositions vanish, because the receiving map kills those exclusive variables. Moreover,
\[
R_0/(J_1+J_2)
=\mathbf C[a,b,c,d,z]/(ac,ad,bd,zb,zc,zd)
\tag{4}
\]
is the ring of the path \(z-a-b-c-d\), of dimension two. The sum of the centers therefore has codimension three in \(R_0\).

The precise general input is [Neves–Papadakis, §2, Proposition 2.1 and Theorem 2.3](https://arxiv.org/pdf/0903.1335). For height-one Gorenstein centers with Hom generators \(\phi_i\), their hypothesis is
\[
(\phi_i+C_{ij}\iota)(J_i)\subset J_j,
\qquad\operatorname{codim}(J_i+J_j)\ge2.
\]
They produce symmetric composition coefficients \(A_{ij}\) and the cross-equations
\[
(T_i+C_{ij})(T_j+C_{ji})=A_{ij}.
\tag{5}
\]
Here \(C_{12}=C_{21}=A_{12}=0\), so the resulting Gorenstein ring is exactly
\[
P_0=
\frac{R_0[T_1,T_2]}
{(T_1f-\phi_1(f),\ T_2g-\phi_2(g),\ T_1T_2:
f\in J_1,\ g\in J_2)}.
\tag{6}
\]

One can also check the second Hom extension directly. In the first unprojection \(S_1\), its center is \((J_2,T_1)\). The map \(\phi_2\) kills \(\phi_1(J_1)\), and its image is annihilated by \(T_1\), since \(T_1p=T_1q=0\). It therefore extends by \(\Phi_2(T_1)=0\). This extension is not a multiple of inclusion: reducing a hypothetical equation \(gzb=pqb\) modulo \(T_1\) would equate a multiple of \(z\) with the surviving monomial \(pqb\) in \(R_0/(uvb,uvc)\). Graded Gorenstein duality then makes its nonzero degree-one class the required Hom generator.

Setting \(z=0\) in (6) gives the connected sum with cyclic orders
\[
(a,b,c,d,u,T_1,v),\qquad(a,b,c,d,r,q,T_2,p).
\tag{7}
\]
The new cross-equation \(T_1T_2=0\) is exactly the missing edge between the two blocks; the other equations are the cyclic insertion relations. This identifies the full ideal, rather than merely its Hilbert series. In particular
\[
P_0/(z)=\mathbf C[K_{7,8}].
\]
The right side has dimension four, so \(z\) is regular in the five-dimensional Cohen–Macaulay ring \(P_0\). Iterating the unprojection Hilbert formula gives
\[
H_{P_0}(s)=
\frac{1+7s+16s^2+7s^3+s^4}{(1-s)^5}.
\tag{8}
\]
The central threefold consequently has degree \(32\) and eleven degree-one sections. A smooth Calabi–Yau fiber with this Hilbert series would have \(c_2H=12\cdot11-2\cdot32=68\); such a fiber is not constructed here.

## Relative Hom correction

The following elementary lemma separates the deformation of the centers from the correction of an already lifted Hom map.

Let \(A\) be a discrete valuation ring with uniformizer \(t\). Let \(R\) be a flat standard graded \(A\)-algebra, and let \(J_1,J_2\) have flat Gorenstein quotients \(D_i=R/J_i\). Assume that \(D_2\) is Cohen–Macaulay, its generic fiber is a domain, and
\[
K=(J_1+J_2)/J_2\subset D_2
\quad\text{has grade at least two}.
\tag{9}
\]
For every degree-one map \(\phi:J_1\to R\), there is \(L\in(D_2)_1\) such that
\[
\phi(f)\bmod J_2=L(f\bmod J_2).
\tag{10}
\]
Subtracting a lift of \(L\) times inclusion therefore makes \(\phi(J_1)\subset J_2\).

Indeed, flatness and the generic-domain hypothesis imply that the total ring \(D_2\) is a domain. Choose \(a\in J_1\) with nonzero image in \(D_2\). For \(f\in J_1\cap J_2\), linearity gives \(a\phi(f)=f\phi(a)\), so \(\phi(f)=0\) in \(D_2\). The map thus descends to \(K\to D_2\). The grade assumption and
\[
0\longrightarrow K\longrightarrow D_2\longrightarrow D_2/K\longrightarrow0
\]
give \(\operatorname{Hom}_{D_2}(K,D_2)=D_2\), proving (10).

Suppose the central map already satisfies \(\phi_0(J_{1,0})\subset J_{2,0}\), and \(K_0\) contains a nonzerodivisor in \(D_{2,0}\). Reducing (10) gives \(L_0K_0=0\), hence \(L_0=0\). We may write \(L=tM\), lift \(M\) to \(R_1\), and correct by \(tM\iota\). The correction preserves the exact central map. A central grade-at-least-two condition suffices for both requirements in the flat Cohen–Macaulay setting, by the regular-sequence criterion and prime avoidance.

For (2), equation (4) gives the required codimension two **inside either center**, equivalently codimension three in the base. Codimension two only in the base would not suffice for this Hartogs argument. Applied in both directions, the lemma supplies the cross-image conditions for the parallel theorem whenever both center deformations, the relative Hom lifts, and the stated Cohen–Macaulay/domain hypotheses have been established. The theorem then supplies the relative coefficient \(A_{12}\). It need not remain zero: retaining \(T_1T_2=0\) on a generic fiber where both variables survive would prevent that fiber from being integral.

## Obstruction along the existing path

The normalized Huneke–Ulrich family underlying the completed degree-26 construction contains the relations
\[
\begin{aligned}
qv+t^2bp+O(t^3)&=0,& -qu+t^2cr+O(t^3)&=0,\\
ru+tbd+O(t^3)&=0,& pv-tac+O(t^3)&=0.
\end{aligned}
\tag{11}
\]
Its recorded high-order perturbations preserve these terms. The equations also hold after its first unprojection.

Consider a flat formal quotient \(D\) intended to deform the canonical insertion center for an edge of the opposite block \((a,b,c,d,r,q,p)\). Its central equations kill \(u,v\), and also \(T_1\) after the first unprojection. Permit all these linear equations, as well as every higher center equation, to move. At order one, the last two relations of (11) require \(ac\) to be divisible by \(p\), and \(bd\) by \(r\), in the central monomial center ring. Hence both monomials must vanish there. The insertion endpoints are free cone variables, so neither endpoint can belong to \(\{a,b,c,d\}\). Only the edges \((q,p)\) and \((r,q)\) remain.

For the edge \((q,p)\), the central ideal is \(J_2\) in (2). Its variable \(q\) is a free polynomial variable and is a nonzerodivisor. Since \(v\in tD\), the first equation of (11), reduced successively modulo \(t^2\) and \(t^3\), forces
\[
v\in t^2D,\qquad q_0v_{2,0}=-b_0p_0\quad\text{in }D/tD.
\tag{12}
\]
This is impossible modulo \(q_0\): the monomial \(bp\) survives because \(p\) is a free cone variable and \(b\) is a polygon vertex.

For the edge \((r,q)\), the central ideal is
\[
(u,v,pb,pc,pd,ac,ad,bd,za,zb,zc).
\tag{13}
\]
Its cycle is \((z,p,a,b,c,d)\), with free cone variables \(r,q\). The second equation of (11) similarly forces \(u\in t^2D\) and then \(q_0u_{2,0}=c_0r_0\), impossible modulo \(q_0\).

Under any finite ramification \(t=\epsilon(s)s^k\), with \(\epsilon(0)\ne0\), regularity of \(q_0\) successively kills every lower coefficient up to order \(2k\). The same contradiction appears at order \(2k\), multiplied by \(\epsilon(0)^2\). Moving the linears, adding free auxiliary coordinates, or moving the equation involving \(T_1\) does not alter this argument: it uses the images of the original coordinates in the flat quotient itself.

Consequently the current path cannot carry either of these exclusive-edge centers, even after ramification. Adding only higher-order perturbations cannot repair it. The first-order exclusion of the other insertion edges above was stated for the unramified parameter; no separate ramified exclusion of those edges is claimed here. This excludes the specified continuation and requires a change to the low-order seed or to the format; it does not exclude a different deformation of \(K_{7,8}\).

## Restriction from the nodal geometry

There is a separate geometric constraint on reusing the completed one-center smoothness argument. Suppose a normal projective base has only transverse threefold nodes along a smooth projective curve, its first center has the local model (14) there, and two smooth integral centers satisfy the parallel hypotheses with positive Hom degrees. Then those centers must be disjoint.

At a smooth point of the base, a divisor center is Cartier. If its local ideal is \((f)\), a Hom generator modulo inclusion sends \(f\) to a unit. Adding a multiple of inclusion cannot make this value lie in the ideal of another center through the point. Thus a compatible intersection is confined to the non-Cartier locus, hence to the singular curve.

At a point of that curve the completed model is
\[
R=\mathbf C[[\alpha,\beta,x,y,w]]/(\alpha x+\beta y),
\qquad J_1=(x,y).
\tag{14}
\]
A local Hom generator sends \((x,y)\mapsto(-\beta,\alpha)\). Up to units and a multiple of inclusion, its image is the opposite ruling ideal \((\alpha,\beta)\), after an invertible local coordinate change. A height-one prime containing that image must equal it. The reverse generator sends \((\alpha,\beta)\mapsto(-y,x)\), so the composition is a unit multiple of inclusion. Accordingly the parallel coefficient \(A_{12}\) is a unit at every such intersection point, and the intersection locally contains the whole singular-curve germ.

A nonempty intersection would therefore contain a complete curve component on which \(A_{12}\) never vanishes. But \(A_{12}\) is a section of the positive-degree line bundle \(\mathcal O(d_1+d_2)\). Such a section cannot be nowhere zero on a complete curve. This proves the assertion. It is a derived consequence of the parallel hypotheses and (14), not a separate claim made by the source theorem.

The generic base of the degree-26 construction has precisely this nodal geometry. An intersecting second positive-degree center would therefore require a more special base, with worse points at zeros of \(A_{12}\), or a different geometric construction. Disjoint generic centers remain possible. In particular, the central intersection (4) does not exclude them: flatness of the individual centers does not force their intersection to remain flat.

There is also a narrower fixed-linear restriction. In the general one-center format of [section-ring-continuation.md](section-ring-continuation.md), after unprojection the locus \(p=q=r=0\) has projective dimension at most two: it consists of the residual plane, at most one-dimensional fibers over the singular curve, and the unprojection vertex. It cannot contain a three-dimensional next center with those same fixed linear equations. This restriction concerns that general format and those fixed linears only.

## Scope

The exact central construction (1)–(8), the relative correction lemma, and the ramification-stable obstruction (11)–(13) are the completed results of this batch. No new large computation was performed. The supporting derivations are retained in `temp/section-ring/iteration-formal.txt`, `iteration-algebra.txt`, and `iteration-literature.txt`.

What remains is an actual simultaneous deformation of the degree-five and degree-six centers in a suitable base, followed by a proof that the resulting parallel unprojection has a smooth Calabi–Yau hyperplane section. The present positive degree-26 example and the present path obstruction do not settle that question, and do not establish an unbounded family.

For the original many-block target, [section-ring-block.md](section-ring-block.md) supplies an exact seven-step algebraic attachment preserving the prospective Chern intersection. The [Fano extension bound](section-ring-extension-bound.md) and the stronger [primitive Picard-rank-one nonextendability result](rank-one-nonextendability.md) separately restrict which fourfold-extension mechanisms could smooth that sequence.
