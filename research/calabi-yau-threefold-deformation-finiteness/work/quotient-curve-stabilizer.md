# Stabilizer of an isolated \((1,-3)\) curve

## Result

Let \(Y\) be a smooth projective complex threefold with \(K_Y\simeq\mathcal O_Y\) and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). Let \(C\subset Y\) be a smooth rational curve which is isolated in its Hilbert scheme, and suppose
\[
N_{C/Y}\simeq\mathcal O_{\mathbf P^1}(1)\oplus\mathcal O_{\mathbf P^1}(-3).
\]
Write
\[
A=\operatorname{Aut}(Y,C),\qquad
\rho:A\longrightarrow\operatorname{Aut}(C)\simeq\operatorname{PGL}_2(\mathbf C).
\]

**Theorem.** The Zariski closure of \(\rho(A)\) is a proper algebraic subgroup of \(\operatorname{PGL}_2\). Consequently \(\rho(A)\) is virtually solvable, and a subgroup of finite index in \(A\) fixes a point of \(C\).

If \(C\) has a finite orbit under \(\operatorname{Aut}(Y)\), it follows that \(Y\) has a point with finite \(\operatorname{Aut}(Y)\)-orbit.

This is a new consequence derived here from the local critical-locus theorem. It does not assert that \(A\), or \(\operatorname{Aut}(Y)\), is virtually solvable: the kernel of its action on \(C\) is not controlled.

## Local deformation algebra

Let
\[
R=\widehat{\mathcal O}_{\operatorname{Hilb}(Y),[C]},
\qquad \mathfrak m=\mathfrak m_R.
\]
Isolation makes \(R\) an Artinian local \(\mathbf C\)-algebra. Its tangent space is
\[
T=(\mathfrak m/\mathfrak m^2)^\vee
  \simeq H^0(C,N_{C/Y})\simeq\mathbf C^2.
\]

