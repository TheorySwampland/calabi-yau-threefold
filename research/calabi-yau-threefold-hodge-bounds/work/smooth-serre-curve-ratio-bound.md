# A smooth Serre curve forces a lower Chern ratio

Date: 2026-10-25. Status: new geometric absorption theorem in a stated Serre-curve sector, pending separate mathematical review. The plane-image pencil on the larger-degree Serre curve and the actual minimum-volume pencil inequality force $c_2(X)H\le(9/5)H^3+48$ for a stationary relation. The coordinate surface used in the proof may be nonnormal; its positive-degree conductor is retained. The extra hypothesis is smoothness and integrality of the full Serre curve, not freeness of the spinor hull.

## Result

Retain the free-selector and generic-base setting of [the lower-Chern rank-six budget](lower-chern-rank-six-deficit-budget.md#hypothesis-for-the-spinor-budget). Thus $X$ is a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, $H$ is its actual nef-big minimum positive-volume movable selector, and $H$ is free. Write

$$
V=H^3,\qquad c=c_2(X)H.
$$

Fix a genuine rank-six relation with three-dimensional coordinate image $T\subset Q^4$, of degree $2\alpha$, and map degree $e$. Assume its positive-$H$-degree coordinate-base curves are generically lci. Null base curves and all finite bad structure remain unrestricted in the numerical budget.

For the two spinor hulls use the notation

$$
a=Hc_2(E),\quad b=Hc_2(F),\quad
t_E=c_3(E),\quad t_F=c_3(F),\quad a+b=V-s.
$$

Let $W=2\alpha e$ be the moving coordinate cube. The nonnegative terms in the preceding budget satisfy

$$
\begin{aligned}
a-t_E&=W/2+\bar z_E,\
b-t_F&=W/2+\bar z_F,\
W+\bar z_E+\bar z_F+4s+4\zeta+6B
&=2V-c+48+6\gamma.
\end{aligned}
\tag{1}
$$

Suppose the general canonical Serre curve for a hull of larger $H$-degree is smooth and integral as its full zero scheme on $X$. In particular it has no additional null components. Then

$$
\boxed{
c\le\frac95V+48+6\gamma-\frac85e.
}
\tag{2}
$$

For a stationary relation, $\gamma=0$. Consequently, for every fixed $\varepsilon>0$,

$$
\boxed{
c\ge\left(\frac95+\varepsilon\right)V
\quad\Longrightarrow\quad
V\le\frac{232}{5\varepsilon}<\frac{48}{\varepsilon}.
}
\tag{3}
$$

This is a genuine volume conclusion within the stated curve scope. It does not assert that a general Serre curve is smooth for arbitrary point-supported hull singularities. General Du Val normality of a member of the complete $|H|$ does not establish that assertion.

## A pencil on an arbitrary smooth curve of a section

We first record the surface form needed here. Let $S\in|H|$ be integral, let $\rho:Y\to S$ be a resolution of its normalization, and put $P=\rho^*(H|_S)$, so $P^2=V$. Write

$$
\delta_H=H[\nu_*\mathcal O_{S^\nu}/\mathcal O_S]_1
$$

for the weighted normalization defect. The [ambient minimum-pencil theorem](minimum-selector-linear-pencil-transfer.md#the-ambient-pencil-kernel) gives

$$
f\ge V/4-\delta_H
\tag{4}
$$

for the carried degree of every nonconstant rational pencil on $Y$.

Suppose a smooth integral curve $C\subset Y$ has

$$
p=PC,\qquad \tau=C^2,
$$

and a base-point-free pencil of degree $k$. If $F_0:=V/4-\delta_H\ge0$, then

$$
\boxed{
\tau\le4k+\frac{(p-2F_0)_+^2}{V}.
}
\tag{5}
$$

There is nothing to prove when $\tau\le4k$. Otherwise $C$ is nef and big: its square is positive and its intersection with every other integral curve is nonnegative. The rank-two Lazarsfeld–Mukai kernel of the pencil has determinant $-C$ and second Chern class $k$. Bogomolov instability gives a saturated line subbundle $\mathcal O_Y(-Q)$ for which

$$
D=C-2Q
$$

is in the positive cone and $D^2\ge\tau-4k$. The two induced sections of $Q$ have no common divisor. Outside $C$ this follows from saturation; a common component supported on $C$ would give $Q-C\ge0$, contradicting $CQ<\tau/2$. They are independent because a constant relation would annihilate the two independent pencil sections on $C$.

Thus $Q$ gives a rational pencil, of carried degree $f=PQ\ge F_0$. Since $PD=p-2f>0$, Hodge index gives

$$
\tau-4k\le D^2\le\frac{(p-2f)^2}{V}
\le\frac{(p-2F_0)^2}{V}.
$$

This proves (5), including the case $p\le2F_0$, when instability is impossible. The argument needs an individual smooth integral curve, not a free complete linear system containing it.

## The surface through the Serre curve

Choose the larger-degree hull, say $E$, so $a\ge b$ and $a\ge(V-s)/2$. Let $C\subset X$ be the smooth integral full zero curve of a general canonical section of $E$. Its Serre sequence is

$$
0\longrightarrow\mathcal O_X\longrightarrow E
\longrightarrow I_C(H)\longrightarrow0.
\tag{6}
$$

The standard four canonical sections give at least three independent sections of $I_C(H)$. Their determinant subsystem has no fixed prime, by minimum-selector divisor-section exclusion. It is not composed with a pencil: a nondegenerate curve image of three or more sections has degree at least two, and a general hyperplane pullback would contain two nonzero movable fibre divisors in a member of $|H|$, contradicting the minimum-volume inequality. A general member $S$ of this subsystem is therefore integral.

Away from the six-coordinate base, the canonical sections generate the hull. The base of the determinant subsystem is consequently contained in $C$ and the coordinate base. A general $S$ is smooth at the generic point of $C$, since $C$ is smooth and its generic point lies outside that coordinate base.

At the generic point of a positive-degree coordinate-base curve, the hull is locally free and its canonical image has the form

$$
R\oplus I,
$$

where $I$ is the transverse parameter ideal. The chosen general Serre section has a unit first component there. Taking its determinants with the other canonical sections therefore generates precisely $I$ in the rank-one quotient. Thus a general $S$ has the same generic transverse pencil as a general element of $I$.

The [generic plane-curve conductor estimate](plane-kernel-rational-pencil-bound.md#conductor-cost-for-a-general-coordinate-section) applies at these points: its normalization length is at most half the parameter-ideal multiplicity. Summing with the $H$-degrees gives

$$
\boxed{\delta_H\le s/2.}
\tag{7}
$$

Null base curves have weight zero. Isolated bad points do not affect $\delta_H$. This argument retains nonreduced generic lci base ideals; it does not require the special surface through $C$ to be a general member of the complete system or to be normal.

## The point charge survives on the resolved curve

Take the minimal resolution of the normalization of $S$. The strict transform of $C$ is still isomorphic to $C$: its map to the smooth curve $C$ is proper, quasi-finite, and birational, hence finite and an isomorphism. Denote this strict transform again by $C$.

Adjunction for the Serre sequence gives

$$
2g(C)-2=a+t_E.
\tag{8}
$$

The canonical class of the normalization is the pullback of $H|_S$ minus the effective conductor divisor. On the minimal resolution, numerical discrepancy coefficients are nonpositive. Indeed, every exceptional component has nonnegative canonical intersection by adjunction, since there is no exceptional smooth rational $(-1)$-curve; multiplying by the entrywise nonpositive inverse exceptional matrix proves the assertion. Numerical pullback of the conductor is effective.

The moving curve $C$ is not a component of that conductor or of the exceptional locus. Consequently

$$
K_YC\le a,
\qquad
\boxed{C^2=2g(C)-2-K_YC\ge t_E.}
\tag{9}
$$

Thus passing to the section and its normalization does not discard the point charge in this smooth-curve situation. No Cartier assumption on $C$ as a divisor on the original $S$ is needed.

## The plane-image pencil

The divided six coordinates map $C$ onto the integral plane curve cut on $T$ by its general ruling plane. Its degree is $\alpha$, and the degree of $C$ over that curve is $e$. Projection of the plane curve from a general smooth point gives a pencil of degree $\alpha-1$ on its normalization. Pulling this pencil to the smooth curve $C$ gives

$$
\boxed{k\le e(\alpha-1)=W/2-e.}
\tag{10}
$$

This also holds if the plane curve has singularities elsewhere. Its generic smooth point contributes exactly the removed fibre of degree $e$.

If $s\ge V/2$, equation (1) gives $c\le48+6\gamma-W\le48+6\gamma-4e$, which is stronger than (2). Assume henceforth $s<V/2$. Equations (5), (7), (9), and (10) yield

$$
t_E\le2W-4e+\frac{(a-V/2+s)_+^2}{V}.
\tag{11}
$$

Using the first identity in (1),

$$
a-\frac{(a-V/2+s)_+^2}{V}
\le\frac52W+\bar z_E-4e.
\tag{12}
$$

The function on the left is increasing for $0\le a\le V-s$. Since $a\ge(V-s)/2$,

$$
\frac{V-s}{2}-\frac{s^2}{4V}
\le\frac52W+\bar z_E-4e.
$$

Therefore

$$
V+8e\le5W+2\bar z_E+s+\frac{s^2}{2V}
\le5\bigl(W+\bar z_E+\bar z_F+4s+4\zeta+6B\bigr).
\tag{13}
$$

The final inequality uses $s<V/2$, so $s+s^2/(2V)\le5s/4<20s$, and all omitted terms are nonnegative. Substituting (1) proves (2). For $\gamma=0$ and $e\ge1$, it gives (3).

## Scope of the geometric reduction

This theorem uses smoothness of the full Serre zero curve to retain its arithmetic genus on the resolved section. A singular integral Serre curve can lose genus under normalization, and additional null components can change that comparison. Neither loss is suppressed here. The theorem does not infer smoothness from bounded ring-generator degree or from the Du Val property of a general complete-system section.

Within its hypotheses, the conclusion is stronger than the bare point-charge lower bound $N\ge c-V-48$: it forces an absolute ratio decrease in an unbounded sequence. It permits singular spinor hulls, because a reflexive Serre extension can have a smooth zero curve even when its extension class vanishes at isolated points. It is therefore not a reformulation of the locally free-hull case $N=0$.

For an actual low-Chern source outside this smooth-curve sector, the remaining geometric task is to control the normalization genus loss of the Serre curve or replace its pencil by a torsion-free curve construction that retains the point charge. No unrestricted point-charge bound or absolute Hodge bound is claimed.
