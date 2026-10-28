# Nonnegative cone deformation and a persistent Calabi–Yau divisor

Author: Lacia. Date: 2026-10-28. Status: a general analytic and formal extraction argument, with an application to the frozen Tonoli example; new deductions await independent review.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(H\) be an ample line bundle, and let

\[
C=\operatorname{Spec}R(X,H),\qquad
R(X,H)=\bigoplus_{m\geq0}H^0(X,mH)
\]

be its isolated full section cone. Assume

\[
(T^1_C)_k=0\qquad(k<0).
\tag{1}
\]

Then every sufficiently small analytic deformation of the cone germ has a section through the original vertex and, over that section, a proper weighted extraction with a smooth Cartier exceptional divisor \(E\). Fiberwise, \(E\) is a polarized deformation of \(X\) and

\[
K_E=0,\qquad N_{E/\widetilde C}\simeq-H_E.
\tag{2}
\]

For every normal \(\mathbf Q\)-Gorenstein fiber, this divisor has discrepancy exactly \(-1\). In particular, **no arbitrary deformation of the cone germ has a klt general fiber, and the cone is not smoothable**. The conclusion is not restricted to strictly negative-weight deformations.

The extraction is constructed over an analytic semiuniversal base and remains valid after formal classifying maps. Thus it also gives the corresponding obstruction for formal deformations over complete Noetherian local bases, including formal one-parameter smoothings.

Applied to the retained [Tonoli cone](primitive-tonoli-canonical-test.md), this proves nonsmoothability and absence of any local deformation to a klt germ for its actual primitive full section ring. The frozen note is left unchanged: its earlier mixed-weight question is resolved here by an additional argument, rather than by reinterpreting negative rigidity alone.

There is also an elementary nonsmoothing check specific to Tonoli. Its full ring has seven generators of weight one and three of weight two, with exactly sixteen minimal cubic and six minimal quartic relations. Every nonnegative-weight perturbation of those equations retains zero ordinary linear part. The resulting section has embedding dimension ten in every nearby four-dimensional fiber.

## Analytic equivariant source

Two distinct source statements are needed.

