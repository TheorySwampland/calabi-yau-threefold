# A free quotient with an acyclic invariant negative class

Date: 2026-10-28. Status: an actual compact counterexample to an equivariant Riemann–Roch effectivity shortcut, proved below and awaiting independent review. The free tetraquadric construction is inherited; the line-bundle and quotient calculations are new. This is not a counterexample to bounded quotient selection or to the rational-null problem.

## Result and exact scope

There is a smooth projective strict Calabi–Yau threefold \(Y\), a free action \(G\simeq\mathbb Z/4\) with nontrivial numerical action, and a genuinely \(G\)-linearized line bundle \(\mathcal L\) with class \(D\), such that

\[
 D\ne0,\qquad D^3=c_2(Y)D=0,
 \qquad H^2D=0,\qquad HD^2=-16
 \tag{1}
\]

for a \(G\)-linearized ample class \(H\). Both \(\mathcal L\) and \(\mathcal L^{-1}\) are acyclic. Moreover,

\[
 H^0(Y,\mathcal L^k)=0\qquad(k\in\mathbb Z\setminus\{0\}).
 \tag{2}
\]

On the smooth free quotient \(p:Y\to X=Y/G\), let \(d\) and \(A\) be the descended Cartier classes, so \(p^*d=D\) and \(p^*A=H\). Then

\[
 \begin{gathered}
 A\text{ ample},\qquad A^3=12,\qquad c_2(X)A=24,\\
 d\ne0,\qquad d^3=c_2(X)d=A^2d=0,
 \qquad Ad^2=-4.
 \end{gathered}
 \tag{3}
\]

The bundles \(\mathcal O_X(d)\) and \(\mathcal O_X(-d)\) are acyclic, and every nonzero multiple has no section. The assertion of acyclicity is only for the two bundles with exponents \(1\) and \(-1\); it is not asserted for all multiples.

The source has

\[
 \operatorname{Nef}(Y)\cap c_2(Y)^\perp=\{0\}.
 \tag{4}
\]

Thus it lies outside the non-elementary residual sector with a nonzero rational-point-free full Chern-null nef face. In particular the example does not realize the stronger fixed-negative trace witness in [the trace-radical note](quotient-trace-radical.md). It shows that freeness, genuine descent, zero cubic and Chern degree, and negative ample-Hodge square do not by themselves force effectivity.

## The actual free action and linearization

