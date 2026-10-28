# Rank-one canonical filling lattice

## Status

For a primitive rank-one Calabi–Yau threefold, the fixed-index canonical surface supplies exact integral lattice restrictions, but those restrictions allow unbounded primitive degree. In particular, the characteristic-vector congruence at index \(121\) is precisely the existing Calabi–Yau Riemann–Roch congruence. An explicit family of integral lattices satisfies the surface rank, signature, primitivity, characteristic, discriminant, abstract rank-one Hodge, and basic Picard–Lefschetz reflection requirements even with \(c_2(X)H=12\) fixed and \(d=6s\to\infty\).

This is a negative result for a proposed intermediate obstruction, not a family of algebraic Calabi–Yau threefolds. The algebraic smooth-extension condition from [fixed-index-extension](fixed-index-extension.md) is retained as the unresolved input. The constructions below do not replace it by a topological filling.

## Fixed-index data

Let \(X\) be a strict smooth projective Calabi–Yau threefold with \(\rho(X)=1\), let \(H\) generate its free numerical divisor lattice, and set

\[
m=121,\qquad d=H^3,\qquad c=c_2(X)\cdot H,\qquad h=h^{2,1}(X).
\]

Choose \(S\in|mH|\) as in [fixed-index-extension](fixed-index-extension.md), so that \(\operatorname{Pic}(X)\simeq\operatorname{Pic}(S)\), and write \(A=H|_S\). The class \(A\) is primitive in the full free integral lattice \(H^2(S,\mathbb Z)/\mathrm{tors}\), not merely in the Néron–Severi lattice: the latter is primitive in integral cohomology, and \(A\) generates its free rank-one part. One has

\[
K_S=mA,\qquad A^2=md,\qquad K_S^2=m^3d.
\tag{1}
\]

Adjunction, Noether's formula, and the signature theorem give

\[
\begin{aligned}
e(S)&=m^3d+mc,\\
\chi(\mathcal O_S)&=\frac{m^3d}{6}+\frac{mc}{12},\\
\sigma(S)&=-\frac{m^3d+2mc}{3},\\
b_2^+(S)&=\frac{m^3d}{3}+\frac{mc}{6}-1,\\
b_2^-(S)&=\frac{2m^3d}{3}+\frac{5mc}{6}-1.
\end{aligned}
\tag{2}
\]

Here \(H^1(S,\mathcal O_S)=0\), hence \(b_1(S)=0\); no simple-connectedness assumption is needed for (1)–(2). The cup-product lattice

\[
\Lambda=H^2(S,\mathbb Z)/\mathrm{tors}
\]

is unimodular. Since \(m\) is odd and the canonical class is characteristic, \(A\) itself is characteristic.

## Characteristic congruence

Van der Blij's [*An invariant of quadratic forms mod 8*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/vdb.pdf), 1959, gives \(A^2\equiv\sigma(\Lambda)\pmod8\) for a characteristic vector in a unimodular lattice. Substitution of (1)–(2) yields

\[
m\bigl((m^2+3)d+2c\bigr)\equiv0\pmod{24}.
\tag{3}
\]

Because \(121\equiv1\pmod{24}\), condition (3) is equivalent to

\[
2d+c\equiv0\pmod{12}.
\tag{4}
\]

This is exactly the integrality of

\[
\chi(X,H)=\frac d6+\frac c{12}.
\]

Thus the canonical root, its primitivity, the surface signature, and the characteristic-vector congruence give no extra divisibility condition at the chosen fixed index.

## Explicit lattice admissibility

The absence of an extra congruence can be strengthened to an explicit existence statement for the relevant integral lattices.

**Proposition.** For every pair of integers \(d>0\), \(c\geq0\) satisfying (4), there is an odd unimodular lattice of the signature and ranks in (2) containing a primitive characteristic vector \(A\) of square \(md\).

**Proof.** Put

