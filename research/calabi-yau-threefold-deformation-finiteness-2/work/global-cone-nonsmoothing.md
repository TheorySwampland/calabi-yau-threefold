# Uniform cone nonsmoothing

Author: Lacia. Date: 2026-10-28. Status: a new deduction from retained cohomology vanishing and the stated primary cone-deformation theorem; independent review pending.

## Result

**Theorem.** Let \(X\) be any smooth strict projective Calabi–Yau threefold and let \(H\) be any ample integral Cartier divisor. Put \(L=mH\), with \(m\ge121\), and form the full section-ring cones

\[
R(X,L)=\bigoplus_{j\ge0}H^0(X,jL),\qquad
C_a(X,L)=\operatorname{Spec}R(X,L),\qquad
C_p(X,L)=\operatorname{Proj}R(X,L)[z],\quad \deg z=1.
\tag{1}
\]

Every sufficiently small deformation of the isolated vertex germ of \(C_a(X,L)\) is conical and retains a non-klt singularity. Consequently:

* The vertex has no local deformation to klt germs, including no smoothing.
* The projective cone \(C_p(X,L)\) has no deformation with klt nearby fibers. No preservation of its hyperplane section is assumed.
* In particular, it cannot deform to a klt Fano fourfold, whether through Gorenstein, \(\mathbf Q\)-Gorenstein or unrestricted flat deformations.

The constant is independent of \(X\), \(H\), Picard number and \(H^3\). This is an obstruction to a universal procedure that first makes a polarization uniformly positive and then smooths its cone into a bounded Fano class. It is not a bound for \(\eta(X)\), and it does not assert rigidity of \(X\).

## Source and retained input

The input [fixed-index extension note](fixed-index-extension.md), (F1)–(F3), proves for every such \(X,H\)

\[
H^i(X,\Omega_X^1(aH))=0\quad(i>0,\ a\ge81),
\qquad
H^i(X,\Omega_X^2(aH))=0\quad(i>0,\ a\ge121).
\tag{2}
\]

Those unchanged proofs are retained without another audit. This note concerns the four-dimensional cone over the whole threefold \(X\), not the three-dimensional canonical cone over a surface section.

