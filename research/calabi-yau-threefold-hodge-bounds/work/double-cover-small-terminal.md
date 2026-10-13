# Double cover as a terminal class for small transition

Research date: 2026-10-14. This note treats double covers of $\mathbf P^1$ times a smooth del Pezzo surface, with smooth branch in twice the anticanonical class. It supplies the terminal family needed after a conic-bundle contraction of a del Pezzo-product anticanonical threefold. The geometric and deformation deductions are pending independent review; no priority claim is made.

## Result

Let $T$ be a smooth complex del Pezzo surface of degree $b=K_T^2$, with $2\leq b\leq9$, and put

\[
B=\mathbf P^1\times T,\qquad L=-K_B.
\]

Let $R\in|2L|$ be smooth, and let

\[
\pi:X\longrightarrow B
\]

be the double cover defined by $L$ and $R$. Then:

* $X$ is a smooth strict projective Calabi–Yau threefold, with

    \[
    (h^{1,1}(X),h^{2,1}(X))=(11-b,11+13b).
    \tag{1}
    \]

* Pullback identifies the nef cones of $B$ and $X$.
* Every nontrivial projective birational contraction of $X$ contracts a divisor. In particular, $X$ has no projective small contraction of any relative Picard rank.
* Varying the del Pezzo surface and the smooth branch gives a locally complete deformation family at every such $X$.
* No member of the entire smooth projective deformation class of $X$ has a forward small-transition successor. This last assertion uses the previously established transport theorem in [small-deformation-closure.md](small-deformation-closure.md).

The eight possible Hodge pairs have sum $22+12b\leq130$. The degree-eight del Pezzo surface has two possibilities, $\mathbf P^1\times\mathbf P^1$ and $\mathbb F_1$; the identical Hodge pair is not an assertion that the two covering families are deformation equivalent. Here “terminal class” concerns forward small transitions, not divisorial transitions or singularity terminology.

## Cover and Picard space

The cover satisfies

\[
\pi_*\mathcal O_X=\mathcal O_B\oplus K_B,
\qquad
K_X=\pi^*(K_B+L)\cong\mathcal O_X.
\tag{2}
\]

The vanishing $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ follows from (2), rationality of $B$, and Serre duality. Smoothness follows from smoothness of $R$.

