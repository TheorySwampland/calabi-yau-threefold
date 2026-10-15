# Null forms exclude isolated crepant defect

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. The argument uses a reflexive Koszul complex and the completed endpoint vanishing theorem. It does not impose local freeness on the reflexive differential sheaves, and it keeps the ordinary image ideal of the contraction map.

Batch-thirty-three update: [the elliptic zero-twist theorem](elliptic-zero-twist-torsion.md) forces the twist restricted to every smooth-locus elliptic zero curve to be torsion. A nonzero radical restriction must cancel a positive multiple of D there. On a smooth endpoint with zero radical, the forms have no zero, Bott excludes one-forms and only (n1,n2)=(0,0),(0,1) remain. ADE-locus zeros and the form-free branch remain open.

## Statement

Let $g:X\to Y$ be the canonical endpoint of [null-prime wall elimination](null-prime-wall-elimination.md). Thus $X$ is a smooth simply connected projective Calabi–Yau threefold, $Y$ is projective, $\mathbf Q$-factorial and canonical, $g$ is crepant, and $K_Y\sim0$. The nef Cartier class $D$ satisfies

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad \kappa(Y,D)=-\infty,
$$

is cohomologically $1$-ample, and has $D^2T>0$ for every prime divisor $T\subset Y$. Put

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,
\qquad W=\mathbf RD+R.
$$

Suppose there is a nonzero section

$$
\sigma\in H^0\bigl(Y,\Omega_Y^{[p]}(B)\bigr),
\qquad p\in\{1,2\},\quad B\in\operatorname{Pic}(Y),\quad D^2B=0.
\tag{1}
$$

Then:

* The ordinary contraction-zero scheme $Z_\sigma$, defined below, is either empty or a pure Cohen–Macaulay curve. Its fundamental cycle is $D$-null and $\chi(\mathcal O_{Z_\sigma})=0$.
* Its reduced support is a disjoint union of smooth elliptic null curves. Each lies entirely in $Y_{\mathrm{reg}}$ or entirely in the singular locus.
* The variety $Y$ has no isolated singular point.
* Consequently the exceptional point contribution vanishes:

    $$
    \boxed{\sum_{y\in\operatorname{Sing}(Y)_{\mathrm{isol}}}r_y=0,
    \qquad e(X)=0,\qquad h^{2,1}(X)=\rho(X).}
    \tag{2}
    $$

Here $r_y$ is the number of exceptional surface components over $y$. In particular, a positive exceptional Euler contribution at this endpoint forces the completely empty form pattern

$$
\boxed{e(X)>0\quad\Longrightarrow\quad n_1=n_2=0,}
\tag{3}
$$

with $n_p$ as in [null-twisted foliation patterns](null-twisted-foliation-patterns.md).

For $p=1$, the induced rank-two foliation has a locally free tangent sheaf on $Y_{\mathrm{reg}}$, including along its singular curve. Thus its nonfree punctual defect is absent on the smooth locus. This does not assert local freeness across an ADE singular curve of the ambient space.

## Accepted endpoint input

The following completed results are used without reopening their proofs.

1. [Null-twisted foliation patterns](null-twisted-foliation-patterns.md) places every occupied degree $B$ in $W$, and proves that the induced section has no divisorial zero on $Y$. There are only finitely many nonzero section spaces $H^0(Y,\Omega_Y^{[p]}(A))$ with $D^2A=0$, for $p=1,2$. A nontrivial scalar line bundle of zero $D^2$-degree has no section.
2. [Reflexive cotangent duality](reflexive-cotangent-duality-defect.md) makes $\Omega_Y^{[1]}$ and $\Omega_Y^{[2]}$ maximal Cohen–Macaulay, identifies their duals using the volume form, and gives zero Euler characteristic for all twists $mD+M$ with $M$ an integral Cartier radical class.
3. [Actual null curves](actual-null-curve-constraints.md) says that every one-dimensional $D$-null closed subscheme has nonnegative structure-sheaf Euler characteristic and that every actual null curve is annihilated by $R$.
4. [Elliptic null-curve separation](elliptic-null-curve-separation.md) makes every integral $D$-null curve smooth elliptic, makes distinct such curves disjoint, and says that a null curve meeting the smooth locus avoids the entire singular locus.
5. [ADE local triviality](ade-singular-curve-local-triviality.md) identifies the positive-dimensional singular strata with ADE surface products over smooth elliptic curves. The remaining singular points are isolated. [Projective crepant rigidity](projective-crepant-rigidity-euler.md) gives $e(X)=2\sum_y r_y$.

