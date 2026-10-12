# A Cremona interface with finite meridian

Research date: 2026-10-12. This note constructs a projective local interface in the original toric boundary-curve blowup class. Its two internal toric blowdown systems differ by a quadratic Cremona transformation. Their normal bundles satisfy the semistable surface equation and admit a common ample polarization. The integral rank-three boundary monodromy is an order-six rotation plus a trivial line, matching the peripheral type in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md).

The construction is a projective simple-normal-crossing pair with uncompleted boundary. It is not a complete semistable Calabi–Yau fibre or a realization of the mapping-torus exterior. In particular the required global supported kernel cannot be inferred from this local construction.

## Pentagon

Let

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\]

where the four points are in general position. Write \(H\) for the pullback of a line, \(E_i\) for the exceptional curves, and

\[
L_{ij}=H-E_i-E_j.
\]

Choose the anticanonical boundary

\[
C=E_1+L_{12}+E_2+L_{23}+L_{14}
=3H-E_1-E_2-E_3-E_4=-K_S.
\tag{1}
\]

In the displayed order its five components form a transverse cycle; each has self-intersection \(-1\). For example one can take

\[
p_1=[1:0:0],\quad p_2=[0:1:0],\quad
p_3=[0:0:1],\quad p_4=[1:1:1].
\]

The lines \(L_{12},L_{23},L_{14}\) form a triangle before the blowups. The first two points are two of its vertices, whereas \(p_3\) and \(p_4\) lie in the interiors of its sides. Thus

\[
f:S\longrightarrow Y_1=\operatorname{Bl}_{p_1,p_2}\mathbb P^2
\tag{2}
\]

contracts the disjoint internal exceptional curves \(E_3,E_4\) and gives a toric model of \((S,C)\). Its two internal blowup points lie on different toric ray lines.

There is a second toric model. Perform the quadratic Cremona transformation based at \(p_1,p_3,p_4\), and put

\[
H'=2H-E_1-E_3-E_4,
\quad E'_1=L_{34},\quad E'_3=L_{14},\quad
E'_4=L_{13},\quad E'_2=E_2.
\tag{3}
\]

These are the line and exceptional classes for another presentation of \(S\) as a four-point blowup of \(\mathbb P^2\). In this presentation (1) becomes

\[
\begin{aligned}
E_1&=H'-E'_3-E'_4,\\
L_{12}&=H'-E'_1-E'_2,\\
E_2&=E'_2,\\
L_{23}&=H'-E'_2-E'_3,\\
L_{14}&=E'_3.
\end{aligned}
\tag{4}
\]

Contracting \(E'_1,E'_4\) therefore again leaves a toric triangle with two corner blowups. Equivalently,

\[
g:S\longrightarrow Y_2
\]

contracts the disjoint internal curves

\[
F_1=L_{13},\qquad F_2=L_{34}.
\tag{5}
\]

They meet \(C\) once each, away from its nodes. The intersection matrix of the two exceptional systems is

\[
(E_i\cdot F_j)_{i=3,4;,j=1,2}
=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\tag{6}
\]

In particular it is not a permutation matrix. This example belongs to the unaligned case and does not contradict the aligned-ray classification in [surface-blowdown-matching.md](surface-blowdown-matching.md).

## Normal matching

For any integer \(a\), define

\[
N_1=-H+aE_2,
\qquad
N_2=-H'+(1-a)E_2.
\tag{7}
\]

The first class descends through \(f\), and the second through \(g\). The equations can also be checked directly:

\[
N_1\cdot E_3=N_1\cdot E_4=0,
\qquad N_2\cdot F_1=N_2\cdot F_2=0.
\tag{8}
\]

Moreover,

