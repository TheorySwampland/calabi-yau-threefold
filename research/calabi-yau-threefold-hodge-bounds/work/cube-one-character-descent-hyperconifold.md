# Cube-one character descent through a hyperconifold

## Result and scope

A torsion twist can remove a Cartier descent obstruction at a cyclic quotient degeneration. The precise obstruction is a simultaneous restriction problem for characters of the quotient group. Applied to the single \(\mathbb Z/5\)-hyperconifold degeneration of the quintic quotient, it gives a smooth projective **simply connected** strict Calabi–Yau threefold \(W\) with

\[
(h^{1,1}(W),h^{2,1}(W))=(5,20),\qquad
H^3=1,\quad H\text{ integral nef and big},
\qquad h^0(W,H)=1,\quad c_2(W)H=10.
\tag{1}
\]

In particular

\[
\boxed{\mu_{\mathrm{mov}}(W)=1.}
\tag{2}
\]

This is the full minimum over integral big movable classes and all smooth flop models, because the constructed class attains the universal positive-integer lower bound. The entire volume spectrum is not computed.

The unique first divisor is a smooth Godeaux surface disjoint from the exceptional locus of the ample-model contraction. Consequently neither simple connectedness nor torsion-free Picard group excludes the one-section row of the [cube-one trichotomy](cube-one-section-ring-trichotomy.md). The new deduction uses the [accepted quintic-quotient construction](godeaux-cube-one-quintic-quotient.md); its unchanged invariant calculation is not repeated.

This is a divisorial hyperconifold transport result. It is not an optimized-drop counterexample for a small transition and does not determine either minimum in the old \((20,20)\to(18,21)\) pair.

## The exact character obstruction

Let \(\widetilde{\mathcal X}\to\Delta\) be a flat projective family with a fibrewise action of a finite group \(G\), free on every noncentral fibre. Assume the only nontrivial stabilizers in the total space occur at finitely many central orbits. Choose representatives \(p_1,\ldots,p_s\) with stabilizers \(G_j\le G\). Let \(\widetilde{\mathcal L}\) be a \(G\)-linearized relatively ample line bundle. Write

\[
\lambda_j\in G_j^\vee=\operatorname{Hom}(G_j,\mathbb C^*)
\tag{3}
\]

for the character on its fibre at \(p_j\). Changing the linearization by a global character \(\chi\in G^\vee\) changes these characters to \(\lambda_j\chi|_{G_j}\).

**Descent criterion.** A character twist of \(\widetilde{\mathcal L}\) descends to an actual line bundle on the coarse quotient family \(\mathcal X=\widetilde{\mathcal X}/G\) if and only if

\[
(\lambda_1^{-1},\ldots,\lambda_s^{-1})
\in\operatorname{im}\left[
G^\vee\longrightarrow\bigoplus_{j=1}^sG_j^\vee
\right].
\tag{4}
\]

This is descent of the specified equivariant bundle, with no positive tensor power. Necessity follows because stabilizers act trivially on the fibre of the pullback of a coarse-space line bundle. For sufficiency, a trivial stabilizer character permits a local invariant nonvanishing frame: choose a frame nonzero at the point and average over the stabilizer, then extend equivariantly over its finite orbit. Its invariant direct image is locally free of rank one, and the pullback evaluation is an isomorphism. These local descents agree by equivariance. This is the finite-group line-bundle descent criterion, applied also at the singular central points.

On a free fibre, a character twist tensors the descended bundle by the torsion line bundle associated with that character. It therefore leaves its numerical class and volume unchanged. If (4) is solvable, its set of solutions is a coset of the kernel of the displayed restriction map. If there is one orbit and its stabilizer is all of \(G\), exactly one character twist descends. More generally, a single cyclic subgroup of a cyclic group also admits a solution, since every character of the subgroup extends.

For multiple orbits the condition is simultaneous. In particular, if every stabilizer equals the same cyclic group \(G\), all the characters \(\lambda_j\) must agree. One cannot cancel different local characters by independently twisting near different singularities.

## Nef cube-one transport after descent

Suppose the twisted line bundle descends to \(\mathcal A\) on \(\mathcal X\). Finite pullback detects ampleness, so \(\mathcal A\) is relatively ample. Assume the noncentral fibres are smooth strict Calabi–Yau threefolds, the central fibre \(X_0\) has canonical Gorenstein singularities with \(K_{X_0}\simeq\mathcal O_{X_0}\) and \(H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0\), and a smooth projective crepant resolution

\[
g:W\longrightarrow X_0
\tag{5}
\]

exists. This existence is a separate hypothesis; character cancellation alone does not construct a resolution.

If \(A_t=\mathcal A|_{X_t}\) has cube one, then \(A_0\) has cube one by flatness, and

\[
H=g^*A_0\text{ is integral nef and big},
\qquad H^3=1.
\tag{6}
\]

Thus \(\mu_{\mathrm{mov}}(W)=\mu_{\mathrm{mov}}(X_t)=1\). Rationality of the central singularities gives \(g_*\mathcal O_W=\mathcal O_{X_0}\) and vanishing of the higher direct images. Vanishing for positive multiples on the central canonical Calabi–Yau model and on the smooth fibres, followed by cohomology and base change, gives

\[
h^0(W,mH)=h^0(X_0,mA_0)=h^0(X_t,mA_t)
\quad(m>0).
\tag{7}
\]

Their graded section rings form a flat graded family. This asserts preservation of every graded dimension, not constancy of the multiplication law. In particular the row of the cube-one trichotomy is preserved by this transport. If the general row has one section, then (7) and Calabi–Yau Riemann–Roch give \(h^0(W,H)=1\) and \(c_2(W)H=10\).

## An actual single-hyperconifold family

