# The rounded section ring of the compact weighted decic

Research date: 2026-10-16. Status: new calculation of an entire section ring and an obstruction to coefficientwise integral selection, pending independent mathematical review. The compact target and its weighted presentation are those of [target-movable-volume-and-reflexive-selection.md](target-movable-volume-and-reflexive-selection.md).

## Result

Let \(Z\) be the actual compact target with Hodge numbers \((18,21)\), and let \(Y\) be its birational weighted-decic presentation from the preceding note. Write \(D=\mathcal O_Y(1)\), represented by the effective Weil divisor \(r=0\). Thus \(D\) is an integral Weil divisor, \(2D\) is Cartier, and \(D^3=1\).

There is a smooth projective Calabi–Yau flop model \(W\) of \(Z\), with a crepant morphism \(g:W\to Y\), on which the projection \([r:q:p]\) is a morphism \(f:W\to\mathbf P^2\). Set \(P=g^*D\) and \(A=\lfloor P\rfloor\). On this model \(A=f^*L_r\), where \(L_r\) is the line \(r=0\), and

\[
\boxed{
\bigoplus_{m\ge0}H^0(W,mA)=\mathbf C[r,q,p],
\qquad
\kappa(A)=2,
\qquad
\operatorname{vol}(A)=0.
}
\tag{1}
\]

The degree-one identification in (1) uses the three natural sections of \(D\), lifted to \(A\). In particular, every integral divisor \(M\) on this resolution satisfying the actual coefficientwise inequality \(M\le P\) is non-big. The same conclusion holds after passing to any higher smooth resolution.

This computes the failure in every degree. The degree-two generator of the reflexive section ring, although essential for the positive rational volume, is lost when one first rounds \(P\) and then takes its powers. Consequently the existing first-system selection criterion cannot be repaired for this class merely by using higher systems while retaining the same coefficientwise domination by \(P\).

This is a statement about this rational class and its rounded divisors. It does not exclude an unrelated integral cube-one movable class on any birational model of \(Z\) or the compact source \(X\). The established bounds remain \(\mu_{\mathrm{mov}}(X),\mu_{\mathrm{mov}}(Z)\in\{1,2\}\); the pair \((2,1)\) is still unresolved.

## Weighted equation

The weighted coordinates have degrees \((1,1,1,2,5)\), in the order \((r,q,p,T,\theta)\). The same 26 coefficients of the compact target give

\[
Y:\quad
\theta^2
=\bigl(T^2\ell_5+TG_3+r^2qp\ell_6\bigr)^2
-4Tpq\bigl(T\ell_1+rp\ell_2\bigr)
       \bigl(T\ell_3+rq\ell_4\bigr).
\tag{2}
\]

Here each \(\ell_i\) is linear in \((r,q,p)\). The cubic \(G_3\) is supported on

\[
p^3,\ p^2q,\ p^2r,\ pq^2,\ pqr,\ pr^2,\ q^2r,\ qr^2.
\tag{3}
\]

The six linear forms and these eight cubic coefficients account for all 26 coefficients; in particular they are independent coefficient coordinates. We work on the common nonempty open set already used for the actual smooth toric target, and may intersect it with any further nonempty open set justified below.

Equation (2) contains the weight-two point

\[
o=[0:0:0:1:0]
\tag{4}
\]

and avoids the weight-five point. Its degree-one rational map is undefined precisely at \(o\). The decisive feature is the absence of a \(T^5\) term: after fixing a base direction \([r:q:p]\), the equation is quartic, rather than quintic, in \(T\).

## Generic fibre

On the base chart \(r\ne0\), put \(r=1\), and regard \(q,p\) as elements of \(K=\mathbf C(\mathbf P^2)\). The generic fibre has function field

\[
K(T,\theta),
\qquad
\theta^2=F_4(T),
\qquad
\deg_T F_4=4,
\tag{5}
\]

where the leading coefficient is \(\ell_5(1,q,p)^2\). For general allowed coefficients \(F_4\) has four distinct roots. This condition is nonempty: at the base point \([r:q:p]=[1:1:1]\), choose values

\[
\ell_1=\ell_3=\ell_5=\ell_6=1,
\qquad
\ell_2=\ell_4=G_3=0.
\tag{6}
\]

These values are available independently in (2). They give

\[
F_4(T)=(T^2+1)^2-4T^3,
\qquad
\operatorname{disc}(F_4)=-2816\ne0.
\tag{7}
\]

Thus squarefreeness defines a nonempty open condition in the original coefficient space. It can be imposed simultaneously with the previously specified conditions. The smooth completion \(C/K\) of (5) is geometrically integral of genus one, by the degree-two map to \(\mathbf P^1\) branched at four points. There are two distinct \(K\)-rational points at infinity, since the leading coefficient in (5) is a nonzero square.

