# Equivariant Fano extension and a rank-one obstruction

Date: 2026-10-14. Status: complete quotient construction and explicit example, pending independent review. This gives an actual canonical Fano presentation in a case where every ample-bundle presentation on a smooth ambient is obstructed.

## Quotient construction

Let $Y$ be a smooth projective Fano fourfold, let $X\in|-K_Y|$ be a smooth divisor, and let a finite group $G$ act on the pair $(Y,X)$ freely on $X$. Put

$$
W=Y/G,\qquad Z=X/G.
$$

Then $Z$ is a smooth strict Calabi–Yau threefold and is an ample anticanonical Cartier divisor in $W$. The fourfold $W$ has canonical Gorenstein quotient singularities, all isolated and disjoint from $Z$. In particular, this is an actual presentation in the bounded [canonical Fano extension class](ample-fourfold-extension.md).

First, $X$ is strict Calabi–Yau by adjunction and the divisor sequence. Since $X\to Z$ is finite étale, pullback injects $H^i(Z,\mathcal O_Z)$ into $H^i(X,\mathcal O_X)$. Thus $h^1(Z,\mathcal O_Z)=h^2(Z,\mathcal O_Z)=0$. Hirzebruch–Riemann–Roch and étaleness give

$$
\chi(\mathcal O_Z)=\frac{\chi(\mathcal O_X)}{|G|}=0.
$$

Consequently $h^3(Z,\mathcal O_Z)=1$. Equivalently, $G$ fixes the holomorphic volume form of $X$, which descends to a nowhere-vanishing volume form on $Z$.

The residue sequence

$$
0\longrightarrow K_Y\longrightarrow K_Y(X)\longrightarrow K_X\longrightarrow0
$$

induces an equivariant isomorphism on global sections: $H^0(K_Y)=0$ and $H^1(K_Y)=0$. Hence the invariant volume form on $X$ lifts to a $G$-invariant meromorphic four-form $\Omega$ on $Y$ with divisor exactly $-X$.

