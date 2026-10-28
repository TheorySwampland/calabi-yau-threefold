# Integral boundary selection and automorphism orbit

Date: 2026-10-28. Status: second-batch deduction from bounded-pair and period-map theorems, awaiting independent review. No uniform selector-existence bound is obtained.

## Result

Write \(\Lambda_X=N^1(X)_{\mathbb Z}\) for numerical divisor classes modulo torsion, and let \(\mathcal C\) be the class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). For a positive integer \(\kappa\), put

\[
\mathcal P_\kappa(X)=
\{L\in\Lambda_X:L\text{ is nef and big},\ 0<L^3\le\kappa\}.
\tag{1}
\]

**Theorem A.** For every \(\kappa\) there is an integer \(N(\kappa)\) such that

\[
\#\bigl(\mathcal P_\kappa(X)/\operatorname{Aut}(X)\bigr)
\le N(\kappa)
\qquad\text{for every }X\in\mathcal C.
\tag{2}
\]

Thus bounded-cube nef-big classes on one fixed threefold form finitely many orbits of its actual automorphism group, including classes on contraction faces. If that group is finite, there are only finitely many such numerical classes. The constant in (2) is not made effective.

There is also an arithmetic realization criterion. Let \(G_F\subseteq\operatorname{GL}(\Lambda_X)\) preserve the cup-product cubic \(F(D)=D^3\). If \(g\in G_F\) has infinite order and \(g^nH\) is ample for infinitely many positive integers \(n\), for one integral ample \(H\), then some positive power of \(g\) is the action on \(\Lambda_X\) of an actual automorphism of \(X\). Preserving an abstract cubic is therefore insufficient for a proposed integral approximation mechanism: sufficiently many returns to the ample cone force geometric symmetry.

The [preceding real-boundary note](real-nef-boundary.md) exhibited a Pell sequence of primitive ample classes of cube six tending projectively to an irrational null ray. Here that sequence is explicitly reduced to two numerical automorphism orbits on a generic Enriques example. Its marking escape does not produce new polarizations up to automorphism, new ordinary varieties, or new deformation classes.

## Input and scope

