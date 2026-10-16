# A section-ring trichotomy for nef cube one

Batch-forty-three transport: [character descent through a hyperconifold](cube-one-character-descent-hyperconifold.md) realizes the h⁰=1 row on a simply connected (5,20) threefold with torsion-free Picard group and full movable minimum one. The inherited Cartier class is selected by a simultaneous stabilizer-character condition; this does not classify every one-section model.

Batch-forty-two realization: the [classical quintic C₅ quotient](godeaux-cube-one-quintic-quotient.md) supplies an actual h⁰=1 example, with smooth Godeaux first divisor, Hodge pair (1,21), complete invariant section ring and full spectrum minimum one. This resolves existence of the row; general classification remains open.

## Result and scope

Let \(W\) be a smooth projective complex strict Calabi–Yau threefold: \(K_W\simeq\mathcal O_W\) and \(H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0\). Let \(H\) be an integral nef line bundle with \(H^3=1\). Write \(g:W\to Y\) for its ample-model contraction and \(H=g^*A\), with \(A\) ample Cartier. Then

\[
h^0(W,H)\in\{1,2,3\},\qquad
c_2(W)H=12h^0(W,H)-2\in\{10,22,34\}.
\tag{1}
\]

The following statements hold without a hypothesis on the first base scheme and without an elliptic-fibration hypothesis.

| Number of first sections | Entire section ring or intrinsic divisor | First base scheme on \(Y\) |
| ---: | --- | --- |
| 3 | Degree-ten hypersurface in weights \((1,1,1,2,5)\) | One reduced smooth point |
| 2 | Complete intersection of degrees \((6,6)\) in weights \((1,1,2,2,3,3)\) | An integral Gorenstein genus-two curve with a non-effective degree-one theta characteristic |
| 1 | Unique integral Gorenstein Cartier surface \(S\), with ample \(K_S\), \(K_S^2=1\), and \(p_g(S)=q(S)=0\) | The surface \(S\) |

In the three-section row, \(g\) is an isomorphism near the base point, so the first base scheme on \(W\) is also exactly that reduced point. In the two-section row, its inverse image on \(W\) may contain divisors, as in the accepted [Schoen construction](cube-one-schoen-flop-and-section-ring.md). The table classifies the entire section ring in the two- and three-section cases; it does not classify the one-section ring or assert existence of that last case.

Thus the [earlier finite-base decic theorem](cube-one-schoen-flop-and-section-ring.md) and the Schoen ring calculation fit into a general restriction. In particular, finite first base scheme is equivalent to having three first sections for a nef cube-one class. These results do not yet decide the full movable minimum of the old \((20,20)\to(18,21)\) pair, or produce an optimized drop in a small transition. The new proof below is offered for independent mathematical review.

## Passage to an ample Cartier divisor

