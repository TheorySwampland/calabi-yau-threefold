# A common point forces a birational contraction

Date: 2026-10-27. Status: a new geometric alternative for an actual curve-ideal point family. The proof below is complete as a research deduction and awaits independent mathematical review. It removes the common-point alternative for Picard-rank-one targets and produces a specific contraction in general. It does not bound the resulting birational models or the curve degree.

## Statement

Let \(X,Y\) be smooth projective strict Calabi–Yau threefolds, and suppose

\[
\mathcal Z\subset X\times Y,\qquad
f:\mathcal Z\to Y,\qquad
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{1}
\]

is a flat family of connected reduced nodal curves with smooth general fiber. Write \(C_y=f^{-1}(y)\). The equivalence sends \(\mathcal O_y\) to \(I_{C_y}\), so

\[
y\ne z\ \Longrightarrow\ I_{C_y}\not\simeq I_{C_z}.
\tag{2}
\]

In particular, distinct parameters give distinct embedded curves.

Suppose \(x\in X\) belongs to every \(C_y\). It defines a section \(s:Y\to\mathcal Z\). Let

\[
N=N_{\mathcal Z/(X\times Y)},\qquad
E=s^*N^\vee,\qquad
L=(\det E)^\vee=s^*\omega_f,
\tag{3}
\]

and let

\[
B=\{y\in Y:x\text{ is a node of }C_y\}_{\mathrm{red}}.
\tag{4}
\]

**Theorem.** The line bundle \(L\) is nef, big, semiample, and not ample. The reduced locus \(B\) is nonempty and positive-dimensional, and

\[
\boxed{\qquad L^{\otimes2}|_B\simeq\mathcal O_B.\qquad}
\tag{5}
\]

For sufficiently divisible \(m>0\), the complete linear system \(|L^{\otimes m}|\), followed by Stein factorization, gives a nontrivial birational contraction

\[
\boxed{\qquad \varphi_x:Y\longrightarrow T_x,\qquad
\dim T_x=3,\quad \dim\varphi_x(B)=0.
\qquad}
\tag{6}
\]

Here \(T_x\) is normal and projective. No assertion that this contraction is small, divisorial, or replaceable by a prescribed flop is needed.

**Corollary.** If \(\rho(Y)=1\), then

\[
\bigcap_{y\in Y}C_y=\varnothing.
\tag{7}
\]

