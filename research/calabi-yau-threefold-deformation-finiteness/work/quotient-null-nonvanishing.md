# Effective divisors on a full null face

Date: 2026-10-12. Status: derived reduction using a published numerical nonvanishing theorem; the final geometric contradiction remains open.

The full three-dimensional nef null face imposes a stronger restriction than the absence of sections of its interior classes. There are at most two effective \(c_2\)-null prime divisors, their quadratic intersection matrix is negative definite, and a non-virtually-cyclic actual automorphism action excludes both. The numerical dimension used below is Nakayama's numerical dimension for pseudoeffective divisors, not the largest nonzero ordinary self-intersection of a non-nef divisor.

## Setting

Let \(X\) be a smooth projective Calabi–Yau threefold with finite fundamental group and \(h^1(X,\mathcal O_X)=0\), and write
\[
V=N^1(X)_{\mathbb R},\qquad F(v)=v^3=c(v)Q(v),\qquad c(v)=c_2(X)\cdot v,\quad c\ne0.
\]
Assume \(\dim V=4\), put \(W=\ker c\), and suppose \(q=Q|_W\) has signature \((1,2)\). Let \(B\) be its symmetric polarization, so \(B(w,w)=q(w)\). Suppose
\[
K=\operatorname{Nef}(X)\cap W
\]
spans \(W\), and fix an integral \(D\in\operatorname{relint}K\).

We use the conclusions already proved in [quotient-lorentz-fibration.md](quotient-lorentz-fibration.md) and [quotient-zero-contraction.md](quotient-zero-contraction.md):
\[
q(D)>0,\quad \nu(D)=2,\quad D|_E\not\equiv0
\text{ for every prime }E,\quad H^0(X,mD)=0\ (m>0).
\tag{1}
\]
For the simply connected Euler-zero residual, these conclusions hold on every member once its actual null face spans \(W\). The absence of sections follows because an effective nef divisor on a smooth Calabi–Yau threefold is semiample by threefold log abundance, whereas the earlier null-contraction result excludes semiampleness here.

Polarizing the cubic gives, for \(u,v\in W\) and \(h\in V\),
\[
u v h=\frac{c(h)}3 B(u,v),\qquad
D^2=\frac{q(D)}3c_2(X).
\tag{2}
\]
In particular, \(c(E)\ge0\) for every effective divisor \(E\).

## Numerical nonvanishing removes positive numerical dimension

