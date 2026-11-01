# Normal exceptional plane and an actual second-subtraction member

Date: 2026-11-01. Sixth-batch deduction from `bdfb79b`. In the retained smooth genus-saturated fibre setting, a split elliptic normal bundle and absence of a positive-dimensional raw nonnormal locus on the exceptional plane imply the actual second curve threshold. If the raw image is normal near the whole plane, a general second-subtraction member is also smooth, apart from an explicitly retained order-four diagonal case. No vanishing of the third symmetric-power obstruction is assumed. New deductions await separate mathematical review.

## Actual source and coefficient system

Use the ample minimum-selector setting of [elliptic-plane-curve.md](elliptic-plane-curve.md): $X$ is a smooth strict projective CY threefold, $H$ is integral ample, its complete base $B_0$ is finite and reduced, $r=h^0(H)\ge6$, and section atomicity holds. Retain $r-9\Delta\ge2$, $H^3-\Delta>8\Delta$, all selected witnesses smooth, and the resulting genus-saturated reduced first-image fibres.

Write the ordinary first graph and finite normalization as

$$
\beta:G=\operatorname{Bl}_{B_0}X\longrightarrow X,
\qquad b:G\longrightarrow Y,
\qquad \nu:Y\longrightarrow Y_0\subset\mathbf P(H^0(H)^*).
$$

Let $C=C_p$ be the selected elliptic curve through $p$. The point exceptional plane $E_p^G$ maps isomorphically to an actual plane $\overline\Pi_p\subset Y$ and then linearly to its raw image $\Pi_p\subset Y_0$. Put

$$
L=H|_C=\mathcal O_C(p),\qquad
N_{C/X}=\mathcal P\oplus\mathcal P^{-1},\qquad
\mathcal P^2\ne\mathcal O_C.
\tag{1}
$$

The split assumption is explicit here. In particular $\mathcal P\ne\mathcal O_C$, and $N$ is acyclic. The companion local analysis in [elliptic-ruled-quadric.md](elliptic-ruled-quadric.md) treats the other normal types and the exceptional ruled-surface calculation.

The actual subsystem and second normal map are

$$
U_2=H^0(HI_C^2)=H^0(H\mathfrak m_p^2),\qquad
\dim U_2=r-3,
$$

$$
\mu:U_2\longrightarrow H^0(C,L\operatorname{Sym}^2N^*),
\qquad I=\operatorname{im}\mu.
\tag{2}
$$

Choose nonzero degree-one sections $a,\sigma,c$ of $L\mathcal P^{-2},L,L\mathcal P^2$, respectively. The target has basis

$$
A=a x^2,\qquad B=\sigma xy,\qquad C_2=c y^2.
\tag{3}
$$

Here $x,y$ denote the normal directions of $\mathcal P,\mathcal P^{-1}$. The notation $C_2$ in (3) is a coefficient section, not the witness curve. At $p$, $a$ and $c$ are nonzero and $\sigma$ vanishes simply.

## A deficient point quadratic system gives a nonnormal line

Let $Z_{\mathrm{nn}}\subset Y_0$ denote the closed nonnormal locus.

**Lemma.** If $\dim(Z_{\mathrm{nn}}\cap\Pi_p)\le0$, then evaluation of $I$ at $p$ has rank two. Equivalently, the projection of $I$ to the two pure coefficient directions $\langle A,C_2\rangle$ is surjective.

**Proof.** The quadratic point jets of $U_2$ involve only $x,y$ by (2). They are the evaluations at $p$ of $I$, and lie in $\langle x^2,y^2\rangle$. If their rank is zero or one, they have a common zero line in $E_p^G=\mathbf P(T_pX)$: a binary quadratic over $\mathbf C$ factors, and its zeros extend along the tangent direction $T_pC$.

Choose three complete sections of $H$ with independent linear terms at $p$, and complete them using $U_2$. On a point-blowup chart, divide these sections by the exceptional equation. The first three coordinates identify $E_p^G$ with its linear plane. The derivatives transverse to that plane of all remaining coordinates are exactly the quadratic point jets just described. Thus the raw first map has rank two at a general point of the common zero line.

The small map $b$ is an isomorphism there after avoiding its finitely many exceptional fibre images. If the raw image were normal there, the finite normalization would also be an isomorphism, making the raw map an immersion. This contradicts rank two. The closed nonnormal locus therefore contains the whole image line, contrary to the hypothesis. $\square$

There is a useful geometric form of the same argument. Any additional contracted curve through $p$ in a different normalized first fibre is transverse to $C$, by the fibre/source closed-immersion lemma in [elliptic-plane-curve.md](elliptic-plane-curve.md). If it lies over $\Pi_p$, every member of $U_2$ vanishes on it. Its tangent direction is consequently a common zero of all normal-only quadratic point jets. Those quadrics vanish on the entire line

$$
\mathbf P(T_pC+T_pD)\subset E_p^G.
\tag{4}
$$

