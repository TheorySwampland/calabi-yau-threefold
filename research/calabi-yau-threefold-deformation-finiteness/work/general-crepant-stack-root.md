# Weighted uniformization of an exceptional root

Date: 2026-10-27. Status: new deduction, subject to independent mathematical review. The result identifies a smooth stack surface from a specific Atiyah-class identity. Its application to a crepant exceptional tree requires actual contraction and connection transport to the final root; those operations are separate inputs. No ascent of the MCM condition is assumed.

## Result

Let \(\mathcal S\) be the canonical smooth Deligne–Mumford stack of a complex projective log del Pezzo surface \(S\). Thus \(\mathcal S\) is effective, has only isolated nontrivial stabilizers, and \(-K_{\mathcal S}\) is ample. Put

\[
\kappa=c_1(K_{\mathcal S})\in H^1(\mathcal S,\Omega^1_{\mathcal S}),
\]

and let \(A\) be the rank-three canonical extension

\[
0\longrightarrow\mathcal O_{\mathcal S}
\longrightarrow A
\longrightarrow T_{\mathcal S}
\longrightarrow0
\tag{SR1}
\]

with extension class \(\kappa\). Normalize the Atiyah class by \(\operatorname{tr}a(V)=c_1(V)\).

**Weighted-root criterion.** Suppose there is an endomorphism \(B\in H^0(\mathcal S,\operatorname{End}A)\) such that

\[
\boxed{a(A)=\kappa\otimes B.}
\tag{SR2}
\]

Then there are positive pairwise coprime integers \(a_1,a_2,a_3\) and a connected finite representable étale cover

\[
\boxed{\mathbf P(a_1,a_2,a_3)\longrightarrow\mathcal S,}
\tag{SR3}
\]

where the source is the weighted projective **stack**. This cover is the universal orbifold cover. On it,

\[
A\simeq\bigoplus_{i=1}^3\mathcal O(a_i),
\qquad
B=\operatorname{diag}\left(-\frac{a_1}{d},-\frac{a_2}{d},-\frac{a_3}{d}\right),
\qquad d=a_1+a_2+a_3.
\tag{SR4}
\]

In particular \(B\) is semisimple, with negative rational eigenvalues. If \(B\) is scalar, the cover is \(\mathbf P^2\). In general the weighted conclusion is necessary; (SR2) does not force a finite \(\mathbf P^2\) cover.

## Geometric input

We use two results about a complex log del Pezzo surface.

