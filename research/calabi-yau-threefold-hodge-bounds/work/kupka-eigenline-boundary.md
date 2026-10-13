# Eigenline correction at a Kupka boundary

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), let \(\mathcal F\) be a codimension-one foliation defined by \(\omega\in H^0(X,\Omega_X^1\otimes N)\), and let \(B\subset\operatorname{Sing}(\mathcal F)_{\mathrm{red}}\) be an irreducible curve whose generic transverse type is a Kupka saddle-node of multiplicity \(k+1\), with \(k\ge1\). Write \(\nu:C\to B\subset X\) for its normalization and \(N_C=\nu^*N\). Assume \(N\cdot B=0\).

The argument in [Normalized Kupka vector field](normalized-kupka-vector-field.md) gives a nonzero section of \(T_C\otimes N_C\), with effective zero divisor \(D\), and every preimage of a non-Kupka point belongs to its support. In particular,

\[
\deg D=2-2g(C).
\tag{1}
\]

This note establishes an exact refinement of the normal eigenline identity. There are effective divisors \(R,I,J_0\) and an integral divisor \(W\), all supported over the non-Kupka boundary, such that

\[
\Delta:=D+R=I+J_0,
\tag{2}
\]

and the saturated strong and weak normal eigenlines satisfy

\[
\boxed{
\begin{aligned}
L_s\otimes L_w
&\simeq N_C\otimes\mathcal O_C(-D-R-I),\\
L_w^{-k}
&\simeq\mathcal O_C(W),\\
L_s^{k}
&\simeq N_C^{k}\otimes
\mathcal O_C\!\left(W-k(D+R+I)\right).
\end{aligned}}
\tag{3}
\]

Here \(R\) measures ramification of \(\nu\), \(I\) measures collision of the two saturated eigenlines, \(J_0\) measures common vanishing of the normal linearization, and \(W\) is the divisor of the normalized leading weak jet. Unlike \(R,I,J_0\), the divisor \(W\) is not asserted effective.

If \(C\simeq\mathbf P^1\), then \(N_C\simeq\mathcal O_C\), \(\deg D=2\), and every divisor in (2)–(3) is supported on at most two points. The exact degree formula is

\[
\boxed{
\deg L_w=-\frac{\deg W}{k},
\qquad
\deg L_s=\frac{\deg W}{k}-2-\deg R-\deg I.
}
\tag{4}
\]

Thus the rational branch has a correction concentrated at at most two points. The total multiplicity two in (1) does not bound the weak-jet correction \(W\). No assertion that the strong separatrix extends through the boundary is needed for (3).

## Saturated normal bundle

Let \(T\subset\nu^*T_X\) be the saturation of the image of \(d\nu\). Since \(C\) is smooth, \(T\) is a line subbundle and

\[
T\simeq T_C(R),
\qquad
0\longrightarrow T_C(R)\longrightarrow\nu^*T_X
\longrightarrow Q\longrightarrow0
\tag{5}
\]

for a rank-two vector bundle \(Q\). The effective divisor \(R\) is the zero divisor of \(d\nu:T_C\to T\). Taking determinants and using \(K_X\simeq\mathcal O_X\) gives

\[
\det Q\simeq K_C(-R).
\tag{6}
\]

Because \(\omega\) vanishes along \(B\), its first derivative along \(B\) is intrinsic: changing a connection or a frame of \(N\) changes the derivative by a term proportional to \(\omega|_B=0\). After pullback to \(C\), it annihilates \(T\) in both slots. This can be checked on the dense Kupka open set in product coordinates, and then holds everywhere because the bundles are locally free. It therefore defines

\[
A:Q\longrightarrow Q^*\otimes N_C.
\]

The rank-two identification \(Q^*\simeq Q\otimes(\det Q)^{-1}\), with a consistent choice of sign, turns this into

\[
J:Q\longrightarrow Q\otimes P,
\qquad
P=(\det Q)^{-1}\otimes N_C.
\tag{7}
\]

On the Kupka open set \(J\) is the linear part of a transverse vector field. Its eigenvalues are zero and a nonzero scalar. Consequently \(\det J=0\) everywhere and

\[
\tau:=\operatorname{tr}J\in H^0(C,P)
\]

is not identically zero. Put \(\Delta=\operatorname{div}(\tau)\). The trace section gives

\[
\det Q\simeq N_C(-\Delta).
\tag{8}
\]

