# Projection of the elliptic Serre bundle

Date: 2026-10-25. Status: an exact global algebra-module presentation and a Gauss-map dichotomy for the actual degree-two elliptic source curve. These deductions await independent review. Neither a primitive-volume bound nor a fibration is obtained.

Continuation: [elliptic trace and linkage](general-elliptic-trace-linkage.md) identifies the line-character annihilator with \(\mathcal O_{\mathbf P^1}(-4)\). In the nonisotropic-norm branch it gives actual Cohen–Macaulay residual curves and their linkage at the four elliptic branch points; the isotropic branch has a generically nonreduced line component. The residual discriminant degree remains \(4a-8\), so no volume bound follows.

## Actual source data

Retain the all-elliptic residual setting of [degree-two source selection](general-degree-two-source-selection.md). Thus \(X\) is a smooth strict projective Calabi–Yau threefold of Picard number one, \(H\) is numerically primitive, ample and globally generated, and

\[
d=H^3=2a,\qquad
c=c_2(X)H,\qquad
s=h^0(X,H)=\frac d6+\frac c{12}.
\tag{1}
\]

The complete \(H\)-map has degree two and factors through the symplectic quotient \(Y=X/\langle\sigma\rangle\). Its projective image

\[
V=\varphi_H(X)\subset\mathbb P^{s-1}
\]

is not being assumed normal. The normal quotient \(Y\) is its normalization.

The actual source curve \(\Gamma\subset X\) has

\[
H\cdot\Gamma=2,\qquad p_a(\Gamma)=1,\qquad
\omega_\Gamma=\mathcal O_\Gamma.
\tag{2}
\]

It is lci and maps finitely and flatly with degree two to the line \(\ell=\varphi_H(\Gamma)\). The preceding note establishes the surjective restriction of section rings and an actual rank-two vector bundle

\[
\begin{gathered}
0\longrightarrow\mathcal O_X\longrightarrow\mathcal E
\longrightarrow\mathcal I_\Gamma\longrightarrow0,\\
\det\mathcal E=\mathcal O_X,\qquad Hc_2(\mathcal E)=2,\qquad
h^0(\mathcal E)=1,\\
H^1(X,\mathcal E(nH))=H^2(X,\mathcal E(nH))=0
\quad(n\in\mathbb Z).
\end{gathered}
\tag{3}
\]

The actual double-pullback construction makes \(\Gamma\) invariant under \(\sigma\). Its horizontal component is generically outside the fixed locus: the central rational curve cannot dominate an elliptic fixed center. Thus, in the smooth case, \(\sigma|_\Gamma\) is the deck involution of the degree-two pencil, rather than a pointwise stabilizer of \(\Gamma\).

The projection calculation below allows singular or nonreduced \(\Gamma\). The Gauss-map conclusion is stated for smooth \(\Gamma\), the residual case in which semistability of its degree-zero normal bundle blocks every supported-thickening section.

## The exact finite-projection splitting

Choose a general four-dimensional subspace of \(H^0(X,H)\). It defines a finite flat morphism

\[
\pi:X\longrightarrow\mathbb P^3,\qquad \pi^*\mathcal O(1)=H,
\]

of degree \(d\). The projection restricts to an isomorphism from \(\ell\) onto a line \(\ell_0\subset\mathbb P^3\). Write

\[
\mathcal A=\pi_*\mathcal O_X,\qquad
\mathcal B=\pi_*\mathcal E.
\]

Both are vector bundles on \(\mathbb P^3\), of ranks \(d\) and \(2d\). Their intermediate cohomology vanishes in every twist. Horrocks' splitting criterion therefore applies; a precise statement is [Yau–Ye, Theorem 1.2](https://msp.org/pjm/2013/266-2/pjm-v266-n2-s.pdf).

**Proposition.** The splittings are

\[
\begin{aligned}
\mathcal A={}&
\mathcal O
\oplus\mathcal O(-1)^{s-4}
\oplus\mathcal O(-2)^{d-2s+6}
\oplus\mathcal O(-3)^{s-4}
\oplus\mathcal O(-4),\\
\mathcal B={}&
\mathcal O
\oplus\mathcal O(-1)^{2s-6}
\oplus\mathcal O(-2)^{2d-4s+10}
\oplus\mathcal O(-3)^{2s-6}
\oplus\mathcal O(-4).
\end{aligned}
\tag{4}
\]

**Proof.** Finite duality, \(\omega_\pi=\mathcal O_X(4H)\), and \(\mathcal E^\vee=\mathcal E\) give

\[
\mathcal A^\vee=\mathcal A(4),\qquad
\mathcal B^\vee=\mathcal B(4).
\tag{5}
\]

Both bundles have no sections after twisting by \(-1\), so (5) confines their summands to twists \(0,-1,-2,-3,-4\), with symmetric multiplicities. Each has one trivial summand.

For \(n>0\), the extension (3), its cohomology vanishings and \(\chi(\mathcal O_\Gamma(nH))=2n\) give

