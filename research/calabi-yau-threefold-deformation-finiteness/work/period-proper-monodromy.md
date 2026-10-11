# Proper monodromy bounds the peripheral invariant

Continuation: [an explicit dense representation family](period-conifold-factorization.md) has fixed rational peripheral classes and thirteen primitive same-sign transvections, but unbounded integral peripheral invariant. No Hodge or CY realization is claimed; the example isolates the global Hodge condition still needed in the dense case.

Date: 2026-10-12. Status: a derived restriction on rank-four period data, including degenerating base curves; independent review remains pending. This does not give a bound on a Calabi–Yau polarization degree.

## Statement

Let \(U=\bar C\setminus S\) be a smooth connected complex algebraic curve, with \(\bar C\) projective of genus \(g\) and \(|S|=s\). Let \(\mathbb V_{\mathbf Z}\) be a polarized integral variation of Hodge structure of weight three and Hodge numbers \((1,1,1,1)\). Suppose at least one positively oriented primitive peripheral loop has maximally unipotent monodromy: its monodromy \(T\) is unipotent with one Jordan block of length four.

Write \(H\) for the identity component of the rational algebraic monodromy group inside \(\operatorname{Sp}(\mathbb V_{\mathbf Q})\). If \(H\) is proper, then

\[
k=2g-2+s>0,
\]

and there is a constant \(C(k)\), independent of the complex structure of \(U\), the variation and its original integral lattice, such that every maximally unipotent primitive peripheral monodromy satisfies

\[
\mu(T):=\gcd\{\text{entries of }(T-I)^3\}\le C(k).
\tag{1}
\]

The gcd is computed in any integral basis and is positive and basis independent. The bound applies to primitive peripheral loops, not to arbitrary positive powers of them.

More precisely, a rank-two integral weight-one variation can be recovered, with monodromy image \(\Gamma\subset\operatorname{SL}_2(\mathbf Z)\), such that

\[
\mathbb V_{\mathbf Q}\simeq\operatorname{Sym}^3\mathbb W_{\mathbf Q},
\qquad
[\operatorname{SL}_2(\mathbf Z):\Gamma]\le 12k.
\tag{2}
\]

Each maximally unipotent peripheral element comes from a rank-two unipotent of width at most \(6k\). A finite collection of lattice comparisons then proves (1).

## The algebraic monodromy group

