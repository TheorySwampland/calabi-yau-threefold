# Nonsquare zero Segre exclusion

Status: 2026-10-16. New deduction pending separate independent review.

## Result

Let \(X\) be a smooth projective threefold with \(\rho(X)=1\), let \(H\) be ample, and let \(W\) be a globally generated vector bundle of rank \(b\) such that

\[
c_1(W)=2H,\qquad
c_2(W)=2H^2,\qquad
c_3(W)=0,\qquad
H^0(X,W^*)=0.
\]

Then

\[
b\leq3.
\]

In particular, the \(m=0\) residual with \(a=2\), \(b\geq600\), and \(N_{X/\mathbf P^{2b+3}}(-1)=W\oplus W\) in [the primitive nonsquare reduction](nonsquare-primitive-flat-factor-bound.md) cannot occur. The proof below uses the stated bundle data directly; it does not need the Calabi–Yau condition, simple connectedness, primitive polarization, or linear normality once those data have been obtained.

The separate \(m=2\) residual is excluded in [Nonsquare Segre equality obstruction](nonsquare-segre-equality-obstruction.md). Together, the two geometric exclusions and the earlier two-case reduction give \(b<600\) throughout its stated \(a=2\) presentation class. No unrestricted Calabi–Yau boundedness conclusion is asserted.

## Segre convention

For a bundle \(A\), write

\[
s_i(A)=c_i(-A^*).
\]

Thus

\[
s_1(A)=c_1(A),\qquad
s_2(A)=c_1(A)^2-c_2(A),
\]

and

\[
s_3(A)=c_1(A)^3-2c_1(A)c_2(A)+c_3(A).
\]

For the quotient convention \(p:\mathbf P(A)\to X\), with \(z=c_1(\mathcal O_{\mathbf P(A)}(1))\) and \(r=\operatorname{rk}A\), this convention gives

\[
p_*(z^{r-1+i})=s_i(A).
\]

## Rank-two section bound

**Lemma.** Let \(X\) be a smooth projective threefold with \(\rho(X)=1\). Let \(R\) be a globally generated rank-two bundle with ample determinant. Suppose, for some ample \(H\), that

\[
\int_Xs_3(R)=0,\qquad
\int_Xs_2(R)H>0.
\]

Then \(h^0(X,R)\leq5\).

Put \(V=H^0(X,R)\), and suppose for contradiction that \(\dim V\geq6\). Evaluation gives

\[
f:X\longrightarrow \operatorname{Gr}(2,V),
\qquad
f^*\mathcal O_{\operatorname{Gr}}(1)=\det R.
\]

Because the determinant is ample, \(f\) is finite onto its image \(Z\): a positive-dimensional projective fiber would contain a curve on which \(\det R\) has degree zero. In particular, \(Z\) is an irreducible threefold parametrizing distinct lines in \(\mathbf P(V^*)\).

The tautological morphism

\[
\tau:\mathbf P(R)\longrightarrow\mathbf P(V^*)
\]

has image \(Y\). This image is nondegenerate because the full space \(V\) is used. With \(p:\mathbf P(R)\to X\) and \(z=c_1(\mathcal O_{\mathbf P(R)}(1))\),

\[
\int_{\mathbf P(R)}z^4=0,\qquad
\int_{\mathbf P(R)}z^3p^*H>0.
\]

Since \(z\) is globally generated, these equalities force \(\dim Y=3\). Thus the three-dimensional line family \(Z\) covers the irreducible threefold

\[
Y\subset\mathbf P(V^*),\qquad \dim\mathbf P(V^*)\geq5.
\]

## Segre input

The classical theorem of B. Segre used here has the following form. For an irreducible projective \(k\)-fold, a maximal-dimensional covering irreducible component \(\Sigma\) of its family of lines has

\[
\dim\Sigma\leq2k-2.
\]

Equality forces a linearly embedded \(\mathbf P^k\). If \(\dim\Sigma=2k-3\), the variety is a quadric or is ruled by a one-dimensional family of linear \(\mathbf P^{k-1}\)'s.

