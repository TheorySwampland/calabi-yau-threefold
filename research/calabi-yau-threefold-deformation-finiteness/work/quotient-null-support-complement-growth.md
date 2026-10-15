# Polynomial growth off the common support

Date: 2026-10-16. Status: new local growth theorem for the actual closed pencil, a residual fixed-locus restriction, and an exact obstruction to converting graph volume into a fixed-point count. The common-support complement has polynomial pullback mass and contains no compact invariant set of positive entropy. This does not force a periodic point into the support: local diagonal intersection can be arbitrarily large even for volume-preserving automorphisms with uniformly bounded graph volume.

## Support and accepted input

Use the residual projective strict Calabi–Yau threefold \(X\), with \(h^{1,1}(X)=4\), \(c_3(X)=0\), finite fundamental group, and the one-point quotient branch. Accept the [full-pencil theorem](quotient-null-full-pencil.md) and the [volume entropy theorem](quotient-null-volume-entropy.md).

Let \(J\) be the common topological support of the pencil. Equivalence of all actual Green trace measures with \(m|_E\) gives

\[
J=\operatorname{Supp}(m|_E)
=\operatorname{Supp}\nu
=\operatorname{Supp}T_g^+
=\operatorname{Supp}T_g^-
\tag{1}
\]

for every loxodromic \(g\). All signed members \(L(v)\), \(v\in W\), vanish on the invariant open set

\[
U=X\setminus J.
\tag{2}
\]

Literal membership in \(E\) cannot be the fixed-point target: \(E\) is defined modulo a smooth-volume-null set, and the countable union of all nonidentity fixed loci can be removed without changing any accepted assertion. The closed set \(J\) is independent of this choice. Even membership in \(J\) would not define a point value of the measurable frame.

The fixed complementary class from the residual Lorentz decomposition gives

\[
H^{1,1}(X,\mathbf R)=\mathbf R e\oplus W,
\qquad g^*e=e.
\tag{3}
\]

The linear equivariant map \(L\) represents each class in \(W\); its members have globally bounded potentials, being finite linear combinations of Green currents with Hölder potentials.

## A word-length growth theorem

Fix a finite symmetric generating set \(S\) for a subgroup of the actual group, and write \(|\gamma|_S\) for word length. Let \(\omega\) be a Kähler form.

**Theorem.** For every relatively compact set \(B\Subset U\), and \(p=0,1,2,3\), there is a constant \(C_B\), independent of \(\gamma\), such that

\[
\boxed{\quad
\int_B(\gamma^*\omega)^p\wedge\omega^{3-p}
\le C_B(1+|\gamma|_S)^p.
\quad}
\tag{4}
\]

**Proof.** Decompose \([\omega]=a e+v\), \(v\in W\), and choose a smooth closed representative \(\theta\) of \(e\). The \(dd^c\)-lemma and bounded potentials give a globally bounded function \(u\) such that

\[
\omega=a\theta+L(v)+dd^cu.
\tag{5}
\]

For each generator \(s\), choose a smooth function \(\psi_s\) satisfying

\[
s^*\theta-\theta=dd^c\psi_s.
\]

Telescoping a word of length \(\ell\) constructs a smooth \(\psi_\gamma\) with

\[
\gamma^*\theta-\theta=dd^c\psi_\gamma,
\qquad
\|\psi_\gamma\|_\infty
\le \ell\max_{s\in S}\|\psi_s\|_\infty.
\tag{6}
\]

Pulling back (5), using equivariance, and then restricting to \(U\), gives the exact current identity

\[
\gamma^*\omega
=a\theta+dd^c(u\circ\gamma+a\psi_\gamma)
\quad\text{on }U.
\tag{7}
\]

Cover \(B\) by finitely many coordinate balls compactly contained in larger balls in \(U\). On a larger ball choose \(r\) with \(dd^cr=\theta\). Then

\[
\phi_\gamma=ar+u\circ\gamma+a\psi_\gamma
\tag{8}
\]

is a bounded plurisubharmonic potential for the positive form \(\gamma^*\omega\), and \(\|\phi_\gamma\|_\infty=O(1+\ell)\). The local Chern–Levine–Nirenberg estimate gives (4). Here it can be obtained directly by integrating \(dd^c\phi_\gamma\) against successive nested cutoff functions: each integration by parts contributes at most one factor \(\|\phi_\gamma\|_\infty\), and the remaining wedge factors are positive and closed. Summing over the finite cover proves the assertion. \(\square\)

