# An ambient normal-bundle obstruction to neutral crossings

Batch-forty-two extension: the [projective-bundle theorem](elliptic-tree-exclusion-projective-three-space-bundle.md) excludes every exact crossed elliptic tree in an integral anticanonical hypersurface in any smooth projective three-space bundle over a curve, including the non-nef splitting cases. Every actual exact-scope smoothing in that ambient class has gain at least one.

## Result and scope

Consider an actual projective strict Calabi–Yau transition

\[
f:X\longrightarrow Y\rightsquigarrow Z
\]

in the exact scope of the [intrinsic crossing calculation](nodal-a1-curve-intrinsic-cost.md): the entire singular locus is a connected reduced nodal curve \(C\), its smooth stratum has transverse A1 singularity, every crossing has equation \(xy=z^2w^2\), and there are no additional point singularities or exceptional point divisors. Write

\[
G=h^{2,1}(Z)-h^{2,1}(X).
\]

Assume there is at least one crossing.

This note proves two ambient exclusions of neutrality.

* If \(Y\) admits a regular closed embedding in a smooth projective variety \(M\) whose normal bundle \(N_{Y/M}\) is nef on every rational component of \(C\), then **every actual smoothing has \(G\ge1\)**. In particular this applies to complete intersections of nef divisors, including anticanonical hypersurfaces in smooth fourfolds with nef anticanonical bundle.
* The same strict inequality holds if \(Y\) is an anticanonical hypersurface in the scroll
  \[
  M=\mathbf P_{\mathbf P^1}
  \bigl(\mathcal O(-1)\oplus\mathcal O^{\oplus2}\oplus\mathcal O(1)\bigr).
  \]
  This ambient anticanonical bundle is not nef. Nevertheless its negative curve and its possible elliptic degrees exclude the entire neutral elliptic-tree configuration.

The second statement rules out using a specialization of Gross's classical compact obstructed example in this scroll to realize an exact neutral elliptic tree. It does not assert that its Kuranishi spaces are irreducible.

The new geometric input is a quotient of the ambient normal bundle,

\[
\boxed{N_{Y/M}|_C\twoheadrightarrow\omega_C^{\otimes2}.}
\tag{1}
\]

Consequently a rational leaf \(R\) must admit

\[
\boxed{N_{Y/M}|_R\twoheadrightarrow\mathcal O_{\mathbf P^1}(-2).}
\tag{2}
\]

For an anticanonical hypersurface in a smooth fourfold there is a stronger identity,

\[
\boxed{(-K_M)|_C\simeq\omega_C^{\otimes2}.}
\tag{3}
\]

These statements constrain the actual central geometry, independent of the order at which a chosen smoothing first becomes nontrivial. They do not infer smoothability from a first-order section.

The deductions are new and pending separate independent review. They do not settle neutrality for targets with non-nef normal bundle in other ambients, and do not construct a neutral transition.

## The normal quotient

Let \(j:Y\hookrightarrow M\) be a regular closed embedding with \(M\) smooth. Since \(Y\) is integral and generically smooth, its conormal sequence is exact on the left:

\[
0\longrightarrow\mathcal I_Y/\mathcal I_Y^2
\longrightarrow\Omega_M|_Y
\longrightarrow\Omega_Y
\longrightarrow0.
\tag{4}
\]

Dualizing gives a surjection of coherent sheaves

\[
N_{Y/M}\twoheadrightarrow
\mathcal T_Y^1,\qquad
\mathcal T_Y^1=\mathcal E xt^1(\Omega_Y,\mathcal O_Y).
\tag{5}
\]

The accepted intrinsic crossing calculation identifies the quotient by the node-supported term:

\[
0\longrightarrow\mathcal T_C^1
\longrightarrow\mathcal T_Y^1
\longrightarrow\omega_C^{\otimes2}
\longrightarrow0.
\tag{6}
\]

Composition of (5) and (6) factors through \(N_{Y/M}|_C\) and gives (1). No surjectivity on global sections is asserted or required.

Let \(\nu_i:\widetilde C_i\to C\) be a normalized component, let \(g_i\) be its genus, and let \(P_i\) be the divisor of node preimages on it. Pullback is right exact, so (1) gives

\[
\nu_i^*N_{Y/M}\twoheadrightarrow
\omega_{\widetilde C_i}^{\otimes2}(2P_i).
\tag{7}
\]

The quotient line has degree

\[
4g_i-4+2a_i,\qquad a_i=\deg P_i.
\tag{8}
\]

For a rational leaf, \(g_i=0\) and \(a_i=1\), giving (2). A nef vector bundle on a smooth projective curve has no quotient line bundle of negative degree. Thus nefness on the rational components excludes every rational leaf.