The trace equals the coefficient of \(d\omega\) in the transverse determinant direction, up to the fixed sign in (7). Contracting \(d\omega\) with a holomorphic volume form identifies it with the rotational vector field in the saturated tangent line \(T\). The lifted field is a section of \(T_C\otimes N_C\) with divisor \(D\); applying \(d\nu\) adds exactly \(R\). Hence

\[
\Delta=D+R.
\tag{9}
\]

In particular, \(\deg\Delta=2+\deg R\) on a rational normalization. It would be incorrect to use \(\deg\Delta=2\) when \(\nu\) ramifies.

The Kupka product theorem and splitting into distinct normal eigendirections on the Kupka open set are the standard local inputs; see [Calvo-Andrade, Corrêa and Fernández-Pérez, Theorem 2.2 and Theorem 2.6](https://arxiv.org/html/1408.7020). Equations (5)–(9) extend those data over the normalized boundary.

## Eigenline collision

Define

\[
L_w=\ker J,
\qquad
L_s\otimes P=\operatorname{Sat}(\operatorname{im}J).
\]

These are line subbundles of \(Q\), after untwisting the second by \(P\). Indeed, the kernel of a generically rank-one map between vector bundles on a smooth curve is saturated, and the image was saturated by definition. They agree with the weak and strong eigendirections away from the boundary.

Let \(I\) be the zero divisor of the determinant of

\[
L_s\oplus L_w\longrightarrow Q.
\]

This map is generically an isomorphism, so \(I\ge0\) and

\[
\det Q\simeq L_s\otimes L_w\otimes\mathcal O_C(I).
\tag{10}
\]

Factoring \(J\) through its kernel and saturated image gives a nonzero map of line bundles

\[
\overline J:Q/L_w\longrightarrow L_s\otimes P.
\tag{11}
\]

Let \(J_0\ge0\) be its zero divisor. The inclusion \(L_s\to Q/L_w\) has zero divisor \(I\). The composition with (11) is the restriction of \(J\) to \(L_s\), hence multiplication by \(\tau\). Therefore

\[
\Delta=I+J_0.
\tag{12}
\]

Combining (8) and (10) gives the first identity in (3). This also proves the useful coefficientwise bound \(I\le D+R\). In the immersed rational case \(R=0\), the total eigenline collision has degree at most two.

## Rational weak jet

On the Kupka open set \(U\subset C\), the transverse saddle-node determines a nowhere-zero section

\[
c\in H^0(U,L_w^{-k}).
\tag{13}
\]

Its definition uses only a finite jet. Choose transverse coordinates \((x,y)\) with \(x\) strong and \(y\) weak, and a vector field generating the transverse foliation. Its linear part is \(\lambda x\partial_x\), where \(\lambda\ne0\). Solve the formal weak invariant curve \(x=h(y)\), tangent to the weak eigendirection, through order \(k+1\). Restriction to that formal curve has the form

\[
\dot y=b\,y^{k+1}+O(y^{k+2}),
\qquad b\ne0.
\]

The normalized coefficient is \(c=b/\lambda\), interpreted in the frame \((dy)^k\) of \(L_w^{-k}\). Multiplication of the vector-field generator by a unit multiplies \(b\) and \(\lambda\) by the same value at the origin. A transverse coordinate change with \(y'=a y+\text{higher terms}\) changes \(c\) to \(a^{-k}c\). Hence \(c(dy)^k\) is invariant. Changing transverse slices gives the same tensor, by the product structure of the foliation along \(U\).

For completeness, meromorphic extension of (13) does not require a transverse product trivialization extending across the boundary. Work over the function field \(\mathbf C(C)\). On a dense algebraic open subset of the smooth curve \(B\), choose algebraic coordinates transverse to \(B\) and algebraic coordinate slices. Diagonalizing \(J\) uses rational operations, since its eigenvalues are \(0\) and \(\tau\). The finite recursion determining \(h\) divides by the nonzero strong eigenvalue and uses only finitely many coefficients of the transverse \((k+1)\)-jet. These coefficients, and therefore \(b/\lambda\), belong to \(\mathbf C(C)\) in an algebraic frame of \(L_w^{-k}\).

Explicitly, after dividing by \(\lambda\), write the vector field as \(P(x,y)\partial_x+Q(x,y)\partial_y\), with \(P=x+O(2)\) and \(Q=O(2)\). The equation

\[
P(h(y),y)=h'(y)Q(h(y),y)
\]

determines each new coefficient of \(h\) with coefficient one; all other terms involve earlier coefficients. Thus the required finite jet and the first nonzero coefficient of \(Q(h(y),y)\) lie in \(\mathbf C(C)\).

The invariant tensor in (13) is consequently a rational section of the algebraic line bundle \(L_w^{-k}\). It extends meromorphically to all of \(C\). This argument excludes an essential singularity at a deleted point without assuming convergence of the weak invariant curve. The formal weak curve and its possible divergence are described in [Loray, introduction and the discussion of the central manifold](https://arxiv.org/html/math/0403079); only its finite recursion is used here.

Set

\[
W=\operatorname{div}(c).
\tag{14}
\]

Since \(c\) is a unit on \(U\), \(W\) is supported on the boundary, and \(L_w^{-k}\simeq\mathcal O_C(W)\). Taking the \(k\)-th power of the first identity in (3) now proves its third identity.

## Two-point relation

Suppose \(C\simeq\mathbf P^1\). The normalized rotational field has either \(D=2p\) or \(D=p+q\), with \(p\ne q\). The non-Kupka boundary is contained in the displayed support. Thus:

* In the one-point case, \(W=w p\), and \(w\) is divisible by \(k\).
* In the two-point case, \(W=w_p p+w_q q\), and \(w_p+w_q\) is divisible by \(k\).

These divisibilities follow from \(\deg W=-k\deg L_w\). They are exactly the elementary compatibility of the finite weak-normal character around the punctures. Locally, a \(k\)-th root of \(c\) gives a flat conormal frame on the punctured curve; the conormal monodromy at \(p\) is \(\exp(2\pi i w_p/k)\), and the normal monodromy is its inverse. In the two-point case the two characters are inverse. In the one-point case the character is trivial.

This determines the fractional boundary data. It does not determine the integer twists of the actual saturated extension \(L_w\). In particular, trivial weak character on \(\mathbf A^1\), or after a finite cover of \(\mathbf C^*\), does not imply that \(L_w\) has degree zero on the compact normalization. This finite character belongs to the weak eigenline; it is not the full transverse holonomy of the foliation, and the calculation produces no ambient covering space.

## Strong surface correction

Suppose separately that the strong separatrix over \(U\) extends to a smooth surface \(S\) with a morphism \(g:S\to X\), and that \(C\subset S\) is a smooth embedded curve with \(g|_C=\nu\). Assume that \(g\) identifies the surface germ with the strong separatrix over \(U\). The derivative, followed by the quotient in (5), induces a generically nonzero line map

\[
N_{C/S}\longrightarrow L_s.
\]

Its image lies in \(L_s\) everywhere because it does so on \(U\). If \(A_s\ge0\) is its zero divisor, then

\[
N_{C/S}\simeq L_s(-A_s),
\tag{15}
\]

and therefore

\[
N_{C/S}^{k}
\simeq N_C^{k}\otimes
\mathcal O_C\!\left(W-k(D+R+I+A_s)\right).
\tag{16}
\]

In the rational case this gives

\[
C_S^2=\frac{\deg W}{k}-2-\deg R-\deg I-\deg A_s.
\tag{17}
\]

The existence of such an extension or resolution is an extra premise. The eigenline calculation alone does not produce it, and (17) should not be used before that premise has been established.

## Limit of canonicity

The already computed simple boundary \(B_{M,N}\) in [Simple foliation multiple curve](simple-foliation-multiple-curve.md) has, on its multiplicity-\(N\) branch,

\[
k=N-1,\qquad
\operatorname{ord}D=1,\qquad
R=I=0,\qquad
\operatorname{ord}W=M-1.
\]

The simple normal form allows \(N=2\) and arbitrarily large \(M\). These singularities are canonical by [Cascini–Spicer, Definition 2.8 and Lemma 2.9](https://link.springer.com/article/10.1007/s00222-021-01037-1). Thus canonicity does not provide a local bound for the weak-jet order in terms of the trace or normalized rotational order, even with fixed saddle-node multiplicity. This reuses the existing local calculation; it makes no claim that every such germ occurs on a projective Calabi–Yau threefold satisfying the residual global hypotheses.

The new global restriction is (3), with all corrections supported at at most two points in the rational case. To turn it into torsion, a sign constraint, or algebraization of the strong surface, one still needs control of \(W\) and, for the surface statement, \(A_s\). In the simple case, neighboring fat components supply a balance for \(W\), as established in the linked note. No corresponding balance for arbitrary canonical boundary points is proved here.
