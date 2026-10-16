# A cube-one Schoen flop and its section ring

Batch-forty-one generalization: the [nef cube-one trichotomy](cube-one-section-ring-trichotomy.md) proves that two first sections always give the entire weighted (6,6) ring, without a Schoen hypothesis, and three first sections automatically give one reduced smooth base point and the decic ring. A third possible one-section row has a Godeaux-type integral Gorenstein divisor; its existence is not asserted.

Batch-forty extension: [projective semistable Schoen resolutions](reducible-schoen-cube-one-small-transport.md) also have full movable minimum one, including reducible and common singular fibres. A klt contraction replaces the old supporting-divisor argument, and compatible partial nodal contractions and their smoothings preserve minimum one. The old compact pair is excluded from direct identification with this fibre-product class by Euler number.

## Result and scope

Let \(X=B_1\times_{\mathbb P^1}B_2\) be a general smooth Schoen threefold. Assume that the rational elliptic surfaces have sections, only irreducible nodal singular fibres, and disjoint discriminant sets. A single projective ordinary flop produces a smooth Calabi–Yau model \(X^+\) with an integral nef line bundle \(L\) satisfying

\[
L^3=1,\qquad h^0(X^+,L)=2,\qquad c_2(X^+)L=22.
\tag{1}
\]

Consequently the **full** integral big movable minimum of this Schoen threefold is

\[
\boxed{\mu_{\mathrm{mov}}(X)=1.}
\tag{2}
\]

This conclusion allows every integral movable class and every smooth Calabi–Yau flop model. It does not require an exhaustion of their nef cones: the constructed class attains the universal positive-integer lower bound.

The entire section ring of \(L\) is a weighted complete intersection of type \((6,6)\) in \(\mathbb P(1,1,2,2,3,3)\). Its first complete system has two fixed surfaces. Thus cube one does **not** force the finite first base scheme used in the earlier [genus-two criterion](small-decic-full-movable-spectrum.md).

Conversely, under that finite-base hypothesis, this note identifies the entire section ring as a degree-ten hypersurface ring in \(\mathbb P(1,1,1,2,5)\). These are two different global cube-one mechanisms. The original \((20,20)\to(18,21)\) pair remains unresolved, as does optimized monotonicity for arbitrary small transitions. No new transition counterexample is claimed. The new deductions below await independent mathematical review.

## The section curve and its projective flop

Write \(f_i:B_i\to\mathbb P^1\) for the elliptic maps, choose sections \(C_i\subset B_i\), and let \(F_i\) denote a fibre. Put

\[
S_1=p_2^{-1}(C_2)\simeq B_1,\qquad
S_2=p_1^{-1}(C_1)\simeq B_2,\qquad
F=p_1^*F_1=p_2^*F_2,
\qquad C=S_1\cap S_2\simeq\mathbb P^1.
\tag{3}
\]

The intersection is transverse, including over a nodal fibre: the sections meet the smooth locus of each elliptic surface. Since \(K_{B_i}=-F_i\), adjunction gives \(S_i|_{S_i}=K_{B_i}\). Therefore

\[
N_{C/X}\simeq\mathcal O_{\mathbb P^1}(-1)^{\oplus2},
\qquad
S_1C=S_2C=-1,\qquad FC=1.
\tag{4}
\]

Consider the two integral divisors

\[
M=S_1+S_2+F
   =S_1+p_1^*(C_1+F_1),
\qquad
N=S_1+S_2+2F.
\tag{5}
\]

On \(B_1\), the divisor \(C_1+F_1\) is nef and has exactly one null curve, namely \(C_1\). Indeed its intersection with \(C_1\) is zero; every other horizontal curve has positive fibre degree and nonnegative intersection with \(C_1\), while an irreducible fibre has intersection one. Similarly \(C_1+2F_1\) is ample, by the surface Nakai criterion.

The divisor \(N\) is nef and its only null curve is \(C\). On \(S_1\) its restriction is \(C_1+F_1\). For a curve outside \(S_1\) that maps onto a curve of \(B_1\), the expression \(N=S_1+p_1^*(C_1+2F_1)\) gives strictly positive intersection. A curve in a fibre of \(p_1\) is the whole irreducible fibre and meets the section \(S_1\) positively.

The nonzero mixed intersections needed here are

\[
S_1^2S_2=S_1S_2^2=-1,\qquad S_1S_2F=1;
\qquad S_i^3=S_i^2F=F^2=0.
\tag{6}
\]