\[
p=\frac{m^3d}{3}+\frac{mc}{6}-1,\qquad
q=\frac{2m^3d}{3}+\frac{5mc}{6}-1,
\]

and use the diagonal lattice

\[
I_{p,q}=\langle1\rangle^{\oplus p}\oplus
\langle-1\rangle^{\oplus q}.
\]

The ranks are positive integers. Set

\[
k=\frac{m((m^2+3)d+2c)}{24}.
\tag{5}
\]

Condition (4), together with \(m\equiv1\pmod{24}\), makes \(k\) an integer. Moreover

\[
p-k=
\frac{m((7m^2-3)d+2c)}{24}-1>0.
\tag{6}
\]

Take a vector with \(k\) positive coordinates equal to \(3\), all its other positive coordinates equal to \(1\), and all \(q\) negative coordinates equal to \(1\). Every coordinate is odd, so the vector is characteristic. Equation (6) supplies a coordinate equal to \(1\), so it is primitive. Its norm is

\[
p-q+8k=md.
\]

This proves the claim. ∎

In particular, the subfamily

\[
d=6s,\qquad c=12,\qquad s\geq1
\tag{6a}
\]

has unbounded primitive degree while the positive second-Chern pairing is fixed. Here \(\chi(X,H)=s+1\), and the explicit lattice construction uses

\[
p=2m^3s+2m-1,\quad
q=4m^3s+10m-1,\quad
k=m(3661s+1)
\]

at \(m=121\). Thus the admissibility statement is stronger than allowing both numerical parameters to grow. This does not assert that a corresponding algebraic surface, canonical cone, or Calabi–Yau extension exists. In particular, choosing a lattice vector with the correct square does not establish that it is an ample \((1,1)\)-class on a surface of the required type.

## Primitive complement

The lattice

\[
T=A^\perp\subset\Lambda
\]

is even, because \(A\) is characteristic. Its signature is \((p-1,q)\). Primitivity of \(A\) and unimodularity of \(\Lambda\) give

\[
T^*/T\simeq\mathbb Z/(md).
\tag{7}
\]

The discriminant bilinear form has a generator with value \(-1/(md)\) in \(\mathbb Q/\mathbb Z\). The even discriminant quadratic form can be written

\[
q_T(g)=1-\frac1{md}\quad\text{in }\mathbb Q/2\mathbb Z.
\tag{8}
\]

For a direct derivation, choose \(x\in\Lambda\) with \(x\cdot A=1\), possible because \(A\) is primitive and \(\Lambda\) unimodular. The vector

\[
x-\frac{A}{md}\in T^*
\]

represents a generator. Its square is \(x^2-1/(md)\), and \(x^2\equiv x\cdot A=1\pmod2\). This proves (8); the order assertion follows from the primitive gluing with the rank-one lattice \(\mathbb ZA\).

Thus primitive degree does appear as a discriminant order, rather than disappearing from the integral theory. The explicit proposition nevertheless realizes these complements for every pair in its range. A growing discriminant cannot force a degree bound while the available lattice rank and signature also grow as in (2).

## Abstract Hodge admissibility

The preceding lattices can also carry abstract integral Hodge data with Picard rank exactly one. This does not establish that a complex surface realizes those data.

Put

\[
p_g=\frac{m^3d}{6}+\frac{mc}{12}-1,
\]

so \(p=2p_g+1\) and \(T_\mathbb R=A^\perp_\mathbb R\) has signature \((2p_g,q)\). Choose a positive real \(2p_g\)-plane \(P\subset T_\mathbb R\), and equip \(P\) with an orthogonal complex structure \(J\). Its \(+i\)-eigenspace \(W\subset P_\mathbb C\) is isotropic for the complex-bilinear extension of the intersection form and satisfies \(Q(w,\overline w)>0\) for \(w\neq0\). Define

\[
H^{2,0}=W,\qquad H^{0,2}=\overline W,\qquad
H^{1,1}=(P^\perp_\mathbb R\oplus\mathbb RA)_\mathbb C,
\]

