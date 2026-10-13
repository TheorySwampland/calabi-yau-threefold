# Simple connectedness in degree sixteen

Status: new geometric deduction, pending review. This note proves the fundamental-group and primitive-polarization inputs in the Tonoli degree-sixteen extension counterexample. The negative tangent-cohomology input is proved separately in the linked computation note.

## Result

**Proposition.** Let \(X\) be a smooth strict complex projective Calabi–Yau threefold with \(\rho(X)=1\). Suppose that a very ample line bundle \(H\) satisfies

\[
H^3=16,\qquad h^0(X,H)=7.
\]

Then \(X\) is simply connected. Moreover \(H\) is primitive and \(\operatorname{Pic}(X)=\mathbb Z[H]\).

The primitive conclusion uses Riemann–Roch as well as the degree: \(16\) alone does not exclude a square divisibility of the polarization.

## The possible double cover

[Livorni–Sommese, Theorem (1.1), printed pp. 551–552](https://numdam.org/item/ASNSP_1986_4_13_4_537_0.pdf#page=16), gives

\[
|\pi_1(X)|\le
\frac{3^2+3-2}{3(6+1)-16}=2.
\tag{1}
\]

Assume for a contradiction that the universal cover \(p:\widetilde X\to X\) has degree two. It is a projective étale cover, and \(\widetilde X\) is again a strict Calabi–Yau threefold: simple connectedness gives \(H^1(\mathcal O_{\widetilde X})=0\), and Serre duality gives \(H^2(\mathcal O_{\widetilde X})=0\). Put \(L=p^*H\). Kodaira vanishing and étale Riemann–Roch give

\[
L^3=32,\qquad h^0(\widetilde X,L)=14.
\tag{2}
\]

The complete linear series of \(L\) is globally generated and defines a finite birational morphism to its image in \(\mathbb P^{13}\). Finiteness follows from ampleness. For the birational assertion, use the argument in the proof of the cited Livorni–Sommese theorem. The normalization \(Z\) of the image is an intermediate normal cover of \(X\), because the original seven sections defining the embedding of \(X\) are a base-point-free subsystem. Thus both maps \(\widetilde X\to Z\to X\) are étale. If their degrees are \(a,b\), all sections of \(L\) descend to \(Z\) by the definition of the complete-series image. Kodaira vanishing and étale Riemann–Roch would then give

\[
ab\,h^0(X,H)=h^0(\widetilde X,L)
=h^0(Z,H|_Z)=b\,h^0(X,H),
\]

so \(a=1\). Here \(H|_Z\) denotes the pullback of \(H\) from \(X\).

## The pullback is very ample

Take two general members of \(|L|\), with smooth connected intersection \(C\). Bertini applies to this globally generated ample series. Adjunction gives

\[
\deg(L|_C)=32,\qquad g(C)=33.
\tag{3}
\]

The Koszul sequence and the vanishing of intermediate cohomology of every line-bundle twist on \(\widetilde X\) show that the restricted complete series has dimension eleven. Thus the finite birational map sends \(C\) to a nondegenerate integral curve \(C'\subset\mathbb P^{11}\) of degree \(32\).

The Castelnuovo bound for degree \(32\) in \(\mathbb P^{11}\), with \(31=3\cdot10+1\), is

\[
p_a(C')\le\binom32\,10+3\cdot1=33.
\tag{4}
\]

Since the normalization has genus \(33\), equality holds and \(C'\) is smooth. Equality also makes \(C'\) projectively normal. These are the equality statements in [Harris, *A bound on the geometric genus of projective varieties*, §1, printed pp. 40–41, and §2, p. 45](https://www.numdam.org/article/ASNSP_1981_4_8_1_35_0.pdf#page=7). In particular the full section ring of \((C,L|_C)\) is generated in degree one.

Write \(R=\bigoplus_{k\ge0}H^0(\widetilde X,kL)\), and let \(s_1,s_2\in R_1\) define \(C\). The same Koszul calculation, in every degree, gives

\[
R/(s_1,s_2)\simeq\bigoplus_{k\ge0}H^0(C,kL|_C).
\tag{5}
\]

Consequently \(R\) is generated in degree one: lift a polynomial expression on the right of (5), and express its error as \(s_1r_1+s_2r_2\); induction on the degree handles \(r_1,r_2\). Since \(L\) is ample, generation of its full section ring in degree one makes its complete-series morphism a closed embedding. Thus \(\widetilde X\subset\mathbb P^{13}\) is a smooth projectively normal threefold of degree \(32\).

## The unique scroll

This embedding is a Castelnuovo variety: it has dimension three, codimension ten, degree \(3\cdot10+2\), and geometric genus one. Harris' equality classification says that the quadrics containing it cut out a unique fourfold \(S\) of minimal degree ten. Since its codimension is neither one nor three, this fourfold is a rational normal scroll, rather than a quadric or a cone over the Veronese surface. The relevant statements are [Harris, §2, printed p. 45; §3, pp. 47–51; and the classification on p. 65](https://www.numdam.org/article/ASNSP_1981_4_8_1_35_0.pdf#page=12).

Write its standard resolution as

\[
q:P=\mathbb P_{\mathbb P^1}\left(\bigoplus_{i=1}^4\mathcal O(a_i)\right)\longrightarrow S,
\qquad a_i\ge0,\quad\sum a_i=10.
\]

Let \(\xi\) be the tautological class and \(F\) a fiber of \(P\to\mathbb P^1\). We compute the class of the integral strict transform \(D\) directly, including when \(S\) is singular. Write \(D\sim a\xi+bF\). The proper birational morphism \(D\to\widetilde X\) is an isomorphism over the complement of a subset of codimension at least two: at a generic divisor of the smooth target, the local base is a discrete valuation ring and a proper integral birational model is finite and equal to that ring. Two general hyperplanes therefore cut a smooth curve in \(D\) isomorphic to the curve in (3).

The same two hyperplanes cut a smooth surface \(T\subset P\). It is a ruled surface: two general sections of the globally generated rank-four bundle are fiberwise independent, and their quotient has rank two. On \(T\), write again \(\xi,F\) for the restricted classes. Then

\[
\xi^2=10,\quad \xi F=1,\quad F^2=0,\qquad K_T=-2\xi+8F.
\]

The degree and genus of \(D|_T\) give

\[
10a+b=32,\qquad
64=(a\xi+bF)(a\xi+bF+K_T)=10a^2+2ab-12a-2b.
\]

Eliminating \(b\) yields \(5a^2-36a+64=0\), whose only integral root is \(a=4\). Thus \(b=-8\), and

\[
D\sim4\xi-8F=-K_P.
\tag{6}
\]

This agrees with [Harris' divisor-class formula, §4, printed pp. 55–58](https://www.numdam.org/article/ASNSP_1981_4_8_1_35_0.pdf#page=22), but the calculation above avoids extending a formula on the embedded scroll across its vertex without justification.

We next show that every \(a_i\) is positive. This point is necessary: a ruling on a singular scroll cannot simply be treated as an existing morphism on \(\widetilde X\).

If there are three zero summands, their subscroll \(\mathbb P_{\mathbb P^1}(\mathcal O^3)\) is a divisor in \(P\). Every section of \(4\xi-8F\) vanishes on it, because restriction to each base \(\mathbb P^1\) has degree \(-8\). This would give a fixed divisor in the integral strict transform \(D\), which is impossible. If there are one or two zero summands, the corresponding subscroll \(B\simeq\mathbb P^1\times\mathbb P^{z-1}\) is again contained in \(D\), and its \(\mathbb P^1\) curves are contracted by \(q\).

The restriction \(f:D\to\widetilde X\) is proper and birational. The source is an integral Cartier hypersurface in the smooth fourfold \(P\), so it is a Gorenstein local complete intersection, and (6) gives \(\omega_D\simeq\mathcal O_D\). Such a map to a smooth variety with trivial canonical bundle cannot contract a curve, as the following elementary argument shows.

Choose a nowhere-vanishing three-form on \(\widetilde X\). Its pullback has a natural image in \(\omega_D\), nonzero on the birational isomorphism locus. This image is a nonzero global section of \(\mathcal O_D\), hence a unit because \(D\) is integral and projective. Locally write \(D=\{g=0\}\) in four smooth coordinates, and lift three local coordinate functions of \(\widetilde X\) to functions \(f_1,f_2,f_3\) on \(P\). The pullback section is the Jacobian

\[
\det\frac{\partial(f_1,f_2,f_3,g)}{\partial(x_1,x_2,x_3,x_4)}
\]

times the residue generator of \(\omega_D\). Its being a unit proves that \(D\) is smooth and \(f\) is étale at every point. A proper birational étale morphism is an isomorphism. This contradicts the contracted \(\mathbb P^1\) curves in \(B\). Therefore \(S=P\) is smooth.

## Descent of the fiber class

The deck involution preserves \(L\), so its action on the complete series extends to \(\mathbb P^{13}\). It preserves the unique common zero locus of the quadrics containing \(\widetilde X\), hence preserves \(S\).

Every automorphism of this smooth fourfold scroll preserves its \(\mathbb P^3\) ruling. Indeed, a morphism \(\mathbb P^3\to\mathbb P^1\) is constant, so an automorphism carries each ruling fiber into a ruling fiber. This is also the argument in [Harris, §3, printed p. 52](https://www.numdam.org/article/ASNSP_1981_4_8_1_35_0.pdf#page=19).

The class \(F|_{\widetilde X}\) is therefore deck-invariant. It is nonzero and independent of \(L\): its square is zero, whereas \(L\) is ample, and

\[
L^2(F|_{\widetilde X})=\xi^2F(4\xi-8F)=4.
\tag{7}
\]

Thus the deck-invariant subspace of \(\operatorname{NS}(\widetilde X)_{\mathbb Q}\) has dimension at least two. For a finite Galois cover, the pullback of \(\operatorname{NS}(X)_{\mathbb Q}\) equals this invariant subspace: the reverse inclusion follows by pushing a divisor down and pulling it back, which sums its deck translates. This contradicts \(\rho(X)=1\). The double cover in (1) cannot exist, proving simple connectedness.

## Primitive polarization

Riemann–Roch and Kodaira vanishing give

\[
7=\frac{16}{6}+\frac{c_2(X)H}{12},
\qquad c_2(X)H=52.
\]

If \(H=kA\) in the torsion-free Picard group with \(k>1\), the degree forces \(k=2\), \(A^3=2\), and \(c_2(X)A=26\). But then

\[
\chi(X,A)=\frac{2}{6}+\frac{26}{12}=\frac52,
\]

contradicting integrality. Thus \(H\) is primitive. Simple connectedness and the exponential sequence make the Picard group torsion-free; its rank is one. Therefore \(\operatorname{Pic}(X)=\mathbb Z[H]\).

## Application to the Tonoli family

The characteristic-zero lifting, negative tangent-cohomology calculation, and Picard-rank proof in [tonoli-degree-sixteen-negative-tangent-vanishing.md](tonoli-degree-sixteen-negative-tangent-vanishing.md) establish a nonempty open subset of smooth complex Tonoli degree-sixteen members with

\[
(h^{1,1},h^{2,1})=(1,31),\qquad H^3=16,\qquad h^0(X,H)=7,
\qquad H^1(X,T_X(-H))=0.
\]

The proposition above therefore applies to these members, giving \(\pi_1(X)=1\) and \(\operatorname{Pic}(X)=\mathbb Z[H]\). The criterion in [primitive-negative-tangent-extension-obstruction.md](primitive-negative-tangent-extension-obstruction.md) then proves the following consequence.

**Corollary.** There are simply connected smooth strict Calabi–Yau threefolds with primitive very ample generator \(H\), \(H^3=16\), and Hodge numbers \((1,31)\) that admit no realization as an ample anticanonical Cartier divisor in a normal canonical Gorenstein Fano fourfold. Every ample normal line bundle is excluded, since it must be \(mH\) for an integer \(m\ge1\).

This refutes the universal canonical Gorenstein Fano-extension assertion even for simply connected Picard-rank-one threefolds. The construction is an existence theorem on a nonempty open complex family; it does not specify a small rational-coefficient smooth member. It does not rule out extensions with weaker singularities, higher-codimension presentations, or presentations available only after a deformation outside that open subset. It supplies no unbounded sequence of Hodge numbers.