Use the diagonal cyclic action

\[
\sigma[x_0:x_1:x_2:x_3:x_4]
=[x_0:\zeta x_1:\zeta^2x_2:\zeta^3x_3:\zeta^4x_4].
\tag{8}
\]

Take a general invariant quintic \(F_0\) whose \(x_0^5\)-coefficient is zero and whose other pure fifth-power coefficients are nonzero. Set

\[
Q_t=V(F_0+t x_0^5)\subset\mathbb P^4,
\qquad X_t=Q_t/(\mathbb Z/5).
\tag{9}
\]

Choose \(F_0\) so that \(Q_0\) has just an ordinary node at \(p_0=[1:0:0:0:0]\), and its section \(x_0=0\) is smooth. These are nonempty open conditions on the indicated coefficient hyperplane. The following explicit polynomial verifies their nonemptiness:

\[
F_* =x_0^3(x_1x_4+x_2x_3)+x_1^5+x_2^5+x_3^5+x_4^5.
\tag{10}
\]

At \(x_0=0\) its gradient cannot vanish at a projective point. On the chart \(x_0=1\), put \(P=x_1x_4\) and \(Q=x_2x_3\). The gradient equations imply

\[
P+Q=0,\qquad P=25P^4,\qquad Q=25Q^4.
\tag{11}
\]

Substitution gives \(P=Q=0\); the four remaining gradient equations then force \(x_1=x_2=x_3=x_4=0\). The quadratic term there is \(x_1x_4+x_2x_3\), which is nondegenerate. Thus (10) has precisely the asserted node, and its \(x_0=0\) section is the Fermat quintic surface.

For the construction, choose a general \(F_0\) also in the nonempty open set where the projective crepant toric resolution described in [Davies, Section 3.2](https://arxiv.org/pdf/1102.1428#page=14) has smooth strict transform. These open sets intersect because the invariant coefficient hyperplane is irreducible. The explicit polynomial (10) certifies the node and surface conditions; no separate assertion about its particular toric strict transform is required.

Every nonidentity group element fixes only the coordinate points in \(\mathbb P^4\). Exactly \(p_0\) lies on \(Q_0\), and all are avoided by \(Q_t\) for sufficiently small \(t\ne0\). Such noncentral fibres are smooth: the constant term \(t\) smooths the only central node. The quotient \(X_0\) therefore has one \(\mathbb Z/5\)-hyperconifold, and \(X_t\) is the smooth quintic quotient from the accepted construction.

The cited section constructs this single-coordinate degeneration and its smooth crepant toric resolution with Hodge numbers \((5,20)\), and explicitly identifies that family as simply connected. We use this concrete projective construction, not an assertion that an arbitrary quotient singularity has a projective crepant resolution. Write its resolution as \(g:W\to X_0\).

## The surviving polarization and its full ring

The section \(x_0\) trivializes \(\mathcal O_{Q_t}(1)\) near the central fixed point, and it is invariant. Thus the stabilizer acts trivially on that fibre. The standard linearization already satisfies (4), so the family hyperplane bundle descends to a relatively ample **Cartier** bundle \(\mathcal A\) on the quotient family. Its general fibre is the cube-one, one-section polarization.

Equations (6)–(7) now prove (1)–(2). The first divisor on \(W\) is exactly the unchanged surface

\[
S=\big(Q_0\cap\{x_0=0\}\big)/(\mathbb Z/5).
\tag{12}
\]

It avoids the hyperconifold point, so its inverse image is disjoint from the entire exceptional locus. It is a smooth Godeaux surface, with \(K_S=H|_S\) ample, \(K_S^2=1\), and \(p_g(S)=q(S)=0\). Its fundamental group is \(\mathbb Z/5\), while \(\pi_1(W)=0\). This is consistent with \(H\) being nef and big: it has degree zero on the exceptional curves and is not ample on \(W\).

The entire ring is also explicit:

\[
R(W,H)=R(X_0,A_0)
=\left(\mathbb C[x_0,x_1,x_2,x_3,x_4]/(F_0)\right)^{\mathbb Z/5}.
\tag{13}
\]

Equality on the left follows from \(g_*\mathcal O_W=\mathcal O_{X_0}\); equality on the right follows from equivariant descent and the full section ring of a quintic hypersurface. Invariants are exact in characteristic zero. Thus the invariant generators from the accepted quotient calculation still generate this ring, with the new invariant quintic relation \(F_0\). Formula (13) identifies the multiplication, not just the Hilbert function. The nearby rings replace \(F_0\) by \(F_0+t x_0^5\).

Since \(W\) is simply connected, its integral \(H^2\), and therefore its Picard group, have no torsion. The torsion twist used to select a descended polarization on the smoothing side need not survive as torsion after the divisorial transition. Cube one makes the surviving class \(H\) primitive in the free divisor lattice.

## What the obstruction does and does not exclude

For the quintic action, the five character twists of the hyperplane bundle have different fibre characters at each coordinate fixed point. Exactly one twist descends when only one coordinate point enters the central fibre. If two different coordinate fixed points enter, their two hyperplane fibre characters differ, and no single twist cancels both. This is an exact obstruction to descent of this inherited hyperplane class up to all character twists.

It does not exclude a different cube-one class on a resolution. The old compact pair likewise requires control of all movable classes, not only an inherited polarization. The contribution here is the simultaneous-character criterion and its concrete consequence: the one-section branch survives a projective resolution that kills the fundamental group, with full movable minimum still one. Simple connectedness and absence of Picard torsion therefore cannot close that remaining branch by themselves.

Only the new central singularity calculation and the document's local consistency checks were performed for this note. The accepted quotient ring and earlier spectrum computations were not rerun. The general descent and transport deductions await independent mathematical review.