where the perpendicular in the final expression is taken inside \(T_\mathbb R\). These data satisfy the Hodge–Riemann signs for the primitive degree-two cohomology of a surface; the distinguished class \(A\) has positive square.

For every rational vector \(x\notin\mathbb QA\), the condition \(x\in H^{1,1}\) is the proper condition that its nonzero projection to \(T_\mathbb Q\) be orthogonal to \(P\). A generic choice of \(P\) avoids all countably many such conditions. Consequently

\[
\Lambda\cap H^{1,1}=\mathbb ZA.
\tag{9}
\]

Thus the complete numerical surface invariants, the primitive canonical root, the characteristic lattice, and an abstract surface-type Hodge structure with exactly rank-one algebraic lattice remain admissible for unbounded \(d\). Algebraicity, ampleness on an actual surface, the \(N_2\) canonical embedding, and the existence of a smooth threefold extension remain separate conditions.

## Abstract Picard–Lefschetz admissibility

The explicit diagonal construction also supplies an integral basis of the primitive complement consisting of vectors of square \(-2\). Thus even a basic Picard–Lefschetz reflection requirement does not remove the admissible unbounded sequence.

Write the diagonal basis as \(e_1,\ldots,e_p,f_1,\ldots,f_q\), with \(e_i^2=1\), \(f_j^2=-1\), and

\[
A=\sum_i a_i e_i+\sum_j f_j,\qquad a_i\in\{1,3\}.
\]

Here \(q\geq3\). Take the negative differences \(f_j-f_1\), \(j\geq2\), and for each positive coordinate take

\[
r_i=
\begin{cases}
e_i+f_1+f_2-f_3,&a_i=1,\\
e_i+f_1+f_2+f_3,&a_i=3.
\end{cases}
\tag{9a}
\]

Every displayed vector is orthogonal to \(A\) and has square \(-2\). They form an integral basis of \(T\): subtracting suitable multiples of the \(r_i\) eliminates all positive coordinates, after which orthogonality to \(A\) says exactly that the remaining negative coordinates sum to zero. The negative differences form a basis of that kernel.

For each basis root \(r\), the reflection

\[
s_r(x)=x+(x\cdot r)r
\]

is an integral isometry fixing \(A\). The common invariant lattice of all these reflections is exactly \(\mathbb ZA\), since their roots span \(A^\perp\) and \(A\) is primitive. Listing every reflection twice gives a monodromy tuple with product \(1\), hence a representation of the fundamental group of a punctured \(\mathbb P^1\) with the expected local reflection type and invariant rank one.

This statement can also match the numerical node count of a hypothetical Lefschetz pencil of the sections \(S\). Its base curve has genus \(1+m^3d\). Euler characteristics of the blowup and its nodal surface fibers then force

\[
N=4m^3d+2mc+2h-2
\]

critical points. The root basis has \(R=b_2(S)-1\) elements, so the twice-listed tuple has \(2R\) factors, and

\[
N-2R=2m^3d+2h+4
\tag{9b}
\]

is nonnegative and even. Repeating additional pairs of any one reflection gives exactly \(N\) factors while preserving product \(1\) and the invariant lattice.

This constructs only an integral reflection representation and an admissible initial abstract Hodge structure. It supplies no horizontal period map, no polarized variation of Hodge structure, no Lefschetz fibration, and no algebraic threefold. Those geometric compatibility conditions are possible sources of a stronger obstruction.


## Canonical circle link

For clean integral formulas in this section, assume additionally that \(X\) is simply connected. The ample-divisor Lefschetz theorem then gives \(\pi_1(S)=0\), so \(H^2(S,\mathbb Z)=\Lambda\) is torsion-free. This assumption is not part of the unrestricted problem and is not inferred from strictness or Picard rank one.

Let \(E\) be the oriented circle bundle over \(S\) with Euler class \(-mA=-K_S\), the link of the canonical affine cone. Write

