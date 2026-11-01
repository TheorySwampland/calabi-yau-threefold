# Canonical core, Chern functional, and rational cone covering

Date: 2026-11-01. Status: deductions from the retained core reduction and the cited ordinary literature; new arguments await independent review. The bounded rational Chern-null sector is inherited from the preceding unit, not claimed as new. The unrestricted deformation-finiteness proposition remains unresolved.

## Result

Let \(\pi:X\to Z\) be an accessible canonical core in the sense of [nef-rank-reduction.md](nef-rank-reduction.md): \(X\) is a smooth strict projective CY threefold, \(\pi\) is an actual projective crepant birational morphism, and every nonzero rational nef class on \(Z\) is ample. Define

\[
c_Z(D):=c_2(X)\cdot\pi^*D.
\]

The conclusions are as follows.

* The functional \(c_Z\) is intrinsic to \(Z\), is invariant under its automorphisms, and is nonnegative on its nef cone. If \(c_Z\ne0\) and \(\rho(Z)>1\), then
  \[
  \inf_{A\in\operatorname{Amp}(Z)}
  \frac{A^3}{c_Z(A)^3}=0.
  \]
  Consequently, no finite collection of rational polyhedral subcones of \(\operatorname{Nef}(Z)\), translated by automorphisms, covers \(\operatorname{Amp}(Z)\). This rules out even a covering without the disjoint-interior requirement of a fundamental domain.
* The case \(c_Z=0\) lies in the inherited bounded rational Chern-null sector. Among its core targets the only one with Picard number greater than one is the Klein quotient \(Z_7=A_7/\langle g_7\rangle\), of Picard number three.
* This exception is real: \(Z_7\) has no nonzero rational nef boundary and admits a smooth projective crepant strict CY resolution \(X_7\). There is an ample Cartier line bundle \(A\) on \(Z_7\) with \(A^3=294\), hence \(\eta(X_7)\le294\).

Thus a rational polyhedral automorphism-cover theorem for the accessible cores with \(c_Z\ne0\) would reduce the core selector to Picard number one, together with the bounded zero-functional sector. It would still leave the ample Cartier degree bound on Picard-one cores. No such general cone-cover theorem is proved here.

## Intrinsic functional

The smooth Riemann–Roch formula and \(\chi(X,\mathcal O_X)=0\) give

\[
\chi(X,\pi^*L)
=\frac{D^3}{6}+\frac{c_2(X)\cdot\pi^*D}{12},
\qquad D=c_1(L).
\tag{1}
\]

Canonical singularities are rational. Projection formula and \(R\pi_*\mathcal O_X=\mathcal O_Z\) identify the left side with \(\chi(Z,L)\). Therefore

\[
c_Z(D)=12\chi(Z,L)-2D^3.
\tag{2}
\]

In particular the right side extends to a linear functional on \(N^1(Z)_{\mathbf R}\), is independent of the chosen smooth crepant resolution, and is preserved by \(\operatorname{Aut}(Z)\). Miyaoka's nonnegativity of \(c_2(X)\) on nef classes implies

\[
c_Z\ge0\quad\hbox{on }\operatorname{Nef}(Z).
\tag{3}
\]

