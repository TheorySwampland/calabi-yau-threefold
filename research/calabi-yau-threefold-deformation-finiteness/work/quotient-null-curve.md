# A common null curve and a free action

Date: 2026-10-12. Status: new derived geometric restrictions with proofs. They do not establish existence of a null curve or finiteness of all free-action conjugacy classes. Independent review remains pending.

In the non-elementary rank-four Lorentz residual, every common null curve is a smooth rational curve. More strongly, every finite connected reduced union of such curves has arithmetic genus zero. Each curve has a finite orbit under the full automorphism group. A free finite group must therefore permute the connected components of every finite invariant union freely. These conclusions sharpen the earlier isolated-Chow statement without assuming that \(c_2\) is represented by an effective cycle.

## Setting

Let \(Y\) be a smooth projective strict Calabi–Yau threefold with finite fundamental group, in the residual setting of [quotient-null-nonvanishing.md](quotient-null-nonvanishing.md). Write
\[
V=N^1(Y)_{\mathbb R},\qquad
c(v)=c_2(Y)\cdot v,\qquad
F(v)=v^3=c(v)Q(v),\qquad
W=\ker c.
\]
Assume \(\dim V=4\), \(q=Q|_W\) has signature \((1,2)\), the actual face \(K=\operatorname{Nef}(Y)\cap W\) spans \(W\), and the actual automorphism image on \(W\) is not virtually cyclic. The preceding note supplies
\[
\operatorname{Eff}(Y)\cap W=\{0\},
\tag{1}
\]
and, for every integral \(D\in\operatorname{relint}K\),
\[
\nu(D)=2,\qquad D^2=\frac{q(D)}3c_2(Y),\qquad
H^0(Y,mD)=0\quad(m>0).
\tag{2}
\]
Its irreducible \(D\)-null curves are isolated in their Chow components and satisfy
\[
D\cdot C=0
\quad\Longleftrightarrow\quad
[C]\in\mathbb R_{>0}c_2(Y).
\tag{3}
\]
Thus the set of null curves is the same for every relative-interior \(D\). Denote it by \(\mathcal C\), and fix a very ample divisor \(H\).

## A finite automorphism orbit

**Lemma.** For every positive integer \(d\), the set
\[
\mathcal C_{\le d}=\{C\in\mathcal C:H\cdot C\le d\}
\tag{4}
\]
is finite and invariant under \(\operatorname{Aut}(Y)\). In particular every null curve has a finite orbit under the full automorphism group.

**Proof.** The degree-\(e\) Chow variety in the fixed projective embedding is of finite type. A noetherian scheme has only finitely many isolated points, so the isolation result gives finiteness for each \(e\le d\).

An automorphism fixes \(c_2(Y)\). If \([C]=a c_2(Y)\), then \([g(C)]=a c_2(Y)\) with the same coefficient \(a>0\), so \(H\cdot g(C)=H\cdot C\), even though \(g\) need not preserve \(H\). This proves invariance. \(\square\)

Any fixed finite reduced union of null curves consequently has a finite orbit as well. Its stabilizer in \(\operatorname{Aut}(Y)\) has finite index and still has a non-elementary Lorentz image.

## Cohomology of a finite union

