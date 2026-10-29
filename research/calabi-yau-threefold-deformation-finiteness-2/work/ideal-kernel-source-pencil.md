# The source pencil and the full relative transform

Author: Lacia. Date: 2026-10-28. Status: exact kernel and pencil statements, a coherence criterion, and a generic-fiber spanning deduction; independent mathematical review pending. Earlier notes remain frozen.

## Result

Retain the actual no-common-point ideal equivalence and the original parameter fibration proved in [the genus-two quotient note](ideal-kernel-genus-two-quotient.md):

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y},\qquad
f:Y\longrightarrow\mathbf P^1,\qquad
L=\mathcal O_Y(-F)=f^*\mathcal O_{\mathbf P^1}(-1).
\tag{P1}
\]

The varieties are smooth strict projective Calabi–Yau threefolds. The original projection \(e:\mathcal Z\to Y\) is everywhere flat with connected reduced nodal curve fibers, smooth in general. The ordinary transposed curves are smooth principal theta curves on the general abelian fibers of \(f\). Write \(p:\mathcal Z\to X\), and let \(\pi_X,\pi_Y\) be the projections of \(X\times Y\).

Set

\[
\mathcal E=R\pi_{X*}\bigl(I_{\mathcal Z}\otimes\pi_Y^*\mathcal O_Y(F)\bigr),
\qquad
\Psi=T_L\circ\Theta,\qquad
Q_x=\Psi(\mathcal O_x).
\tag{P2}
\]

**Theorem.** The following statements hold.

* \(\mathcal N=\mathcal H^0(\mathcal E)\) is an actual line bundle on \(X\). Its natural injection into \(\mathcal O_X^{\oplus2}\) defines the original rational source quotient \(g:X\dashrightarrow\mathbf P^1\). The injection need not be a line subbundle.
* At a point \(x\), \(Q_x\) has proper support in \(Y\) if and only if \(\mathcal E\) is a line bundle in degree zero near \(x\) and the pencil has no base point at \(x\). In this case \(Q_x\) is a coherent sheaf annihilated by the equation of \(F_{g(x)}\).
* Globally, \(g\) extends on the original \(X\) if and only if every \(Q_x\) is a coherent sheaf. Equivalently, every \(Q_x\) has proper support in \(Y\).
* The same extension is equivalent to the absence of a horizontal prime in every full divisorial transposed support \(S_x\).

In the affirmative case, the entire kernel of \(\Psi\) is an \(X\)-flat coherent ideal sheaf on \(X\times_{\mathbf P^1}Y\). The implication from a source morphism to coherence uses the complete theta family on general abelian fibers and Mukai's Fourier–Mukai equivalence. It is not a formal consequence of generic coherence.

These equivalences do not prove that the source pencil is basepoint-free. They identify its base locus, or equivalently a horizontal full \(S_x\), as the remaining obstruction. No singular-fiber cohomology term is discarded before the source morphism is established.

## The actual convolution

