# Representation index and isolated inertia selection

Date: 2026-10-23. Status: a fixed-representation extension of rational selection, a positive local detector using four actual bundles, and an exact finite description of the undetected representation-index case. The new deductions await independent review. They do not prove unrestricted deformation finiteness.

Continuation: [holonomy and inertia selection](general-holonomy-inertia-selection.md) handles positive augmented irregularity, extends the fixed-index selector to finite-flat twists under the same cubic-zero and ample-section hypotheses, and restricts effective inertia-curve markings in the all-zero case. Local orthogonality still does not produce a global symmetric differential; hyperbolic sector cancellation and local elliptic rigidity remain explicit boundaries.

## Setup and result

Retain the setup of [stratified orbifold selection](general-stratified-orbifold-selection.md): a projective Gorenstein quotient threefold \(Y\), its smooth canonical orbifold \(\mathcal Y\), and a smooth strict projective Calabi–Yau crepant resolution \(X\to Y\). Let \(\beta\ne0\) be nef of numerical dimension two with intrinsic Chern degree zero, and let \(W\) be its minimal rational envelope. Assume that \(\beta\) restricts amply to a general sufficiently ample surface and that

\[
W^3\equiv0.
\tag{1}
\]

Write \(T=T_{\mathcal Y}\). For an algebraic representation \(R\) of \(\mathrm{SL}_3\), let \(E_R=R(T)\) and put

\[
q_R=\chi(\mathcal Y,E_R),\qquad
q_m=\chi(\mathcal Y,\operatorname{Sym}^mT),\qquad
q_{15}=\chi(\mathcal Y,\mathbb S_{(3,1)}T).
\tag{2}
\]

The last bundle has rank fifteen and highest weight \((2,1)\).

**Theorem.** If \(q_R\ne0\) for some actual finite-dimensional representation, rational nef Chern-zero classes span \(W\). They annihilate every \(\beta\)-null curve and preserve all preceding null-flop constraints. Under the accepted numerical-semiampleness input they give a fibration.

In particular, the conclusion holds if any local stabilizer contains an element with no eigenvalue one in its tangent representation. Only the four indices

\[
q_1,\quad q_2,\quad q_3,\quad q_{15}
\tag{3}
\]

are needed for this local criterion. It detects an isolated inertia component even when the coarse singular locus also contains curves. No global quotient presentation, flat tangent bundle or nonzero Euler number is assumed.

The cubic-zero and ample-section hypotheses remain essential hypotheses of the selection argument. The positive local identity below holds independently of them.

## Vanishing for a fixed representation

