# Boundedness of a nef isotropic K3 cap

Date: 2026-10-27. Status: complete deduction from the fibred Calabi–Yau boundedness theorem cited below. The bounds are qualitative. This note treats cap Hodge numbers and the multiplicity of an isotropic normal class; it does not prove boundedness of arbitrary smooth Calabi–Yau threefolds.

## Statement

Let \(V\) be a smooth connected projective complex threefold with

\[
h^1(V,\mathcal O_V)=h^2(V,\mathcal O_V)=0,
\]

and let \(S\in|-K_V|\) be a smooth K3 surface. Write

\[
L=\mathcal O_V(S)=\omega_V^{-1},
\qquad
N=L|_S.
\]

Assume that \(N\) is nef and not big. Then the following assertions hold.

1. The complete system \(|L|\) is base point free and \(L^3=0\).
2. If \(N\equiv0\), then \(N\simeq\mathcal O_S\), and \(|L|\) defines a connected K3 fibration \(f:V\to\mathbb P^1\), with \(S\) a reduced fibre and \(f_*\omega_{V/\mathbb P^1}\simeq\mathcal O_{\mathbb P^1}(1)\).
3. Otherwise \(N\simeq\mathcal O_S(mF)\), where \(F\) is the primitive fibre class of an elliptic pencil on \(S\) and \(m\ge1\). The anticanonical morphism has two-dimensional image and, after Stein factorization, is a genus-one fibration.
4. All Betti numbers over \(\mathbb Q\) and all Hodge numbers of \(V\) are uniformly bounded across this class of caps.
5. The integer \(m\) in assertion 3 is also uniformly bounded.

The constants do not depend on the polarization degree of \(S\), the cap \(V\), or a chosen fibration. No rational-connectedness hypothesis on \(V\) is used.

## Base point freeness

For a nef divisor on a projective surface, bigness is equivalent to positive square. Thus \(N^2=0\).

On a complex K3 surface a numerically trivial line bundle is trivial: the Picard group embeds as a torsion-free lattice in integral cohomology, and its intersection form is nondegenerate. If \(N\not\equiv0\), the standard description of a nef square-zero K3 line bundle gives

\[
N\simeq\mathcal O_S(mF),\qquad
h^0(S,N)=m+1,\qquad
h^1(S,N)=m-1,\qquad
h^2(S,N)=0,
\tag{1}
\]

with \(|F|\) an elliptic pencil and \(m\ge1\). In particular \(N\) is globally generated in both cases. See [Huybrechts, *Lectures on K3 Surfaces*, Chapter 2, Proposition 3.10 and its proof](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), together with Remark 3.13(i) for primitivity of the fibre class. The cohomology in (1) follows from \(h^0(mF)=m+1\) and K3 Riemann–Roch.

The divisor sequence is

\[
0\longrightarrow\mathcal O_V
\xrightarrow{\cdot s_S} L
\longrightarrow N
\longrightarrow0.
\tag{2}
\]

Because \(H^1(V,\mathcal O_V)=0\), the restriction map on global sections is surjective. At every point of \(S\), a section of \(N\) which does not vanish lifts to a section of \(L\). Outside \(S\), the defining section \(s_S\) is nonzero. Therefore \(|L|\) is base point free.

Also

\[
L^3=N^2=0.
\tag{3}
\]

The effective divisor \(S\) is nonempty, so \(L\) is not numerically trivial: \(L\cdot H^2>0\) for an ample divisor \(H\) on \(V\). Consequently the image of the morphism defined by \(|L|\) has dimension one or two.

## Trivial normal class

If \(N\simeq\mathcal O_S\), equation (2) gives \(h^0(V,L)=2\). The anticanonical morphism is

\[
f:V\longrightarrow\mathbb P^1,
\qquad
L\simeq f^*\mathcal O_{\mathbb P^1}(1),
\tag{4}
\]

and the zero divisor of \(s_S\) is a scheme-theoretic fibre equal to the smooth reduced irreducible surface \(S\).

The fibres of \(f\) are connected. Indeed, in the Stein factorization \(V\to C\to\mathbb P^1\), a finite map \(C\to\mathbb P^1\) of degree greater than one would make the displayed fibre either a sum of fibres over distinct points or a fibre with multiplicity greater than one. Both possibilities contradict the fact that this fibre is the reduced irreducible divisor \(S\).

