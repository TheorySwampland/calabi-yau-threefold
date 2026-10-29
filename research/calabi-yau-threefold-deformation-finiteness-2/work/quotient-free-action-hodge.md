# Free-action Hodge data and actual invariant selectors

Date: 2026-10-28. Status: a positive actual finite-kernel sector and a compact geometric obstruction to an equivariant Riemann–Roch shortcut. The new deductions await independent review. The unrestricted higher-rank quotient problem and the remaining trace-boundary alternatives are not resolved. All earlier packets remain frozen.

## What freeness can force

Let \(Y\) be a smooth projective strict Calabi–Yau threefold. In the non-elementary residual case, its full Chern-null nef face is nonzero and contains no nonzero rational class. Retain the actual Lorentz core \(L\), its rational envelope \(E\), and the field commutant \(\mathbb F\) from [the actual-core theorem](quotient-actual-core-geometry.md#the-character-kernel-has-a-simple-rational-envelope). Write

\[
 m=[\mathbb F:\mathbb Q]\ge2,
 \qquad d=\dim_{\mathbb R}L,
 \qquad \dim_{\mathbb Q}E=md.
 \tag{1}
\]

These inputs apply in both the cubic-zero and exceptional Clifford branches. Total reality of \(\mathbb F\) is unnecessary here. Every finite subgroup acts \(\mathbb F\)-linearly on \(E\), so

\[
 \operatorname{codim}_{E}E^G
 =m\operatorname{codim}_{L}L^G.
 \tag{2}
\]

Let \(\mu_{\mathbb R}(G)\) be the smallest dimension of a nontrivial real representation of a nontrivial finite group \(G\); faithfulness is not required. For a free action put

\[
 \delta_G=\rho(Y)-\rho(Y/G).
 \tag{3}
\]

**Theorem 1.** If

\[
 \boxed{\delta_G<m\mu_{\mathbb R}(G),}
 \tag{4}
\]

then \(G\) lies in the finite actual normal subgroup

\[
 N_L=\ker\bigl(\operatorname{Aut}(Y)\longrightarrow\operatorname{PGL}(L)\bigr).
 \tag{5}
\]

All groups meeting (4) therefore have finitely many actual conjugacy types on this fixed source, and one actual ample line bundle can be simultaneously linearized for all of them.

Indeed, a nontrivial action on \(L\) moves at least \(\mu_{\mathbb R}(G)\) real directions. Equation (2) would then move at least \(m\mu_{\mathbb R}(G)\) rational divisor directions, contradicting (4). Thus the action on \(L\) is trivial. Finiteness in (5) is the retained actual core-kernel theorem: an infinite-order element has two distinct Perron eigenvalues on \(L\), while a torsion numerical subgroup and the numerical automorphism kernel are finite. It is not a statement about an arithmetic tensor stabilizer.

For an ample line bundle \(A\), the actual bundle

\[
 A_* =\bigotimes_{g\in N_L}g^*A
 \tag{6}
\]

has its canonical permutation linearization. Its restriction to each free subgroup descends to an ample quotient bundle. This proves a fixed-source selector bound, not merely a bound on orders or cohomological images. The complete argument is in [the character companion](quotient-free-core-character.md#a-moved-dimension-criterion).

## The part of middle cohomology that can move

Put

\[
 b=h^{2,1}(Y),\qquad
 e=\rho(Y)-b=\tfrac12\chi_{\mathrm{top}}(Y),\qquad n=|G|.
 \tag{7}
\]

Let \(T\subset H^3(Y,\mathbb Q)\) be the smallest rational Hodge substructure containing \(H^{3,0}(Y)\). Its polarized orthogonal complement \(W\) has Hodge types \((2,1)\) and \((1,2)\). Set

\[
 H^3(Y,\mathbb Q)=T\perp W,
 \qquad w=\dim_{\mathbb C}W^{1,2}.
 \tag{8}
\]

**Lemma 2.** Every finite free action fixes \(T\) pointwise.

For a nonidentity free automorphism, holomorphic Lefschetz applied to \(\mathcal O_Y\) makes its action on the volume form the identity. Its rational fixed space in \(H^3\) is a Hodge substructure containing \(H^{3,0}\), so it contains \(T\). Apply this to every group element. In particular

\[
 b-h^{2,1}(Y/G)\le w.
 \tag{9}
\]

This uses the actual free action. It does not replace a polarized Hodge summand by an assumed geometric fibration or correspondence.

The retained [free regular-representation identity](finite-action-period-kernel.md#regular-representation-correction), from holomorphic Lefschetz for \(\Omega_Y^1\), is

\[
 [H^{1,1}(Y)]-[H^{1,2}(Y)]
 =\frac en[\mathbb C[G]].
 \tag{10}
\]

Taking invariant dimensions gives the exact moved-divisor budget

\[
 \boxed{\delta_G
 =b-h^{2,1}(Y/G)+e\left(1-\frac1n\right)
 \le w+e\left(1-\frac1n\right).}
 \tag{11}
\]

Equations (4) and (11) turn this Hodge information into a statement about the actual group. For example:

* If \(e>0\) and \(w+e\le m\), every finite free subgroup lies in the same finite actual \(N_L\).
* If \(e\le0\) and \(w<m\), the same conclusion holds.
* For groups with \(\operatorname{Hom}(G,\{\pm1\})=1\), one has \(\mu_{\mathbb R}(G)\ge2\), so \(m\) can be replaced by \(2m\) in these sufficient bounds.

The first item includes equality because \(e(1-1/n)<e\) for a nontrivial group. If \(H^3(Y,\mathbb Q)\) is simple, then \(w=0\). For negative \(e\), (11) excludes every nontrivial free action; for \(e=0\), it gives the retained numerical-triviality sector. The positive range \(0<e\le m\) is a new actual finite-kernel sector. It need not make the whole automorphism group finite.

These conclusions are stronger than saying that a free group injects into a finite middle-cohomology image. Such an injection alone does not control its possible lifts or their actual conjugacy. Here the budget forces the whole action into one finite subgroup of \(\operatorname{Aut}(Y)\).

## Bounded-family consequence and its quantifier

Using the retained generic actual-conjugacy bridge, Theorem 1 gives two unconditional rank-drop sectors for an algebraically bounded collection of smooth strict Calabi–Yau sources, with arbitrary source rank:

* All finite free quotients with \(\rho(Y)-\rho(Y/G)\le1\).
* All finite free quotients with \(\rho(Y)-\rho(Y/G)\le3\) and \(\operatorname{Hom}(G,\{\pm1\})=1\); in particular, odd-order groups in that rank-drop range.

Both collections meet finitely many of the problem's exact smooth-projective deformation classes. The separate inherited deformation-nef-spectrum/Martinelli–Schreieder–Tasin bridge upgrades them to algebraic boundedness, with its recorded evidence status. These sectors allow quotient Picard number at least four; they complement the earlier low-quotient-rank result.

The proof works on the genuine actual-action neighborhoods and strata used by [the retained bridge](quotient-irrational-action.md#a-generic-actual-conjugacy-bridge). The abstract group is fixed there, and the rank drop is locally constant on the actual cohomological local system. On every common geometric generic residual non-elementary source, \(m\ge2\). Thus the two rank-drop bounds imply (4). The other generic-source alternatives are the already handled finite-automorphism, rational-null, and elementary cases. The new step is actual finite-kernel containment; the spreading and exact deformation argument is inherited.

The sharper family criterion using \(m,w,e\) has an essential additional antecedent: its inequality must hold on the **common geometric generic source of every relevant genuine actual-action stratum**, for the selected generic actions. Simplicity of \(H^3\) at the generic point of a larger bounding family does not suffice. Free actions may be supported on special Hodge loci, including loci absent from that generic fiber. No global constructibility of \(m\) or \(T\), and no transport of an \(H^2\)-action through arbitrary specialization, is asserted. The rank-drop sectors avoid this issue because their defining condition persists on each actual connected action neighborhood.

## An actual obstruction to the effectivity shortcut

Freeness does not make an invariant negative class effective merely because its Chern and Riemann–Roch data vanish. The new [geometric companion](quotient-free-invariant-geometry.md) gives an actual example on the retained smooth free \(C_4\) tetraquadric

\[
 Y\subset(\mathbb P^1)^4,
 \qquad D=H_1+H_2-H_3-H_4,
 \qquad H=H_1+H_2+H_3+H_4.
 \tag{12}
\]

Both \(D\) and \(H\) have genuine cyclic linearizations. On the smooth quotient \(p:Y\to X\), write \(p^*d=D\) and \(p^*A=H\). Then

\[
 A^3=12,\qquad c_2(X)A=24,
 \qquad d^3=c_2(X)d=A^2d=0,
 \qquad Ad^2=-4.
 \tag{13}
\]

The line bundles \(\mathcal O_X(d)\) and \(\mathcal O_X(-d)\) are acyclic. Every nonzero multiple has no section, and neither sign is pseudoeffective. Upstairs the hypersurface sequence has an acyclic \(\mathcal O_{\mathbb P^1}(-1)\) factor in both ambient terms; moreover

\[
 DH_1H_2=-4,
 \qquad (-D)H_3H_4=-4.
 \tag{14}
\]

These negative degrees against products of nef divisors exclude pseudoeffectivity of either sign. This proves noneffectivity of all nonzero multiples, without asserting their acyclicity. Even twisted differential Riemann–Roch gives

\[
 \chi\bigl(X,\Omega_X^1\otimes\mathcal O_X(kd)\bigr)=16
 \quad(k\in\mathbb Z),
 \tag{15}
\]

while the corresponding line bundles have no sections for \(k\ne0\).

The primary free construction is [Bini–Favale–Neves–Pignatelli, arXiv:1211.2390v2, §4.1 and Corollary 4.2](https://arxiv.org/pdf/1211.2390v2); the companion provides the explicit linearization, Koszul and intersection calculations. Its source has \(C_0(Y)=\{0\}\), so it is outside the residual non-elementary setting. The class is only asserted to be \(G\)-fixed. It is not a realization of the stronger full trace witness and does not challenge bounded quotient selection: (13) already supplies a small ample polarization.

Its Hodge numbers also illustrate the scope of (11). Here \((\rho,b)=(4,68)\), while the free quotient has \((2,18)\), so the moving \(H^{1,2}\) space has dimension \(50\). Lemma 2 forces \(w\ge50\) on this actual free-action locus. The Hodge-small hypothesis cannot be silently imported from a different generic source.

## What survives outside the character budget

The trace alternatives have actual information beyond the numerical data of the example. A trace-positive fixed witness \(n_0\) is fixed by the large actual character-kernel subgroup, annihilates the nef core, and has prescribed field coordinates. Those conditions are not contradicted by the example.

Freeness and descent alone do not turn such a witness into an effective class. Every finite subgroup lies in the character kernel, so it fixes \(n_0\). On a free quotient there is a real divisor class \(n_X\) with \(p^*n_X=n_0\). Finite étale pullback and pushforward give the exact equivalence

\[
 n_X\text{ is numerically }\mathbb R\text{-effective}
 \Longleftrightarrow
 p^*n_X\text{ is numerically }\mathbb R\text{-effective}.
 \tag{16}
\]

The forward direction is pullback; the reverse is pushforward divided by the degree. Thus the trace witness's proved failure of finite numerical real effectivity survives on the actual smooth quotient. Its negative Hodge square survives as well: choose an ample quotient class and use the orthogonality of \(n_0\) to a timelike nef core class upstairs. This is a transport statement conditional on an actual witness, not a construction of one or a claim that it is fixed by every quotient automorphism.

Similarly, a group-invariant irrational nef Chern-null limit descends as a real class. Rationality is not gained by finite étale descent; a rational quotient class would pull back rational. These facts leave the large-budget trace sector unresolved.

The positive result of this packet is therefore the actual finite-kernel criterion and its properly quantified family sectors. Outside (4) or (11), Lefschetz identities still constrain representations but do not yet bound invariant ample representatives or actual free-subgroup conjugacy. The compact example shows why an effectivity argument needs additional nef-core geometry rather than an equivariant Euler character alone.

## Source boundary

The regular-representation identity, finite actual core kernel, field multiplicity, generic actual-conjugacy bridge and deformation-spectrum upgrade are retained at their recorded evidence status. The Hodge-generated-part lemma, its moved-dimension comparison, and the explicit free-quotient line-bundle calculation are new deductions. No arithmetic-conjugacy substitution, generic-Hodge specialization shortcut, effective representative of the irrational trace witness, or withdrawn Type-III Chern estimate is used.