That raw line is contained in $Z_{\mathrm{nn}}$. In particular one cannot assume raw normality even just at its endpoint corresponding to the extra fibre. A proposed clean rational-fibre argument with that local normality hypothesis would have an empty scope.

## The two independent coefficients exclude fibre attachments

Assume henceforth that the rank in the lemma is two.

**Proposition.** The whole reduced fibre containing $C$ has support $C$ alone. There is no other positive-dimensional $b$-fibre over the actual plane $\overline\Pi_p$.

**Proof.** Suppose a component $D$ attaches to $C$ in its normalized first fibre. Genus saturation makes both components smooth and their intersection transverse. The intersection is away from $p$, since the reduced fibre is smooth at every original base point it contains.

The first normal evaluation of $H^0(HI_C)$ has rank one at that attachment. If its kernel direction is $x$, the point is the unique zero of the section of $L\mathcal P^{-1}$. That point differs from the zero of $a\in H^0(L\mathcal P^{-2})$, because $\mathcal P$ is nontrivial. Rank two at $p$ supplies a member of $I$ with nonzero $A$ coefficient. Its value on the $x$ direction at the attachment is therefore nonzero. But every section of $U_2$ vanishes on $D$, so its quadratic normal coefficient must vanish on the transverse tangent direction of $D$. This is a contradiction. The $y$ case is identical. Connectedness of the reduced fibre now gives support exactly $C$.

For a different positive-dimensional fibre over $\overline\Pi_p$, the fibre meets $E_p^G$. The fibre/source lemma supplies a component through $p$ with a tangent different from $T_pC$. Its strict transform on $\operatorname{Bl}_C X$ meets the curve exceptional divisor over $p$ and is contained in the base of $|\pi^*H-2E|$. But rank two makes the restricted quadratic system over $p$ span $x^2,y^2$, which have no common point on that exceptional $\mathbf P^1$. This is again impossible. $\square$

This does not infer that every fibre meeting the raw plane belongs to the actual plane $\overline\Pi_p$: extra normalization points remain possible unless further excluded.

## A finite nonnormal intersection already gives nefness

Let $\pi:W=\operatorname{Bl}_C X\to X$, with curve exceptional divisor $E$, and put

$$
P=\pi^*H,\qquad Q=P-2E,\qquad M=P-E.
$$

**Theorem.** Under the retained hypotheses and (1), if

$$
\dim(Z_{\mathrm{nn}}\cap\Pi_p)\le0,
\tag{5}
$$

then

$$
\boxed{\epsilon(H;C)\ge2,\qquad Q\text{ nef}.}
\tag{6}
$$

For $V=H^3>12$, the divisor $Q$ is nef-big and satisfies

$$
Q^3=V-12,\qquad K_WQ^2=4,\qquad
K_W+Q=M,\qquad\operatorname{vol}(K_W+Q)=V-3.
\tag{7}
$$

**Proof.** The preceding lemma and proposition eliminate all other curves in the same fibre as $C$ and all other positive-dimensional fibres over $\overline\Pi_p$. The plane-preimage analysis in [elliptic-plane-curve.md](elliptic-plane-curve.md) puts every noncontracted curve of $\operatorname{Bs}(U_2)$ on an extra one-dimensional normalization component over $\Pi_p$, with raw image in the nonnormal locus. Such a curve is impossible under (5).

Additional contracted fibres over isolated extra normalization points can remain. They are disjoint from $C$: an intersection away from $B_0$ would put them in the same normalized fibre, and an intersection at the only base point $p$ on $C$ would put their fibre on the actual plane $\overline\Pi_p$. Thus all remaining curve components $D\ne C$ of the subsystem base have contact $m_D=0$ with $C$.

The actual finite criterion in [elliptic-second-threshold.md](elliptic-second-threshold.md) now proves (6). The identities (7) are the actual curve-blowup formulas, using $HC=1$ and $\deg N=0$. $\square$

Equivalently, in this split genus-saturated setting a failure of the second threshold forces a positive-dimensional intersection of the raw nonnormal locus with the exceptional plane. This gives a geometric obstruction on the first image rather than another auxiliary cohomology condition.

## Normality near the whole plane supplies a smooth member

Strengthen (5) to raw normality on a neighborhood of $\Pi_p$, so $\nu$ is an isomorphism over that neighborhood. Then $\operatorname{Bs}(U_2)$ has support exactly $C\cup B_0$: the inverse of the plane is its actual point exceptional plane together with the single curve fibre just identified. There are no extra normalization curves or point branches.

At every other original base point $q\ne p$, the first-jet map of $U_2$ is nonzero. Otherwise its codimension-three kernel would coincide with $H^0(H\mathfrak m_q^2)$, so the two raw exceptional planes would coincide. Their actual planes in the normalization are distinct because $b$ is small and birational; this is incompatible with raw normality near $\Pi_p$. Thus a general member is smooth at all those finitely many points.