A general fibre \(T\) is smooth. Adjunction gives \(K_T\simeq\mathcal O_T\). The sequence

\[
0\longrightarrow\omega_V
\longrightarrow\mathcal O_V
\longrightarrow\mathcal O_T
\longrightarrow0
\]

and Serre duality give \(H^1(T,\mathcal O_T)=0\). Thus the smooth fibres are K3 surfaces. Finally,

\[
\omega_{V/\mathbb P^1}
\simeq f^*\mathcal O_{\mathbb P^1}(1),
\qquad
f_*\omega_{V/\mathbb P^1}
\simeq\mathcal O_{\mathbb P^1}(1),
\tag{5}
\]

where the second equality uses \(f_*\mathcal O_V=\mathcal O_{\mathbb P^1}\). In particular the Hodge line bundle has degree one. No estimate for the number or type of singular fibres is needed below.

## Nonzero isotropic normal class

Suppose \(N=mF\ne0\). For any ample divisor \(H\) on \(V\),

\[
L^2\cdot H=N\cdot H|_S>0.
\tag{6}
\]

Together with (3) and base point freeness, this shows that the anticanonical image has dimension two. Let \(g:V\to Z\) be the connected-fibre morphism in its Stein factorization. Then \(Z\) is a normal projective surface, and \(L\) is the pullback of an ample line bundle on \(Z\).

The general fibre \(C\) is a smooth connected curve. Over a smooth point of the base, adjunction for the fibre gives \(K_C\simeq K_V|_C\simeq\mathcal O_C\), so \(C\) has genus one. This construction does not supply a section.

## Anticanonical double cover

The following step only requires \(L=-K_V\) to be base point free and not big, together with \(h^1(\mathcal O_V)=h^2(\mathcal O_V)=0\).

Choose a smooth divisor \(B\in|2L|\), which exists by Bertini. Smoothness here allows a disjoint union of components. Form the finite flat double cover

\[
\pi:Y=\operatorname{Spec}_V
\bigl(\mathcal O_V\oplus L^{-1}\bigr)
\longrightarrow V,
\tag{7}
\]

whose multiplication is defined by the section cutting out \(B\). The variety \(Y\) is smooth and projective. The double-cover canonical formula and the trace decomposition give

\[
K_Y\simeq\pi^*(K_V+L)\simeq\mathcal O_Y,
\qquad
\pi_*\mathcal O_Y
\simeq\mathcal O_V\oplus\omega_V.
\tag{8}
\]

Because \(K_V=-S\) and \(S\) is nonempty, \(h^0(V,K_V)=0\). Hence \(h^0(Y,\mathcal O_Y)=1\), so \(Y\) is connected. Serre duality and the cap vanishings give

\[
h^1(Y,\mathcal O_Y)=h^2(Y,\mathcal O_Y)=0.
\tag{9}
\]

Thus \(Y\) is a smooth Calabi–Yau threefold in the cohomological sense.

Compose \(\pi\) with the anticanonical morphism of \(V\), and take Stein factorization. Its connected-fibre part

\[
Y\longrightarrow Z'
\tag{10}
\]

has normal projective base of dimension one or two. It is therefore a nontrivial fibration.

