# Cohomological quotient transport

Later continuation: [invariant-cone polarization](quotient-cone-action.md) bounds all free quotients with trivial rational degree-two action at every Euler characteristic, without requiring trivial degree-three action. The transport theorem below remains a separate result with its original hypotheses.

Date: 2026-10-12. Status: a proved deformation-transport result for the joint cohomological kernel, and a complete reduction of the degree-two kernel for Euler-zero covers. Residual actions faithful on degree-two cohomology are not covered.

## Result

A strict Calabi–Yau threefold means a smooth connected complex projective threefold \(Y\) with \(K_Y\simeq\mathcal O_Y\) and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). Simple connectedness is not assumed.

Define the intrinsic finite group
\[
C(Y)=
\ker\!\left[
\operatorname{Aut}(Y)\longrightarrow
\operatorname{GL}\!\left(H^2(Y,\mathbb Q)\right)
\times
\operatorname{GL}\!\left(H^3(Y,\mathbb Q)\right)
\right].
\tag{1}
\]

**Theorem.** Fix finitely many smooth deformation classes of strict Calabi–Yau threefolds, using the relation of the input. The free finite quotients \(Y/G\) with \(G\subseteq C(Y)\) occupy finitely many smooth deformation classes.

More precisely, fix one representative \(Y_0\) of one covering deformation class. Every such quotient of a member of that class is deformation equivalent to \(Y_0/G_0\) for some subgroup \(G_0\subseteq C(Y_0)\) acting freely. In particular, the number of quotient deformation classes is at most the number of subgroups of the finite group \(C(Y_0)\).

No preassigned deck-order bound, uniform polarization bound, or algebraically bounded collection representing the entire covering deformation class is required.

**Euler-zero consequence.** If \(e(Y)=0\), every free quotient preserving Picard rank satisfies the theorem's hypothesis:
\[
\rho(Y/G)=\rho(Y)
\quad\Longrightarrow\quad G\subseteq C(Y).
\tag{2}
\]
This consequence holds in arbitrary Picard rank and does not require finite fundamental group.

For an arbitrary free strict Calabi–Yau action \(G\) on an Euler-zero cover, put
\[
K=\ker\!\left(G\longrightarrow\operatorname{GL}(H^2(Y,\mathbb Q))\right).
\tag{3}
\]
The intermediate quotients \(Y/K\) therefore occupy finitely many deformation classes when the covers do. The residual group \(G/K\) acts faithfully on \(H^2(Y/K,\mathbb Q)\). Thus the degree-two kernel is removed at the level of complex deformation classes, rather than only at the level of order bounds or topology.

## Finiteness of the intrinsic group

The exponential sequence gives
\[
\operatorname{Pic}(Y)\simeq H^2(Y,\mathbb Z).
\tag{4}
\]
Let \(N\) be the exponent of the finite torsion subgroup of this group, taking \(N=1\) if there is no torsion. If \(g\) acts trivially on \(H^2(Y,\mathbb Q)\), then, for every line bundle \(L\),
\[
g^*(L^{\otimes N})\simeq L^{\otimes N}.
\tag{5}
\]
Choose \(L\) ample. All elements of \(C(Y)\) consequently belong to the polarized automorphism group \(\operatorname{Aut}(Y,L^{\otimes N})\).

Contraction with a holomorphic volume form gives
\[
H^0(Y,T_Y)\simeq H^0(Y,\Omega_Y^2)=0.
\tag{6}
\]
The polarized automorphism group is an algebraic group of finite type with zero-dimensional tangent space; in characteristic zero it is finite and reduced. This proves that \(C(Y)\) is finite. The use of \(N\) makes the argument valid with Picard torsion.

## A finite étale group over a deformation family

Let
\[
f:\mathcal Y\longrightarrow S
\tag{7}
\]
be a smooth projective family of strict Calabi–Yau threefolds over a connected smooth complex quasi-projective base. Choose a relatively ample line bundle \(\mathcal L\). Smooth proper topological local triviality makes the torsion exponent \(N\) in (4) constant along the family.