Only the first four inputs enter the zero-scheme and isolated-point arguments. The fifth converts their conclusion into (2).

## Acyclicity for every fixed null twist

For every integral Cartier class $C\in W$ and $0\le p\le3$,

$$
\chi\bigl(Y,\Omega_Y^{[p]}(C)\bigr)=0,
\qquad
H^i\bigl(Y,\Omega_Y^{[p]}(mD+C)\bigr)=0
\quad(m\gg0, i\ge0).
\tag{4}
$$

As usual, $\Omega_Y^{[0]}=\Omega_Y^{[3]}=\mathcal O_Y$ after choosing a volume form. The threshold in (4) may depend on $C$ and $p$.

First explain the small lattice issue in the Euler assertion. The span $W$ is rational. For any Cartier $C\in W$, a positive multiple $qC$ is an integral combination of $D$ and integral Cartier radical classes. Numerical equivalence is injective on $\operatorname{Pic}(Y)$ at this endpoint, so the combination is also a line-bundle equality. The accepted Euler vanishing applies to every multiple $kqC$. For a fixed coherent sheaf, Euler characteristic under powers of any line bundle is a polynomial in its exponent. Its vanishing at all multiples of $q$ therefore gives its vanishing at exponent one. This proves the assertion for $p=1$. Maximal Cohen–Macaulay duality gives it for $p=2$, and scalar Riemann–Roch gives it for $p=0,3$ because the cubic and Chern functional vanish on $W$.

Cohomological $1$-ampleness gives the vanishing in degrees at least two for each fixed sheaf $\Omega_Y^{[p]}(C)$. The classes $mD+C$ are distinct, belong to the zero-$D^2$ lattice, and eventually avoid all the finitely many occupied differential degrees. Thus their degree-zero cohomology vanishes for $p=1,2$. Scalar section vanishing gives the same result for $p=0,3$. The Euler assertion then kills degree-one cohomology. This proves (4) for every sufficiently large integer $m$, rather than just a subsequence.

## The ordinary contraction-zero scheme

Fix the volume form $\Omega$. If $p=1$, write $\alpha=\sigma$ and define

$$
\mathcal I_\alpha
=\operatorname{im}\bigl(
\mathcal T_Y(-B)\xrightarrow{\ \alpha\ }\mathcal O_Y
\bigr).
\tag{5}
$$

If $p=2$, write $\sigma=\iota_v\Omega$ with $v\in H^0(Y,\mathcal T_Y(B))$ and define

$$
\mathcal I_v
=\operatorname{im}\bigl(
\Omega_Y^{[1]}(-B)\xrightarrow{\ \iota_v\ }\mathcal O_Y
\bigr).
\tag{6}
$$

Set $Z_\sigma=V(\mathcal I_\sigma)$. These are ordinary coherent image ideals. No saturation or reflexive hull is applied to either ideal or quotient. Thus an isolated or embedded zero-dimensional contribution, if present, remains in $\mathcal O_{Z_\sigma}$.

On the smooth locus these definitions are the usual zero schemes of the one-form or vector field. Their absence of divisorial zeros, together with normality of $Y$, gives

$$
\dim Z_\sigma\le1.
\tag{7}
$$

Singular points of $Y$ can contribute additional support to (5) or (6); normality confines that support to codimension at least two.

## Reflexive Koszul complex

For a one-form, use the cohomologically indexed complex

$$
K_\alpha^\bullet:
\mathcal O_Y
\xrightarrow{\alpha\wedge}
\Omega_Y^{[1]}(B)
\xrightarrow{\alpha\wedge}
\Omega_Y^{[2]}(2B)
\xrightarrow{\alpha\wedge}
\mathcal O_Y(3B),
\tag{8}
$$

in degrees zero through three. Exterior multiplication is defined on $Y_{\mathrm{reg}}$ and extends to the reflexive targets. The square is zero because it is zero on the smooth locus and the target is torsion-free. The last cokernel is

