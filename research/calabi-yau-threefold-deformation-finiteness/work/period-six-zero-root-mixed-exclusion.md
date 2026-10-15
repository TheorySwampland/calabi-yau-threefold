# The mixed boundary cannot leave a zero-outer six-conifold root

Date: 2026-10-16. Batch 35. For the actual six-conifold constant side, a zero-outer boundary root cannot attach all outer energy one to a five-conifold branch with mixed order-six boundary. The exclusion uses the accepted anchored quasi-unipotent collar theorem. It does not identify the five individual conifold factors with the earlier five-conifold tuple.

## Root and branch

Use the [actual constant six-conifold cut](period-six-constant-carrier.md), whose finite boundary is \(F=(WD)^{-1}\). Assume its component adjacent to \(F\) has \(\alpha=0\). The complementary original-MUM–three-conifold branch has zero outer arrow, so finite-node matching fixes top character one at \(F\).

The accepted branch count and the actual invariant-lattice/quadratic-refinement restriction reduce all outer energy to a branch containing exactly five original conifolds. Its adjacent root has tuple

\[
(F,\tau_a,Q^{-1}),
\qquad Q=F\tau_a.
\tag{1}
\]

In the integral symplectic split basis \((p,r,w,d)\), write

\[
a=(x,z,y,h)^t,
\qquad a_E=(x,z,0,0)^t,
\qquad e=y^2-yh+h^2.
\]

The exact spectral filter gives \(e=0\) or \(e=1\). This note excludes \(e=0\).

First the component of the five-conifold branch adjacent to \(Q\) must itself carry all outer energy one. Every proper detached child has at most four original conifolds. Children with at most three have zero outer energy. An independent four-conifold child with quasi-unipotent boundary is excluded by the invariant index-three lattice together with the full family's quadratic refinement; a dependent four-conifold child has zero outer energy. These statements are invariant under actual transport inside the constant image group \(H\).

Thus no proper child carries positive outer energy. A child containing all five conifolds would leave its adjacent root with only the boundary and one node, contrary to stability. The component adjacent to \(Q\) therefore carries outer degree one. The accepted \(\beta=0\) bound is at most \(1/2\) here, so this component has both arrows nonzero. Its regular Higgs chain is absolutely irreducible.

The [bounded integral-lattice lemma](period-carrier-lattice-compactness.md#rank-and-jordan-retention) consequently retains the full exact Jordan type of its peripheral operator \(Q\). This supplies the collar anchor even when the five-conifold branch has zero-outer descendants.

## Mixed case

When \(e=0\), one has \(a=a_E\ne0\), and \(a\) lies in the real symplectic plane fixed by \(F\). In particular,

\[
[F,\tau_a]=0,
\qquad Q^6=I+6N_a,
\qquad N_a=aa^tJ,
\qquad\operatorname{rank}N_a=1.
\tag{2}
\]

The logarithm has positive rank-one primitive form on the five-conifold endpoint. By its retained Jordan type, it has a nonzero normalized limit there.

On the root endpoint, the opposite logarithm is negative. Polarization forces it to disappear in the pure component limit, so \(\tau_a\to I\) and \(Q^{-1}\to F^{-1}\). Equivalently, the semisimplification of the commuting pair \((F,\tau_a)\) kills its unipotent factor. The root representation is finite and its period map is constant.

Its top character under \(F\) is one by the finite-boundary matching. Therefore its top character at \(Q^{-1}\) is also one. The finite part of \(Q\) has a two-dimensional real fixed plane, exactly the plane containing its rank-one vanishing direction.

These are precisely the hypotheses of the accepted [anchored mixed order-six collar theorem](period-quasi-unipotent-collar.md#the-mixed-order-six-node). A constant top line with character one at one endpoint forces the midpoint norm of \(\log Q^6\) to be exponentially small in the collar modulus. The nonzero normalized logarithm at the other endpoint gives a polynomial lower bound. The two estimates contradict each other as the collar degenerates.

Hence

\[
\boxed{e=0\text{ is impossible in the actual zero-outer-root pattern}.}
\tag{3}
\]

No general quasi-unipotent character-matching assertion is needed.

## Remaining boundary

For \(e=1\), the exact formula is

\[
(Q-I)^4=0,
\qquad (Q-I)^3=a_Ea_E^tJ.
\tag{4}
\]

If \(a_E=0\), \(Q\) is a negative rank-one transvection. It cannot be the retained peripheral operator of the absolutely irreducible positive component just obtained. Thus every remaining case has \(a_E\ne0\), and \(Q\) is a positive regular MUM.

On the zero-outer root the semisimplification is the trivial outer plane plus a nonconstant two-conifold middle system. For example, normalize the norm-one finite coordinates to \((y,h)=(1,0)\). On the middle quotient the three operators are

\[
\left(
\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\right),
\tag{5}
\]

whose product is the identity. The two positive transvections generate an irreducible rank-two representation. The other norm-one vectors are equivalent by the finite rotation and sign reversal.

By the new [constant MUM finite-cluster theorem](period-mum-finite-cluster-constant.md), this nonconstant root cannot lie in the original MUM finite cluster. At least one exact infinite-order edge must separate them on the complementary three-conifold–MUM side.

Equations (4)–(5) describe a remaining attachment problem; they do not realize it or identify its five-factor Hurwitz orbit.

## Verification scope

The new argument is the carrier-location count, the resulting retained anchor, and the application of the accepted collar theorem. The boundary identities are accepted inputs from the preceding spectral filter. No earlier certificate is rerun.