This statement is reproduced in Mezzetti–Portelli, *On threefolds covered by lines*, Introduction, pp. 1–2, [arXiv:math/0003213](https://arxiv.org/pdf/math/0003213). Their reference [18] is B. Segre, *Sulle \(V_n\) contenenti più di \(\infty^{n-k}S_k\)*, I–II, Lincei, Rend. Sc. fis. mat. e nat. **5** (1948), 193–197 and 275–280. The stated Segre theorem has no smoothness or normality hypothesis. The generic reducedness assumption in the subsequent Mezzetti–Portelli Theorem 0.1 concerns a two-dimensional line family and is not a hypothesis of this Segre statement.

Apply the theorem to a covering Fano component containing \(Z\). If that component has dimension four, \(Y\) is a linear \(\mathbf P^3\), contrary to nondegeneracy in \(\mathbf P(V^*)\). Hence it has dimension three and equals \(Z\) as a reduced variety. The quadric alternative is also excluded because an irreducible quadric threefold spans \(\mathbf P^4\). Therefore \(Y\) is swept out by a curve of planes.

The remaining proof treats both the possible transverse line family and the boundary of this plane ruling. It does not assume that the ruling is initially a morphism on \(Y\) or on \(Z\).

## Plane ruling

Let \(B\) be the normalization of the complete irreducible curve parametrizing the ruling planes \(\Pi_t\). The universal plane family is

\[
\nu:\mathbf P_B(E)\longrightarrow Y,
\]

where \(E\) is a globally generated rank-three bundle on the smooth projective curve \(B\), and

\[
\nu^*\mathcal O_Y(1)=\mathcal O_{\mathbf P_B(E)}(1).
\]

The selected ambient linear forms give an injection

\[
V\hookrightarrow H^0(B,E).
\]

The morphism \(\nu\) is birational. Here is an elementary justification that includes intersecting ruling planes. If a general point of \(Y\) lay on two distinct ruling planes, the incidence of ordered plane pairs and their intersections would have dimension at least three. Its base has dimension two, so general plane pairs would meet in a line; closedness then gives this property for every distinct pair.

Fix two planes meeting in a line \(L\), and let their span be \(M\simeq\mathbf P^3\). A ruling plane outside \(M\) must contain \(L\): otherwise its two intersection lines with the fixed planes are distinct and span it inside \(M\). If such an outside plane exists, every ruling plane inside \(M\) must also contain \(L\). Thus either all ruling planes lie in \(M\), giving \(Y=\mathbf P^3\), or all contain the fixed line \(L\). In the latter case a point outside \(L\) belongs to at most one ruling plane. Both possibilities contradict the assumed multiple covering of a general point, since \(Y\) is nondegenerate in projective space of dimension at least five. Hence \(\nu\) is birational.

## Transverse line

Suppose that the general line of \(Z\) is not contained in a ruling plane. A general such line avoids being contained in the exceptional image of \(\nu\), so its inverse image lifts rationally to \(\mathbf P_B(E)\). Properness extends the lift to its normalization \(\mathbf P^1\). Its tautological degree is one, because its image is a line and the lift maps birationally to that line.

The composite \(\mathbf P^1\to B\) is nonconstant. Thus \(B\simeq\mathbf P^1\), and

\[
E\simeq\mathcal O_{\mathbf P^1}(a_1)
\oplus\mathcal O_{\mathbf P^1}(a_2)
\oplus\mathcal O_{\mathbf P^1}(a_3),
\qquad a_i\geq0.
\]

A lifted transverse line of degree \(e\geq1\) over \(B\) corresponds to a quotient

\[
\bigoplus_{i=1}^3\mathcal O_{\mathbf P^1}(ea_i)
\longrightarrow\mathcal O_{\mathbf P^1}(1).
\]

Every summand with \(a_i\geq2\) maps to zero. Consequently, if any \(a_i\geq2\), all transverse lines lie in the image of the fixed proper subscroll obtained from the summands with \(a_i\leq1\); they cannot cover \(Y\). Since \(Z\) is a covering family, all \(a_i\leq1\).

It follows that

\[
6\leq\dim V\leq h^0(B,E)
=3+a_1+a_2+a_3\leq6.
\]

Therefore \(E=\mathcal O_{\mathbf P^1}(1)^{\oplus3}\). Every transverse line then has \(e=1\), and its quotient is determined by a nonzero constant triple up to scalar. Such lines form only a two-dimensional family, parametrized by \(\mathbf P^2\). This contradicts \(\dim Z=3\).

Thus the general line of \(Z\) lies in a ruling plane.

## Boundary of the line family

Let \(J\to B\) be the \(\mathbf P^2\)-bundle parametrizing all lines in each ruling plane. Its proper map

\[
\psi:J\longrightarrow Z
\]

is birational: a general line meets the open subset of \(Y\) on which the ruling plane is unique.

A positive-dimensional fiber of \(\psi\) over a line \(\ell\) would mean that \(\ell\) belongs to a positive-dimensional closed subset of the parameter curve \(B\), hence to every ruling plane. The intersection of all distinct ruling planes has dimension at most one. Therefore at most one line can have a positive-dimensional fiber. All other fibers of \(\psi\) are finite, including any finite multiple fibers caused by the boundary of the ruling-plane curve.

Let \(Z^\nu\to Z\) be the normalization. Since \(J\) is normal, \(\psi\) factors through a proper birational morphism \(J\to Z^\nu\). Outside the finite inverse image of the possible common-line point, this morphism is quasi-finite, hence finite, and therefore an isomorphism onto the normal target. The ruling consequently defines a dominant rational map

\[
Z^\nu\dashrightarrow B
\]

which is defined away from finitely many points.

The finite map \(f:X\to Z\) lifts to \(Z^\nu\), because \(X\) is normal. The lift is finite: it is proper and its fibers are contained in the finite fibers of \(f\). We obtain a dominant rational map

\[
g:X\dashrightarrow B
\]

defined outside a finite subset.

Choose two distinct general points of \(B\), and let \(D_1,D_2\) be the closures of their fibers. They are nonzero effective Cartier divisors on the smooth threefold \(X\), and their supports meet only inside the finite indeterminacy set. This is impossible when \(\rho(X)=1\). Indeed, for an ample \(H\) each \(D_i\) is numerically a positive multiple \(\lambda_iH\), and hence

\[
D_1D_2H=\lambda_1\lambda_2H^3>0.
\]

Two effective Cartier divisors with no common divisorial component have an intersection cycle supported in codimension two; they cannot realize this positive intersection using only finitely many points. This contradiction proves the rank-two lemma.

## Direct reduction from \(W\)

For the bundle \(W\) in the result,

\[
s_3(W)=c_1(W)^3-2c_1(W)c_2(W)+c_3(W)=0.
\]

Take \(b+2\) general global sections. Global generation and generic transversality to the matrix rank strata imply that failure of the map

\[
\mathcal O_X^{\,b+2}\longrightarrow W
\]

to be surjective is a zero-dimensional degeneracy locus, or is empty; lower-rank strata have expected codimension greater than three. Applying Thom–Porteous to the dual maximal-minor map gives its zero-cycle class

\[
c_3(\mathcal O_X^{\,b+2}-W^*)=s_3(W)=0.
\]

An effective nonempty zero-cycle has positive degree. Thus the failure locus is empty, and there is a vector bundle sequence

\[
0\longrightarrow R^*
\longrightarrow\mathcal O_X^{\,b+2}
\longrightarrow W
\longrightarrow0
\]

with \(R\) of rank two. Dualizing shows that \(R\) is globally generated and that

\[
0\longrightarrow W^*
\longrightarrow\mathcal O_X^{\,b+2}
\longrightarrow R
\longrightarrow0.
\]

The Chern identities are

\[
c_1(R)=c_1(W)=2H,\qquad
c_2(R)=c_1(W)^2-c_2(W)=2H^2.
\]

Therefore \(\det R\) is ample, \(s_3(R)=0\), and

\[
\int_Xs_2(R)H=2H^3>0.
\]

The rank-two lemma gives \(h^0(X,R)\leq5\). On the other hand, \(H^0(X,W^*)=0\) makes the map on global sections

\[
\mathbf C^{\,b+2}\hookrightarrow H^0(X,R)
\]

injective. Hence \(b+2\leq5\), proving \(b\leq3\).

The contradiction with \(b\geq600\) excludes exactly the zero-third-Chern, or \(m=0\), residual supplied by the earlier primitive nonsquare argument. Combining this with [the separate \(m=2\) exclusion](nonsquare-segre-equality-obstruction.md), every presentation in that conditional \(a=2\) class satisfies

\[
b\leq599,\qquad N=2b+3\leq1201,\qquad H^3\leq7211.
\]

The degree bound uses the already-established strict inequality \(H^3<6(2b+4)\). Thus these embedded threefolds form a bounded family and have finitely many Hodge pairs. The conditional class retains all the earlier hypotheses: simple connectivity, \(\operatorname{Pic}(X)=\mathbf Z[H]\), a nondegenerate linearly normal embedding, and an entire smooth expected ordinary determinantal locus with smaller residual rank two. The unrestricted larger residual-rank problem remains open.