$$
\mathcal H^3(K_\alpha^\bullet)=\mathcal O_{Z_\alpha}(3B).
\tag{9}
$$

For a vector field, use

$$
K_v^\bullet:
\mathcal O_Y
\xrightarrow{\iota_v}
\Omega_Y^{[2]}(B)
\xrightarrow{\iota_v}
\Omega_Y^{[1]}(2B)
\xrightarrow{\iota_v}
\mathcal O_Y(3B),
\tag{10}
$$

again in degrees zero through three, where the first copy of $\mathcal O_Y$ is $\Omega_Y^{[3]}$. Its last cokernel is $\mathcal O_{Z_v}(3B)$.

Both complexes are exact on $Y\setminus Z_\sigma$, including at any singular point in that open set. Indeed, where the image ideal is the unit ideal, a local contraction partner can be chosen with pairing one. Contraction by that partner is a contracting homotopy for (8), while exterior multiplication by the partner is a contracting homotopy for (10). The homotopy identity holds on the smooth locus and extends to each reflexive term. Consequently

$$
\operatorname{Supp}\mathcal H^b(K_\sigma^\bullet)
\subseteq Z_\sigma,
\qquad
\dim\operatorname{Supp}\mathcal H^b(K_\sigma^\bullet)\le1.
\tag{11}
$$

This argument does not assert exactness at a point of $Z_\sigma$ and does not replace the complex by exterior powers of a locally free bundle.

Twist (8) or (10) by $\mathcal O_Y(mD+C)$, with an arbitrary fixed Cartier $C\in W$. Every term is acyclic for sufficiently large $m$, by (4) applied to the four fixed twists $C+jB$. Hence the entire hypercohomology vanishes.

The homology-sheaf spectral sequence is

$$
E_2^{a,b}
=H^a\bigl(Y,\mathcal H^b(K_\sigma^\bullet)(mD+C)\bigr)
\Longrightarrow
\mathbb H^{a+b}\bigl(Y,K_\sigma^\bullet(mD+C)\bigr)=0.
\tag{12}
$$

By (11), the only possible columns are $a=0,1$. Every differential $d_r$, for $r\ge2$, has horizontal displacement $r$, so no source and target can both lie in those columns. Thus $E_2=E_\infty$. Each term is a graded piece of the zero abutment, proving

$$
\boxed{
H^a\bigl(Y,\mathcal H^b(K_\sigma^\bullet)(mD+C)\bigr)=0
\quad(a\ge0,\ m\gg0).
}
\tag{13}
$$

In particular, every Koszul homology sheaf is separately acyclic after these twists. There is no cancellation between two nonzero homology sheaves in this step.

## Purity and the elliptic zero curve

Apply (13) to the last cokernel and take $C=-3B$. It gives

$$
H^a\bigl(Z_\sigma,\mathcal O_{Z_\sigma}(mD)\bigr)=0
\qquad(a\ge0,\ m\gg0).
\tag{14}
$$

If $Z_\sigma$ had a nonzero finite-support subsheaf of its structure sheaf, its nonzero global sections would inject into the degree-zero group in (14), a contradiction. Thus $Z_\sigma$ has no isolated component and no embedded point. A nonempty scheme of dimension at most one with this property is a pure Cohen–Macaulay curve.

For such a curve, the one-dimensional Riemann–Roch formula gives

$$
0=\chi\bigl(\mathcal O_{Z_\sigma}(mD)\bigr)
=mD[Z_\sigma]+\chi(\mathcal O_{Z_\sigma})
\qquad(m\gg0).
$$

Both coefficients vanish:

$$
\boxed{D[Z_\sigma]=0,\qquad\chi(\mathcal O_{Z_\sigma})=0.}
\tag{15}
$$

Nefness makes each component individually $D$-null. The accepted separation theorem now makes the reduced support a disjoint union of smooth elliptic curves, each lying entirely in the smooth locus or entirely in the singular locus. In particular this support contains no isolated singular point of $Y$.

The same argument applies to every nonzero homology sheaf in (13): it has no finite-support subsheaf, has $D$-null one-dimensional support, and has Euler characteristic zero. This is a sheaf-level localization statement, not only an equality of total Chern numbers.