The relative polarized automorphism scheme
\[
\mathcal A=\operatorname{Aut}_S(\mathcal Y,\mathcal L^{\otimes N})
\tag{8}
\]
is of finite type, as is seen after choosing a relative projective embedding. It is proper by the Matsusaka–Mumford extension theorem: the smooth fibers are not ruled. Its fibers are finite and reduced by (6), so \(\mathcal A\to S\) is finite and unramified.

The precise primary source for properness in this Calabi–Yau setting is [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, printed p. 691](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf). His Lemma 2.6, printed p. 693, supplies the local extension statement used next. That paper uses the strict convention and does not impose simple connectedness.

Inside \(\mathcal A\), take the locus \(\mathcal C\) of automorphisms acting as the identity on both rational cohomology local systems
\[
R^2f_*\mathbb Q,\qquad R^3f_*\mathbb Q.
\tag{9}
\]
The induced cohomological endomorphism is locally constant on the automorphism parameter scheme. Thus the identity condition is open and closed; equivalently it selects a union of connected components. The fibers of \(\mathcal C\) are exactly the intrinsic groups \(C(Y_s)\), by (5).

Every element of \(\mathcal C_s\) extends over every sufficiently small deformation of \(Y_s\), fixing the deformation base and the polarization. One can use Szendrői's Lemma 2.6 directly, or see the reason as follows. The action on \(H^3(Y_s,\mathbb C)\) fixes the volume form and the Kuranishi tangent space
\[
H^1(Y_s,T_{Y_s})\simeq H^{2,1}(Y_s).
\tag{10}
\]
The Kuranishi germ is smooth by Bogomolov–Tian–Todorov. A finite-order automorphism of a smooth germ is analytically linearizable, so triviality of its tangent action makes its action on the germ trivial. Universality then extends the automorphism to the family over that germ. The extension still fixes the polarization, whose class is discrete.

These local extensions show that the finite unramified morphism \(\mathcal C\to S\) is étale at every point. Hence
\[
\boxed{\mathcal C\longrightarrow S\ \text{is a finite étale group scheme}.}
\tag{11}
\]
In particular its abstract fiber group is locally constant and is the same up to isomorphism throughout \(S\). Its definition is independent of the relative polarization used to construct it.

This is the point that fails for arbitrary automorphisms: their deformation locus need not be open in the covering deformation space. Properness alone would only give a finite unramified parameter scheme, with possible automorphisms appearing on special loci. Triviality on \(H^3\) supplies the local extension that eliminates that issue here.

## Transport of a free subgroup

Fix a finite group \(G\) and an injection \(G\hookrightarrow C(Y_{s_0})\). Because \(\mathcal C\) is finite étale, the parameter scheme of homomorphisms
\[
\operatorname{Hom}(G,\mathcal C)
\tag{12}
\]
is finite étale over \(S\): étale locally it is the constant finite set of homomorphisms into one finite group. Injectivity selects an open-and-closed subset.

Freeness also selects open-and-closed components. Indeed, after pulling back to the parameter scheme, \(G\) acts on the entire smooth projective family. A \(G\)-invariant horizontal connection, obtained by averaging over the finite group, gives equivariant Ehresmann triviality along paths. Thus the diffeomorphism type of the \(G\)-action, and in particular whether it is free, is locally constant on the base.

