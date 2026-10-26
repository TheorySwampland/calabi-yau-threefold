# Cotangent rigidity for a complete plane history

Date: 2026-10-27. Status: a birational rigidity criterion from canonical symmetric-cotangent lattices, and its application to the equality case of a complete compensation history whose exact initial negative part consists of disjoint crepant exceptional planes. The argument uses the established common endpoint, reflexive zero-wall descent and the local scalar-quotient criterion. These deductions await independent mathematical review. The result concerns the stated finite rational history; arbitrary exceptional support and unrestricted deformation finiteness remain separate.

## Result

Let \(f:X\to Y\) be a projective crepant contraction from a smooth projective Calabi–Yau threefold. Assume it contracts exactly the disjoint divisors
\[
E_1,\ldots,E_s\simeq\mathbb P^2,
\qquad N_{E_i/X}\simeq\mathcal O_{\mathbb P^2}(-3),
\tag{SC1}
\]
and is an isomorphism elsewhere. Equivalently, the exceptional points of \(Y\) are scalar \(\frac13(1,1,1)\) quotient points with their standard crepant resolutions. Let
\[
L=f^*D=P_0+N_0,
\qquad N_0=N_\sigma(L)=\sum_{i=1}^s a_iE_i,
\qquad a_i>0,
\tag{SC2}
\]
be rational, with a finite directed smooth-flop history taking \(P_0\) to a nef class. Use the [common endpoint construction](general-shared-exceptional-selection.md) to contract the transformed exact negative support while preserving that nef class.

Then
\[
\boxed{
c_2(X)L=0\quad\Longrightarrow\quad
D\text{ is nef on the original }Y,
\quad L\text{ is nef},
\quad N_0=0.
}
\tag{SC3}
\]
Thus equality is incompatible with a nonzero negative part of the form (SC2). The assumptions may instead allow some coefficients to vanish, provided \(f\) contracts precisely the actual positive-coefficient support. The finite-history premise is supplied by the existing result when \(L\) is rational and \(\mathbb Q\)-effective.

The point is a complete-history argument. A source-SNC ordinary flop meeting the support at three points can have zero rank-three logarithmic cost. It is not excluded step by step. The proof instead shows that an entire equality history would identify the original canonical target with its nef endpoint.

## Contracting the actual plane support

The required projective contraction exists for every chosen collection of disjoint planes in (SC1). Choose an ample Cartier divisor \(H\) and write \(H|_{E_i}=d_i h_i\), with \(d_i>0\). The rational divisor
\[
A=H+\sum_i\frac{d_i}{3}E_i
\tag{SC3a}
\]
restricts trivially to each chosen plane. Every other irreducible curve has positive \(A\)-degree: it is not contained in any chosen \(E_i\), so the exceptional-divisor contributions are nonnegative and its \(H\)-degree is positive. Thus \(A\) is nef and big. The basepoint-free theorem, applied on the smooth threefold with \(K_X\sim0\), makes a multiple semiample. Its Stein-factorized morphism is birational and contracts exactly the chosen planes. Their standard \(\mathcal O(-3)\) neighborhoods give the scalar quotient points in (SC1); the target is smooth elsewhere and is \(\mathbb Q\)-factorial.

If a rational \(L\) is numerically trivial on these planes, it descends numerically to a rational divisor class on this target. Indeed, the \(\mathbb Q\)-Cartier pushforward \(D=f_*L\) has \(L-f^*D=\sum_i b_iE_i\); intersection with a line in each disjoint plane gives \(-3b_i=0\). If an original morphism already contracts all the selected planes, it factors through this partial contraction, so an original pullback class remains a pullback. Consequently the theorem can always be applied to the actual positive-coefficient plane support, without contracting additional zero-coefficient components.

## The normalized symmetric cube

