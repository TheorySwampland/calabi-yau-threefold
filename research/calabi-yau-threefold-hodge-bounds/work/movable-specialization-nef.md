# Movable specialization of an ample class

Research date: 2026-10-16. Status: new scoped theorem, pending independent mathematical review. This supplies one positivity step for higher-rank incoming small-transition bounds. The central movability hypothesis is explicit and is not proved for every smoothing.

## Result

Let

\[
\pi:\mathcal Y\longrightarrow (T,0)
\]

be a projective smoothing over a smooth pointed complex curve, or a sufficiently small analytic disk. Suppose that its central fibre $Y$ is a normal projective threefold with terminal Gorenstein singularities, $K_Y\simeq\mathcal O_Y$, and $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. Write $Z_t=\mathcal Y_t$ for its smooth strict Calabi–Yau fibres. Let $\mathcal L$ be a line bundle on the family, put $L=\mathcal L|_Y$, and suppose that $\mathcal L|_{Z_t}$ is ample for general $t$.

Here **movable** means that some positive multiple $mL$ has a nonempty complete linear system with no fixed divisorial component. In particular, the following statement uses an actual linear system, rather than only membership in the closure of the movable cone.

**Theorem.** If $L$ is movable, then $L$ is nef and big on $Y$.

The same conclusion holds if, for some positive integer $m$, the system $|mL|$ contains a reduced irreducible divisor and

\[
h^0(Z_t,\mathcal L_t^{\otimes m})\geq2
\tag{1}
\]

on a general smooth fibre.

Consequently, if the ample smooth-fibre classes under consideration have only finitely many pairs

\[
d=\mathcal L_t^3,
\qquad c=c_2(Z_t)\cdot\mathcal L_t,
\tag{2}
\]

and each admits such a movable specialization, the central targets carry nef and big Cartier classes with the same finite list of Hilbert polynomials

\[
P(n)=\frac d6n^3+\frac c{12}n.
\tag{3}
\]

No change of the central variety or of the class is required for this conclusion. The bounded-image argument for these nef and big classes is a separate step.

## Big specialization

Flatness makes $\chi(Y,L^n)=\chi(Z_t,\mathcal L_t^n)$ for every integer $n$. On a smooth fibre where $\mathcal L_t$ is ample, Kawamata–Viehweg vanishing and Riemann–Roch give

\[
h^0(Z_t,\mathcal L_t^n)=\frac d6n^3+\frac c{12}n
\quad(n>0),\qquad d>0.
\]

Upper semicontinuity therefore gives $h^0(Y,L^n)\geq P(n)$ for every positive $n$. The cubic growth proves that $L$ is big, independently of movability. This argument also shows directly that (3) is the central Hilbert polynomial.

If a smooth-fibre class is initially specified through integral specialization rather than through $\mathcal L$, the line-bundle extension argument in [rank-one-incoming-small-bound.md](rank-one-incoming-small-bound.md) applies without a rank-one assumption: isolated cDV specialization identifies the integral $H^2$ lattices, the exponential sequence identifies these with Picard groups, and $H^2(Y,\mathcal O_Y)=0$ removes the formal obstruction to extending the corresponding central line bundle. The theorem assumes that its restriction is ample on the general fibre of the particular smoothing being considered.

## Rational first wall

Suppose, for a contradiction, that $L$ is not nef. Choose a relatively ample line bundle $\mathcal A$ and put $A=\mathcal A|_Y$.

Take a positive integer $m$ with a nonzero member $D\in|mL|$. Since $Y$ is klt, the pair $(Y,\epsilon D)$ is klt for some positive rational $\epsilon$. Its log canonical class satisfies

\[
K_Y+\epsilon D\sim_{\mathbf Q}\epsilon mL.
\]

The nef threshold

\[
t_0=\sup\{t\geq0:A+tL\text{ is nef}\}
\tag{4}
\]

