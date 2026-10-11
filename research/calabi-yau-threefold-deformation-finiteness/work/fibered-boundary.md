# Fibered boundary

Date: 2026-10-12. Status: exploration; unrestricted finiteness is not solved. The explicit flop calculation below is a complete derivation from standard geometry and a published flop formula, not a new boundedness theorem.

## Established input

Engel–Filipazzi–Greer–Mauri–Svaldi prove algebraic boundedness for Calabi–Yau threefolds admitting an actual morphism with connected fibers to a positive-dimensional lower-dimensional projective variety. Their definition permits nontrivial fundamental group and agrees with the smooth class in the problem. The general fiber is an elliptic curve, K3 surface, or abelian surface. Their passage from birational boundedness to boundedness uses a relative cone theorem over the fibration base. It does not itself bound arbitrary flops that destroy the morphism to that base. [Corollary 8.3, Theorem 8.2, and Definition 2.1](https://arxiv.org/html/2507.00973v1#S8).

Write \(\mathcal F\subset\mathcal C\) for the fibered subcollection and \(\operatorname{Sat}_{\rm def}(\mathcal F)\) for its saturation under the exact smooth projective deformation relation in the question. There are finitely many deformation classes in this saturation. This statement does not require that every member of the saturation itself remain fibered.

A relevant 2026 extension says that any fibration on a smooth projective \(K\)-torsion variety with \(H^2(\mathcal O)=0\) extends over its Kuranishi germ. A semiample line bundle extends to a relatively semiample bundle. In particular, this includes abelian-surface fibrations of threefolds. These are local persistence statements; they must not be promoted to closedness across an arbitrary connected parameter space without an argument. [Bakker–DeVleming–Filipazzi–Laza–Li–Svaldi–Wang–Zhao, Theorem 1.1 and Corollaries 2.3–2.4](https://arxiv.org/html/2604.14024v1#S1).

## Explicit flop obstruction

**Proposition.** There are birational smooth projective threefolds \(X,X'\in\mathcal C\) such that \(X\) admits a K3 fibration, while no member of the smooth deformation class of \(X'\) admits any fibration over a positive-dimensional lower-dimensional projective base.

### Construction

Choose general linear forms \(\ell_0,\ell_1\) and general quartic forms \(q_0,q_1\) on \(\mathbb P^4\). Define

\[
X=\{s_0\ell_0+s_1\ell_1=s_0q_0+s_1q_1=0\}
\subset\mathbb P^1_{[s_0:s_1]}\times\mathbb P^4.
\]

This is the complete intersection of bidegrees \((1,1)\) and \((1,4)\). Both defining line bundles are ample; Bertini and successive Lefschetz theorems give smoothness, simple connectedness, and

\[
H^2(X,\mathbb Z)=\mathbb Z H_1\oplus\mathbb Z H_2.
\]

Adjunction gives \(K_X\simeq\mathcal O_X\). The two generators of \(H^2\) are algebraic, so \(H^{2,0}=0\), and simple connectedness gives \(H^{1,0}=0\). Thus \(X\in\mathcal C\). The projection to \(\mathbb P^1\) has general fiber a quartic surface in the hyperplane \(s_0\ell_0+s_1\ell_1=0\) of \(\mathbb P^4\), hence a K3 surface. Its general fiber is connected; Stein factorization gives connected fibers throughout.

The projection to \(\mathbb P^4\) resolves

\[
Z=\{\ell_0q_1-\ell_1q_0=0\}\subset\mathbb P^4.
\]

Its exceptional locus lies over

\[
S=\{\ell_0=\ell_1=q_0=q_1=0\}.
\]

For general choices, \(S\) consists of \(1\cdot1\cdot4\cdot4=16\) reduced points. Transversality makes \(\ell_0,\ell_1,q_0,q_1\) analytic coordinates locally at each point of \(S\); therefore the singularity of \(Z\) there is the ordinary double point \(uv-wz=0\). The determinantal hypersurface is smooth away from \(S\) for general coefficients. The map \(X\to Z\) is an isomorphism away from \(S\), and replaces each point of \(S\) by a \(\mathbb P^1\) with normal bundle \(\mathcal O(-1)\oplus\mathcal O(-1)\).

There is a simultaneous projective small resolution \(X'\to Z\) obtained from the transpose matrix:

\[
\begin{pmatrix}\ell_0&q_0\\\ell_1&q_1\end{pmatrix}
\begin{pmatrix}u\\v\end{pmatrix}=0.
\]

Globally these equations live in the projective bundle over \(\mathbb P^4\) with homogeneous-coordinate weights

\[
\begin{array}{c|ccccccc}
&u&v&x_0&x_1&x_2&x_3&x_4\\\hline
&1&1&0&0&0&0&0\\
&-1&-4&1&1&1&1&1
\end{array}.
\]

Thus \(X'\) is projective, rather than merely an analytic small resolution. Away from \(S\) it is isomorphic to the smooth locus of \(Z\); near each point of \(S\) it is the other ordinary double point small resolution, so it is smooth. This is the global Type 1 flop construction of [Brodie–Constantin–Lukas–Ruehle, Theorem 4.4](https://arxiv.org/html/2112.12106v2#S4.SS2). Smallness and the Gorenstein property give \(K_{X'}\simeq\mathcal O_{X'}\); birational invariance of \(H^i(\mathcal O)\) for smooth projective varieties gives the two required vanishings. Therefore \(X'\in\mathcal C\).

### Cubic calculation

The intersection ring of the ambient product gives

\[
H_1^3=H_1^2H_2=0,\qquad H_1H_2^2=4,\qquad H_2^3=5,
\]

and consequently

\[
(aH_1+bH_2)^3_X=12ab^2+5b^3.
\]

Every exceptional curve \(C_i\) has \(H_1\cdot C_i=1\) and \(H_2\cdot C_i=0\). Under the strict-transform identification of divisor classes, an ordinary flop changes the cube by

\[
(D')^3=D^3-\sum_i(D\cdot C_i)^3.
\]

This formula is recorded in [Brodie–Constantin–Lukas–Ruehle, equation (2.2)](https://arxiv.org/html/2112.12106v2#S2.SS1). Hence, using the inherited basis on \(X'\),

\[
F(a,b):=(aH_1'+bH_2')^3=-16a^3+12ab^2+5b^3.
\]

The classes \(H_1',H_2'\) generate \(\operatorname{Pic}(X')\): on smooth varieties, divisors and linear equivalence are unchanged by removing a codimension-two locus, and the flop identifies these complements. Since \(H^1(\mathcal O)=H^2(\mathcal O)=0\), the exponential sequence also identifies this Picard group with \(H^2(X',\mathbb Z)\).

### Rational anisotropy

Suppose \(F(a,b)=0\) for a nonzero rational pair. Clear denominators and choose relatively prime integers \(a,b\). Reduction modulo \(3\) gives \(a+b\equiv0\pmod3\). Put \(a=-b+3k\). Direct expansion yields

\[
F(-b+3k,b)=9\bigl(b^3-12b^2k+48bk^2-48k^3\bigr).
\]

If this vanishes, reduction of the parenthesized expression modulo \(3\) gives \(3\mid b\), and hence \(3\mid a\), contradicting primitivity. Therefore

\[
F(a,b)=0\text{ in }\mathbb Q^2\quad\Longrightarrow\quad(a,b)=(0,0).
\]

If \(X'\to B\) were a fibration with \(0<\dim B<3\), the pullback of an ample line bundle on \(B\) would be a nonzero rational divisor class with cube zero, a contradiction. In a smooth projective family the integral cup-product cubic is preserved by parallel transport. Along any finite chain allowed in the problem, rational anisotropy therefore persists. Every deformation-equivalent member is consequently nonfibered.

This proves the proposition. In particular,

\[
\operatorname{Bir}(\mathcal F)\not\subseteq\operatorname{Sat}_{\rm def}(\mathcal F).
\]

Here \(\operatorname{Bir}(\mathcal F)\) denotes the smooth members of \(\mathcal C\) birational to a fibered member. No reverse inclusion is asserted. The example is not a counterexample to deformation finiteness: it gives one additional deformation class. It demonstrates that extending boundedness to arbitrary birational models requires real input beyond declaring flops to be deformations.

## Nef reduction

Existence of a nonzero rational nef cube-zero class and semiampleness of that class are separate issues. Even a complete semiampleness theorem would leave the existence problem.

For simply connected smooth projective Calabi–Yau threefolds, established semiampleness results give the following useful residual restriction. A nonzero nef Cartier divisor \(D\) with \(D^3=0\) and \(c_2(X)\cdot D>0\) is semiample. More generally, if \(\nu(D)=2\), let \(S_1,\ldots,S_r\) be the prime divisors on which \(D\) is numerically trivial and let \(g_j\) be the irregularity of a resolution of \(S_j\). Then

\[
\frac{c_3(X)}2\ne r-\sum_jg_j
\quad\Longrightarrow\quad D\text{ is semiample}.
\]

Thus, if such an \(X\) is nonfibered, every available rational nef cube-zero class must be \(c_2\)-null; in numerical dimension two it must also satisfy equality in the displayed expression. These claims use the simply connected convention of [Liu–Svaldi, Lemma 2.2 and Theorem 1.3](https://ems.press/content/serial-article-files/26684), and are not silently asserted for arbitrary finite quotients.

Neither the existence of rational curves nor a real nef isotropic direction closes this gap. The rank \(>13\) Heath-Brown–Wilson input is a rational-curve result, as recorded in the introduction of [Lazić–Oguiso–Peternell](https://arxiv.org/html/1601.01273). [Nikulin](https://arxiv.org/abs/alg-geom/9401010) obtains, for Picard rank \(>93\), a small extremal ray or a real nef cube-zero class; rationality is an additional issue. In rank one, every nonzero nef class has positive cube, so no fibration exists. Since \(\rho=b_2\) throughout \(\mathcal C\), this obstruction persists under deformation.

## Remaining target

The infinite-fundamental-group sector is independently classified; see the unit's quotient reduction. The strongest immediate reduction combines that classification with fibered boundedness: it suffices to establish finiteness for deformation classes with finite fundamental group and no fibered representative.

The explicit example shows that a meaningful next intermediate target is finiteness of smooth deformation classes among arbitrary smooth minimal models birational to fibered Calabi–Yau threefolds. The relative cone argument cannot simply be reused: in the construction above, the flopped curves map nontrivially to the K3 base, so the flop is not over that base. A proof would need control of these horizontal flops, or a family-level bound on their resulting unmarked deformation types. Even success on this target would leave rank-one examples, which admit neither a fibration nor a nontrivial projective flop.

For the unrestricted problem, there are therefore at least three distinct mechanisms still to understand: nonfibered models reached by horizontal flops, rational nef cube-zero classes in the \(c_2\)-null case, and deformation classes whose cup-product cubic has no nonzero rational zero. The last class contains every rank-one example and the rank-two flop constructed here. A universal deformation-to-fibration proposal is false for this elementary cohomological reason.
