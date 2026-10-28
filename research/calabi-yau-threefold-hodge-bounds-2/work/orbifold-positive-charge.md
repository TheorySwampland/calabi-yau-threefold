# A discrete gap for the positive orbifold Chern pairing

Date: 2026-10-28. Starting state: `609cf17`. Status: new quantitative deduction for actual projective canonical endpoints, with the proof below; pending separate mathematical review. It bounds the denominator of the entire orbifold second-Chern functional using one resolution-Chern pairing. It gives a precise zero-forcing threshold when that latter pairing is separately controlled. It does not supply an absolute positive gap, an effective divisor, or a bound for all of the residual crepant charge.

## Result

Let $F:X\to Z$ be a projective crepant resolution of a normal projective canonical Gorenstein threefold, with $X$ smooth strict Calabi–Yau. Let $B$ be an ample Cartier divisor on $Z$, and put

$$
C=c_2(X)F^*B.
\tag{1}
$$

For each one-dimensional singular component $C_\alpha\subset Z$, write

$$
r_\alpha=\text{generic transverse ADE rank},\qquad
m_\alpha=|G_\alpha|,\qquad
d_\alpha=B\cdot C_\alpha\in\mathbf Z_{>0}.
$$

The established orbifold comparison reads

$$
\Delta_B:=\widehat c_2(Z)B
=C-\sum_\alpha
\left(r_\alpha+1-\frac1{m_\alpha}\right)d_\alpha
\ge0.
\tag{2}
$$

Let $g(s)$ be Landau's function in its elementary partition form:

$$
g(s)=\max\left\{
\operatorname{lcm}(a_1,\ldots,a_j):
a_i\in\mathbf Z_{>0},\ \sum_i a_i\le s
\right\},\qquad g(0)=1.
\tag{3}
$$

**Theorem.** The number $C$ is an even nonnegative integer. If $C>0$, then

$$
\boxed{\sum_\alpha r_\alpha d_\alpha\le C-1.}
\tag{4}
$$

Put $N_Z=\operatorname{lcm}_\alpha(m_\alpha)$, with $N_Z=1$ when there is no singular curve. This single integer clears the orbifold functional on the entire Cartier lattice:

$$
\boxed{
N_Z\,\widehat c_2(Z)D\in\mathbf Z
\quad\text{for every Cartier divisor }D\text{ on }Z.
}
\tag{5}
$$

Moreover,

$$
\boxed{N_Z\le240\,g(2C-2),}
\tag{6}
$$

and the positive-pairing alternative satisfies

$$
\boxed{
\Delta_B>0\quad\Longrightarrow\quad
\Delta_B\ge\frac1{N_Z}
\ge\frac1{240\,g(2C-2)}.
}
\tag{7}
$$

The integer $N_Z$ is intrinsic to the generic singular curve basket. Its upper bound in (6) uses the chosen ample pairing $C$; no denominator from a point-centred singularity enters (5).

Consequently, a separately established integer bound $C\le C_0$ and the absolute estimate

$$
0\le\Delta_B<\frac1{240\,g(2C_0-2)}
\tag{8}
$$

force $\Delta_B=0$. The [completed projective equality theorem](global-hodge-charge.md) then bounds the entire residual charge and the source Hodge sum. The condition in (8) concerns the absolute pairing, not its ratio to $B^3$.

## Input and the curve budget