is positive and finite. The rationality theorem for the klt pair $(Y,\epsilon D)$ shows that $t_0\in\mathbf Q$: see [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 15.1](https://www.math.kyoto-u.ac.jp/~fujino/fundamental-rims-final.pdf). Indeed, its parameter is $t_0/(\epsilon m)$, and the non-log-canonical locus is empty.

The rational class $A+t_0L$ is nef, big, and not ample. Bigness follows because $A$ is ample and $L$ is big. After multiplying by a positive integer, obtain a Cartier divisor

\[
G=q(A+t_0L).
\tag{5}
\]

It is semiample by the base-point-free theorem, since $K_Y\sim0$ and $Y$ is klt; one applicable formulation is [Fujino, Theorem 1.3](https://arxiv.org/html/0709.0332#S1). Its complete section ring defines a nontrivial projective birational contraction with connected fibres

\[
f:Y\longrightarrow V.
\tag{6}
\]

For every contracted curve $C$, equation (5) gives

\[
L\cdot C=-\frac{A\cdot C}{t_0}<0.
\tag{7}
\]

Movability makes (6) small. Otherwise a contracted divisor $E$ is covered by contracted curves. An effective member of a movable system $|m'L|$ which omits $E$ also omits a general such curve, so has nonnegative intersection with that curve, contrary to (7). Thus $E$ would have to be fixed in $|m'L|$.

## Terminal target

The target $V$ is normal by the section-ring construction. Because (6) is small, a rational three-form trivializing $K_Y$ has zero divisor also on $V$: all prime divisors correspond under (6). Thus $K_V=0$ is a Cartier canonical divisor and $f$ is crepant. Computing discrepancies on a common resolution shows that $V$ is terminal. A terminal Gorenstein threefold has isolated cDV hypersurface singularities.

Both varieties have rational singularities. A common resolution and the rational-singularity vanishing identify their structure-sheaf cohomology, so

\[
H^1(V,\mathcal O_V)=H^2(V,\mathcal O_V)=0.
\tag{8}
\]

In particular,

\[
\rho(Y)=b_2(Y),\qquad \rho(V)=b_2(V).
\tag{9}
\]

These equalities follow from the exponential sequence, the vanishing just stated, and the fact that numerical triviality of a line bundle differs from algebraic triviality only by torsion. Since (6) is a nontrivial projective contraction, pullback injects $N^1(V)_{\mathbf R}$ into a proper subspace of $N^1(Y)_{\mathbf R}$: every pullback has degree zero on its exceptional curves, whereas $A$ has positive degree. Hence

\[
b_2(V)<b_2(Y).
\tag{10}
\]

## Deformation of the contraction

Formula (5) extends $G$ to a line bundle $\mathcal G$ on the given smoothing. On a general smooth fibre it is ample, being a positive rational combination of $\mathcal A_t$ and $\mathcal L_t$.

Choose one positive integer $k$ such that $kG$ is generated on $Y$. Kawamata–Viehweg vanishing gives $H^i(Y,kG)=0$ for $i>0$; see [Fujino, *On general Kodaira vanishing theorem*, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv.pdf). Cohomology and base change extend the generating sections to nearby fibres. The evaluation map is surjective after shrinking the base once, because the family is proper and its cokernel has support disjoint from the central fibre.

Thus $k\mathcal G$ is relatively generated on one neighborhood. Every fibre restriction is nef, and its constant positive cube makes it big. Kawamata–Viehweg vanishing now applies to every positive multiple on every fibre of this same neighborhood. All positive graded pieces of

\[
\mathcal R=\bigoplus_{j\geq0}\pi_*\mathcal G^{\otimes kj}
\]

are locally free and commute with base change. Relative semiampleness gives local finite generation, and the relative section ring defines

\[
\mathcal Y\longrightarrow
\mathcal V:=\operatorname{Proj}_T\mathcal R.
\tag{11}
\]

The target is flat, and its fibres are the complete section-ring contractions. The corresponding algebraic statements are [Stacks Project, Lemma 31.31.6](https://stacks.math.columbia.edu/tag/0D4C) for flatness and [Lemma 27.16.10](https://stacks.math.columbia.edu/tag/01O3) for base change; the same affine graded-algebra proof applies locally in the analytic construction. In particular,

\[
\mathcal V_0=V,\qquad \mathcal V_t\simeq Z_t
\quad\text{for general }t.
\tag{12}
\]

This construction uses one preliminary shrink to obtain relative generation. It does not require intersecting infinitely many neighborhoods obtained separately for each power.

## Topological contradiction

An isolated cDV singularity has a simply connected link and a Milnor fibre with $H^1=H^2=0$. The Mayer–Vietoris comparison used in [rank-one-incoming-small-bound.md](rank-one-incoming-small-bound.md) therefore gives an integral specialization isomorphism in degree two for every smoothing of a projective terminal Gorenstein threefold. Apply it both to the given smoothing and to (11):

\[
H^2(Y,\mathbf Z)\simeq H^2(Z_t,\mathbf Z)
\simeq H^2(V,\mathbf Z).
\tag{13}
\]

It follows that $b_2(Y)=b_2(V)$, contradicting (10). This proves that $L$ is nef; its bigness was already established.

## Integral-member criterion

Suppose (1) holds and $D_0\in|mL|$ is reduced and irreducible. Semicontinuity gives $h^0(Y,mL)\geq2$. If $|mL|$ had a fixed divisorial component, that component would have to equal the whole integral divisor $D_0$. Every member would then equal $D_0$, forcing $h^0(Y,mL)=1$. This is impossible. Therefore $mL$ is movable, and the theorem applies.

The reducedness requirement matters: an irreducible support with multiplicity greater than one can contain a fixed part and a remaining moving part supported in another member.

## Scope

This theorem works in arbitrary Picard rank and permits isolated nonnodal cDV singularities. It establishes nefness on the original singular central fibre whenever central movability is available. A nef and big class can still contract a divisor, so the theorem asserts no ampleness conclusion.

The unresolved uniform input is the existence of a bounded smooth-fibre ample class whose specialization is movable, or satisfies the integral-member criterion, for every incoming degeneration under consideration. Generic Bertini does not prove that a central member remains integral. Smooth-family results about Weyl actions on nef cones also do not directly settle this singular-central-fibre condition or preserve a prescribed Cartier sublattice on a small resolution.

A finite list of smooth deformation classes therefore does not, by this theorem alone, give an unconditional incoming bound at higher Picard rank. When the movable-specialization condition is verified, however, the finite polynomial list (3) supplies the precise nef and big input for the separate bounded-image argument.
