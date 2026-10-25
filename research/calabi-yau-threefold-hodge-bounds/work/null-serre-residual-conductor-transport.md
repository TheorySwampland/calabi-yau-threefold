# Residual transport through a null Serre contraction

Date: 2026-10-25. Status: new extension and exact local correction, pending separate mathematical review. The opposite Serre curve may have arbitrary additional null components. The residual absorption still works when its integral Stein curve is Gorenstein at the points where the moving component maps nontrivially to it. In general, transport introduces a canonical conductor defect, bounded by the point-supported Serre charge but not yet absorbed by the residual budget.

## Result

Retain the free-selector budget and the larger full integral curve $C=C_E$ of the [torsion-free Serre-net theorem](torsion-free-serre-net-absorption.md). Assume $C$ is Cartier on the chosen general integral determinant surface $S$. The coordinate ideal on $C$ may be noninvertible.

Allow the opposite full Cohen–Macaulay Serre scheme $C_F$ to have one generically reduced moving component $\Gamma_F$ and arbitrary additional null components. Assume the established [integral Stein descent](null-serre-curve-numerical-descent.md#the-integral-stein-curve):

$$
g:C_F\longrightarrow\overline C_F,
\qquad
g_*\mathcal O_{C_F}=\mathcal O_{\overline C_F},
\qquad R^1g_*\mathcal O_{C_F}=0.
\tag{1}
$$

The restriction $h:\Gamma_F\to\overline C_F$ is finite birational. For each point $z$ where it is not an isomorphism, let

$$
R_z=\mathcal O_{\overline C_F,z},\qquad
B_z=(h_*\mathcal O_{\Gamma_F})_z,\qquad
\mathfrak c_z=R_z:B_z.
$$

Define

$$
\delta_z=\ell(B_z/R_z),\qquad
\rho_z=\delta_z-\ell(R_z/\mathfrak c_z),\qquad
\rho=\sum_z(\rho_z)_+.
\tag{2}
$$

Then the corrected bound is

$$
\boxed{c_2(X)H\le\frac74H^3+48+6\gamma+\rho.}
\tag{3}
$$

If $\overline C_F$ is Gorenstein at every point where $h$ is not an isomorphism, then $\rho=0$. Thus the same $7/4$ ratio bound holds with arbitrary null components on the opposite full Serre curve in this sector. More generally it suffices that the two lengths in (2) agree; points where $h$ is an isomorphism contribute zero without a Gorenstein assumption.

## The canonical residual ideal

The ample-model residual construction supplies an injection

$$
\omega_{\overline C_F}(-2\overline H)
\longrightarrow\mathcal O_{\overline C_F}.
\tag{4}
$$

Denote its image by $\mathfrak a$. Its quotient has total length $b-t_F$ and residual length $\bar z_F$ after removing the $W/2$ ordinary moving intersections. Locally, after trivializing the twist, $\mathfrak a_z$ is a canonical module for $R_z$, embedded as an ideal.

This particular ideal has a geometric containment. In the compatible complete intersection on the ample model, the residual to the moving image $\Omega_F$ contains $\Omega_E$. Finite duality in the construction of (4) therefore places its local sections in the image of $I_{\Omega_E}$ on $\Omega_F$. Their pullbacks to $X$ vanish on $C_E$. Consequently

$$
\mathfrak a\,\mathcal O_{\Gamma_F}
\subset I_{C_E}\mathcal O_{\Gamma_F}.
\tag{5}
$$

This uses the actual compatible-pair residual map; it is not a statement about an arbitrary canonical-module embedding.

## Exact finite birational correction

The relevant local algebra is as follows. Let $R\subset B$ be a finite birational extension of one-dimensional Cohen–Macaulay rings, with $R$ a domain and $B$ its semilocal moving-curve extension. Let $A\subset R$ be a canonical ideal and put $\mathfrak c=R:B$. Then

$$
\boxed{\ell(AB/A)=\ell(R/\mathfrak c).}
\tag{6}
$$

Indeed, the canonical-module homothety gives $\operatorname{Hom}_R(A,A)=R$. Identifying homomorphisms of rank-one torsion-free modules with multiplication in the common fraction field,

$$
\operatorname{Hom}_R(AB,A)
=\{x:xBA\subset A\}
=R:B=\mathfrak c.
$$

Dualizing $0\to A\to AB\to AB/A\to0$ against $A$ gives

$$
0\longrightarrow\mathfrak c\longrightarrow R
\longrightarrow\operatorname{Ext}^1_R(AB/A,A)
\longrightarrow0.
$$

The last module is the Matlis dual of the finite-length quotient. The needed vanishing for $AB$ follows because it is maximal Cohen–Macaulay. These are the standard [canonical-module duality](https://stacks.math.columbia.edu/tag/0DW4) and [local duality](https://stacks.math.columbia.edu/tag/0A81) statements.

Comparing the inclusions $A\subset R\subset B$ and $A\subset AB\subset B$ now gives the exact formula

$$
\boxed{
\ell(B/AB)
=\ell(R/A)+\ell(B/R)-\ell(R/\mathfrak c).
}
\tag{7}
$$

If $R$ is Gorenstein, $A$ is principal. Multiplication by a nonzerodivisor identifies $AB/A$ with $B/R$, so the last two terms cancel. No normalization of either curve is required; $B$ may itself be singular.

Applying (7) to (5), and removing the ordinary moving contacts where all maps are isomorphisms, yields

$$
\boxed{
m_{\Gamma,\mathrm{base}}
:=\ell\bigl((C_E\cap\Gamma_F)_{\mathrm{base}}\bigr)
\le\bar z_F+\rho.
}
\tag{8}
$$

In particular, Gorensteinness is needed only at the finite support of the moving-to-Stein discrepancy.

## The null part belongs to the fixed pencil

It remains to explain why (8) is the needed contact, rather than intersection with the entire possibly nonreduced $C_F$.

Since the full $C_E$ is integral and contains no null component, its ample-model map is finite. Its Stein curve is therefore $C_E$ itself, and its actual residual number $z_E$ agrees with $\bar z_E$.

As in the preceding torsion-free theorem, divide $p_{13},p_{14}$ by the Cartier divisor $C_E$ on $S$, obtaining the pencil $r_3,r_4$ of $\mathcal O_S(H-C_E)$. On the normalization of $S$, its general divisor is

$$
\operatorname{div}(r_3)=Z+\Gamma_F^\nu,
\tag{9}
$$

where $Z$ is its fixed divisor. The order of choice matters: first fix the actual rank-six relation and general $v_1,v_2$, hence $C_E$ and $S$. Then vary $v_3$ in the residual pencil, with $v_4$ providing a second basis vector. The compatibility parameter space permits the required generality conditions on this general fibre.

Every extra null component of a full $C_F$ is contained in the fixed six-coordinate base, by the established Serre component structure. That base has finitely many curve components and no prime divisor. Each such curve $B$ lies in $S$, while none is a component of the full integral moving curve $C_E$. Therefore an equation $v$ of $C_E$ on $S$ is a unit at the generic point of $B$. Both $p_{13}$ and $p_{14}$ vanish on $B$, so both $r_3=p_{13}/v$ and $r_4=p_{14}/v$ vanish there. On every normalization branch over $B$ both have positive valuation. Thus every possible null component is a common fixed Weil component of this fixed pencil; it cannot supply an additional moving null curve.

A general linear combination attains the minimum valuation of the two generators at all finitely many fixed primes simultaneously. Outside the coordinate base, the only moving residual component is $\Gamma_F$, with multiplicity one. This proves (9). It includes the null contribution in the fixed divisor without identifying the full null scheme with a separately reduced divisor; special members with increased valuation are excluded by the stated general choice.

Let $I=(v,r_3,r_4)$ be the finite ideal used to resolve the coordinate sheaf, with $v$ an equation of $C_E$ on $S$, and write $\mathfrak e=\sum e_2(I_p)$. The same fixed-divisor multiplicity calculation gives

$$
0\le\theta:=z_E-\mathfrak e
\le m_{\Gamma,\mathrm{base}}.
\tag{10}
$$

Concretely, the residual length decomposes as fixed intersection plus moving intersection. On the normal surface the divisorial ideal $\mathcal O(-Z)$ contains the pencil ideal; multiplicity monotonicity and the Cohen–Macaulay colength inequality bound the fixed intersection by $\mathfrak e$. Null components are paid for at this step, before applying Stein transport.

Combining (8) and (10) gives the replacement for the previous paired absorption:

$$
\boxed{0\le\theta\le\bar z_F+\rho.}
\tag{11}
$$

## Ratio and point-charge comparison

The modified total divisor and its invertible plane net still have self-intersection $t_E-z_E+\theta$ and degree $W/2+\theta$. The existing rank-three calculation therefore gives, when $s<V/3$,

$$
t_E\le\frac32W+z_E+2\theta+
\frac{(a-V/2+3s/4)_+^2}{V}.
$$

Using (11), $a\ge(V-s)/2$, and the exact budget $\mathcal B=2V-c+48+6\gamma$ yields

$$
V\le4W+4z_E+4\bar z_F+4\rho+s+\frac{s^2}{8V}
\le4\mathcal B+4\rho.
$$

The case $s\ge V/3$ is already stronger from the budget. This proves (3).

There is also an exact comparison with the Serre point charge. Proper curve duality and (1) give $g_*\omega_{C_F}=\omega_{\overline C_F}$. Pushing the Serre injection to the Stein curve therefore gives, locally at $z$, a generator $u\in\mathfrak a_z$ with

$$
\ell(\mathfrak a_z/uR_z)=t_{F,z},
$$

where $t_{F,z}$ is the length of the point-supported Serre Ext sheaf over that fibre. Formula (6) implies

$$
\boxed{
\ell(\mathfrak a_zB_z/uB_z)=t_{F,z}-\rho_z\ge0.
}
\tag{12}
$$

Thus $0\le(\rho_z)_+\le t_{F,z}$. This controls the transport error by actual point charge, but that charge is precisely the potentially growing term in the lower-Chern problem. It does not absorb $\rho$ into the nonnegative residual terms of the existing budget.

## Why direct line-bundle descent leaves a larger error

For comparison, let $M=\mathcal O_S(C_E)|_{C_F}$ and let $D=C_E\cap C_F$ be the full finite contact scheme. Direct pushforward gives

$$
0\to q:=g_*M^{-1}\to\mathcal O_{\overline C_F}
\to g_*\mathcal O_D\to R^1g_*M^{-1}\to0,
$$

so

$$
\ell(D)=\ell(\mathcal O_{\overline C_F}/q)
+\ell(R^1g_*M^{-1}).
$$

The second term need not vanish despite (1). For example, contracting a rational bridge to a node, and taking $D$ to consist of $n$ points on that bridge, gives colength one for $q$ and higher-direct-image length $n-1$. The bridge has trivial restricted dualizing bundle, so this is compatible with the Serre injection along its generic point.

The moving-component argument avoids charging this whole term: null contact has already entered the fixed pencil in (10). The residual obstruction after that cancellation is precisely the canonical conductor difference (2). Its vanishing gives the positive result above; no general bound by $\bar z_F$ or the weighted surface conductor has been established.