Every \(\mathrm{SL}_3\)-representation has trivial determinant. Every irreducible representation and its dual also occur as summands of tensor powers of the standard representation, using \(T^*\simeq\bigwedge^2T\). Thus the [exceptional-pole section obstruction](general-orbifold-euler-selection.md#a-tensor-section-forces-pseudoeffectivity-downstairs) applies to both \(E_R\) and \(E_R^*\).

The higher-cohomology argument extends to any one such fixed bundle. Suppose Cartier classes satisfy

\[
L_j=t_j\beta+\delta_j,\qquad t_j\to\infty,
\qquad\delta_j\text{ bounded}.
\tag{4}
\]

Let \(r=\operatorname{rank}E_R\), and take the coarse space \(V\) of \(\mathbb P(E_R)\), with projection \(\pi\). Its stabilizer locus has codimension at least two, since the base stabilizer locus does. The tautological sheaf descends to an integral reflexive Weil sheaf \(\mathcal O_V(\tau)\), and

\[
K_V\sim_{\mathbb Q}-r\tau.
\tag{5}
\]

Choose \(a,b>0\) so that \(\tau+a\pi^*H\) and every \(\delta_j+bH\) are ample, where \(H\) is the chosen ample surface class. Set \(g=a(r+1)+b\). The adjoint difference for \(\tau+\pi^*(L_j+gH)\) is ample. Kawamata–Viehweg vanishing for integral \(\mathbb Q\)-Cartier Weil divisors therefore gives the required vanishing after twisting by \(gH\); the precise version is [Fujino, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf).

On the coarse projective bundle over the surface, the canonical class instead has the term \(+\pi^*H\). Since \(\beta|_H\) is ample, the same calculation gives all positive-degree cohomology vanishings for the finitely many layers \(E_R|_H\otimes(L_j+kH)\), \(1\le k\le g\), once \(j\) is large. The thickened-surface exact sequence then yields

\[
H^i(\mathcal Y,E_R\otimes L_j)=0
\quad(i\ge2,\ j\gg0).
\tag{6}
\]

Repeat for the dual bundle. This uses a fixed rank and a fixed thickening; no growing representation estimate is needed.

The intrinsic-to-orbifold Chern comparison already gives

\[
\widehat c_2(Y)|_W=0,
\qquad L\cdot C=0
\quad(L\in W)
\tag{7}
\]

for every singular curve \(C\). The first Chern class of \(E_R\) is zero, and its second Chern character is a scalar multiple of \(\widehat c_2(Y)\). The curve-sector twist has degree zero by (7). Orbifold Riemann–Roch consequently gives

\[
\chi(\mathcal Y,E_R\otimes L)
=r\frac{L^3}{6}+q_R=q_R,
\qquad L\in W.
\tag{8}
\]

Serre duality gives the opposite constant for the dual bundle. If rational pseudoeffective classes failed to span \(W\), choose nonpseudoeffective lattice approximants as in (4). Their degree-zero cohomology vanishes by the tensor-section obstruction, while (6) kills degree at least two. Both constants \(q_R\) and \(-q_R\) would be nonpositive. This contradicts \(q_R\ne0\).

The existing smooth small-fixed-part selection converts the resulting rational pseudoeffective span into a rational nef span. Minimality of the rational envelope preserves all null-curve constraints. Equation (1) makes every selected class nonbig, so the accepted numerical-semiampleness input gives the claimed fibration and its transport through the preceding null-flop history.

## The representation index formula

Use a finite stabilizer stratification \(Y=\coprod S\), with full stabilizer \(H_S\), tangent representation \(V_S\), and compactly supported Euler characteristic \(e_c(S)\). The representation ring is

\[
R(\mathrm{SL}_3)=\mathbb Z[a,b],
\qquad a=[\mathbb C^3],\quad b=[(\mathbb C^3)^*].
\tag{9}
\]

Duality exchanges \(a,b\). For any virtual representation define the symmetric polynomial

\[
P_R(a,b)=\frac{R(a,b)-R(b,a)}{a-b}.
\tag{10}
\]

Conversely every integral symmetric polynomial occurs in this way: take \(R=aP\). The identity \(T-T^*=\lambda_{-1}\Omega^1_{\mathcal Y}\) and Serre duality give

\[
\boxed{
2q_R=
\sum_S\frac{e_c(S)}{|H_S|}
\sum_{h\in H_S}
P_R\bigl(\operatorname{tr}_{V_S}h,
\operatorname{tr}_{V_S^*}h\bigr).
}
\tag{11}
\]

The proof uses the same cancellation as the preceding symmetric-power formula: the moving-normal factor in \(\lambda_{-1}\Omega^1\) cancels the inertia denominator, and the remaining tangent factor times the Todd class is the top Chern class of the fixed sector. Only the degree-zero character of \(P_R\) survives. The inputs are [Edidin, Theorem 4.19](https://arxiv.org/pdf/1205.4742#page=22) and [Toën, Corollary 4.16](https://arxiv.org/pdf/math/9803076#page=38). The factorization (10) supplies the extension to arbitrary representations.

## A positive detector with four bundles

The characters needed here are elementary Schur characters:

| Representation | Character | Polynomial \(P_R\) |
| --- | --- | --- |
| \(T\) | \(a\) | \(1\) |
| \(\operatorname{Sym}^2T\) | \(a^2-b\) | \(a+b+1\) |
| \(\operatorname{Sym}^3T\) | \(a^3-2ab+1\) | \(a^2+ab+b^2\) |
| \(\mathbb S_{(3,1)}T\) | \(a^2b-b^2-a\) | \(ab+a+b-1\) |

Their combination satisfies

\[
3P_{15}-P_3-3P_2+6P_1=-(a-b)^2.
\tag{12}
\]

For a finite-order \(h\in\mathrm{SL}_3\), unitarity gives \(b=\overline a\), and the characteristic polynomial gives \(\det(1-h)=b-a\). Hence \(-(a-b)^2=|\det(1-h)|^2\ge0\), with equality precisely when \(h\) has eigenvalue one.

Every stabilizer element over a positive-dimensional full-stabilizer stratum fixes a tangent direction. Its term in (12) vanishes. Let \(S_0\) be the finite set of full-stabilizer strata with no invariant tangent vector. Formula (11) becomes

\[
\boxed{
D:=3q_{15}-q_3-3q_2+6q_1
=\frac12\sum_{p\in S_0}\frac1{|H_p|}
\sum_{h\in H_p}|\det(1-h\mid V_p)|^2
\ge0.
}
\tag{13}
\]

There are no negative curve contributions to this identity. Any local element without eigenvalue one makes it strictly positive and proves the four-index assertion.

The local contribution also has the integral expression

\[
D_p=
\dim\operatorname{End}_{H_p}(V_p)
-\dim(V_p\otimes V_p)^{H_p}
=\frac12\sum_\rho(m_\rho-m_{\rho^*})^2,
\tag{14}
\]

where \(V_p=\bigoplus_\rho m_\rho\rho\). Thus \(D=0\) exactly when every point-stabilizer tangent representation is self-dual, equivalently when every element of every local stabilizer has eigenvalue one.

At a point of \(S_0\), this self-dual representation preserves a nondegenerate symmetric form. Indeed, an odd-dimensional irreducible self-dual constituent is orthogonal. The only possible symplectic constituent in dimension three has dimension two; determinant one would then force the remaining line to be trivial, contrary to \(V_p^{H_p}=0\). Paired one-dimensional constituents also carry a symmetric form. Consequently every such point group is conjugate into \(\mathrm{SO}_3(\mathbb C)\). This is a statement about local representations, not a global holomorphic metric or a cover theorem.

## A finite test for every representation

Let \(N\ge1\) be the least common multiple of the stabilizer exponents, with \(N=1\) in the smooth case, and put

\[
M=\max\left\{3,\left\lfloor\frac N2\right\rfloor+1\right\}.
\tag{15}
\]

Then

\[
\boxed{
q_R=0\text{ for every representation }R
\quad\Longleftrightarrow\quad
q_{15}=q_1=\cdots=q_M=0.
}
\tag{16}
\]

For the nontrivial direction, these vanishings first give \(D=0\). Every stabilizer element therefore has eigenvalues \((1,\zeta,\zeta^{-1})\), with \(\zeta^N=1\), and common real trace

\[
t=1+\zeta+\zeta^{-1}.
\]

There are at most \(\lfloor N/2\rfloor+1\) such traces. Collect their weighted Euler coefficients in the finite signed measure

\[
\mu_t=
\sum_S\frac{e_c(S)}{|H_S|}
\#\{h\in H_S:\operatorname{tr}_{V_S}h=t\}.
\tag{17}
\]

On the diagonal \(a=b=t\), the polynomial for \(\operatorname{Sym}^mT\) is

\[
P_m(t,t)
=[z^{m-1}]
\frac{1+z}{(1-tz+tz^2-z^3)^2}.
\tag{18}
\]

It has degree \(m-1\) in \(t\), with leading coefficient \(m\). Thus \(P_1,\ldots,P_M\) span all polynomials of degree at most \(M-1\). Their vanishing moments force every \(\mu_t\) to vanish by finite interpolation. Equation (11) then vanishes for every \(R\), proving (16).

This gives an exact endpoint for the entire method using fixed tangent representations. Adding further Schur functors cannot detect a target which passes (16). It does not show that every such target has a product cover or that its Chern-null face contains the required rational class.

## An actual undetected quotient

Let

\[
A=E_1\times E_2\times E_3,
\qquad
G=\{(\epsilon_1,\epsilon_2,\epsilon_3)\in\{\pm1\}^3:
\epsilon_1\epsilon_2\epsilon_3=1\},
\qquad Y=A/G.
\tag{19}
\]

The even-sign quotient has a smooth projective crepant resolution by [Cynk–Hulek, Proposition 2.2 and Corollary 2.3](https://arxiv.org/pdf/math/0509424#page=5); their Proposition 2.1 constructs the resolution using projective blowups and branched double covers. The invariant volume gives trivial canonical bundle. Rationality of quotient singularities identifies \(H^i(X,\mathcal O_X)\) with \(H^i(A,\mathcal O_A)^G\). For \(i=1,2\) these invariants vanish, because the three one-form characters and their pairwise products are nontrivial. Thus the resolution is strict.

Every element of \(G\) has eigenvalue one. Since the tangent bundle of \(A\) is equivariantly trivial, for every representation

\[
\chi_g(A,R(T_A))
=\operatorname{tr}R(g)
\det(1-g\mid H^1(A,\mathcal O_A))=0.
\tag{20}
\]

Averaging proves that every \(q_R\) on \([A/G]\) vanishes. Nevertheless there are sixty-four full-\(G\) points. The curve stratum consists of forty-eight copies of \(\mathbb P^1\) with four points removed. Hence

\[
e_c(S_0)=64,\qquad e_c(S_1)=-96,
\qquad e_c(Y_{\rm reg})=32.
\tag{21}
\]

The last equality also follows from \(e(Y)=0\), since all fixed sets in the finite-quotient Euler formula have Euler characteristic zero. Both ordinary and orbifold Euler numbers vanish.

The cancellation in the earlier Molien formula is explicit. With

\[
F=(1-z)^{-6},\qquad
R_2=((1-z)^2(1+z)^4)^{-1},
\]

one has

\[
32F-96\frac{F+R_2}{2}
+64\frac{F+3R_2}{4}=0.
\tag{22}
\]

These sixty-four points are intersection or stabilizer-jump strata on singular curves, not isolated components of the singular locus. They disprove the proposed implication from vanishing representation indices to absence of point strata. They are consistent with (13), since every tangent representation is orthogonal. This example already has a finite abelian cover and belongs to the separate [product-cover selection theorem](general-product-cover-selection.md); it is not a counterexample to rational selection or finiteness.

## Remaining boundary

The separate [nodal cotangent theorem](general-nodal-cotangent-selection.md) now handles a nonquotient branch: if a nodal target has a smooth small crepant resolution and negative virtual Euler number, the ample-section hypothesis gives a rational nef span in every rational rank. The sign is automatic when the smooth resolution has Euler characteristic zero and the target has a node. This argument uses the actual cotangent sheaf and canonical singularities of its projectivization, without an orbifold representation index or a cubic-zero hypothesis.

The four-index criterion removes every quotient target with an isolated inertia element from the cubic-zero, ample-section residual. The finite test (16) describes exactly when all fixed tangent-representation Euler arguments fail. A nonzero restricted cubic, failure of the ample-section hypothesis, nonquotient singularities and nef attainment remain outside this extension. Local orthogonality and the Euler cancellations in (17) do not supply the missing global geometry.