Global monodromy of a polarizable variation over a smooth algebraic base is semisimple; in particular, \(H\) is reductive. The semisimplicity input and its integral formulation are recorded in [Peters, §4, printed pp. 124–125](https://www.numdam.org/article/CM_1990__75_1_113_0.pdf), referring to [Deligne, Theorem 0.1](https://publications.ias.edu/sites/default/files/56_Untheoremede.pdf).

A unipotent element of a characteristic-zero algebraic group lies in its identity component. Thus the regular unipotent \(T\) belongs to \(H\). Since representations of a reductive group are completely reducible, any nontrivial decomposition of \(\mathbb V_{\mathbf C}\) as an \(H_{\mathbf C}\)-module would decompose \(T\) into at least two Jordan blocks. Therefore \(H_{\mathbf C}\) acts irreducibly.

Its connected center acts by scalars. The only scalar symplectic matrices are \(\pm I\), so the connected center is trivial and \(H\) is semisimple. The small-dimensional highest-weight classification gives the following possibilities for a faithful irreducible four-dimensional representation of a connected semisimple complex group:

* One simple factor: the standard representation of \(\operatorname{Sp}_4\), the standard or dual representation of \(\operatorname{SL}_4\), or \(\operatorname{Sym}^3\) of the standard representation of \(\operatorname{SL}_2\).
* Two simple factors: the tensor product of the two standard representations of \(\operatorname{SL}_2\times\operatorname{SL}_2\).

The \(\operatorname{SL}_4\) representations are not self-dual. The tensor product in the second case has an invariant symmetric form, obtained by tensoring two alternating forms, and has no invariant alternating form. Properness therefore forces

\[
H_{\mathbf C}=\operatorname{Sym}^3\operatorname{SL}_{2,\mathbf C}.
\tag{3}
\]

The symmetric-cube representation is faithful, so \(H\) is a simply connected rational group of type \(A_1\). Its nonidentity rational unipotent makes it isotropic. A rational group of type \(A_1\) is split when isotropic; equivalently, the norm-one group of a quaternion division algebra has no nonidentity unipotents. Hence

\[
H\simeq\operatorname{SL}_{2,\mathbf Q},
\qquad
\mathbb V_{\mathbf Q}\simeq\operatorname{Sym}^3(\mathbf Q^2)
\tag{4}
\]

as rational representations.

There is no extra finite normalizer component. Indeed, every automorphism of \(\operatorname{SL}_{2,\mathbf C}\) is inner. After composing an element of \(N_{\operatorname{Sp}_4}(H_{\mathbf C})\) with an element of \(H_{\mathbf C}\), the resulting matrix centralizes an irreducible representation and is scalar. Both possible symplectic scalars already belong to \(H_{\mathbf C}\). Consequently

\[
N_{\operatorname{Sp}_4}(H)=H.
\tag{5}
\]

Full monodromy normalizes its identity component, so it lies in \(H(\mathbf Q)\).

## Recovering a weight-one variation

The Hodge-theoretic step is necessary: a rational symmetric-cube representation by itself would not yet provide a holomorphic map to a modular curve.

Let \(K\) be the generic Hodge group. The connected algebraic monodromy group is normal in the derived generic Mumford–Tate group, and hence normal in \(K\). This is [André, §5, Theorem 1, printed p. 10](https://www.numdam.org/article/CM_1992__82_1_1_0.pdf); his §4 treats the generic group and explains why polarizable pure variations satisfy the needed fixed-part hypothesis. Since \(K\) preserves the polarization, (5) gives

\[
H\subseteq K\subseteq N_{\operatorname{Sp}_4}(H)=H.
\]

Thus \(K=H\). Generic Hodge tensors remain Hodge at special points, so every fiber's Hodge circle also lies in \(H_{\mathbf R}\).

Write \(S_m=\operatorname{Sym}^m(\mathbf Q^2)\). The rational representation identities

\[
\bigwedge\nolimits^2 S_3=S_4\oplus S_0,
\qquad
S_3\otimes S_4=S_7\oplus S_5\oplus S_3\oplus S_1
\]

show that \(\mathbb V_{\mathbf Q}\otimes\bigwedge^2\mathbb V_{\mathbf Q}\) contains a unique standard rank-two summand \(\mathbb W_0\). Its rational \(H\)-equivariant projector is flat because full monodromy lies in \(H\). It commutes with the Hodge circle and with the scalar weight action, so it is a Hodge projector. Therefore \(\mathbb W_0\) is a rational subvariation of weight nine.

The Hodge-circle weights on the standard representation are \(a,-a\); on its symmetric cube they are \(3a,a,-a,-3a\). The Hodge numbers of \(\mathbb V\) force \(|a|=1\). Thus \(\mathbb W_0\) has Hodge types \((5,4)\) and \((4,5)\), and

\[
\mathbb W=\mathbb W_0(4)
\]

is a polarized weight-one variation of type \((1,0),(0,1)\). Comparing the Hodge circle and total weight gives the isomorphism of rational variations

\[
\mathbb V_{\mathbf Q}\simeq\operatorname{Sym}^3\mathbb W_{\mathbf Q}.
\tag{6}
\]

Holomorphicity follows from the tensor-subvariation construction. Equivalently, \(F^1\mathbb W\) is recovered holomorphically from \(F^3\mathbb V\) by the inverse of the Veronese embedding.

Intersect \(\mathbb W_{0,\mathbf Q}\) with the integral tensor local system \(\mathbb V_{\mathbf Z}\otimes\bigwedge^2\mathbb V_{\mathbf Z}\), and then apply the Tate twist. This gives a monodromy-stable rank-two lattice \(\mathbb W_{\mathbf Z}\). Restricting a tensor polarization and rescaling gives an integral alternating polarization; in rank two it can be normalized to be principal. In a symplectic basis, its monodromy image is therefore

\[
\Gamma\subset\operatorname{SL}_2(\mathbf Z).
\]

The original lattice \(\mathbb V_{\mathbf Z}\) need not equal \(\operatorname{Sym}^3\mathbb W_{\mathbf Z}\). That discrepancy is handled below.

The weight-one period map is nonconstant. Otherwise its monodromy would lie in a compact point stabilizer in \(\operatorname{SL}_2(\mathbf R)\), whose intersection with \(\operatorname{SL}_2(\mathbf Z)\) is finite. This contradicts the infinite-order unipotent monodromy.

## A modular map over a possibly degenerating base

Put \(\Gamma_3=\Gamma(3)\), and take the connected finite étale Galois cover \(U'\to U\) associated to reduction of \(\Gamma\) modulo three. Its degree is

\[
a=[\Gamma:\Gamma\cap\Gamma_3]\le24.
\]

The integral weight-one variation gives a nonconstant holomorphic period map

\[
f:U'\longrightarrow Y(3)=\Gamma_3\backslash\mathfrak H.
\]

Here \(\Gamma_3\) does not contain \(-I\), its index in \(\operatorname{SL}_2(\mathbf Z)\) is \(24\), and \(Y(3)\) is a projective line with four cusps, each of width three. These facts follow from the modular-curve genus formula and the principal-congruence calculation in [Milne, *Modular Functions and Modular Forms*, §2, Theorem 2.22 and the subsequent calculation of \(\Gamma(N)\)](https://www.jmilne.org/math/CourseNotes/MF.pdf).

Let \(\bar C'\) be the smooth compactification and \(S'=\bar C'\setminus U'\). Big Picard excludes an essential singularity of \(f\) at any point of \(S'\), because its image omits the four cusps. Hence \(f\) extends to a nonconstant holomorphic, and therefore algebraic, map

\[
\bar f:\bar C'\longrightarrow\mathbf P^1
\]

of some positive degree \(\delta\). This direct curve argument avoids needing an additional algebraicity theorem for period maps.

Set \(k'=2g(\bar C')-2+|S'|\). Since \(U'\to U\) is étale,

\[
k'=ak.
\tag{7}
\]

If \(D\subset\mathbf P^1\) is the set of four cusps, then \(\bar f^{-1}(D)\subseteq S'\). Riemann–Hurwitz gives

\[
k'-2\delta
=
R_{\mathrm{off}\ D}
+
|S'|-|\bar f^{-1}(D)|
\ge0.
\tag{8}
\]

Thus \(k>0\) and \(2\delta\le ak\). Extra punctures that map to the interior of the modular curve only strengthen the nonnegative term in (8).

The induced image of \(\pi_1(U')\) in \(\pi_1(Y(3))=\Gamma_3\) is \(\Gamma\cap\Gamma_3\). Removing the branch values of \(\bar f\), the cusps and the images of \(S'\) gives a connected finite étale covering of degree \(\delta\). Filling the extra punctures surjects on fundamental groups, so

\[
j=[\Gamma_3:\Gamma\cap\Gamma_3]\le\delta.
\]

Index multiplication now gives

\[
[\operatorname{SL}_2(\mathbf Z):\Gamma]
=
\frac{24j}{a}
\le\frac{24\delta}{a}
\le12k.
\tag{9}
\]

No compactness assumption on the moduli of the base curve enters this estimate.

## Bounding each peripheral width

Fix a primitive peripheral loop whose rank-four monodromy is maximally unipotent. Its rank-two monodromy \(u\) is unipotent: if its eigenvalues are \(\lambda,\lambda^{-1}\), the symmetric cube has eigenvalues \(\lambda^3,\lambda,\lambda^{-1},\lambda^{-3}\), forcing \(\lambda=1\). It is nonidentity and is integrally conjugate to

\[
U_n=
\begin{pmatrix}
1&n\\
0&1
\end{pmatrix},
\qquad n\ne0.
\]

Let \(e\) be its order modulo three. Then \(e\in\{1,3\}\). There are \(a/e\) points of \(\bar C'\) over the chosen puncture, with ramification index \(e\). The period map takes each to a cusp, with local degree \(e|n|/3\): a primitive cusp generator for \(\Gamma_3\) has width three.

The total local degree contributed by these lifts is therefore \(a|n|/3\). The sum of degrees of the four cusp fibers is \(4\delta\), so

\[
\frac{a|n|}{3}\le4\delta,
\qquad
|n|\le\frac{12\delta}{a}\le6k.
\tag{10}
\]

This uses holomorphicity of the actual weight-one period map, not merely a representation of the punctured-curve fundamental group.

## Returning to the original integral lattice

There are only finitely many subgroups of index at most \(12k\) in the finitely generated group \(\operatorname{SL}_2(\mathbf Z)\). For each such subgroup \(\Gamma\), let

\[
L_0=\operatorname{Sym}^3\mathbf Z^2,
\qquad
R_\Gamma=\mathbf Z[\operatorname{Sym}^3\Gamma]
\subseteq\operatorname{End}_{\mathbf Z}(L_0).
\]

Finite-index subgroups are Zariski dense in \(\operatorname{SL}_2\), and the symmetric cube is absolutely irreducible. Therefore \(R_\Gamma\) has full rank in \(\operatorname{End}_{\mathbf Z}(L_0)\). Choose a positive integer \(M_\Gamma\) such that

\[
M_\Gamma\operatorname{End}_{\mathbf Z}(L_0)\subseteq R_\Gamma.
\]

Let \(M(k)\) be a common multiple of these finitely many integers. The elementary lattice argument in [the integral-period note](period-integrality.md#a-regular-unipotent-element-controls-the-lattice) applies to every \(\Gamma\)-invariant rational lattice \(L\): after rational homothety,

\[
M_\Gamma L_0\subseteq L\subseteq L_0.
\tag{11}
\]

For completeness, normalize \(L\subseteq L_0\) so that its coordinates generate the unit ideal. Matrix units then give \(\operatorname{End}_{\mathbf Z}(L_0)L=L_0\), and multiplication by \(M_\Gamma\) proves (11). This is a statement about all invariant lattices, with no assumed bound on their original mutual indices.

For \(A=T-I\), the rank-one image \(A^3L_0\) is generated by \(\mu_0v_0\), with \(v_0\) primitive in \(L_0\). From (11),

\[
M_\Gamma A^3L_0\subseteq A^3L
\subseteq\mu(T|_L)L_0.
\]

Consequently

\[
\mu(T|_L)\mid M_\Gamma\mu_0.
\tag{12}
\]

In the usual monomial basis of \(L_0\), the cube \((\operatorname{Sym}^3U_n-I)^3\) has one nonzero entry, equal to \(6n^3\). Conjugation by \(\operatorname{SL}_2(\mathbf Z)\) preserves \(L_0\), so (10) gives

\[
\mu_0=6|n|^3\le1296k^3.
\]

Taking \(L\) to be the original lattice \(\mathbb V_{\mathbf Z}\), (12) proves the qualitative uniform bound, with one possible choice

\[
\boxed{C(k)=1296\,M(k)\,k^3.}
\tag{13}
\]

No numerical estimate for \(M(k)\) is needed for this conclusion.

## Consequence and limit

Consider rank-four polarized integral variations of the stated Calabi–Yau type with bounded \((g,s)\), allowing their pointed base curves to degenerate arbitrarily. If their primitive maximally unipotent peripheral invariants \(\mu(T)\) are unbounded, the proper-monodromy case cannot occur along an unbounded subsequence. After discarding bounded values, their connected algebraic monodromy must be the full \(\operatorname{Sp}_4\).

This strengthens the base-degeneration restriction in [the integral-period note](period-integrality.md). It neither constructs a Calabi–Yau realization of the period data nor identifies \(\mu(T)\) with a polarization degree on an arbitrary Calabi–Yau threefold. The remaining period direction is the Zariski-dense \(\operatorname{Sp}_4\) case over degenerating bases.