The fixed locus of each nonidentity element is disjoint from $X$. It is finite, because every positive-dimensional closed subvariety of a projective variety meets an ample divisor. At a fixed point $y$, the form $\Omega$ is holomorphic and nonzero. Evaluating its invariance at $y$ shows that the stabilizer acts on $T_yY$ through $\mathrm{SL}(4,\mathbf C)$. Finite actions are analytically linearizable, so the quotient singularities are Gorenstein and canonical. Concretely, determinant one makes each nonidentity age a positive integer, and the Reid–Tai criterion applies; see [Reid, *Young person's guide to canonical singularities*, §4, especially (4.11)](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf).

The quotient is étale near $X$, so $Z$ is a smooth Cartier divisor there. Off $Z$ its divisor is empty and hence Cartier as well. Thus $Z$ is globally Cartier. Its pullback is $X$, so ampleness descends under the finite quotient. Finally, $\Omega$ descends on the quotient smooth locus and has divisor $-Z$. Since the quotient is normal and has no codimension-one ramification, this proves

$$
K_W\sim-Z.
\tag{1}
$$

This also checks the global Cartier canonical class, rather than only its local indices.

## Group-order and polarization bound

The projection formula gives

$$
(-K_Y)^4=|G|(-K_W)^4.
\tag{2}
$$

The number $(-K_W)^4$ is a positive integer because $-K_W$ is ample Cartier. Consequently

$$
|G|\mid(-K_Y)^4,\qquad |G|\le(-K_Y)^4.
\tag{3}
$$

In particular, the finite group orders in this construction are bounded uniformly as $Y$ varies over smooth Fano fourfolds. If $\rho(Y)=1$, the degree theorem of [Hwang, *On the degrees of Fano four-folds of Picard number 1*](https://doi.org/10.1515/CRLL.2003.023) gives $|G|\le625$.

The quotient threefold has the concrete ample polarization

$$
A=(-K_W)|_Z,\qquad A^3=(-K_W)^4=\frac{(-K_Y)^4}{|G|}.
\tag{4}
$$

Thus the bounded-polarization argument already recorded in the unit applies directly to every quotient. This conclusion does not require a choice of equivariant primitive polarization on $Y$ or a descent of the entire Picard group.

## Free quintic quotient

For a smooth quintic $X\subset\mathbf P^4$, every automorphism preserves the ample generator $\mathcal O_X(1)$ of $\operatorname{Pic}(X)$ and therefore acts projectively on its complete five-dimensional section space. The restriction map from $H^0(\mathbf P^4,\mathcal O(1))$ is an isomorphism, so the automorphism extends to $\mathbf P^4$. Hence every freely acting finite group on a smooth quintic satisfies the hypotheses above with $Y=\mathbf P^4$; equivariant extension is automatic in this case.

Equations (2)–(3) imply $|G|\mid625$. Étale multiplicativity of the Euler characteristic gives $|G|\mid200$, since a quintic has Euler number $-200$. Hence

$$
|G|\mid25.
\tag{5}
$$

For a concrete rank-one example, let

$$
X=(x_0^5+x_1^5+x_2^5+x_3^5+x_4^5=0)\subset\mathbf P^4
$$

and let $G\simeq\mathbf Z/5$ act by

$$
[x_0:x_1:x_2:x_3:x_4]\longmapsto
[x_0:\zeta x_1:\zeta^2x_2:\zeta^3x_3:\zeta^4x_4].
$$

Every nonidentity element has only the five coordinate points as projective fixed points, and none lies on $X$. Thus the action is free. The linearized hyperplane bundle descends to an ample line bundle $H$ on $Z=X/G$. Finite étale pullback and the tangent-bundle Chern calculation give

$$
H^3=1,\qquad c_2(Z)H=10,\qquad e(Z)=-40,
\qquad (h^{1,1}(Z),h^{2,1}(Z))=(1,21).
\tag{6}
$$

In detail, the quintic has $h^{1,1}=1$, $c_2(X)=10h^2$, $c_3(X)=-40h^3$, and $h^3=5$. Divide its Chern numbers by five and use invariant cohomology for $h^{1,1}$. The cube $H^3=1$ also proves that $H$ is primitive modulo torsion.

The quotient is a familiar member of the free-quintic-quotient class; an explicit primary treatment of these actions appears in [Braun–Brelidze–Douglas–Ovrut, *Calabi–Yau metrics for quotients and complete intersections*](https://arxiv.org/pdf/0712.3563). The construction and invariants used here have been checked directly above.

Its actual weaker presentation is

$$
Z\in|-K_W|,\qquad W=\mathbf P^4/G,
\qquad (-K_W)|_Z=5H,\qquad (-K_W)^4=125.
\tag{7}
$$

The five ambient quotient singularities are disjoint from $Z$. Thus allowing a canonical Gorenstein ambient gives a genuine geometric presentation of this rank-one threefold.

## Primitive cohomological extension

The same example also satisfies the new [negative-weight integration criterion](negative-weight-extension-integration.md) for its primitive polarization $H$, rather than only the normal class $5H$ in (7). Namely,

$$
H^1(Z,\Omega_Z^1\otimes H^k)=0\quad(k\ge1),
\qquad H^1(Z,T_Z\otimes H^{-1})\ne0.
\tag{8}
$$

To check the first assertion, work upstairs on the quintic with $h=\mathcal O_X(1)$. The Euler sequence gives $H^2(\mathbf P^4,\Omega_{\mathbf P^4}^1(a))=0$ for every integer $a$, and $H^1(\mathbf P^4,\Omega_{\mathbf P^4}^1(k))=0$ for $k\ge1$. Restricting to $X$ through the hypersurface sequence gives $H^1(X,\Omega_{\mathbf P^4}^1(k)|_X)=0$. The conormal sequence and $H^1(X,h^a)=H^2(X,h^a)=0$ for every $a$ then give $H^1(X,\Omega_X^1(k))=0$. Taking $G$-invariants proves the first part of (8).

The twisted tangent sequence and the Euler sequence identify

$$
H^1(X,T_X(-1))\simeq
\frac{\mathbf C[x_0,\ldots,x_4]_4}
{\langle x_0^4,x_1^4,x_2^4,x_3^4,x_4^4\rangle}.
$$

The monomial $x_0^2x_1x_4$ has character zero for the displayed $G$-action and is nonzero in this quotient. The equivariant tangent sequence therefore supplies a nonzero invariant class. Finite étale descent proves the second part of (8).

The integration criterion now produces a normal canonical Gorenstein Fano fourfold $W'$ containing the same $Z$ as an ample anticanonical Cartier divisor with normal bundle $H$. In particular $(-K_{W'})^4=H^3=1$. This is a concrete nonempty application of that criterion. The ambient $W'$ cannot be smooth, by the Picard-torsion obstruction below.

## Why a smooth ample-bundle presentation is impossible

An entire regular threefold zero locus of an ample bundle on a smooth projective ambient has torsion-free Picard group. Indeed, [the integral ample-bundle Lefschetz and adjunction argument](ample-bundle-zero-locus-bound.md) gives an isomorphism $\operatorname{Pic}(Y)\simeq\operatorname{Pic}(X)$ and makes $Y$ smooth Fano. Smooth Fano varieties are simply connected, so $H^2(Y,\mathbf Z)$ is torsion-free by the universal coefficient theorem. Kodaira vanishing and the exponential sequence identify this group with $\operatorname{Pic}(Y)$.

For the quotient (6), $\operatorname{Pic}(Z)$ has a nontrivial element of order five. One direct construction is the line bundle associated with a nontrivial character of the étale $G$-cover $X\to Z$. It cannot be trivial: a trivialization would give a nowhere-vanishing regular function on the connected projective variety $X$ transforming by that nontrivial character, whereas every such function is constant. Its fifth power is trivial. Equivalently, the quintic is simply connected and $\pi_1(Z)=\mathbf Z/5$, which supplies the same torsion in $H^2(Z,\mathbf Z)$.

Therefore this primitive Picard-rank-one strict Calabi–Yau threefold admits no ample-bundle presentation on any smooth projective ambient, in any rank. The obstruction persists throughout every connected smooth proper deformation: integral cohomology and its torsion are locally constant, and strictness identifies the Picard group with integral second cohomology.

Only the established integral cohomology theorem is used for this obstruction. No homotopy Lefschetz theorem for an arbitrary ample bundle is assumed.

The example does not obstruct a presentation of its simply connected cover, nor an ambient with canonical singularities. Conversely, the quotient construction does not show that an arbitrary group action on a Calabi–Yau threefold extends to a chosen Fano ambient. It gives a precise closure mechanism for equivariant Fano extensions, and the quintic case supplies an actual rank-one family where the weaker presentation exists automatically while the smooth ample-bundle presentation is impossible.