In particular the general fibres cover \(W\), are connected, and have no nonconstant regular functions. No assertion that the first map of a general cube-one polarization must have this genus is used here.

## Exceptional coefficient

The two points at infinity determine exactly two exceptional divisors dominating the base of this particular projection. Their coefficients in \(P\) can be calculated locally.

On the index-two cover of the chart \(T=1\), the four coordinates \((r,q,p,\theta)\) have odd character. Blow up their common origin and write

\[
(r,q,p)=s(R,Q,P_0),\qquad \theta=s\Theta.
\tag{8}
\]

Here \([R:Q:P_0]\) is the base direction; \(P_0\) is a coordinate, distinct from the divisor \(P\). The deck involution acts by \(s\mapsto-s\) and fixes the remaining chart coordinates. Its quotient coordinate is \(t=s^2\). After removing the factor \(s^2\), the proper-transform equation is

\[
\begin{aligned}
\Theta^2
={}&\bigl(\ell_5+tG_3+t^2R^2QP_0\ell_6\bigr)^2\\
&-4tP_0Q
 \bigl(\ell_1+tRP_0\ell_2\bigr)
 \bigl(\ell_3+tRQ\ell_4\bigr),
\end{aligned}
\tag{9}
\]

with the forms evaluated at \((R,Q,P_0)\). At \(t=0\), this gives the two components

\[
E_+:\Theta=\ell_5,
\qquad
E_-:\Theta=-\ell_5.
\tag{10}
\]

Over the nonempty base open set \(\ell_5\ne0\), the two components are disjoint, the quotient proper transform is smooth, and each \(E_\pm\) maps isomorphically to the base. Indeed the derivative of (9) with respect to \(\Theta\) is nonzero there. All further resolution needed for the graph lies over a proper closed subset of the base, so it introduces no further exceptional divisor meeting the generic fibre.

On the chart \(R=1\), a local equation for \(2D\) is \(r^2=t\). Consequently

\[
\operatorname{coeff}_{E_+}(P)
=\operatorname{coeff}_{E_-}(P)
=\frac12.
\tag{11}
\]

Choose a smooth projective resolution of this graph, retaining its already smooth locus over the generic base point. The strict transform of \(r=0\) misses the generic fibre, and (11) lists all contributions to the restriction of \(P\) there. If \(c_\pm\) are its two points at infinity, then

\[
P|_C=\tfrac12(c_++c_-),
\qquad
A|_C=0.
\tag{12}
\]

In particular \(P\cdot C=1\), while the rounded integral divisor has degree zero on the covering genus-one curve. Any additional exceptional component of \(A\) is vertical over a proper closed subset of the base and is absent from (12).

## All section spaces

The natural sections \(r,q,p\) lift to \(A\). One way to see this directly is the valuative equality

\[
g_*\mathcal O_W(\lfloor g^*D\rfloor)=\mathcal O_Y(D):
\tag{13}
\]

the pullback of an effective \(\mathbf Q\)-Cartier divisor is effective, and taking its coefficientwise floor preserves the inequality for an integral principal divisor. Equivalently, the pullback base ideal of the three sections has effective fixed part, so \(A\ge f^*L_r\), where \(L_r\subset\mathbf P^2\) is the coordinate line \(r=0\).

Fix \(m\ge0\), and represent a section of \(mA\) as a rational function \(u\) satisfying \(\operatorname{div}(u)+mA\ge0\). On the generic fibre, (12) says that \(u\) is regular. Geometric integrality and properness of \(C\) therefore give

\[
u\in H^0(C,\mathcal O_C)=K=\mathbf C(\mathbf P^2).
\tag{14}
\]

Its possible poles on the base are now determined by nonexceptional vertical divisors. For every prime curve \(B\subset\mathbf P^2\), there is a divisor over \(B\) whose image in \(Y\) is a divisor: the generic fibre over \(B\) has points away from \(o\). Along such a divisor the coefficient of \(A\) is zero if \(B\ne L_r\); for \(B=L_r\), it is the multiplicity of the pullback of \(L_r\). Applying \(\operatorname{div}(u)+mA\ge0\) there gives

\[
\operatorname{div}_{\mathbf P^2}(u)+mL_r\ge0.
\tag{15}
\]

Conversely every function satisfying (15) pulls back to a section, because \(A\ge f^*L_r\). Thus, compatibly with multiplication,

\[
H^0(W,mA)=H^0(\mathbf P^2,\mathcal O(m)),
\qquad
h^0(W,mA)=\binom{m+2}{2}.
\tag{16}
\]

