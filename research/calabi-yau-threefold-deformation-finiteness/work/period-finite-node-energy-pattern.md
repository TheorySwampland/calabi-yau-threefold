# A finite-node boundary pattern preserves all required Higgs energy

Date: 2026-10-14. Status: explicit existence of polarized real CY-type variations on two normalization components, with inverse finite node monodromies and exactly the total Higgs energy required by the [ten-puncture family](period-new-parabolic.md). This is a surviving boundary pattern, not a realization or a degeneration of its prescribed integral monodromy.

## Result

There are two-component configurations with the following local data.

* The first component has four positive conifold punctures and one finite node.
* The second has five positive conifold punctures, one MUM puncture, and the inverse finite node.
* Each component carries a polarized real VHS of weight three and Hodge numbers \((1,1,1,1)\).
* The parabolic top and middle Hodge degrees add to \((1,3)\). Consequently their outer-arrow energies add to one, their middle-arrow energies add to four, and their total Higgs energies add to six.

Two choices are available:

| Node characteristic polynomial | First component \((A_+,B_+)\) | Second component \((A_-,B_-)\) |
| --- | --- | --- |
| \(\Phi_{10}\) | \((1/10,13/10)\) | \((9/10,17/10)\) |
| \(\Phi_{12}\) | \((1/12,17/12)\) | \((11/12,19/12)\) |