The exact external input is [Coughlan–Sano, *Smoothing cones over K3 surfaces*, Épijournal de Géométrie Algébrique 2 (2018), §3.3 and Proposition 5.2(ii), printed pp. 5 and 7–8](https://epiga.episciences.org/5053/pdf). Despite the title, the proposition applies to any smooth projective base with any ample line bundle. It says that vanishing of every nonzero graded part of \(T^1\) makes the map from weighted embedded deformations of the base to affine-cone deformations formally smooth. This is the conical-deformation criterion, extending the Pinkham–Schlessinger statement. Neither a K3 assumption nor negative grading alone is substituted for its hypotheses here.

## Vanishing of the cone tangent weight

The strict Calabi–Yau conditions, Kodaira vanishing and Serre duality give

\[
H^1(X,L^k)=H^2(X,L^k)=0
\qquad(k\in\mathbf Z).
\tag{3}
\]

In particular \(R(X,L)\) is Cohen–Macaulay and Gorenstein, with canonical module \(R(X,L)\). The punctured cone is the multiplicative torsor of \(L^{-1}\), so the cone is smooth away from its vertex. These full-section-ring facts do not require \(L\) itself to give a normally generated embedding.

Let \(\mathcal E_L\) be the Atiyah extension

\[
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal E_L
\longrightarrow T_X
\longrightarrow0.
\tag{4}
\]

Coughlan–Sano §3.3 identifies the graded tangent pieces with \(H^1(X,\mathcal E_L\otimes L^k)\) under the \(H^1\)-vanishing in (3). The additional \(H^2\)-vanishing gives

\[
T^1_{C_a(X,L)}(k)
\simeq H^1(X,T_X\otimes L^k)
\qquad(k\in\mathbf Z).
\tag{5}
\]

For \(k>0\), use \(T_X\simeq\Omega_X^2\) and \(mk\ge121\) in (2). For \(k<0\), Serre duality gives

\[
H^1(X,T_X\otimes L^k)
\simeq H^2(X,\Omega_X^1\otimes L^{-k})^*=0,
\tag{6}
\]

since \(-mk\ge121>81\). Thus

\[
\boxed{T^1_{C_a(X,L)}(k)=0\quad(k\ne0).}
\tag{7}
\]

The remaining piece is \(T^1(0)\simeq H^1(X,T_X)\). It changes the polarized base; its possible nonzero dimension is fully compatible with (7).

## Formal and actual deformation

First, (7) and Coughlan–Sano Proposition 5.2(ii) give the formal statement: every infinitesimal deformation of the affine cone lifts, compatibly across small Artinian extensions, to an embedded deformation of the polarized base. This is stronger than a calculation of first-order tangent directions alone.

To pass to actual nearby germs, use the finite-dimensional analytic semiuniversal deformation of the isolated vertex singularity. The local Hilbert germ of the polarized base carries an actual family of section-ring cones, hence a classifying morphism to that semiuniversal germ. The completed classifying morphism is formally smooth by the cited proposition. The completed-local smoothness criterion for morphisms of finite-dimensional complex analytic germs therefore makes this classifying morphism smooth at the central point. Its image contains a neighborhood of the semiuniversal origin.

Consequently every sufficiently small actual deformation of the vertex germ occurs, up to germ isomorphism, in the image of the actual cone family. This is the formal-to-analytic bridge being used; formal surjectivity by itself is not being identified with convergence of an arbitrary formal presentation. Semiuniversal existence for isolated complex singularities is Grauert's theorem, *Über die Deformation isolierter Singularitäten analytischer Mengen*, Inventiones Mathematicae 15 (1972), 171–198; the formally smooth cone map is precisely the map in Coughlan–Sano.

After shrinking the Hilbert germ, its projective bases \(X_s\) remain smooth. Upper semicontinuity preserves \(h^1(\mathcal O_{X_s})=h^2(\mathcal O_{X_s})=0\). Flatness gives \(\chi(\mathcal O_{X_s})=0\), so \(h^3(\mathcal O_{X_s})=1\). The integral class \(c_1(K_{X_s})\) remains zero in the smooth proper family. A nonzero canonical section exists by Serre duality; its zero divisor would have degree zero against an ample square, so it is empty. Hence \(K_{X_s}\simeq\mathcal O_{X_s}\).

The section-ring cone over \((X_s,L_s)\) therefore retains the same discrepancy-zero extraction as the original cone. On the total space of \(L_s^{-1}\), with zero section \(E_s\simeq X_s\), the cone contraction \(q_s\) satisfies

\[
K_{\operatorname{Tot}(L_s^{-1})}
=q_s^*K_{C_a(X_s,L_s)}-E_s.
\tag{8}
\]

Thus the log discrepancy of \(E_s\) is zero, and the vertex is not klt. The cone family may move its base, but cannot improve this vertex to klt. Together with the preceding open-image statement, this proves the local assertion.

A flat deformation of the projective cone restricts near its original vertex to a deformation of that isolated germ. If nearby projective fibers were klt, every germ near the original vertex would be klt, contradicting the local assertion. This proves the projective conclusion. The argument does not identify affine and projective deformation functors or assume that all affine deformations extend projectively.

## Quintic calculation

For a smooth quintic \(X=(f=0)\subset\mathbf P^4\), let \(H=\mathcal O_X(1)\) and let

\[
J_f=\mathbf C[x_0,\ldots,x_4]/
(\partial f/\partial x_0,\ldots,\partial f/\partial x_4).
\]

The restricted Euler and tangent-normal sequences, using \(H^1(\mathcal O_X(t))=H^2(\mathcal O_X(t))=0\) for all \(t\), give

\[
H^1(X,T_X(tH))\simeq(J_f)_{t+5}.
\tag{9}
\]

The five quartic partial derivatives form a regular sequence. Their Artinian quotient has socle degree \(5(4-1)=15\), so (9) vanishes unless \(-5\le t\le10\). Therefore

\[
m\ge11
\quad\Longrightarrow\quad
T^1_{C_a(X,mH)}(k)=0\quad(k\ne0).
\tag{10}
\]

The same no-klt-deformation conclusion holds already at \(11H\). Here \(T^1(0)\) has dimension \(101\); the threefold and its conical deformation family are not rigid. This is one actual compact Calabi–Yau with obstructed cone smoothing, not an infinite family of deformation classes.

## Predecessor boundary

The pinned predecessor already contains the stronger primitive-polarization example in [primitive rank-one cones](../../calabi-yau-threefold-deformation-finiteness/work/general-primitive-section-bound.md), commit 8fd695b. Its smooth free quotient \(Y\), with \(\rho(Y)=1\), has at least \(22\) primitive torsion twists \(H_\chi\) whose cones have only conical deformations. That example is inherited, not rediscovered here.

The new content of (7) is uniformity over all smooth strict Calabi–Yau threefolds and all ample integral \(H\) at one fixed multiple. Conversely, it does not exclude a different, smaller polarization on a given \(X\). In the predecessor example the unexcluded primitive twists can have positive-weight tangent directions; absence of negative weights alone is not being promoted here to an all-order no-klt theorem.

Thus a cone-to-Fano production theorem must select special polarizations before this uniform positivity threshold, or use geometry not supplied by deforming these cones. The present theorem does not provide that selection and does not settle the unrestricted deformation-finiteness proposition.