The precise primary input is [Joyce–Song, *A theory of generalized Donaldson–Thomas invariants*, Theorem 5.4, printed p. 55](https://arxiv.org/pdf/0810.5645). For a simple coherent sheaf \(E\) on a projective Calabi–Yau threefold, the analytic germ of its simple-sheaf moduli space is the critical locus of a holomorphic function on an open neighborhood of the origin in \(\operatorname{Ext}^1(E,E)\).

Apply this to \(E=\mathcal O_C\). It is simple, and
\[
\operatorname{Ext}^1_Y(\mathcal O_C,\mathcal O_C)
 \simeq H^0(C,N_{C/Y}),
\]
because the local-to-global sequence has \(H^1(C,\mathcal O_C)=0\) and \(H^2(C,\mathcal O_C)=0\).

The formal sheaf-deformation germ agrees with the Hilbert germ. Indeed, for a flat deformation \(\mathcal E\) of \(\mathcal O_C\) over a local Artinian \(\mathbf C\)-algebra \(B\), cohomology and base change give
\[
H^1(Y_B,\mathcal E)=0,\qquad H^0(Y_B,\mathcal E)\simeq B.
\]
A generator provides an evaluation map \(\mathcal O_{Y_B}\to\mathcal E\), which is surjective by Nakayama's lemma. Thus \(\mathcal E\simeq\mathcal O_{\mathcal C}\) for a flat embedded deformation \(\mathcal C\). Changing the generator by a unit leaves the kernel unchanged. Conversely, the structure sheaf of such a deformation recovers the sheaf deformation.

It follows that
\[
R\simeq
\mathbf C[[u,v]]/
\left(\frac{\partial f}{\partial u},
      \frac{\partial f}{\partial v}\right)
\tag{1}
\]
for a formal power series \(f\). Its quadratic part is zero, since the tangent dimension of the critical locus is two. The ideal in (1) is primary to \((u,v)\), by isolation. Two generators of a height-two ideal in the regular local ring \(\mathbf C[[u,v]]\) form a regular sequence. In particular, \(R\) is a zero-dimensional complete intersection.

Only the complete-intersection conclusion is needed below. No invariance or equivariance of \(f\) under automorphisms of \(Y\) is assumed.

## Detecting the action on the curve

The positive summand
\[
L\simeq\mathcal O_{\mathbf P^1}(1)\subset N_{C/Y}
\]
is canonical: it is the unique maximal-degree line subbundle. Every automorphism of the pair \((Y,C)\) therefore preserves \(L\), and the identification
\[
T=H^0(C,N_{C/Y})=H^0(C,L)
\]
is equivariant.

The degree-one linear series identifies \(C\) equivariantly with \(\mathbf P(T^\vee)\). Thus the induced projective action on the cotangent space \(\mathfrak m/\mathfrak m^2=T^\vee\) is exactly the action \(\rho\) on \(C\), after this identification.

The stabilizer \(A\) acts on the finite-dimensional algebra \(R\). Let
\[
H=\overline{\operatorname{image}(A\to\operatorname{Aut}_{\mathbf C\text{-alg}}(R))}
\]
be its Zariski closure. The algebra automorphism group is a linear algebraic group, realized inside \(\operatorname{GL}_{\mathbf C}(R)\) by preservation of the unit and multiplication. Consequently \(H\) is a linear algebraic group, even though \(A\) itself need not be of finite type.

Suppose, for contradiction, that \(\rho(A)\) is Zariski dense in \(\operatorname{PGL}_2\). The induced algebraic homomorphism
\[
H\longrightarrow\operatorname{PGL}(\mathfrak m/\mathfrak m^2)
 \simeq\operatorname{PGL}_2
\]
is then surjective. Its restriction to \(H^\circ\) is also surjective. The connected solvable radical has trivial image, since its image would be a connected solvable normal subgroup of \(\operatorname{PGL}_2\). A Levi subgroup therefore has a simple factor whose simply connected cover is \(\operatorname{SL}_2\) and whose image surjects onto \(\operatorname{PGL}_2\).

Pulling the action back to this factor gives an algebraic \(\operatorname{SL}_2\)-action on \(R\). Its action on the two-dimensional cotangent space is the standard representation, up to its equivalent dual representation.

This construction does not posit a lift of \(\rho\) to actual automorphisms of \(Y\). The reductive action is extracted from the algebraic closure of the actual action on \(R\).

## The invariant-ideal obstruction

We use the following elementary algebra fact.

**Lemma.** There is no Artinian local complete intersection \(R\) of embedding dimension two with an algebraic \(\operatorname{SL}_2\)-action inducing the standard representation on \(\mathfrak m_R/\mathfrak m_R^2\).

**Proof.** Complete reducibility provides an equivariant linear section
\[
\mathfrak m_R/\mathfrak m_R^2\longrightarrow\mathfrak m_R.
\]
The images of a basis generate \(R\), by Nakayama's lemma. They give an equivariant surjection
\[
P=\mathbf C[[u,v]]\longrightarrow R
\]
with kernel \(I\), where \(\operatorname{SL}_2\) acts linearly and standardly on the variables. The presentation is minimal, so
\[
I\subseteq\mathfrak n^2,\qquad \mathfrak n=(u,v).
\]
Since \(R\) is Artinian, \(\mathfrak n^N\subseteq I\) for some \(N\). The representation
\[
P/\mathfrak n^N
 \simeq\bigoplus_{d=0}^{N-1}\operatorname{Sym}^d(\mathbf C^2)
\]
is a sum of pairwise nonisomorphic irreducible \(\operatorname{SL}_2\)-representations. Every invariant subspace is therefore a sum of whole homogeneous pieces. Multiplication by the degree-one part shows that once \(I\) contains a piece of degree \(d\), it contains every piece of higher degree. Hence
\[
I=\mathfrak n^k
\]
for some \(k\geq2\).

But \(\mathfrak n^k\) has
\[
\dim_{\mathbf C}\mathfrak n^k/\mathfrak n^{k+1}=k+1\geq3
\]
minimal generators. A zero-dimensional complete intersection in a regular local ring of dimension two has a two-generated defining ideal. This is a contradiction.

For completeness, the complete-intersection property is valid in this new minimal presentation: lifting its two generators to the presentation (1) gives an invertible linear change modulo the maximal ideal squared, hence a formal change of coordinates. Its kernel is therefore the image of the two-generated ideal in (1). \(\square\)

Applying the lemma to the action constructed above contradicts Zariski density. This proves the first assertion of the theorem.

## Finite orbit of a point

Every proper connected algebraic subgroup of \(\operatorname{PGL}_2\) is solvable. Such a subgroup fixes a point of \(\mathbf P^1\): a connected positive-dimensional proper subgroup is conjugate to a subgroup of a Borel subgroup, and the trivial subgroup fixes every point.

Let
\[
B=\overline{\rho(A)}\subsetneq\operatorname{PGL}_2.
\]
The inverse image \(A_0=\rho^{-1}(B^\circ)\) has finite index in \(A\). Choose a point \(p\in C\) fixed by \(B^\circ\). Then \(A_0\) fixes \(p\), and the \(A\)-orbit of \(p\) is finite.

If the \(\operatorname{Aut}(Y)\)-orbit of \(C\) is finite, then \(A\) has finite index in \(\operatorname{Aut}(Y)\). Hence \(A_0\) also has finite index in \(\operatorname{Aut}(Y)\), and \(p\) has a finite full automorphism orbit.

In the residual null-curve situation of [quotient-null-curve.md](quotient-null-curve.md) and [quotient-null-thickening.md](quotient-null-thickening.md), every null curve already has a finite full automorphism orbit, and a smooth null rational curve has one of the normal types
\[
(-1,-1),\quad(0,-2),\quad(1,-3).
\]
Thus the existence of a curve of the last type gives a finite full automorphism orbit of points.

If \(\Omega\subset Y\) is such a nonempty finite orbit and \(G\subset\operatorname{Aut}(Y)\) acts freely, then \(G\) acts freely on \(\Omega\), so
\[
|G|\mid|\Omega|.
\]
More generally, a free automorphism of prime order cannot exist when that prime does not divide \(|\Omega|\). No bound or parity assertion for \(|\Omega|\) is supplied here.

## Scope

The proof uses only the isolation of \(C\), its normal bundle, and the Calabi–Yau critical-locus theorem. The stronger vanishing \(H^1(T,\mathcal O_T)=0\) for all finite supported thickenings is not needed for this conclusion.

It does not construct an analytic contraction, prove noncommutative rigidity, bound the group acting trivially on \(C\), or show that free finite group actions have finitely many conjugacy classes. The argument also supplies no analogous restriction on the action on \(C\) for the normal types \((-1,-1)\) and \((0,-2)\): their embedded tangent spaces have dimensions zero and one, so the two-dimensional representation detecting \(\operatorname{Aut}(C)\) is absent.
