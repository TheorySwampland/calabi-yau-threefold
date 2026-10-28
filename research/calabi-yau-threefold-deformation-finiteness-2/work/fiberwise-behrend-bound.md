# Fiberwise Behrend constructibility and a component bound

Date: 2026-10-28. Status: general deduction from normal-cone base change, Nash transforms and Chern–Mather theory, awaiting independent review. The local deformation-count comparison is a separate question.

## Result

Let \(p:\mathcal M\to S\) be a projective morphism of finite-type complex schemes. Give each fiber \(M_s\) its actual scheme structure and its intrinsic Behrend function \(\nu_{M_s}\). Define

\[
\nu^{\mathrm{fib}}(x)=\nu_{M_{p(x)}}(x),
\qquad x\in\mathcal M(\mathbf C).
\tag{1}
\]

**Theorem.** The function \(\nu^{\mathrm{fib}}\) is algebraically constructible. Moreover, there is a finite set of integers \(\mathscr A_p\) such that

\[
\chi\!\left(U,\nu_{M_s}|_U\right)
=\chi(U,\nu_U)\in\mathscr A_p
\tag{2}
\]

for every \(s\in S(\mathbf C)\) and every union \(U\) of connected components of \(M_s\), including the empty union. In particular,

\[
\left|\chi(U,\nu_U)\right|\le B_p
\tag{3}
\]

for some integer depending only on the supplied projective family.

The union in (2) has its induced open-and-closed scheme structure, including nilpotents. No relative perfect obstruction theory, symmetric obstruction theory, or Calabi–Yau assumption is needed for this theorem. The proof gives a finite collection of integer lists whose subset sums contain \(\mathscr A_p\). It does not compute the integers effectively.