[Engel–Filipazzi–Greer–Mauri–Svaldi, *Boundedness of some fibered \(K\)-trivial varieties*, Corollary 8.3, also stated as Corollary 1.2](https://arxiv.org/html/2507.00973v1#S8), proves that Calabi–Yau threefolds admitting a fibration form a bounded family. Their Definition 2.1(CY) requires trivial canonical class and vanishing intermediate holomorphic forms; no simply-connectedness assumption is imposed. Equations (8)–(10), Hodge symmetry, and smoothness verify the hypotheses. The dimension-three corollary is unconditional; the conjectural statements elsewhere in that paper are not used here.

It follows that all the covers \(Y\) above lie in a bounded family. After finite stratification of a bounding family, its smooth fibres occur in finitely many smooth proper families over smooth connected bases. Their integral cohomology groups, and therefore their Betti numbers with either \(\mathbb Q\) or \(\mathbb F_2\) coefficients, are locally constant. In particular there are finite constants

\[
C_{\mathbb Q}\ge\sum_k b_k(Y;\mathbb Q),
\qquad
C_2\ge\sum_k b_k(Y;\mathbb F_2)
\tag{11}
\]

valid for every cover constructed here.

## Cap Hodge bound

For a degree-two map between smooth projective varieties, Gysin pushforward satisfies

\[
\pi_*\pi^*=2\,\mathrm{id}
\quad\text{on }H^k(V,\mathbb Q).
\tag{12}
\]

This identity follows from the projection formula and the degree of \(\pi\); ramification does not affect it. Therefore pullback injects \(H^k(V,\mathbb Q)\) into \(H^k(Y,\mathbb Q)\) as a Hodge structure. In particular,

\[
b_k(V;\mathbb Q)\le b_k(Y;\mathbb Q),
\qquad
h^{p,q}(V)\le h^{p,q}(Y).
\tag{13}
\]

Equation (11) proves the asserted uniform bounds for the cap. This conclusion concerns numerical topological and Hodge invariants; no algebraic boundedness or finiteness of diffeomorphism types of the quotient varieties \(V\) is asserted.

## Isotropic multiplicity bound

Assume now \(N=mF\ne0\). The same cover also bounds \(m\).

Equations (1) and (2), together with the cap vanishings, yield

\[
h^0(V,L)=m+2,\qquad
h^1(V,L)=m-1,\qquad
h^2(V,L)=0.
\tag{14}
\]

Apply Serre duality to \(L^{-2}\), using \(K_V=-L\), and then use

\[
0\longrightarrow L^{-2}
\longrightarrow\mathcal O_V
\longrightarrow\mathcal O_B
\longrightarrow0.
\]

The result is

\[
h^0(B,\mathcal O_B)=1,\qquad
q(B)=m-1,\qquad
p_g(B)=m+2.
\tag{15}
\]

For the first equality, \(H^1(V,L^{-2})\simeq H^2(V,L)^*=0\). For the last equality, use also \(H^3(V,\mathcal O_V)=H^0(V,K_V)^*=0\). Thus the smooth surface \(B\) is connected and \(\chi(\mathcal O_B)=4\).

Adjunction gives \(K_B=L|_B\), so \(K_B^2=2L^3=0\). The surface Noether formula then gives

\[
e(B)=48,
\qquad
\sum_k b_k(B;\mathbb Q)
=e(B)+8q(B)
=40+8m.
\tag{16}
\]

Let \(\tau\) be the deck involution of \(Y\). Its fixed locus is exactly the ramification divisor, which is isomorphic to \(B\). Smith's inequality applies to this smooth involution:

\[
\sum_k b_k(B;\mathbb F_2)
\le\sum_k b_k(Y;\mathbb F_2).
\tag{17}
\]

For a precise statement applicable to holomorphic involutions, see [Billi–Fu–Grossi–Kharlamov, *On maximality of involutions of hyper-Kähler manifolds and punctual Hilbert schemes of surfaces*, Theorem 1.1](https://arxiv.org/html/2509.17939v2#S1.SS1). That theorem is the general Smith inequality and does not require the ambient space to be hyper-Kähler.

The universal coefficient theorem gives \(b_k(B;\mathbb Q)\le b_k(B;\mathbb F_2)\). Combining (11), (16), and (17),

\[
40+8m\le C_2,
\qquad
m\le\left\lfloor\frac{C_2-40}{8}\right\rfloor.
\tag{18}
\]

The use of mod-two Betti numbers on the covering space is essential in this argument; a bound only for rational Betti numbers would not by itself justify Smith's inequality. Boundedness of the family of covers supplies the required stronger bound.

If \(N=0\), a general \(B\in|2L|\) is instead the disjoint union of two smooth K3 fibres of (4). Its total rational Betti number is \(48\), consistent with the same covering mechanism, but the connected-surface calculation (15) is not used in that case.

## Scope

Together with [the big-cap boundedness result](cap-boundedness.md), this gives a qualitative uniform cap Hodge bound whenever the anticanonical K3 normal class is nef: a nef class of positive square lies in the big-cap case, while square zero is covered here. The existence of at least two anticanonical sections in the positive-square case follows from (2) and K3 Riemann–Roch.

For non-big nef normals, the stronger result (18) also prevents unbounded multiples of a fixed primitive elliptic class. It does not bound the mutual intersection \(F_1\cdot F_2\) of two different primitive elliptic classes used by two caps, even when both multiplicities are bounded. It also does not treat a non-nef normal class, bound the number of components in a semistable central fibre, or establish a global bound for arbitrary Calabi–Yau threefolds.
