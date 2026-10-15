# Only the finite complementary form remains for a TC3 carrier

Date: 2026-10-16. Batch 32. Status: a new exclusion of every norm-one and norm-three complementary form for an actual positive-outer \(TC^3\)-carrier. Starting from the [carrier reduction](period-exterior-away-carrier.md) and its corrected node orientation, the argument treats all integral parameters in the two nonzero-norm families. Only \(v=r\), with a finite positive order-six carrier node, remains.

The setting is an actual stable degeneration of the six-punctured exterior, with pure polarized CY-type component limits after independent real symplectic normalization, integral prelimit word traces, and a positive-outer carrier in a branch containing the original MUM marking and three conifolds. Use the fixed polarization \(S=-J\) and period-action convention throughout. No character-rigidity inference from \(H^1_{\mathrm{par}}(V)=0\) is made.

## Correct node orientation

Use the existing exterior notation

\[
r=f_1,\quad w=e_2+3f_1,\quad d=f_2,
\quad A=\tau_w\tau_d,\quad K=A\tau_r^{-1},
\quad D=K\tau_v.
\tag{1}
\]

The complementary original markings are \(K\) and one transported conifold \(\tau_v\). Their product is \(D\). Their three-point component therefore has new peripheral node \(D^{-1}\), while the opposite carrier component has peripheral node \(D\). The product of the original markings inside the \(TC^3\)-cluster is \(D^{-1}\); that cluster product must not be identified with the carrier's new peripheral matrix.

For example, the displayed original exterior tuple satisfies

\[
T'\tau_a\tau_c\tau_e\tau_rK=I,
\qquad \tau_rK=K\tau_r=A.
\]