The full [entry](../ENTRY.md) was reread. The exact comparison and semipositivity in (2) are the previously established [orbifold second-Chern formula](nef-model-hodge-transfer.md#the-exact-second-chern-correction), applied to the actual endpoint; their recorded evidence status is retained. No earlier exact sequence or supplied theorem is re-audited here.

Riemann–Roch on smooth $X$ gives

$$
C=12\chi(X,F^*B)-2(F^*B)^3\in2\mathbf Z.
\tag{9}
$$

Miyaoka nonnegativity gives $C\ge0$. Every nontrivial ADE group has $m_\alpha\ge2$, so

$$
r_\alpha+1-\frac1{m_\alpha}>r_\alpha.
$$

If singular curves exist, (2) implies

$$
\sum_\alpha r_\alpha d_\alpha
<\sum_\alpha\left(r_\alpha+1-\frac1{m_\alpha}\right)d_\alpha
\le C.
$$

The left side is an integer, proving (4). If there are no singular curves, (4) holds trivially for $C>0$. If $C=0$, no singular curve can occur and (2) gives $\Delta_B=0$, already in the closed equality sector.

## A denominator for the whole Cartier functional

The standard finite-subgroup/ADE correspondence gives the orders

| Transverse type | Rank | Group order |
| --- | ---: | ---: |
| $A_r$ | $r\ge1$ | $r+1$ |
| $D_r$ | $r\ge4$ | $4(r-2)$ |
| $E_6$ | $6$ | $24$ |
| $E_7$ | $7$ | $48$ |
| $E_8$ | $8$ | $120$ |

For example, these are the cyclic and binary polyhedral groups in [Ito–Reid, *The McKay correspondence for finite subgroups of $\operatorname{SL}(3,\mathbf C)$*, §1](https://arxiv.org/pdf/alg-geom/9411010v2), restricted to the transverse $\operatorname{SL}_2$ situation.

By linearity, the comparison (2) holds for every Cartier divisor $D$, with $B\cdot C_\alpha$ replaced by $D\cdot C_\alpha$. Both $c_2(X)F^*D$ and $D\cdot C_\alpha$ are integers. Multiplication by $N_Z$ therefore proves (5). In particular this is more than a denominator for one numerical value: the same integer works on all of $\operatorname{Pic}(Z)$.

Let $L_Z$ be the least common multiple of the integers $r+1$ from the $A_r$ components and $r-2$ from the $D_r$ components. The exceptional group orders have least common multiple

$$
\operatorname{lcm}(24,48,120)=240,
$$

which also absorbs the factor four from every $D_r$ group. Hence

$$
N_Z\mid240L_Z.
\tag{10}
$$

Retain one entry per singular curve when forming $L_Z$; repetition only weakens the following estimate. Since $d_\alpha\ge1$,

$$
\begin{aligned}
\sum_{A_r}(r+1)+\sum_{D_r}(r-2)
&\le2\sum_\alpha r_\alpha\\
&\le2\sum_\alpha r_\alpha d_\alpha
\le2C-2.
\end{aligned}
\tag{11}
$$

The definition (3) gives $L_Z\le g(2C-2)$. Together with (10), this proves (6). Equation (5) and positivity prove (7).

The distinction between divisibility and a numerical bound is relevant: (10) is a divisibility assertion, while (6) is an upper bound. A universal integer which clears every basket with the stated $C$ is, for example,

$$
240\operatorname{lcm}(1,2,\ldots,2C-2).
\tag{12}
$$

For a simpler but weaker numerical threshold, $g(s)\le3^{s/3}$ follows from $a\le3^{a/3}$ for every integer $a\ge2$, after discarding parts equal to one. Thus (7) also gives

$$
\Delta_B>0\quad\Longrightarrow\quad
\Delta_B\ge\frac1{240\,3^{(2C-2)/3}}.
\tag{13}
$$

No asymptotic estimate for Landau's function is needed for the theorem.

There is an exact version when the Cartier intersection lattice is known. Choose an integral basis $D_1,\ldots,D_\rho$ modulo numerical triviality and set

$$
a_j=\sum_\alpha\frac{N_Z}{m_\alpha}(D_j\cdot C_\alpha).
$$

All other terms in the orbifold comparison are integral. Consequently the minimal integer clearing the entire functional is

$$
\boxed{
q_Z=\frac{N_Z}{\gcd(N_Z,a_1,\ldots,a_\rho)}.
}
\tag{13a}
$$

The Wilson bound $\rho\le13$ limits the number of these tests, but does not itself force a large gcd. Formula (13a) concerns the actual integral Cartier lattice, not a basis of rational Weil classes.

If instead $B_0$ is only $\mathbf Q$-Cartier and $qB_0$ is Cartier, the theorem applies to $qB_0$. Dividing back gives

$$
\widehat c_2(Z)B_0>0
\quad\Longrightarrow\quad
\widehat c_2(Z)B_0
\ge\frac1{240q\,g\bigl(2q\,c_2(X)F^*B_0-2\bigr)}.
\tag{13b}
$$

The polarization index $q$ is an additional datum. Gorensteinness makes $K_Z$ Cartier; it does not bound the index of an unrelated polarization. If the pushed source class is not $\mathbf Q$-Cartier at all, this replacement is unavailable.

## Cartier integrality does not remove the curve denominators

One cannot replace (5) by an integrality statement for $\widehat c_2(Z)B$ merely because $B$ and $K_Z$ are Cartier. A concrete projective check is the following.

Let $M=\operatorname{Bl}_{\mathbf P^1}\mathbf P^4$, let $h$ be the hyperplane pullback, and let $E$ be the exceptional divisor. A general member

$$
X\in|5h-2E|=|-K_M|
$$

is smooth strict Calabi–Yau: $5h-2E=3h+2(h-E)$ is ample and generated, so Bertini applies, and the anticanonical restriction sequence gives the strict structure-sheaf vanishings. Its image $Z$ is a quintic double along the centre line, and $X\to Z$ is crepant. Away from finitely many enhancement points, that line has transverse type $A_1$; a general member has no other singular curve.

For the Cartier hyperplane class $B$ on $Z$, the singular line has $B$-degree one and local group order two. The quintic Hilbert polynomial gives $B^3=5$ and $c_2(X)F^*B=50$. Therefore

$$
\widehat c_2(Z)B=50-\frac32=\frac{97}{2}.
\tag{14}
$$

This example is included only to disprove the proposed Cartier-integrality and local-order-divides-curve-degree shortcuts. It is not an unbounded family, an asymptotically small-gap construction, or a counterexample in the residual minimum-selector class.

There is also a direct test of what the numerical identities alone permit. For one formal $A_{m-1}$ curve of degree one, with even $m$ and $C=m$, equation (2) would give $\Delta_B=1/m$. Choosing $B^3=6\ell-m/2>0$ makes the entire polynomial

$$
\chi(kB)=\ell k+\frac{B^3(k^3-k)}6
$$

integral for every integer $k$. No geometric realization is asserted. This calculation identifies the missing extra premise in an attempted uniform-gap argument based only on the ADE formula and Cartier Riemann–Roch congruences.

## The source-polarization comparison remains necessary

The pairing $C$ in (1) uses an actual ample Cartier divisor on the endpoint. The original minimum $H$ need not be a pullback through the Wilson contraction. If a curve is contracted by that further morphism, the original ample class on its small ample model has positive degree on the curve, whereas every pulled-back Cartier class has degree zero.

Consequently, the established source estimate $c_2(X)H/V\to0$ does not supply a bound for $C$ in (6), nor an absolute estimate of the form (8). Even on the selected small model itself, where there are no singular curves and the denominator is one, a positive even pairing divided by a growing volume can tend to zero. A small ratio is therefore insufficient independently of the later polarization loss.

An actual construction comparing the endpoint class with $H$ could make the denominator theorem applicable at a controlled scale. Such a comparison must be proved for the chosen contraction; it is not supplied by clearing a formal denominator or by the Cartier-rank bound $\rho(Z)\le13$.

## What the positive gap controls

The theorem gives a finite denominator and a positive gap once one integral endpoint Chern pairing is bounded. The curve contribution is also bounded directly by (2). These statements retain the actual ADE correction and introduce no assumed effective divisor.

They do not yet control

$$
R(F)=\operatorname{def}_{\rm Cl}(Z)+t_{\rm pt}+t_0
$$

in the general positive-pairing sector. For an endpoint with only isolated singularities, the denominator is already one and $\Delta_B=C$ is an even integer, while the class-group defect and point-centred crepant inventory remain. Thus an improvement of the denominator alone cannot address every residual term.

The semipositivity input places the orbifold second-Chern class in a numerical cone of curve classes. It does not in this argument produce an effective curve representative, still less an effective Cartier divisor with a usable section system. No such production was established in this batch. A global inequality for the remaining point and class-group contributions, or an actual polarization/target operation meeting (8), is still required.
