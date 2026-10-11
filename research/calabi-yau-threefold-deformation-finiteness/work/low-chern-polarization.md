# An unbounded very ample degree ray with Chern degree twelve

Date: 2026-10-12. Status: explicit construction and derived intersection calculation. The underlying quotient is an established example; the small integral polarization is constructed below. The conclusion concerns polarizations on one rigid threefold, not distinct deformation classes.

## Result

There is a smooth projective threefold \(X\) with

\[
K_X\simeq\mathcal O_X,\qquad h^1(X,\mathcal O_X)=h^2(X,\mathcal O_X)=0,
\qquad \rho(X)=4,\qquad h^{2,1}(X)=0,
\]

and integral line bundles \(L,B\) such that, for every sufficiently large integer \(m\),

\[
H_m=L+mB
\]

is very ample and

\[
c_2(X)\cdot H_m=12,
\qquad
H_m^3=2(3m+1)^3-8.
\tag{1}
\]

Consequently, fixing \(c_2(X)\cdot H=12\) does not bound the degree of a very ample polarization when no Picard-number hypothesis is imposed. This example is one fixed rigid Calabi–Yau threefold with an infinite sequence of polarizations.

## The quotient

Put

\[
\zeta=e^{2\pi i/3},\qquad E=\mathbf C/\mathbf Z[\zeta],
\qquad \tau=\frac{1+2\zeta}{3},
\]

and let

\[
A=\mathbf C^3/\Lambda,
\qquad
\Lambda=\mathbf Z[\zeta]^3+\mathbf Z(\tau,\tau,\tau).
\]

The following automorphisms generate a Heisenberg group \(G\) of order \(27\):

\[
\begin{aligned}
g(z_1,z_2,z_3)&=(z_3+\tau,z_1,z_2),\\
h(z_1,z_2,z_3)&=(z_1,\zeta^2z_2,\zeta z_3)+\tfrac23(1,1,1),\\
k(z_1,z_2,z_3)&=(\zeta z_1,\zeta z_2,\zeta z_3).
\end{aligned}
\tag{2}
\]

They satisfy

\[
g^3=h^3=k^3=1,\qquad [g,k]=[h,k]=1,\qquad [g,h]=k.
\]