This proves (1). The same generic-fibre and pole calculation applies on a higher smooth resolution. The final certificate also gives a direct pushforward proof of this invariance.

## Failure of higher-system rounding

The two graded constructions are different:

\[
\begin{aligned}
R_{\mathrm{round}}
&=\bigoplus_{m\ge0}H^0(W,m\lfloor P\rfloor)
 =\mathbf C[r,q,p],\\
R_{\mathrm{ref}}
&=\bigoplus_{m\ge0}H^0(W,\lfloor mP\rfloor)
 =\mathbf C[r,q,p,T,\theta]/(\theta^2-F).
\end{aligned}
\tag{17}
\]

For the second equality, apply the valuative argument of (13) to \(mD\); the weighted hypersurface coordinate ring computes the reflexive sections in every nonnegative degree. The latter assertion also follows from the Cohen–Macaulay hypersurface ring, whose irrelevant local cohomology in degrees zero and one vanishes. Its Hilbert series and that of the rounded ring are

\[
\operatorname{Hilb}(R_{\mathrm{ref}},z)
=\frac{1-z^{10}}{(1-z)^3(1-z^2)(1-z^5)},
\qquad
\operatorname{Hilb}(R_{\mathrm{round}},z)
=\frac1{(1-z)^3}.
\tag{18}
\]

Already in degree two their dimensions are seven and six. The extra section is \(T\). Relative to the representative \(2D=(r^2=0)\), its section function is \(T/r^2\), with pole order one along each \(E_\pm\); it is a section of \(2P\), but not of \(2\lfloor P\rfloor\). In particular

\[
\operatorname{vol}(\lfloor2P\rfloor)=\operatorname{vol}(2P)=8,
\qquad
\operatorname{vol}(2\lfloor P\rfloor)=0.
\tag{19}
\]

Finally, if \(M\) is any integral divisor with \(M\le P\), coefficientwise integrality gives \(M\le A\). All its multiples therefore have at most the section growth in (16), so \(M\) is non-big. This also follows from its nonpositive intersection with the covering curve in (12): a big divisor has positive degree on a general member of a covering curve family, by writing a positive multiple as an ample divisor plus an effective divisor.

The obstruction applies to a fixed integral Weil representative and its pullback, and is invariant under changing that representative by an integral principal divisor. It does not rule out a different integral movable class, or a construction based on a different rational divisor or comparison. Thus it is a precise obstruction to this form of optimized transport, rather than a proof or disproof of optimized monotonicity for the full movable spectrum.

## Smooth Calabi–Yau realization

Here is a finite certificate that the preceding obstruction occurs on a smooth Calabi–Yau model itself. Use the lattice and original vertex numbering \(v_0,\ldots,v_{23}\) from the [compact source construction](compact-repair-movable-volume-two.md), and the target polytope \(Q_8\) and its 26 Newton points from the [target construction](target-movable-volume-and-reflexive-selection.md). In particular, \(Q_8\) has the 22 rays with indices other than 6 and 7.

In the character lattice set

\[
u_1=(0,1,0,0),\qquad
u_2=(1,0,1,-1),\qquad
u_3=(0,0,1,-1),
\tag{20}
\]

and form the two ordered vertex lists

\[
U=(0,u_1,u_2),
\qquad
S=(0,2u_1,2u_2,u_3).
\tag{21}
\]

The first is the character simplex of \(\mathbf P^2\). The vectors \(u_1,u_2,u_3\) generate the saturated rank-three sublattice perpendicular to \((0,0,1,1)\), and \(\operatorname{conv}(S)\) is the \(\mathcal O(2)\) polytope of \(B=\mathbf P(1,1,1,2)\). On the original Laurent torus the respective characters are

\[
\left(\frac qr,\frac pr,\frac{T}{r^2}\right)
=\left(y,\frac{xz}{w},\frac zw\right).
\tag{22}
\]

For \(0\le i\le3\), let \(K_i\) be the cone where the \(i\)-th member of \(S\) attains the minimum, and for \(0\le j\le2\) let \(L_j\) be the corresponding cone for \(U\). Every vertex of \(Q_8\cap K_i\cap L_j\) is an original ray vertex. The complete certificate is:

