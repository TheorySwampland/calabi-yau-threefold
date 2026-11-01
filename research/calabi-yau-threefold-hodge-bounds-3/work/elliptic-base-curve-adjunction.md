# Adjoint obstruction to a repeated rational wall

Date: 2026-11-01. Eighth-batch deduction from `32a76b3`. The actual first-normal rank of a through-base-point rational wall is at least three in the split elliptic sector with two quadratic-normal directions and $H^3>10$. Rank two would create a compact elliptic curve of square zero orthogonal to a positive-square Cartier divisor on an actual integral surface, contradicting Hodge index. The resulting generic smoothness combines with the contact budget to remove every generically repeated negative base curve. Ordinary rational walls are then canonically controlled; lower-rank finite residues on the other normal types and base curves disjoint from the elliptic centre remain. New deductions await separate mathematical review.

## Actual scope

Retain the ample, reduced-base, smooth genus-saturated minimum-selector scope of [elliptic-plane-curve.md](elliptic-plane-curve.md). Let $C=C_p$ be the selected smooth elliptic witness through $p$, and write

$$
HC=1,\qquad H|_C=L=\mathcal O_C(p),\qquad
N_{C/X}=\mathcal P\oplus\mathcal P^{-1},\qquad
\mathcal P^2\ne\mathcal O_C.
$$

Assume $r=h^0(H)\ge6$, $V=H^3>10$, and

$$
U_2=H^0(HI_C^2)=H^0(H\mathfrak m_p^2),\qquad
I=\operatorname{im}\{U_2\to H^0(L\operatorname{Sym}^2N_{C/X}^*)\},
\qquad \dim I\ge2.
\tag{1}
$$

On $W=\operatorname{Bl}_C X$ set

$$
P=\pi^*H,\qquad E=\operatorname{Exc}(\pi),\qquad
M=P-E,\qquad Q=P-2E,
\qquad K_W=E.
$$

The actual quadratic-normal basis is

$$
A=a x^2,\qquad B=\sigma xy,\qquad D_2=c y^2,
\tag{2}
$$

where $a,\sigma,c$ are the sections of $L\mathcal P^{-2},L,L\mathcal P^2$. The two pure coefficients are nonzero at $p$ and $\sigma$ has a simple zero there. The image systems and their reduced SNC general boundaries on $E$ are classified in [elliptic-quadratic-boundary.md](elliptic-quadratic-boundary.md).

Section atomicity makes the complete system $|Q|$ have no fixed prime. It is not composed with a pencil: a prime component of a general pencil fibre would leave at least $\dim U_2-1\ge2$ sections of $H$ after subtraction, contradicting atomicity. Thus a general member of $|Q|$ is integral by Bertini irreducibility. No normality is inferred from this fact.

## The exact normal rank at a through-point rational wall

Let $D\ne C$ be an actual contracted degree-one rational wall through $p$. It is smooth, meets $C$ transversely once, and satisfies

$$
HD=1,\qquad H|_D=\mathcal O_D(p).
$$

The complete degree-one restriction to $D$ has rank one and vanishes simply at $p$. Put

$$
U_D=H^0(HI_D),\qquad
J_D=\operatorname{im}\{U_D\to H^0(D,N_{D/X}^*\otimes H|_D)\},
\qquad j_D=\dim J_D.
$$

The reduced-point normal types give a six-dimensional target. Reducedness of the complete base makes evaluation $J_D\to(N_{D/X}^*\otimes H|_D)|_p$ surjective of rank two.

**Lemma.** The actual first-normal image of $U_2$ along $D$, and equivalently along its strict transform $D'\subset W$, has dimension exactly $j_D-2$.