The \(TC^3\)-root tuple is consequently \((T',\tau_a,\tau_c,\tau_e,A)\). Its node is \(A\), not \(A^{-1}\).

The determinant and cyclotomic calculations in the carrier reduction are unchanged by inversion. They give, after simultaneous integral conjugation,

\[
v=r,\qquad v=w+pr,\qquad v=w-d+pr,
\qquad p\in\mathbf Z.
\tag{2}
\]

Here the norms of the \((w,d)\)-coordinates are respectively \(0,1,3\). Every integral parameter in this list is considered below.

## The complementary component

The complement of the \(TC^3\)-branch contains exactly two original markings, \(K\) and a conifold \(C\). Together with the cut node these are three external ends. A stable genus-zero tree with three ends has only one vertex, so the complementary side is one three-point component \(Z\).

The [mixed-node theorem](period-exterior-k-zero-outer.md) gives \(\alpha_Z=0\). Hence the real outer Hodge pair is a unitary rank-two subsystem \(U\), and its symplectic orthogonal complement is the middle rank-two subsystem \(W\):

\[
V_Z=U\oplus W,
\qquad U_{\mathbf C}=E^{3,0}\oplus E^{0,3},
\qquad W_{\mathbf C}=E^{2,1}\oplus E^{1,2}.
\tag{3}
\]

Let \(K_Z,C_Z,B_Z\) be its three peripheral matrices, with product one after choices of paths and order. The order does not affect the following argument. The mixed-node theorem gives

\[
\operatorname{Spec}(K_Z)=\{1,1,\zeta_6,\zeta_6^{-1}\},
\qquad K_Z^6=I,
\qquad \zeta_6=e^{2\pi i/6}.
\tag{4}
\]

The conifold \(C_Z\) is unipotent, possibly trivial. Its restriction to the unitary system \(U\) is identity. The product relation on \(U\) therefore implies

\[
B_Z|_U=(K_Z|_U)^{-1}.
\tag{5}
\]

In the norm-one family the node spectrum is \(\{1,1,i,-i\}\). Its intersection with (4) is \(\{1\}\). Thus

\[
\boxed{K_Z|_U=B_Z|_U=I.}
\tag{6}
\]

In particular the complementary top Hodge line has node Chern parallel holonomy exactly one. This is obtained on the actual complementary component and requires no common flat frame between components.

## Chern holonomy at a rank-one quasi-unipotent cusp

The [collar Chern identity](period-node-hodge-holonomy.md#chern-identity) holds for every Hermitian line, but its previous cusp-character formulation treated finite monodromy. The following extension covers the rank-one quasi-unipotent node needed here.

Let a polarized CY-type variation over a punctured disk have quasi-unipotent monodromy with nonzero unipotent logarithm of rank one. If its limiting outer Hodge eigencharacter is \(\lambda=e^{2\pi ia}\), \(0\le a<1\), then the top-line Chern parallel holonomy around a positively oriented circle tends to

\[
\boxed{\lambda^{-1}=e^{-2\pi ia}.}
\tag{7}
\]

Pass to \(t=u^m\) to remove the finite part, and put \(z=(\log u)/(2\pi i)\). Write \(N=\log M^m\), so \(N^2=0\). Holomorphic extension in the [nilpotent orbit theorem, Cattani–Kaplan, Theorem 2.1(i), printed p. 73](https://www.numdam.org/item/AST_1989__179-180__67_0.pdf) gives a nonvanishing holomorphic generator \(a(u)\) of the untwisted top line, whose actual top vector is \(e^{zN}a(u)\). The rank-one limiting mixed Hodge structure has types \((2,2),(1,1)\) and residual types \((3,0),(0,3)\). Consequently

\[
Na(0)=0,\qquad h_0=-iS(a(0),\overline{a(0)})>0.
\tag{8}
\]

No real splitting is required: \(N\) has type \((-1,-1)\), and the limiting top line maps nontrivially to the polarized weight-three residual quotient. Infinitesimal symplecticity gives the exact metric expression

\[
\begin{aligned}
h(u)
&=-iS(e^{zN}a(u),e^{\bar zN}\overline{a(u)})\\
&=-iS(a(u),\overline{a(u)})
-i(\bar z-z)S(a(u),N\overline{a(u)}).
\end{aligned}
\tag{9}
\]

The last pairing has zero constant and linear terms by (8). Holomorphicity gives uniform estimates on shrinking circles,

\[
h(u)=h_0+O(|u|)+O(|u|^2|\log|u||),
\qquad
u\frac{\partial h}{\partial u}
=O(|u|)+O(|u|^2|\log|u||).
\tag{10}
\]

The conjugate derivative has the same bound. Finite descent contributes \(|t|^{2a}\), as in the [finite-node period-action convention](period-node-hodge-holonomy.md#finite-node-character). Thus a coarse local frame has metric

\[
h_{\mathrm{coarse}}(t)=|t|^{2a}H(t),
\qquad H(t)\longrightarrow h_0>0,
\qquad t\partial_t\log H(t)\longrightarrow0,
\tag{11}
\]

uniformly on circles. Its Chern connection form is \(\partial\log h_{\mathrm{coarse}}\), whose circle integral is \(2\pi ia+o(1)\). Exponentiating the negative proves (7). The derivative estimate follows from the exact metric formula, rather than from differentiating a two-sided metric bound.

For an actual degenerating source collar, the [vanishing collar-energy estimate](period-node-hodge-holonomy.md#degenerating-variation) and the Chern identity now give inverse limiting top holonomies when the cusps are finite, rank-one quasi-unipotent as above, or flat unitary. This is a statement about scalar line holonomies, without identification of limiting flags in one vector space.

## Norm-one exclusion for every integral parameter

For \(v=w+pr\), the existing exact formula is

\[
\chi_D(X)=(X-1)^2\Phi_4(X),
\qquad D^4=I+(2p^2-4)N_r.
\tag{12}
\]

The coefficient never vanishes for integral \(p\). Since the actual carrier is absolutely irreducible, the [integral polynomial-relation lemma](period-exterior-pair-spectrum.md#integral-trace-lemma) prevents \(D^4-I\) from disappearing in its normalized limit: if the limit satisfied \(D^4=I\), the same fixed integer relation would hold for the prelimit carrier matrices eventually, contradicting (12).

For \(p=0,\pm1\), the coefficient in (12) is negative. Every nonzero rank-one limit has the forbidden negative primitive sign. These three parameters are excluded by the [nilpotent criterion](period-node-sign.md#nilpotent-criterion).

For \(|p|\ge2\), the retained rank-one nilpotent is positive and occurs at eigenvalue one. It therefore occupies the middle Hodge pair, while the nontrivial finite plane is outer. In particular the carrier top eigencharacter is one of \(i,-i\), and cannot equal one. This only uses the eigenspace assignment forced by the rank-one limiting mixed Hodge structure; no choice between the two signed quarter-turn characters is needed.

By (7), the carrier top Chern holonomy is also one of \(i,-i\), while the complementary top holonomy is one by (6). Their product is not one, contradicting vanishing outer collar energy. This excludes every \(|p|\ge2\), including unbounded transported parameters.

The entire norm-one family is therefore impossible. The argument does not assume a fixed total exterior outer energy or that the original MUM marking stays on the carrier component.

## Norm-three exclusion for every integral parameter

For \(v=w-d+pr\), the existing exact calculation gives

\[
\chi_D(X)=(X-1)^2(X+1)^2,
\qquad
D^2-I=
\begin{pmatrix}
0&0&0&0\\
0&0&0&0\\
p^2+2&-3p&0&0\\
-3p&6&0&0
\end{pmatrix}.
\tag{13}
\]

Except at \(p=\pm2\), there is a nonzero length-two block at each of the two real eigenvalues \(1\) and \(-1\). A polarized CY-type nilpotent orbit cannot retain both. Its two-dimensional primitive weight-four space would have conjugate types \((3,1),(1,3)\), and a real semisimple operator must act by the same real eigenvalue on these conjugate lines. Distinct eigenvalues \(1\) and \(-1\) are incompatible with this requirement.

Hence at least one block disappears in a pure carrier limit. After a subsequence the corresponding fixed polynomial relation is one of

\[
(D+I)(D^2-I)=0,
\qquad
(D-I)(D^2-I)=0.
\tag{14}
\]

Absolute irreducibility and integral relation retention transfer the chosen relation to the actual prelimit carrier matrices. The existing exact calculation says that the second expression never vanishes, while the first vanishes exactly at \(p=\pm2\). Thus only these two parameters could remain.

At \(p=2\), put \(u=r-d\). The exact opposite-orientation formula is

\[
D^{-2}=I+6N_u,
\qquad\text{so}\qquad D^2=I-6N_u.
\tag{15}
\]

The actual carrier node is \(D\), so its retained rank-one primitive form is negative. The polynomial relation \(D^2=I\) cannot hold in the irreducible limit without holding before passage to the limit. Its nilpotent part therefore cannot disappear, contradicting the nilpotent sign criterion. The form \(p=-2\) is conjugate and is excluded equally.

This excludes the entire norm-three family. No complementary three-point trace argument is necessary after the orientation is corrected.

## Remaining scope

Combining the two exclusions with (2), the sole remaining complementary form is

\[
\boxed{v=r,\qquad D=A,\qquad
\text{carrier node }A\text{ is finite positive of order six}.}
\tag{16}
\]

The proof allows the original MUM marking to migrate into a further branch. It neither establishes realization of (16), bounds the original integral MUM invariant, nor treats the four-conifold alternative. Those remain separate questions.