Here \(A=\operatorname{pardeg}E^{3,0}\) and \(B=\operatorname{pardeg}E^{2,1}\). Both components have nonzero outer arrow, so neither has a fixed part. Correction, 2026-10-14: the order-ten integral tuple in [the mixed four-cluster calculation](period-mixed-four-cluster.md) and the later actual family block have the opposite signed finite class from the first component here. The [corrected phase convention and Hodge exclusion](period-actual-finite-cluster.md#hodge-exclusion) exclude CY-type realization of those integral leaf tuples; they cannot be matched to this real construction.

Thus positive conifold count, fixed-part detection, and conservation of each Higgs-arrow energy permit this real boundary pattern. The precise signed real finite class supplies additional information: it already separates this pattern from the actual integral leaf treated in the linked exclusion. Other transported integral tuples and further degeneration require separate analysis.

## Construction on a root stack

Let

\[
(m,k)=(10,3)\quad\text{or}\quad(12,5).
\tag{1}
\]

On each component let \(\pi:X\to\mathbf P^1\) be the root stack of order \(m\) at the node point. Write \(P\) for its root divisor, so that

\[
mP=\pi^*p,\qquad \deg P=1/m.
\tag{2}
\]

This is also a convenient notation for parabolic line bundles with weights in \(\frac1m\mathbf Z\). Equivalence with equivariant Higgs bundles on a ramified cover is established in [Biswas–Majumder–Wong, *Parabolic Higgs bundles and Gamma-Higgs bundles*](https://doi.org/10.1017/S1446788713000335). The root-stack construction below avoids inferring finite monodromy merely from the eigenvalues of an ordinary logarithmic Higgs residue.

For the four-conifold component, write \(D_+\) for the four marked points and put

\[
\begin{aligned}
K_+&=\Omega^1_X(\log D_+)
=\pi^*\mathcal O(2)\otimes\mathcal O((m-1)P),\\
L_+&=\mathcal O(P),\\
M_+&=\pi^*\mathcal O(1)\otimes\mathcal O(kP).
\end{aligned}
\tag{3}
\]

The two required sections exist with divisors

\[
\begin{aligned}
\alpha_+&\in H^0(M_+L_+^{-1}K_+),
&\operatorname{div}\alpha_+&=D_++(k-2)P,\\
\beta_+&\in H^0(M_+^{-2}K_+),
&\operatorname{div}\beta_+&=(m-1-2k)P.
\end{aligned}
\tag{4}
\]

For the second component let \(D_-\) be its five conifold points, let \(z_0\) be the MUM point, and choose an ordinary point \(q\) distinct from these and the node. Set

\[
\begin{aligned}
K_-&=\Omega^1_X(\log(D_-+z_0))
=\pi^*\mathcal O(4)\otimes\mathcal O((m-1)P),\\
L_-&=\mathcal O((m-1)P),\\
M_-&=\pi^*\mathcal O(1)\otimes\mathcal O((m-k)P).
\end{aligned}
\tag{5}
\]

Choose

\[
\begin{aligned}
\alpha_-&\in H^0(M_-L_-^{-1}K_-),
&\operatorname{div}\alpha_-&=D_-+(m-k)P,\\
\beta_-&\in H^0(M_-^{-2}K_-),
&\operatorname{div}\beta_-&=q+(2k-1)P.
\end{aligned}
\tag{6}
\]

For example, the first bundle in (6) is \(\pi^*\mathcal O(5)\otimes\mathcal O((m-k)P)\). The second is isomorphic to \(\pi^*\mathcal O(1)\otimes\mathcal O((2k-1)P)\), using (2). Thus the displayed divisors give actual sections, not only matching numerical degrees.

On either component form

\[
E=L\oplus M\oplus M^{-1}\oplus L^{-1},
\qquad
\theta=
\begin{pmatrix}
0&0&0&0\\
\alpha&0&0&0\\
0&\beta&0&0\\
0&0&\alpha&0
\end{pmatrix}.
\tag{7}
\]

Give the summands types \((3,0),(2,1),(1,2),(0,3)\). The standard alternating pairing between dual summands makes (7) symplectic, with the same signs as in [the real Higgs construction](period-higgs-realization.md#real-structure-and-polarization).

## Stability and real variation

The generic Higgs operator in (7) is a single length-four Jordan block. Every proper saturated invariant subbundle is therefore one of the three terminal sums. Their parabolic degrees are

\[
-A,\qquad -(A+B),\qquad -A.
\tag{8}
\]

For the first component,

\[
A_+=1/m,
\qquad B_+=1+k/m;
\tag{9}
\]

for the second,

\[
A_-=1-1/m,
\qquad B_-=2-k/m.
\tag{10}
\]

All three degrees in (8) are strictly negative in both cases. The rank-four bundle has total parabolic degree zero, so both logarithmic orbifold Higgs bundles are stable.

The tame harmonic correspondence then supplies polarized complex variations. One may apply it after a finite orbifold cover and descend the equivariant harmonic metric, or work directly with rational parabolic weights. The correspondence for real groups and prescribed puncture holonomy is given by [Biquard–García-Prada–Mundet i Riera, *Parabolic Higgs bundles and representations of the fundamental group of a punctured surface into a real group*](https://doi.org/10.1016/j.aim.2020.107305). More specifically here, the duality, harmonic-metric uniqueness, and flat antilinear involution in [the existing chain construction](period-higgs-realization.md#real-structure-and-polarization) apply unchanged to the orbifold lines in (7). They give a rank-four real local system and a real alternating polarization with the required Hodge signs.

This proves actual global real VHS existence on each smooth punctured component. Neither construction claims an invariant integral lattice.

## Local type and inverse node

At every original conifold point the outer arrows vanish simply and the middle arrow does not vanish. Their residues therefore have partition \([2,1,1]\), of the positive conifold sign. At \(z_0\), all three arrows of (7) have nonzero logarithmic residue, giving the Hodge–Tate MUM partition \([4]\).

The node is an ordinary point on the local orbifold chart: the Higgs field has no pole there. In a uniformizer on the \(m\)-fold chart, its three arrow orders are

\[
\begin{array}{c|cc}
&\text{first component}&\text{second component}\\ \hline
\alpha&k-2&m-k\\
\beta&m-1-2k&2k-1\\
\alpha&k-2&m-k.
\end{array}
\tag{11}
\]

Every number in (11) is nonnegative. Thus the local harmonic bundle and its variation extend on the chart, and the downstairs node monodromy is finite. The isotropy weights on the ordered Hodge lines are

\[
\frac1m(1,k,m-k,m-1)
\quad\text{and}\quad
\frac1m(m-1,m-k,k,1),
\tag{12}
\]

respectively. These are positive parabolic weights; the period-action eigencharacter is \(e^{+2\pi i\alpha}\), as derived in [the phase convention](period-actual-finite-cluster.md#phase-convention). The second list is the negative of the first, modulo one, on each Hodge summand. Both lists have four distinct eigencharacters. Consequently the node monodromies have characteristic polynomial \(\Phi_m\) and are inverse up to a real polarization-preserving conjugation. Their extended polarized Hodge flags can also be identified: first use transitivity of the real symplectic group on this period domain and then match the specified eigencharacter on each Hodge line. This is stronger than equality of their complex characteristic polynomials.

## Energy and zero count

Parabolic Chern–Weil theory for (7) gives outer-arrow energy \(A\), middle-arrow energy \(A+B\), and total Higgs energy \(3A+B\). Equations (9)–(10) give

\[
\begin{aligned}
A_++A_-&=1,\\
B_++B_-&=3,\\
(A_++B_+)+(A_-+B_-)&=4,\\
(3A_++B_+)+(3A_-+B_-)&=6.
\end{aligned}
\tag{13}
\]

These are exactly the three separate-arrow totals of the ten-puncture profile. No positive energy deficit is left for a shrinking neck.

There is also an exact divisor budget. Expressing the arrows as logarithmic forms at the coarse node, their nonnegative parabolic orders there are

\[
\begin{array}{c|cc|c}
&\text{first component}&\text{second component}&\text{sum}\\ \hline
\alpha&(k-1)/m&(m-k+1)/m&1\\
\beta&(m-2k)/m&2k/m&1.
\end{array}
\tag{14}
\]

For example, a holomorphic orbifold expression \(z^a\,dz\) becomes an arrow of logarithmic parabolic order \((a+1)/m\) downstairs; this converts (11) into (14). The nine original conifolds supply nine simple outer zeros, and the two sides of the finite node supply the remaining total order one. The node similarly accounts for one middle zero, while \(q\) supplies the other. This reproduces the full divisor degrees ten and two in the global profile.

Thus the additional outer zero and one middle zero may be accounted for at such a finite node. In this boundary pattern there is no requirement for them to remain as two distinct marked interior points on a limiting component.

## Scope

The constructions prove that both components exist separately as polarized real variations, that their node data can be identified inversely, and that all required degree, divisor, and energy sums agree. They do not prove that these components occur as a degeneration of \(\rho_n\), that their representations preserve compatible integral lattices, or that the pair smooths through the prescribed ten-puncture representation. A VHS gluing or smoothing theorem with those additional constraints has not been supplied.

The explicit \(\Phi_{10}\) integral cluster in [the companion note](period-mixed-four-cluster.md) and the [actual transported block](period-actual-finite-cluster.md) have the opposite signed finite class from this first component and admit no CY-type VHS on the entire four-conifold leaf. The real constructions in this note therefore remain separate examples, not candidates realizing those particular integral tuples. This does not exclude other transported clusters or further stable degeneration. The earlier [identity-tail exclusion](period-identity-tail-neck.md) is unaffected.