**Proof.** A section of $U_D$ has zero tangential first jet at $p$ because it vanishes identically on $D$. Thus its entire first point jet is its evaluated first normal derivative. Equation (1) identifies $U_2$ inside $U_D$ with the kernel of this evaluation. Taking the image in $J_D$ gives exactly its evaluation kernel, of dimension $j_D-2$. The change to the curve blowup is an injection of the appropriate first-normal coefficient sheaves and is an isomorphism off $p$, so it does not change the dimension of the actual section image. $\square$

In particular $j_D\ge2$. Equality means precisely that every actual member of $U_2$ vanishes at least twice along $D$. This is stronger than a statement about expected section dimensions.

The possible upstairs normal types and derivative targets are

$$
\begin{array}{c|c}
N_{D'/W}&N_{D'/W}^*\otimes Q|_{D'}\\\hline
\mathcal O(-1)\oplus\mathcal O(-2)&\mathcal O\oplus\mathcal O(1)\\
\mathcal O\oplus\mathcal O(-3)&\mathcal O(-1)\oplus\mathcal O(2)\\
\mathcal O(1)\oplus\mathcal O(-4)&\mathcal O(-2)\oplus\mathcal O(3).
\end{array}
\tag{3}
$$

They are the elementary transforms at the single transverse contact of the retained source types $(-1,-1),(0,-2),(1,-3)$. In every case $Q D'=-1$, $K_WD'=1$ and $\deg N_{D'/W}=-3$.

## Rank two is impossible at large source volume

**Theorem.** Under (1), every such through-$p$ rational wall satisfies

$$
\boxed{j_D\ge3.}
\tag{4}
$$

Equivalently, a general second-subtraction member is smooth at the generic point of $D'$. No global normality or Du Val-member hypothesis is used.

**Proof.** Suppose $j_D=2$. By the lemma, $U_2\subset H^0(HI_D^2)$. At $p$, a quadratic point jet of $U_2$ vanishes twice along the two distinct tangent lines $T_pC$ and $T_pD$. It is therefore a multiple of the square of their common annihilating linear form. In the basis (2), quadratic point evaluation has kernel $\mathbf C B$ and image in $\langle x^2,y^2\rangle$. Since $\dim I\ge2$, the evaluated image is a nonzero square, and a square in $\langle x^2,y^2\rangle$ is pure. After exchanging the normal directions,

$$
I=\langle A,B\rangle.
\tag{5}
$$

A general actual member $S\in|Q|$ consequently has restriction

$$
S|_E=\Sigma+R,
$$

where $\Sigma$ is the fixed elliptic axis section and $R$ is a smooth moving elliptic section. They meet transversely at exactly the point $q=D'\cap E$ over $p$. The axis comes from a degree-zero normal summand, so

$$
E\Sigma=0,\qquad P\Sigma=1,\qquad M\Sigma=1.
\tag{6}
$$

The member is at least double along $D'$. Its generic multiplicity is exactly two: $D'$ is transverse to $E$, and multiplicity at least three along it would make $S|_E$ have multiplicity at least three at $q$, contrary to its ordinary node.

Blow up the actual smooth rational curve $D'$:

$$
\rho:W_2\to W,\qquad F=\operatorname{Exc}(\rho),\qquad
S_2=\rho^*S-2F,\qquad E_2=\rho^*E.
$$

The strict transform $S_2$ is integral. The surface $E_2$ is the point blowup of $E$ at $q$, and

$$
S_2|_{E_2}=\Sigma_2+R_2
$$

is the union of the two disjoint smooth strict transforms. Hence $S_2$ is smooth along all of $\Sigma_2$, regardless of its singularities elsewhere. Since the other component is disjoint,

$$
\Sigma_2^2\big|_{S_2}=E_2\Sigma_2=E\Sigma=0.
\tag{7}
$$

The Cartier adjoint is

$$
L_2=K_{W_2}+S_2=\rho^*M-F.
$$

Using (6) and $F\Sigma_2=1$ gives $L_2\Sigma_2=0$. Its square on the actual integral surface is positive:

$$
\begin{aligned}
L_2^2S_2
&=(\rho^*M-F)^2(\rho^*Q-2F)\\
&=M^2Q+4\rho^*M F^2+\rho^*Q F^2-2F^3\\
&=(V-5)+0+1-6=V-10>0.
\end{aligned}
\tag{8}
$$

Here $MD'=0$, $QD'=-1$ and $\deg N_{D'/W}=-3$ were used. Normalize and resolve $S_2$, choosing the resolution to be an isomorphism along its already-smooth elliptic curve $\Sigma_2$. Pullback preserves the Cartier square in (8), the zero intersection with that curve, and its self-intersection zero. Hodge index on the resulting smooth projective surface says that the orthogonal complement of a positive-square class is negative definite. A nonzero effective curve in it cannot have square zero. This contradicts (7), proving (4). $\square$

The proof uses an actual integral surface and actual curve blowup. It does not assume nefness of $L_2$, nor normality of $S_2$. Thus the repeated-wall branch is excluded, rather than merely replaced by a new negative elliptic curve on the blowup.

## A nonsquare point quadratic gives a smooth ordinary wall

Suppose the actual evaluated quadratic space has rank one and is generated by a nonsquare binary quadratic. Then

$$
I=\langle B,\alpha A+\gamma D_2\rangle,
\qquad\alpha\gamma\ne0.
\tag{9}
$$

For a through-$p$ wall, its contact point on $E$ is a root of the pure quadratic in (9). The roots are distinct and have $xy\ne0$. At either root the first generator has a nonzero derivative in the elliptic-base direction, since $\sigma$ vanishes simply, and the second has a nonzero derivative in the fibre direction. These derivatives are independent.

Because $D'$ is transverse to $E$, the tangent plane of $E$ identifies with the normal space of $D'$ there. Thus the actual first-normal image of $U_2$ evaluates onto both normal directions. The latter two targets in (3) can only have evaluation rank one, so they are impossible. Consequently

$$
\boxed{N_{D'/W}=\mathcal O(-1)\oplus\mathcal O(-2),\qquad j_D\ge4.}
\tag{10}
$$

Its target has a trivial summand, and rank-two evaluation makes the projection of the actual image to that summand nonzero. A general derivative has a nonzero constant component and nowhere vanishes on $D'$. Hence a general actual $Q$-member is smooth along the whole rational wall, including any intersection with other base components. This closes the rational-wall singularity question in the nonsquare point-quadratic sector without assuming $j_D=5$.

## No negative base curve is generically repeated

**Corollary.** In the retained scope with $\dim I\ge2$, a general $Q$-member is smooth at the generic point of every $Q$-negative base curve outside $E$.

**Proof.** Use the actual four-unit contact budget of [first-image-conductor-curve.md](first-image-conductor-curve.md#four-units-of-actual-contact). Outside the order-four diagonal exception, a generically repeated positive-contact base curve uses all four units. It has contact one and is unique; if negative, its source $H$-degree is one.

A general ruled boundary is smooth except in the one-axis pencil (5) and the order-four diagonal case. In the one-axis case, the repeated curve must meet $E$ at its fixed crossing over $p$. The nondegenerate quadratic block of that crossing makes the singular curve smooth and transverse to $E$ there. Its degree one and passage through the reduced original base point make its complete first-image restriction constant. The genus-saturated fibre/source description then makes it an unselected smooth rational curve in a fibre different from that of $C$. It is exactly the through-$p$ wall excluded by (4).

In the order-four diagonal case, the two general crossings move on the fixed exceptional fibre. They avoid the fixed finite intersections with all off-$E$ base curves. The ruled-boundary argument in the cited contact-budget note therefore excludes every generically repeated off-$E$ curve meeting $E$ directly. This proves the corollary in all cases. $\square$

There is a useful local consequence in the remaining one-axis pencil. If any $Q$-negative curve exists, a generically repeated positive-contact base curve of nonnegative $Q$-degree cannot coexist with it: the repeated curve would already consume all four contact units. The corollary removes the negative repeated alternative. Bertini and the SNC ruled boundary therefore make a general member normal on a neighborhood of $E$ and Du Val there. This conclusion concerns the negative-wall situation; it does not exclude a unique repeated positive-contact curve when $Q$ has no negative curve.

## The finite derivative residue on the one-axis branch

Assume now $I=\langle A,B\rangle$ and that a through-$p$ rational wall is present. Its contact point $q\in E$ is the fixed SNC crossing. Every actual member is singular at $q$: its differential annihilates the two independent boundary tangents in $T_qE$ and the transverse tangent of $D'$. Hence every actual first-normal coefficient on $D'$ vanishes at $q$.

For the first target in (3), the constant component must be zero and the remaining image lies in $H^0(\mathcal O(1)(-q))$, a one-dimensional space. The theorem forces it nonzero, so

$$
\boxed{N_{D'/W}=(-1,-2)\quad\Longrightarrow\quad j_D=3.}
\tag{11}
$$

A general member is smooth along $D'\setminus\{q\}$. It is Du Val at $q$ by the preceding normality-near-$E$ consequence. Thus the ordinary rational wall is canonically controlled in the one-axis case as well.

For the other two normal types the actual derivative series lies respectively in

$$
H^0(\mathcal O(2)(-q)),\qquad H^0(\mathcal O(3)(-q)).
\tag{12}
$$

Thus $3\le j_D\le4$ in type $(0,-3)$ and $3\le j_D\le5$ in type $(1,-4)$. If the upper value occurs, the series is complete in (12). A general derivative has the fixed simple zero $q$ and respectively one or two other simple zeros, which can avoid every finite intersection with the other base components. Bertini gives isolated singularities there. The simple coefficient zero provides a nondegenerate $ty$ quadratic block; the analytic splitting lemma gives the Du Val equation $ty+x^{n+1}=0$. Therefore

$$
\boxed{
\begin{array}{c|c}
N_{D'/W}&\text{sufficient actual rank for canonical control along all of }D'\\\hline
(-1,-2)&j_D=3\text{ automatically in this one-axis branch}\\
(0,-3)&j_D=4\\
(1,-4)&j_D=5.
\end{array}}
\tag{13}
$$

For the local singularity identification, see [Reid, *The Du Val singularities*, Table 1 and the isolated double-point discussion](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf). The splitting step uses isolatedness, supplied here by avoiding the other base curves and by the generic smoothness already proved on $D'$.

Below the upper ranks in (13), the remaining normal derivative is an actual lower-dimensional polynomial system of degree two or three with a prescribed zero at $q$. Multiple fixed zeros away from $q$, or a fixed simple zero coinciding with a generically singular zero-contact base curve, are the exact remaining local obstructions. They are not removed by generic normality. At most two zero positions away from $q$ occur, counted with multiplicity, in these degree-three-or-less systems.

## Remaining global member problem

The rank-two repeated through-point wall is now excluded by a global intersection argument. Together with the contact budget, this removes generic nonnormality on every negative base curve. All ordinary contracted degree-one walls are controlled canonically, and the larger two normal types have the improved actual rank thresholds (13).

The general member can still fail to be normal or canonical on positive-degree base curves disjoint from $E$, at the remaining finite derivative residues, or on the bounded-degree extra normalization-sheet curves not covered by the rational-wall calculation. No universal rank bound reaching the upper values in (13) has been proved. The complete first-image module detects their conductor but does not yet force those normal derivatives to span.

An actual integral normal Du Val member, when obtained, now admits the complete repair of [elliptic-du-val-repair.md](elliptic-du-val-repair.md). This note supplies a new piece of that existence argument; it does not yet provide the member in every case or change the known unchanged-trace recovery obstruction. The unrestricted Hodge bound remains unresolved.
