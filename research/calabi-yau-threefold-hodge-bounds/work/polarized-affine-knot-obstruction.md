# Polarized affine knot obstruction

Research date: 2026-10-12. This note gives a geometric restriction on a closed discriminant cycle which goes beyond its abstract meridian representation. For a polarized integral-affine three-sphere with only ordinary focus-focus edge singularities, the discriminant link must have meridional rank at least four. Its linear holonomy is irreducible over the reals. A single torus knot is also impossible, regardless of its bridge number. These are deductions under the explicit affine and Legendre-duality hypotheses below; they do not classify all possible discriminant links or prove a general Calabi–Yau Hodge bound.

The new ingredient is a positive-volume obstruction to radiant affine holonomy. Combining it with the dual affine structure supplied by a convex multivalued piecewise-linear polarization excludes all knots of bridge number at most three, including hyperbolic knots in that class. The earlier compact invariant-covector result in [affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md) is used as established input.

## Geometric hypothesis

Let \(B\) be a closed oriented topological three-manifold homeomorphic to \(S^3\). Let \(\Delta\subset B\) be a finite tame link, and put \(M=B\setminus\Delta\). Assume the following.

* The regular region \(M\) has an integral-affine structure with oriented linear holonomy \(\rho:G=\pi_1(M)\to\operatorname{SL}(V)\), where \(V\cong\mathbb R^3\).
* Every point of \(\Delta\) has the ordinary focus-focus-times-interval model. The usual curved-edge variant is also allowed: in a local chart the singular curve is \((\tau(s),0,s)\), and the shear fixes the plane \(x_2=0\). There are no trivalent vertices or other singularities.
* There is a finite compatible toric polyhedral decomposition \(\mathscr P\) and a strictly convex integral multivalued piecewise-linear function \(\varphi\). The maximal cells are bounded full-dimensional affine polytopes; \(\Delta\) has codimension at least two and is disjoint from their interiors.
* The discrete Legendre dual \((\check B,\check{\mathscr P},\check\varphi)\) has the same topological pair \((B,\Delta)\), contragredient linear holonomy, and the same permitted edge models.