\[
h^0(X,\mathcal E(nH))
=2\left(\frac d6n^3+\frac c{12}n\right)-2n.
\tag{6}
\]

In particular \(h^0(\mathcal B(1))=2s-2\). Subtract the four sections contributed by its trivial summand to obtain \(2s-6\) summands of degree \(-1\). Duality gives the same number in degree \(-3\), and the rank gives the middle multiplicity. The calculation for \(\mathcal A\) is identical, starting with \(h^0(\mathcal A(1))=s\). \(\square\)

These multiplicities admit arbitrarily large numerical values of \(d\) in the residual section range. Their nonnegativity supplies no upper volume bound.

## A fixed quotient inside an algebra-linear complex

The splitting (4) is only a splitting of vector bundles on \(\mathbb P^3\). The finite cover retains more structure: \(\mathcal A\) is an algebra, and \(\mathcal B\) is a locally free rank-two module over that algebra.

Compose the quotient \(\mathcal E\to\mathcal I_\Gamma\) with \(\mathcal I_\Gamma\hookrightarrow\mathcal O_X\). Finite pushforward gives an exact complex of \(\mathcal A\)-modules

\[
\boxed{
0\longrightarrow\mathcal A
\longrightarrow\mathcal B
\longrightarrow\mathcal A
\longrightarrow\mathcal D
\longrightarrow0,
}
\qquad
\mathcal D=\pi_*\mathcal O_\Gamma.
\tag{7}
\]

The double-pencil algebra of \(\Gamma\) gives, as an \(\mathcal O_{\mathbb P^3}\)-module,

\[
\mathcal D=i_*\mathcal O_{\ell_0}
\oplus i_*\mathcal O_{\ell_0}(-2),
\tag{8}
\]

where \(i:\ell_0\hookrightarrow\mathbb P^3\). Its algebra multiplication still remembers the quartic branch polynomial; (8) is not a decomposition into two algebras.

Let \(S=\mathbb C[x_0,x_1,x_2,x_3]\), and use the graded section modules of (7). They form an exact graded complex: the requisite restriction maps and first-cohomology vanishings were established in the preceding note. If the ideal of \(\ell_0\) is generated by two independent linear forms, the minimal \(S\)-free resolution of its last module is

\[
\boxed{
0\longrightarrow S(-2)\oplus S(-4)
\longrightarrow S(-1)^2\oplus S(-3)^2
\longrightarrow S\oplus S(-2)
\longrightarrow D\longrightarrow0.
}
\tag{9}
\]

This is the direct sum of the line's Koszul resolution and its \(-2\) twist. It has no volume-dependent rank.

Consequently all volume-dependent summands in the free \(S\)-resolution obtained from (7) cancel in contractible pairs. This is an actual simplification after forgetting multiplication. It does not produce a corresponding cancellation as modules over the section algebra of \(X\). No low-rank subalgebra, intermediate finite cover or decomposition of \(\mathcal E\) follows from (9).

## The anti-invariant quotient and the action obstruction

The accepted Ulrich eigensheaf calculation identifies

\[
\mathcal A^-=\mathcal O_{\mathbb P^3}(-2)^{\oplus a}.
\tag{10}
\]

Restriction to \(\Gamma\) gives a surjection

\[
\mathcal A^-\twoheadrightarrow i_*\mathcal O_{\ell_0}(-2).
\tag{11}
\]

After a constant change of basis, its kernel as an ordinary sheaf is exactly

\[
\boxed{
\ker(11)=
\mathcal O(-2)^{\oplus(a-1)}
\oplus\mathcal I_{\ell_0}(-2).
}
\tag{12}
\]

Thus the cover has a one-dimensional anti-invariant quotient along the line. Multiplication by the invariant algebra \(\mathcal A^+\) acts on that quotient through its restriction character

\[
\mathcal A^+\longrightarrow i_*\mathcal O_{\ell_0}.
\]

The full kernel in (12) is preserved by this action. Its displayed rank-\((a-1)\) direct summand need not be.

There is a useful generic obstruction to treating this distinction as harmless. Let \(K=\mathbb C(\mathbb P^3)\). Since \(Y\) is integral,

\[
F=\mathcal A^+\otimes K=\mathbb C(Y)
\]

is a field extension of degree \(a\) over \(K\). Moreover \(\mathcal A^-\otimes K\) is a one-dimensional vector space over \(F\). It therefore has no nonzero proper \(F\)-stable \(K\)-subspace. In particular, for \(a>1\), the quotient character along \(\ell_0\) cannot simply extend to an invariant rank-one quotient over a dense open subset of \(\mathbb P^3\).

The required algebra-compatible simplification would consequently be a substantial new geometric statement. The bounded twists and the fixed quotient (9) do not establish it.

## The image line lies in a singular locus or a Gauss fiber

Now suppose that \(\Gamma\) is smooth. Its involution is the deck involution of a double cover of \(\mathbb P^1\) branched at four points. In the degree-two section ring,