The fixed-variety ample statement is established in [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, arXiv:alg-geom/9708011v3, Corollary 4.5](https://arxiv.org/pdf/alg-geom/9708011v3): bounded-cube integral ample classes have finitely many automorphism orbits. Theorem 2.2 and the proof of Theorem 4.2 provide finitely many smooth finite-type moduli covers with universal families for any bounded ample degree. Their period maps have discrete fibers by infinitesimal Torelli. These are inputs, not new claims here.

The passage to nef-big classes uses [Martinelli–Schreieder–Tasin, *On the number and boundedness of log minimal models of general type*, Theorem 6](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf). This bounds the pairs themselves when the dimension, rational boundary coefficient set, and positive nef-adjoint volume are fixed. Using only its Corollary 10, which bounds underlying varieties, would omit the mixed-intersection control needed below.

The uniformity over \(X\) in (2) additionally uses [Bakker–Brunebarbe–Tsimerman, *o-minimal GAGA and a conjecture of Griffiths*, Inventiones Mathematicae 232 (2023), Theorem 1.1 and Corollary 6.1](https://benjamin-bakker.github.io/griffiths.pdf). A period map from a reduced separated finite-type algebraic space factors through an algebraic map to its algebraic period image. We use this to convert discrete fibers into uniformly bounded finite fibers of a finite-type algebraic morphism.

Neither Theorem A nor the arithmetic realization criterion uses the accepted new numerical-semiampleness paper. That input is used only for the fibration conclusion from a rational null nef class in the last part of the arithmetic criterion.

## Bounded ample completion of a supplied nef-big class

**Lemma.** For every \(\kappa\), there is \(C(\kappa)\) such that each \(X\in\mathcal C\) and each \(L\in\mathcal P_\kappa(X)\) admit an integral ample \(H\) with

\[
(H+L)^3\le C(\kappa).
\tag{3}
\]

**Proof.** Use the uniform free multiple \(m_0=1536\) recorded with its source in [numerical twist](numerical-twist.md). Choose a general smooth divisor \(B\in|m_0L|\) and set \(\Delta=B/m_0\). Then

\[
(X,\Delta)\text{ is klt},\qquad
K_X+\Delta\equiv L\text{ is nef and big},\qquad
(K_X+\Delta)^3=L^3\in\{1,\ldots,\kappa\}.
\tag{4}
\]

The boundary coefficient set is the fixed singleton \(\{1/m_0\}\). Applying MST Theorem 6 for each of the finitely many volumes in (4) gives a finite-type projective family of these pairs.

Flatten and stratify the base, retaining the smooth-fiber locus, and then stratify the base into finitely many smooth locally closed pieces. The resulting total spaces are smooth. The integral boundary \(\mathcal B=m_0\mathcal\Delta\) is therefore Cartier; vertical components can be omitted when restricting to a stratum, and boundary formation is kept compatible with the fibers. Choose a relatively ample integral bundle \(\mathcal H\) on each family. On finitely many connected strata, the intersection numbers

\[
H^3,\qquad H^2B,\qquad HB^2,\qquad B^3
\tag{5}
\]

take finitely many values. Consequently

\[
(H+L)^3
=H^3+\frac{3}{m_0}H^2B
+\frac{3}{m_0^2}HB^2+\frac1{m_0^3}B^3
\tag{6}
\]

is bounded solely in terms of the chosen bounded family, hence \(\kappa\). The actual \(L\) need not have a relative \(m_0\)-th root on the bounding family: its numerical intersections in (6) are already determined by \(B/m_0\). Finally \(H+L\) is ample because \(H\) is ample and \(L\) nef. \(\square\)

This is more precise than selecting some bounded ample polarization on the underlying variety. It supplies one whose sum with the given \(L\) has bounded cube. No bound for mixed intersections with an arbitrary previously chosen ample class is asserted.

## Compactness after ample completion

Fix an integral ample class \(A\) on \(X\). The integral classes satisfying

\[
D\text{ nef},\qquad A-D\text{ nef}
\tag{7}
\]

form a finite set. Here is a quantitative description of the compact set containing them.

Put \(a=A^3\), \(u=A^2D\), and

\[
D=\frac uaA+w,\qquad A^2w=0.
\tag{8}
\]

Condition (7) gives \(0\le u\le a\). The Hodge index theorem makes \(-Aw^2\) positive definite on \(A^2w=0\), while nefness gives \(AD^2\ge0\). Therefore

\[
0\le u\le a,\qquad
-Aw^2\le\frac{u^2}{a}\le a.
\tag{9}
\]

This is a compact ellipsoid segment in the fixed real numerical vector space. Its intersection with the lattice is finite.

For fixed \(X\), apply (3) to each \(L\) and write \(A=L+H\). Szendrői's ample theorem reduces all these \(A\), of cube at most \(C(\kappa)\), to finitely many representatives under actual automorphisms. For each representative, the corresponding transforms of \(L\) satisfy (7). Equation (9) then proves finiteness of \(\mathcal P_\kappa(X)/\operatorname{Aut}(X)\).

This fixed-\(X\) conclusion needs no period-map result beyond Szendrői's established ample theorem.

## Uniform orbit count

The stronger uniform assertion in (2) follows from two additional finite-type observations.

First, there is a bound \(U(c)\), independent of \(X\), for the number of numerical automorphism orbits of integral ample classes with cube at most \(c\). Indeed, the finite-type moduli construction in the proof of Szendrői's Theorem 4.2 gives finitely many smooth quasi-projective bases \(Z_j\) carrying universal polarized families and covering all such polarized pairs. A common positive tensor power of the polarization may be used; multiplication by that integer is injective on numerical classes, so this loses no numerical orbit count.

The whole third cohomology is primitive because \(H^1(X,\mathbb C)=0\), and its polarization is the cup-product pairing, independent of the chosen ample bundle. For each third-cohomology rank, fix the symplectic lattice \(V_{\mathbb Z}=H^3/\operatorname{torsion}\), its cup-product form \(Q\), and the full arithmetic group \(\Gamma=\operatorname{Aut}(V_{\mathbb Z},Q)\). All the moduli covers of that rank use the same quotient \(\Gamma\backslash\mathcal D\), rather than their individual monodromy quotients. Thus all polarizations on a fixed \(X\) have the same period point in this common quotient. The finite stabilizers of the full arithmetic quotient cause no difficulty: the map locally lifts to \(\mathcal D\), and its fibers remain discrete by infinitesimal Torelli and local versality. Equivalently, one may pass to a fixed neat finite-index subgroup of \(\Gamma\), use the corresponding finite level covers of the \(Z_j\), and count the finitely many points above each full-quotient period point.

BBT factors this period map through an algebraic map

\[
p_j:Z_j\longrightarrow W_j
\tag{10}
\]

of finite-type algebraic spaces, followed by an injective analytic map to the period domain quotient. Every fiber of \(p_j\) is zero dimensional. Hence \(p_j\) is quasi-finite, and its fiber cardinalities have a finite global upper bound. For example, Zariski's main theorem embeds it into a finite morphism, whose fiber lengths are bounded on the quasi-compact target. Summing over the finitely many \(j\) gives \(U(c)\). The finite number of third-cohomology ranks present in the bounding families is included in this finite sum.

Second, the lattice count in (9) is uniform over bounded ample degree. The polarized pairs \((X,A)\) with \(A^3\le c\) belong to finitely many smooth polarized families. Integral cohomology, the cubic, and the marked class \(A\) are constant under local topological trivialization; finitely many connected bases therefore give finitely many such marked lattice types up to isomorphism. Since \(H^{2,0}=0\), the numerical divisor lattice is the torsion-free second-cohomology lattice. Each of these finitely many types has a finite count in (9). Let \(V(c)\) be their maximum.

Each nef-big \(L\) in (1) has an ample completion of cube at most \(C(\kappa)\). At most \(U(C(\kappa))\) ample orbits arise on a fixed \(X\); after reduction to each representative, at most \(V(C(\kappa))\) numerical classes \(L\) are possible. Therefore one may take

\[
N(\kappa)=U(C(\kappa))V(C(\kappa)).
\tag{11}
\]

This completes Theorem A. The proof bounds a numerical orbit count. It does not give a universal norm bound for every marking, an effective value of \(N\), or a bound for the least \(\kappa\) for which (1) is nonempty.

## Arithmetic return forces geometric symmetry

Let \(\Gamma_X\subseteq\operatorname{GL}(\Lambda_X)\) be the image of the actual automorphism group. Fix an integral ample \(H\), and define

\[
G_F=\{g\in\operatorname{GL}(\Lambda_X):F(gD)=F(D)\},
\qquad
\Omega_H=\{g\in G_F:gH\text{ is ample}\}.
\tag{12}
\]

**Proposition.** The set \(\Omega_H\) is a finite union of left cosets of \(\Gamma_X\).

**Proof.** Every \(gH\) in (12) has cube \(H^3\), so the ample orbit theorem gives finitely many \(\Gamma_X\)-orbits among them. The stabilizer

\[
S_H=\{g\in G_F:gH=H\}
\tag{13}
\]

is finite. To see this, polarize \(F\) and put \(B_H(u,v)=Huv\). Any member of \(S_H\) preserves the positive-definite rational form

\[
Q_H(u,v)=
\frac{2(H^2u)(H^2v)}{H^3}-Huv.
\tag{14}
\]

Positive definiteness is exactly the Hodge index signature after splitting off \(\mathbb RH\). A lattice has only finitely many automorphisms preserving a positive-definite form. Choose \(r_j\in\Omega_H\) for representatives of the finitely many orbits of \(gH\). Then

\[
\Omega_H=\bigcup_{j,\ s\in S_H}\Gamma_X r_js,
\tag{15}
\]

which proves the proposition. \(\square\)

Consequently, if infinitely many powers \(g^n\) belong to \(\Omega_H\), two distinct powers lie in the same left coset. Their quotient is a positive power \(g^k\in\Gamma_X\). No assumption that \(g\) preserves the entire nef cone was needed. As a separate consequence, \(\Gamma_X\) has finite index in the group of integral cubic isometries preserving the nef cone.

There are two useful tests for an attempted arithmetic construction.

* A realized power preserves \(c_2(X)\) as an integral linear functional. Hence a candidate \(g\) with no root-of-unity eigenvalue on the dual lattice cannot have infinitely many ample returns when \(c_2(X)\ne0\).
* If \(g\) has infinite order and all its eigenvalues are roots of unity, a realized positive power can be taken nontrivial unipotent, say \(I+N\). For the largest \(r\) with \(N^rH\ne0\), the leading coefficient of \((I+N)^nH\) is a nonzero rational nef class \(\beta=N^rH/r!\). Invariance of the cubic gives \(\beta^3=0\). The accepted rational numerical-semiampleness theorem then produces a fibration. The fixed-\(H\) cubic stabilizer is finite, so \(r\ge1\) for this infinite-order action.

The second statement recovers the familiar rational selection from a unipotent actual action, but its hypothesis here can start with a lattice transformation and an infinite set of ample returns. A positive-entropy action may instead have only irrational expanding nef directions; no rational selector is inferred from that case.

## Meaning of a bounded-cube boundary sequence

Suppose \(L_i\in\mathcal P_\kappa(X)\) on one fixed \(X\), and \(\|L_i\|\to\infty\) in a fixed lattice norm. After passing to a subsequence, Theorem A gives

\[
L_i=\phi_i^*L_0,
\qquad\phi_i\in\operatorname{Aut}(X)
\tag{16}
\]

for one nef-big \(L_0\). Any normalized limit \(\alpha=\lim L_i/\|L_i\|\) is nef, nonzero, and satisfies

\[
\alpha^3=0,\qquad c_2(X)\alpha=0.
\tag{17}
\]

The first equality follows from the bounded cubes. The second follows because automorphisms preserve \(c_2\), so \(c_2L_i=c_2L_0\) along this subsequence. In particular:

* Finite \(\operatorname{Aut}(X)\) excludes every such sequence, even when its members are only nef-big.
* If \(c_2\) is strictly positive on the nonzero nef cone, no bounded-cube sequence can escape in a fixed marking.
* With infinite automorphism group, escape can be entirely a change of marking within one numerical orbit.

This supplies a compactness statement after quotienting by actual automorphisms. It neither substitutes an abstract lattice group for the automorphism group nor identifies different birational chambers with smooth deformation families.

## The Pell sequence is an actual orbit sequence

Specialize the [Enriques construction](real-nef-boundary.md#compact-example-with-minimum-cube-six) to a generic Enriques surface \(S\). Its numerical lattice has \(h^2=2\), \(v^2=-4\), \(hv=0\), and the Pell classes are \(A_m=a_mh+b_mv\) with \(a_m+b_m\sqrt2=(3+2\sqrt2)^m\).

On the rational span of \(h,v\), let \(R\) send

\[
h\longmapsto3h+2v,\qquad
v\longmapsto4h+3v,
\tag{18}
\]

and act identically on its orthogonal complement. Although \(R\) need not preserve the full integral Enriques lattice, its square does:

\[
R^2(x)=x+(8(xh)-6(xv))h+(6(xh)-4(xv))v.
\tag{19}
\]

This is an integral isometry, preserves the positive component, and is the identity modulo two. By [Cantat–Oguiso, arXiv:1107.5862v3, Theorem 5.1](https://arxiv.org/pdf/1107.5862v3), the numerical action of the automorphism group of a generic Enriques surface is precisely the level-two positive-cone isometry group. Thus \(R^2\) is induced by an actual automorphism of \(S\).

That automorphism lifts to the canonical K3 cover, commutes with its deck involution, and, after taking its product with \(1_E\), descends to an automorphism \(\Phi\) of the threefold \(X\). It preserves the section class \(T\). For the integral ample numerical classes \(L_m=f^*A_m+T\),

\[
\Phi^*L_m=L_{m+2}.
\tag{20}
\]

The even and odd subsequences are therefore each a single actual numerical automorphism orbit. All have \((L_m^3,c_2L_m)=(6,12)\), and their normalized limit still has no birational NQC weak Zariski decomposition. This explicitly exhibits the compatibility of orbit compactness with an irrational limit outside the finite rational-nef hull.

## Remaining gap

Theorem A controls the number of selectors once a cube bound has been supplied. It does not establish an absolute bound for

\[
\eta(X)=\min\{L^3:L\text{ integral nef and big on }X\}
\tag{21}
\]

as \(X\) varies. The constants \(C(\kappa)\) and \(N(\kappa)\) depend on an input \(\kappa\), and the argument never produces one uniformly on the unrestricted class.

For a fixed threefold with finite automorphism group, any infinite collection of distinct integral nef-big classes must have unbounded cubes. This is a stronger obstruction to a fixed-marking bounded-cube approximation than the preceding real-limit obstruction, but it remains a statement within that threefold. A new existence mechanism is still required to place every deformation class into one bounded-cube range.