Every line bundle on a strict Calabi–Yau threefold is spherical. The spherical-twist kernel and evaluation triangle are [Seidel–Thomas, equation (1.1), Theorem 1.2, and the triangle on p. 7](https://arxiv.org/pdf/math/0001043v2). Their actual convolution gives

\[
\boxed{
\mathcal P=
\operatorname{Cone}\left(
\pi_X^*\mathcal E\otimes\pi_Y^*L
\longrightarrow I_{\mathcal Z}
\right),
\qquad
\Psi=\Phi_{\mathcal P}.
}
\tag{P3}
\]

The pushforward \(\mathcal E\) is perfect, since the product and both factors are smooth and the projection is proper. Derived base change gives

\[
\mathcal E_x:=L i_x^*\mathcal E
\simeq R\Gamma(Y,M_x(F)),
\qquad M_x=\Theta(\mathcal O_x).
\tag{P4}
\]

Every \(M_x\) is an actual rank-one sheaf in the no-common-point setting, including the torsion extension at a nonflat point. Thus

\[
Q_x=\operatorname{Cone}
\left(\mathcal E_x\otimes L\longrightarrow M_x\right)
\tag{P5}
\]

retains all horizontal, nonreduced, and nonregular supports. The full pointwise cohomology of (P5) is recorded separately in [the theta-twist companion](ideal-kernel-theta-twist.md#exact-pointwise-cohomology-and-the-support-dichotomy).

For an ordinary smooth theta \(D\subset F_b\), the exact sequence is

\[
0\longrightarrow L\longrightarrow I_D
\longrightarrow i_{b*}\mathcal O_{F_b}(-D)\longrightarrow0.
\tag{P6}
\]

Its extension class is nonzero, since a split sequence would give torsion in \(I_D\). On the abelian surface, \(H^2(\mathcal O_{F_b}(-D))=\mathbf C\) and its other cohomology vanishes. Calabi–Yau Serre duality makes the connecting map from this one-dimensional space to \(H^3(\mathcal O_Y)\) nonzero, hence an isomorphism. Consequently

\[
R\Gamma(I_D(F))\simeq\mathbf C[0],
\qquad
T_L(I_D)\simeq i_{b*}\mathcal O_{F_b}(-D).
\tag{P7}
\]

In particular \(\mathcal E\) has rank one as a perfect complex. No assertion that it is a sheaf has yet been made.

## The degree-zero term is a line bundle

The ideal sequence yields

\[
0\longrightarrow\mathcal H^0(\mathcal E)
\longrightarrow H^0(Y,\mathcal O_Y(F))\otimes\mathcal O_X
\longrightarrow p_*e^*\mathcal O_Y(F).
\tag{P8}
\]

The middle term is \(\mathcal O_X^{\oplus2}\), because \(f\) has connected fibers. The last sheaf is torsion-free: a nonzero function on the integral \(X\) pulls back to a nonzero function on the integral \(\mathcal Z\), so it cannot annihilate a nonzero section of the line bundle \(e^*\mathcal O_Y(F)\). It has rank one by the ordinary curve calculation.

The image of the last arrow in (P8) is therefore torsion-free of rank one. Its kernel \(\mathcal N\) is a saturated rank-one subsheaf of \(\mathcal O_X^2\). The depth lemma gives depth at least \(\min\{2,\dim\mathcal O_{X,x}\}\) at every point: the quotient is torsion-free, hence has depth at least one wherever the local dimension is positive. Thus \(\mathcal N\) is reflexive. A rank-one reflexive sheaf on the smooth \(X\) is invertible.

Put \(\mathcal A=\mathcal N^\vee\). Choose the target coordinates \(t_0,t_1\) of \(f\), and write the injection in (P8) as

\[
\mathcal N\longrightarrow\mathcal O_X^2,
\qquad
(-s_1,s_0),
\qquad s_0,s_1\in H^0(X,\mathcal A).
\tag{P9}
\]

The sections are linearly independent, because on the ordinary locus they record the nonconstant quotient value. Saturation excludes a common divisorial zero. Their common zero scheme

\[
\mathfrak B=V(s_0,s_1)
\tag{P10}
\]

is empty or has codimension two. If nonempty, it is a local complete-intersection curve, including its possible nonreduced structure. The pencil

\[
g=[s_0:s_1]:X\dashrightarrow\mathbf P^1
\tag{P11}
\]

agrees with the retained ordinary quotient: at an ordinary \(x\), (P8) is precisely the line of target fiber sections vanishing on \(D_x\).

The conclusion is \(\mathcal H^0(\mathcal E)=\mathcal N\), not \(\mathcal E=\mathcal N\). Higher cohomology of \(\mathcal E\), including defects over special base fibers, is still allowed.

## The graph divisor and the higher correction

The truncation map \(\mathcal N\to\mathcal E\) followed by evaluation gives an injective sheaf map

\[
\mathcal N\boxtimes L\longrightarrow I_{\mathcal Z}.
\tag{P12}
\]

Its composite with \(I_{\mathcal Z}\hookrightarrow\mathcal O_{X\times Y}\) is multiplication by

\[
w=s_0t_1-s_1t_0.
\]

It is injective because this section is nonzero on the integral product. Let

\[
W=V(w)\subset X\times Y.
\tag{P13}
\]

Then \(\mathcal Z\subset W\) as closed subschemes and

\[
0\longrightarrow\mathcal N\boxtimes L
\longrightarrow I_{\mathcal Z}
\longrightarrow\mathcal R:=I_{\mathcal Z/W}
\longrightarrow0.
\tag{P14}
\]

Away from \(\mathfrak B\), \(W\) is the fiber product of the actual source pencil with \(f\). Over \(x\in\mathfrak B\), the equation \(w_x\) is identically zero and \(W_x=Y\). This whole-target fiber is not removed from (P14).

Set \(\mathcal E_{>0}=\tau_{\ge1}\mathcal E\). The octahedral triangle applied to (P3) and (P12) gives

\[
\boxed{
\pi_X^*\mathcal E_{>0}\otimes\pi_Y^*L
\longrightarrow\mathcal R
\longrightarrow\mathcal P
\longrightarrow
\bigl(\pi_X^*\mathcal E_{>0}\otimes\pi_Y^*L\bigr)[1].
}
\tag{P15}
\]

Thus the relative ideal \(\mathcal R\) is not automatically the full transformed kernel. The higher correction in (P15) must vanish before making that identification.

## Proper support is equivalent to the local pencil criterion

Fix \(x\) and let \(\eta\) be the generic point of \(Y\). The actual rank-one sheaf \(M_x\) becomes a one-dimensional vector space over \(k(Y)\) at \(\eta\). Restricting (P5) there gives

\[
(Q_x)_\eta
\simeq
\operatorname{Cone}\left(
\mathcal E_x\otimes_{\mathbf C}k(Y)
\longrightarrow k(Y)
\right).
\tag{P16}
\]

If \(Q_x\) has proper support, this cone is zero. Faithfulness of the field extension therefore forces

\[
\mathcal E_x\simeq\mathbf C[0]
\tag{P17}
\]

and forces its generic evaluation to be nonzero.

A perfect complex whose derived fiber is one-dimensional in degree zero is a line bundle in degree zero on a neighborhood of that point. For completeness, represent it locally by a bounded complex of finite free modules and cancel every differential having a unit entry. The remaining minimal complex has zero differentials after reduction at \(x\); (P17) leaves exactly one rank-one term in degree zero. The cancelled isomorphisms persist on an open neighborhood. Applying this to \(\mathcal E\) identifies it there with \(\mathcal N\).

If \(s_0(x)=s_1(x)=0\), the composite of evaluation with \(M_x\to\mathcal O_Y\) is zero by (P9). At \(\eta\) the latter map is an isomorphism, contradicting the nonzero generic evaluation in (P16). Thus \(x\notin\mathfrak B\).

Conversely suppose \(\mathcal E=\mathcal N[0]\) near \(x\) and \(x\notin\mathfrak B\). The evaluation in (P5) is then a map from one copy of \(L\) to \(M_x\), and its composite to \(\mathcal O_Y\) is the nonzero section cutting out \(F_{g(x)}\). That composite is injective, so evaluation is injective. Its cone is a coherent sheaf. It is the fiber of the relative ideal in (P14) and is annihilated by the fiber equation.

This proves the pointwise equivalence

\[
\boxed{
\operatorname{Supp}Q_x\ne Y
\iff
\bigl(\mathcal E\text{ is a line near }x
\ \text{and}\ x\notin\mathfrak B\bigr)
\iff Q_x\text{ is a coherent sheaf}.
}
\tag{P18}
\]

For the last reverse implication, the Euler rank of (P5) is \(1-\operatorname{rk}\mathcal E=0\). A coherent \(Q_x\) therefore has rank zero and proper support. The equivalence ensures \(Q_x\ne0\).

In particular, if either local condition in the middle fails, some cohomology sheaf of \(Q_x\) has support equal to all of \(Y\). Numerical rank zero does not remove that cohomology.

## The full coherent kernel gives the original source morphism

Applying (P18) at every source point proves that all \(Q_x\) are sheaves if and only if

\[
\mathcal E=\mathcal N[0],
\qquad
\mathfrak B=\varnothing.
\tag{P19}
\]

Under (P19), (P11) is an actual morphism \(g:X\to\mathbf P^1\), and

\[
\mathcal N\simeq g^*\mathcal O_{\mathbf P^1}(-1),
\qquad
W=X\times_{\mathbf P^1}Y,
\qquad
\mathcal P\simeq I_{\mathcal Z/W}.
\tag{P20}
\]

The ideal \(I_{\mathcal Z}\) is flat over \(X\) in the no-common-point setting: its derived restriction to every \(x\) is the actual sheaf \(M_x\), so the fiberwise Tor criterion gives flatness. Both the left and middle terms in (P14) are \(X\)-flat, and their map remains injective on every fiber by (P18). The cokernel \(\mathcal P=\mathcal R\) is therefore \(X\)-flat.

This obtains a sheaf on the actual fiber product and a morphism on the original source. It does not merely produce a model birational to \(X\).

## A source morphism eliminates the higher defect

There is a converse beyond the formal kernel calculation.

**Proposition.** In the present theta-incidence setting, if the rational quotient \(g\) extends on \(X\), then (P19) holds.

First, \(\mathfrak B=\varnothing\): the kernel line of the generating pair for the extended morphism and \(\mathcal N\subset\mathcal O_X^2\) are saturated subsheaves with the same generic subspace. They are equal: a section of either maps to torsion in the torsion-free quotient by the other. Thus \(\mathcal N\) is the line subbundle defining the extended morphism. Since \(f\circ e=g\circ p\) on a dense open of the integral incidence, the equality holds everywhere. Hence \(\mathcal Z\) lies in the actual fiber product.

For general \(b\), both fibers \(X_b\) and \(Y_b\) are smooth abelian surfaces. For \(Y_b\) this is the retained theorem. For \(X_b\), adjunction gives a trivial canonical bundle and the retained quotient analysis identifies its birational type with the abelian theta-parameter surface. A birational map between smooth abelian surfaces is an isomorphism; this also follows by extending the map and its inverse using [Milne, Theorem 3.1](https://www.jmilne.org/math/xnotes/AVs.pdf).

Shrink to a dense base open where \(\mathcal Z_b\) is geometrically integral. This is permitted by the connected generic-fiber argument in the quotient note and openness of geometric integrality in the flat family \(\mathcal Z\to\mathbf P^1\). It is an integral codimension-one subscheme of the smooth fourfold \(X_b\times Y_b\), hence a Cartier divisor. On dense ordinary opens it is the universal theta divisor under the abelian parameter isomorphism. Taking the closure identifies it with that entire universal divisor.

Consequently, for every \(z\in X_b\), the transposed curve on \(Y_b\) is a theta translate. The universal theta family is flat over \(X_b\); flatness lifts to the total projection \(p\) near \(X_b\), using flatness of both source and target over the smooth base curve. Thus these are actual ideal-sheaf fibers, not merely set-theoretic limiting cycles. Formula (P7) gives

\[
\{Q_z:z\in X_b\}
=
\{i_{b*}(\mathcal O_{Y_b}(-\Theta_b)\otimes P):
P\in\operatorname{Pic}^0(Y_b)\}.
\tag{P21}
\]

The entire family in (P21) is present. Restricting to an unspecified dense open of \(\operatorname{Pic}^0\) would not suffice for the next step.

Fix any \(x\in X\), including a point over a singular fiber, and choose general \(b\ne g(x)\). Full faithfulness gives

\[
R\operatorname{Hom}_Y(Q_z,Q_x)=0
\qquad(z\in X_b).
\tag{P22}
\]

For the smooth Cartier fiber inclusion \(i_b\), its normal line is trivial, so \(i_b^!Q_x\simeq L i_b^*Q_x[-1]\). Equations (P21)–(P22) therefore make \(L i_b^*Q_x\) orthogonal to every degree-zero twist of a fixed theta line on \(Y_b\).

Those line bundles form a spanning class by [Mukai, *Duality between \(D(X)\) and \(D(\widehat X)\)*, Theorem 2.2, printed p. 156](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-dx-and-with-its-application-to-picard-sheaves.pdf). Explicitly, the corresponding Fourier–Mukai transform of the fixed-twist object has zero derived fiber at every point of the dual abelian surface. Derived Nakayama makes that transform zero, and Mukai's equivalence makes the original object zero. Hence

\[
L i_b^*Q_x=0
\quad\text{for general }b\ne g(x).
\tag{P23}
\]

An object with a cohomology sheaf supported on all of \(Y\) cannot satisfy (P23). Thus \(Q_x\) has proper support. Apply (P18) at this arbitrary \(x\). This proves coherence at every point and \(\mathcal E=\mathcal N\), including over singular base fibers.

The proposition proves no pointwise singular-fiber vanishing by semicontinuity. It obtains those vanishings from orthogonality to complete general-fiber spanning families after the source morphism has been supplied.

## The base locus is equivalent to horizontal full support

Let \(\Gamma_g\subset X\times\mathbf P^1\) be the closure of the source graph. The actual map

\[
(p,f\circ e):\mathcal Z\longrightarrow\Gamma_g
\tag{P24}
\]

is proper and dominant. Its image is all of \(\Gamma_g\). Since the dimensions are four and three, every fiber has dimension at least one.

If \(g\) is indeterminate at \(x\), then \((\Gamma_g)_x=\mathbf P^1\). A proper surjection from \(\mathcal Z_x\) onto this curve with all fibers of dimension at least one has a component of dimension at least two dominating \(\mathbf P^1\). The no-common-point condition excludes a three-dimensional \(\mathcal Z_x=Y\). Therefore that component is a horizontal prime of the full effective divisorial support \(S_x\).

Conversely, if \(g\) is a morphism, the equality \(f\circ e=g\circ p\) puts the entire \(\mathcal Z_x\), and hence \(S_x\), in one fiber of \(f\). We have proved

\[
\boxed{
g\text{ extends on }X
\iff
\text{every full }S_x\text{ is vertical}
\iff
\text{every }Q_x\text{ is a coherent fiber sheaf}.
}
\tag{P25}
\]

The forward condition does not require regularity of a full tangent section. The full scheme support and its possible nonreduced components remain in (P24).

## What a relative moduli construction still needs

The ordinary twist gives a family of theta lines on general abelian fibers. A relative sheaf or compactified-Picard moduli space can describe those objects, but its projectivity does not prove (P19) for the original source. At a pencil base point the actual graph divisor has whole-\(Y\) fiber; at a higher-cohomology defect (P15) changes the kernel. Either phenomenon is visible in the actual point transforms and cannot be replaced by their generic sheaf limits.

Even after (P20), simplicity does not by itself prove stability with respect to a fixed polarization on every reducible singular fiber, or identify \(X\) with a chosen compactified-Picard component. Such an identification must retain the actual flat kernel, its special objects, and any needed stability condition. The argument above uses no claim that an equivalence fixing ordinary points is geometric.

There is a concrete categorical reason for this caution. On a smooth strict Calabi–Yau threefold containing a \((-1,-1)\) curve \(C\), the sheaf \(S=\mathcal O_C(-1)\) is spherical and its twist fixes every skyscraper off \(C\). It is nevertheless a nontrivial equivalence. If a line bundle \(A\) has \(AC=d>0\), regular-immersion duality gives

\[
R\operatorname{Hom}(S,A)\simeq\mathbf C^d[-2],
\qquad
\mathcal H^0(T_S A)=A,\quad
\mathcal H^1(T_S A)=S^{\oplus d}.
\tag{P26}
\]

Thus even a spherical complex with an invertible degree-zero term can retain higher cohomology on a curve. Formula (P26) is comparison data, not a construction of an eligible ideal kernel violating (P25).

The remaining actual question is whether the given everywhere-nodal ideal incidence forces \(\mathfrak B=\varnothing\), or whether a horizontal full \(S_x\) can occur. This note supplies an exact reduction to that question. It does not construct such a counterexample or infer basepoint-freeness from generic relative geometry.
