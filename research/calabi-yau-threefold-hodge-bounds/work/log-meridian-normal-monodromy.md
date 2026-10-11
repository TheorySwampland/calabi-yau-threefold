# Logarithmic meridian and normal bundle

Research date: 2026-10-12. This note derives geometric restrictions on the local system in [toric-log-hodge-localization.md](toric-log-hodge-localization.md). It treats a meridian about a double surface whose boundary is a rational cycle. It also constructs smooth projective logarithmic Calabi–Yau threefold pairs with fixed logarithmic Chern charge and infinitely many integral meridian conjugacy classes. The construction is local data for a possible degeneration; no global semistable Calabi–Yau degeneration realizing these pairs is asserted.

## Setup

Let \((V,B)\) be a smooth projective threefold with reduced simple normal crossing boundary and \(K_V+B\sim0\). Choose a component \(S\subset B\), and suppose

\[
C=(B-S)|_S=C_1+\cdots+C_n,\qquad n\ge3,
\]

is a cycle of smooth rational curves, with consecutive components meeting transversally once and no other intersections. For \(n=3\), each pair meets once. Adjunction gives \(K_S+C\sim0\). Write

\[
E=\Omega_V^1(\log B)|_S,\qquad
L=N_{S/V},\qquad
d_i=C_i^2,
\qquad \ell_i=L\cdot C_i.
\tag{1}
\]

The conclusions about transport and fixed spaces below do not require rationality of \(S\). Rationality is used for the Picard-group description of an extension on the whole surface.

If \(S=V_i\cap V_j\) is a double surface of a semistable central fiber, these are the restrictions of the relative logarithmic differentials used in the localization note. When the vertices in the link of the dual edge \([i,j]\) correspond to toric components, its link circle lies in the toric subcomplex. The transport below is then exactly the restriction of that toric local system to this meridian: both are computed by evaluation along the same triple curves and quadruple points. Without this link hypothesis, the construction below is still a local system on the dual circle of \(C\), but its identification with a loop in the chosen toric subcomplex requires a separate argument.

## Residue extension

Logarithmic restriction gives an exact sequence

\[
0\longrightarrow\Omega_S^1(\log C)
\longrightarrow E
\xrightarrow{\operatorname{res}_S}\mathcal O_S
\longrightarrow0.
\tag{2}
\]