The needed primary input is [Lazić–Matsumura–Peternell–Tsakanikas–Xie, *The Nonvanishing Problem for varieties with nef anticanonical bundle*, Theorem C(c) and §3.1](https://ems.press/content/serial-article-files/31138): for a non-uniruled projective \(\mathbb Q\)-factorial lc threefold pair \((X,\Delta)\), a nef \(\mathbb Q\)-divisor \(M\), and pseudoeffective \(K_X+\Delta+M\), the condition \(\nu(X,K_X+\Delta)>0\) implies that \(K_X+\Delta+M\) is numerically equivalent to an effective \(\mathbb R\)-divisor. Their numerical dimension for pseudoeffective divisors is Nakayama's.

**Proposition.** Every effective \(\mathbb Q\)-divisor \(A\) with \(c(A)=0\) has \(\nu(A)=0\).

**Proof.** Suppose \(\nu(A)>0\). Because \(D\) is a relative-interior point and \(A\in W\), for sufficiently small rational \(\varepsilon>0\) the divisor
\[
M=D-\varepsilon A
\]
is nef and \((X,\varepsilon A)\) is klt. Also \(X\) is not uniruled, since \(K_X\sim0\). The theorem applies to
\[
K_X+\varepsilon A+M\sim_{\mathbb Q}D,
\]
giving numerical effectivity of \(D\).

If a rational numerical class is an effective real combination of finitely many prime classes, the rational linear equations for those coefficients admit a rational nonnegative solution. Hence \(D\) is numerically equivalent to an effective \(\mathbb Q\)-divisor. Since \(\operatorname{Pic}^0(X)=0\), numerical equivalence of rational divisors implies \(\mathbb Q\)-linear equivalence here. A positive multiple of \(D\) therefore has a section, contradicting (1). \(\square\)

This application does not assume that \(A\) is nef, movable, or semiample.

## Restriction to a null prime

Let \(E\) be a prime divisor with \(c(E)=0\), and let \(\widetilde E\to E\) be a resolution. Restrictions in this section mean pullbacks to \(\widetilde E\).

**Lemma.** The restriction map \(W\to N^1(\widetilde E)_{\mathbb R}\) has rank one, and
\[
w|_{\widetilde E}\equiv
\frac{B(w,E)}{B(D,E)}D|_{\widetilde E}
\quad(w\in W),\qquad B(D,E)>0.
\tag{3}
\]

**Proof.** By (1), the nef restriction \(D|_{\widetilde E}\) is numerically nonzero. Its square is zero, since \(D^2E=0\). For every \(w\in W\), the classes \(D\pm\delta w\) are nef for sufficiently small \(\delta>0\). Their restrictions have square zero and intersection zero with \(D|_{\widetilde E}\), because all three divisor classes lie in \(W\). Surface Hodge index therefore makes each restriction proportional to \(D|_{\widetilde E}\). This proves rank one. Intersecting with the pullback of an ample divisor \(H\) and using (2) gives the coefficient in (3); positivity of the nonzero nef restriction gives \(B(D,E)>0\). \(\square\)

For example, \(q(E)\ge0\) would make \(E|_{\widetilde E}\) nef by (3). Since curves outside \(E\) intersect \(E\) nonnegatively, \(E\) would be nef on \(X\), contradicting the proposition. Thus every null prime has \(q(E)<0\).

## At most two null primes

**Theorem.** There are at most two prime divisors \(E\) with \(c(E)=0\). Their classes are linearly independent and \(q\) is negative definite on their span.

**Proof.** Take any finite collection of distinct null primes \(E_1,\ldots,E_r\), and form the rational symmetric Gram matrix
\[
G=(B(E_i,E_j))_{i,j=1}^r.
\]
For \(i\ne j\), the intersection cycle \(E_iE_j\) is effective, and (2) shows \(G_{ij}\ge0\).

Suppose \(G\) is not negative definite. Choose an irreducible block attaining its largest eigenvalue \(\lambda\ge0\). Perron–Frobenius, after adding a sufficiently large scalar matrix, gives an eigenvector with positive entries on this block and zero entries on the other blocks. There exists a nonzero rational vector \(a\ge0\), with the same support, such that
\[
Ga\ge0.
\]
For \(\lambda>0\), take a sufficiently close rational approximation. For \(\lambda=0\), take a positive rational vector in the rational kernel of that block; positivity is open in the kernel.

Put \(A=\sum_i a_iE_i\). On each component \(E_j\) of its support, (3) gives
\[
A|_{\widetilde E_j}\equiv
\frac{(Ga)_j}{B(D,E_j)}D|_{\widetilde E_j},
\]
which is nef. Every curve outside the support has nonnegative intersection with the effective divisor \(A\). Therefore \(A\) is globally nef. It is nonzero numerically, as any nonzero effective divisor intersects \(H^2\) positively. Thus \(\nu(A)>0\), contradicting the proposition.

Hence every such finite Gram matrix is negative definite. Since \(q\) has negative index two, \(r\le2\); negative definiteness also gives linear independence. \(\square\)

Let \(\operatorname{Eff}(X)\) denote the cone of finite effective real combinations, without taking closure. Since \(c\) is nonnegative on every prime, the theorem gives
\[
\operatorname{Eff}(X)\cap W
=\sum_{i=1}^r\mathbb R_{\ge0}[E_i],\qquad r\le2,
\tag{4}
\]
with negative-definite span. In particular,
\[
K\cap\operatorname{Eff}(X)=\{0\}.
\tag{5}
\]
Indeed every nef class in \(W\) has \(q\ge0\) by (2). Thus (5) covers the boundary of the null face as well as its interior. It does not assert that the closed pseudoeffective cone avoids \(W\); it contains \(K\).

## Actual automorphism action

**Corollary.** If the image of \(\operatorname{Aut}(X)\) in \(O(W,q)\) is not virtually cyclic, then
\[
\operatorname{Eff}(X)\cap W=\{0\}.
\tag{6}
\]

**Proof.** Actual automorphisms permute the finite set of null primes. If this set is nonempty, a finite-index subgroup fixes one of their negative rational classes \(E\). Its action on \(E^{\perp_q}\) preserves a rank-two lattice and a form of signature \((1,1)\). Such an integral orthogonal group is finite or virtually infinite cyclic. The action on \(W\) is determined by this action and the fixed vector \(E\), so the original image would be virtually cyclic. \(\square\)

The hypothesis concerns actual automorphisms. For a very-general member it follows from a non-virtually-cyclic generic cone stabilizer once the finite-index realization in [quotient-global-period.md](quotient-global-period.md) is applied. The following argument transports this conclusion to every member.

## Small reflection group and special fiber

**Theorem.** In the simply connected rank-four Lorentz residual, suppose the generic cone stabilizer \(\Gamma\) is not virtually cyclic. Then every member \(Y\) has no effective \(c_2\)-null prime divisor, its small Wilson Weyl group is trivial, and its nef cone equals the very-general nef cone under parallel transport.

**Proof.** The transport result in [quotient-lorentz-transfer.md](quotient-lorentz-transfer.md) gives a full actual null face on every \(Y\). Thus the preceding theorem applies to every member, initially allowing at most two null primes.

Write \(W_Y^{\mathrm{sm}}\) for the small Wilson Weyl group. Its roots are genus-one quasi-ruled prime divisors, hence are \(c_2\)-null. Its reflection at a root \(E\) is
\[
\sigma_E(x)=x+(x\cdot\ell_E)E,\qquad E\cdot\ell_E=-2.
\]
These integral transformations preserve \(F\) and \(c\), and consequently preserve \(Q\). On \(W\) they are therefore the reflections
\[
\sigma_E(w)=w-\frac{2B(w,E)}{q(E)}E.
\tag{7}
\]
See [Lutz, *The Morrison cone conjecture under deformation*, §4 and §4.5](https://arxiv.org/html/2410.05949v3#S4).

The rational span \(S\) of these roots is negative definite and has dimension at most two. The group fixes \(S^{\perp_q}\) pointwise and acts on the positive-definite lattice \((S\cap N^1(Y)_{\mathbb Z},-q)\); this action is faithful. Indeed \(Q|_W\) is nondegenerate, so there is a unique \(Q\)-orthogonal complement to \(W\) normalized by \(c=1\), fixed by every transformation preserving \(Q,c\). Hence its restriction to \(W\), and then to \(S\), determines the transformation on all of \(V\). It follows that \(W_Y^{\mathrm{sm}}\) is finite.

By [quotient-global-period.md](quotient-global-period.md), the very-general actual automorphism image has finite index in \(\Gamma\), and is not virtually cyclic. The kernel of the action of automorphisms on \(N^1\) is finite: it fixes an ample class, and \(H^0(Y,T_Y)=0\). Thus the actual very-general automorphism group is not virtually cyclic either.

Choose a finitely generated subgroup \(G\) whose Lorentz image is not virtually cyclic. Such a subgroup exists in a non-elementary discrete subgroup of \(O(1,2)\), by choosing hyperbolic elements with distinct boundary fixed sets and taking powers if needed. Only these finitely many automorphisms need to be spread out. The proof of [Lutz, Lemma 6.8 and Proposition 6.9](https://arxiv.org/html/2410.05949v3#S6) defines their generators over one finite extension of the generic function field. Normalize the base in that extension, resolve the base, and choose a smooth germ at a point over the given special member \(Y\). The pullback remains a smooth family with central fiber \(Y\), and \(G\) embeds into its generic-fiber automorphism group. All relations are preserved, since this is descent of already-defined automorphisms, not independent choices of specialization.

[Lutz, Proposition 6.10, equation (17)](https://arxiv.org/html/2410.05949v3#S6) gives an injective homomorphism
\[
G\hookrightarrow W_Y^{\mathrm{sm}}\rtimes\operatorname{Aut}(Y).
\tag{8}
\]
If \(\operatorname{Aut}(Y)\) were virtually cyclic, its extension by the finite group \(W_Y^{\mathrm{sm}}\) would be virtually cyclic, and so would its subgroup \(G\), a contradiction. Therefore \(\operatorname{Aut}(Y)\), and equivalently its Lorentz image, is not virtually cyclic. The previous corollary now excludes every null prime on \(Y\).

In particular there are no small roots, so \(W_Y^{\mathrm{sm}}=1\). [Lutz, Theorem 1.4(1)](https://arxiv.org/html/2410.05949v3#S1) then gives equality of the nef cones on the big locus. Adding a small common ample class to any nef class and taking closures gives equality of the entire nef cones. \(\square\)

The full generic automorphism group is not assumed finitely generated. Proposition 6.9 states that hypothesis when descending the whole group; the argument above uses its proof only for the finitely generated subgroup \(G\).

## Nef reduction and remaining question

For every interior \(D\), its null curves are exactly the curves with numerical class in \(\mathbb R_{>0}c_2(X)\): if \(D\cdot C=0\), perturbing \(D\) in every direction of \(W\) shows that every \(w\in W\) annihilates \(C\). The converse is immediate.

[Lazić–Oguiso–Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Theorem 2.7](https://arxiv.org/html/1601.01273) implies that a covering family of these curves makes \(D\) semiample. Hence \(n(D)=3\). A positive-dimensional irreducible Chow component of irreducible \(D\)-null curves sweeps either a prime divisor \(E\) or \(X\). The latter case is excluded by the same theorem. In the prime case, the nef restriction \(D|_E\) is covered by curves on which it has degree zero, so \((D|_E)^2=D^2E=0\). Equation (2) then gives \(c(E)=0\). Under (6), this case is also impossible, so every irreducible common null curve is isolated in its Chow component.

The unresolved question has therefore narrowed to a nef divisor of numerical dimension two and nef dimension three on a simply connected Calabi–Yau threefold, with no effective \(c_2\)-null divisor and, in the non-virtually-cyclic automorphism case, no moving family of null curves. The argument supplies no section of such a divisor and no contradiction to its existence.
