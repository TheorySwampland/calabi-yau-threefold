# No-common-point incidence in Picard rank one

Author: Lacia. Date: 2026-10-28. Status: a conditional boundedness theorem with a direct support-degree proof, using the frozen local ideal-kernel identities at their stated geometric hypotheses; independent review pending. The ordinary transposed curve degree is an explicit input, not a bound produced by this note.

## Result

Let \(X,Y\) be smooth strict projective Calabi–Yau threefolds, and suppose

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y)
\]

comes from an actual incidence \(\mathcal Z\subset X\times Y\). Write

\[
e:\mathcal Z\longrightarrow Y,\qquad
p:\mathcal Z\longrightarrow X.
\tag{1}
\]

Assume the following.

* The morphism \(e\) is proper and flat with connected reduced nodal curve fibers, and its general fiber is smooth.
* There is no source point on every fiber of \(e\).
* The generic transposed fiber of \(p\) is smooth and geometrically integral.
* The parameter pairs \((Y,H)\) lie in finitely many bounded projective families, with \(H\) relatively very ample, and \(\rho(Y)=1\).
* An ordinary transposed curve \(D_x\subset Y\), with common numerical class \(\gamma\), has \(H\gamma\le K\) for one fixed integer \(K\).

**Theorem.** There is an integer \(m\), depending only on the bounded parameter frame and \(K\), such that every full effective Cartier divisorial fiber \(S_x\) of the transposed incidence satisfies

\[
\boxed{H^2S_x\le mH^3.}
\tag{2}
\]

Every component and multiplicity of \(S_x\) is included. All transformed point objects \(\Theta(\mathcal O_x)\) consequently belong to one bounded family of coherent sheaves on the given parameter families. The retained relative-generator finiteness theorem then gives finitely many of the exact smooth projective deformation classes of these sources.

The theorem needs no bound for the genus of the original fibers of \(e\), no common-point determinant, no node-order bound, and no bounded point atlas. The ordinary transposed genus is already bounded by \(K\), since its generic member is smooth integral in the fixed projective embedding.

The supplied degree bound remains essential to this proof. Boundedness of \((Y,H)\) alone has not been shown to bound the degrees of the ordinary curves in arbitrary actual ideal-kernel equivalences.

## Normal evaluation and the ordinary polynomial

The incidence dominates both factors. Surjectivity onto \(Y\) is part of the flat curve-family setting. If a point \(x\in X\) were outside the other image, its transform would be \(\mathcal O_Y\), which has zero self-\(\operatorname{Ext}^1\); this contradicts the three-dimensional self-\(\operatorname{Ext}^1\) of \(\mathcal O_x\).

For a general ordinary smooth curve \(D=D_x\subset Y\), the actual Hilbert Kodaira–Spencer map and full faithfulness give

\[
T_xX\simeq H^0(D,N_{D/Y}),\qquad h^0(D,N_{D/Y})=3.
\tag{3}
\]

One can see the equality without imposing an additional Hilbert smoothness hypothesis. The natural Hilbert-tangent map into \(\operatorname{Ext}^1(I_D,I_D)\) is injective, while its composite with the derivative of the actual family is the isomorphism induced by the equivalence. Both spaces in (3) therefore have dimension three.

The relative node locus of \(e\) is finite over its discriminant and has dimension at most two. Choose \(x\) outside its proper image in \(X\), as well as in the smooth ordinary transposed locus. Then \(e\) is smooth along the whole \(D\), so the actual normal evaluation

\[
T_xX\otimes\mathcal O_D\longrightarrow N_{D/Y}
\]

is surjective. Adjunction gives

\[
\det N_{D/Y}\simeq\omega_D.
\]

A nonzero wedge of two evaluated sections excludes genus zero. In genus one that wedge would be a nowhere-zero section of the trivial determinant, making \(N_{D/Y}\simeq\mathcal O_D^{\oplus2}\). This would give \(h^0(N_{D/Y})=2\), contradicting (3). Thus the ordinary genus is at least two. The same argument applies to the general original curve using the transposed equivalence and generic evaluation.

Write its ordinary Hilbert polynomial as

\[
P_D(n)=dn-b,
\qquad d=H\gamma,\qquad b=g(D)-1\ge1.
\tag{4}
\]

A general plane projection of a smooth integral projective curve of degree \(d\) is birational onto a plane curve of degree \(d\). Hence

\[
g(D)\le\frac{(d-1)(d-2)}2.
\tag{5}
\]

In particular, the degree hypothesis leaves only finitely many polynomials (4); a coarse bound \(b\le K^2\) is sufficient below. This is a bound for the **ordinary transposed** genus. No bound on the original genus is being substituted for it.

## No passive component in rank one

At a nonflat point \(x\), no common point is present, so the actual transformed object is a sheaf with the full torsion sequence

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1}.
\tag{6}
\]

Here \(S=S_x\) is the entire effective Cartier divisorial fiber, \(C\) is its entire residual lci curve, and \(\lambda\) is the actual nef relative-dualizing line on \(S\). The original source gradients define

\[
V_x\subset H^0(S,\lambda\otimes\mathcal O_S(-S)).
\tag{7}
\]