For completeness, the relevant ruled-surface condition is explicit. Rank two at $p$ means either $I$ is the full space in (3), or

$$
I=\langle A+\lambda B,\ C_2+\eta B\rangle
\tag{8}
$$

for constants $\lambda,\eta$. The induced system on the curve exceptional ruled surface has finite base and a nonzero first derivative at each base point, except possibly when $\mathcal P$ has exact order four and $I=\langle A,C_2\rangle$.

Indeed, the standard axis base points are zeros of $a$ or $c$, where the corresponding coefficient has a simple derivative along the elliptic base. At a remaining common zero with $xy\ne0$, one of the mixed-coefficient fibre derivatives is nonzero; if the mixed coefficients vanish, a simple derivative of $a$ or $c$ gives the same conclusion. There is no horizontal fixed component: the resultant $ac-\lambda\eta\sigma^2$ is nonzero at $p$. A vertical fixed component can occur only when $a,c$ vanish at the same point and both mixed coefficients vanish. Their zero points coincide exactly when $\mathcal P^4=\mathcal O_C$, and under (1) this is exact order four. These statements are detailed in [elliptic-ruled-quadric.md](elliptic-ruled-quadric.md).

**Theorem.** Assume raw normality near $\Pi_p$, the retained split normal type (1), and exclude the order-four diagonal case just described. Then a general member

$$
\boxed{S\in|Q|=|\pi^*H-2E|\text{ is smooth and integral}.}
\tag{9}
$$

No surjectivity of $\mu$ is required. In particular the nontrivial odd-torsion normal sector, including the cubic-lc three-torsion type, has no order-four exception.

**Proof.** The finite ruled-surface base and its nonzero first derivatives give a smooth general restriction $S\cap E$, by Bertini off the base and the actual derivative test at the base. Smoothness of that restriction implies smoothness of $S$ at every point on $E$. Away from $E$, the only base points are the other original points already handled by their nonzero first jets. Bertini handles the complement.

The system has no fixed prime divisor. It is not composed with a pencil: if it were, choose a prime component $D$ of a general fibre of that pencil. The kernel of evaluation of $U_2$ at the corresponding pencil point would give at least $\dim U_2-1\ge2$ independent sections of $H-D$, contradicting section atomicity. Bertini irreducibility therefore makes the general member integral. $\square$

The order-four diagonal case is retained precisely: all quadratic restrictions contain one fibre of $E\to C$. The direct nef theorem still applies, but smoothness at the two general quadratic-root points on that fibre depends on the next transverse coefficients. No automatic smooth-member assertion is made there.

Thus the main normal-plane sector supplies both the actual second nef subtraction and the smooth-member gate. The reflection theorem in [elliptic-surface-reflection.md](elliptic-surface-reflection.md) is available but unnecessary for nefness in this sector, since $Q$ is already nef. The remaining CY trace-recovery and uniform-volume questions are unchanged.

## An actual first-normal rank test on a rational wall

Outside the normal-plane sector, a useful local substitute for a general-elephant assertion is an actual rank condition. Let a contracted degree-one rational base curve $D$ meet $C$ transversely once, and let $D'\subset W$ be its strict transform. Put

$$
U_D=H^0(HI_D),\qquad
j_D=\operatorname{rank}\{U_D\to H^0(D,N_{D/X}^*\otimes H|_D)\}.
$$

The target has dimension six for the retained reduced-point normal types. Since $U_D$ has codimension one and $U_2\subset U_D$ has codimension two inside it, the first-normal image of $U_2$ has dimension at least $j_D-2$.

If $N_{D'/W}=\mathcal O(-1)\oplus\mathcal O(-2)$, its actual derivative target for $Q|_{D'}=\mathcal O(-1)$ is $H^0(\mathcal O\oplus\mathcal O(1))$, of dimension three. Consequently $j_D\le5$, and equality supplies the complete derivative space. A general member then has a nonzero constant normal component and is smooth along all of $D'$.

If $N_{D'/W}=\mathcal O\oplus\mathcal O(-3)$, the target is $H^0(\mathcal O(-1)\oplus\mathcal O(2))$, again of dimension three. Equality $j_D=5$ makes the actual derivative image all of $H^0(\mathcal O(2))$. A general member is smooth along $D'$ except at two distinct simple derivative-zero points. They can be chosen away from the finite intersection with other base components. Bertini off the base makes the resulting singularities isolated. In local coordinates the simple zero supplies a nondegenerate $ty$ quadratic block; the analytic splitting lemma puts the equation in the form $ty+x^{n+1}=0$. Thus these are Du Val $A_n$ points; see [Reid, *The Du Val singularities*, Table 1 and the double-point discussion](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

No lower bound $j_D\ge5$ has been proved. These are actual linear-map criteria for smoothness or local canonical singularities along a supplied rational wall; they do not control all remaining base components. They also do not revive the incompatible hypothesis that an extra fibre over $\Pi_p$ has a raw normal endpoint: the nonnormal line (4) already excludes that hypothesis.