The primary analytic input is [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Lemma 3.2, pp. 1588–1589](https://ems.press/content/serial-article-files/26684). For a projective scheme, a torsion-free coherent sheaf \(\mathcal F\), and a nef Cartier divisor \(D\) which is ample on a very general hyperplane section, it gives
\[
H^i(Y,\mathcal F\otimes\mathcal O_Y(mD))=0
\quad(i\ge2,\ m\gg0).
\tag{5}
\]
This lemma has no simple-connectivity or nonzero-Euler-characteristic hypothesis.

It applies here. The null curves are countable by (4), so a very general smooth hyperplane section contains none of them. On that surface \(D\) has positive square and positive degree on every curve; the surface Nakai–Moishezon criterion makes the restriction ample. This is also Liu–Svaldi's Lemma 2.7.

**Lemma.** If \(Z\subset Y\) is a finite connected reduced union of null curves, then \(p_a(Z)\le1\). If \(p_a(Z)=1\), the restriction \(\mathcal O_Y(D)|_Z\) is not torsion.

**Proof.** Riemann–Roch and (2) give \(\chi(Y,mD)=0\). Equation (5), first for \(\mathcal F=\mathcal O_Y\), and the absence of sections in (2) imply
\[
H^i(Y,mD)=0\quad\text{for every }i\text{ and }m\gg0.
\tag{6}
\]
Next apply (5) to the torsion-free ideal sheaf \(\mathcal I_Z\). From
\[
0\longrightarrow\mathcal I_Z(mD)
\longrightarrow\mathcal O_Y(mD)
\longrightarrow\mathcal O_Z(mD)
\longrightarrow0
\]
we obtain
\[
H^1(Z,\mathcal O_Z(mD))=0\quad(m\gg0).
\tag{7}
\]
The restriction has degree zero on every component of \(Z\). Riemann–Roch on the reduced curve therefore gives
\[
1-p_a(Z)=\chi(Z,\mathcal O_Z(mD))
=h^0(Z,\mathcal O_Z(mD))\ge0.
\tag{8}
\]
If \(p_a(Z)=1\) and the restriction were torsion, arbitrarily large divisible \(m\) would make it trivial, contradicting (7), since \(h^1(Z,\mathcal O_Z)=1\). \(\square\)

## The automorphism action excludes genus one

**Theorem.** Every finite connected reduced union \(Z\) of common null curves has
\[
p_a(Z)=0.
\tag{9}
\]
In particular every irreducible common null curve is a smooth rational curve.

**Proof.** Suppose \(p_a(Z)=1\). Let \(A\le\operatorname{Aut}(Y)\) be the finite-index stabilizer of \(Z\). Its Lorentz image is non-elementary. After passing to another finite-index subgroup it lies in \(SO^+(1,2)\) and is Zariski dense there. Indeed, a proper algebraic subgroup has solvable identity component, whereas a virtually solvable discrete subgroup of \(SO^+(1,2)\) is elementary and virtually cyclic. These are the same elementary Lorentz-group facts used in [quotient-lorentz-group.md](quotient-lorentz-group.md).

Consequently the complex representation
\[
W_{\mathbb C}:=W_{\mathbb Q}\otimes_{\mathbb Q}\mathbb C
\]
is irreducible: it is the standard three-dimensional representation of \(SO_3(\mathbb C)\). Also the coinvariant space of \(W_{\mathbb Q}\) under any finite-index subgroup of \(A\) is zero.

The generalized Jacobian \(J=\operatorname{Pic}^0(Z)\) is a connected smooth commutative algebraic group of dimension \(p_a(Z)=1\). Hence \(J\) is an elliptic curve, \(\mathbb G_m\), or \(\mathbb G_a\). A line bundle from \(W\) has degree zero on every component of \(Z\), by (3). Restriction and rationalization therefore give an equivariant homomorphism
\[
r:W_{\mathbb Q}\longrightarrow J(\mathbb C)\otimes_{\mathbb Z}\mathbb Q.
\tag{10}
\]
Rationalization removes the possible torsion in \(\operatorname{Pic}(Y)\) and in numerical equivalence; no splitting of its torsion subgroup is required.

If \(J\) is elliptic or \(\mathbb G_m\), its group of algebraic group automorphisms is finite. Pass to a finite-index subgroup of \(A\) acting trivially on \(J\). Equation (10) factors through the zero coinvariant space, so \(r=0\).

If \(J=\mathbb G_a\), identify its complex points with \((\mathbb C,+)\). Each \(g\in A\) acts on \(J\) by a scalar \(a_g\in\mathbb C^*\). The \(\mathbb Q\)-linear map \(r:W_{\mathbb Q}\to\mathbb C\) extends uniquely to a complex-linear functional
\[
r_{\mathbb C}:W_{\mathbb C}\longrightarrow\mathbb C.
\]
Equivariance on a rational basis implies
\[
r_{\mathbb C}\circ g^*=a_g r_{\mathbb C}
\quad(g\in A).
\tag{11}
\]
If nonzero, this functional would span an invariant line in \(W_{\mathbb C}^*\), contrary to irreducibility. Thus \(r=0\) in this case too. This argument uses the finite dimension of \(W_{\mathbb Q}\); it does not regard the full additive group \(\mathbb C\) as one-dimensional over \(\mathbb Q\).

In every case the restriction of \(D\) is zero after tensoring with \(\mathbb Q\), hence is torsion. This contradicts the preceding lemma. Therefore \(p_a(Z)\ne1\). A connected reduced projective curve has nonnegative arithmetic genus, so (9) follows. An integral projective curve of arithmetic genus zero over \(\mathbb C\) is smooth and isomorphic to \(\mathbb P^1\). \(\square\)

This theorem also excludes a finite connected null-curve configuration with a genus-one cycle or a genus-one singularity. It does not assume that the curves are unobstructed, that their normal bundles are \(\mathcal O(-1)^{\oplus2}\), or that they admit projective contractions.

## A geometric obstruction to a free group

Let
\[
Z_{\le d}=\bigcup_{C\in\mathcal C_{\le d}} C,
\qquad
k_d=\#\pi_0(Z_{\le d}),
\qquad
n_d=\#\mathcal C_{\le d},
\tag{12}
\]
where the union is reduced and the two numbers are zero when the set is empty.

**Corollary.** Every finite group \(G\le\operatorname{Aut}(Y)\) acting freely on \(Y\) acts freely on the irreducible curves and on the connected components in (12). In particular,
\[
|G|\mid n_d,\qquad |G|\mid k_d
\quad\text{for every }d.
\tag{13}
\]
Thus an odd nonzero \(k_d\) excludes every free involution. If some \(Z_{\le d}\) is nonempty and connected, no nontrivial finite group acts freely on \(Y\).

**Proof.** A nonidentity element stabilizing an irreducible null curve would act on \(\mathbb P^1\), and would have a fixed point on that curve. Hence curve stabilizers are trivial.

Suppose a subgroup \(P\le G\) stabilizes a connected component \(Z_0\) of \(Z_{\le d}\). By (9), \(\chi(Z_0,\mathcal O_{Z_0})=1\). The free action restricts to a finite étale cover \(Z_0\to Z_0/P\). Euler characteristic of the structure sheaf of a proper curve multiplies under finite étale covers, including for reduced singular curves. Therefore
\[
1=|P|\chi(Z_0/P,\mathcal O_{Z_0/P}),
\]
so \(P=1\). The two divisibilities follow by counting orbits. \(\square\)

The same conclusion applies to any finite invariant reduced union of null curves. In particular, a connected finite \(\operatorname{Aut}(Y)\)-orbit union is enough. Curve existence alone gives neither connectedness nor an odd component count.

## Numerical effectivity of the second Chern class

**Proposition.** Under the stated residual hypotheses, the following conditions are equivalent:

1. \(c_2(Y)\) is numerically equivalent to an effective \(\mathbb Q\)-cycle.
2. There exists a common null curve.
3. There exists a smooth rational curve whose numerical class is a positive multiple of \(c_2(Y)\).
4. A relative-interior \(D\) is not strictly nef.

If these hold, \(c_2(Y)\) has a numerically equivalent effective \(\mathbb Q\)-cycle which is invariant under the full automorphism group and whose connected support components have arithmetic genus zero.

**Proof.** If an effective \(\mathbb Q\)-cycle represents \(c_2(Y)\), its intersection with \(D\) is zero. Nefness forces every component to be null. Conversely, a null curve satisfies \([C]=a c_2(Y)\); the coefficient is rational because
\[
a=\frac{H\cdot C}{H\cdot c_2(Y)}\in\mathbb Q_{>0}.
\]
The theorem makes this curve smooth rational. Equation (3) gives equivalence with failure of strict nefness. Finally, average an effective representative over its finite full-automorphism orbit, which exists by (4). The result is an invariant effective rational cycle in the same numerical class. Apply (9) to its support components. \(\square\)

The proposition concerns numerical rational effectivity. It does not assert that the integral cohomology class \(c_2(Y)\), or its Chow class, has an effective integral representative.

## No projective contraction of a null curve

**Proposition.** A common null curve cannot be contracted by any nonconstant morphism from \(Y\) to a projective variety.

**Proof.** Suppose \(f:Y\to T\) is nonconstant and contracts \(C\). Replace \(T\) by the positive-dimensional image. The pullback \(A=f^*H_T\) of a suitable ample effective divisor is nonzero and effective. Since \([C]=a c_2(Y)\),
\[
0=A\cdot C=a\,c(A),
\]
contradicting (1). \(\square\)

Even without (1), the factorization \(F=cQ\) already rules out a projective birational contraction of such a curve: the pullback of an ample divisor would be big with \(c(A)=0\), whereas \(A^3=c(A)Q(A)=0\). Thus rationality does not supply a projective flop in this setting.

There is also a useful restriction on where the curves can lie. Every prime divisor \(E\) contains only finitely many common null curves. Indeed, for a resolution \(\widetilde E\to E\), the pullback of \(D|_E\) is nef and has positive square
\[
D^2E=\frac{q(D)}3c(E)>0
\]
by (1)–(2). It is big. Kodaira's lemma writes a positive multiple as an ample divisor plus an effective divisor on \(\widetilde E\). Every null curve must be a component of that effective divisor, so only finitely many occur. Consequently any infinite collection of distinct null curves has Zariski-dense union in \(Y\).

## What is still missing

No verified primary theorem found in this search makes \(c_2(Y)\) numerically effective under these residual hypotheses. The standard second-Chern-class inequality gives pseudoeffectivity, which does not supply a curve on the exposed ray.

[Liu–Svaldi, Theorem 1.5 (=6.3), p. 1583](https://ems.press/content/serial-article-files/26684), obtains a rational curve from a nonzero boundary Cartier divisor when \(c_3\ne0\) or \(b_2\notin\{2,3,4\}\); their Theorem 1.6 on strictly nef divisors assumes \(c_3\ne0\). The Euler-zero rank-four case therefore satisfies neither hypothesis. The new theorem above concerns a curve on the common null ray if it exists; it does not establish its existence.

The covering-family hypothesis in [Lazić–Oguiso–Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Theorem 2.7](https://arxiv.org/pdf/1601.01273) also remains essential: a finite automorphism orbit, or a countable Zariski-dense union of isolated curves, is not such a family. Here the noncontraction proposition explains concretely why an isolated null curve cannot simply be fed into a projective contraction argument.

To exclude free involutions by this route, sufficient new input would produce a null-curve configuration with an odd number of connected components. General numerical effectivity of \(c_2\) would produce an invariant rational-curve configuration, but does not control that parity or count the remaining free conjugacy classes.