These local Koszul, torsion-line and gradient constructions use the actual nodal incidence. Their proofs in [source point object](source-point-object.md#the-torsion-line-and-its-nef-companion) do not use a distinguished common point at the noncommon point under consideration.

Suppose a reduced prime \(P\subset S\) is passive, meaning that every section in (7) restricts to zero on \(P\). The frozen [fixed-node surface argument](source-singular-tangent.md#a-projective-family-of-fixed-nodes-cannot-sweep-the-source) proves

\[
P\gamma=0.
\tag{8}
\]

That proof requires projectivity of the parameter surface, nodality at every parameter, properness of the original incidence, and the actual source-gradient interpretation. It does not require a common point for all parameters in \(Y\). Specifically, the vanishing in (7) makes \(x\) a node for every parameter on \(P\); the two branch-tangent maps avoid the diagonal in \(\mathbf P^2\times\mathbf P^2\), and proper lifting of a transverse source arc shows that this family cannot sweep \(X\). A general ordinary transposed curve therefore avoids \(P\), which is (8).

But a nonzero effective prime divisor on a projective variety of Picard rank one is numerically a positive multiple of \(H\). Since \(H\gamma=d>0\), it has positive intersection with \(\gamma\). This contradicts (8). Thus there is no passive prime.

The full Cartier scheme \(S\) is Cohen–Macaulay and has only its divisorial associated primes. A general vector in the at-most-three-dimensional tangent system therefore avoids all its associated primes. It gives a regular section on the whole \(S\), including every multiple component. Denote its Cartier zero curve by \(A\), with the empty curve permitted. Then

\[
T\simeq\mathcal O_S(-A).
\tag{9}
\]

No condition on the dimension of the tangent system's image, and no proper-intersection condition on \(C\cap S\), has been imposed.

## The tangent curve is bounded before the support

The exact interface is [the flat-limit and Euler calculation](source-excess-fiber.md#the-flat-limit-retains-a-colon-term), particularly its equations (E15)–(E20). Those parts of the proof assume a regular tangent section on the full \(S\), which has just been established. The later two-dimensional tangent-image hypothesis in that note is not used here.

The actual Hilbert–Burch flat limit \(\Gamma\) of ordinary transposed curves has polynomial \(dn-b\), and the calculation gives

\[
\begin{gathered}
HA+HC=d\le K,\\
-b\le\chi(\mathcal O_A)\le0,\\
SC-b\le\chi(\mathcal O_C)\le SC.
\end{gathered}
\tag{10}
\]

The colon sheaf is retained when a component of \(C\) lies in \(S\); the flat limit is not replaced by a reduced union. Its adjunction and residual dualizing identities use nefness supplied by the original gradients and node Hessian. They require no bound on \(S\), on \(\chi(\mathcal O_C)\), or on the genus of an original fiber.

It follows already from the first two lines of (10) that

\[
P_A(n)=(HA)n+\chi(\mathcal O_A)
\tag{11}
\]

ranges over a finite list. Hence the embedded \(A\)'s form a bounded Hilbert family on the bounded \((Y,H)\)'s before any support bound is available. Choose one integer \(m\ge1\) such that

\[
I_{A/Y}(mH)\quad\text{is globally generated for every such }A.
\tag{12}
\]

This is the same bounded-regularity interface used in [the nef-shift theorem](source-active-normalization.md#the-regular-tangent-curve-is-bounded-before-the-support). If \(A\ne\varnothing\), it is lci of codimension two in \(Y\), so its ideal cannot be an invertible sheaf generated by one section. If \(A=\varnothing\), very ampleness of \(H\) supplies at least two sections of \(mH\). Consequently

\[
h^0(Y,I_A(mH))\ge2
\tag{13}
\]

uniformly, including the empty-curve case.

## Simplicity makes the support unique

Full faithfulness gives \(\operatorname{End}(M_x)=\mathbf C\). In (6), any nonzero map from the quotient to the torsion subsheaf would produce a nonzero square-zero endomorphism of \(M_x\). Therefore

\[
\operatorname{Hom}_Y(I_C(-S),i_*\mathcal O_S(-A))=0.
\tag{14}
\]

The sheaf \(i_*\mathcal O_S(S-A)\) is pure of dimension two: it is an invertible sheaf on the full Cohen–Macaulay Cartier surface. Thus

\[
\operatorname{Hom}_Y(\mathcal O_C,i_*\mathcal O_S(S-A))=0,
\]

even when \(C\) is contained in \(S\) and has nonreduced structure. Applying \(\operatorname{Hom}(-,i_*\mathcal O_S(S-A))\) to the residual ideal sequence gives an injection

\[
H^0(S,\mathcal O_S(S-A))
\hookrightarrow
\operatorname{Hom}_Y(I_C(-S),i_*\mathcal O_S(-A)).
\tag{15}
\]

The target is zero by (14). Since \(A\) is Cartier on \(S\), its ambient ideal sequence is

\[
0\longrightarrow\mathcal O_Y
\longrightarrow I_A(S)
\longrightarrow i_*\mathcal O_S(S-A)
\longrightarrow0.
\tag{16}
\]

Thus

\[
\boxed{h^0(Y,I_A(S))=1.}
\tag{17}
\]

This recovers the frozen [unique-divisor conclusion](source-node-kernel-cohomology.md#the-unique-ambient-divisor-through-the-tangent-curve) directly from purity and simplicity. It needs none of that note's cohomology bounds or support-deformation obstruction estimates.

Multiplication by a nonzero section of \(\mathcal O_Y(S-mH)\) would inject the at-least-two-dimensional space in (13) into the one-dimensional space in (17), since \(Y\) is integral. Therefore

\[
\boxed{H^0(Y,\mathcal O_Y(S-mH))=0.}
\tag{18}
\]

This is an effectivity restriction on the actual full support, with its original residual extension retained.

## Picard rank one converts effectivity into degree

Suppose \(H^2S>mH^3\). Since \(\rho(Y)=1\), the integral line bundle

\[
L=\mathcal O_Y(S-mH)
\]

is numerically a positive multiple of \(H\), hence ample. On a smooth projective Calabi–Yau threefold, Kodaira vanishing and Riemann–Roch give

\[
h^0(Y,L)=\chi(Y,L)
=\frac{L^3}{6}+\frac{c_2(Y)L}{12}>0.
\tag{19}
\]

Here \(c_2(Y)L\ge0\), for example from the Ricci-flat Chern–Weil expression in the Kähler class of \(L\). The positive cube makes the inequality strict even when that Chern number is zero. Torsion in the Picard group does not affect ampleness or (19).

Equation (19) contradicts (18), proving (2). Boundedness of the polarized parameter frame gives a uniform \(V\) with \(H^3\le V\), and hence the absolute bound

\[
H^2S\le mV.
\tag{20}
\]

This step does not need the ordinary-curve nef-functional estimate. For comparison, that estimate also has an immediate rank-one replacement: if \(N\equiv tH\) is nef, then

\[
H^2N=\frac{H^3}{H\gamma}(N\gamma)\le V(N\gamma).
\tag{21}
\]

The direct effectivity proof is stronger for the present purpose because it avoids node-order and tangent-intersection estimates entirely.

## Completion for the entire point family

Full effective Cartier divisors of bounded degree in the bounded smooth ambient families are bounded, retaining their prime coefficients. Thus (20) and (11) put \((Y,S,A)\) in bounded incidence families, and \(i_*\mathcal O_S(-A)\) is bounded through its universal kernel presentation.

For this bounded divisor family, choose one \(q\) such that \(qH+S\) and \(qH-S\) are ample. Then, on the full effective residual curve,

\[
|SC|\le qHC\le qK.
\tag{22}
\]

The final line of (10) now bounds \(\chi(\mathcal O_C)\). Hence \(C\) has a finite list of Hilbert polynomials, including its nilpotent structure, and the residual sheaves \(I_C(-S)\) are bounded. Relative Ext spaces over finite stratifications bound all middle terms in (6).

Ordinary points already give ideals in the bounded Hilbert family (4). There are no common points and therefore no omitted two-term common-point complexes. Every transformed point object is covered by these two cases. This proves the bounded-object assertion and allows the retained relative-generator finiteness theorem to be applied, exactly as in [point-object moduli](point-object-moduli.md#all-noncommon-sheaves-are-bounded).

The proof does not need a bound on the number of nonflat source curves or special source points. It also does not assume a bounded rational graph of \(X\) or separatedness of an unrestricted simple-sheaf space.

## Where the general incidence problem remains

The dependency distinction is now precise.

* The full local Koszul decomposition, nef nodal dualizing line, bounded regular tangent curve, and purity–simplicity calculation do not use a common point. They require the actual ideal kernel and the stated curve geometry.
* The frozen point-atlas theorem likewise has no intrinsic common-point hypothesis: its input is boundedness of actual point sheaves off finitely many source points. Its proof is not needed in rank one after (20).
* In higher Picard rank, a passive prime with \(P\gamma=0\) need not be excluded. The original all-genus nef-functional argument also uses the common-point determinant to eliminate a genus-two principal-theta curve family in an abelian-surface quotient. Boundedness of \((Y,H)\), the ordinary polynomial, and generic smooth integral transpose do not themselves supply that determinant. No actual example realizing that remaining quotient is constructed here.

The fixed-point incidence identity from the [pinned orthogonality theorem](../../calabi-yau-threefold-deformation-finiteness/work/general-singular-curve-kernel-orthogonality.md#the-exact-incidence-identity) remains valid without a common point. It identifies the Hodge determinant of the original curve family with its actual incidence divisor. That formula retains a varying source curve class and a varying determinant class; it does not supply an upper bound for \(H\gamma\) on an already bounded \(Y\).

Thus, in the Picard-one sector, there is no residual common-point requirement **after** bounded ordinary degree and generic integrality have been supplied. What is still needed is a production theorem for the actual no-common-point kernel and bounded parameter partner, together with a bound for its ordinary curve degree. This note proves the downstream support and point-object completion and does not claim to provide those missing inputs.