Thus \(N^3=6\), \(M^3=0\), and \(MC=-1\). The base-point-free theorem applied to \(N\) gives a projective small contraction whose exceptional locus is exactly \(C\). It is an ordinary node contraction by (4), and its other projective small resolution is the ordinary flop

\[
X\dashrightarrow X^+.
\tag{7}
\]

Projective floppability of these section products is also part of [Namikawa, Proposition 1.1, *On the birational structure of certain Calabi–Yau threefolds*](https://doi.org/10.1215/kjm/1250519897), used in the earlier [Schoen flop analysis](schoen-flop-small-transition.md). The explicit supporting divisor above identifies the precise single curve needed here.

## Global nefness after the flop

Let \(p:\widetilde X\to X\) blow up \(C\), let \(Q\simeq\mathbb P^1\times\mathbb P^1\) be its exceptional divisor, and let \(q:\widetilde X\to X^+\) contract the other ruling. Let \(L\) be the strict transform of \(M\). The ordinary-flop identities are

\[
q^*L=p^*M-Q,\qquad
L\cdot C^+=1,\qquad
L^3=M^3-(MC)^3=1.
\tag{8}
\]

Here \(C^+\) is the new exceptional curve. Nefness requires all curves, not just section products, and follows directly from the common blowup.

Suppose first that \(\Gamma\subset X\) is a curve distinct from \(C\) and not contained in \(S_1\), and let \(\widetilde\Gamma\) be its strict transform. The total transform of the smooth divisor \(S_1\) is \(p^*S_1=\widetilde S_1+Q\). Since \(\widetilde\Gamma\not\subset\widetilde S_1\),

\[
S_1\Gamma\ge Q\widetilde\Gamma,
\qquad
M\Gamma=S_1\Gamma+p_1^*(C_1+F_1)\Gamma
\ge Q\widetilde\Gamma.
\tag{9}
\]

Equation (8) therefore gives \(L\Gamma^+\ge0\), including curves with arbitrary tangency to the flop centre.

For curves contained in \(S_1\), the blowup restricts to an isomorphism \(\widetilde S_1\simeq S_1\), because \(C\) is Cartier on that surface. Moreover

\[
M|_{S_1}=C_1,
\qquad Q|_{\widetilde S_1}=C_1,
\qquad (q^*L)|_{\widetilde S_1}=0.
\tag{10}
\]

Thus \(L\) has degree zero on every curve of the transformed surface \(S_1^+\). The same assertion holds for \(S_2^+\). All curves on \(X^+\) other than \(C^+\) arise in these two cases, and \(LC^+=1\). Hence \(L\) is nef. Its positive cube makes it big.

Each \(S_i^+\) is obtained from the rational elliptic surface \(B_i\) by blowing down its chosen section. It is a smooth degree-one del Pezzo surface, and the two transformed surfaces are disjoint. This follows on \(Q\): their intersections with \(Q\) are two distinct curves in the ruling contracted by \(q\).

Every integral big movable divisor on a smooth Calabi–Yau threefold has a nef transform on a smooth minimal model, so its volume is a positive integral cubic intersection. The constructed nef class has cube one. This proves (2), on \(X\) and under the natural identification on every smooth flop model. No assertion that the displayed class is the only minimizer is needed or made.

## The entire Schoen section ring

Write \(h:X\to\mathbb P^1\) for the common elliptic-product map. Choose Weierstrass coordinates on each rational elliptic surface, with the chosen section as zero section. The two equations have coefficients

\[
A_{i,4}(u_0,v_0),\qquad B_{i,6}(u_0,v_0),
\qquad i=1,2,
\tag{11}
\]

of degrees four and six. In characteristic zero the equations can be put in the short form \(y_i^2=x_i^3+A_{i,4}x_i+B_{i,6}\) on the affine complement of the zero section.

For \(m\ge1\), the pole basis on an integral Weierstrass fibre gives

\[
(f_i)_*\mathcal O_{B_i}(mC_i)
=\bigoplus_{\substack{a\ge0,\ b\in\{0,1\}\\2a+3b\le m}}
\mathcal O_{\mathbb P^1}(-2a-3b).
\tag{12}
\]

The basis elements are \(x_i^ay_i^b\). Their pole orders are \(2a+3b\), and the equation reduces every higher power of \(y_i\). These orders are exactly \(0,2,3,4,\ldots,m\), each once, giving the required rank \(m\). The fundamental Weierstrass line bundle is \(\mathcal O_{\mathbb P^1}(1)\), which gives the displayed twists. The same basis works at the irreducible nodal fibres. Positive degree on each integral genus-one fibre makes the first higher direct image vanish, so cohomology and base change apply.

Since \(\mathcal O_X(mM)=p_1^*\mathcal O(mC_1)\otimes p_2^*\mathcal O(mC_2)\otimes h^*\mathcal O(m)\), flat base change and the projection formula identify its pushforward with the tensor product of the two bundles in (12), twisted by \(\mathcal O(m)\). Its sections have the basis

\[
u^ev^f x_1^ay_1^b x_2^cy_2^d,
\qquad b,d\in\{0,1\},
\qquad e+f+2a+3b+2c+3d=m.
\tag{13}
\]

These symbols can be realized as actual global sections: if \(s_i\) cuts out \(S_i\), then the degree-one sections are \(u=s_1s_2u_0\), \(v=s_1s_2v_0\). The section \(x_i\) of degree two is the pullback of the corresponding Weierstrass section, multiplied by the square of the section of the other surface; similarly for \(y_i\) in degree three. The Weierstrass identities consequently give homogeneous equations of degree six in these global sections.

The independent basis (13), in every degree, proves an isomorphism of graded rings

\[
\begin{aligned}
R(X^+,L)=R(X,M)
\simeq\mathbb C[u,v,x_1,x_2,y_1,y_2]\big/
\big(&y_1^2-x_1^3-A_{1,4}(u,v)x_1-B_{1,6}(u,v),\\
&y_2^2-x_2^3-A_{2,4}(u,v)x_2-B_{2,6}(u,v)\big),
\end{aligned}
\tag{14}
\]

with weights \((1,1,2,2,3,3)\). Equality of the two section rings uses the codimension-one isomorphism of the flop. This is a full ring calculation, rather than a comparison of finitely many dimensions.

It follows that

\[
\operatorname{Hilb}_{R(X^+,L)}(t)
=\frac{(1-t^6)^2}{(1-t)^2(1-t^2)^2(1-t^3)^2},
\qquad
h^0(X^+,mL)=\frac{m^3+11m}{6}\quad(m\ge1).
\tag{15}
\]

The cubic coefficient independently confirms volume one. Kawamata–Viehweg vanishing and Riemann–Roch then give the Chern pairing in (1).

In degree one there are only the two sections \(u,v\), and on the original model

\[
|M|=S_1+S_2+|F|.
\tag{16}
\]

Both fixed surfaces survive strict transform. The transformed pencil \(|F|\) has the new curve \(C^+\) as base curve: a general old fibre meets \(C\) once, and its strict transform contains the other ruling after the flop. Thus the first system of this nef, big cube-one class has divisorial base locus. Higher multiples are semiample; a fixed divisor in the first system does not make the asymptotic class nonmovable.

The model \(\operatorname{Proj}R(X^+,L)\) in (14) has the two contracted degree-one del Pezzo surfaces over the two endpoints of its base curve \(u=v=0\). No smoothing of this contraction is required for the result.

## The finite-base case forces a decic ring

There is a complementary classification under exactly the first-system hypothesis used previously.

**Proposition.** Let \(W\) be a smooth projective strict Calabi–Yau threefold, and let \(H\) be an integral nef line bundle with \(H^3=1\). If the base scheme of \(|H|\) is finite, then

\[
R(W,H)\simeq
\mathbb C[z_1,z_2,z_3,T,\theta]/(F_{10}),
\qquad \deg(z_i,T,\theta)=(1,2,5),
\tag{17}
\]

where the degree notation assigns weight one to each \(z_i\), and, after rescaling,

\[
F_{10}\bmod(z_1,z_2,z_3)=\theta^2-T^5.
\tag{18}
\]

The polarized ample model is therefore a canonical degree-ten weighted hypersurface. Its weight-one system has exactly one reduced base point, lying in its smooth locus.

**Proof.** The [finite-base proposition](small-decic-full-movable-spectrum.md) already proves

\[
h^0(W,H)=3,\qquad c_2(W)H=34,
\qquad \operatorname{Bs}|H|=\{p\}\text{ reduced}.
\tag{19}
\]

Its argument uses the cube-one intersection of three general first sections, and not a classification of weighted hypersurfaces.

The base-point-free theorem gives a birational contraction \(g:W\to Y\) and an ample **Cartier** line bundle \(A\) on \(Y\) such that \(H=g^*A\). For the integral descent, use two sufficiently large consecutive generated multiples: both descend, and their difference descends \(H\). This argument and the canonical Calabi–Yau nature of \(Y\) are recorded explicitly in [Liu, Lemma 6(2) and the proof of Theorem 2](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.55.pdf#page=4). In particular \(Y\) has rational singularities, \(g_*\mathcal O_W=\mathcal O_Y\), and \(R^{>0}g_*\mathcal O_W=0\).

The morphism \(g\) is an isomorphism near \(p\). Otherwise its connected fibre through \(p\) would contain a curve, and every section of \(H=g^*A\) would vanish along that fibre, contradicting the finite base scheme. A proper birational map to a normal variety is an isomorphism near a zero-dimensional fibre. Hence the three first sections cut out one reduced smooth point on \(Y\) as well.

Write \(R=R(Y,A)=R(W,H)\). Vanishing for positive multiples, Serre duality for negative multiples, and the strict Calabi–Yau vanishings at degree zero give \(H^1(Y,mA)=H^2(Y,mA)=0\) for every integer \(m\). Thus \(R\) is a Cohen–Macaulay ring of dimension four. Riemann–Roch gives

\[
h^0(W,mH)=\frac{m^3+17m}{6}\quad(m\ge1),
\qquad
\operatorname{Hilb}_R(t)=
\frac{1-t^{10}}{(1-t)^3(1-t^2)(1-t^5)}.
\tag{20}
\]

Let \(z_1,z_2,z_3\) be a basis of \(R_1\). Their ideal has height three, because its projective zero scheme is the one point. They are consequently a regular sequence. The quotient

\[
Q=R/(z_1,z_2,z_3)
\quad\text{is Cohen–Macaulay of dimension one},
\qquad
\operatorname{Hilb}_Q(t)=\frac{1-t^{10}}{(1-t^2)(1-t^5)}.
\tag{21}
\]

Its projective scheme is that reduced point, with an invertible weight-one sheaf. Depth one removes all elements supported only at the irrelevant ideal. Thus the natural map from \(Q\) to the graded section algebra of this point is injective. After trivializing its one-dimensional fibre, that algebra is \(\mathbb C[t]\). The Hilbert function in (21) has a one-dimensional component exactly in the degrees belonging to the semigroup generated by two and five. Therefore

\[
Q=\mathbb C[t^2,t^5]
\simeq\mathbb C[T,\theta]/(\theta^2-T^5).
\tag{22}
\]

Lift the two generators to degrees two and five in \(R\). Induction on degree, subtracting polynomials in these lifts modulo \((z_1,z_2,z_3)\), shows that the five displayed generators generate all of \(R\). The resulting map from the weighted polynomial ring has a prime ideal of height one as kernel, hence a principal kernel. The Hilbert series (20) forces its generator to have degree ten. Reduction modulo the three weight-one variables yields (18).

The relation excludes the isolated weight-two and weight-five orbifold points of \(\mathbb P(1,1,1,2,5)\). Its intersection with \(z_1=z_2=z_3=0\) is the unique weighted point \(\theta^2=T^5\), where both remaining coordinates are nonzero. It is smooth, also directly from the derivative with respect to \(\theta\). This proves the proposition. \(\square\)

The preceding genus-two construction therefore has a global algebraic form: blowing up the unique first base point resolves the weight-one map of a canonical decic. This implication uses the finite-base hypothesis throughout.

## Consequence for a cube-one exclusion

The two proved possibilities differ already in their Hilbert functions:

| Constructed class or hypothesis | \(h^0(H)\) | \(c_2H\) | Section-ring presentation | First base scheme |
| --- | ---: | ---: | --- | --- |
| Finite-base cube-one class | 3 | 34 | Degree ten in weights \((1,1,1,2,5)\) | One reduced point |
| The single-flop Schoen class | 2 | 22 | Degrees \((6,6)\) in weights \((1,1,2,2,3,3)\) | Contains two fixed del Pezzo surfaces |

A proof that a given threefold cannot support the finite-base genus-two construction excludes only the first row. The second row is realized on a compact smooth Calabi–Yau threefold and attains the full movable minimum. Consequently a proposed global exclusion of cube one must also control first systems with positive-dimensional base locus, or prove that such a class cannot occur in its particular birational class.

The table is not asserted to classify all cube-one classes. In particular no general assertion about classes with one section, or about every possible two-section ring, is made. Establishing the minimum on the earlier compact pair still requires an argument that addresses all of its integral big movable classes.