Take the connected component \(S'\) containing the prescribed free action. It is a finite étale surjective cover of \(S\). Surjectivity follows because the image of a nonempty component under a finite étale morphism is open and closed and \(S\) is connected.

On \(\mathcal Y_{S'}\), the group \(G\) now acts freely over \(S'\). The quotient
\[
\mathcal X=\mathcal Y_{S'}/G\longrightarrow S'
\tag{13}
\]
is smooth and projective. For projectivity, the norm of a relative ample bundle has its canonical permutation linearization and descends to a relative ample bundle. Cohomological triviality in degree three makes the action preserve the holomorphic volume form of every fiber, so the quotient has trivial canonical bundle. Its \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) vanish by finite étale descent.

Since \(S'\) is smooth and quasi-projective, (13) is an allowed family in the input's exact deformation relation. Every free action in \(C(Y_{s_0})\) therefore transports to an action on any prescribed fiber of (7), after choosing a point over that fiber.

For a finite chain of covering deformation families, repeat this construction at each link. Each transported action remains in the intrinsic cohomological kernel, so the next link can use its own relative polarization. The final action lies on the chosen representative \(Y_0\). The finiteness of \(C(Y_0)\) proves the theorem.

## Euler characteristic and the kernel

Let \(g\ne1\) act freely on a strict Calabi–Yau threefold and suppose that \(g^*\) is the identity on \(H^2(Y,\mathbb Q)\). The first and fifth Betti numbers vanish. Poincaré duality makes the action on \(H^4\) trivial as well, and a holomorphic automorphism preserves orientation. The topological Lefschetz number is therefore
\[
0=L(g)=2+2b_2(Y)-\operatorname{Tr}\!\left(g^*|H^3(Y,\mathbb Q)\right).
\tag{14}
\]
On the other hand,
\[
e(Y)=2+2b_2(Y)-b_3(Y).
\tag{15}
\]

If \(e(Y)=0\), equations (14)–(15) give trace \(b_3(Y)\). Every eigenvalue has absolute value one, since \(g\) has finite order. Equality of the trace with the dimension forces every eigenvalue to equal one; finite-order semisimplicity then gives
\[
g^*|H^3(Y,\mathbb Q)=1.
\tag{16}
\]
Thus every element of the kernel (3) lies in \(C(Y)\).

For a free quotient, rational pullback identifies
\[
H^2(Y/G,\mathbb Q)\simeq H^2(Y,\mathbb Q)^G.
\tag{17}
\]
Equality of Picard ranks means that this invariant space is the whole space, proving (2). Likewise, pullback identifies \(H^2(Y/K,\mathbb Q)\) with \(H^2(Y,\mathbb Q)\), and the residual representation has kernel exactly \(K\). This proves the claimed faithful-action reduction.

If \(e(Y)>0\), the trace required in (14) exceeds \(b_3(Y)\), which is impossible for a finite-order operator. Hence a free finite action on such a \(Y\) is already faithful on \(H^2(Y,\mathbb Q)\).

There is also an exact explanation for the remaining negative-Euler case. Suppose \(G\) acts freely, preserves the volume form, acts trivially on \(H^2\), and has order \(m>1\). Write \(b=b_2(Y)\). Then
\[
h^{2,1}(Y)=b-\frac{e(Y)}2,\qquad
h^{2,1}(Y/G)=b-\frac{e(Y)}{2m}.
\tag{18}
\]
Finite étale tangent-space descent identifies the latter with the dimension of the invariant Kuranishi tangent space. Therefore the action's local deformation locus has codimension
\[
h^{2,1}(Y)-h^{2,1}(Y/G)
=
-\frac{e(Y)}2\left(1-\frac1m\right).
\tag{19}
\]
For \(e(Y)<0\), this is positive. The full-neighborhood transport argument above consequently cannot apply to these actions. Formula (19) identifies a genuine local distinction, rather than merely a missing uniform polarization estimate.

## Scope of the remaining reduction

Combine this result with [the order and numerical reduction](finite-quotient.md) and [the topological and rank-two reduction](quotient-family.md).

* For Euler-zero covers, actions preserving Picard rank are completely controlled in complex deformation. Arbitrary actions first pass through one of finitely many intermediate quotient deformation classes; only the residual degree-two-faithful actions remain.
* For positive-Euler covers, the degree-two action is faithful from the beginning.
* For negative-Euler covers, the degree-two kernel can have a proper local deformation locus of the explicit codimension (19), and its global components remain uncontrolled here.
* Across all signs, the preceding rank-two result already controls quotients of Picard rank at most two under the finite simply connected covering-data hypothesis.

The new theorem is a global equivariant-family statement for its stated sector. It does not replace finite covering deformation classes by algebraic boundedness, and it does not identify local equivariant deformation smoothness with global component finiteness outside that sector.
