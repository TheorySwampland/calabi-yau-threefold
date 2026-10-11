# Negative twist and Bott obstruction

## Result

The following deduction uses the equality structure of a nef rank-two extension. Let \(X\) be a smooth simply connected projective variety of dimension at least two, and let \(L\) be a nef line bundle with

\[
\nu(L)=1,\qquad \kappa(L)=-\infty.
\]

Then

\[
\boxed{H^1(X,L^{-m})=0\quad\text{for every integer }m>0.}
\tag{1}
\]

No Calabi–Yau assumption is needed for (1). On a simply connected projective Calabi–Yau threefold, the additional condition \(c_2(X)c_1(L)=0\) implies the stronger conclusion

\[
\boxed{H^q(X,L^m)=0\quad\text{for every }m\ne0\text{ and every }q.}
\tag{2}
\]

Now suppose a codimension-one foliation has normal line bundle \(N=L^k\), with \(k>0\). Its holomorphic Bott class cannot extend over all of its codimension-two singular set. In particular:

* The foliation cannot have only isolated singularities, or be regular.
* At least one irreducible singular-curve component has a nonzero holomorphic division obstruction at its general point.
* At least one connected component of the reduced singular curve is not an exceptional analytic subset, meaning that it cannot be analytically contracted to a point as the whole exceptional set of a local modification.

These are new restrictions on the global numerical-dimension-one residual case. They do not bound \(2\chi(\mathcal O_C)+\lambda\). The derivations below remain pending independent review.

## Nef extension

It suffices to prove (1) for \(m=1\), since every positive power of \(L\) satisfies the same numerical-dimension and nonvanishing assumptions. Suppose a nonzero class gives a nonsplit extension

\[
0\longrightarrow\mathcal O_X
\longrightarrow E
\overset{p}{\longrightarrow}L
\longrightarrow0.
\tag{3}
\]

The bundle \(E\) is nef. Indeed, pull (3) to any smooth complete curve and consider a quotient line bundle \(M\). If the composite \(\mathcal O\to M\) is nonzero, then \(\deg M\ge0\). Otherwise the quotient factors through the pulled-back nef line bundle \(L\), again giving nonnegative degree. Applying this to curves in \(\mathbf P(E)\) proves nefness.

The extension also gives

\[
c_1(E)=c_1(L),\qquad c_2(E)=0.
\]