No extension of the measurable frame, no pointwise derivative bound, and no uniform behavior near \(\partial U=\partial J\) is used in this proof.

## Orbit graph and entropy consequence

Fix \(g\) in this finitely generated subgroup and put

\[
\omega_n=\sum_{j=0}^{n-1}(g^j)^*\omega.
\tag{9}
\]

On each larger coordinate ball used above, a plurisubharmonic potential for \(\omega_n\) is the sum of the potentials (8). Its sup norm is \(O(n^2)\), because \(|g^j|_S\le j|g|_S\). Thus

\[
\int_B\omega_n^3=O_B(n^6).
\tag{10}
\]

By the Wirtinger formula this is, up to the conventional factorial, the volume of the orbit graph

\[
\Gamma_{n,B}
=\{(x,gx,\ldots,g^{n-1}x):x\in B\}
\subset X^n.
\tag{11}
\]

**Corollary.** Every compact \(g\)-invariant subset \(Z\subset U\) satisfies

\[
\boxed{h_{\mathrm{top}}(g|_Z)=0.}
\tag{12}
\]

**Proof.** Choose \(Z\subset O\Subset U\). An \((n,\varepsilon)\)-separated set in \(Z\) gives points of the orbit graph separated by \(\varepsilon\) in the product Riemannian metric. Disjoint product-metric balls of a fixed smaller radius have centers on a complex three-dimensional submanifold. Their graph-volume lower bound is positive and independent of \(n\); the first coordinate keeps them away from the boundary over \(\partial O\). This is the local packing argument of [Gromov, *On the entropy of holomorphic maps*, §§1–2](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/1024.pdf#page=3), whose minimal-submanifold density bound is independent of the ambient product dimension. Equation (10) bounds the separated-set cardinality by \(C_\varepsilon n^6\). Taking logarithms, dividing by \(n\), and then letting \(\varepsilon\) decrease proves (12). \(\square\)

The estimate is local on \(U\). It does not give one constant for a sequence of compact sets approaching \(J\), and it does not assert that the entire noncompact system on \(U\) has zero entropy under every definition of noncompact entropy.

## Residual fixed-locus restriction

Let \(g\) be loxodromic, and write \(\alpha_\pm\) for its two nef Green classes. Their sum \(D=\alpha_++\alpha_-\) lies in the relative interior of the null face.

**Proposition.** Every irreducible \(g\)-periodic curve is a common null smooth rational curve and has a finite orbit under the full actual automorphism group. No positive power of \(g\) fixes a divisor pointwise.

**Proof.** If \(g^k(C)=C\), invariance of intersection and \((g^k)^*\alpha_\pm=\lambda^{\pm k}\alpha_\pm\) imply

\[
\alpha_+\cdot C=\alpha_-\cdot C=0,
\qquad D\cdot C=0.
\tag{13}
\]

Apply the accepted [common-null-curve theorem](quotient-null-curve.md): such a curve is a smooth \(\mathbf P^1\) with a finite full-group orbit.

If \(g^k\) fixed a prime divisor \(F\) pointwise, its composition with a resolution \(i:\widetilde F\to X\) would equal \(i\). Consequently \(i^*\alpha_\pm=0\), and

\[
D^2F=0.
\tag{14}
\]

But \(D^2\) is a positive multiple of \(c_2(X)\), while \(\operatorname{Eff}(X)\cap\ker c_2=\{0\}\). Thus (14) is impossible. \(\square\)

It follows that a positive-dimensional periodic fixed locus supplies an actual common null curve, hence numerical rational effectivity of \(c_2(X)\). Its connected reduced one-dimensional configurations have arithmetic genus zero by the same accepted theorem. This is a structural consequence of a nonisolated fixed locus; no such locus has yet been produced.

## The topological index grows exponentially

The action on \(H^3(X,\mathbf Z)/\mathrm{torsion}\) has finite image. Indeed, \(H^1=H^5=0\), so all of \(H^3\) is primitive. Its intersection pairing and Hodge decomposition define a positive-definite Hodge metric preserved by every automorphism. The intersection of its compact isometry group with the integral linear group is finite.

Replace \(g\) by a positive power \(f\) which acts trivially on \(H^3\) and has spectrum \(\lambda,\lambda^{-1},1,1\) on \(H^2\), with \(\lambda>1\). The action on \(H^4\) is dual and has the same trace. Since \(c_3(X)=0\) and \(b_2=b_4=4\), one has \(b_3=10\). Therefore the ordinary topological Lefschetz number is exactly

\[
\begin{aligned}
\mathcal L(f^n)
&=2+2(\lambda^n+\lambda^{-n}+2)-10\\
&=\boxed{2(\lambda^n+\lambda^{-n}-2)>0}.
\end{aligned}
\tag{15}
\]

Every \(f^n\) has a fixed point. Moreover \(f\) has infinitely many periodic points: this follows directly from the [Shub–Sullivan corollary, *A remark on the Lefschetz fixed point formula for differentiable maps*, p. 189](https://www.math.stonybrook.edu/~dennis/publications/PDF/DS-pub-0015.pdf), since (15) is unbounded. Their local theorem bounds the index sequence of one point isolated for every iterate; it does not provide a uniform bound across all periodic orbits.

Whenever \(\operatorname{Fix}(f^n)\) is zero-dimensional, complex intersection positivity identifies (15) with its total fixed-point multiplicity. In particular, if there is no common null curve, this multiplicity formula holds for every \(n\). If all those points are nondegenerate, it is also the ordinary number of fixed points. None of these conclusions locates them relative to \(J\).

## Why graph mass cannot localize this index

Here is an elementary local obstruction that retains holomorphic volume preservation and nondegenerate fixed points.

Choose a monic degree-\(N\) polynomial \(P_N\) with \(N\) distinct roots in \(|z|<1/4\), and choose \(\epsilon_N>0\) decreasing sufficiently rapidly, for example \(10^{-N^2}\). Compose the three polynomial shears

\[
\begin{aligned}
S_1(z)&=(z_1+\epsilon_NP_N(z_2),z_2,z_3),\\
S_2(z)&=(z_1,z_2+\epsilon_NP_N(z_3),z_3),\\
S_3(z)&=(z_1,z_2,z_3+\epsilon_NP_N(z_1)),
\end{aligned}
\qquad F_N=S_3\circ S_2\circ S_1.
\tag{16}
\]

Each shear is a polynomial automorphism with complex Jacobian determinant one. Thus \(F_N\) preserves \(dz_1\wedge dz_2\wedge dz_3\). It converges to the identity, with all derivatives, on every fixed compact subset of \(\mathbf C^3\). In particular, the graph volume over the unit polydisc is uniformly bounded.

Nevertheless its fixed-point equations reduce exactly to

\[
P_N(z_1)=P_N(z_2)=P_N(z_3)=0.
\tag{17}
\]

Hence it has \(N^3\) fixed points in the fixed polydisc of radius \(1/4\). At such a point put \(a=\epsilon_NP_N'(z_2)\), \(b=\epsilon_NP_N'(z_3)\), and \(c=\epsilon_NP_N'(z_1)\). Then

\[
DF_N-I=
\begin{pmatrix}
0&a&0\\
0&0&b\\
c&ca&0
\end{pmatrix},
\qquad
\det(DF_N-I)=abc\ne0.
\tag{18}
\]

All \(N^3\) points are nondegenerate and contribute positive topological index. Thus no estimate of local fixed-point count or total index by graph volume alone can be valid, even for volume-preserving local biholomorphisms. These maps vary with \(N\); the example does not model iterates of one residual automorphism and does not disprove a future argument using that additional structure.

## Precise remaining contact problem

Equations (4)–(12) show that all compact positive-entropy dynamics must meet \(J\). Equations (13)–(15) force abundant periodic topology and identify the possible curve contribution. The missing implication is a localization theorem connecting those fixed-point indices to the common Green support. Equations (16)–(18) show why the local graph-volume estimate is insufficient for that step. The [fixed-support countermodel](quotient-null-fixed-support-gap.md) independently shows that an entire fixed locus can avoid both Green supports in a genuine Kähler threefold once the residual projectivity, topology, and common-pencil hypotheses are removed.