| \((i,j)\) | Original vertex indices | Nonsingular systems | Feasible systems |
| --- | --- | ---: | ---: |
| \((0,0)\) | \(0,1,3,5,8,9,11,12,14,15,18,20,21,23\) | 13104 | 1580 |
| \((0,1)\) | \(0,3,8,11,12,14,15,23\) | 13254 | 989 |
| \((0,2)\) | \(1,5,8,9,11,12,15,18\) | 13254 | 1205 |
| \((1,0)\) | \(0,3,8,11,12,14,15,23\) | 13526 | 998 |
| \((1,1)\) | \(0,2,3,4,8,10,11,12,13,14,15,16,17,23\) | 13388 | 1560 |
| \((1,2)\) | \(2,4,8,10,11,12,13,15\) | 13556 | 1187 |
| \((2,0)\) | \(1,5,8,9,11,12,15,18\) | 13494 | 1208 |
| \((2,1)\) | \(2,4,8,10,11,12,13,15\) | 13524 | 1183 |
| \((2,2)\) | \(1,2,4,5,8,9,10,11,12,13,15,18\) | 13356 | 1742 |
| \((3,0)\) | \(0,1,11,12,18,19,22,23\) | 14599 | 1275 |
| \((3,1)\) | \(0,4,11,12,19,22,23\) | 14641 | 1191 |
| \((3,2)\) | \(1,4,11,12,18,19,22\) | 14641 | 1334 |

Each row uses the 25 nonzero Newton points to write \(\langle m,n\rangle+1\ge0\), together with the three inequalities of \(K_i\) and the two inequalities of \(L_j\). Enumerate all \(\binom{30}{4}=27405\) choices of four equalities, solve the nonsingular systems by integer Cramer determinants, and keep solutions satisfying all 30 inequalities. The table gives the counts before deduplication and the exact list after deduplication. No nonintegral or additional vertex occurs.

Consequently the simultaneous fan refinement introduces no new ray. Adding the three convex support functions gives a projective refinement; a generic height perturbation on its existing rays gives a projective simplicial refinement. All boundary lattice points are already present, so this is an MPCP refinement. The same \(\Delta_8\)-regular Laurent polynomial defines a smooth Calabi–Yau hypersurface \(W\), by [Batyrev, Theorem 4.2.2 and Corollary 4.2.3](https://arxiv.org/pdf/alg-geom/9310003#page=21). It has morphisms to both \(B\) and \(\mathbf P^2\).

The morphism \(W\to B\) has generic degree two, because its saturated kernel is \(\mathbf Z(0,0,1,1)\) and the actual Laurent polynomial has nonzero layers in degrees \(-1,0,1\). Its Stein factor is exactly \(Y\): equation (2) is normal, finite over \(B\), and has the same function field as \(W\). Thus \(g:W\to Y\) is a genuine projective birational morphism. Both canonical sheaves are trivial. The divisor of the ratio of their volume forms is exceptional; pushing it down gives a principal divisor zero on the normal projective \(Y\), so the ratio is constant. Hence \(g\) is crepant.

The two support functions also give the divisor identity directly. For each of the 22 rays put

\[
\alpha_k=-\min_{s\in S}\langle s,v_k\rangle,
\qquad
\beta_k=-\min_{u\in U}\langle u,v_k\rangle.
\tag{23}
\]

The divisor with coefficients \(\alpha_k\) is the pullback of the weighted section \(r^2\) of \(\mathcal O_B(2)\), and the divisor with coefficients \(\beta_k\) is \(f^*L_r\). Direct evaluation on the stated 22 vectors gives

\[
\alpha_k-2\beta_k
=
\begin{cases}
1,&k=19,22,\\
0,&k\ne19,22.
\end{cases}
\qquad
v_{19}=(1,0,0,1),\quad v_{22}=(1,0,1,2).
\tag{24}
\]

The general nondegenerate hypersurface meets each of these toric divisors in a reduced divisor, with no common component. Restricting (24) to \(W\) therefore proves

\[
\boxed{
P=f^*L_r+\tfrac12(E_{19}+E_{22}),
\qquad
\lfloor P\rfloor=f^*L_r.
}
\tag{25}
\]

The generic parts of \(E_{19}\) and \(E_{22}\) are precisely the two exceptional sections computed in (9)–(12). The morphism \(f\) has geometrically connected generic fibre, so its Stein factor is the normal base \(\mathbf P^2\), and \(f_*\mathcal O_W=\mathcal O_{\mathbf P^2}\). Projection formula applied to (25) gives (16) immediately on this smooth Calabi–Yau model.

If \(h:W'\to W\) is any higher smooth resolution, then \(\lfloor h^*P\rfloor=h^*A+F_h\), with \(F_h\) effective and \(h\)-exceptional: the strict transforms of the reduced divisors \(E_{19},E_{22}\) still have coefficient one half, so only new exceptional components can contribute to the floor. Normality of \(W\) gives \(h_*\mathcal O_{W'}(mF_h)=\mathcal O_W\) for every \(m\ge0\). Indeed a rational function with poles confined to exceptional divisors has no pole along a divisor of \(W\) and hence is regular there. Projection formula proves that all section spaces in (16), and the non-bigness conclusion for every integral divisor dominated by the rational pullback, persist on \(W'\).