\[
R(\Gamma,H|_\Gamma)
=\mathbb C[u,v,w]/(w^2-f_4(u,v)),\qquad
\deg(u,v,w)=(1,1,2),
\tag{13}
\]

\(u,v\) are invariant and \(w\) is anti-invariant. The very ampleness of \(2H\) ensures that global anti-invariant sections supply \(w\). Thus, in a basis \(s_1,\ldots,s_a\) of \(H^0(X,2H)^-\),

\[
s_i|_\Gamma=c_iw
\tag{14}
\]

for constants \(c_i\), not all zero.

**Theorem.** For the actual complete-map image \(V\), one has the dichotomy

\[
\boxed{
\ell\subset\operatorname{Sing}(V)
\quad\text{or}\quad
\text{the Gauss map of }V\text{ is constant on }\ell.
}
\tag{15}
\]

**Proof.** The [Jacobian quadric identity](general-quasietale-geometric-selection.md#a-quadric-expressing-the-ramification) holds for every finite projection \(\pi\) defined by four sections of \(H\):

\[
\operatorname{Jac}(\pi)=2Q_\pi(s_1,\ldots,s_a).
\]

Here \(Q_\pi\) is a constant quadratic form. Restriction using (14) gives

\[
\operatorname{Jac}(\pi)|_\Gamma
=2Q_\pi(c_1,\ldots,c_a)w^2.
\tag{16}
\]

The determinant-of-jets map

\[
\bigwedge\nolimits^4H^0(X,H)
\longrightarrow H^0(X,4H)
\tag{17}
\]

has these projection Jacobians as its values on decomposable elements. The four-dimensional subspaces defining finite projections form a nonempty open subset of the Grassmannian. Their decomposable vectors span the exterior power. Hence every Plücker coordinate in (17) restricts to a constant multiple of the same section \(w^2\).

If \(\ell\) is not contained in \(\operatorname{Sing}(V)\), its general point lies in the smooth locus. The normalization \(Y\to V\) is an isomorphism there, and \(X\to Y\) is étale at a general point of \(\Gamma\). At least one restricted Plücker coordinate is therefore nonzero. Their ratios are constant by (16), so the embedded tangent \(\mathbb P^3\) of \(V\) is constant along the general point of \(\ell\). This proves (15). \(\square\)

This proof does not identify the normalized quotient with the projectively embedded image. If the line lies in its singular locus, the second alternative is not asserted.

## Relation to the existing anti-invariant contraction

Let \(b:W\to X\) be the blow-up of the fixed locus, \(p:W\to Z\) the branched double map to the smooth crepant quotient resolution, and retain

\[
L=q^*A,\qquad 2B=\sum_iD_i,\qquad N=2L-B.
\]

The established divisor \(N\) is globally generated and birational. The strict transform \(\widetilde\Gamma\) of the smooth elliptic curve meets the blow-up exceptional divisor in its four reduced fixed points. Its quotient \(C\subset Z\) satisfies

\[
L\cdot C=1,\qquad B\cdot C=2,\qquad
\boxed{N\cdot C=0.}
\tag{18}
\]

Indeed, \(p^*L=b^*H\), \(p^*B\) is the blow-up exceptional divisor, and \(\widetilde\Gamma\to C\) has degree two. Thus the residual curve belongs to the actual global anti-invariant contraction.

Equation (18) does not prove that the full exceptional fiber has a smoothing relation or that the corresponding transition can be repeated with the required ancestry. It also does not identify \(2N\) with a globally generated Plücker bundle of the ordinary Gauss map in the singular-image alternative of (15). A conductor or differential defect can intervene there.

## Positive normal degree does not produce a family

In the second alternative of (15), [Song, Theorem 1.1](https://arxiv.org/pdf/2103.11159#page=2) gives

\[
N_{\ell/V}\simeq
\mathcal O_{\mathbb P^1}(1)\oplus
\mathcal O_{\mathbb P^1}(1).
\tag{19}
\]

This is the normal sheaf \(\mathcal Hom(\mathcal I_\ell/\mathcal I_\ell^2,\mathcal O_\ell)\); the embedding need not be regular at the singular points it meets. Its four sections are first-order Hilbert directions.

They do not imply an unobstructed moving family. The image \(V\) is nonlinear: a linear threefold would make its normalization rational, contrary to the quasi-étale Calabi–Yau quotient. [Song, Theorem 1.2](https://arxiv.org/pdf/2103.11159#page=2) then says that every irreducible component through \([\ell]\) of the Hilbert scheme of lines not contained in \(\operatorname{Sing}(V)\) is nowhere reduced. In particular, the vanishing of \(H^1(N_{\ell/V})\) cannot be used as though this were a regular embedding in a smooth ambient variety.

The remaining problem has two concrete global forms: control the algebra action retained in (7)–(12), or control the singular-locus lines and the reduced supports of the obstructed Gauss-line families in (15). Neither the exact projection complex nor the canonical anti-invariant contraction supplies the required volume bound or fibration by itself.
