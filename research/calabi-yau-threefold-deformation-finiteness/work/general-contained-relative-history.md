# Contained centers in a relative scalar history

Date: 2026-10-27. Status: an ordered incidence restriction for an actual relative history to an isolated scalar first target, and a geometric obstruction to eliminating every contained step by changing the comparison. The obstruction is realized by the existing scalar-to-quadric first wall. These statements do not prove the required signed cotangent-charge inequality. The deductions await independent mathematical review.

## Result

Retain the projective extremal canonical wall

\[
Y\longrightarrow Z\longleftarrow Y^+,
\tag{RH1}
\]

with scalar source \(Y\), and assume that the \(\mathbb Q\)-factorial target \(Y^+\) has only isolated singularities. The smooth source resolution \(f_0:X_0\to Y\) has disjoint exceptional planes \(E_1,\ldots,E_s\). Use the actual relative fixed part from [the adjacent-wall comparison](general-scalar-adjacent-compensation.md#the-relative-part-and-the-absolute-part):

\[
L_0=f_0^*D,
\qquad R_0=\sum_i r_iE_i\ge0,
\qquad P_{\mathrm{rel},0}=L_0-R_0.
\tag{RH2}
\]

Choose a \(P_{\mathrm{rel}}\)-directed sequence of elementary smooth flops over \(Z\) reaching a relative nef model

\[
X_0\dashrightarrow X_1\dashrightarrow\cdots
\dashrightarrow X_r\xrightarrow{f_r}Y^+,
\qquad P_{\mathrm{rel},r}=f_r^*B.
\tag{RH3}
\]

The relative section ring in (RH2) is that of the relatively ample target class \(B\). Relative finite-model preparation therefore supplies a history of this kind. There are no appended \(P_{\mathrm{rel}}\)-trivial flops in (RH3).

Two constraints follow.

* If two transformed planes first become incident at one step, a later step has negative intersection with one of them and positive intersection with the other. In particular, an isolated multiprime target fiber forces an actual later contained-center operation in this directed history.
* For any smooth comparison, a step whose old exceptional locus contains no curve in a given prime induces a projective birational morphism from the new prime's normalization to the old prime's normalization. Thus an entirely uncontained history would make every final normalization dominate its original \(\mathbb P^2\).

The second condition cannot always be arranged by changing or reordering the comparison. In the already constructed [scalar first wall with node-modulo-involution target](general-scalar-flop-nonquotient-example.md), the unique target exceptional prime is \(\mathbb P^1\times\mathbb P^1\), which admits no birational morphism to \(\mathbb P^2\). Every smooth comparison for that wall therefore contains an old center lying in the transformed prime.

Neither assertion controls the coefficient \(\kappa_j\) of the rank-ten cotangent charge at the forced contained step. The distinction between the relative \(R_0\) and the absolute negative part is retained throughout.

## Relative intersection orthogonality

Write \(E_{i,j}\) for the transform of \(E_i\), choose an old contracted curve \(C_j\) at each elementary step, and put

\[
v_{i,j}=E_{i,j}C_j,
\qquad
\delta_j=-P_{\mathrm{rel},j}C_j>0.
\tag{RH4}
\]

Let \(\eta_j>0\) be the cubic coefficient normalized by this choice of curve, so that the polarized flop formula is

\[
A_{j+1}B_{j+1}D_{j+1}-A_jB_jD_j
=-\eta_j(A_jC_j)(B_jC_j)(D_jC_j).
\tag{RH5}
\]

For an ordinary flop \(\eta_j=1\). For a general elementary smooth flop the positive local curve terms aggregate into a positive coefficient because all contracted classes lie on the same ray. This is the polarized cubic formula already used in [the escape-moment calculation](general-escape-moment-budget.md#the-actual-moment-ledger), originating in [Wilson's flop calculation](https://arxiv.org/abs/alg-geom/9707008).

The isolated target makes

\[
P_{\mathrm{rel},r}E_{i,r}E_{k,r}=0
\qquad\text{for every }i,k.
\]

Initially the planes are disjoint, \(E_i^3=9\), and \(L_0|_{E_i}\equiv0\). Apply (RH5) with the two exceptional divisors and \(P_{\mathrm{rel}}\). The resulting exact specialization of the existing moment formula is

\[
\boxed{
\sum_j\eta_j\delta_jv_{i,j}v_{k,j}
=9r_i\delta_{ik}.
}
\tag{RH6}
\]

This uses the genuine relative coefficient vector \((r_i)\). It does not replace it by an absolute negative-part vector.

One immediate consequence is that \(r_i=0\) forces \(v_{i,j}=0\) at every step. Such a plane remains unchanged throughout the history. Indeed an elementary small contraction cannot contract a curve in a \(\mathbb P^2\): all line classes are proportional, so it would contract the entire plane. At the first step the zero degree therefore means disjointness from the exceptional locus. The plane is unchanged, and induction repeats the argument. In particular,

\[
\boxed{
\text{every plane participating in coalescence has }r_i>0.
}
\tag{RH7}
\]

The new use of (RH6) is its interaction with the order in which actual prime divisors meet.

## First incidence forces a later contained operation

Consider one elementary smooth flop, with effective prime divisors \(A,B\) on its old model, and suppose \(A\cap B=\varnothing\). If their strict transforms meet on the new model, then

\[
\boxed{AC>0,\qquad BC>0}
\tag{RH8}
\]

for an old contracted curve \(C\).

To prove this, choose the connected old exceptional fiber over a contraction point where the new intersection appears. All its irreducible curves have numerical classes on the same extremal ray. If \(AC<0\), every such curve lies in \(A\). If \(AC=0\), a curve not contained in \(A\) is disjoint from \(A\), because its effective Cartier intersection has degree zero. Connectedness of the fiber then implies that the entire fiber lies in \(A\), or that the fiber misses \(A\). In the first case the disjoint divisor \(B\) misses the fiber; in the second case \(A\) misses it. The divisor that misses the old fiber also misses the new fiber, since its image under the common proper contraction is closed and does not contain that point. Either possibility prevents a new intersection. Thus \(AC>0\); the same argument gives \(BC>0\).

Conversely, while \(A,B\) are disjoint, a step with \(AC>0\) and \(BC>0\) creates an intersection. Their transforms have negative degree on the new extremal ray, so every new contracted curve lies in both transformed divisors.

Now fix two original planes \(E_i,E_k\), and let \(j_0\) be the step at which their transforms first meet. Before that step they are disjoint. A negative intersection against one prime forces the contracted curve into it and therefore gives degree zero against the other disjoint prime. A positive product would already create incidence. Consequently

\[
v_{i,j}v_{k,j}=0\quad(j<j_0),
\qquad
v_{i,j_0}v_{k,j_0}>0.
\tag{RH9}
\]

The off-diagonal identity in (RH6), with strictly positive weights \(\eta_j\delta_j\), forces a later index \(h>j_0\) with

\[
\boxed{v_{i,h}v_{k,h}<0.}
\tag{RH10}
\]

The old center at that step is contained in the prime whose degree is negative and has positive degree against the other. The latter prime can also contain the curve in a more singular configuration; positive degree is not being identified with noncontainment.

This is an ordered constraint on actual divisors and actual extremal fibers. It does not follow from assigning arbitrary signed vectors to (RH6).

For completeness, an isolated multiprime point fiber of \(f_r\) supplies a pair to which the argument applies. Because \(Y^+\) is \(\mathbb Q\)-factorial, subtracting the pullback of the pushforward of a relatively ample divisor yields a relatively ample exceptional divisor. The negativity lemma writes it as \(-A\), with \(A\ge0\). Any contracted curve outside the divisorial exceptional locus would have \(A\)-degree nonnegative, contradicting the relative ampleness of \(-A\). Thus every contracted curve lies in the union of the exceptional primes. Connectedness of the fiber makes their incidence graph connected. If at least two primes occur, some pair meets, and (RH10) applies.

The requirement that (RH3) contain only strictly directed steps is material. An arbitrary subsequent \(P_{\mathrm{rel}}\)-trivial modification of the resolution can change the incidence graph without contributing to (RH6).

There is a concrete application to the [companion's actual six-flop scalar-plane history](general-contained-cotangent-charge.md#a-negative-row-in-an-actual-scalar-plane-history). For its two primes \(E_a,E_b\), the products \(v_{a,j}v_{b,j}\) are zero except at the fourth step \(od\to ab\), where both degrees are one. All six steps are ordinary. Thus the left side of the off-diagonal equation (RH6) would equal the strictly positive \(\delta_4\). That specified history cannot be a strictly \(P_{\mathrm{rel}}\)-directed comparison ending with those primes contracted to isolated target points. Its negative component row therefore does not meet this precise relative-history constraint, in addition to the common-base limitations already recorded in the companion. This conclusion uses the realized incidence sequence, not a replacement by an arbitrary formal matrix.

## Normalization under an uncontained step

**Lemma.** Let \(\phi:X\dashrightarrow X'\) be a projective small birational map between smooth threefolds, given by a flop. Let \(E\subset X\) be an integral proper divisor and \(E'\) its strict transform. Suppose that no old exceptional curve is contained in \(E\). Then the induced birational map of normalized surfaces has an inverse which is a projective birational morphism:

\[
\boxed{(E')^\nu\longrightarrow E^\nu.}
\tag{RH11}
\]

**Proof.** The old exceptional locus meets \(E\) in finitely many points. Normalization is finite, so its inverse image in \(E^\nu\) is finite. The ambient flop identifies the normalized surfaces outside that finite set and the corresponding new exceptional locus.

Let \(G\) be the normalization of the graph of the induced surface birational map, with projective birational maps

\[
p:G\to E^\nu,
\qquad q:G\to(E')^\nu.
\tag{RH12}
\]

If a \(q\)-exceptional curve mapped by \(p\) onto a curve, the generic point of that image would lie outside the finite old indeterminacy set. There the ambient map is an isomorphism, so \(q\) could not contract it. Hence every \(q\)-exceptional curve maps to a point under \(p\).

The fibers of \(q\) are connected, because its target is normal. Therefore \(p\) is constant on each fiber of \(q\). To make descent explicit, take the image of \((q,p)\) in \((E')^\nu\times E^\nu\). Its projection to \((E')^\nu\) is proper with one-point fibers, hence finite and birational. Normality of \((E')^\nu\) makes that projection an isomorphism. The other projection gives (RH11), and \(p\) is its composition with \(q\). \(\square\)

Neither \(E\) nor \(E'\) is assumed normal in this argument. Iterating the lemma gives

\[
\boxed{
\text{no step contained in the transforms of }E_i
\quad\Longrightarrow\quad
E_{i,r}^\nu\longrightarrow\mathbb P^2
\text{ is a projective birational morphism}.
}
\tag{RH13}
\]

Thus a universal proposal to remove every contained step has a concrete consequence for the actual normalized target surfaces.

## An actual first wall prevents that reordering

The [existing nonquotient first wall](general-scalar-flop-nonquotient-example.md#graded-construction) is the algebraic GIT wall with weights

\[
(1,1,3,-2,-1)
\]

on \((x,y,z,u,v)\), and equation

\[
xy+zv+u(x^4+y^4)=0.
\tag{RH14}
\]

Its source has one scalar \(\frac13(1,1,1)\) point, with exceptional plane on its smooth crepant resolution. Its isolated target point is analytically a node modulo scalar \(-1\). The smooth crepant resolution of this target germ has exceptional divisor

\[
Q=\mathbb P^1\times\mathbb P^1,
\qquad N_{Q/X^+}=K_Q=\mathcal O_Q(-2,-2).
\tag{RH15}
\]

There is no projective birational morphism \(Q\to\mathbb P^2\). If one existed, the pullback \(H\) of a line would have \(H^2=1\) by projection formula. But every integral divisor on \(Q\) has square

\[
(a f_1+b f_2)^2=2ab,
\tag{RH16}
\]

which is even. Formula (RH13) therefore proves that every smooth comparison from the scalar resolution to this quadric resolution contains a step whose old exceptional locus has a curve in the transformed prime.

Changing the target smooth crepant model does not remove this obstruction. In the local model \(\operatorname{Tot}K_Q\), every proper curve lies in the zero section: on the normalization of a curve projecting nontrivially to \(Q\), a nonzero fiber coordinate would be a section of a negative-degree line bundle. A curve in \(Q\) moves in a linear system covering \(Q\), or is a ruling fiber which likewise moves. A contraction of its extremal class therefore contracts a divisor, and cannot be small. There is no relative flop starting from this resolution. Any other smooth projective crepant resolution would be connected to it by relative flops, by [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/abs/0704.1013); hence it is the same model over the germ.

This uses an already realized algebraic first wall, not an abstract surface incidence pattern. It remains a relative local example, with no compact Calabi–Yau realization asserted. Its quadric target is already covered by a positive initial certificate; it is not a negative-target example. The [surface-charge companion](general-contained-cotangent-charge.md#the-restriction-that-prevents-trivial-descent) computes its final component charge as \(b_Q=20\). It also records the surface blow-up/blow-down budget in an ordinary realization, without claiming that this constructs the smooth comparison of (RH14).

## What remains for the charge inequality

The component charge of the transported scalar bundle is

\[
b_i=\sum_j\kappa_jv_{i,j},\qquad\kappa_j\ge0,
\tag{RH17}
\]

as proved in [the componentwise coalescence calculation](general-scalar-coalescence-compensation.md#the-component-calculation). Equations (RH6) and (RH10) use the cubic weights \(\eta_j\delta_j\), which are different from \(\kappa_j\). In particular the forced mixed-sign step need not have positive \(\kappa_j\). Nor does the normalization lemma exclude a history whose contained steps all have zero cotangent charge. No comparison between those two weight systems has been proved here.

For a target absolute decomposition, the source coefficients still satisfy

\[
N_0^{\mathrm{str}}=R_r+M,
\qquad M=N_\sigma((f_r)^*B).
\tag{RH18}
\]

The ordered relative argument uses \(R_0\), while the desired initial sign pairs (RH17) with the coefficients of \(M\). It does not identify them or replace the absolute positive-part history by (RH3).

The remaining task is therefore a charge comparison along the contained operations that actual coalescence forces, or a different initial cotangent lattice controlling their signed sum. Eliminating all contained operations by a universal choice of smooth comparison is not available, even for the known favorable scalar-to-quadric wall. The actual absolute transport and endpoint budget are still needed to address a possible negative signed total.