The quotient \(Y=A/G\) is the example \(Z_7\) in [Gleißner–Kotonski, Theorem 1.1](https://arxiv.org/html/2204.01414#S1). It has exactly three singularities, all of type \(\frac13(1,1,1)\). Only \(k,k^2\) have fixed points; the \(27\) fixed points of \(k\) form three \(G\)-orbits. Its unique crepant resolution

\[
f:X\longrightarrow Y
\]

is a smooth rigid projective Calabi–Yau threefold. The same paper, Remark 2.5, identifies its fundamental group with \(G/\langle k\rangle\simeq(\mathbf Z/3)^2\). Its invariant divisor space on \(A\) is one-dimensional, since the linear representation in (2) is irreducible; resolving three isolated quotient points adds three divisor classes. Thus \(\rho(X)=4\).

Write \(E_1,E_2,E_3\subset X\) for the exceptional planes. Their normal bundles are \(\mathcal O_{\mathbf P^2}(-3)\).

## An integral equivariant line bundle

The global integrality issue is essential: rational combinations of the \(E_i\) alone would not prove that a line bundle of degree two on all three planes exists.

Use the Fermat plane model

\[
E=\{x_0^3+x_1^3+x_2^3=0\}\subset\mathbf P^2
\]

with the flex \((0:1:-1)\) as origin. On its three-dimensional coordinate-vector space take

\[
C=\operatorname{diag}(\zeta,1,1),\qquad
T=\operatorname{diag}(1,\zeta,\zeta^2),\qquad
S(e_i)=e_{i+1},
\]

with indices modulo \(3\). These induce, respectively, multiplication by \(\zeta\), translation by \(2\tau\), and translation by \(1/3\). One can choose the uniformization accordingly: projectively \(CSC^{-1}=ST\), while \((\zeta-1)/3\equiv2\tau\pmod{\mathbf Z[\zeta]}\). In particular \(T^2\) induces translation by \(\tau\).

Let

\[
\pi:E^3\longrightarrow A=E^3/\langle(\tau,\tau,\tau)\rangle,
\qquad
\mathcal P_0=\mathcal O_E(1)\boxtimes\mathcal O_E(1)\boxtimes\mathcal O_E(1).
\]

The deck transformation has the order-three lift

\[
Q=T^2\otimes T^2\otimes T^2
\]

to the Segre coordinate-vector space \(V=(\mathbf C^3)^{\otimes3}\), and hence the dual lift on the line bundle \(\mathcal P_0\). Its descent is an ample line bundle \(P\) on \(A\), with

\[
\pi^*P=\mathcal P_0,
\qquad
P^3=\frac{\mathcal P_0^3}{3}=\frac{6\cdot3^3}{3}=54,
\qquad \chi(A,P)=9.
\tag{3}
\]

We next give genuine lifts of \(G\) to \(P\). Let \(\sigma(e_a\otimes e_b\otimes e_c)=e_c\otimes e_a\otimes e_b\), and put

\[
\mathsf G=(T^2\otimes I\otimes I)\sigma,
\qquad
\mathsf H=(S^2)^{\otimes3}(I\otimes C^2\otimes C),
\qquad
\mathsf K=\zeta\,C\otimes C\otimes C.
\tag{4}
\]

The scalar in \(\mathsf K\) is part of the construction. The induced maps on \(E^3\), modulo the deck group, are exactly (2).

On the 27 basis vectors they act by

\[
\begin{aligned}
Q:e_{abc}&\longmapsto\zeta^{2(a+b+c)}e_{abc},\\
\mathsf G:e_{abc}&\longmapsto\zeta^{2c}e_{cab},\\
\mathsf H:e_{abc}&\longmapsto\zeta^{2[b=0]+[c=0]}e_{a+2,b+2,c+2},\\
\mathsf K:e_{abc}&\longmapsto\zeta^{1+[a=0]+[b=0]+[c=0]}e_{abc}.
\end{aligned}
\tag{5}
\]

Here \([\mathcal C]\) is \(1\) if condition \(\mathcal C\) holds and \(0\) otherwise, and indices and exponents are modulo \(3\). Direct substitution gives the full matrix identities

\[
\begin{gathered}
Q^3=I,\qquad \mathsf G^3=Q,\qquad \mathsf H^3=\mathsf K^3=I,\\
[Q,\mathsf G]=[Q,\mathsf H]=[Q,\mathsf K]=I,\\
\mathsf K\mathsf G=\mathsf G\mathsf K,\qquad
\mathsf K\mathsf H=Q\mathsf H\mathsf K,\\
\mathsf G\mathsf H=\mathsf KQ^{-1}\mathsf H\mathsf G.
\end{gathered}
\]

These identities are checked exactly, using exponents modulo three, in [the reproducible calculation](low-chern-polarization-calculation.py). The operators commute with \(Q\), so they descend to automorphisms of the line bundle \(P\). After deck descent \(Q\) acts as the identity, and these relations become precisely the defining relations of \(G\). Thus \(P\) has a genuine \(G\)-linearization, rather than merely a projective action or an invariant numerical class.

As a separate check, the nine-dimensional coordinate space

\[
V^{Q=1}=\langle e_{abc}:a+b+c=0\pmod3\rangle
\]

carries this exact Heisenberg representation. On it \(\mathsf K\) has eigenvalue \(\zeta\) on the three constant triples and \(\zeta^2\) on the six triples with distinct entries.

## The stabilizer character

At a fixed point of multiplication by \(\zeta\) on \(E\), the Fermat coordinates have \(x_0=0\). The matrix \(C\) therefore acts as \(1\) on its coordinate line. At a product of three such points, \(\mathsf K\) acts as \(\zeta\) on the Segre coordinate line and as \(\zeta^{-1}=\zeta^2\) on the fiber of \(\mathcal P_0\), hence of \(P\).

This computes the character at every fixed point of \(k\) on \(A\), not only those with a \(k\)-fixed lift to \(E^3\). Indeed, a lift \(x\in E^3\) of a \(k\)-fixed point satisfies

\[
(\zeta-1)x=j(\tau,\tau,\tau),\qquad j\in\mathbf Z/3.
\]

Applying the lift of \(h\) from (2) changes \(j\) to \(j+1\): its linear part fixes \((\tau,\tau,\tau)\) modulo the product lattice and

\[
(\zeta-1)\tfrac23(1,1,1)\equiv(\tau,\tau,\tau).
\]

Every \(G\)-orbit therefore meets the case \(j=0\). Since \(k\) is central and the linearization is genuine, its fiber character is constant along each orbit. Consequently \(k\) acts as \(\zeta^2\) on \(P\) at all \(27\) fixed points.

## Descent to the resolution

Blow up these \(27\) points:

\[
b:\widetilde A\longrightarrow A,
\qquad \widetilde E=\sum_{p\in A^k}\widetilde E_p.
\]

The \(G\)-action lifts, and \(X=\widetilde A/G\). Locally the central subgroup acts trivially on each exceptional \(\mathbf P^2\) and by \(\zeta\) in its normal direction. Thus the quotient is locally the total space of \(\mathcal O_{\mathbf P^2}(-3)\), the crepant resolution of \(\mathbf C^3/\langle\zeta I\rangle\).

The natural lift on \(\mathcal O(-\widetilde E_p)\) has fiber character \(\zeta^{-1}=\zeta^2\) along \(\widetilde E_p\). Therefore

\[
\widetilde L=b^*P\otimes\mathcal O_{\widetilde A}(-2\widetilde E)
\]

has trivial stabilizer character, because \(\zeta^2(\zeta^2)^2=1\). The finite-group descent criterion gives an actual line bundle \(L\) on \(X\) with

\[
q^*L=\widetilde L,
\qquad L|_{E_i}\simeq\mathcal O_{\mathbf P^2}(2),
\tag{6}
\]

where \(q:\widetilde A\to X\) has degree \(27\). The restriction statement follows because each \(\widetilde E_p\) maps isomorphically onto its exceptional plane.

Likewise \(P^{\otimes3}\) has trivial stabilizer characters on \(A\), so it descends to an ample Cartier line bundle \(D\) on \(Y\). Set \(B=f^*D\). Then

\[
q^*B=b^*(3P),\qquad q^*E_i=3\sum_{p\mapsto f(E_i)}\widetilde E_p.
\]

Consequently the following identity holds numerically, and in the rational Picard group:

\[
3L=B-2(E_1+E_2+E_3).
\tag{7}
\]

The construction of \(L\), not the rational identity (7), establishes its integrality.

## Very ampleness after a base twist

The bundle \(L\) is relatively very ample for \(f\). This can be checked locally at the only nontrivial fibers. For

\[
W=\operatorname{Tot}(\mathcal O_{\mathbf P^2}(-3)),
\qquad
W\longrightarrow\operatorname{Spec}\!\bigoplus_{r\ge0}H^0(\mathbf P^2,\mathcal O(3r)),
\]

the bundle restricting to \(\mathcal O(2)\) on the zero section is the pullback of \(\mathcal O_{\mathbf P^2}(2)\). The contraction together with the quadratic Veronese map of the zero section gives a closed immersion into the product of the affine cone and \(\mathbf P^5\). To see this on a coordinate chart, the direction ratios are recovered from the Veronese coordinates and the fiber coordinate from the corresponding cubic cone coordinate. This identifies the map with the graph of the resolution, followed by the Veronese embedding.

The line bundle \(L\) has this local form. One can also check uniqueness on the formal neighborhood: the successive conormal pieces are \(\mathcal O_{\mathbf P^2}(3r)\), whose first and second cohomology vanish; hence a line bundle is determined there by its restriction to the zero section. Formal functions identify its completed relative section module with the completion of

\[
\bigoplus_{r\ge0}H^0(\mathbf P^2,\mathcal O(2+3r)).
\]

The direct sum is the module before completion on the affine cone model. The preceding closed immersion therefore applies to \(L\), and outside the exceptional planes \(f\) is an isomorphism. Relative generation and the closed-immersion property can be checked analytically or on these completed local neighborhoods; for this projective morphism they give the algebraic relative very ampleness statement.

Twisting a relatively very ample line bundle by a sufficiently high power of an ample bundle on the projective base makes it very ample. Thus \(H_m=L+mB\) is very ample for all sufficiently large \(m\). No explicit threshold is claimed.

## Intersection calculation

Since \(A\to Y\) has degree \(27\), equation (3) gives

\[
B^3=D^3=\frac{(3P)^3}{27}=54.
\]

The divisors \(E_i\) are disjoint, \(B|_{E_i}\) is trivial, and

\[
E_i^3=\int_{\mathbf P^2}(-3h)^2=9.
\]

Together with (7), these give

\[
L^3=-6,\qquad B L^2=6,\qquad B^2L=18,
\]

and hence

\[
H_m^3=\frac{54(3m+1)^3-8\cdot27}{27}
=2(3m+1)^3-8.
\]

The class \(c_2(X)\) annihilates \(B\). For a direct check, a general sufficiently high multiple of \(D\) has a smooth divisor disjoint from the three quotient singularities. Over that divisor the finite cover from \(A\) is étale and pulls the ambient tangent bundle back to the trivial tangent bundle of \(A\). Its second Chern integral is therefore zero.

Adjunction on an exceptional plane gives

\[
c_2(X)\cdot E_i
=\int_{E_i}\bigl(c_2(E_i)+c_1(E_i)c_1(N_{E_i/X})\bigr)
=3-9=-6.
\]

Equation (7) now yields

\[
c_2(X)\cdot H_m=c_2(X)\cdot L
=\frac13\bigl(0-2\cdot3\cdot(-6)\bigr)=12.
\]

For all sufficiently large \(m\), Kodaira vanishing and Riemann–Roch also give

\[
h^0(X,H_m)=\frac{H_m^3}{6}+1=9m^3+9m^2+3m.
\]

## Scope for the deformation problem

This is a counterexample to a proposed degree bound depending only on \(c_2\cdot H=12\). It does not contradict deformation finiteness, since all the polarizations live on one fixed threefold. It also gives no counterexample to a Picard-one statement.

The degrees in (1) never divide evenly by \(7\): divisibility would require

\[
(3m+1)^3\equiv4\pmod7,
\]

whereas the cubic residues modulo \(7\) are \(0,1,-1\). Thus this ray does not realize the connected-sum degrees \(42(5+r)\) used elsewhere in this unit.

There is also a deformation obstruction independent of this degree congruence. The [monodromy argument](smoothing-topology.md) shows that a smooth Calabi–Yau fiber smoothing a triangulated-three-sphere Stanley–Reisner central fiber must satisfy \(h^{2,1}\ge1\). This rigid variety has \(h^{2,1}=0\), so it cannot be such a smoothing fiber.

Very ampleness is proved here. Projective normality and generation of the section ring in degree one are not asserted; those would require a separate multiplication argument. In particular the construction alone is not yet an arithmetically Gorenstein realization of the candidate \(h\)-vector.
