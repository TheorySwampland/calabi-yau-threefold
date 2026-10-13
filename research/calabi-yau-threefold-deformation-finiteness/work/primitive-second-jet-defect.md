# A bounded twist for the second-jet defect

Date: 2026-10-13. Status: new restrictions on a generic rank-nine second-jet evaluation. The argument controls the positive symbol left open in [second-jet-extension-obstruction.md](second-jet-extension-obstruction.md). It does not prove second-jet spanning or bound the primitive ample degree.

Subsequent result (2026-10-14): [rank-two-symbol-exclusion.md](rank-two-symbol-exclusion.md) excludes the last everywhere-rank-nine rank-two symbol. [Finite-characteristic termination](primitive-characteristic-termination.md) then bounds the whole everywhere-rank-nine branch, every generic rank-nine coprime pair, all generic ranks at most seven, and rank-eight coprime pencils. Its final scope statement replaces the broader unresolved list at the end of this earlier note.

Extension in the twenty-first batch: [primitive-defective-jet-bound.md](primitive-defective-jet-bound.md) now bounds every generic second-jet rank below ten, including the shared-linear-factor cases previously left open. The restrictions below remain valid; generic rank ten is the sole remaining second-jet branch on the stated primitive low-Chern ray.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and suppose

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12,
\qquad d=H^3>48.
\]

Put \(V=H^0(X,H)\), and assume that

\[
j^2:V\otimes\mathcal O_X\longrightarrow J^2(H)
\]

has generic rank nine. Write its dual kernel as

\[
D=H^{-(a+1)}\otimes P,
\qquad P\text{ torsion}.
\]

The previous note proves \(a\ge1\). There is also an upper bound:

\[
\boxed{1\le a\le8.}
\tag{1}
\]

More precisely, if \(bH\) is the numerical first Chern class of the torsion subsheaf of \(\operatorname{coker}(j^2)\), then

\[
\boxed{a+b\le8,\qquad b\ge0.}
\tag{2}
\]

If the evaluation has rank nine **at every point**, the stronger conclusion is

\[
\boxed{a\in\{1,2\}.}
\tag{3}
\]

In this everywhere-rank-nine case, a twist-one symbol has generic tensor rank three. A twist-two symbol has generic tensor rank three, or rank two with saturated image determinant numerically \(-H\).

Without the constant-rank hypothesis, a generic rank-one symbol has even twist \(a\in\{2,4,6,8\}\) and forces an evaluation-rank drop to at most eight somewhere. A generic rank-two symbol with \(a=1\) forces both a nontrivial line bundle of order two and an evaluation-rank drop somewhere. The latter conclusions use Bott vanishing for regular line foliations.

Thus the positive-twist obstruction has a finite list of twists, and in the absence of further rank drop only the first two twists survive. Neither surviving twist is ruled out in full generality here.

## Determinant of the generated image

Set

\[
E=\operatorname{im}(j^2),
\qquad R=\operatorname{coker}(j^2),
\qquad B=\operatorname{tors}(R).
\]

The sheaf \(E\) is torsion-free of rank nine and globally generated. The torsion-free rank-one quotient \(R/B\) has double dual

\[
(R/B)^{**}=D^*=H^{a+1}\otimes P^{-1}.
\tag{4}
\]

Indeed, dualizing \(J^2(H)\to R\) identifies \(R^*\) with \(D\); torsion makes no contribution to the dual.

The principal-part filtration has graded pieces

\[
H,\qquad \Omega_X^1\otimes H,
\qquad \operatorname{Sym}^2\Omega_X^1\otimes H.
\]

Their ranks are \(1,3,6\), and their untwisted first Chern classes vanish. Hence

\[
c_1(J^2(H))=10H.
\]

Writing \(c_1(B)=bH\) numerically, additivity gives

\[
\boxed{\det E\equiv(9-a-b)H.}
\tag{5}
\]

Here \(b\ge0\): the divisorial first Chern class of a torsion sheaf is the effective cycle of its generic lengths along prime divisors.

Choose nine of the generating sections of \(E\) that are linearly independent at the generic point. Their wedge is a nonzero section of the line bundle \(\det E=(\bigwedge^9E)^{**}\). This proves \(9-a-b\ge0\).