Pinkham, [*Deformations of algebraic varieties with \(G_m\) action*, Astérisque 20 (1974), Proposition 2.3, printed p. 17](https://www.numdam.org/item/AST_1974__20__1_0.pdf), constructs a compatible **formal** equivariant versal deformation. That statement alone does not establish convergence of mixed-weight equations.

For convergence use Hauser, [*La construction de la déformation semi-universelle d'un germe de variété analytique complexe*, Ann. Sci. É.N.S. 18 (1985), II.6, Theorem 5(c), printed p. 25](https://www.numdam.org/item/10.24033/asens.1483.pdf#page=26). It gives an analytic equivariant semiuniversal deformation of an isolated analytic singularity with a \(\mathbf C^*\)-action. His II.4, Remark 2, printed p. 20, gives the compatible homogeneous equations in an ambient product with the original variables; the remark after II.5, Theorem 4, printed p. 23, gives the invariant base equations.

Thus the analytic family used below is versal for arbitrary analytic deformations. The classifying map of such a deformation need not be equivariant. No assumption that the supplied deformation already carries a torus action is made.

## Weight convention

Choose a minimal homogeneous presentation

\[
R=\mathbf C[z_1,\ldots,z_N]/(f_1,\ldots,f_q),
\qquad \deg z_i=w_i>0,\qquad \deg f_\alpha=d_\alpha>0.
\tag{3}
\]

A cotangent class of degree \(k\) has a dual base coordinate of weight \(-k\). By (1), the coordinates of a minimal equivariant semiuniversal base \(S\) can therefore be chosen as

\[
u_1,\ldots,u_r,\quad t_1,\ldots,t_\ell,
\qquad
\operatorname{wt}(u_i)=0,\quad
\operatorname{wt}(t_j)=-a_j<0.
\tag{4}
\]

Use the analytic family

\[
F_\alpha(z,u,t)=0
\tag{5}
\]

given by the preceding source, with \(F_\alpha\) of total weight \(d_\alpha\). Equivariant lifts of the original ideal generators generate the deformation ideal by Nakayama's lemma and can be chosen with these weights. The base can be embedded equivariantly in its tangent space using homogeneous lifts of a cotangent basis, so it has invariant analytic equations in the coordinates (4).

Every monomial in (5) satisfies

\[
\sum_iw_i m_i=d_\alpha+\sum_ja_j\beta_j
\geq d_\alpha.
\tag{6}
\]

Here \(z^m t^\beta\) is that monomial and its coefficient may be analytic in the zero-weight variables \(u\). Consequently \(F_\alpha(0,u,t)=0\), giving a section \(p:S\to\mathcal C\).

Let \(S_0\subset S\) be the locus \(t=0\). The projection

\[
r:S\longrightarrow S_0,\qquad (u,t)\longmapsto(u,0)
\tag{7}
\]

is defined. A weight-zero base equation involves only \(u\); every negative-weight equation vanishes after setting \(t=0\). More generally,

\[
\rho:S\times\mathbf A^1_\lambda\longrightarrow S,
\qquad
(u,t,\lambda)\longmapsto
(u,\lambda^{a_1}t_1,\ldots,\lambda^{a_\ell}t_\ell)
\tag{8}
\]

is a well-defined holomorphic map near \(\lambda=0\). The invariant base equations are preserved by this substitution. Unlike an inverse action requiring a nonzero scaling parameter, (8) is defined at zero because each \(a_j\) is positive.

## The zero-weight projective family

The equations

\[
F_\alpha^0(z,u)=F_\alpha(z,u,0)
\]

are finite homogeneous polynomials in \(z\), with analytic coefficients in \(u\). They give a graded flat cone family over \(S_0\). One can pass from flatness near the vertex to the whole graded cone by the positive contraction in the \(z\)-coordinates. Its relative projectivization is a proper flat family

\[
\mathcal X_0\longrightarrow S_0
\tag{9}
\]

with central fiber \(X\).

The full-ring hypothesis matters here. The punctured central cone is the ordinary \(\mathbf G_m\)-bundle of \(H^{-1}\), with free action. For example, sufficiently large consecutive powers \(mH,(m+1)H\) are globally generated; local nonvanishing sections of both give an invertible homogeneous element of degree one and trivialize this bundle. There is no residual finite stabilizer on the punctured full cone.

Consequently \(X\) lies in the free-action locus of the weighted projective quotient determined by (3), and its \(\mathcal O(1)\) is the actual line bundle \(H\). The complement of this locus is closed. Properness in (9) allows the base to be shrunk so that all nearby fibers still lie in the free-action locus. Their \(\mathcal O(1)=H_u\) is therefore an ample line bundle.

Smoothness and connectedness also persist after shrinking. Strictness follows from upper semicontinuity of \(h^1(\mathcal O)\) and \(h^2(\mathcal O)\). The Euler characteristic of the structure sheaf is zero, so \(h^3(\mathcal O)=1\). Cohomology and base change for the relative dualizing line bundle, followed by its evaluation map, then gives

\[
K_{X_u}\simeq\mathcal O_{X_u}.
\tag{10}
\]

The needed \(H^1(\omega)\) vanishes by Serre duality and strictness, so the relative canonical section also lifts over nonreduced bases. The evaluation map is an isomorphism on the central fiber; properness excludes a zero or cokernel on all sufficiently nearby fibers. This verifies the required Calabi–Yau property of the exceptional projective family, rather than assuming that every abstract homogeneous leading ideal has that property.

## Flat weighted extraction

Pull the semiuniversal family back along (8). Before taking the weighted quotient, its equations are

\[
F_\alpha(z,u,\lambda^{a_j}t_j)=0.
\tag{11}
\]

This is a flat family over \(S\times\mathbf A^1_\lambda\). In particular, \(\lambda\) is a nonzerodivisor, and remains one after every base change from \(S\).

Homogeneity gives the exact identity

\[
F_\alpha(\lambda^{w_i}z_i,u,t)
=\lambda^{d_\alpha}
F_\alpha(z,u,\lambda^{a_j}t_j).
\tag{12}
\]

For \(\lambda\ne0\), the substitution \(y_i=\lambda^{w_i}z_i\) therefore identifies the family (11) with the original one, together with the nonzero scaling parameter.

On \(z\ne0\), take the quotient by

\[
\mu\cdot(z_i,\lambda)
=(\mu^{w_i}z_i,\mu^{-1}\lambda).
\tag{13}
\]

Equation (12) makes (11) invariant under this action. The resulting morphism

\[
\pi:\widetilde{\mathcal C}\longrightarrow\mathcal C
\tag{14}
\]

is the strict transform in the ambient weighted blowup along the section \(p\).

There are two points in this assertion that cannot be replaced by a guess about initial equations.

First, regularity of \(\lambda\) makes the ideal of (11) \(\lambda\)-saturated. Thus the displayed equations define the closure of the nonzero-\(\lambda\) locus; there is no additional component or embedded structure supported only at \(\lambda=0\). This proves the strict-transform assertion scheme-theoretically. The same argument remains valid after base change, by the flatness already noted.

Second, the analytic construction is local in the weighted projective directions. On any weighted blowup chart the transformed equations are the analytic expressions
\(\lambda^{-d_\alpha}F_\alpha(\lambda^{w_i}z_i,u,t)\).
There are no negative powers of \(\lambda\) by (6). Equivalently, near the exceptional divisor they are the pullbacks (11) in small representatives where the versal family converges. Compactness of \(X\) supplies finitely many such charts. This constructs the analytic strict transform and its proper map as a closed subspace of the proper ambient weighted blowup; it does not require the original convergent power series to define a global affine family for arbitrary large \(z\).

The exceptional divisor is

\[
\mathcal E=\mathcal X_0\times_{S_0}S.
\tag{15}
\]

Along it the action (13) is free, by the full-ring property and the shrinking in the preceding section. The quotient is therefore an ordinary analytic space near \(\mathcal E\), not merely a quotient stack with finite stabilizers. The character of \(\lambda\) gives

\[
\mathcal O_{\mathcal E}(\mathcal E)
\simeq\mathcal O_{\mathcal E}(-1).
\tag{16}
\]

In particular \(\mathcal E\) is Cartier.

For a fixed point \(b\in S\), the exceptional divisor \(E_b=X_{r(b)}\) is smooth. Since it is a Cartier divisor, regularity of the local quotient by its equation implies regularity of \(\widetilde C_b\) along \(E_b\). Thus (14) is a genuine extraction smooth along the entire exceptional locus, with the normal bundle in (2). It is an isomorphism away from the section. Passing to the germ at that section, if necessary, removes unrelated singularities elsewhere in a representative.

## Discrepancy

Suppose that the fiber \(C_b\) is normal and \(\mathbf Q\)-Gorenstein at \(p(b)\). There is a rational number \(a_b\) such that, near \(E_b\),

\[
K_{\widetilde C_b}
=\pi_b^*K_{C_b}+a_bE_b.
\tag{17}
\]

The pullback of a Cartier multiple of \(K_{C_b}\) restricts trivially to \(E_b\), because \(E_b\) maps to one point. Adjunction, (10) and (16) give

\[
K_{\widetilde C_b}|_{E_b}
=K_{E_b}-E_b|_{E_b}
=H_{r(b)}.
\]

Restricting (17) to \(E_b\) consequently yields

\[
H_{r(b)}=-a_bH_{r(b)}.
\]

The line bundle \(H_{r(b)}\) is ample, so it is nonzero numerically. Hence

\[
a_b=-1,\qquad A_{C_b}(E_b)=a_b+1=0.
\tag{18}
\]

No such fiber is klt. A fiber that is not normal or not \(\mathbf Q\)-Gorenstein is also not klt. In particular, no fiber can be smooth at the section.

This argument uses only one actual exceptional divisor. It does not infer a discrepancy statement from the dimension of a tangent space, from a Hilbert series, or from the persistence of a singular point alone.

## Nonrationality

There is an independent consequence of the same extraction that avoids \(\mathbf Q\)-Gorenstein bookkeeping. For \(n\geq1\),

\[
0\longrightarrow\mathcal O_{E_b}(nH_{r(b)})
\longrightarrow\mathcal O_{(n+1)E_b}
\longrightarrow\mathcal O_{nE_b}
\longrightarrow0.
\tag{19}
\]

Serre duality and ampleness give
\(H^3(E_b,\mathcal O_{E_b}(nH_{r(b)}))=0\);
there is no degree-four cohomology on \(E_b\). Thus

\[
H^3(\mathcal O_{nE_b})
\simeq H^3(\mathcal O_{E_b})
\simeq\mathbf C
\qquad(n\geq1).
\tag{20}
\]

The ideal of \(E_b\) and the inverse image of the maximal ideal of \(p(b)\) have the same radical, so their powers give cofinal filtrations. Formal functions, in the algebraic or completed-local setting [Stacks Project, Theorem 30.20.5](https://stacks.math.columbia.edu/tag/02OC), therefore gives

\[
R^3(\pi_b)_*\mathcal O_{\widetilde C_b}\ne0.
\tag{21}
\]

For normal fibers the section is a nonrational singularity. This agrees with the discrepancy obstruction and the theorem that klt singularities are rational. Equation (18) is the direct proof used for the klt conclusion.

## Arbitrary and formal deformation

Because the analytic family (5) is semiuniversal, an arbitrary analytic deformation of the original cone germ is, after restricting its base, a pullback by an analytic classifying map. Pull back (14) along that map. The original deformation need not preserve weights: the weights were used to construct one relative extraction on the semiuniversal family. Its section, Cartier divisor and discrepancy calculation survive that arbitrary pullback.

This is also why no additional passage from an isolated formal tangent vector to an actual deformation is required for the analytic statement. Hauser's theorem supplies convergence before the extraction is constructed.

For a complete Noetherian local base, formal versality supplies a map into the completed semiuniversal base. Complete (14) and pull it back. The construction still has the flat model (11), hence a regular \(\lambda\) and the same saturated strict transform. It can equivalently be carried out as the weighted blowup of the complete power-series presentation: the ambient weight filtration has a finitely generated Rees algebra, and the strict transform is projective over that complete local ring. The exceptional projective family is defined by the finite homogeneous zero-weight equations. Thus the formal claim concerns an actual proper modification over complete rings, rather than evaluation of divergent equations at an ordinary complex point.

For a formal one-parameter deformation, the construction persists after passing to the fraction field and completing at its section. It again has the smooth Cartier Calabi–Yau divisor (2), so the discrepancy calculation (18) applies to a normal \(\mathbf Q\)-Gorenstein generic germ. In particular it excludes a formal smoothing.

When a completed germ comes from an actual algebraic deformation, there is no loss in this completion step: de Fernex–Ein–Mustaţă, [*Log canonical thresholds on varieties with bounded singularities*, arXiv:1004.3336v2, Proposition 2.11(i), printed p. 9](https://arxiv.org/pdf/1004.3336v2#page=9), proves equivalence of the klt and lc conditions with those of the completed germ. Their §2 and Appendix A also give the relative-canonical framework over complete local rings.

## The full Tonoli presentation

The frozen [Tonoli proof](primitive-tonoli-canonical-test.md) establishes (1) for an actual smooth threefold with

\[
H^3=17,\qquad c_2(X)H=50,\qquad
(h^{1,1},h^{2,1})=(1,23).
\tag{22}
\]

No rank calculation is repeated here. Its full ring admits a useful more precise presentation, deduced from the retained Pfaffian and linear resolutions.

Put \(S=\mathbf C[x_0,\ldots,x_6]\). The cohomology of

\[
0\to\mathcal O(-7)\to E^*(-4)\to E(-3)\to\mathcal I_X\to0,
\qquad
0\to E\to16\mathcal O\xrightarrow M3\mathcal O(1)\to0
\]

gives the exact graded Rao-module presentation

\[
H^1_*(\mathcal I_X)
\simeq\operatorname{coker}
\left(16S(-3)\xrightarrow M3S(-2)\right).
\tag{23}
\]

The low intermediate cohomology of the first two terms in the Pfaffian resolution vanishes in every twist; thus (23) is a direct cohomology calculation. The retained tensor rank sixteen and degree-two module-map rank eighty-four give its Hilbert function

\[
\dim H^1(\mathcal I_X(m))=
\begin{cases}
3,&m=2,\\
5,&m=3,\\
0,&\text{otherwise}.
\end{cases}
\tag{24}
\]

Vanishing in all degrees at least four follows because the cokernel in (23) is generated in degree two and its degree-four piece is already zero.

The sequence

\[
0\longrightarrow S/I_X\longrightarrow R
\longrightarrow H^1_*(\mathcal I_X)\longrightarrow0
\tag{25}
\]

then shows that \(R\) is minimally generated as an \(S\)-module by \(1\) and three lifts \(y_1,y_2,y_3\) of degree two. Since \(R\) is Cohen–Macaulay of dimension four and \(\omega_R\simeq R\), its minimal \(S\)-resolution has length three and is self-dual with shift seven.

There is no module relation of degree at most two. Thus every shift in the first syzygy module is at least three. Minimality forces each shift in the second syzygy module to be at least four, and self-duality forces the first shifts to be at most three. All first shifts are therefore exactly three. The degree-three dimension calculation is

\[
\dim(S\oplus3S(-2))_3-\dim R_3
=84+21-89=16.
\]

Consequently the exact minimal module resolution is

\[
0\longrightarrow S(-7)\oplus3S(-5)
\longrightarrow16S(-4)
\longrightarrow16S(-3)
\longrightarrow S\oplus3S(-2)
\longrightarrow R\longrightarrow0.
\tag{26}
\]

Lift the sixteen cubic module relations to

\[
T=\mathbf C[x_0,\ldots,x_6,y_1,y_2,y_3],
\qquad \deg x_i=1,\quad\deg y_a=2.
\]

By (24), every element of \(R_4\) is represented by a polynomial in \(x\). Choose \(q_{ab}(x)\in S_4\) representing \(y_ay_b\), for \(1\leq a\leq b\leq3\). Then the algebra ideal of \(R\) is generated by the sixteen cubics and the six quartics

\[
y_ay_b-q_{ab}(x).
\tag{27}
\]

Indeed, the quartics reduce any polynomial to an \(S\)-linear combination of \(1,y_1,y_2,y_3\), and (26) then supplies all remaining relations. The quartics are minimal: setting \(x=0\) kills every cubic and its degree-one multiple, while (27) gives the six independent quadratic monomials in the \(y\)'s.

Thus the full ring has ten minimal generators, of weights \(1^7,2^3\), and twenty-two minimal relations, of weights \(3^{16},4^6\).

## Application and boundary

For the Tonoli cone, condition (1) and the general theorem give a discrepancy-minus-one Calabi–Yau divisor over the section of every nearby deformation. Arbitrary mixed-weight smoothing and arbitrary deformation to a klt germ are therefore excluded.

The presentation supplies a separate direct check of the smoothing conclusion. Every equation in a nonnegative-weight semiuniversal deformation has weighted degree at least three by (6). Since each variable has weight at most two, all such equations lie in the ordinary ideal \((x,y)^2\). At the section, the relative cotangent space has dimension ten, whereas the fiber has dimension four. This argument alone proves persistent singularity; the extraction is what additionally proves the non-klt conclusion.

The result concerns local deformations of this cone. It does not exclude an unrelated Stein or Weinstein filling of its contact link, a symplectic cap, a different torsion twist of the polarization, or a capped representative elsewhere in the exact smooth projective deformation class. Simple connectivity and Picard torsion of the retained Tonoli member are still not determined. The unrestricted deformation-finiteness problem is not settled by this local obstruction.

The crucial distinction from the earlier degree-forty-four example is hypothesis (1). That example has nonzero negative tangent directions whose fibers remain singular, so the present theorem does not apply to it and does not contradict its canonical cap.