The same functional for CY models is used in [Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*, arXiv:math/9909175v1, §3](https://arxiv.org/pdf/math/9909175v1). Its vanishing on an ample target class is precisely their definition of a \(c_2\)-contraction. For a nonzero nonnegative functional, positivity holds at every point of the ample cone.

## Boundary and covering obstruction

**Lemma 1.** Every real nonzero nef boundary class \(B\) on an accessible canonical core has \(B^3=0\).

**Proof.** On the smooth \(X\), the nef cone is locally rational polyhedral inside the big cone. One primary formulation is [Prendergast-Smith, *Finiteness results for 3-folds with semiample anticanonical bundle*, Theorem 3.1, §3](https://arxiv.org/pdf/1008.4467v1). The paper's definition of a klt CY pair includes \(\mathbf Q\)-factoriality; it is applied here to \(X\), not directly to the possibly non-\(\mathbf Q\)-factorial \(Z\).

The subspace \(V=\pi^*N^1(Z)_{\mathbf R}\) is rational, and

\[
\pi^*\operatorname{Nef}(Z)=V\cap\operatorname{Nef}(X).
\]

Pullback also preserves bigness under a birational morphism. Intersecting a local rational polyhedral description on \(X\) with \(V\) therefore gives the corresponding description on \(Z\). If \(B\) were big, a nonzero rational point on the local boundary face through \(B\) would be nef and nonample, contradicting the core property. Finally a nef divisor class is big exactly when its top self-intersection is positive. ∎

**Proposition 2.** If \(c_Z\ne0\) and \(\rho(Z)>1\), then

\[
\inf_{A\in\operatorname{Amp}(Z)} A^3/c_Z(A)^3=0.
\tag{4}
\]

**Proof.** Choose an ample class \(H\) and a nonzero \(v\in\ker c_Z\). The closed nef cone is pointed. Thus the line \(H+\mathbf Rv\) cannot lie wholly in it: otherwise dividing by \(|t|\) as \(t\to\pm\infty\) would put both \(v\) and \(-v\) in the cone. On at least one side the line consequently reaches a finite boundary point \(B\). It satisfies

\[
c_Z(B)=c_Z(H)>0,
\]

so \(B\ne0\); Lemma 1 gives \(B^3=0\). The ample classes \(B+\varepsilon H\) tend to \(B\), proving (4). ∎

**Theorem 3.** Under the hypotheses of Proposition 2 there do not exist finitely many rational polyhedral cones \(\Pi_j\subset\operatorname{Nef}(Z)\) such that

\[
\operatorname{Amp}(Z)
\subset\bigcup_{g\in\operatorname{Aut}(Z),j}g^*\Pi_j.
\tag{5}
\]

**Proof.** Every nonzero rational generator of every \(\Pi_j\) is ample. Since \(c_Z\) is positive on these generators, each nonempty slice

\[
K_j=\{D\in\Pi_j:c_Z(D)=1\}
\]

is compact and consists of ample classes. Hence \(D^3\) has a positive minimum on the finite union of these slices. Homogeneity gives a common \(\epsilon>0\) with

\[
D^3\ge\epsilon c_Z(D)^3
\qquad(D\in\Pi_j).
\]

Both quantities are automorphism-invariant, so (5) would give the same inequality on all ample classes, contradicting Proposition 2. ∎

This is a conditional rank reduction, not an assumed proof of the cone conjecture. In particular, finite automorphism group is not an extra hypothesis in the argument. Conversely, numerical semiampleness of rational nef divisors supplies neither (5) nor a rational point on a purely irrational boundary.

## Zero-functional sector

**Proposition 4.** Sources of accessible canonical cores with \(c_Z=0\) belong to the inherited bounded rational Chern-null sector. Among these targets the only core with \(\rho(Z)>1\) is \(Z_7=A_7/\langle g_7\rangle\), and its smooth crepant source is \(X_7\).

**Proof.** If \(A\) is ample Cartier on \(Z\), then \(\pi^*A\) is a nonzero integral nef-big Chern-null class. Thus boundedness follows immediately from [the preceding unit's rational-null theorem, Proposition 1](../../calabi-yau-threefold-deformation-finiteness-2/work/quotient-null-face.md), retained under the current input pin \(a874b1c\). That note already supplies the ordinary-source classification and finite affine-action argument; neither is being reproved here.

For the sharper core description, \(\pi\) is a birational \(c_2\)-contraction in the exact terminology of Oguiso–Sakurai. Their definition of a CY threefold allows the present fundamental-group possibilities; simple connectedness is not being inserted.

If \(\pi\) is an isomorphism, [Theorem (3.3)](https://arxiv.org/pdf/math/9909175v1#page=26) makes \(X\) a smooth CY of Type A. Their Theorem (0.1) gives Picard number two or three and a rational simplicial nef cone. Such a variety has a nonzero rational nef boundary, so it is not a core.

For a nontrivial birational morphism, [Theorem (3.4), PDF pp. 26–27](https://arxiv.org/pdf/math/9909175v1#page=26) gives the following list, with unique smooth crepant resolution in each case:

| Target | Description | Picard number | Core status |
| --- | --- | --- | --- |
| \(Z_7\) | \(A_7/\langle g_7\rangle\), the Klein pair | \(3\) | No nontrivial contraction, by Lemma (4.2). |
| \(Z_3\) | \(E_{\zeta_3}^3/\langle g_3\rangle\), scalar cubic action | \(9\) | Coordinate projections descend to fibrations; excluded. |
| \(Z_{3,1}\) | Quotient of \(E_{\zeta_3}^3\) by the specified order-nine group | \(3\) | Rational simplicial nef cone and six nontrivial contractions, by Lemma (4.3); excluded. |
| \(Z_{3,2}\) | Quotient of \(E_{\zeta_3}^3\) by the specified noncommutative order-27 group | \(1\) | A core. |

The two lemmas are on [PDF pp. 33–34](https://arxiv.org/pdf/math/9909175v1#page=33). This leaves the Klein target as the sole higher-rank core in the zero-functional list. The classification is of actual morphisms, rather than merely birational correspondences. ∎

## Explicit Klein selector

Let

\[
C=\{x_0x_1^3+x_1x_2^3+x_2x_0^3=0\}\subset\mathbf P^2,
\qquad A_7=J(C),
\]

and let \(g_7\) be induced by

\[
[x_0:x_1:x_2]\longmapsto
[\zeta_7x_0:\zeta_7^2x_1:\zeta_7^4x_2].
\]

The source defines this Klein pair on PDF p. 4. Theorem (3.4)(1) gives the projective crepant resolution \(X_7\to Z_7\), \(\rho(X_7)=24\), \(\rho(Z_7)=3\), and \(\pi_1(X_7)=1\). Lemma (4.2) proves that \(Z_7\) has no nontrivial contraction, so accepted numerical semiampleness makes every nonzero rational nef class ample. This is an actual higher-rank core, not a formal cone example.

One can also see the absence of a rational boundary from the \(g_7\)-action: its characteristic polynomial on \(H_1(A_7,\mathbf Q)\) is the irreducible cyclotomic polynomial \(\Phi_7\), so there is no proper nonzero invariant abelian subvariety. The connected kernel of an invariant nonample nef line bundle would be such an abelian subvariety. This argument uses invariance under \(g_7\), not simplicity of \(A_7\).

Choose a fixed point \(p\in C\), for instance \([1:0:0]\). Under the identification of \(\operatorname{Pic}^2(C)\) with \(J(C)\) obtained by subtracting \(2p\), the theta divisor \(\Theta\) is invariant under \(g_7\). Its associated line bundle \(L=\mathcal O_{A_7}(\Theta)\) has the natural linearization of an invariant Cartier divisor. The stabilizers are subgroups of the cyclic group of order seven; their fiber characters on \(L^{\otimes7}\) are trivial. The finite-quotient descent criterion therefore gives a line bundle \(A\) on \(Z_7\) such that

\[
q^*A\simeq L^{\otimes7},
\qquad q:A_7\to Z_7.
\]

For the descent criterion, see [Kumar, *Descent of line bundles to GIT quotients of flag varieties by maximal torus*, Lemma 3.8](https://kumar.math.unc.edu/papers/kumar52.pdf). Ampleness descends under a finite surjective morphism. Since the principal theta polarization has \(\Theta^3=3!=6\) and \(\deg q=7\),

\[
A^3=\frac{(7\Theta)^3}{7}=294,
\qquad
\eta(X_7)\le(\pi^*A)^3=294.
\tag{6}
\]

The zero value of \(c_{Z_7}\) is part of the sourced \(c_2\)-contraction statement. Thus the ratio obstruction's nonzero-functional premise is essential. The example supplies no infinite family and does not challenge deformation finiteness.

## Conditional global reduction

The retained fibered boundedness and rational Chern-null boundedness, together with the actual contraction construction, give the following sufficient pair of global inputs:

1. Every accessible canonical core with \(c_Z\ne0\) admits a rational polyhedral automorphism-cover of its ample cone as in (5).
2. Every accessible Picard-one canonical core has an ample Cartier line bundle of cube at most one universal constant \(V\).

Indeed, start with a nonfibered smooth \(X\) outside the inherited bounded rational-null sector and contract to a core \(Z\). Its functional is nonzero by Proposition 4. Input 1 and Theorem 3 force \(\rho(Z)=1\). Input 2 supplies \(A\), and the actual morphism gives \(\eta(X)\le(\pi^*A)^3=A^3\le V\). The inherited \(\eta\)-bridge then yields the specified exact deformation finiteness after adjoining the bounded sectors.

The rational cones and their number may depend on the individual core; no uniform cone description is required. Both missing inputs remain unproved. In particular, the second still contains the unrestricted primitive ample degree problem on smooth Picard-one CY threefolds. The ratio argument removes no degree difficulty in that sector.