Consequently the second conditional interface in [the reducible-fiber boundary](free-cover-small-flop.md#reducible-fiber-boundary) holds for any finite collection of relative projective Simpson moduli schemes. The equality of a local generic-deformation multiplicity with the relevant sheaf count remains separate; see [the sheaf-counting note](reducible-gv-sheaf.md).

## Intrinsic formula

For a closed embedding \(M\hookrightarrow P\) in a smooth scheme, let \(C=C_{M/P}\) with projection \(\pi:C\to M\). Write \(C_j\) for its reduced irreducible components, \(m_j\) for their generic multiplicities in \(C\), and \(Z_j=\pi(C_j)\). Each \(C_j\) is a cone, so its image is closed: it is its intersection with the zero section. Set \(d_j=\dim Z_j\).

[Behrend, §1.1–§1.4, especially Proposition 1.1, Definition 1.4 and Proposition 1.12](https://arxiv.org/pdf/math/0507523), gives

\[
\mathfrak c_M=\sum_j(-1)^{d_j}m_j[Z_j],
\qquad
\nu_M=\sum_j(-1)^{d_j}m_j\operatorname{Eu}_{Z_j}.
\tag{4}
\]

For a proper integral \(Z\), let \(\mu:\widehat Z\to Z\) be its Nash transform and let \(\mathcal E\) be its rank-\(d\) Nash tangent bundle. The Chern–Mather identity is

\[
\chi(Z,\operatorname{Eu}_Z)
=\deg\!\left(c_d(\mathcal E)\cap[\widehat Z]\right).
\tag{5}
\]

The image supports \(Z_j\) in (4) may coincide; they are retained with their separate normal-cone multiplicities. Neither \(M\) nor its normal cone is assumed reduced.

The finite family \(\{z^2=t\}\to\mathbf A^1_t\) illustrates the need for (1). Its total space is smooth of dimension one, with Behrend function \(-1\). Each general fiber consists of two reduced points of weight \(1\), while the central fiber \(\operatorname{Spec}\mathbf C[z]/(z^2)\) has weight \(2\). Even multiplying the total-space function by the base-dimension sign does not recover the central weight.

## Base change for a normal cone

The first lemma controls all powers of an ideal on one open subset of the base.

**Lemma.** Let \(W\to T\) be a finite-type morphism with \(T\) integral and noetherian, and let \(K\hookrightarrow W\) be a closed immersion. After replacing \(T\) by a nonempty open subset, formation of \(C_{K/W}\) commutes with every base change on \(T\).

**Proof.** The normal cone is of finite type over \(T\). Apply [generic flatness, Stacks Project, Tag 0529](https://stacks.math.columbia.edu/tag/0529), to make it flat over \(T\). Locally write the immersion as an ideal \(I\subset A\), with base ring \(R\). Flatness of

\[
\operatorname{gr}_I A=\bigoplus_{n\ge0}I^n/I^{n+1}
\tag{6}
\]

over \(R\) makes each graded summand \(R\)-flat. The finite filtration of \(A/I^n\) by these summands therefore makes \(A/I^n\) flat for every \(n\ge1\), on this same open subset.

For any \(R\)-algebra \(R'\), the sequence

\[
0\longrightarrow I^n\longrightarrow A\longrightarrow A/I^n\longrightarrow0
\tag{7}
\]

stays exact after tensoring with \(R'\). Its first term identifies with \((IA')^n\), where \(A'=A\otimes_RR'\). Applying the same argument to successive powers gives

\[
\operatorname{gr}_I A\otimes_RR'
\simeq\operatorname{gr}_{IA'}A'.
\tag{8}
\]

These identifications glue. ∎

Applying the lemma by noetherian induction gives a finite stratification of any finite-type reduced base on which the relevant cone commutes with fiber formation. On each lower-dimensional stratum the immersion and its normal cone are formed anew after restriction. This avoids assuming that the cone of the original total family already has the correct fibers on the discarded locus.

## A finite normal-cone presentation

Replace \(S\) by \(S_{\mathrm{red}}\), which leaves the complex fibers unchanged. Work over an integral locally closed piece of \(S\), with a relative embedding

\[
\mathcal M\hookrightarrow\mathbf P^N_S.
\tag{9}
\]

The preceding lemma makes the normal cone \(\mathcal C\) commute with every fiber. After a finite extension of the generic field, its reduced geometric generic components are defined individually. Normalize the base in that extension and shrink: in characteristic zero this gives a finite étale surjective cover of a nonempty open subset. Such covers are used only to label the components. Their complex fibers are copies of the original \(M_s\).

After further shrinking this cover, there are reduced cone families \(\mathcal C_1,\ldots,\mathcal C_r\), positive integers \(m_j\), and reduced image families \(\mathcal Z_j\subset\mathcal M\) such that, for every point \(t\) of the new base,

\[
\begin{aligned}
\mathcal C_{j,t}&\text{ are precisely the reduced irreducible components of }C_{M_t/\mathbf P^N_t},\\
[C_{M_t/\mathbf P^N_t}]&=\sum_{j=1}^r m_j[\mathcal C_{j,t}],\\
\pi(\mathcal C_{j,t})&=\mathcal Z_{j,t},
\end{aligned}
\tag{10}
\]

and each \(\mathcal Z_j\to T\) is projective and flat with geometrically integral fibers of a fixed dimension \(d_j\).

Here are the details behind the generic shrinking in this assertion.

* The closures of the geometric generic cone components are invariant under scalar multiplication, hence are closed cone families. After shrinking they exhaust the cone, have geometrically integral fibers, and have distinct generic points in every fiber. The needed generic spreading of geometric irreducibility is [Stacks Project, §37.27](https://stacks.math.columbia.edu/tag/0553); geometric reducedness is spread at the same time in characteristic zero.
* Multiplicities are retained by the nilpotent structure. Let \(J\) be the nilradical of \(\mathcal C\). Its finite filtration \(J^a/J^{a+1}\), including \(a=0\), consists of coherent modules on \(\mathcal C_{\mathrm{red}}\). Make these modules and the associated quotient sequences base-flat, and make \((\mathcal C_{\mathrm{red}})_t\) reduced. On a dense open part of each component, the modules are locally free of fixed ranks. Shrink the base so those open parts remain dense in every component fiber. At the generic point of \(\mathcal C_{j,t}\), the sum of these ranks is the fixed length \(m_j\). Thus (10) keeps the scheme multiplicity, rather than just the reduced support.
* Each cone component has a nonnegative grading. Its reduced image \(\mathcal Z_j\) is given by its degree-zero algebra; adjoining the zero section shows that the projection is surjective. Taking the degree-zero part commutes with base change, so the image equality in (10) is preserved. Generic flatness and geometric integrality then give the stated properties of \(\mathcal Z_j\).

All the shrinking operations concern finitely many schemes and coherent sheaves. A good open subset upstairs can be made the whole inverse image of an open subset downstairs by removing the finite image of its complement. Noetherian induction on the remaining closed subset gives finitely many base strata, each with a finite étale cover carrying data (10). Smooth connected strata and covers may be used by further finite refinement.

Consequently, on each of these finitely many presentations, every fiber has the intrinsic formula

\[
\nu_{M_t}=\sum_{j=1}^r(-1)^{d_j}m_j\operatorname{Eu}_{\mathcal Z_{j,t}}.
\tag{11}
\]

## Relative Nash transform and constant degree

For each \(\mathcal Z_j\to T\), take the closure of the relative Gauss map from its relative smooth locus in

\[
\operatorname{Gr}_{d_j}\!\left(T_{\mathbf P^N_T/T}|_{\mathcal Z_j}\right).
\tag{12}
\]

Write this closure as \(\widehat{\mathcal Z}_j\), with tautological tangent bundle \(\mathcal E_j\). Its geometric generic fiber is the Nash transform of \(\mathcal Z_{j,\bar\eta}\). Shrink again so that \(\widehat{\mathcal Z}_j\to T\) is flat with geometrically integral fibers of dimension \(d_j\).

For every remaining \(t\), the fiber \(\widehat{\mathcal Z}_{j,t}\) is then exactly the Nash transform of \(\mathcal Z_{j,t}\). Indeed it is integral, contains the nonempty open Gauss graph of the smooth locus of \(\mathcal Z_{j,t}\), and is closed in the Grassmannian. That open graph is dense, so its closure is the whole fiber. Thus this construction does not presume that arbitrary Nash transforms commute with an arbitrary specialization.

The integers

\[
a_j=
\deg\!\left(c_{d_j}(\mathcal E_{j,t})
\cap[\widehat{\mathcal Z}_{j,t}]\right)
=\chi(\mathcal Z_{j,t},\operatorname{Eu}_{\mathcal Z_{j,t}})
\tag{13}
\]

are constant on a connected presentation base.

For completeness, the Chern-degree fact used here applies to any projective flat family of pure dimension \(d\), with fixed vector bundles and a homogeneous Chern polynomial of degree \(d\). Pass to the corresponding flag bundles and multiply by the usual tautological monomial whose pushforward along the flag bundle is one. The degree becomes an intersection number of line bundles on a projective flat family. Such intersection numbers are coefficients of multivariate Euler-characteristic polynomials and are locally constant. The underlying Euler-characteristic assertion is [Stacks Project, Lemma 36.32.2, Tag 0B9T](https://stacks.math.columbia.edu/tag/0B9T). This argument permits singular and nonreduced fibers.

## An arbitrary union is a subset sum

Fix one presentation (10)–(13), a fiber \(M_t\), and an open-and-closed subscheme \(U\subset M_t\). Since \(\mathcal Z_{j,t}\) is irreducible, it is either contained in \(U\) or disjoint from it. Equations (11)–(13) therefore give

\[
\chi(U,\nu_{M_t}|_U)
=\sum_{j\in J(U,t)}(-1)^{d_j}m_j a_j,
\quad
J(U,t)=\{j:\mathcal Z_{j,t}\subset U\}.
\tag{14}
\]

In particular,

\[
\left|\chi(U,\nu_{M_t}|_U)\right|
\le\sum_{j=1}^r m_j|a_j|.
\tag{15}
\]

The open immersion \(U\hookrightarrow M_t\) is étale, so its intrinsic Behrend function is the restriction used in (14). Take all subset sums of the finite list \(\bigl((-1)^{d_j}m_ja_j\bigr)_{j=1}^r\), and then take the union of these sets over the finitely many presentations. This is a finite set \(\mathscr A_p\) satisfying (2). Taking the maximum of the right side of (15) proves (3).

No compatibility condition on the chosen unions as \(t\) varies is required. There is also no need to construct a relative connected-component space: irreducibility of each distinguished support already gives the necessary all-or-nothing containment. A finite cover of a base stratum introduces no degree factor in (15), because a complex point of that cover has the same fiber scheme as its image downstairs.

The same formula with \(U=M_t\) shows directly that \(s\mapsto\chi(M_s,\nu_{M_s})\) is a constructible function on \(S\).

## Pointwise fiber constructibility

The stronger assertion about (1) follows by applying the normal-cone argument once more, with a moving point as parameter. This proof is independent of constructibility of a total-space Behrend function.

Consider one relative Nash presentation \(\mu:\widehat{\mathcal Z}\to\mathcal Z\) over \(T\), with integral fiber dimension \(d\) and Nash tangent bundle \(\mathcal E\). Put \(B=\mathcal Z\), and form

\[
W=\widehat{\mathcal Z}\times_T B,
\qquad
K=\Gamma_\mu\hookrightarrow W.
\tag{16}
\]

The graph is closed. For \(x\in B\), lying over \(t\in T\), its fiber immersion is

\[
K_x=\mu_t^{-1}(x)\hookrightarrow
W_x=\widehat{\mathcal Z}_t.
\tag{17}
\]

Stratify \(B\) and apply the normal-cone base-change lemma on each stratum to (16). Form the projective completion

\[
\overline{\mathcal D}
=\mathbf P\!\left(C_{K/W}\oplus\mathbf1\right),
\qquad
\xi=c_1\bigl(\mathcal O_{\overline{\mathcal D}}(1)\bigr).
\tag{18}
\]

This is projective over \(B\), since \(K\to B\) is the projective Nash morphism. Refine the stratification to make it flat. Its fiber over \(x\) is the projective completion of the actual normal cone of (17), and has pure dimension \(d\). Pull \(\mathcal E\) back through \(K\) to \(\overline{\mathcal D}\).

The algebraic local Euler-obstruction formula in [Behrend, §1.2, equation (3)](https://arxiv.org/pdf/math/0507523), together with the projective-cone formula for the Segre class, yields

\[
\begin{aligned}
\operatorname{Eu}_{\mathcal Z_t}(x)
&=\int_{\mu_t^{-1}(x)}
c(\mathcal E_t)\cap
s\!\left(\mu_t^{-1}(x),\widehat{\mathcal Z}_t\right)\\
&=\sum_{i=0}^d
\deg\!\left(c_{d-i}(\mathcal E)\,\xi^i
\cap[\overline{\mathcal D}_x]\right).
\end{aligned}
\tag{19}
\]

Each summand is constant on a connected stratum by the Chern-degree fact above. Thus \(x\mapsto\operatorname{Eu}_{\mathcal Z_{p(x)}}(x)\) is algebraically constructible on \(\mathcal Z\). Extend it by zero outside \(\mathcal Z\), and use the finite sum (11) to obtain constructibility of \(\nu^{\mathrm{fib}}\) on each covered base stratum.

Finally descend through the finite covers. Values upstairs agree at all points over the same point of \(\mathcal M\), because the corresponding complex fiber schemes agree. Each downstairs level set is therefore the image of the corresponding constructible level set upstairs. Chevalley's theorem makes it constructible. There are finitely many presentations and finitely many values, proving the first assertion of the theorem.

## Application to the Simpson interface

Let \(\mathcal Y\to S\) be a supplied finite-type smooth projective family with a relative ample line bundle \(H\), and let \(D\) be a fixed positive integer. For every \(1\le e\le D\), take the relative projective Simpson scheme

\[
\mathcal M_e=M_H(\mathcal Y/S,em+1).
\tag{20}
\]

For pure one-dimensional sheaves of Euler characteristic one, semistability equals stability; the polarization-independent criterion is proved in [the sheaf-counting note](reducible-gv-sheaf.md#polarization-independence-at-euler-characteristic-one). Formation of the relative moduli space gives the fiber's usual Simpson scheme, with its full scheme structure.

Apply (3) to the finite disjoint union of the projective families (20). There is one constant \(B(\mathcal Y,H,D)\) such that

\[
\left|\chi(U,\nu_U)\right|
\le B(\mathcal Y,H,D)
\tag{21}
\]

for every union of connected components \(U\) of every fiber of every \(\mathcal M_e\). In particular (21) applies to every exceptional-support piece with its inherited open-and-closed structure, whenever that piece has been established geometrically.

This proves the required uniformity of intrinsic sheaf weights within the given bounded polarized source family and bounded range of degrees. It does not identify those weights with the generic-deformation numbers \(n^{\mathrm{def}}_\beta\), bound the input degree range \(D\), or produce a bounded source family from an arbitrary Calabi–Yau threefold. Those are independent geometric inputs to the deformation-finiteness problem.