Use the free tetraquadric already retained in [the actual tensor-orbit example](quotient-degree-fixed-point.md#actual-free-action). On \(P=(\mathbb P^1)^4\), write

\[
 \iota(x_0:x_1)=(x_0:-x_1),\qquad
 g=(\operatorname{Id},\iota,\operatorname{Id},\iota)\circ(12)(34).
 \tag{5}
\]

Then \(g^4=1\) and \(g^2=(\iota,\iota,\iota,\iota)\). Choose a smooth invariant member

\[
 Y\in|\mathcal O_P(2,2,2,2)|
 \tag{6}
\]

from [Bini–Favale–Neves–Pignatelli, arXiv:1211.2390v2, §4.1, equation (1), and Corollary 4.2](https://arxiv.org/pdf/1211.2390v2). Their construction avoids the fixed locus of a larger group containing \(g\), so \(G=\langle g\rangle\) acts freely. Adjunction and Lefschetz give the strict Calabi–Yau conditions and \(\operatorname{Pic}(Y)=\bigoplus_i\mathbb ZH_i\). The quotient has Hodge numbers \((2,18)\), as also recorded in their §3.

Set

\[
 H=H_1+H_2+H_3+H_4,
 \qquad D=H_1+H_2-H_3-H_4,
 \qquad \mathcal L=\mathcal O_Y(1,1,-1,-1).
 \tag{7}
\]

The action of \(G\) on divisor classes is the nontrivial double transposition \((12)(34)\), and it fixes both classes in (7).

There is an actual linearization, not just numerical invariance. Use the order-two matrix \(\operatorname{diag}(1,-1)\) lifting \(\iota\), and the natural permutations of tensor factors. These give lifts of \(g\) to each of \(\mathcal O_P(1,1,0,0)\) and \(\mathcal O_P(0,0,1,1)\) whose fourth powers are the identity. Their tensor product and their tensor quotient linearize \(\mathcal O_P(H)\) and \(\mathcal O_P(D)\), respectively. Restriction and finite étale descent give the Cartier classes \(A,d\) in (3). The descended \(A\) is ample.

## Intersection and cohomology calculation

On \(Y\),

\[
 H_i^2=0,\qquad H_iH_jH_k=2
 \quad(i,j,k\text{ distinct}),\qquad c_2(Y)H_i=24.
 \tag{8}
\]

These formulas give (1), together with \(H^3=48\) and \(c_2(Y)H=96\). Division by the étale degree four gives (3). Equivalently, on the rational plane spanned by the descended classes,

\[
 (xA+yd)^3=12x(x^2-y^2),\qquad
 c_2(X)(xA+yd)=24x.
 \tag{9}
\]

Twisting the tetraquadric hypersurface sequence by \(\mathcal O_P(1,1,-1,-1)\) gives

\[
 0\longrightarrow\mathcal O_P(-1,-1,-3,-3)
 \longrightarrow\mathcal O_P(1,1,-1,-1)
 \longrightarrow\mathcal L\longrightarrow0.
 \tag{10}
\]

Every cohomology group of each ambient term vanishes: each contains a \(\mathbb P^1\)-factor \(\mathcal O_{\mathbb P^1}(-1)\), which is acyclic, and Künneth applies. The same argument for \(-D\) uses ambient terms \(\mathcal O_P(-3,-3,-1,-1)\) and \(\mathcal O_P(-1,-1,1,1)\). Hence

\[
 H^i(Y,\mathcal O_Y(D))=
 H^i(Y,\mathcal O_Y(-D))=0
 \qquad\text{for every }i.
 \tag{11}
\]

Neither sign is pseudoeffective. Indeed the \(H_i\) are nef and

\[
 DH_1H_2=-4,\qquad (-D)H_3H_4=-4.
 \tag{12}
\]

A pseudoeffective divisor has nonnegative intersection with two nef divisors on a smooth projective threefold: first restrict the nef classes to each effective prime surface, then pass to the closed cone. Equation (12) therefore excludes both signs and every positive multiple of either sign. It proves (2), without claiming acyclicity of those further multiples.

For a descended line bundle, cohomology downstairs is the invariant part of cohomology upstairs. Thus (11) proves acyclicity of \(\mathcal O_X(\pm d)\); pullback of sections proves the analogue of (2) on \(X\). Pullback also excludes pseudoeffectivity of either sign of \(d\).

Finally, (4) can be checked directly. For a nef \(M=\sum x_iH_i\), all six numbers

\[
 MH_iH_j=2(x_k+x_l)
 \quad\bigl(\{i,j,k,l\}=\{1,2,3,4\}\bigr)
 \tag{13}
\]

are nonnegative. Their sum, multiplied by four, is \(c_2(Y)M\). Vanishing forces every pair sum to vanish, hence \(M=0\). This confirms the stated boundary of the example without any description of the whole nef cone.

## What equivariant Riemann–Roch supplies

For a \(G\)-linearized coherent sheaf on a smooth projective variety with free \(G\)-action, the holomorphic Lefschetz character is zero at every nonidentity element. Its virtual cohomology representation is therefore

\[
 \sum_i(-1)^i[H^i(Y,\mathcal F)]
 =\frac{\chi(Y,\mathcal F)}{|G|}\,[\mathbb C[G]]
 \tag{14}
\]

in the complex representation ring. This controls a virtual Euler character; it supplies neither positivity of individual cohomology groups nor a section. For every integer \(k\), ordinary Riemann–Roch gives

\[
 \chi(X,\mathcal O_X(kd))
 =\frac{(kd)^3}{6}+\frac{c_2(X)(kd)}{12}=0.
 \tag{15}
\]

The actual vanishing result above shows that this zero Euler character can accompany failure of effectivity of every nonzero multiple, despite free descent and a nontrivial finite numerical action.

Twisting differentials does not repair this implication without additional positivity. Since \(c_3(Y)=-128\) and \(c_3(X)=-32\), for any line-bundle class \(T\) on \(X\),

\[
 \chi(X,\Omega_X^1\otimes\mathcal O_X(T))
 =\frac{T^3}{2}-\frac{3c_2(X)T}{4}-\frac{c_3(X)}2.
 \tag{16}
\]

This follows by multiplying \(\operatorname{ch}(\Omega_X^1)=3-c_2(X)-c_3(X)/2\), \(e^T\), and \(\operatorname{td}(X)=1+c_2(X)/12\). Taking \(T=kd\) gives

\[
 \chi(X,\Omega_X^1\otimes\mathcal O_X(kd))=16
 \qquad(k\in\mathbb Z),
 \tag{17}
\]

while \(H^0(X,\mathcal O_X(kd))=0\) for every \(k\ne0\). Thus even a nonzero differential-form Euler characteristic and nonzero topological Euler characteristic do not create an effective representative of this invariant negative class. No acyclicity of the differential twists is asserted.

## Consequence for the unresolved trace witness

The fixed-negative trace witness has more information than (1): it is fixed by the actual large subgroup \(\Gamma_0\), annihilates an actual nef Lorentz core, and carries prescribed nonzero transverse field coordinates. Here only \(G\)-invariance of \(D\) is asserted, and that entire core configuration is absent because (4) holds. The example therefore does not disprove a geometric exclusion that uses those additional conditions.

It does identify an invalid intermediate step. Freeness, linearization, negative Hodge square and Chern-null Riemann–Roch data cannot replace an effectivity or pseudoeffectivity hypothesis. An argument applying an effective-boundary theorem to the actual irrational trace witness still needs to construct that boundary. Conversely, (3) already supplies an ample quotient polarization of cube twelve, so there is no boundedness obstruction in this example. The unresolved task is to use the stronger actual nef-core geometry, beyond the free equivariant Euler identities tested here.