\[
\boxed{N_1+N_2=-H-H'+E_2=K_S=-C.}
\tag{9}
\]

Thus the two different toric blowdowns are compatible with the actual semistable surface normal equation. As required by [surface-blowdown-matching.md](surface-blowdown-matching.md), neither normal is nef: \(N_1\cdot F_j=-1\) and \(N_2\cdot E_i=-1\).

For a useful fixed choice take \(a=2\). Even the opposite normals are then non-nef:

\[
(-N_1)\cdot L_{12}=-1,
\qquad (-N_2)\cdot E_2=-1.
\tag{10}
\]

Consequently the other endpoints of the component construction below are not immediately eliminated by the nef-normal obstruction. This is not a proof that they can be completed around a cycle.

## Original component and polarization

Use the projective-bundle convention in which \(\mathbb P(\mathcal E)\) parametrizes one-dimensional quotients. Let \(\overline N_i\) be the descended line bundle on \(Y_i\), and form the smooth projective toric threefold

\[
\overline V_i=\mathbb P_{Y_i}(\mathcal O\oplus\overline N_i^{-1}).
\]

Blow up the two projective-line fibres over the internal blowup points defining \(f\) or \(g\). These fibres are disjoint, lie in individual vertical boundary divisors, meet the two section divisors transversely once, and avoid all boundary nodes. Thus they satisfy the original allowed centre conditions.

Blowup commutes with this flat base change, so the resulting component is

\[
V_i=\mathbb P_S(\mathcal O\oplus N_i^{-1}).
\tag{11}
\]

Let \(S_i\) be the section from the quotient onto \(\mathcal O\). Its normal bundle is \(N_i\). The full logarithmic boundary consists of the two sections and the inverse image of \(C\); the exceptional vertical divisors of the blowup are excluded. The projective-bundle canonical formula gives

\[
K_{V_i}+B_i\sim\pi_i^*(K_S+C)\sim0.
\tag{12}
\]

The common-interface gluing is projective, not merely a formal normal-bundle assignment. Inside

\[
W=\mathbb P_S(\mathcal O\oplus N_1^{-1}\oplus N_2^{-1}),
\]

the two projective-line subbundles \(V_1,V_2\) meet transversely in the quotient-\(\mathcal O\) section \(S\). Thus \(V_1\cup_SV_2\) is a projective SNC threefold.

Fix an ample line bundle \(A_0\) on \(S\). For sufficiently large \(m\),

\[
\mathcal H_m=\mathcal O_W(1)\otimes q^*A_0^m
\tag{13}
\]

is very ample. Its restrictions to the two components agree on \(S\), where both equal \(A_0^m\). This supplies an actual common ample polarization of the interface. The logarithmic second Chern class is

\[
c_2(V_i,B_i)=\pi_i^*c_2(S,C)=2[\text{projective-line fibre}].
\tag{14}
\]

Indeed the relative logarithmic cotangent sequence has quotient \(\mathcal O\), while \(e(S\setminus C)=(3+4)-5=2\). Since (13) has fibre degree one, each component has logarithmic charge exactly two.

## Integral boundary monodromy

The surface boundary recurrence of [log-meridian-normal-monodromy.md](log-meridian-normal-monodromy.md) has the same matrix at all five boundary components:

\[
A=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\]

Hence its rank-two boundary monodromy is

\[
A^5=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\tag{15}
\]

It is conjugate in \(\operatorname{SL}_2(\mathbb Z)\) to the matrix \(T\) in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md), by

\[
U=\begin{pmatrix}1&0\\-1&1\end{pmatrix},
\qquad U A^5 U^{-1}=T.
\]

The cyclic intersection matrix \(Q=(C_i\cdot C_j)\), with diagonal \(-1\) and adjacent entries one, has determinant one. Therefore every integral normal degree vector belongs to \(Q\mathbb Z^5\). The normal-residue quotient in the integral boundary transport consequently splits for both normals (7). The full rank-three boundary monodromy is integrally conjugate to

\[
\boxed{T\oplus1.}
\tag{16}
\]

Thus the order-six peripheral type in the negative-cup model occurs in an actual polarized interface of the original component class. This statement concerns the boundary transport. Identifying it with a meridian of a global toric exterior additionally requires the toric-link hypothesis, as in the cited recurrence note.

## Missing global completion

The two-component union is not itself a smooth-total-space semistable central fibre. Its ordinary smoothing line on \(S\) is

\[
T^1|_S=N_1\otimes N_2\simeq\mathcal O_S(-C),
\]

which is nontrivial. Additional components along the triple boundary and all other boundary surfaces are required for a full semistable model. The construction supplies neither those gluings nor their smoothing.

There is also a concrete kernel issue when comparing with the mapping-torus model. Since the five boundary classes span \(\operatorname{Pic}(S)\otimes\mathbb C\), the residue sequence gives

\[
h^0(S,\Omega_S^1(\log C))=
h^1(S,\Omega_S^1(\log C))=0.
\]

The relative logarithmic sequence for (11) then gives

\[
h^0(V_i,\Omega_{V_i}^1(\log B_i))=1.
\tag{17}
\]

Restriction to either endpoint identifies this line with the one-dimensional space of sections of its normal-residue extension. Thus the compatible section space on this two-component positive union has dimension one under the logarithmic gluing identification. By contrast, the nondegenerate form in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md) would require a zero-dimensional supported kernel in an actual degeneration.

A global construction must therefore control the positive union, its section matching, the actual exterior, and the restriction of its polarization simultaneously. The local pair proves that nonaligned blowdowns, finite meridian, normal matching, and common ampleness are mutually compatible. It does not establish the further global conditions needed to realize an arbitrarily large negative-definite supported space.

The completion question for this unchanged pair is resolved negatively in [pentagon-completion-obstruction.md](pentagon-completion-obstruction.md): each unused endpoint has too few internal exceptional curves of normal degree minus one, for every \(a\). [Cremona-section-killing.md](cremona-section-killing.md) gives an actual conic blowup that kills the compatible form, preserves the shared interface and common projectivity, and repairs one endpoint; newly bad vertical faces prevent completion of that branch. At \(a=2\), the obstruction persists for single-centre repairs and further jointly disjoint centres preserving the shared section in the same toric predecessor. A specified two-centre modification remains outside that persistence theorem. Separately, [pentagon-polarization-obstruction.md](pentagon-polarization-obstruction.md) excludes all positive-genus mapping-torus realizations whenever the pentagon's full toric link is the actual meridian; the section-killing modification loses that comparison. The broader normal-residue theorem is in [peripheral-residue-polarization.md](peripheral-residue-polarization.md).