Its extension class is the logarithmic Atiyah class of the conormal bundle \(L^{-1}\), equivalently the image of \(-c_1(L)\) in \(H^1(S,\Omega_S^1(\log C))\), with the usual choice of sign for the connecting homomorphism. For local defining functions \(x_\alpha=g_{\alpha\beta}x_\beta\) of \(S\), the lifts \(d\log x_\alpha\) of residue one differ by \(d\log g_{\alpha\beta}\); this is the asserted cocycle. The same normal-bundle description is recorded in [Langer, *Nearby cycles and semipositivity in positive characteristic*, Lemma 3.5, PDF p. 22](https://ems.press/content/serial-article-files/32757#page=22). The cocycle calculation itself works over \(\mathbb C\).

If \(S\) is rational, the ordinary residue sequence and \(H^1(C_i,\mathcal O_{C_i})=0\) give

\[
H^1(S,\Omega_S^1(\log C))
\simeq
\bigl(\operatorname{Pic}(S)\otimes\mathbb C\bigr)
\big/\langle[C_1],\ldots,[C_n]\rangle.
\tag{3}
\]

Thus (2) splits on the whole surface exactly when \([L]\) belongs to the complex span of the boundary classes. Splitting on the boundary circle is weaker and has a different criterion below.

For each \(C_i\simeq\mathbb P^1\), restriction and residue along \(C_i\) give

\[
0\longrightarrow
\Omega_{C_i}^1\bigl(\log(C_i\cap(C-C_i))\bigr)
\longrightarrow\Omega_S^1(\log C)|_{C_i}
\longrightarrow\mathcal O_{C_i}\longrightarrow0.
\]

The left term is \(\mathcal O_{\mathbb P^1}\). Since \(H^1(\mathbb P^1,\mathcal O)=0\), this extension and the restriction of (2) split. Consequently

\[
E|_{C_i}\simeq\mathcal O_{C_i}^{\oplus3}.
\tag{4}
\]

Evaluation at either endpoint of \(C_i\) is therefore an isomorphism from \(H^0(C_i,E|_{C_i})\) to its fiber. Evaluations and gluing at the nodes define a rank-three local system \(\mathscr E_C\) on the dual circle.

## Integral transport

At \(p_{i-1}=C_{i-1}\cap C_i\), the three residues along the three branches of \(B\) give coordinates

\[
(r,a_{i-1},a_i)
\]

on the fiber of \(E\). These define a canonical integral lattice in this fiber. Along \(C_i\), the normal directions corresponding to \(S\) and to \(C_i\subset S\) have degrees \(\ell_i\) and \(d_i\). If \(t\) vanishes at \(p_{i-1}\), the coordinates at the other endpoint can be chosen, to first order in the normal directions, as

\[
t'=t^{-1},\qquad x'=t^{-\ell_i}x,
\qquad z'=t^{-d_i}z.
\]

Taking logarithmic differentials, or taking the residue-degree relation on \(\mathbb P^1\), gives

\[
a_{i-1}+d_i a_i+a_{i+1}+\ell_i r=0.
\tag{5}
\]

Terms arising from changes by invertible local functions vanish in the full residue fiber at an endpoint, so the transport only depends on these two integer degrees. In particular, the forward transport matrix is

\[
T_i=
\begin{pmatrix}
1&0&0\\
0&0&1\\
-\ell_i&-1&-d_i
\end{pmatrix}\in\operatorname{SL}_3(\mathbb Z),
\qquad
M=T_n\cdots T_1.
\tag{6}
\]

Changing the initial node conjugates \(M\); reversing the meridian inverts it. The residue quotient is trivial, and its kernel has rank-two transport

\[
A_i=\begin{pmatrix}0&1\\-1&-d_i\end{pmatrix},
\qquad A=A_n\cdots A_1\in\operatorname{SL}_2(\mathbb Z).
\tag{7}
\]

This is the boundary self-intersection recurrence for the tropicalization of a Looijenga pair, in a choice of dual coordinates. The integral-affine construction and its invariance under corner blowups are given in [Gross–Hacking–Keel, *Mirror symmetry for log Calabi–Yau surfaces I*, §1.2 and Lemma 1.6, PDF pp. 15–17](https://paulhacking.github.io/mirror_symmetry.pdf#page=15). Their proof of Lemma 1.8 also describes an internal boundary-point blowup as an integral shear. None of those surface facts supplies global control of the rank-three representation on a three-dimensional complement.

## Fixed-space criterion

Let \(Q=(C_i\cdot C_j)\) be the cyclic intersection matrix and \(\ell=(\ell_i)\). Recurrence (5) gives a canonical identification

\[
\boxed{
\ker(M-I)\simeq
\{(r,a)\in\mathbb C\oplus\mathbb C^n:Qa+r\ell=0\}.
}
\tag{8}
\]

Indeed, an initial triple uniquely determines all subsequent residues, and periodicity is exactly the system on the right. For \(r=0\), this identifies \(\ker(A-I)\) with \(\ker Q\), in particular showing \(\dim\ker Q\le2\).

The residue quotient of local systems

\[
0\longrightarrow\mathscr F_C\longrightarrow\mathscr E_C
\longrightarrow\mathbb C\longrightarrow0
\]

splits if and only if residue one has an invariant lift. By (8),

\[
\boxed{
\text{the meridian residue quotient splits}
\ \Longleftrightarrow\
\ell\in\operatorname{im}Q
\ \Longleftrightarrow\
L\cdot\Bigl(\sum_i b_iC_i\Bigr)=0
\quad\text{for every }b\in\ker Q.
}
\tag{9}
\]

Here splitting is over \(\mathbb C\); an integral splitting can have an additional divisibility obstruction. The dimension formula is

\[
\dim\ker(M-I)=
\begin{cases}
1+\dim\ker Q,&\ell\in\operatorname{im}Q,\\
\dim\ker Q,&\ell\notin\operatorname{im}Q.
\end{cases}
\tag{10}
\]

Since \(M\in\operatorname{SL}_3\), the monodromy on \(\bigwedge^2\mathscr E_C\) is its contragredient, so its fixed-space dimension is the same.

Suppose the real span \(W=\langle[C_i]\rangle\subset\operatorname{NS}(S)_\mathbb R\) contains a class of positive square. Hodge index implies that the intersection form on \(W\) is nondegenerate. If \(Qb=0\), then \(D_b=\sum b_i[C_i]\) is in \(W\cap W^\perp=0\), and hence \(L\cdot D_b=0\) for every line bundle \(L\). Therefore

\[
\boxed{
W\text{ contains a positive-square class}
\quad\Longrightarrow\quad
\text{the meridian residue quotient splits for every normal bundle.}
}
\tag{11}
\]

Nonsingularity of \(Q\), including the negative definite case, also makes (9) automatic. The possible obstruction is the radical of the boundary span inside the Néron–Severi group, not merely linear relations among the boundary divisors.

## Semistable matching

For a double surface \(S=V_1\cap V_2\) in a smooth semistable total space, with triple boundary \(C\), the normal bundles satisfy

\[
L_1\otimes L_2\simeq\mathcal O_S(-C).
\tag{12}
\]

This follows by restricting the principal central-fiber divisor \(\sum V_i\) to \(S\). Consequently

\[
\ell^{(1)}+\ell^{(2)}=-Q\mathbf1,
\qquad
\ell_i^{(1)}+\ell_i^{(2)}=-d_i-2.
\tag{13}
\]

The two classes in \(\operatorname{coker}Q\) are opposite. Thus matching identifies the splitting obstruction from the two sides, up to sign; it does not force this obstruction to vanish. At the level of the surface extension, the two classes in (3) are likewise opposite.

Every line bundle occurs as the normal bundle of a boundary component in a smooth projective logarithmic Calabi–Yau threefold pair. Namely, for any projective \((S,C)\) with \(K_S+C\sim0\), form

\[
\pi:V=\mathbb P_S(\mathcal O_S\oplus L)\longrightarrow S,
\qquad
B=S_0+S_\infty+\pi^{-1}C.
\tag{14}
\]

The two sections have normal bundles \(L\) and \(L^{-1}\), in some order, and

\[
K_V+B=\pi^*(K_S+C)\sim0.
\tag{15}
\]

This construction proves that projectivity and the local logarithmic Calabi–Yau condition alone impose no further restriction on \(L\). It does not prove that arbitrary such data can be matched simultaneously around every stratum or globally smoothed.

## Fixed-charge family

Take a triangle of lines in \(\mathbb P^2\) and a general smooth cubic meeting each line in three distinct points away from the vertices. Blow up the nine base points of their pencil. The resulting rational elliptic surface \(S\) has an anticanonical cycle

\[
C=C_1+C_2+C_3,
\qquad C_i^2=-2,
\qquad C_i\cdot C_j=1\quad(i\ne j).
\]

An exceptional curve \(F\) over a point on the first line satisfies

\[
F\cdot(C_1,C_2,C_3)=(1,0,0).
\]

For each integer \(k\ge1\), put \(L_k=\mathcal O_S(kF)\), and use (14) to form \((V_k,B_k)\). Along the section with normal \(L_k\), formulas (6) give

\[
M_k=
\begin{pmatrix}
1&0&0\\
-2k&-2&3\\
-3k&-3&4
\end{pmatrix},
\quad
(M_k-I)^2=
\begin{pmatrix}
0&0&0\\
-3k&0&0\\
-3k&0&0
\end{pmatrix},
\quad
(M_k-I)^3=0.
\tag{16}
\]

These are regular unipotent matrices: the nilpotent part has rank two and nonzero square. Thus a coarse boundary meridian of an actual projective logarithmic Calabi–Yau pair need not be a transvection. The ideal generated by the entries of \((M_k-I)^2\) is \((3k)\), and is unchanged by integral conjugacy. Therefore the matrices \(M_k\) belong to infinitely many \(\operatorname{GL}_3(\mathbb Z)\)-conjugacy classes.

Their logarithmic Chern charge is nevertheless fixed. The logarithmic relative cotangent sequence for (14) is

\[
0\longrightarrow\pi^*\Omega_S^1(\log C)
\longrightarrow\Omega_{V_k}^1(\log B_k)
\longrightarrow\mathcal O_{V_k}\longrightarrow0.
\tag{17}
\]

It follows that

\[
c_2\bigl(\Omega_{V_k}^1(\log B_k)\bigr)
=\pi^*c_2\bigl(\Omega_S^1(\log C)\bigr).
\tag{18}
\]

The surface has \(e(S)=3+9=12\) and \(e(C)=3\), so the degree of the class on the right downstairs is \(e(S\setminus C)=9\). For each \(k\), tensor the relative \(\mathcal O(1)\) by the pullback of a sufficiently high power of an ample bundle on \(S\). This produces a very ample divisor \(H_k\) with degree one on a projective-line fiber. Hence

\[
\boxed{
H_k\cdot c_2\bigl(\Omega_{V_k}^1(\log B_k)\bigr)=9
\quad\text{for every }k\ge1.
}
\tag{19}
\]

Each of the other three boundary surfaces \(\pi^{-1}C_i\) is a Hirzebruch surface with its full toric boundary. The dual complex of \(B_k\) is the suspension of a triangle, hence a two-sphere. Thus the example has maximal boundary and toric vertical boundary surfaces; the two section surfaces carry the non-toric surface geometry.

Equation (19) rules out bounding integral local monodromy conjugacy type using only a single component's ample logarithmic Chern charge. The matrices for all nonzero \(k\) have the same complex Jordan type, so this observation alone does not produce growing local-system cohomology. Nor does it produce unbounded Hodge numbers of smooth Calabi–Yau threefolds.

## Remaining global condition

The residue calculation supplies an integral structure, a canonical rank-two kernel, an exact splitting criterion, and the semistable matching equation. Positivity of the boundary span forces a complex splitting, but it does not make the rank-two block trivial or give a common invariant flag for different meridians.

A Hodge bound beyond the existing forest case still needs a global restriction on the actual toric complement and its representation. The interface-map issue is now quantified, under the restricted original component and polarization hypotheses of [subdivided-interface-bound.md](subdivided-interface-bound.md), by [localization-rank-obstruction.md](localization-rank-obstruction.md) and [boundary-section-rank.md](boundary-section-rank.md): the first connecting map has rank at most \(2b_0(P')\le c\), and \(T_p-c\le h^{p,1}\le T_p+C_p(c)\). Consequently those maps cannot cancel an unbounded actual twisted contribution at fixed charge. This statement uses the global degeneration hypotheses, which the individual projective bundle pairs in (14) do not establish.

Two further geometric restrictions are now available. [Affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md) excludes the split square-knot representations from [transvection-knot-obstruction.md](transvection-knot-obstruction.md) when the positive circle is identified with a closed standard affine edge; the coarse meridians considered here are not automatically of that type. Independently, [toric-supported-real-lift.md](toric-supported-real-lift.md) and [separating-surface-charge.md](separating-surface-charge.md) use actual rational supported classes and polarization to bound the separator defect by \(h^0(P,E|_P)+1\), hence by \(2b_0(P')+1\le c+1\) after the controlled modification. For the actual square-knot complement data this gives \(n\le2b_0(P')+1\le c+1\), without a standard-edge assumption; connected \(P'\) gives \(n\le3\).

These global results preserve the local fixed-charge family (16)–(19), its infinitely many integral meridian conjugacy classes, and the exact normal-bundle splitting criterion. A bound on the number of meridians, local transvection type after a proposed modification, or one component's ample Chern charge still does not yield a general twisted-cohomology bound. Whether a controlled projective semistable modification replaces the coarse behavior in (16) by a bounded compatible arrangement remains an additional geometric problem.