## Pairing at an isolated klt point

**Local lemma.** Let $y$ be an isolated singular point of a normal complex klt variety. Every local pairing between a reflexive one-form $\eta$ and a holomorphic vector field $w$ vanishes at $y$:

$$
\eta(w)\in\mathfrak m_y.
\tag{16}
$$

Choose a functorial strong resolution $\pi:\widetilde U\to U$ of an algebraic neighbourhood, with reduced simple-normal-crossing exceptional divisor $E=\pi^{-1}(y)_{\mathrm{red}}$. A local holomorphic flow of $w$ preserves the isolated singular point. Functorial resolution lifts the flow, and hence lifts $w$ to a vector field $\widetilde w$ tangent to every irreducible component $E_i$. The parameter of the flow is connected, so it cannot permute the finite set of components. The functorial resolution theorem and its analytic version are stated in [Bierstone–Milman, Theorem 1.1 and the paragraph preceding it, p. 2](https://archive.mpim-bonn.mpg.de/2624/1/preprint_2007_30.pdf#page=2).

The form $\eta$ extends to a regular one-form $\widetilde\eta$ on $\widetilde U$. Its restriction to every smooth component $E_i$ is zero. One can see this directly from functorial pullback of reflexive forms: the composite $E_i\hookrightarrow\widetilde U\to U$ is constant, so its pullback of a one-form factors through the zero sheaf of one-forms on the point. The required compatibility, including morphisms whose images lie in the singular locus, is [Kebekus, Theorems 1.3 and 5.2](https://arxiv.org/pdf/1210.3255#page=3).

Since $\widetilde w$ is tangent to $E_i$ and the ordinary restriction of $\widetilde\eta$ to $E_i$ is zero, $\widetilde\eta(\widetilde w)$ vanishes on $E_i$. On the complement of $E$ it equals $\pi^*(\eta(w))$, hence it equals that pullback everywhere. Evaluation at any point of $E$ proves (16). This componentwise argument permits a reducible exceptional divisor and uses a functorial resolution rather than requiring the original crepant resolution to carry the vector field.

Trivialize the Cartier twist $B$ near an isolated singular point $y$ of the endpoint. The local lemma applies to every generator of either ordinary image ideal (5) or (6). Therefore

$$
\mathcal I_{\sigma,y}\subseteq\mathfrak m_y,
\qquad y\in Z_\sigma.
\tag{17}
$$

But (15) and elliptic separation show that the support of $Z_\sigma$ avoids every isolated singular point. Equations (15)–(17) are incompatible with the existence of $y$. This proves the isolated-point exclusion.

## Foliation and Euler consequence

For a one-form $\alpha$, its integrability is already established by the null-twisted form theorem. On $U=Y_{\mathrm{reg}}$ its tangent sheaf is the kernel in

$$
0\longrightarrow\mathcal F
\longrightarrow T_U
\xrightarrow{\alpha}\mathcal I_{Z_\alpha\cap U}(B)
\longrightarrow0.
\tag{18}
$$

The ideal is either the unit ideal or the ideal of a pure Cohen–Macaulay codimension-two subscheme of a smooth threefold. Its local projective dimension is at most one, by Auslander–Buchsbaum. Equation (18) then makes $\mathcal F$ locally free of rank two on all of $U$. Thus the punctual failure of local freeness that obstructed the earlier smooth-foliation incidence argument cannot occur here.

The ambient singularities that remain are ADE products over elliptic curves. Their crepant resolution has zero Euler contribution, while no isolated singularity remains. The accepted formula $e(X)=2\sum_y r_y$ now proves (2), and its contrapositive gives (3).

The method yields an actual null curve whenever $Z_\sigma$ is nonempty. It does not assert that this curve moves inside a fixed $Y$, that the collection covers $Y$, or that a regular section has a rational first integral. It also gives no uniform bound on the ADE ranks or on $\rho(Y)$.

The remaining positive-Euler branch is sharper: every allowed null-twisted one-form and two-form is absent. In that branch a local exceptional-rank bound cannot be obtained from a foliation supplied by these sections. Producing such a section, controlling the completely empty form pattern, or proving a covering property for the elliptic zero curves is still required for an absolute Hodge bound.