The last condition states the precise use of polarization. Discrete Legendre duality preserves the topological pair and dualizes holonomy; see Castaño-Bernard–Matessi, [*Conifold transitions via affine geometry and mirror symmetry*, §2.8](https://msp.org/gt/2014/18-3/gt-v18-n3-p12-p.pdf), and [*Lagrangian 3-torus fibrations*, p. 510](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/763-JDG-81-3-A2-castano.pdf). The latter paper gives the straight and curved edge models in Examples 3.8–3.9. The hypothesis is to be checked when applying this result to a degeneration; a toric complement with an abstract local system does not by itself supply it.

Write the affine holonomy as

\[
h(g)(x)=\rho(g)x+b(g),\qquad
b(gh)=b(g)+\rho(g)b(h).
\tag{1}
\]

Its radiance class is \([b]\in H^1(G,V_\rho)\). Vanishing of \([b]\) means exactly that the affine holonomy has a common fixed point, a property called radiant holonomy.

For every based meridian \(\mu\), the local edge model gives

\[
T_\mu=\rho(\mu)=I+u_\mu\otimes n_\mu,
\qquad n_\mu(u_\mu)=0,
\qquad \operatorname{rank}(T_\mu-I)=1.
\tag{2}
\]

The affine meridian fixes an affine hyperplane. Equivalently,

\[
b(\mu)\in\operatorname{im}(T_\mu-I)=\mathbb R u_\mu.
\tag{3}
\]

Conjugating the local holonomy to the chosen base point preserves this property.

## Positive volume prevents radiant holonomy

**Lemma.** Let a closed oriented integral-affine \(n\)-manifold with singularities admit a finite polyhedral decomposition into bounded full-dimensional affine polytopes, with singular set of codimension at least two and no singularity in a maximal-cell interior. If the linear holonomy preserves volume, the affine holonomy cannot have a common fixed point.

**Proof.** Suppose the affine holonomy fixes \(p\). On the developing space the vector field \(R(x)=x-p\) is equivariant, so it descends to the regular region. Let \(\Omega\) be its positive parallel affine volume form. On each maximal cell \(\sigma\), the field has the form \(R_\sigma(x)=x-p_\sigma\), extending affinely to the closed polytope. Put

\[
\beta_\sigma=\frac1n\iota_{R_\sigma}\Omega_\sigma.
\]

Then \(d\beta_\sigma=\Omega_\sigma\). At a regular point of a common codimension-one face, the two restrictions of \(\beta\) agree because both represent the same field and volume form. Their oriented face integrals therefore cancel. The singular subset of a face has measure zero; it does not change this cancellation. If necessary, subdivide a face along the finitely many affine transition regions before integrating. Ordinary Stokes on each polytope gives

\[
0<\sum_{\sigma\in\mathscr P^{[n]}}
\operatorname{Vol}_{\mathrm{aff}}(\sigma)
=\sum_{\sigma\in\mathscr P^{[n]}}
\int_{\partial\sigma}\beta_\sigma
=0,
\tag{4}
\]

a contradiction. \(\square\)

This proof uses the actual finite affine polytope geometry. It requires neither a complete developing map nor a convergence assertion for tubes around the discriminant. Applied to the present three-sphere, it gives

\[
\boxed{[b]\ne0.}
\tag{5}
\]

## Polarization removes invariant vector

The compact invariant-covector theorem from [affine-cycle-radiance-obstruction.md](affine-cycle-radiance-obstruction.md) gives

\[
(V^*)^G=0.
\tag{6}
\]

For clarity, its relevant mechanism is local and topological. A parallel covector \(\alpha\) pairs with the translation cocycle to give an ordinary real character \(g\mapsto\alpha(b(g))\). Equation (3) and \(\alpha(T_\mu-I)=0\) make this character vanish on all meridians, which generate the link group. Thus \(\alpha\) integrates to a single-valued affine function on \(M\). In the edge model this extends across \(\Delta\) as a nonconstant affine function of the two monodromy-invariant coordinates. It has no local maximum, contradicting compactness. The same argument works in the curved-edge variant: the invariant coordinates remain \(x_2,s\).

Apply the same result to the Legendre dual. Its cotangent local system is the original tangent local system, so

\[
\boxed{V^G=(V^*)^G=0.}
\tag{7}
\]

**Proposition.** Under the geometric hypothesis, \(\rho\) is irreducible over \(\mathbb R\).

**Proof.** If \(\rho\) preserves a real line, every meridian acts on it with eigenvalue one, because meridians are unipotent. Meridians generate \(G\), so the line consists of globally fixed vectors, contradicting (7). If \(\rho\) preserves a plane, each meridian acts trivially on the one-dimensional quotient. This gives a nonzero globally invariant covector, again contradicting (7). These are all possible proper nonzero invariant subspaces in dimension three. \(\square\)

Thus irreducibility is a necessary consequence of the actual polarized affine geometry here; it is not an optional choice of an abstract representation.

## Meridional rank bound

Let \(\mu_1,\ldots,\mu_m\) be any meridional generating set for \(G\). Define the vector space

\[
Z^1_{\mathrm{par}}(G,V_\rho)
=\{c\in Z^1(G,V_\rho):
c(\mu_i)\in\operatorname{im}(T_i-I)\text{ for every }i\}.
\tag{8}
\]

A cocycle is determined by its values on a generating set. Since each permitted value in (8) belongs to a one-dimensional space,

\[
\dim Z^1_{\mathrm{par}}(G,V_\rho)\le m.
\]

All coboundaries belong to (8). Their dimension is \(\dim V-\dim V^G=3\), by (7). Consequently

\[
\dim H^1_{\mathrm{par}}(G,V_\rho)
\le m-3,
\qquad
H^1_{\mathrm{par}}:=Z^1_{\mathrm{par}}/B^1.
\tag{9}
\]

The actual radiance cocycle belongs to (8), by (3), and its class is nonzero, by (5). Therefore

\[
\boxed{m\ge4.}
\tag{10}
\]

Equivalently, the meridional rank of the entire discriminant link satisfies

\[
\boxed{\mu(\Delta)\ge4.}
\tag{11}
\]

There is also a direct geometric proof when \(m\le3\). Write the affine fixed hyperplane of \(h(\mu_i)\) as \(n_i(x)+c_i=0\). Since \(V^G=\bigcap_i\ker n_i=0\), at least three normals are necessary. If there are exactly three, they are independent, so the three affine hyperplanes meet in one point. This point is fixed by every generator and hence by the entire affine holonomy, contradicting the volume lemma.

The same argument in dimension \(n\), assuming no invariant vector and affine fixed points for the chosen generators, gives

\[
\sum_i\operatorname{rank}(T_i-I)\ge n+1.
\tag{12}
\]

This generalization follows by replacing the right side \(m\) in the cocycle estimate by the sum of the permitted image dimensions.

For a link, meridional rank is at most bridge number: a bridge diagram supplies a meridional generating set. This direction is elementary and does not use the meridional-rank conjecture; see Baader–Blair–Kjuchukova, [*Coxeter groups and meridional rank of links*, §1](https://link.springer.com/article/10.1007/s00208-020-02124-z). Thus (11) excludes every entire discriminant link of bridge number at most three. In particular it excludes all two-bridge knots, all three-bridge knots, and their hyperbolic members.

Without Legendre duality, (6) alone still excludes a group generated by two meridians. Indeed, the subspace \(U=\operatorname{im}(T_1-I)+\operatorname{im}(T_2-I)\) has dimension at most two; both generators act trivially on \(V/U\). A nonzero covector annihilating \(U\) would be globally invariant. The improvement from three required meridians to four uses both polarization and positive affine volume.

## Central peripheral obstruction

The irreducibility conclusion also controls a different class, independently of its meridional rank.

**Lemma.** If \(\rho:G\to\operatorname{SL}_3(\mathbb R)\) is irreducible, every central element of \(G\) acts trivially under any affine holonomy with linear part \(\rho\).

**Proof.** If \(z\) is central, \(\rho(z)\) has a real eigenvalue because its dimension is odd. The corresponding real eigenspace is nonzero and \(G\)-invariant. Irreducibility forces \(\rho(z)=aI\), and determinant one gives \(a=1\). Thus \(h(z)\) is a translation. Commutation with all \(h(g)\) forces its translation vector to belong to \(V^G=0\), so \(h(z)=1\). \(\square\)

Let \(K\) be a component of \(\Delta\), with peripheral meridian \(\mu\) and longitude \(\lambda\). Suppose a central element has a peripheral expression

\[
z=\mu^a\lambda^q,\qquad q\ne0.
\tag{13}
\]

For the ordinary edge model, the quotient

\[
Q=\ker(T_\mu-I)/\operatorname{im}(T_\mu-I)
\]

is the one-dimensional affine direction along the edge. The same remains true for the curved variation, by projecting \((\tau(s),0,s)\) to \(s\). A closed oriented edge has a nonzero translation period in this direction: it is the positive affine length of the circle. The meridian has zero translation in this quotient. Equation (13) and \(h(z)=1\) would force \(q\) times the longitude period to vanish, a contradiction.

**Corollary.** A polarized three-sphere satisfying the geometric hypothesis cannot have a single torus knot as its entire discriminant.

**Proof.** For a nontrivial \((r,s)\)-torus knot, its group and peripheral system can be written

\[
G=\langle u,v\mid u^r=v^s\rangle,
\qquad z=u^r=v^s\in Z(G),
\qquad\lambda=z\mu^{-rs}.
\tag{14}
\]

See Berest–Samuelson, [*Affine cubic surfaces and character varieties of knots*, §5, equations (5.1)–(5.2)](https://arxiv.org/html/1610.08947#S5). Equation (14) is the case \(q=1\) of (13). The unknot was already excluded by (11). Changing orientations or taking a mirror only changes the signs in the peripheral expression, and does not remove the contradiction. \(\square\)

The criterion (13) is useful more generally whenever a central regular-fibre element of a Seifert-fibred complement has a nonzero longitude coefficient. Its application requires the stated global centrality; a central element of one JSJ piece need not be central in the full link group.

## Period obstruction after amalgamation

Irreducibility also does not erase a longitude obstruction inherited separately from connected-sum blocks. The following observation applies to proposed affine holonomy, even when the combined linear representation has no invariant vector or covector.

Suppose a knot group is an amalgam of block groups \(G_j\) along a common meridian \(\mu\), and its longitude is \(\lambda=\lambda_1\cdots\lambda_k\). Let \(N=\rho(\mu)-I\) have rank one and square zero. Assume for each block that

* \(\rho(\lambda_j)=I\);
* \(\lambda_j\) is nullhomologous in \(G_j\) and commutes with \(\mu\);
* there is a \(G_j\)-invariant covector \(\alpha_j\) whose restriction induces an isomorphism \(\ker N/\operatorname{im}N\to\mathbb R\).

For any translation cocycle \(b\), peripheral commutation gives

\[
Nb(\lambda_j)=0.
\]

The map \(\alpha_j b:G_j\to\mathbb R\) is an ordinary character. It kills \(\lambda_j\), so

\[
b(\lambda_j)\in\ker N\cap\ker\alpha_j
=\operatorname{im}N.
\]

Since all block longitudes have trivial linear holonomy, the cocycle identity gives

\[
b(\lambda)=\sum_jb(\lambda_j)\in\operatorname{im}N.
\tag{15}
\]

Thus the total longitude has zero period in the singular tangent quotient and cannot describe a closed ordinary affine edge. Conjugating individual blocks by matrices centralizing \(\rho(\mu)\) preserves these hypotheses, even if the combined representation becomes irreducible.

This applies to the connected-sum square-knot blocks considered in the earlier affine-radiance note. It does not automatically pass through an epimorphism from a hyperbolic knot group: a translation cocycle on the source need not descend through that epimorphism. No such descent is asserted here.

## Remaining geometric problem

These results substantially narrow a proposed single-cycle construction. Any remaining example must have meridional rank at least four, irreducible real linear holonomy, nonzero radiance, and a compatible convex multivalued piecewise-linear polarization. A prime hyperbolic knot of sufficiently large meridional rank is not excluded by the argument above.

The inequalities concern the complement of the entire discriminant. They do not bound the number of circle components, rule out linked-circle models such as the Schoen construction, or bound twisted cohomology once the meridional rank is allowed to grow. No assertion is made that every projective semistable degeneration, or every toric complement in the localization theorem, admits the global affine and dual affine structures required here. Identifying those structures remains part of any application to the general Hodge-bound problem.