The equality case is stronger than numerical triviality. If \(9-a-b=0\), the wedge section has no divisor, so it trivializes \(\det E\). The resulting map

\[
\mathcal O_X^9\longrightarrow E\longrightarrow E^{**}
\]

is an isomorphism on the locally free locus of \(E^{**}\), since its determinant never vanishes there. Both the map and its inverse extend across the complement by reflexivity. Thus \(E^{**}\simeq\mathcal O_X^9\), and the inclusions

\[
\mathcal O_X^9\subset E\subset E^{**}=\mathcal O_X^9
\]

give \(E\simeq\mathcal O_X^9\).

On global sections, \(V\to H^0(E)\) is injective: its composite with \(H^0(J^2(H))\to H^0(H)\) is the identity. Consequently equality in (5) would force

\[
\dim V\le9.
\]

Riemann–Roch and Kodaira vanishing give \(\dim V=d/6+1>9\). Therefore \(9-a-b\ge1\), proving (2).

This argument uses the actual generated image and its determinant. It makes no local-freeness assumption on \(E\) or \(R\), and allows divisorial rank drop.

## Constant evaluation rank

Suppose now that \(j^2\) has rank nine everywhere. Then \(E\) is a globally generated vector bundle, \(R\) is the line bundle in (4), and there is an exact sequence of vector bundles

\[
0\longrightarrow E\longrightarrow J^2(H)
\longrightarrow H^{a+1}\otimes P^{-1}\longrightarrow0.
\tag{6}
\]

Write \(c_i=c_i(T_X)\). The splitting principle gives

\[
\begin{aligned}
c_1(J^2(H))&=10H,\\
c_2(J^2(H))&=45H^2+6c_2,\\
c_3(J^2(H))&=120H^3+48Hc_2-8c_3.
\end{aligned}
\tag{7}
\]

For a direct check, the Chern character of the untwisted filtration is

\[
\operatorname{ch}\bigl(\mathcal O_X\oplus\Omega_X^1
\oplus\operatorname{Sym}^2\Omega_X^1\bigr)
=10-6c_2-4c_3.
\]

Multiply by \(e^H\) and convert the Chern character to Chern classes to obtain (7).

For a vector bundle \(F\), define the positive Segre expressions

\[
P_2(F)=c_1(F)^2-c_2(F),
\qquad
P_3(F)=c_1(F)^3-2c_1(F)c_2(F)+c_3(F).
\]

These are \(s_2(F^*)\) and \(s_3(F^*)\) with the convention \(s(F^*)=c(F^*)^{-1}\). If \(F\) is globally generated, the tautological line bundle on the projective bundle of lines in \(F^*\) is nef. The projective-bundle formula therefore gives

\[
P_2(F)H\ge0,
\qquad \int_XP_3(F)\ge0.
\tag{8}
\]

Applying (6)–(7), or multiplying the positive Segre series of \(J^2(H)\) by \(1-(a+1)H\), gives

\[
\boxed{P_2(E)H=(45-10a)d-72,}
\tag{9}
\]

\[
\boxed{\int_XP_3(E)
=55(3-a)d+(6a-66)\cdot12-8c_3(X).}
\tag{10}
\]

Put \(q=h^{2,1}(X)\), so \(c_3(X)=2-2q\). The established first-jet volume inequality is strict in its linear form when \(c_2(X)H>0\):

\[
c_3(X)+6c_2(X)H>0.
\]