* Its smooth locus is covered by very free maps \(v:\mathbf P^1\to S_{\mathrm{reg}}\), so \(v^*T_{\mathcal S}\) is ample. This is [Xu, Theorem 1.4](https://arxiv.org/pdf/0810.2597).
* Its smooth locus has finite ordinary topological fundamental group. This is the theorem completed in [Gurjar–Zhang, Part II](https://repository.dl.itc.u-tokyo.ac.jp/records/40353).

The natural map \(\pi_1(S_{\mathrm{reg}})\to\pi_1^{\mathrm{orb}}(\mathcal S)\) is surjective. One can check this on the isolated quotient charts: deleting the center of \([\mathbb B^2/G]\) does not introduce a missing generator of its orbifold fundamental group. Consequently

\[
\pi_1^{\mathrm{orb}}(\mathcal S)\text{ is finite.}
\tag{SR5}
\]

Finite covers used below can be constructed by a finite étale cover of \(S_{\mathrm{reg}}\), followed by normalization over \(S\). Locally the induced stack maps are \([\mathbb B^2/H]\to[\mathbb B^2/G]\), for subgroups \(H\subset G\). In particular the covers are algebraic, representable, and étale on the canonical stacks. Their coarse spaces are again log del Pezzo surfaces: their canonical divisors are pulled back under finite quasi-étale maps.

No slope condition on either an ordinary sheaf or an orbifold bundle is used.

## Eigenvalue and nilpotent part

Because \(\mathcal S\) is connected and proper, the characteristic polynomial of \(B\) has constant coefficients. Its generalized eigenspaces give a vector-bundle decomposition

\[
A=\bigoplus_\lambda A_\lambda.
\tag{SR6}
\]

Restriction of (SR2) to a summand gives \(a(A_\lambda)=\kappa\otimes B_\lambda\).

Choose a very free map \(v:\mathbf P^1\to S_{\mathrm{reg}}\), and write

\[
n=\deg v^*K_{\mathcal S}<0,
\qquad
v^*A_\lambda=\bigoplus_j\mathcal O_{\mathbf P^1}(e_j).
\tag{SR7}
\]

Order the degrees in this Birkhoff–Grothendieck splitting. An endomorphism is block triangular, because there are no maps from a larger degree to a smaller degree. On a diagonal block consisting of copies of \(\mathcal O(e)\), the pulled-back Atiyah-class identity reads

\[
eI=n(B_\lambda)_{e,e}.
\tag{SR8}
\]

All eigenvalues of \(B_\lambda\) are \(\lambda\). Hence every degree in (SR7) equals \(\lambda n\). The whole splitting now has one degree, and (SR8) says

\[
v^*A_\lambda=\mathcal O(\lambda n)^{\oplus\operatorname{rk}A_\lambda},
\qquad
v^*B_\lambda=\lambda I.
\tag{SR9}
\]

In particular \(\lambda\) is rational and real. As these curves cover a dense open subset, the nilpotent part of every \(B_\lambda\) vanishes globally. Thus

\[
B_\lambda=\lambda I,
\qquad
a(A_\lambda)=\lambda\kappa\,I.
\tag{SR10}
\]

Pull back (SR1) to the same curve. An extension of an ample bundle by \(\mathcal O\) has no negative-degree line quotient on \(\mathbf P^1\): such a quotient would give a nonzero map either from the ample quotient or from \(\mathcal O\) to a negative-degree line bundle. Therefore the degrees in (SR9) are nonnegative. Since \(n<0\),

\[
\lambda\leq0.
\tag{SR11}
\]

The strict inequality will follow after the flatness argument.

## Projective flatness

We need a consequence of a holomorphic connection which uses the surface geometry.

**Connection lemma.** On \(\mathcal S\), every holomorphic vector-bundle connection is flat. The same holds for every holomorphic principal \(\operatorname{PGL}_r\)-connection.

For a principal \(\operatorname{PGL}_r\)-connection, pullback to any very free \(v:\mathbf P^1\to S_{\mathrm{reg}}\) is a connection on a curve and is therefore flat. Since \(\mathbf P^1\) is simply connected, its adjoint bundle is trivial. The original curvature is a section

\[
\Theta\in H^0\bigl(\mathcal S,K_{\mathcal S}\otimes\operatorname{ad}(P)\bigr).
\tag{SR12}
\]

Its restriction as a section of the pulled-back vector bundle lies in

\[
H^0\bigl(\mathbf P^1,\mathcal O(n)^{\oplus(r^2-1)}\bigr)=0.
\tag{SR13}
\]

This is a restriction of the bundle-valued section, not merely the automatic vanishing of two-forms on a curve. The covering family therefore forces \(\Theta=0\). For a vector-bundle connection, its pullback to \(\mathbf P^1\) trivializes the vector bundle itself, and the same argument applies to its endomorphism-valued curvature.

By (SR10), the obstruction class for a holomorphic connection on the principal projective-frame bundle of \(A_\lambda\) vanishes: the scalar part of its Atiyah class disappears in \(\operatorname{End}(A_\lambda)/\mathcal O\). Thus it has a principal \(\operatorname{PGL}\)-connection. The connection lemma makes it flat, and (SR5) makes its monodromy finite. A finite representable étale stack cover kills all these projective monodromies simultaneously. On that cover,

\[
A_\lambda\simeq L_\lambda^{\oplus\operatorname{rk}A_\lambda}
\tag{SR14}
\]

for line bundles \(L_\lambda\). Here one uses a connection on the principal projective-frame bundle; an arbitrary connection on \(\operatorname{End}(A_\lambda)\) would not by itself justify this step.

We can now exclude the zero eigenvalue. If \(\lambda=0\), (SR10) gives a full holomorphic connection on \(A_0\). By the connection lemma and (SR5), an additional finite étale cover makes \(A_0\) trivial. But on any such cover, dualizing the canonical extension and taking global sections gives

\[
0\longrightarrow H^0(\Omega^1_{\mathcal S})
\longrightarrow H^0(A^*)
\longrightarrow\mathbb C
\xrightarrow{\ \kappa\ }H^1(\mathcal S,\Omega^1_{\mathcal S}).
\tag{SR15}
\]

In this display the last arrow denotes the connecting map on global sections. Very free curves imply \(H^0(\Omega^1_{\mathcal S})=0\), and their negative canonical degree implies \(\kappa\neq0\). Consequently \(\operatorname{Hom}(A,\mathcal O)=0\), contradicting a trivial direct summand. Therefore

\[
\boxed{\lambda<0\text{ for every eigenvalue of }B.}
\tag{SR16}
\]

The same proof shows that a line bundle with zero Atiyah class has finite flat monodromy and becomes trivial after a finite étale stack cover. This observation will replace any Picard-lattice or Hodge-theoretic assumption.

## A common line bundle

After the finite cover just constructed, expand the summands in (SR14) to write

\[
A=L_1\oplus L_2\oplus L_3,
\qquad
a(L_i)=\lambda_i\kappa.
\tag{SR17}
\]

Taking the trace of (SR2) and using \(\det A=K_{\mathcal S}^{-1}\) gives

\[
\lambda_1+\lambda_2+\lambda_3=-1.
\tag{SR18}
\]

Choose the primitive positive integral vector \((a_1,a_2,a_3)\) proportional to \((-\lambda_1,-\lambda_2,-\lambda_3)\). Put \(d=a_1+a_2+a_3\), so \(\lambda_i=-a_i/d\). Because the three weights have greatest common divisor one, choose integers \(c_i\) with \(\sum_i c_ia_i=1\), and define

\[
L=\bigotimes_{i=1}^3L_i^{c_i}.
\tag{SR19}
\]

Then each line bundle \(T_i=L_i\otimes L^{-a_i}\) has zero Atiyah class. Another common finite étale cover trivializes all three \(T_i\). We obtain exact line-bundle isomorphisms

\[
A=\bigoplus_{i=1}^3L^{a_i},
\qquad
L^d\simeq K_{\mathcal S}^{-1}.
\tag{SR20}
\]

In particular \(L\) is ample. We continue to write \(\mathcal S\) for this connected covering stack until the original surface is restored at the end.

## The weighted Euler map

In the decomposition (SR20), the injection in (SR1) is a triple of sections

\[
(s_1,s_2,s_3),
\qquad s_i\in H^0(\mathcal S,L^{a_i}),
\tag{SR21}
\]

with no common zero. It defines a morphism

\[
g:\mathcal S\longrightarrow\mathcal W:=\mathbf P(a_1,a_2,a_3),
\qquad g^*\mathcal O_{\mathcal W}(1)=L.
\tag{SR22}
\]

The pulled-back weighted Euler sequence is

\[
0\longrightarrow\mathcal O_{\mathcal S}
\xrightarrow{(a_1s_1,a_2s_2,a_3s_3)}
\bigoplus_iL^{a_i}
\longrightarrow g^*T_{\mathcal W}
\longrightarrow0.
\tag{SR23}
\]

The diagonal automorphism with entries \(a_i\) identifies its quotient with the quotient in (SR1). Hence

\[
T_{\mathcal S}\simeq g^*T_{\mathcal W}.
\tag{SR24}
\]

This bundle isomorphism need not be the differential of \(g\). It nevertheless gives two decisive facts.

First, \(g\) is representable. An element in the kernel of a stabilizer homomorphism for \(g\) acts trivially on \(g^*T_{\mathcal W}\), hence on \(T_{\mathcal S}\) by (SR24). Effectiveness of the smooth canonical stack forces that element to be the identity.

Second, \(g\) is finite. It is proper, and a positive-dimensional geometric fiber would contain a complete curve on which \(L=g^*\mathcal O(1)\) has degree zero, contradicting ampleness. Thus it is quasi-finite and proper. Its image is the whole irreducible surface \(\mathcal W\).

The actual determinant of the differential is now a section of a trivial line bundle:

\[
\det(dg)\in
H^0\bigl(\mathcal S,
K_{\mathcal S}\otimes g^*K_{\mathcal W}^{-1}\bigr)
=H^0(\mathcal S,\mathcal O_{\mathcal S}).
\tag{SR25}
\]

It is nonzero at the generic point because the finite map is generically separable in characteristic zero. Properness and connectedness make it a nonzero constant. Thus \(dg\) is everywhere invertible, and \(g\) is representable finite étale.

Finally \(\mathcal W\) has no nontrivial connected finite étale cover. Pull such a cover back to the atlas \(\mathbb C^3\setminus\{0\}\), which is simply connected. The result is a disjoint union of copies of the atlas. The connected group \(\mathbb C^*\), acting with weights \((a_1,a_2,a_3)\), cannot permute this finite set of components. Descent therefore gives a disjoint union of copies of \(\mathcal W\). A connected cover is an isomorphism.

It follows that \(g\) is an isomorphism. Composing its inverse with the previously constructed finite covers proves (SR3). Because the covering stack has no codimension-one stabilizers, the weights are pairwise coprime. The same simple-connectedness argument shows that (SR3) is the universal orbifold cover. This completes the proof of the weighted-root criterion.

## Input from an actual crepant root

Suppose \(\mathcal S\) is a smooth Cartier divisor in a smooth three-dimensional stack \(\mathcal Z\), with

\[
K_{\mathcal Z}\simeq\mathcal O_{\mathcal Z},
\qquad
N_{\mathcal S/\mathcal Z}\simeq K_{\mathcal S},
\tag{SR26}
\]

and suppose an actual logarithmic connection is defined on \(T_{\mathcal Z}(-\log\mathcal S)\). Its restriction

\[
A=T_{\mathcal Z}(-\log\mathcal S)|_{\mathcal S}
\tag{SR27}
\]

is the extension (SR1), up to the harmless sign choice of its normal Euler generator. A logarithmic connection restricts to an \(A^*\)-valued connection on \(A\): the differential of the ideal of \(\mathcal S\) lies in that ideal times \(\Omega^1_{\mathcal Z}(\log\mathcal S)\). Therefore \(a(A)\) maps to zero under

\[
H^1(\Omega^1_{\mathcal S}\otimes\operatorname{End}A)
\longrightarrow H^1(A^*\otimes\operatorname{End}A).
\tag{SR28}
\]

The residue sequence

\[
0\longrightarrow\Omega^1_{\mathcal S}
\longrightarrow A^*
\longrightarrow\mathcal O_{\mathcal S}
\longrightarrow0
\tag{SR29}
\]

has extension class \(\pm\kappa\). Its connecting map sends an endomorphism to \(\pm\kappa\) times that endomorphism. Exactness gives (SR2), with the sign absorbed into \(B\). Hence every actual final root satisfying (SR26), the log del Pezzo hypothesis, and the transported logarithmic connection has the weighted cover (SR3).

This implication concerns the actual logarithmic tangent bundle. It does not require the earlier connection to be flat or torsion-free, and it does not infer an ordinary connection on a coarse reflexive tangent sheaf merely from an unrelated bundle on a birational model.

## Scope

The canonical extension on a weighted projective stack itself is the weighted Euler bundle \(\bigoplus_i\mathcal O(a_i)\), after rescaling the extension generator. Its Atiyah class satisfies (SR2) with the eigenvalues in (SR4). Thus unequal eigenvalues and a weighted universal cover are real possibilities. For example \(\mathbf P(1,1,3)\) is simply connected as a stack and has a nontrivial stabilizer, so it has no finite étale cover by \(\mathbf P^2\).

The theorem supplies root uniformization once contraction and connection transport produce the actual stack root. It does not itself construct those contractions, identify the formal neighborhood with its normal bundle, or settle exceptional divisors with triple intersections. Those remain separate geometric steps in applying the criterion to a threefold.

The connection obstruction formalism used here is the usual Atiyah-class criterion from [Atiyah, *Complex analytic connections in fibre bundles*](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf); the proof above supplies the additional surface argument and weighted Euler construction.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [general orbifold-root theorem](general-crepant-triple-connection.md) extends the canonical Atiyah criterion to smooth effective Fano DM surfaces with divisorial stabilizers. Divisible Campana curves replace the earlier isolated-stabilizer positivity input; a flat connection along the canonical Atiyah algebroid and finite orbifold monodromy give the same weighted Euler conclusion. The weights need not be pairwise coprime. The actual root P(1,2,4) from [the unavoidable-triple example](general-cotangent-unavoidable-triple.md) explains why that extension is needed. The one-root threefold application still requires the actual crepant contraction and logarithmic connection.