Since \(H\) is nef with positive cube, it is big. The base-point-free theorem gives a birational contraction \(g:W\to Y\) and an ample **Cartier** divisor \(A\) with \(H=g^*A\). Integral descent follows by taking two sufficiently large consecutive generated multiples and subtracting their descended line bundles. The model \(Y\) is a canonical Gorenstein Calabi–Yau threefold, and \(g\) is crepant. These facts, including preservation of all spaces of sections, are recorded in [Liu, Lemma 6(2) and the proof of Theorem 2](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.55.pdf#page=4).

Put \(R=R(Y,A)=R(W,H)\). Rationality of the singularities, Kawamata–Viehweg vanishing, Serre duality, and the strict Calabi–Yau vanishings give

\[
H^1(Y,mA)=H^2(Y,mA)=0\quad(m\in\mathbb Z),
\qquad A^3=1.
\tag{2}
\]

Consequently \(R\) is a Cohen–Macaulay domain of dimension four. If \(r=h^0(W,H)\), Riemann–Roch and vanishing give

\[
c_2(W)H=12r-2,
\qquad
h^0(W,mH)=\frac{m^3+(6r-1)m}{6}\quad(m\ge1).
\tag{3}
\]

The nonvanishing \(r\ge1\) is standard for this setting; it follows, for example, from \(c_2(W)H\ge0\) and (3). Liu also recalls the nonvanishing explicitly in the proof of Theorem 2.

The elementary consequence of ampleness and integrality used throughout is that every member of \(|A|\) is integral and reduced. Indeed, if its divisorial cycle is \(\sum m_iD_i\), then

\[
1=A^3=\sum_i m_i(A^2D_i),
\qquad A^2D_i\in\mathbb Z_{>0}.
\tag{4}
\]

There is exactly one component with multiplicity one. The Cartier member is Cohen–Macaulay, so has no embedded associated points; generic reducedness then implies reducedness everywhere. This argument concerns the ample model. A member of \(|H|\) on \(W\) can have additional exceptional components.

## The genus-two intersection bounds the first dimension

Suppose \(r\ge2\), and choose two independent sections \(u,v\in H^0(Y,A)\). Their zero divisors are distinct integral surfaces, so they meet properly. Their scheme-theoretic intersection

\[
C=V(u,v)\subset Y
\tag{5}
\]

is a complete-intersection Gorenstein Cohen–Macaulay curve. Its degree with respect to the ample Cartier divisor \(A\) is one. Applying the same component-degree argument as in (4), now to the curve cycle, shows that \(C\) is integral and reduced.

Write \(L=A|_C\). Adjunction and the degree calculation give

\[
\deg L=1,\qquad \omega_C\simeq L^{\otimes2},
\qquad p_a(C)=2.
\tag{6}
\]

The twisted Koszul sequence and (2) show that the restriction to \(C\) is surjective in every degree, with exactly the expected kernel. Equivalently,

\[
R/(u,v)\simeq R(C,L),
\qquad h^0(C,L)=r-2.
\tag{7}
\]

For completeness, the resolution of \(\mathcal I_C(mA)\) is

\[
0\longrightarrow\mathcal O_Y((m-2)A)
\longrightarrow\mathcal O_Y((m-1)A)^{\oplus2}
\longrightarrow\mathcal I_C(mA)\longrightarrow0.
\tag{8}
\]

Equation (2) makes \(H^1(\mathcal I_C(mA))=0\) and identifies its global sections with the degree-\(m\) part of the ideal \((u,v)\). This proves (7), including the small degrees. Also \(u,v\) are a regular sequence in \(R\).

A degree-one line bundle on an integral curve of arithmetic genus two has at most one section. Here is an argument that also covers singular curves. A nonzero section has an effective Cartier zero scheme of length one. That point is smooth: its maximal ideal is generated by the local equation of the section. If every section vanishes there, removing the point leaves a degree-zero line bundle, which has at most one section on an integral proper curve. Otherwise two sections generate a pencil without base points and yield a finite degree-one map to \(\mathbb P^1\). Such a map is an isomorphism because the target is normal, contradicting arithmetic genus two. Thus (7) gives \(r\le3\), proving (1).

## Two first sections force two sextic relations

Assume \(r=2\). In (6)–(7), \(L\) is a non-effective invertible theta characteristic. The canonical bundle of an integral Gorenstein genus-two curve is base-point-free. One may apply [Catanese–Franciosi–Hulek–Reid, Theorem 3.3(b)](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf#page=9): an integral curve has no proper one-dimensional subcurve, so its numerical connectedness condition is automatic, and \(C\not\simeq\mathbb P^1\).

The canonical pencil therefore defines a finite morphism

\[
\phi:C\longrightarrow\mathbb P^1,
\qquad \deg\phi=2,
\qquad L^{\otimes2}=\phi^*\mathcal O_{\mathbb P^1}(1).
\tag{9}
\]

Both \(\phi_*\mathcal O_C\) and \(\phi_*L\) are rank-two vector bundles: they are torsion-free on the smooth target. Trace splits off \(\mathcal O\) from the former, and Euler characteristic gives its other summand. For the latter, \(\chi(C,L)=0\) gives degree \(-2\), and \(H^0(C,L)=0\) forces both summands to have negative degree. Thus

\[
\phi_*\mathcal O_C\simeq\mathcal O\oplus\mathcal O(-3),
\qquad
\phi_*L\simeq\mathcal O(-1)^{\oplus2}.
\tag{10}
\]

Let \(S=\mathbb C[x_1,x_2]\), with each \(x_i\) of degree two, using a basis of the canonical pencil. The projection formula applied separately to even and odd powers of \(L\) identifies its entire section ring as a graded \(S\)-module:

\[
R(C,L)=S\oplus y_1S\oplus y_2S\oplus zS,
\qquad \deg(y_1)=\deg(y_2)=3,\quad\deg z=6.
\tag{11}
\]

At least one of \(y_1^2,y_1y_2,y_2^2\) has a nonzero \(z\)-coefficient. Otherwise all three products belong to \(S\), and, in the fraction field of the domain \(R(C,L)\),

\[
\frac{y_1}{y_2}=\frac{y_1y_2}{y_2^2}\in\operatorname{Frac}(S),
\tag{12}
\]

contradicting the linear independence over \(\operatorname{Frac}(S)\) supplied by (11). The coefficient is a nonzero scalar by degree. Hence \(z\) is a polynomial in the \(x_i,y_i\), so those four elements generate the whole ring.

Its Hilbert series is

\[
\operatorname{Hilb}_{R(C,L)}(t)
=\frac{1+2t^3+t^6}{(1-t^2)^2}
=\frac{(1-t^6)^2}{(1-t^2)^2(1-t^3)^2}.
\tag{13}
\]

The kernel of the surjection \(\mathbb C[x_1,x_2,y_1,y_2]\to R(C,L)\) is prime of height two. There are no relations of degree less than six, and there are exactly two independent relations \(f_6,g_6\) in degree six: the degree-six dimensions of the polynomial ring and target are seven and five. These two relations are coprime. If they had a common irreducible factor, primality of the kernel would force either that factor or a cofactor into the kernel. A factor of degree strictly between zero and six would contradict the absence of lower relations; a factor of degree six would make the two relations proportional. Therefore \(f_6,g_6\) are a regular sequence. Their complete-intersection Hilbert series is (13), proving

\[
R(C,L)\simeq
\mathbb C[x_1,x_2,y_1,y_2]/(f_6,g_6).
\tag{14}
\]

Lift \(x_i,y_i\) to \(R\). Equation (7) and induction on degree show that \(u,v,x_1,x_2,y_1,y_2\) generate \(R\). Each relation in (14) lifts to an actual relation \(F_6,G_6\) in these six generators: subtract suitable multiples of \(u,v\) from a polynomial lifting the curve relation. The lifted relations are a regular sequence, since their reductions modulo the polynomial variables \(u,v\) are a regular sequence. Finally (3), or (7) with regularity of \(u,v\), gives the same Hilbert series as that complete intersection. Thus

\[
\boxed{
R(W,H)\simeq
\mathbb C[u,v,x_1,x_2,y_1,y_2]/(F_6,G_6),
\qquad \deg(u,v,x_1,x_2,y_1,y_2)=(1,1,2,2,3,3).
}
\tag{15}
\]

No special Weierstrass form of the two equations has been assumed. In particular this theorem does not identify every such threefold as an elliptic fibre product. Its first base scheme on \(Y\) is exactly \(C\), by construction.

## Three first sections force a finite base and a decic relation

Assume \(r=3\). Then (7) gives \(h^0(C,L)=1\). A third independent first section restricts to its nonzero section, whose zero scheme has length one. Thus the three first sections cut out exactly one reduced point \(p\) on \(Y\), scheme-theoretically. Their local equations generate the maximal ideal at \(p\); a three-dimensional local ring with maximal ideal generated by three elements is regular. Hence \(p\) is smooth on \(Y\).

The crepant projective morphism \(g\) is an isomorphism over a smooth neighbourhood of \(p\). Indeed a smooth target has strictly positive discrepancy for exceptional divisors, so crepancy rules out divisorial exceptional loci there. A projective small birational morphism to a smooth, hence locally factorial, target is an isomorphism: a relatively ample divisor descends as a Cartier divisor and cannot have positive degree on a contracted curve. Therefore the first base scheme on \(W\) is also one reduced smooth point.

Here is the full ring deduction, now without assuming finite base in advance. If \(z_1,z_2,z_3\) are the three first generators, they form a regular sequence in \(R\), and (3) gives

\[
\operatorname{Hilb}_R(t)
=\frac{1-t^{10}}{(1-t)^3(1-t^2)(1-t^5)},
\qquad
\operatorname{Hilb}_{R/(z_1,z_2,z_3)}(t)
=\frac{1-t^{10}}{(1-t^2)(1-t^5)}.
\tag{16}
\]

The quotient is Cohen–Macaulay of dimension one, with projective scheme the reduced point \(p\) and an invertible weight-one sheaf there. Depth one makes its map to the graded section algebra of that point injective. Trivializing the fibre identifies the latter algebra with \(\mathbb C[t]\). Its Hilbert function in (16) is one exactly in the degrees in the semigroup \(\langle2,5\rangle\). Therefore the quotient is \(\mathbb C[t^2,t^5]\).

Lifting the degree-two and degree-five generators and using induction on degree generates all of \(R\). The resulting weighted polynomial ring has a prime height-one kernel, hence a principal kernel; (16) determines its degree. Consequently

\[
\boxed{
R(W,H)\simeq
\mathbb C[z_1,z_2,z_3,T,\theta]/(F_{10}),
\quad \deg(z_1,z_2,z_3,T,\theta)=(1,1,1,2,5),
\quad F_{10}\bmod(z_1,z_2,z_3)=\theta^2-T^5
}
\tag{17}
\]

after rescaling. This proves the asserted generalization of the finite-base theorem. Conversely, the other two rows have positive-dimensional base schemes already on \(Y\), whose inverse images are contained in the base scheme on \(W\). They cannot have finite first base scheme.

## The remaining one-section case

If \(r=1\), let \(S\) be the unique member of \(|A|\). Equation (4) proves that it is integral; it is Gorenstein because it is Cartier in the Gorenstein threefold \(Y\). Adjunction gives

\[
K_S=A|_S\text{ ample},\qquad K_S^2=1.
\tag{18}
\]

The exact sequences of \(S\), together with (2), give

\[
p_g(S)=h^0(S,K_S)=h^0(Y,A)-1=0,
\qquad q(S)=h^1(S,\mathcal O_S)=0,
\qquad\chi(\mathcal O_S)=1.
\tag{19}
\]

Thus \(S\) has the numerical invariants of a Godeaux surface. No smoothness or normality of this surface is inferred from the preceding argument. In this case the threefold Hilbert function is \(h^0(W,mH)=(m^3+5m)/6\), but a Hilbert function alone does not identify the ring.

## Consequence for the movable-minimum problem

An integral big movable class of volume one can be made nef on a smooth Calabi–Yau minimal model, so its section ring falls under this theorem. To exclude full movable minimum one in a birational class, it therefore suffices to exclude all three mechanisms: a canonical weighted decic with a crepant smooth model, a canonical weighted sextic complete intersection with a crepant smooth model, and the one-section case above. Excluding only the decic or only the Schoen fibre-product presentation is insufficient.

The Chern test is now exact: on the nef model a candidate must have pairing \(10\), \(22\), or \(34\). This is a condition on the nef model; Chern pairings change under flops, so it cannot be applied to one chosen chamber as a global exclusion without a further argument. Nothing here supplies such an exclusion for the old compact pair.

For this note, the new Hilbert-series identities and the first hundred coefficients were checked exactly. This algebra check supports the displayed arithmetic; the geometric arguments above are separate and await independent review.