Thus \(q\le36\). This is the previously used consequence of [Kanazawa, Theorem 5.3 and the equality discussion](https://arxiv.org/html/2609.17513v2#S5.SS2), also recorded in [rank-one-geometry.md](rank-one-geometry.md).

Equation (9) rules out \(a\ge5\). At \(a=4\), (10) becomes

\[
-55d-520+16q\le-55d+56<0,
\]

while at \(a=3\) it becomes

\[
16q-592\le-16<0.
\]

Both contradict (8). Together with \(a\ge1\), this proves (3).

The remaining expressions are

| Symbol twist | \(P_2(E)H\) | \(\int_XP_3(E)\) |
| --- | --- | --- |
| \(a=1\) | \(35d-72\) | \(110d-736+16q\) |
| \(a=2\) | \(25d-72\) | \(55d-664+16q\) |

They are compatible with arbitrarily large \(d\). This positivity calculation alone therefore cannot finish the degree problem.

## Rank-one symbol

The defect line has its symbol map

\[
D\otimes H\longrightarrow\operatorname{Sym}^2T_X,
\]

or equivalently a section

\[
\sigma\in H^0\bigl(X,\operatorname{Sym}^2T_X
\otimes H^a\otimes P^{-1}\bigr).
\tag{11}
\]

The section \(\sigma\) has no divisorial zero. The quotient \(J^2(H)^*/D\) is torsion-free, since it is the image in \(V^*\otimes\mathcal O_X\). Thus the inclusion of \(D\) is primitive over the local discrete valuation ring at a prime divisor. If its symbol vanished modulo that divisor, the nonzero image of \(D\) in the fiber of \(J^2(H)^*\) would lie in \(J^1(H)^*\), contradicting the injectivity of first-jet dual evaluation.

When evaluation has rank nine everywhere, the same fiber argument applies at every point, so \(\sigma\) is nowhere zero.

Assume its generic tensor rank is one. Saturate its image in \(T_X\), obtaining a line bundle \(L\subset T_X\). The rank-one saturated subsheaf is reflexive, hence locally free on the smooth variety. Stability of \(T_X\), established for this rank-one strict Calabi–Yau situation in [rank-one-extension.md](rank-one-extension.md), gives

\[
L\equiv-\ell H,\qquad \ell\ge1.
\]

On the complement of codimension two, symmetry and rank one factor (11) through \(L^2\). This factorization extends globally and gives a nonzero section of

\[
L^2\otimes H^a\otimes P^{-1}.
\]

The scalar section cannot have a divisor, since \(\sigma\) has no divisorial zero. It therefore trivializes its line bundle, and

\[
\boxed{a=2\ell,\qquad a\in\{2,4,6,8\}.}
\tag{12}
\]

This proves a restriction even when evaluation rank is allowed to drop. The line inclusion \(L\to T_X\) is a section of \(T_X\otimes L^{-1}\). If it were nowhere zero, its top Chern number would vanish, whereas

\[
\int_Xc_3(T_X\otimes L^{-1})
=\ell^3d+12\ell+2-2q>0
\qquad(d>58,\ \ell\ge1,\ q\le36).
\tag{13}
\]

It must therefore have a zero. At that zero \(\sigma\) vanishes, which is incompatible with rank-nine evaluation there. Thus evaluation drops to rank at most eight somewhere. No expected-dimension assumption on the zero scheme is needed for this conclusion.

In the constant-rank case (3), (12) forces

\[
a=2,\qquad \ell=1.
\]

The scalar factor is then numerically trivial, so its nonzero section trivializes it. Since \(\sigma\) is nowhere zero, the corresponding vector section of \(T_X\otimes L^{-1}\) is nowhere zero too. Its top Chern class must vanish. Torsion twists do not change the resulting Chern number:

\[
0=\int_Xc_3(T_X\otimes L^{-1})
=d+12+c_3(X)=d+14-2q.
\tag{14}
\]

The bound \(q\le36\) makes \(d\le58\). Therefore an everywhere-rank-nine defect at \(d>58\) cannot have a generic rank-one symbol.

## Rank-two symbol with twist one

Suppose the generic tensor rank of \(\sigma\) is two and \(a=1\); the evaluation rank may vary. Put \(A=H\otimes P^{-1}\), the twisting line bundle of \(\sigma\), and saturate the image of its symmetric map in \(T_X\). This gives a reflexive rank-two sheaf \(F\subset T_X\). Stability and primitivity give

\[
\det F\equiv-\ell H,\qquad \ell\ge1.
\]

Symmetry means that \(\sigma\) factors through \(\operatorname{Sym}^2F\otimes A\) on the locally free locus. The determinant of the induced generic isomorphism \(F^*\to F\otimes A\) is a nonzero section of

\[
(\det F\otimes A)^2.
\]

Its numerical degree is \(2(1-\ell)H\). Effectivity gives \(\ell\le1\), hence \(\ell=1\). The determinant section is numerically trivial and consequently nowhere zero. Set

\[
B_0=\det F\otimes A.
\]

The determinant trivializes \(B_0^2\). If \(B_0\) were itself trivial, compose the quadratic isomorphism \(F^*\to F\otimes A\) with the alternating identification \(F\to F^*\otimes\det F\). This gives a trace-zero endomorphism of \(F\) whose square is a nonzero scalar multiple of the identity. The calculation takes place on the locally free locus and extends by reflexivity. Its two eigensheaves split \(F\) into rank-one reflexive sheaves, hence into line bundles:

\[
F=L_1\oplus L_2.
\]

Both line bundles inject into \(T_X\), so stability gives \(c_1(L_i)\equiv-\ell_iH\) with positive integers \(\ell_i\). But

\[
\ell_1+\ell_2=1,
\]

which is impossible. Therefore

\[
\boxed{B_0\ne\mathcal O_X,\qquad B_0^2\simeq\mathcal O_X.}
\tag{15}
\]

The associated connected étale double cover trivializes \(B_0\). On that cover the preceding eigensheaf argument splits the pullback of \(F\) into two line bundles exchanged by the deck involution. More explicitly, the endomorphism is first constructed on the locally free locus of the reflexive pullback; it extends over the complement by reflexivity, together with its polynomial identity. Its two idempotent eigenprojectors give global direct summands. Those summands are reflexive of rank one, hence line bundles on the smooth cover. This proves local freeness of the pullback, and of \(F\) by étale descent. It does **not** prove that \(F\to T_X\) is a subbundle inclusion. The cover can have additional divisor classes, so the downstairs integral-degree contradiction does not apply there.

Thus \(a=1\) and generic symbol rank two are impossible whenever \(\operatorname{Pic}(X)\) has no nontrivial two-torsion; simple connectedness is a sufficient additional hypothesis. Such a hypothesis is not part of the input problem.

## Foliation obstruction to a nowhere-zero symbol

Bott vanishing gives a stronger obstruction than (13)–(14), and also controls the preceding double-cover case. For a regular holomorphic foliation of complex codimension two, Chern polynomials of weighted degree three in its normal bundle vanish. The statement applies to any complex manifold, without a homogeneity hypothesis; see [Lo Bianco–Pereira, Theorem 2.1](https://afst.centre-mersenne.org/item/10.5802/afst.1489.pdf).

In particular, let \(L\subset T_Y\) be a line subbundle with locally free quotient on a smooth threefold with \(c_1(Y)=0\). A line field is automatically integrable. Set

\[
x=-c_1(L),\qquad N=T_Y/L.
\]

Then

\[
c_1(N)=x,\qquad c_2(N)=c_2(Y)+x^2.
\]

Bott vanishing applied to \(c_1(N)^3\) and \(c_1(N)c_2(N)\) yields

\[
\boxed{x^3=0,\qquad x\,c_2(Y)=0.}
\tag{16}
\]

For a generic rank-one symbol, if its vector factor \(L\to T_X\) were nowhere zero, it would define such a regular foliation with \(x=\ell H\). But \(x^3=\ell^3d>0\). Thus its symbol must vanish somewhere, forcing an evaluation-rank drop. This removes the extra numerical threshold \(d>58\) from the elementary top-Chern argument.

For a generic rank-two symbol of twist \(a\), write its saturated image as \(F\subset T_X\), with \(\det F\equiv-\ell H\). The determinant section gives

\[
1\le\ell\le a.
\]

Suppose \(\ell=a\). The induced quadratic form is then perfect, and the preceding orientation construction, with \(A=H^a\otimes P^{-1}\), gives an étale cover \(p:Y\to X\) of degree one or two on which

\[
p^*F=L_1\oplus L_2.
\]

These line bundles and their maps \(v_i:L_i\to p^*F\to T_Y\) are global: the reflexive eigenprojector argument just given extends them even if the original \(F\) was initially only reflexive. On the original locally free locus, the two eigenlines are the isotropic lines of the perfect rank-two form, so the pulled-back tensor is a product of their two vector maps. The scalar coefficient is a nowhere-vanishing section of \(L_1\otimes L_2\otimes p^*A=p^*(\det F\otimes A)\), which the orientation cover trivializes. Equality with this product extends over all of \(Y\), since both sides are sections of a vector bundle agreeing on a dense open subset.

Consequently, if the tensor were nowhere zero, neither vector map \(v_i\) could vanish at any point. Each \(L_i\to T_Y\) would then be a line subbundle with locally free quotient, and would define a regular line foliation. This does not require \(p^*F\to T_Y\) to have rank two everywhere: the two vectors could become proportional, but a product containing a zero vector would still be zero. Equation (16) would give

\[
c_1(L_1)c_2(Y)=c_1(L_2)c_2(Y)=0.
\]

Their sum, however, is \(-a\,p^*H\), so

\[
0=a\,c_2(Y)p^*H
=12a\deg(p)>0,
\tag{17}
\]

a contradiction. Therefore \(\ell=a\) forces a zero of the symbol and hence an evaluation-rank drop, even on the connected orientation-cover branch.

Combining this with (3), the everywhere-rank-nine case has exactly the following possibilities left by these arguments:

| Twist | Possible generic symbol rank | Additional necessary geometry |
| --- | --- | --- |
| \(a=1\) | Three | Determinant divisor has numerical class \(3H\). |
| \(a=2\) | Three | Determinant divisor has numerical class \(6H\). |
| \(a=2\) | Two | Saturated image has determinant \(-H\); its induced rank-two determinant degenerates on a divisor of class \(2H\). |

The rank-two determinant divisor in the final row is defined on the locally free locus of the reflexive image and extended over its complement. Its numerical class is \(2(a-\ell)H=2H\). This statement does not assume that the divisor is smooth or reduced.

## The further rank-drop locus

The constant-rank assumption in (3) cannot simply be discarded. To display the missing terms, suppose only that there is no divisorial torsion in \(R\), so \(b=0\). Write

\[
R/B=I_Z\otimes H^{a+1}\otimes P^{-1},
\]

where \(Z\) has codimension at least two. Put

\[
z=\operatorname{ch}_2(\mathcal O_Z),
\qquad t=\operatorname{ch}_2(B).
\]

The exact relation in \(K\)-theory is

\[
[E]=[J^2(H)]-[H^{a+1}\otimes P^{-1}]
+[\mathcal O_Z\otimes H^{a+1}\otimes P^{-1}]-[B].
\tag{18}
\]

Consequently the formal Chern expressions become

\[
P_2(E)H=(45-10a)d-72+H(z-t),
\tag{19}
\]

and the right side of (10) receives the correction

\[
(a+11)Hz-(9-a)Ht
+2\chi(\mathcal O_Z)-2\chi(B).
\tag{20}
\]

To obtain the last terms, use \(c_1(X)=0\) and Riemann–Roch for sheaves supported in dimension at most one: their Euler characteristic is the integral of their third Chern character.

These terms have no established sign. There is also a separate positivity issue: \(E\) need not be a vector bundle, so (8) must not be applied to its formal Chern expressions without an additional argument. Thus (19)–(20) identify the exact correction that a treatment of the further rank-drop locus must control; they do not prove a numerical inequality for that locus.

## Remaining step

For the unresolved primitive candidates with \(d\ge210\), a generic rank-nine defect has \(1\le a\le8\). The table records the three cases left by the arguments of this note. The subsequent [rank-two exclusion](rank-two-symbol-exclusion.md) removes its last rank-two case. If there is no further evaluation-rank drop, only generic rank three at twist one or two survives, with determinant divisor of numerical class \(3H\) or \(6H\). The [discriminant calculation](primitive-symbol-discriminant.md) forces a nonempty rank-one locus and hence a singular determinant divisor.

The [prolongation argument](primitive-prolongation-obstruction.md) now uses annihilation of **every** section of \(H\) to force an independent equation of order at most eight or five. Its finite-rank subsystem bounds degree; its other branch supplies a null foliation on a bounded-degree cover. The [primitive specialization lemma](primitive-foliation-specialization.md) identifies a sufficient additional tangential-rank bound and gives a countermodel to deriving it from characteristic support alone. Controlling this foliation branch, the codimension-two and codimension-three corrections when evaluation rank drops, generic second-jet rank at most eight, and rank-ten evaluation with a proper failure locus all remain necessary. None has been silently removed.
