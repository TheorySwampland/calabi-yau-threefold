# Contraction of a zero-defect K3 block

Date: 2026-10-27. Status: derived contraction result in the actual projective dlt setting, pending mathematical review. It removes an arbitrary zero-defect block while preserving the family over the punctured base. It does not identify nearby cycles on the resulting singular total space with an ordinary semistable formula.

## Setting and result

Use the actual degeneration

\[
f:\mathcal X\longrightarrow(C,0)
\]

from [dlt-k3-chain-reflexive-cap.md](dlt-k3-chain-reflexive-cap.md): the total space is normal and \(\mathbb Q\)-factorial, \((\mathcal X,F)\) is dlt, the connected fiber \(F\) is reduced, and, after shrinking the base,

\[
K_{\mathcal X}\sim0.
\]

The fiber graph is a path. Let \(V_1,\ldots,V_m\), \(m\ge1\), be a consecutive block of internal components whose actual rational defects vanish. The theorem in [dlt-k3-link-root-defect.md](dlt-k3-link-root-defect.md) identifies each with a standard split \(\mathbb Q\)-projective-line bundle over one common Du Val K3 surface \(S\). Use the actual interface identifications to identify their two sections and the successive bases with \(S\).

There is a projective birational morphism over \(C\)

\[
g:\mathcal X\longrightarrow\mathcal Y
\tag{1}
\]

with these properties.