Write \(E=\sum_iE_i\) and
\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
\mathcal W_X=
\operatorname{Sym}^{[3]}\mathcal F_E\otimes\mathcal O_X(-E).
\tag{SC4}
\]
This is the rank-ten representation
\[
\rho(V)=\operatorname{Sym}^3V\otimes\det(V)^{-1}
\]
of the rank-three logarithmic sheaf. Its scalar weight is zero. The standard symmetric-power Chern calculation gives
\[
c_1(\mathcal W_X)=0,
\qquad
-\operatorname{ch}_2(\mathcal W_X)
=15\left(c_2(X)+\frac23E^2-[Z_E]\right)
=15\Theta_E.
\tag{SC5}
\]
The identity is numerical and applies to the reflexive extensions on every smooth model, since it is a codimension-two Chern calculation.

The [logarithmic residue calculation on an exceptional plane](general-canonical-reflexive-selector.md#canonical-cotangent-pullback-at-a-scalar-quotient) gives
\[
\mathcal F_E|_{E_i}\simeq\mathcal O_{\mathbb P^2}(-1)^{\oplus3}.
\]
Therefore
\[
\boxed{\mathcal W_X|_{E_i}\simeq\mathcal O_{E_i}^{\oplus10}.}
\tag{SC6}
\]
In particular, \(\Theta_EE_i=0\).

There is an actual canonical bundle downstairs. Put
\[
\mathcal W_Y=\operatorname{Sym}^{[3]}\Omega_Y^{[1]},
\tag{SC7}
\]
using a trivialization of \(K_Y\). This sheaf is locally free: at a scalar \(\mu_3\) point, the group acts trivially on the symmetric cube of its cotangent representation. Moreover the identification off \(E\) extends to
\[
\boxed{\mathcal W_X\simeq f^*\mathcal W_Y.}
\tag{SC8}
\]

For a direct local verification, use \(t=x_0^3\), \(y=x_1/x_0\), \(z=x_2/x_0\) on the standard resolution of the scalar quotient. The cover differentials have the form
\[
\begin{pmatrix}dx_0\\dx_1\\dx_2\end{pmatrix}
=t^{1/3}
\begin{pmatrix}1/3&0&0\\y/3&1&0\\z/3&0&1\end{pmatrix}
\begin{pmatrix}dt/t\\dy\\dz\end{pmatrix}.
\tag{SC9}
\]
The matrix has unit determinant. Its symmetric cube shows that the invariant cubic differentials generate exactly
\[
t\operatorname{Sym}^3\langle dt/t,dy,dz\rangle
=\operatorname{Sym}^3\Omega_X^1(\log E)(-E).
\]
This proves (SC8) with its canonical identification as rational symmetric differentials, not merely an abstract isomorphism of bundles.

## Propagation through a zero history

The logarithmic telescoping identity at coefficient \(2/3\) has nonnegative step and endpoint terms. Its initial weighted term is zero by (SC6). Hence the assumption \(c_2(X)L=0\) forces every directed logarithmic step cost to vanish. By (SC5), every corresponding \(-\operatorname{ch}_2(\mathcal W)\) step cost vanishes as well.

The [zero-wall descent theorem](general-reflexive-zero-wall-descent.md) then has two consequences at each smooth flop:

* The rank-ten sheaves on the two models are vector bundles near the exceptional loci and descend from the same vector bundle near the common contraction points.
* Their pullbacks to a common resolution are canonically isomorphic, extending the given identification on the common open set.

Since the initial \(\mathcal W_X\) is locally free everywhere, induction shows that every transported \(\mathcal W_j\) is locally free everywhere. The canonical pullback identifications compose over a common resolution of the finite history.

They also preserve (SC6) on the normalizations of the transformed prime divisors. To see this, resolve the birational map between one original prime and its transform. The pulled-back bundles agree, and the old one is trivial. If \(\widetilde E\to E_j^\nu\) is the resulting proper birational morphism to the normalization, then
\[
(\widetilde E\to E_j^\nu)_*\mathcal O_{\widetilde E}
=\mathcal O_{E_j^\nu}.
\]
Projection formula therefore makes the bundle on \(E_j^\nu\) trivial. In particular,
\[
\boxed{
\nu_j^*(\mathcal W_j|_{E_{i,j}})
\simeq\mathcal O_{E_{i,j}^{\nu}}^{\oplus10}
\quad\text{for every surviving prime.}
}
\tag{SC10}
\]
This argument allows nonnormal transformed divisors.

## Descent through the exceptional contraction program

Let \(Z\) be the smooth model where the positive part is nef. The common endpoint is obtained by a finite \(P_Z\)-trivial program for the effective exact negative part \(N_Z\), contracting precisely its prime support. Every curve contracted in this program lies in the current support: an effective divisor has nonnegative degree on a curve not contained in its support, whereas these steps are \(N\)-negative.

Equation (SC10) says that \(\mathcal W_Z\) and its dual are numerically trivial on every curve in that support. Hence they are relatively nef for each contraction in the program. The [Greb–Kebekus–Peternell–Taji descent theorem](general-reflexive-zero-wall-descent.md#the-descent-input-and-localization) descends \(\mathcal W\) to a vector bundle on the contraction target. All targets are klt, and all morphisms are projective, as required by that theorem.

At a flip, pull this descended bundle to the flipped model; it agrees with the corresponding reflexive transform off the exceptional locus and therefore is that transform. At a divisorial contraction, retain the descended bundle. In either case its pullback to the normalization of every surviving support prime is still trivial: compare on a common resolution and use the same projection argument as for (SC10). Induction consequently gives a vector bundle \(\mathcal W_T\) on the canonical endpoint \(T\).

Every prime divisor outside the support survives the program, and its generic point lies in the common isomorphism locus. After all support primes have been contracted, there is therefore an open set of \(T\), with complement of codimension at least two, on which the descended bundle agrees with the canonical symmetric cube of the cotangent sheaf. Small modifications can introduce curves outside the strict support, so an isomorphism of the entire support complements is not being assumed. Normality and reflexive uniqueness give
\[
\boxed{
\mathcal W_T\simeq\operatorname{Sym}^{[3]}\Omega_T^{[1]}.
}
\tag{SC11}
\]
The canonical divisor of \(T\) is Cartier and trivial, since the program is crepant. The [scalar-cotangent quotient criterion](general-scalar-cotangent-quotient.md) now implies that every singularity of \(T\) is an isolated scalar \(\frac13(1,1,1)\) quotient. The original \(Y\) has the same allowed local singularities.

The birational map
\[
\chi:Y\dashrightarrow T
\tag{SC12}
\]
is small: both sides retain precisely the prime divisors outside the original fixed support, and precisely that support was contracted. Both targets are \(\mathbb Q\)-factorial. On a common resolution \(p:R\to Y\), \(q:R\to T\), the preceding descent and zero-wall identifications give
\[
\boxed{
p^*\mathcal W_Y\simeq q^*\mathcal W_T,
}
\tag{SC13}
\]
with the canonical identification of symmetric differentials on the common function field. This compatibility is essential in the next argument.

## Rigidity of the canonical cotangent lattice

The following lemma is independent of the plane calculation.

**Lemma.** Let \(Y,T\) be normal projective \(\mathbb Q\)-factorial threefolds with isolated singularities and trivial canonical bundle. Suppose a small birational map \(\chi:Y\dashrightarrow T\) has locally free sheaves
\[
\mathcal W_Y=\operatorname{Sym}^{[3]}\Omega_Y^{[1]},
\qquad
\mathcal W_T=\operatorname{Sym}^{[3]}\Omega_T^{[1]}.
\]
If their pullbacks to a common resolution agree by the canonical rational-differential identification, then \(\chi\) is an isomorphism.

**Proof.** Let \(G\) be the normalization of the graph in \(Y\times T\), with projections \(p_G,q_G\). The asserted bundle isomorphism descends from a resolution to \(G\), since the source is normal and the two Hom sheaves are locally free; pushforward of the structure sheaf under a proper birational resolution is \(\mathcal O_G\). Thus the two pulled-back symmetric-cotangent lattices agree at every codimension-one point of \(G\).

If \(\chi\) is not an isomorphism, \(p_G\) has an exceptional prime divisor \(A\). Indeed, a projective small birational morphism onto a \(\mathbb Q\)-factorial normal variety is an isomorphism: a relatively ample Cartier divisor upstairs would be the pullback of its \(\mathbb Q\)-Cartier pushforward, contradicting relative ampleness on a contracted curve. If \(p_G\) were an isomorphism but \(\chi\) were not, apply the same observation to \(q_G\).

Smallness of \(\chi\) implies that both images of \(A\) have dimension at most one. The normalization of the graph is finite over the graph, so \(A\) maps finitely onto a two-dimensional subset of
\[
p_G(A)\times q_G(A).
\]
Consequently both images are curves, say \(C,C'\), and
\[
A\longrightarrow C\times C'
\tag{SC14}
\]
is generically finite. Their generic points lie in the smooth loci because the singularities of \(Y,T\) are isolated.

At the generic point of \(A\), the normal threefold \(G\) is regular. Let \(R_A\) be this discrete valuation ring and \(K\) the common function field. The pullbacks of \(\Omega_Y^1\) and \(\Omega_T^1\) are free rank-three lattices
\[
M_Y,M_T\subset\Omega^1_{K/\mathbb C}
\]
over \(R_A\). Their symmetric cubes agree by hypothesis. Choose elementary divisors \(\lambda_1,\lambda_2,\lambda_3\) for the two lattices. The elementary divisors of their symmetric cubes include \(3\lambda_1,3\lambda_2,3\lambda_3\); equality of the symmetric-cube lattices forces every \(\lambda_i=0\). Hence
\[
M_Y=M_T.
\tag{SC15}
\]
For a normalized symmetric cube rather than the raw symmetric cube, the same calculation first makes the three \(\lambda_i\) equal; the common canonical-volume trivialization then makes their sum zero and gives (SC15).

Map the two lattices to the cotangent space of the function field of \(A\). The first image is the one-dimensional space generated by differentials from \(C\); the second is the corresponding one-dimensional space from \(C'\). Equation (SC15) makes these spaces equal. But the generically finite map (SC14) is separable in characteristic zero, so differentials from its two curve factors span a two-dimensional space in \(\Omega^1_{\mathbb C(A)/\mathbb C}\). This contradiction proves the lemma. \(\square\)

An abstract isomorphism between the two rank-ten bundles would not suffice: the lattice comparison uses the identification induced by the birational map on rational symmetric differential forms. The zero-history construction supplies exactly that identification.

## Completion of the equality argument

Apply the lemma to (SC12)–(SC13). It gives
\[
Y\simeq T
\]
by the original birational identification. The divisor class \(D\) has strict transform equal to the nef endpoint class \(\beta\): the difference between \(L\) and its positive part is precisely the support contracted on both sides. Thus \(D\) itself is nef on the original \(Y\). Its pullback \(L=f^*D\) is nef on \(X\), so the exact negative part \(N_\sigma(L)\) vanishes. This proves (SC3).

The proof uses the exact negative support, a finite history and the common endpoint. It does not infer nefness from a single zero-cost ordinary step, nor does it assume all transformed support components remain planes. Their normalizations only carry a trivial transported rank-ten bundle during the argument; their endpoint geometry is recovered from the descended canonical cotangent representation.

## Relation to a mixed initial invariant

The [uniform representation obstruction](general-canonical-reflexive-selector.md#the-scalar-weight-obstruction) is compatible with this theorem. The representation in (SC4) has zero scalar weight, pays the plane initial term, and can have zero cost at a noncontaining local step. The global rigidity lemma supplies the extra information that the local cost alone lacked.

For a mixed initial invariant whose positive conic contribution forces every conic coefficient in the exact negative part to vanish at equality, the remaining rational equality case reduces to (SC2), provided the actual plane support has the stated projective contraction. No mixed-support estimate is reproved here. A real limiting argument, an infinite flop history, or a target with arbitrary non-scalar canonical singularities needs its own additional input.