\[
R=b_2(S)-1=m^3d+mc-3.
\]

The Gysin sequence and unimodularity give

\[
\begin{array}{c|c}
j&H^j(E,\mathbb Z)\\ \hline
0,5&\mathbb Z\\
1&0\\
2&\Lambda/\mathbb Z(mA)\simeq\mathbb Z^R\oplus\mathbb Z/m\\
3&A^\perp=T\\
4&\mathbb Z/m.
\end{array}
\tag{10}
\]

In particular, the torsion order in these link groups depends on the fixed divisibility \(m\), not on \(d\). The discriminant order \(md\) in (7) is an invariant of the surface intersection pairing, rather than torsion in the link's middle cohomology.

The primitive-root circle bundle \(\widetilde E\to S\) with Euler class \(-A\) is simply connected, and \(\widetilde E\to E\) is the fiberwise degree-\(m\) covering. Hence

\[
\pi_1(E)=\mathbb Z/m.
\]

Because \(w_2(S)=A\bmod2\), both circle bundles are spin. Duan–Liang, [*Circle bundles over 4-manifolds*, arXiv:math/0502469v1](https://arxiv.org/pdf/math/0502469), Theorem 2, then gives

\[
\widetilde E\cong\#^R(S^2\times S^3)
\tag{11}
\]

in the smooth category for the present smooth base. Its rank \(R\) grows with the hypothetical primitive degree.

There are further exact characteristic-class identities. Let \(z\) generate \(H^4(E,\mathbb Z)=\mathbb Z/m\). For classes \(\alpha,\beta\in\Lambda\),

\[
\pi^*\alpha\smile\pi^*\beta=(\alpha\cdot\beta)\,z.
\]

The torsion class \(u=\pi^*A\in H^2(E,\mathbb Z)\) has order \(m\), but

\[
u^2=(md)z=0.
\tag{12}
\]

Moreover

\[
p_1(E)=\pi^*p_1(S)=0,
\tag{13}
\]

because \(p_1(S)[S]=3\sigma(S)=-m^3d-2mc\) is divisible by \(m\). The natural contact distribution has \(c_1=\pi^*c_1(S)=-m\pi^*A=0\). Thus these link characteristic classes do not supply an additional growing-order obstruction.

## Integral affine complement

There is a clean description of the actual filling intersection form under the stronger auxiliary assumption that \(X\) is simply connected and its integral cohomology is torsion-free. Neither hypothesis is silently imposed on the main problem.

Let \(U=X\setminus S\), and let \(W\subset U\) be the compact complement of an open tubular neighborhood, with boundary \(E\). It has the homotopy type of \(U\). The Gysin map

\[
i_*:H^2(S,\mathbb Z)\longrightarrow H^4(X,\mathbb Z)\simeq\mathbb Z
\]

is the functional \(\alpha\mapsto\alpha\cdot A\). It is surjective because \(A\) is primitive and \(\Lambda\) unimodular. The divisor Gysin sequence therefore yields

\[
H^2(U,\mathbb Z)=\mathbb Z/m
\]

and a short exact sequence of free groups

\[
0\longrightarrow H^3(X,\mathbb Z)
\longrightarrow H^3(U,\mathbb Z)
\longrightarrow T
\longrightarrow0.
\tag{14}
\]

All other positive-degree cohomology is zero. Equivalently,

\[
H_1(U,\mathbb Z)=\mathbb Z/m,\qquad
H_2(U,\mathbb Z)=0,\qquad
H_3(U,\mathbb Z)\simeq\mathbb Z^\mu,
\]

where

\[
\mu=R+2h+2=m^3d+mc+2h-1.
\tag{15}
\]

The compact manifold \(W\) is real six-dimensional, so its middle intersection form is alternating, not a symmetric signature form. Its radical is canonically the image of

\[
H_3(E,\mathbb Z)/\mathrm{tors}\simeq\Lambda/\mathbb ZA,
\]

of rank \(R\). To see the exact integral behavior, use the boundary sequence and Poincaré–Lefschetz duality:

\[
H_4(W,E)\simeq H^2(W)\simeq\mathbb Z/m
\]

injects onto the torsion of \(H_3(E)\), whereas \(H_2(E)\) is free. Consequently the cokernel of the middle intersection homomorphism is free. Its nondegenerate quotient is therefore unimodular. Mayer–Vietoris for \(X=W\cup N(S)\) identifies this quotient with \(H_3(X,\mathbb Z)\). Noncanonically, as alternating integral lattices,

\[
\bigl(H_3(U,\mathbb Z),I_U\bigr)
\simeq J^{\oplus(h+1)}\oplus0^{\oplus R},
\tag{16}
\]

where \(J\) is the unimodular rank-two symplectic form.

Thus the growing discriminant of \(T\) in (7) does not become a nonunimodular nonzero block of the filling's middle intersection pairing. Its surface pairing is additional data, while (16) has a growing radical. Dimension six supplies no ordinary middle-dimensional signature inequality.

## Fixed cyclic order

The cyclic cover of the affine complement in [fixed-index-extension](fixed-index-extension.md#root-and-affine-cover) has order \(m\), and its rational character multiplicities grow with \(d\). Integral representation theory by itself does not turn fixed \(m\) into a rank bound either.

For a concrete admissibility model, let

\[
C_k=L^3(m,1)\vee\bigvee^kS^3.
\]

This finite three-dimensional CW complex has

\[
\pi_1(C_k)=\mathbb Z/m,\quad H_2(C_k,\mathbb Z)=0,\quad
H_3(C_k,\mathbb Z)=\mathbb Z^{k+1}.
\]

Its universal cover is a wedge of \(1+mk\) three-spheres, and its third integral cohomology, as a \(\mathbb Z[\mathbb Z/m]\)-module, is

\[
\mathbb Z\oplus\mathbb Z[\mathbb Z/m]^{\oplus k}.
\tag{17}
\]

The first summand comes from the orientation class of the lifted lens space \(S^3\), and the remaining spheres occur in free deck-transformation orbits. Arbitrarily large \(k\) is allowed integrally, not only after tensoring with \(\mathbb C\).

Taking \(k=\mu-1\) matches the ranks and rational deck representation in the fixed-index calculation. This CW complex is not asserted to be a Stein filling, the complement \(U\), or compatible with its canonical contact boundary. It isolates the logical limitation: an obstruction would need that additional geometric compatibility, rather than merely a fixed cyclic order and the displayed integral representation.

## Remaining geometric obstruction

These calculations sharpen the location of any surviving obstruction. Primitive rank one gives the characteristic class \(A\), the cyclic discriminant group of order \(md\), and the exact surface Hodge dimensions. All these lattice and abstract Hodge requirements admit unbounded \(d\). In the simply connected case, the canonical link has fixed torsion order \(m\), a root link of the form (11), vanishing \(p_1\), and torsion square (12). Under the stated extra torsion hypothesis, the actual affine filling has the integral intersection form (16).

None of this proves existence of an actual surface or filling for the abstract admissible sequence. A smooth canonical extension could still impose constraints through its algebraic equations, integral variation data together with the contact structure, or a geometric theorem not captured here. The full canonical cone is not assumed to be a complete intersection: the usual bouquet and unimodular Seifert-form conclusions for isolated hypersurface or complete-intersection Milnor fibers cannot be imported solely from Gorensteinness or formal unobstructedness.

The strongest established conclusion is therefore limited but precise: the primitive canonical root, surface intersection lattice, abstract Picard-rank-one period condition, circle-link homology, and fixed cyclic order do not by themselves yield a uniform degree bound. The unresolved step remains realization by a canonically embedded surface with an actual smooth Calabi–Yau extension.
