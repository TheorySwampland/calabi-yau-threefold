# Converting a null twisted tensor into a differential form

Batch-forty refinement: [occupied boundary forms](boundary-weil-form-structure.md) now share a single ray and have total one-form dimension at most one; a one-form forces invariant elliptic zeros. [Boundary scalar acyclicity](weil-boundary-acyclicity-and-collar-obstruction.md) closes the scalar cohomology gap but does not produce a tensor or eliminate the remaining occupied ray.

Batch-thirty-nine extension: [the Weil-form boundary theorem](weil-form-boundary-twist.md#tensor-and-tangent-consequence) removes the Cartier-determinant restriction on the Q-factorial canonical endpoint. At zero radical all null Weil-twisted ordinary forms vanish, so T_Y is strictly D²-stable and every finite-SL₃ tensor with nontrivial null Cartier twist is excluded. No tensor-production mechanism or exclusion of the form-free endpoint is supplied.

Date: 2026-10-16. Status: new exploration criterion, pending separate independent review. The conversion theorem assumes that the threefold is smooth or locally factorial. The canonical endpoint is only known to be $\mathbf Q$-factorial, so this extra hypothesis is substantive. The note does not prove that any required tensor exists and does not exclude the remaining form-free endpoint.

## The conversion criterion

Let $Y$ be a normal projective locally factorial klt threefold with $K_Y\simeq\mathcal O_Y$. Let $D$ be a nef Cartier divisor with

$$
\alpha=D^2\ne0\quad\text{in }N_1(Y)_{\mathbf R}.
\tag{1}
$$

Fix the volume form, so that the tangent frame bundle on $Y_{\mathrm{reg}}$ has structure group $\operatorname{SL}_3$. For a finite-dimensional algebraic representation $\rho$ of $\operatorname{SL}_3$, write $E_\rho$ for the reflexive extension of its associated vector bundle. This includes tensor, symmetric, exterior and Schur constructions in $T_Y$ and $\Omega_Y^{[1]}$, with reflexive hulls where needed.

Let $A$ be a Cartier divisor satisfying

$$
\alpha A=0,
\qquad
H^0(Y,\mathcal O_Y(kA))=0\quad\text{for every }k>0.
\tag{2}
$$

Then

$$
\boxed{
H^0(Y,E_\rho(A))\ne0
\quad\Longrightarrow\quad
H^0(Y,\Omega_Y^{[p]}(B))\ne0
\text{ for some }p\in\{1,2\},\ B\in\operatorname{Pic}(Y),\ D^2B=0.
}
\tag{3}
$$

Thus any nonzero higher tensor of the indicated null degree supplies an ordinary null-twisted one-form or two-form. One need not first construct a tensor already having exterior degree one or two. The proof constructs the form from a step of the generic tensor's instability flag.

At the square-null-prime-free endpoint, condition (2) holds for every infinite-order Cartier $A$ with $D^2A=0$. Indeed a nonzero section of $kA$ would either have a nonzero effective divisor, contradicting $D^2T>0$ for every prime $T$, or trivialize $kA$, contradicting infinite order. The accepted Picard injection makes the endpoint Picard group torsion-free.

Consequently the [completed exclusion of occupied forms when $R=0$](ade-curve-twist-torsion.md), combined with local factoriality, implies

$$
\boxed{
H^0(Y,E_\rho(A))=0
\quad\text{for every }\rho\text{ and every nontrivial Cartier }A
\text{ with }D^2A=0.
}
\tag{4}
$$

This is a reduction of tensor nonvanishing to the previously excluded form case. It is not a tensor-existence theorem.

## Boundary slope and the determinant form

For a torsion-free sheaf $F$, define

$$
\deg_\alpha F=\alpha c_1(F),
\qquad
\mu_\alpha(F)=\frac{\deg_\alpha F}{\operatorname{rank}F}.
$$

The tangent sheaf is semistable of slope zero for this boundary class. To see this, fix an ample Cartier divisor $H$ and use the ample classes $D+\varepsilon H$, with $\varepsilon>0$ rational. The tangent sheaf of a klt variety with numerically trivial canonical class is polystable for each such polarization; see [Guenancia, Theorem A, second assertion, p. 3](https://arxiv.org/pdf/1502.03711#page=3). For every fixed saturated proper subsheaf $F\subset T_Y$,

$$
c_1(F)(D+\varepsilon H)^2\le0.
$$

Taking $\varepsilon\to0$ gives

$$
\deg_\alpha F\le0.
\tag{5}
$$

No uniform bound in $F$, no restriction theorem at the nef boundary, and no projective-flatness conclusion are used in this limit.

If equality holds in (5), set $r=\operatorname{rank}F\in\{1,2\}$. Local factoriality makes the reflexive determinant $L_F=(\bigwedge^rF)^{**}$ a line bundle. The determinant of the inclusion gives

$$
0\ne L_F\longrightarrow(\bigwedge^rT_Y)^{**}
\simeq\Omega_Y^{[3-r]}.
\tag{6}
$$

The map is first defined where all sheaves are vector bundles and extends across the codimension-two complement by reflexivity. Writing $\mathcal O_Y(B)=L_F^{-1}$, equation (6) is the required form, with $D^2B=0$.

In particular, absence of all the allowed null-twisted forms gives the stronger statement

$$
\boxed{\deg_\alpha F<0
\quad\text{for every saturated }F\subset T_Y
\text{ of rank }1\text{ or }2.}
\tag{7}
$$

This is strict slope stability for $D^2$. It is a boundary slope statement, not stability with respect to an ample divisor substituted for $D$.

## The instability flag supplies equality

Let $0\ne s\in H^0(Y,E_\rho(A))$. Saturate the resulting injection $\mathcal O_Y(-A)\to E_\rho$. Its rank-one saturation $N$ is reflexive, and hence is a line bundle by local factoriality. There is an effective divisor $Z$ such that

$$
N\simeq\mathcal O_Y(-A+Z),
\qquad
\deg_\alpha N=\alpha Z\ge0.
\tag{8}
$$

The last inequality uses nefness of $D$. At the generic point, $N$ determines a line in the representation space of $\rho$.

Suppose first that this generic line is GIT-semistable. There is a homogeneous $\operatorname{SL}_3$-invariant polynomial $P$ of positive degree $k$ that does not vanish on the generic tensor. Evaluating $P$ on the original section $s$ gives

$$
0\ne P(s)\in H^0(Y,\mathcal O_Y(kA)).
\tag{9}
$$

This is initially a regular section on $Y_{\mathrm{reg}}$ and extends over $Y$ by normality. It contradicts (2).

The generic line is therefore unstable. We use the algebraic instability construction of [Ramanan–Ramanathan, Proposition 1.12, Theorem 2.3 and the proof of Proposition 3.13](https://scispace.com/pdf/some-remarks-on-the-instability-flag-2naifac60a.pdf#page=16). Over the characteristic-zero field $\mathbf C(Y)$ it supplies a parabolic flag in the standard three-dimensional representation. After saturation this is a flag of subsheaves of $T_Y$. On a big open set its nontrivial steps are subbundles of ranks one and/or two.

Here is the precise numerical content needed from that construction. Let $\ell$ be the saturated line generated by the leading nonzero component of $N$ in the weight-graded representation. There is a positive integer $r_0$ and a nontrivial dominant character line $M_\chi$ of the flag such that

$$
\deg_\alpha N\le\deg_\alpha\ell,
\qquad
r_0\deg_\alpha\ell\le\deg_\alpha M_\chi.
\tag{10}
$$

For $\operatorname{SL}_3$, after clearing denominators, this character line is

$$
M_\chi\simeq(\det F_1)^{\otimes a_1}
\otimes(\det F_2)^{\otimes a_2},
\qquad a_i\ge0,\quad a_1+a_2>0,
\tag{11}
$$

with an absent flag step omitted. The convention is that a dominant character gives the inverse of an ample line bundle on the flag variety; thus the determinants of the subbundles, rather than their duals, occur in (11).

For clarity, (10) remains valid for $\alpha=D^2$ even though the cited paper states its stability results with an ample polarization. The first inequality comes from the nonzero leading-component map $N\to\ell$: its divisor is effective. The instability construction makes the leading line semistable for the Levi quotient after replacing it by $\ell^{\otimes r_0}\otimes M_\chi^{-1}$. A nonvanishing homogeneous Levi-invariant then gives, for some $e>0$, a nonzero morphism

$$
\ell^{\otimes r_0e}\longrightarrow M_\chi^{\otimes e}.
\tag{12}
$$

The divisor of (12) is effective, proving the second inequality in (10) by intersection with $D^2$. All flag bundles and maps extend over the codimension-one points; properness of the flag variety gives the flag there. Their line bundles extend over the remaining complement by local factoriality. This is also the higher-dimensional setup described in the cited paper's Section 4, p. 290. Thus the boundary adaptation uses only degree nonnegativity for effective divisors, not an unproved restriction or polystability theorem at $D^2$.

Combine (5), (8), (10) and (11):

$$
0\le\deg_\alpha N
\le\deg_\alpha\ell
\le\frac{\deg_\alpha M_\chi}{r_0}
=\frac{a_1\deg_\alpha F_1+a_2\deg_\alpha F_2}{r_0}
\le0.
\tag{13}
$$

Every inequality is an equality. At least one $a_i$ is positive, so at least one proper flag step has

$$
\deg_\alpha F_i=0.
$$

Its determinant supplies the differential form by (6). This proves (3).

Equivalently, under the form-free assumption (7), the rightmost character degree in (13) would be strictly negative. This is the exact obstruction to an unstable higher tensor. The semistable higher tensor is excluded separately by the scalar invariant (9).

## What tensor Riemann–Roch actually gives

Now specialize to the smooth residual endpoint. The accepted [reflexive Euler calculation](canonical-reflexive-euler.md) gives $e(Y)=c_3(Y)=0$ in this smooth case. The other relevant numerical inputs are

$$
D^3=0,\qquad c_2(Y)D=0,\qquad K_Y\simeq\mathcal O_Y.
\tag{14}
$$

For each fixed finite-dimensional $\operatorname{SL}_3$ representation $\rho$, put $r_\rho=\operatorname{rank}E_\rho$. Its Chern character satisfies

$$
\operatorname{ch}_1(E_\rho)=0,
\qquad
\operatorname{ch}_2(E_\rho)=u_\rho c_2(Y),
\qquad
\operatorname{ch}_3(E_\rho)=v_\rho c_3(Y)
\tag{15}
$$

for rational constants $u_\rho,v_\rho$. Indeed, use the three formal Chern roots of $T_Y$ with sum zero. The character of $\rho$ is Weyl-invariant. Symmetric polynomials of degree two and three on that plane are respectively spanned by $c_2$ and $c_3$. The first-degree term vanishes because $\operatorname{SL}_3$ has no nontrivial character.

Since $\operatorname{td}(Y)=1+c_2(Y)/12$ in the degrees relevant here, Hirzebruch–Riemann–Roch gives

$$
\begin{aligned}
\chi(Y,E_\rho(mD))
&=\frac{r_\rho m^3D^3}{6}
+mD\left(\operatorname{ch}_2(E_\rho)
+\frac{r_\rho c_2(Y)}{12}\right)
+\int_Y\operatorname{ch}_3(E_\rho)\\
&=0\qquad(m\in\mathbf Z).
\end{aligned}
\tag{16}
$$

Thus replacing exterior powers by symmetric powers, mixed tensors or any other fixed representation introduces no new nonzero Euler coefficient in this smooth endpoint. The cubic, second-Chern pairing and top-Chern term all vanish separately. Ordinary Riemann–Roch therefore supplies no tensor section.

There is a corresponding cohomological statement. On the smooth form-free endpoint, (4) gives

$$
H^0(Y,E_\rho(mD))=0\qquad(m\ne0).
$$

For fixed $\rho$, cohomological $1$-ampleness of $D$ kills $H^i(Y,E_\rho(mD))$ for $i\ge2$ and $m\gg0$. Equation (16) then kills $H^1$. Apply the same argument to the dual representation and use Serre duality to obtain

$$
\boxed{H^i(Y,E_\rho(mD))=0
\quad\text{for every }i\text{ and }|m|\gg0.}
\tag{17}
$$

The threshold may depend on $\rho$. Untwisted invariant tensors, such as the identity endomorphism and the volume form, are not excluded by (4) or (17); the assertions concern nontrivial null twists or sufficiently large nonzero powers of $D$.

## The singular determinant obstruction

The conversion proof explains exactly why $\mathbf Q$-factoriality cannot silently replace local factoriality. A saturated rank-one or rank-two subsheaf of $T_Y$ has a rank-one reflexive determinant. On a merely $\mathbf Q$-factorial variety this need not be a line bundle. The zero-degree flag step still gives a map

$$
(\det F_i)\longrightarrow\Omega_Y^{[3-i]},
\tag{18}
$$

but (18) is a form with a Weil-divisor twist. The accepted empty pattern controls Cartier twists. Taking a reflexive power to make $\det F_i$ Cartier puts (18) in a tensor power of $\Omega_Y^{[3-i]}$; it does not recover a section of the original one-form or two-form sheaf with a Cartier twist. That step would return to the tensor problem rather than prove the desired conversion.

Consequently (3) is established for smooth $Y$, for locally factorial $Y$, or more narrowly when the relevant instability-flag determinants are known to be Cartier. It is not asserted for the general canonical $\mathbf Q$-factorial endpoint. Nor is the smooth formula (16) asserted for reflexive tensor sheaves on a singular coarse variety: their singular Riemann–Roch corrections would have to be calculated separately.

## Remaining leverage and gap

The new sufficient input is concrete: on a smooth or locally factorial endpoint, produce one nonzero section of any $E_\rho(A)$ with a nontrivial Cartier null twist. Its instability flag or invariant polynomial would then force an already excluded form or a scalar section. This broadens the possible construction target beyond exterior degree one and two.

No such nonvanishing follows here from scalar acyclicity, $1$-ampleness or fixed-representation Riemann–Roch. In the smooth case these conditions instead extend acyclicity to every fixed tensor construction, as (17) shows. A successful construction must therefore use additional geometry, a non-index argument, or new control of the boundary tangent bundle. The general singular endpoint also retains the non-Cartier determinant issue in (18).

The form-free endpoint remains unresolved. This criterion gives no absolute bound on $\rho(Y)$, on exceptional rank, or on the Hodge numbers of the original smooth threefold.