Consequently general members are disjoint, by the [incidence dimension argument](general-singular-curve-kernel-orthogonality.md#the-common-point-alternative). For a general \(C=C_{y_0}\), the determinant presentation of its incidence divisor in that note therefore applies without an extra disjointness assumption.

The theorem does not require stability of the original family, a nonfibered hypothesis, or a Hodge-bundle positivity theorem. Nefness comes from the tangent directions at the actual common point.

## A complete family cannot keep a common point smooth

The following elementary observation also applies to arbitrary flat curve families, without a nodal assumption away from the common point.

Suppose a flat family over a projective integral threefold \(Y\) has integral general member, distinct embedded members at distinct parameters, and a point \(x\) that is smooth on every member. Its relative tangent line at the constant section gives a morphism

\[
\tau:Y\longrightarrow\mathbf P(T_xX)\simeq\mathbf P^2.
\tag{8}
\]

Choose a positive-dimensional projective integral component \(F\) of a general fiber of \(\tau\), meeting the locus of integral members. All curves over \(F\) have the same tangent line at \(x\).

Choose regular parameters \(z_1,z_2,z_3\) at \(x\), represented by functions on an affine neighborhood, such that \(z_1\) is nonzero on this tangent line. The map from the family near the section to \(\mathbf A^1_F\) given by \(z_1\) is étale along the section. It identifies their formal completions along that section. Equivalently, the embedded germs have unique expressions

\[
z_2=\sum_{n\ge1}a_n z_1^n,\qquad
z_3=\sum_{n\ge1}b_n z_1^n,
\qquad
a_n,b_n\in H^0(F,\mathcal O_F).
\tag{9}
\]

For the formal local property used here, see [Stacks, §41.11, in particular Lemma 41.11.3](https://stacks.math.columbia.edu/tag/0257). The relative assertion also follows by lifting the inverse uniquely through each infinitesimal neighborhood of the section. The fixed coordinate \(z_1\) makes the local expressions glue, so the coefficients in (9) are global functions on \(F\).

Since \(F\) is projective and integral, all these functions are constant. Thus every member over \(F\) has the same formal branch at \(x\). Two integral closed curves in a smooth variety with that same formal branch coincide: otherwise their intersection is zero-dimensional, whereas its completed local ring at \(x\) contains the common one-dimensional branch. The integral members over \(F\) are therefore identical, contradicting the distinctness of parameters.

It follows that

\[
\boxed{\quad
\text{a common point must be singular on at least one member.}
\quad}
\tag{10}
\]

This proof uses a fiber of (8), so it does not assume that \(Y\) is nonfibered. The same argument will later apply to a general fiber of the semiample morphism in (6).

## The gradient and the node Hessian

Nodal fibers are local complete intersections. Flatness makes the embedding \(\mathcal Z\subset X\times Y\) regular of codimension two, as in the [preceding normal-bundle calculation](general-singular-curve-kernel-orthogonality.md#the-nodal-chern-calculation). Thus \(E\) in (3) is a vector bundle of rank two, including when the total space \(\mathcal Z\) is singular.

Let \(A=T_x^*X\), a fixed three-dimensional vector space. Taking the first-order terms of the equations of \(\mathcal Z\) at the constant section gives

\[
d:E\longrightarrow A\otimes\mathcal O_Y.
\tag{11}
\]

At a parameter where \(x\) is smooth on \(C_y\), this map has rank two. At a node it has rank one. Therefore \(B\) is the reduced rank-one degeneracy locus of \(d\). Since the general member is smooth, \(d\) has rank two generically.

Taking its second exterior power gives three global sections of \(L\), after choosing a basis of the constant space \(\bigwedge^2A\):

\[
\bigwedge^2d:\det E\longrightarrow
\bigwedge^2A\otimes\mathcal O_Y.
\tag{12}
\]

Their common zero locus has underlying reduced set \(B\). Thus they generate \(L\) away from \(B\), and at least one of them is a nonzero global section.

By (10), \(B\) is nonempty. Every component of a nonempty maximal-minor locus for a \(3\times2\) matrix has codimension at most two. Hence \(B\) has positive dimension. This is the elementary determinantal codimension bound, recorded in [Fulton, *Intersection Theory*, chapter “Degeneracy Loci and Grassmannians”](https://link.springer.com/chapter/10.1007/978-1-4612-1700-8_15). Expected codimension is not being assumed; \(B\) may have a divisorial component.

Restrict (11) to the reduced \(B\). It has constant rank one, so there are line bundles

\[
K=\ker(d|_B),\qquad
J=\operatorname{im}(d|_B),
\tag{13}
\]

and a rank-two tangent bundle along the node

\[
T=\bigl((A\otimes\mathcal O_B)/J\bigr)^\vee.
\tag{14}
\]

The second-order part of the equation represented by \(K\) defines a quadratic form

\[
q\in H^0\bigl(B,\operatorname{Sym}^2T^\vee\otimes K^\vee\bigr).
\tag{15}
\]

This form is intrinsic. After restricting to \(B\), an equation in the kernel of the linear part has order at least two. Changing its lift adds a product involving a first-order equation; that product vanishes on the tangent plane \(T\). Thus its quadratic part on \(T\) is well defined.

The nodal hypothesis says precisely that (15) is nondegenerate at every point. For the local quadratic criterion, see [Stacks, Lemma 53.19.3](https://stacks.math.columbia.edu/tag/0C46). Hence

\[
T\xrightarrow{\sim}T^\vee\otimes K^\vee.
\tag{16}
\]

Taking determinants gives

\[
(\det T\otimes K)^{\otimes2}\simeq\mathcal O_B.
\tag{17}
\]

The exact sequences defining \(J\) and \(T\) identify \(\det T\simeq J\), up to a constant one-dimensional factor, and \(\det E|_B\simeq K\otimes J\). Thus (17) is exactly

\[
(\det E|_B)^{\otimes2}\simeq\mathcal O_B,
\]

which proves (5). The statement is a tensor-square trivialization on the reduced locus; it is not merely an intersection-number equality.

## Nefness, semiampleness, and the contraction

For an integral curve \(\Gamma\subset Y\) not contained in \(B\), at least one section from (12) restricts nontrivially to \(\Gamma\). Therefore \(L\cdot\Gamma\ge0\). For \(\Gamma\subset B\), equation (5) gives \(L\cdot\Gamma=0\). It follows that \(L\) is nef.

It is also effective, since (12) has a nonzero component. Choose \(D\in|L|\) and a sufficiently small positive rational \(\epsilon\), so that \((Y,\epsilon D)\) is klt. Then

\[
K_Y+\epsilon D\sim_{\mathbf Q}\epsilon L
\tag{18}
\]

is nef. Threefold log abundance makes it semiample, and hence makes \(L\) semiample. The input is [Keel–Matsuki–McKernan, *Log abundance theorem for threefolds*, Theorem 1.1](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf), with [Matsuki's correction](https://arxiv.org/abs/math/0302360). Only the projective characteristic-zero, smooth-underlying-variety case is used here.

Take the semiample morphism with connected fibers

\[
\varphi:Y\longrightarrow T_0,\qquad
L^{\otimes m}\simeq\varphi^*H
\tag{19}
\]

for an ample line bundle \(H\) on the normal projective \(T_0\). Increase \(m\) to be even. By (5), the restriction of \(L^{\otimes m}\) to every connected component of \(B\) is trivial. The complete linear system is constant there, so \(\varphi(B)\) is finite.

The image cannot have dimension zero. In that case \(L\) is torsion, and any nonzero section in (12) trivializes it and has no zero. The rank-drop locus \(B\) would be empty, contradicting (10).

Suppose instead that \(1\le\dim T_0\le2\). A general fiber of \(\varphi\) avoids \(B\). Choose a projective integral component \(F\) of that fiber meeting the integral-member locus. The bundle \(L|_F\) is torsion, and a nonzero restricted minor section trivializes it. Ratios of the other minor sections are regular functions on \(F\), hence constant. Thus the tangent direction (8), which is defined on \(Y\setminus B\), is constant on \(F\).

Every \(C_y\) with \(y\in F\) is smooth at \(x\). The formal-coordinate argument (9) now makes all its integral members identical, again contradicting (2). Therefore

\[
\dim T_0=3.
\tag{20}
\]

The semiample line bundle \(L\) is big, and the connected-fiber morphism \(\varphi\) is birational. Finally, \(B\) contains a curve on which \(L\) has degree zero. Thus \(L\) is not ample and \(\varphi\) is nontrivial. This proves (6).

If \(\rho(Y)=1\), every nef and big line bundle is ample. This contradicts the conclusion just proved, establishing (7).

## What the inverse point object says without nodality

There is a useful constraint before invoking the node Hessian. It applies whenever the incidence is regular of codimension two in a neighborhood of the constant section, even if the fiber singularities there are worse than nodes.

Let \(j_x:Y\to X\times Y\) be the constant section of the ambient projection, and put

\[
A_x=Lj_x^*I_{\mathcal Z}.
\tag{21}
\]

Because the section lies in \(\mathcal Z\), a local Koszul resolution has zero differential after restricting its two defining equations to the section. Its cohomology bundles glue as

\[
\mathcal H^{-1}(A_x)=\det E,\qquad
\mathcal H^0(A_x)=E.
\tag{22}
\]

This local calculation does not assert a global splitting of \(A_x\). The inverse Fourier–Mukai transform of \(\mathcal O_x\) is

\[
G_x=\Phi^{-1}(\mathcal O_x)\simeq A_x^\vee[3].
\tag{23}
\]

Set \(F_x=G_x[-2]\otimes\det E\). Its cohomology bundles are \(E\) in degree \(-1\) and \(\mathcal O_Y\) in degree zero, so there is a triangle

\[
E[1]\longrightarrow F_x\longrightarrow\mathcal O_Y
\xrightarrow{\alpha_x}E[2],
\qquad \alpha_x\in H^2(Y,E).
\tag{24}
\]

Since \(F_x\) is a shift and line-bundle twist of the inverse image of a point,

\[
\operatorname{Ext}^{<0}(F_x,F_x)=0,\qquad
\operatorname{End}(F_x)=\mathbf C.
\tag{25}
\]

Thus \(\alpha_x\ne0\); otherwise (24) splits into two nonzero summands. The cohomology-sheaf hyper-Ext spectral sequence also gives

\[
H^0(Y,E)=H^1(Y,E)=0.
\tag{26}
\]

Indeed, \(H^0(E)\) survives in total degree \(-1\), while \(H^1(E)\) survives in total degree zero in addition to the scalar identity. Both must vanish by (25).

Equations (22)–(26) explain why identifying a common-point restriction with a direct sum of two bundles would be invalid. A global extension class is permitted and, in fact, required by the equivalence. The tangent and Hessian argument above supplies a geometric consequence that this local splitting calculation alone does not give.

## Scope of the remaining problem

The exclusion of a common point smooth on every fiber applies to arbitrary flat curve families with integral general member and the point-family distinctness property. The birational-contraction theorem additionally uses the ordinary-node Hessian at every parameter where the common point is singular. Worse singularities can make (15) degenerate, so they do not currently give the trivialization (5), the resulting nefness, or the contraction.

For an everywhere nodal kernel, the previous incidence dichotomy now has a more geometric form: either general source curves are disjoint, or each common point produces a nef and big line bundle whose contraction sends its node-at-that-point locus to finitely many points. For Picard-rank-one targets only the first alternative survives.

The first alternative makes the Hodge determinant an actual incidence divisor, but its degree and volume are still uncontrolled. In the second alternative, neither the degree of \(L\), the singular target \(T_x\), nor the number and geometry of its exceptional fibers has been bounded in terms of the fixed source \(X\). The present argument therefore produces the requested birational model from actual incidence geometry, while leaving the global upper-bound problem open.

Continuation on 2026-10-27: for the full maximal-minor scheme B of codimension two, [the source constraint](general-common-point-source-constraint.md) proves L³=2h⁰(O_B), c₂L=4L³+24, and generation of 2L. If L is generated, [the polarization theorem](general-common-point-polarization-bound.md) gives L³≤18, or ≤8 for its birational map, and bounded canonical ample models. Larger volume forces a basepoint functional concentrated at one exceptional fiber; eliminating it remains open.