* It contracts precisely the connected chains of ruling fibers in \(V_1\cup\cdots\cup V_m\) to \(S\), and is an isomorphism outside that block.
* The total space \(\mathcal Y\) is \(\mathbb Q\)-factorial, Gorenstein, and canonical; the contraction is crepant.
* The induced family \(f':\mathcal Y\to C\) is flat and has reduced central fiber \(F'\). Every component outside the block is unchanged as a variety, and the two neighboring components meet along the common \(S\).
* The restriction over \(C\setminus\{0\}\) is an isomorphism. All smooth-fiber Hodge numbers, the variation on the punctured base, and its limit mixed Hodge structure are therefore unchanged.
* The pair \((\mathcal Y,F')\) is log canonical. It generally fails to be dlt; smoothness and ordinary semistability are not preserved.

The result uses the actual total space and its relative ample divisors. It is not a smoothing construction from an abstract list of log Calabi–Yau components.

## Numerical identity on the block

Write \(D_{i,-},D_{i,+}\) for the two sections of \(V_i\to S\). Since the original fiber is reduced, Cartier, and has no triple stratum,

\[
V_i|_{V_i}=-D_{i,-}-D_{i,+},
\qquad
V_{i-1}|_{V_i}=D_{i,-},
\qquad
V_{i+1}|_{V_i}=D_{i,+},
\tag{2}
\]

where terms from outside the chosen block are omitted only when forming its supported sum. These are \(\mathbb Q\)-Cartier divisor identities. Their coefficients are one because the original total space is ordinarily semistable at the generic point of every interface.

Choose an \(f\)-ample Cartier divisor \(A\), and let

\[
a_i=A\cdot\ell_i>0
\]

be its degree on a general ruling fiber of \(V_i\). Let \(B_j\), \(0\le j\le m\), be the restriction of \(A\) to the \(j\)-th interface, transported to \(S\). Every \(B_j\) is ample Cartier.

The positive normal class \(N\in\operatorname{Pic}(S)\otimes\mathbb Q\) is constant along a zero-defect block. On a split \(\mathbb Q\)-bundle, the usual projective-bundle identities hold in \(\operatorname{Pic}\otimes\mathbb Q\): they can be checked on the finite local product covers and descended. In particular,

\[
D_{i,+}\sim_{\mathbb Q}D_{i,-}-\pi_i^*N,
\qquad
A|_{V_i}\sim_{\mathbb Q}a_iD_{i,-}+\pi_i^*B_i,
\]

so

\[
B_{i-1}-B_i=a_iN.
\tag{3}
\]

The degree-zero descent used here also follows by trivializing a suitable Cartier multiple on the local finite product cover: a fiberwise degree-zero line bundle is pulled back from the base.

## Supporting divisor

Solve the Cartan system

\[
2c_i-c_{i-1}-c_{i+1}=a_i,
\qquad c_0=c_{m+1}=0.
\tag{4}
\]

The inverse of the \(A_m\) Cartan matrix has strictly positive entries, so every \(c_i>0\). Define

\[
E=\sum_{i=1}^m c_iV_i,
\qquad
L=A+E.
\tag{5}
\]

For each \(V_i\), (2)–(4) cancel the fiber degree of \(L|_{V_i}\). More precisely,

\[
L|_{V_i}
\sim_{\mathbb Q}
\pi_i^*\bigl(B_i+(c_i-c_{i+1})N\bigr).
\]

The class in parentheses is independent of \(i\), by (3)–(4), and summing the successive differences gives

\[
L|_{V_i}\sim_{\mathbb Q}\pi_i^*B,
\qquad
B=\frac1{m+1}\sum_{j=0}^mB_j.
\tag{6}
\]

Thus \(B\) is ample. A curve contained in the block has \(L\)-degree zero exactly when it is a ruling fiber. For a curve not contained in the block, the effective \(\mathbb Q\)-Cartier divisor \(E\) has nonnegative intersection and the relatively ample divisor \(A\) has positive intersection. Hence \(L\) is \(f\)-nef and its null curves are exactly the ruling curves in the chosen block.

Choose a sufficiently small positive rational \(\epsilon\) so that \((\mathcal X,\epsilon E)\) is klt. This follows by decreasing the coefficients of the dlt boundary \(F\) to values strictly below one. For \(n>\epsilon\),

\[
nL-(K_{\mathcal X}+\epsilon E)
\sim_{\mathbb Q}(n-\epsilon)L+\epsilon A,
\tag{7}
\]

which is \(f\)-ample. Apply the relative Kawamata–Shokurov base-point-free theorem to a Cartier multiple of \(L\). One primary reference in precisely this relative form is [Fujino, *Base point free theorems*, Theorem 2.1](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf); for an effective klt boundary its saturation condition is automatic.

The resulting contraction is (1). Its positive-dimensional fibers lie in the block and are exactly its connected ruling chains. Normality and the connected-fiber factorization make it an isomorphism outside the block. In particular it is an isomorphism over the punctured base.

## Target and remaining component

For completeness, the target is \(\mathbb Q\)-factorial. The contracted numerical cone is generated by \([\ell_1],\ldots,[\ell_m]\), and these classes are independent because the intersection matrix of the \(V_i\) against them is the negative \(A_m\) Cartan matrix. The divisor \(-E\) is \(g\)-ample, since

\[
-E\cdot\ell_i=a_i>0.
\]

A \(g\)-numerically trivial Cartier divisor descends after a positive multiple: apply the same base-point-free theorem over \(\mathcal Y\) to that divisor and its negative, using the klt pair \((\mathcal X,\epsilon E)\) and the \(g\)-ample class \(-\epsilon E\). Both signs are relatively generated after a multiple, which gives local trivializations descending to the base. For a prime divisor on \(\mathcal Y\), take its \(\mathbb Q\)-Cartier strict transform on \(\mathcal X\) and add a rational combination of the \(V_i\) to make every \(\ell_i\)-intersection zero. The Cartan matrix is invertible, so this is always possible. Descent proves the prime divisor \(\mathbb Q\)-Cartier.

The rational volume form with zero divisor on \(\mathcal X\) has zero divisor on \(\mathcal Y\) as well. Thus \(K_{\mathcal Y}=0\) is Cartier for these compatible choices, and

\[
K_{\mathcal X}=g^*K_{\mathcal Y}.
\]

The original total space is canonical: it is klt and its canonical class is Cartier. Crepancy makes \(\mathcal Y\) canonical too. It is Cohen–Macaulay, and its dominant morphism to the smooth curve is flat. The central Cartier fiber is generically reduced with multiplicity one on every surviving component, hence is reduced.

Let \(W_-\) and \(W_+\) be the neighboring components at the two ends of the block, with images \(W'_-\), \(W'_+\). Killing fiber intersections determines their pullbacks:

\[
g^*W'_-
=W_-+\sum_{i=1}^m\frac{m+1-i}{m+1}V_i,
\]

\[
g^*W'_+
=W_++\sum_{i=1}^m\frac{i}{m+1}V_i.
\tag{8}
\]

Each pair on \(\mathcal X\) with boundary equal to one right-hand side in (8) is plt: it is obtained from the original dlt pair by retaining just one coefficient-one component and making all the displayed additional coefficients strictly less than one. Crepancy then makes \((\mathcal Y,W'_- )\) and \((\mathcal Y,W'_+)\) plt. Their boundary components are normal.

The restrictions \(W_\pm\to W'_\pm\) contract no curve, so are finite birational maps to normal varieties, hence isomorphisms. All other surviving components are disjoint from the exceptional block and are unchanged. The two boundary sections are identified according to the ruling maps; the reduced image of the block is the common normal surface \(S\).

Since the base parameter is unchanged,

\[
g^*F'=F,
\qquad
K_{\mathcal X}+F=g^*(K_{\mathcal Y}+F').
\tag{9}
\]

Thus \((\mathcal Y,F')\) is log canonical.

## Nearby cycle and thickness

Proper compatibility of nearby cycles gives

\[
R\psi_{f'}\mathbb Q
\simeq Rg_{0*}R\psi_f\mathbb Q,
\tag{10}
\]

because \(g\) is an isomorphism over the punctured base. A complex-algebraic statement of this compatibility is [Achar–Riche, Proposition 9.1.4(1)](https://riche.perso.math.cnrs.fr/central.pdf). Taking hypercohomology recovers the same smooth-fiber cohomology. The stronger assertion about Hodge structures follows already from the actual isomorphism of smooth families over the punctured curve.

Equation (10) pushes the exceptional-block contribution into the new double locus. It does not assert that the nearby-cycle complex becomes the constant sheaf of the shortened central fiber.

At a general smooth point of \(S\), a transverse surface slice of the contraction resolves a chain of \(m\) rational \((-2)\)-curves. Its target is an \(A_m\) surface singularity, and the unchanged base parameter has the local form

\[
xy=t^{m+1}.
\tag{11}
\]

Equivalently, restricting (8) to the opposite surviving component gives

\[
W'_-|_{W'_+}=\frac1{m+1}S
\]

near the new interface. Thus the unbounded number of zero-defect components becomes transverse thickness, rather than disappearing from the total-space model. Even an initially smooth semistable total space generally becomes singular after this contraction.

At a Du Val point of \(S\), the quotient description of each component does not, by itself, identify the formal fourfold germ with a product or quotient of (11). No such identification is used in the contraction proof or in (10).

## Scope

Every consecutive zero-defect block can therefore be removed from the actual projective degeneration by a crepant contraction preserving its smooth fibers. The same construction can be applied simultaneously to disjoint maximal blocks.

The shortened central fiber has unchanged surviving component varieties. Its total-space singularity and nearby-cycle data may retain arbitrarily large thickness parameters. A uniform control of singular small models and of nearby cycles at the Du Val points is still needed before the singular-chain Hodge bound follows. The smooth semistable cohomological formula cannot simply be applied to \((\mathcal Y,F')\).