This argument applies to a higher-codimension embedding as well as to a hypersurface. For a complete intersection

\[
Y=D_1\cap\cdots\cap D_c\subset M
\]

cut out by a regular sequence of nef divisors,

\[
N_{Y/M}\simeq
\bigoplus_{j=1}^c\mathcal O_Y(D_j)
\]

is nef on each normalized component. An equivalent elementary check on a rational leaf is that every summand has nonnegative degree, so there is no nonzero homomorphism from it to \(\mathcal O_{\mathbf P^1}(-2)\), whereas (2) requires a surjection.

The relevant normal bundle is the normal bundle of the singular central target in the stated embedding. A complete-intersection description of a smooth fiber alone does not establish this hypothesis.

## Why the quotient forces positive gain

The [accepted period theorem](crossing-smoothing-period-gap.md) says that a zero-gain smoothing in the exact scope must satisfy

\[
p_a(C)=\sum_i g_i=1.
\tag{9}
\]

Thus the dual graph is a tree, there is exactly one elliptic normalized component, and every other component is rational. Because there is a crossing, the tree contains a rational vertex. Every such finite tree has a rational leaf: root the tree at its elliptic vertex and take a vertex farthest from the root.

The preceding section excludes that leaf if the normal bundle is nef on the rational components. Hence zero gain is impossible. The period theorem already supplies \(G\ge0\), and integrality gives

\[
\boxed{G\ge1.}
\tag{10}
\]

This argument concerns every actual smoothing component of the fixed \(Y\). It neither assumes that \(\operatorname{Def}(Y)_{\mathrm{red}}\) is irreducible nor computes its higher obstruction equations.

If there is no crossing, a smooth elliptic singular curve has squared dualizing bundle of degree zero and this obstruction disappears. The condition that a genuine crossing is present is essential.

## The hypersurface identity from the normal Hessian

Suppose now that \(M\) is smooth of dimension four and \(Y\in|-K_M|\). Put \(L=\mathcal O_M(Y)\).

There is a direct geometric proof of (3). The nodal singular curve \(C\) is a local complete intersection of codimension three in \(M\). At a crossing, its ideal is

\[
I_C=(x,y,zw),
\]

and the defining equation of \(Y\) is a nondegenerate quadratic form in the three generators \(x,y,zw\). At a smooth point of \(C\), it is likewise a nondegenerate transverse quadratic form. Therefore the leading normal Hessian defines an everywhere nondegenerate \(L|_C\)-valued quadratic form on the rank-three bundle \(N_{C/M}\). Its determinant gives

\[
(L|_C)^{\otimes3}
\simeq
(\det N_{C/M})^{\otimes2}.
\tag{11}
\]

Adjunction for the Gorenstein local complete intersection curve yields

\[
\det N_{C/M}
\simeq
\omega_C\otimes K_M^{-1}|_C
\simeq
\omega_C\otimes L|_C.
\tag{12}
\]

Substitution in (11), followed by cancellation of \(L^{\otimes2}|_C\), proves

\[
L|_C\simeq\omega_C^{\otimes2}.
\]

There is no extraction of a square root and no unresolved two-torsion ambiguity.

On a normalized component this becomes

\[
\boxed{(-K_M)\cdot C_i=4g_i-4+2a_i.}
\tag{13}
\]

Here the intersection means the degree on the normalization. Summing over all components gives the useful global budget

\[
\boxed{(-K_M)\cdot C=4\bigl(p_a(C)-1\bigr).}
\tag{14}
\]

Indeed, \(\sum_i a_i=2\delta\) and \(p_a(C)=\sum_i g_i+\delta-r+1\), where \(r\) is the number of components.

A rational leaf therefore has anticanonical degree \(-2\), an elliptic vertex of valence \(a\) has degree \(2a\), and a neutral elliptic tree has total anticanonical degree zero. The positive elliptic degree must be balanced by negative rational components. This is a necessary geometric feature of any anticanonical hypersurface realization.

If \(-K_M\) is nef, (13) directly forbids the rational leaf. Thus the first result includes all smooth weak Fano fourfold ambients. In fact, (14) also excludes a rational-tree singular locus, since that would have total degree \(-4\).

## Exclusion in Gross's obstructed scroll

Use the quotient convention for projectivization and set

\[
M=\mathbf P_{\mathbf P^1}(\mathcal E),
\qquad
\mathcal E=\mathcal O(-1)\oplus\mathcal O^{\oplus2}\oplus\mathcal O(1).
\]

Write \(t=c_1(\mathcal O_M(1))\) and \(f\) for a fiber divisor of \(M\to\mathbf P^1\). Then

\[
-K_M=4t+2f.
\tag{15}
\]