[Cynk, *Cyclic coverings of Fano threefolds*, Theorem 1](https://doi.org/10.4064/ap80-0-9) applies to this cover and gives

\[
h^{1,1}(X)=h^{1,1}(B)=1+\rho(T)=11-b.
\tag{3}
\]

The theorem holds for every smooth branch; there is no very-general hypothesis. Its statement and proof were checked in the [primary article, pp. 117–119](https://pdfs.semanticscholar.org/e981/822036084fab428e83f30f4a5b167e62d248.pdf).

Finite pullback is injective on numerical divisor spaces. Equation (3) therefore makes

\[
\pi^*:N^1(B)_{\mathbf R}\overset{\sim}{\longrightarrow}N^1(X)_{\mathbf R}
\tag{4}
\]

an isomorphism. A divisor on $B$ is nef if and only if its finite pullback is nef: for the converse, lift any base curve to a component of its finite inverse image and apply the projection formula. Thus

\[
\operatorname{Nef}(X)=\pi^*\operatorname{Nef}(B).
\tag{5}
\]

All rational nef classes on $X$ are consequently semiample, since they come from semiample classes on the Fano variety $B$ after taking a positive multiple. This uses only rational numerical classes: $\operatorname{Pic}^0(X)=0$, and any numerically trivial discrepancy is torsion and disappears after another multiple.

## Exclusion of small contraction

Suppose $f:X\to Z$ is a nontrivial projective birational contraction, and let $D_X=f^*A_Z$ for an ample Cartier divisor on $Z$. Under (4), write

\[
D_X\equiv\pi^*D_B,
\qquad
D_B=p^*\mathcal O_{\mathbf P^1}(a)+q^*A,
\tag{6}
\]

where $a\geq0$ and $A$ is a nef rational class on $T$. Since $D_X$ is big,

\[
0<D_X^3=2D_B^3=6aA^2.
\tag{7}
\]

Hence $a>0$ and $A^2>0$. If $A$ were ample, then $D_B$ and its pullback would be ample, contradicting nontriviality of $f$. Therefore $A$ is nef and big but not ample. Its contraction on the del Pezzo surface contracts at least one $(-1)$-curve $E$.

The finite inverse image

\[
\pi^{-1}(\mathbf P^1\times E)
\tag{8}
\]

is a nonempty divisor. Every component is covered by curves lying over fibers $\{t\}\times E$. All these curves have $D_X$-degree zero by (6), so $f$ contracts them. Consequently at least one divisor is contracted, contradicting smallness.

This argument handles an arbitrary contraction face; it does not require factoring it into primitive contractions. It also allows the inverse image in (8) to be reducible.

The primitive geometric possibilities can be read directly from the base. The $\mathbf P^1$ factor gives a genus-one fibration onto $T$. A $(-1)$-curve of $T$ gives a divisorial contraction after Stein factorization. An extremal ruling of $T$ gives a genus-one fibration onto $\mathbf P^1\times\mathbf P^1$, because a general ruling fiber meets $-2K_T$ in four points. If $T=\mathbf P^2$, its contraction to a point gives a K3 fibration onto the first $\mathbf P^1$, with a general fiber a double plane branched over a sextic.

## Local deformation completeness

The calculation uses [Cynk–van Straten, *Infinitesimal deformations of double covers of smooth algebraic varieties*, Propositions 2.1–2.2](https://arxiv.org/pdf/math/0303329), whose hypotheses are a smooth base and smooth branch. Their logarithmic tangent convention is denoted here by $T_B(-\log R)$: vector fields preserving the ideal of $R$. The eigensheaf decomposition is

\[
\pi_*T_X
\cong T_B(-\log R)\oplus(T_B\otimes L^{-1}).
\tag{9}
\]

The first summand controls simultaneous deformation of the base and branch; the second controls the transverse infinitesimal deformation. Here the transverse space vanishes:

\[
H^1(B,T_B\otimes L^{-1})
=H^1(B,T_B\otimes K_B)
\cong H^2(B,\Omega_B^1)^*
=0.
\tag{10}
\]

The last equality follows from Künneth and the diagonal Hodge diamond of $\mathbf P^1$ and a rational del Pezzo surface. Thus every infinitesimal deformation of $X$ comes from a simultaneous deformation of $(B,R)$.

Künneth also gives

\[
H^1(B,T_B)\cong H^1(T,T_T).
\tag{11}
\]

Varying $T$ therefore realizes every infinitesimal base deformation. The del Pezzo deformation space is smooth: $H^2(T,T_T)=0$ follows from $T_T\cong\Omega_T^1\otimes(-K_T)$ and Kodaira–Akizuki–Nakano vanishing. Ampleness of $-K_T$ persists after shrinking the base.

The branch normal bundle satisfies

\[
H^1(R,\mathcal O_R(R))=0.
\tag{12}
\]

Indeed, use $0\to\mathcal O_B\to\mathcal O_B(R)\to\mathcal O_R(R)\to0$, the vanishing $H^2(B,\mathcal O_B)=0$, and Kodaira vanishing for $\mathcal O_B(R)=\mathcal O_B(-2K_B)$. The logarithmic tangent sequence consequently gives a surjection

\[
H^1(B,T_B(-\log R))\longrightarrow H^1(B,T_B).
\tag{13}
\]

Choose a smooth local versal family of del Pezzo surfaces through $T$, take its product with $\mathbf P^1$, and take the open set of smooth divisors in the relative linear system $|-2K_B|$. Cohomology and base change make this relative system a projective bundle, since the higher cohomology of $-2K_B$ vanishes. This is a smooth parameter space carrying the corresponding double covers.

Its Kodaira–Spencer map contains the branch-deformation image $H^0(\mathcal O_R(R))\to H^1(T_B(-\log R))$, and its projection onto $H^1(T_B)$ is surjective by (11). Equations (12)–(13) therefore make it surjective onto $H^1(T_B(-\log R))$. Equations (9)–(10) make it surjective onto all of $H^1(T_X)$.

The completeness theorem of Kodaira–Spencer now makes this actual smooth family locally complete. Equivalently, the classifying map to the smooth Calabi–Yau Kuranishi space is a submersion. This is an all-order conclusion from an existing smooth family with surjective Kodaira–Spencer map, not merely an infinitesimal assertion.

For an explicit dimension check, Riemann–Roch gives

\[
h^0(B,-2K_B)=5(3b+1),
\qquad
h^1(T,T_T)-h^0(T,T_T)=10-2b.
\]

Since $H^0(T_X)=0$, the logarithmic sequence gives

\[
\begin{aligned}
h^1(T_X)
&=\bigl(5(3b+1)-1\bigr)-3
  +h^1(T,T_T)-h^0(T,T_T)\\
&=11+13b.
\end{aligned}
\tag{14}
\]

Automorphism dimensions of special del Pezzo surfaces need not be constant; their contribution is already compensated by the deformation dimension in this calculation.

## Entire deformation class

Local completeness supplies a full open Kuranishi neighborhood consisting of covers of the stated form. Every fiber in this neighborhood has no small contraction by the preceding geometric argument. Its set of forward small-transition successor classes is therefore empty.

The main theorem of [small-deformation-closure.md](small-deformation-closure.md) identifies this local generic successor set with the union of all successor sets across the entire smooth projective deformation class. Hence that union is empty. No nef cone conjecture is required for this conclusion.

This does not assert that every remote member of the deformation class carries the same finite covering presentation. The transport theorem is precisely what avoids needing that stronger global assertion.

## Hodge calculation

For completeness, the Euler calculation is independent of the deformation count. Write $c_1=c_1(B)$. Then

\[
e(B)=2(12-b)=24-2b,
\qquad c_1^3=6b,
\qquad c_1c_2(B)=24.
\]

Adjunction for the smooth branch $R\sim2c_1$ gives

\[
e(R)=R\bigl(c_2(B)-c_1R+R^2\bigr)
=2c_1c_2(B)+4c_1^3
=48+24b.
\]

Therefore

\[
e(X)=2e(B)-e(R)=-28b.
\tag{15}
\]

Together with (3), this yields (1), agreeing with (14). The resulting Hodge sum is

\[
h^{1,1}(X)+h^{2,1}(X)=22+12b\leq130.
\]

The note proves terminality for forward small transitions after allowing arbitrary smooth projective deformation. It does not address a closure allowing divisorial transitions, inverse transitions, or a change of the initial construction class.