Fix an ample divisor \(H\). Apply [Iwai–Matsumura–Müller, Theorem 3.7, pp. 18–20](https://arxiv.org/pdf/2404.07568v4), with all auxiliary ample divisors equal to \(H\). Its hypotheses hold because \(E\) is nef and \(\nu(\det E)=1\). Equality holds in its second-Chern inequality. Consequently the Harder–Narasimhan filtration for

\[
\alpha_\varepsilon=(c_1(L)+\varepsilon H)H^{\dim X-2},
\qquad 0<\varepsilon\ll1,
\]

has locally free numerically projectively flat graded pieces, and the first Chern class of each piece is a rational multiple of \(c_1(L)\). In rank two there are only the following two possibilities.

### One graded piece

If \(E\) itself is numerically projectively flat, then simple connectedness gives

\[
E\simeq M\oplus M
\]

for a line bundle \(M\), and \(M^{\otimes2}\simeq L\). The smooth equality theorem can be expressed through projectively flat graded pieces of equal normalized first Chern class; see [Druel, Theorem 2.11, pp. 3–4](https://arxiv.org/pdf/2401.03311). Equivalently, the equality argument in Iwai–Matsumura–Müller, Proposition 2.10, applied with zero Higgs field makes \(\operatorname{End}(E)\) flat. On a simply connected base its projective monodromy is trivial. The resulting trivial projective bundle gives the displayed form of \(E\).

The injection \(\mathcal O_X\to E\) then supplies a nonzero section of \(M\). Squaring that section gives a section of \(L\), contrary to \(\kappa(L)=-\infty\).

### Two graded pieces

Otherwise the equality filtration is

\[
0\longrightarrow A\longrightarrow E\longrightarrow B\longrightarrow0,
\]

where \(A,B\) are line bundles and

\[
c_1(A)=a\,c_1(L),\qquad
c_1(B)=(1-a)c_1(L),\qquad a\in\mathbf Q.
\]

Strict decrease of the two \(\alpha_\varepsilon\)-slopes gives \(a>1/2\). Since \(B\) is a quotient line bundle of the nef bundle \(E\), it is nef, so \(a\le1\).

The composite \(A\to E\overset{p}{\to}L\) is nonzero. Otherwise \(A\) maps nontrivially into \(\mathcal O_X\), contradicting the positive ample degree of \(A\). It therefore gives a nonzero section of \(L\otimes A^{-1}\).

If \(a<1\), this effective line bundle is numerically a positive rational multiple of \(L\). Simple connectedness implies \(\operatorname{Pic}^0(X)=0\); numerically trivial line bundles are torsion. Clearing denominators and torsion thus gives a nonzero section of a positive power of \(L\), again a contradiction.

If \(a=1\), the section of \(L\otimes A^{-1}\) has numerically trivial divisor. A nonzero effective divisor has positive ample degree, so this divisor is zero. Hence \(A\to L\) is an isomorphism and splits (3), contrary to its choice.

Both cases are impossible. Thus (1) holds.

## Calabi–Yau cohomology

Assume now \(\dim X=3\), \(K_X\simeq\mathcal O_X\), and \(c_2(X)c_1(L)=0\). For every \(m\ne0\), Riemann–Roch gives

\[
\chi(X,L^m)
=\frac{m^3}{6}c_1(L)^3
+\frac m{12}c_2(X)c_1(L)=0.
\]

For \(m>0\), nonabundance gives \(H^0(X,L^m)=0\), while nefness and positive numerical dimension give \(H^0(X,L^{-m})=0\). Serre duality and (1) give

\[
H^3(X,L^m)=0,\qquad
H^2(X,L^m)\simeq H^1(X,L^{-m})^*=0.
\]

The Euler characteristic then forces \(H^1(X,L^m)=0\). Duality supplies the remaining negative-power vanishings, proving (2). This strengthens the eventual line-bundle vanishing used in [Nef dimension one](nef-dimension-one.md); it supplies no sections of a differential tensor by itself.

## Holomorphic Bott class

Let \(\mathcal F\) be a codimension-one foliation on \(X\) with normal bundle \(N=L^k\). Let \(\Sigma\) denote the reduced union of its codimension-two singular components, and put \(U=X\setminus\Sigma\). Isolated singularities are retained in \(U\).

Brunella–Perrone construct a class

\[
b_{\mathcal F}\in H^1(U,N^*)
\]

whose image in \(H^1(U,\Omega_U^1)\) is the restricted first Chern class of \(N\). Their construction uses local defining forms and holomorphic division

\[
d\omega_i=\beta_i\wedge\omega_i.
\tag{4}
\]

Division holds on the regular locus and also across singularities of codimension at least three. The exact construction and extension criterion are in [Brunella–Perrone, §2, pp. 298–300, Lemma 2.1](https://ddd.uab.cat/pub/pubmat/pubmat_a2011v55n2/pubmat_a2011v55n2p295.pdf), *Exceptional singularities of codimension one holomorphic foliations*, Publ. Mat. 55 (2011), 295–312. Their criterion says that \(b_{\mathcal F}\) extends locally across a point of \(\Sigma\) if and only if a holomorphic \(\beta\) satisfying (4) exists there.

Suppose this class extended to \(H^1(X,N^*)\). That group is zero by (1), so \(c_1(N)|_U=0\). Since \(\Sigma\) has codimension at least two and \(\Omega_X^1\) is locally free, local cohomology gives

\[
H^1_\Sigma(X,\Omega_X^1)=0.
\]

Thus restriction \(H^1(X,\Omega_X^1)\to H^1(U,\Omega_U^1)\) is injective. It follows that \(c_1(N)=0\), contradicting \(\nu(N)=1\).

Therefore the Bott class does not extend globally. In particular \(\Sigma\ne\varnothing\): a foliation with only isolated singularities would already have its Bott class on \(X\).

Moreover, the obstruction persists at the general point of at least one component of \(\Sigma\). Extension across the general point of every component leaves a subset of codimension at least three; the vanishing of degree-two local cohomology of the line bundle across that subset removes the remaining obstruction. This is also the codimension-three extension argument stated in the proof of Brunella–Perrone, Proposition 2.1, p. 302.

## Exceptional singular curve

Brunella–Perrone, Proposition 2.1, pp. 302–303, proves that if a connected component of the singular curve is an exceptional analytic subset and the normal bundle is nef on it, then the Bott class extends through every point of that component. Their more general statement allows a larger exceptional set, subject to a condition on its components; only the singular-curve case is used here.

Our normal bundle is nef. If every connected component of \(\Sigma\) were exceptional, their proposition would extend \(b_{\mathcal F}\) over all of \(X\), contradicting the previous section. Hence at least one connected singular-curve component cannot be contracted in this analytic sense.

The conclusion concerns a whole connected singular component. It does not assert that each constituent curve is noncontractible, nor that any individual null curve spans a projective extremal ray.

## Remaining local class

In the Calabi–Yau setting of (2), both \(H^1(X,N^*)\) and \(H^2(X,N^*)\) vanish. The localization sequence identifies

\[
H^1(U,N^*)\simeq H^2_\Sigma(X,N^*).
\]

The Bott class therefore yields a nonzero class supported on the singular curve, with nonzero holomorphic division obstruction at a general point of some nonexceptional component. Vanishing of its scalar Baum–Bott residues does not imply vanishing of this local-cohomology class: Brunella–Perrone explicitly distinguish those higher extension obstructions on p. 300.

This isolates a global obstruction that uses nonabundance and numerical dimension one. It complements [Baum–Bott normal sheaf](baum-bott-normal-sheaf.md), where the degree-three residue that detects isolated defect is an ordinary sheaf-localization term. The present argument excludes the isolated-only situation, but does not bound the number or length of isolated points when such a singular curve is also present. Neither the Euler sign nor unrestricted Hodge boundedness follows.

[Persistent Kupka curve](persistent-kupka-curve.md) subsequently identifies this class with a nonzero section of \(\omega_C\otimes N^{-1}|_C\). For canonical foliations, the generic surface classification forces at least one generically Kupka singular curve, retaining its possibly nonreduced scheme structure. If every curve generic point is Kupka, the Euler identity becomes \(e(X)=\operatorname{length}Q-\lambda\); the needed comparison between these two lengths remains unproved.