Let \(R_0\) be the distinguished section from the quotient \(\mathcal E\twoheadrightarrow\mathcal O(-1)\). Its degrees are

\[
t\cdot R_0=-1,\qquad f\cdot R_0=1,\qquad
(-K_M)\cdot R_0=-2.
\tag{16}
\]

Gross uses this scroll and its anticanonical hypersurfaces to produce canonical Calabi–Yau threefolds with reducible deformation spaces. The bundle convention, canonical class, and the statement that \(|t|\) has base locus exactly \(R_0\) appear in Sections 1–2 of his primary paper, [The Deformation Space of Calabi–Yau \(n\)-folds with Canonical Singularities Can Be Obstructed](https://arxiv.org/pdf/alg-geom/9402014). The exclusion below is a deduction, rather than a claim made in that paper.

For any irreducible curve \(B\ne R_0\), some section of \(\mathcal O_M(t)\) is nonzero at a point of \(B\), so its restriction to the normalization is not identically zero. Hence

\[
t\cdot B\ge0.
\]

Also \(f\cdot B\ge0\), since \(f\) is pulled back from \(\mathcal O_{\mathbf P^1}(1)\). Therefore

\[
\boxed{B\ne R_0\quad\Longrightarrow\quad(-K_M)\cdot B\ge0.}
\tag{17}
\]

Thus \(R_0\) is the only possible reduced irreducible curve of negative anticanonical degree.

A smooth elliptic curve \(E\subset M\) has the stronger bound

\[
\boxed{(-K_M)\cdot E\ge4.}
\tag{18}
\]

To see this, let \(m=f\cdot E\). If \(m>0\), the projection gives a finite morphism \(E\to\mathbf P^1\) of degree \(m\). Degree one would make the smooth curves isomorphic, so \(m\ge2\). Together with \(t\cdot E\ge0\), this proves (18). If \(m=0\), then \(E\) lies in a projective-three-space fiber and \(t|_E=\mathcal O_E(1)\) has positive degree, again giving at least four.

Now suppose an exact neutral elliptic tree occurred as the singular curve of an anticanonical hypersurface in this \(M\). Its elliptic component contributes at least four to \((-K_M)\cdot C\). There is at most one negative component, namely the reduced curve \(R_0\), contributing exactly minus two. All other components contribute nonnegatively. Consequently

\[
(-K_M)\cdot C\ge4-2=2,
\]

contradicting the zero required by (14).

Therefore

\[
\boxed{\text{No exact elliptic-normalization tree with a crossing occurs in this scroll.}}
\tag{19}
\]

The all-smoothing strict-gain conclusion follows from the period theorem exactly as in (10). This remains valid for special anticanonical members lying at intersections of Gross's deformation components, provided the stated exact crossing scope holds.

There is also a graph interpretation. Equation (18) and (13) force the elliptic vertex to have valence at least two. Removing it leaves at least two rational subtrees, each with a rational leaf. Both leaves would have to be \(R_0\) by (16)–(17), which is impossible.

## A concrete failed specialization and the remaining direction

A tempting modification of Gross's construction is to add a plane elliptic cubic in a projective-three-space fiber, meeting \(R_0\) once, and arrange a reducible quartic fiber containing it. The ambient calculation detects the failure before any Kuranishi computation.

For such a cubic,

\[
t\cdot E=3,\qquad f\cdot E=0,\qquad
(-K_M)\cdot E=12.
\]

Equation (13) requires six node preimages on \(E\), rather than one. A hypersurface arranged to be singular along that cubic and the single section cannot have only the prescribed A1 stratum and one exact crossing: extra Hessian degeneracy or extra singular-curve incidence must occur. Those additions lie outside the neutral one-tail scope.

The preceding [deformation-branch obstruction](elliptic-tree-deformation-branch-obstruction.md) leaves a neutral one-tail target possible only on a reducible deformation base with a nonzero higher obstruction. The present note adds a geometric requirement on where to seek such a target:

\[
\text{a rational leaf must receive a negative normal quotient,}
\]

and, in a smooth anticanonical hypersurface ambient, its degree must be exactly \(-2\), with enough negative total degree to balance the elliptic component. A general non-nef ambient is not excluded. The constructed varying-base double-cover example is not reconsidered here.

No higher-order Kuranishi equation or neutral compact example has been obtained. Universal strict positivity for exact elliptic trees remains open. The completed advance is the all-smoothing positive-gain theorem under the nef-normal hypothesis and the separate exclusion of the principal compact obstructed scroll template.

Only the approved own-unit crossing notes and the primary paper linked above were used. No other research unit, partner artifact, excluded branch finding, or team-status summary was accessed.
