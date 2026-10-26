# A full-fibre conductor for vertical type III

Date: 2026-10-27. Status: a normalization theorem with a general vertical Chern floor supplied by the followup below; the stronger cube bounds remain conditional. The deductions await separate mathematical review. The proof does not use the disproved smooth-centre classification.

Followup: [the cDV centre-type theorem](cdv-centre-type-two.md) proves that every actual centre germ here has Cohen–Macaulay type at most two. The argument below therefore gives $c_2(X)E\ge4(g-1)+2\Delta\ge-4$ throughout this vertical generic-$A_1$ setup, including nonreduced conductor. A uniform cube-growth margin still requires more than the threshold $\Delta+4M\ge6\delta$. The horizontal generic-$A_2$ case remains separate.

## Result

Let $f:X\to Y$ be a projective primitive type-III contraction from a smooth projective Calabi–Yau threefold, with exceptional prime $E$, reduced integral centre $B$, and general transverse type $A_1$. Thus $-E$ is $f$-ample, a general ruling fibre is a smooth rational curve, and every nonnormal curve of $E$ is vertical over $B$.

Write

$$
\nu:S=E^\nu\longrightarrow E,\qquad
\beta:\widetilde B\longrightarrow B,\qquad
q:S\longrightarrow\widetilde B,
$$

where $\beta$ is the centre normalization. Put $g=g(\widetilde B)$ and $\delta=p_a(B)-g$. Then the following statements hold.

* The normal surface $S$ has only Du Val singularities, and $q$ is a conic bundle.
* There is an effective integral divisor $A=\sum_b m_b b$ on $\widetilde B$ such that the normalization conductor on $S$ is the full-fibre divisor $D=q^*A$ and

$$
\nu^*K_E=K_S+D.
\tag{1}
$$

* If $M=\deg A$, then $M$ is at least the total colength $c_B$ of the centre conductor in its normalization:

$$
c_B:=\operatorname{length}\left(\beta_*\mathcal O_{\widetilde B}/\mathfrak c_B\right),
\qquad
\boxed{M\ge c_B.}
\tag{2}
$$

Let $\Delta\ge0$ be the number of point blowups from a relatively minimal ruled surface to the minimal resolution of $S$. Equivalently, it is the weighted singular-conic charge, so $K_S^2=8(1-g)-\Delta$. The exact numerical formulas are

$$
\boxed{
E^3=8(1-g)-\Delta-4M,
\qquad
c_2(X)E=4(g-1)+2\Delta+8M-12\delta.
}
\tag{3}
$$

In particular, the sufficient conditions for the two desired bounds are different:

$$
\begin{aligned}
\Delta+4M\ge6\delta
&\quad\Longrightarrow\quad c_2(X)E\ge4(g-1)\ge-4,\\
\Delta+4M\ge8\delta
&\quad\Longleftrightarrow\quad E^3\le8\chi(\mathcal O_E)
\quad\Longleftrightarrow\quad -E^3\le2c_2(X)E.
\end{aligned}
\tag{4}
$$

A Gorenstein centre satisfies both conditions, because $c_B=2\delta$. A centre whose local Cohen–Macaulay type is at most two satisfies the first condition. The type-two condition alone does not give the second condition by this argument.

The hypotheses exclude the horizontal double-curve case with generic transverse type $A_2$. The explicit semismooth model in [the horizontal-conductor calculation](nonnormal-type-iii-conductor.md) has a different canonical formula.

## The resolution is ruled

Let $\sigma:T\to S$ be the minimal resolution and $h=q\sigma:T\to\widetilde B$. The normality of $S$ gives the factorization through $\widetilde B$. Its Stein factor is $\widetilde B$: the generic fibre is a geometrically integral rational curve, so there is no nontrivial finite extension of the base function field.

Over $\mathbf C(\widetilde B)$ the generic conic has a rational point, by Tsen's theorem. The corresponding rational section extends over the smooth complete base by properness. The usual relative minimal-model procedure for a smooth surface then contracts vertical $(-1)$-curves to a $\mathbf P^1$-bundle over $\widetilde B$. Thus $T$ is obtained from a ruled surface by point blowups in fibres. In particular,

$$
R^1h_*\mathcal O_T=0,
\tag{5}
$$

every irreducible fibre component is a smooth rational curve, and the fibre multiplicities have greatest common divisor one. The last assertion also follows by intersecting a fibre with the section.

The Leray sequence for $h=q\sigma$ implies $R^1\sigma_*\mathcal O_T=0$. Indeed, $R^1h_*\mathcal O_T=0$, $R^2q_*\mathcal O_S=0$, and $R^1\sigma_*\mathcal O_T$ has finite support, so its pushforward by $q$ cannot vanish unless it is zero. Hence $S$ already has rational singularities.

## The canonical correction is effective

Adjunction gives $\omega_E\simeq\mathcal O_E(E)$. Since $E$ is Gorenstein, normalization duality and pullback to $T$ give an equality

$$
(\nu\sigma)^*K_E=K_T+\Gamma,
\tag{6}
$$

where $\Gamma$ is an integral divisor. Its nonexceptional part is the strict transform of the effective conductor divisor. Every component of $\Gamma$ is vertical, because $E$ is normal along the general ruling fibre.

The coefficients on the $\sigma$-exceptional curves are nonnegative as well. To see this without assuming that $S$ is Gorenstein, write $\Gamma=\Gamma_0+\sum_i a_i C_i$, with $\Gamma_0$ the conductor strict transform. Every exceptional $C_i$ is rational and satisfies $C_i^2\le-2$ by minimality. Thus

$$
K_TC_i=-2-C_i^2\ge0,\qquad \Gamma_0C_i\ge0.
$$

Intersecting (6) with $C_i$ gives

$$
\sum_j a_j C_jC_i=-K_TC_i-\Gamma_0C_i\le0.
$$

The exceptional intersection matrix is negative definite with nonnegative off-diagonal entries, and its inverse has nonpositive entries. Consequently every $a_i\ge0$. This is the same elementary effectivity argument used for arbitrary Cartier surfaces in [the anti-divisor calculation](anti-divisor-conductor-genus-bound.md#effective-adjunction-on-a-minimal-resolution).

Therefore

$$
\Gamma\ge0.
\tag{7}
$$

## Negativity forces a whole fibre

Set $L=-(\nu\sigma)^*K_E$. If a vertical curve $C\subset T$ is not $\sigma$-exceptional, then

$$
LC\in\mathbf Z_{>0},
\tag{8}
$$

because it maps to a nonzero contracted curve on $X$ and $-E$ is relatively ample. If $C$ is exceptional for $\sigma$, then $LC=0$.

Consider a reducible fibre and write an irreducible component as $C^2=-n$. For a nonexceptional component, $n\ge1$; for an exceptional component, $n\ge2$. Adjunction and (6) yield

$$
\Gamma C=-LC-K_TC=2-n-LC\le0.
\tag{9}
$$

Write the whole fibre as $F_b=\sum_i r_i C_i$, with $r_i>0$. Since $\Gamma$ is vertical,

$$
0=\Gamma F_b=\sum_i r_i\Gamma C_i.
$$

Every summand is nonpositive, so every $\Gamma C_i$ is zero. If the fibre is irreducible, it is a reduced smooth rational curve with self-intersection zero, and $\Gamma F_b=0$ gives the same conclusion directly.

The kernel of a connected fibre intersection matrix is spanned by the full fibre. Hence the part of $\Gamma$ over $b$ is $m_bF_b$ for some $m_b\ge0$. Its coefficients are integral and the $r_i$ have greatest common divisor one, so $m_b$ is an integer. Thus

$$
\boxed{\Gamma=h^*A,\qquad A=\sum_bm_b b\ge0.}
\tag{10}
$$

For a $\sigma$-exceptional curve, equality in (9) now gives $C_i^2=-2$. Pushing (6) down to $S$ shows

$$
K_S=\nu^*K_E-q^*A.
\tag{11}
$$

The right side is Cartier. Moreover, (6) and (10) give $K_T=\sigma^*K_S$. Thus $S$ is rational and Gorenstein with crepant minimal resolution, hence Du Val. Formula (1) follows, and finite duality identifies the actual conductor ideal on $S$ with $\mathcal O_S(-q^*A)$; there is no additional point-supported correction.

Finally, $-K_S$ is $q$-ample: it differs from the relatively ample $-\nu^*K_E$ by a pullback from the base. The normal Gorenstein surface $S$ is flat over the smooth curve $\widetilde B$, and its fibres have arithmetic genus zero and anticanonical degree two. The relative anticanonical system embeds it as a plane conic bundle. This also follows from the standard rational Gorenstein conic argument, for example [Liu–Zhuang, Lemma 16](https://link.springer.com/article/10.1007/s00209-017-1941-9).

## Pushforward of the conductor

Relative vanishing for $\mathcal O_X(-E)$, together with

$$
0\longrightarrow\mathcal O_X(-E)\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_E\longrightarrow0,
$$

gives

$$
p_*\mathcal O_E=\mathcal O_B,
\qquad R^1p_*\mathcal O_E=0,
\qquad p=f|_E.
\tag{12}
$$

Here $f_*\mathcal O_X(-E)=I_B$: a regular function on the normal target has positive divisorial valuation along $E$ exactly when it vanishes at the generic point of its reduced centre. The higher direct images vanish by relative Kawamata–Viehweg vanishing; the relevant divisors are relatively nef and big for the birational map.

Let $\mathcal I$ be the conductor ideal on $E$. Because $S$ and $E$ are both Gorenstein, (1) identifies

$$
\mathcal I=\nu_*\mathcal O_S(-q^*A)
\quad\text{as a subsheaf of }\mathcal O_E.
$$

Projection formula and $q_*\mathcal O_S=\mathcal O_{\widetilde B}$ give

$$
J:=p_*\mathcal I
=\beta_*\mathcal O_{\widetilde B}(-A)
\subseteq\mathcal O_B.
\tag{13}
$$

Since $J$ is an ideal of the normalization algebra contained in $\mathcal O_B$, it is contained in the largest such ideal, $\mathfrak c_B$. Taking colengths inside $\beta_*\mathcal O_{\widetilde B}$ proves (2). This holds point by point after summing the coefficients $m_b$ over the branches of a fixed centre point.

The integer $M$ is the surface-conductor degree on the normalized centre. It is not in general the curve-conductor colength $c_B$. In [the Brown–Wemyss germ](ce6-singular-centre-conductor-charge.md), these numbers are respectively $4$ and $3$.

## Numerical formula

The ruled surface calculation and crepancy give

$$
K_S^2=K_T^2=8(1-g)-\Delta.
$$

Different fibres are disjoint, $(q^*A)^2=0$, and $K_SF=-2$. Squaring (1) therefore gives

$$
E^3=(\nu^*K_E)^2=8(1-g)-\Delta-4M.
$$

Equation (12) gives

$$
\chi(\mathcal O_E)=\chi(\mathcal O_B)=1-g-\delta.
\tag{14}
$$

Adjunction and threefold Riemann–Roch give

$$
2E^3+c_2(X)E=12\chi(\mathcal O_E),
$$

which proves the second formula in (3). In particular,

$$
E^3-8\chi(\mathcal O_E)
=-(\Delta+4M-8\delta),
\qquad
E^3+2c_2(X)E=3(\Delta+4M-8\delta).
\tag{15}
$$

These identities prove (4). For the exact Brown–Wemyss germ, $(\Delta_b,M_b,\delta_b)=(1,4,2)$, so its corrections are $-17$ in $E^3$ and $+10$ in $c_2(X)E$, recovering the separate chart calculation.

## The Gorenstein and type-two centre

For a reduced Gorenstein curve singularity, conductor duality gives

$$
\operatorname{length}(\mathcal O_B/\mathfrak c_B)=\delta,
\qquad c_B=2\delta.
\tag{16}
$$

Consequently (2) proves $M\ge2\delta$ whenever all singular points of $B$ are Gorenstein. This includes every locally planar centre, without assuming that the centre is smooth. Both conclusions in (4) follow.

More generally, the classical conductor-length inequality is

$$
\delta_b\le t_b\operatorname{length}(\mathcal O_{B,b}/\mathfrak c_{B,b})
=t_b(c_b-\delta_b),
\tag{17}
$$

where $t_b$ is the Cohen–Macaulay type. This is the inequality studied by Delfino, *Journal of Algebra* 169 (1994), 332–342; it is stated in the required generality in [Moscariello–Sammartano, §3, equation (3)](https://re.public.polimi.it/retrieve/e0c31c0f-b141-4599-e053-1705fe0aef77/On%20a%20conjecture%20of%20Wilf%20about%20the%20Frobenius%20number.pdf#page=6). All the local rings here are one-dimensional reduced excellent Cohen–Macaulay rings with finite normalization.

If $t_b\le2$, then $c_b\ge\tfrac32\delta_b$. Summing and using (2) gives $4M\ge6\delta$, proving the Chern floor in (4). This does not prove $M\ge2\delta$. The gap matters: the Chern floor by itself does not control arbitrarily negative cubes.

For a fixed polarized threefold $(X,H)$, the stronger inequality in (4) does supply the missing linear estimate. The slice of the pseudoeffective cone cut out by $H^2D=1$ is compact, so there is a constant $C_{X,H}$ with

$$
|c_2(X)D|\le C_{X,H}H^2D\qquad(D\text{ pseudoeffective}).
$$

Thus every exceptional divisor satisfying $\Delta+4M\ge8\delta$ satisfies

$$
\boxed{(-E^3)_+\le2C_{X,H}H^2E.}
\tag{18}
$$

No strict positivity of $c_2$ on the nef cone is needed for this implication. The constant depends on the fixed polarized threefold; it is not a uniform bound across all Calabi–Yau threefolds.

## Why conductor duality does not finish the general case

Let $T_c=V(\mathcal I)\subset E$ be the conductor subscheme and $Q=\nu_*\mathcal O_S/\mathcal O_E$. The normalization and conductor-square sequences give

$$
\chi(Q)=\delta,
\qquad \chi(\mathcal O_D)=M,
\qquad \chi(\mathcal O_{T_c})=M-\delta.
\tag{19}
$$

Duality identifies two different sheaves:

$$
Q\otimes\omega_E\simeq\omega_{T_c},
\qquad
\omega_E/\nu_*\omega_S\simeq\mathcal O_{T_c}\otimes\omega_E.
\tag{20}
$$

Replacing one of these quotients by the other would incorrectly give $M=2\delta$. The actual identities (20), after taking Euler characteristics, recover (19) and the degree contribution of $\omega_E$; they do not force that equality or an inequality in the required direction.

In fact $R^1p_*\mathcal I=0$ as well, since $R^1q_*\mathcal O_S=0$. Thus $H^1(T_c,\mathcal O_{T_c})=0$ and $H^1(E,Q)=0$. With $L=\omega_E^{-1}|_{T_c}$, the unresolved stronger condition $M\ge2\delta$ can be written as

$$
h^0(\mathcal O_{T_c})\ge h^0(\omega_{T_c}\otimes L).
\tag{21}
$$

Here $L$ is ample on the conductor curves and has degree $M$ on their scheme-theoretic cycle. General duality alone does not compare the two spaces in (21).

## A quadratic curve cover does not supply the missing inequality

One possible route is to cut $E$ by an anticanonical section and use the resulting Gorenstein double cover of $B$. Even the additional conditions that the covering curve is planar and that the base ring is saturated in the covering ring do not imply the desired factor-two delta inequality.

Consider the complete curve rings

$$
\mathcal A=\mathbf C[[t^3,t^4+t^5]]\subset\mathbf C[[t]],
\qquad
\mathcal R=\mathcal A\cap\mathbf C[[t^2]].
\tag{22}
$$

The first ring is planar and Gorenstein. With $x=t^3$ and $y=t^4+t^5$, its equation is

$$
y^3-3x^3y-x^4-x^5=0.
$$

It has the semigroup $\langle3,4\rangle$, delta invariant three, and conductor $t^6\mathbf C[[t]]$. Modulo this conductor its vector space is spanned by $1,t^3,t^4+t^5$. The only even series in this span are constants. Therefore, putting $s=t^2$,

$$
\mathcal R
=\mathbf C+s^3\mathbf C[[s]]
=\mathbf C[[s^3,s^4,s^5]],
\qquad \delta(\mathcal R)=2.
\tag{23}
$$

The inclusion $\mathcal R\subset\mathcal A$ is finite and has degree two on fraction fields. It is saturated, and $\mathcal A/\mathcal R$ is torsion-free over $\mathcal R$: if a nonzero element of $\mathcal R$ multiplies $a\in\mathcal A$ into $\mathcal R$, then $a\in\operatorname{Frac}(\mathcal R)$, hence $a\in\mathcal R$ by (22). Nevertheless,

$$
\boxed{\delta(\mathcal A)=3<2\delta(\mathcal R)=4.}
\tag{24}
$$

The field involution $t\mapsto-t$ does not preserve $\mathcal A$: the class of $t^4-t^5$ is absent from the displayed quotient modulo $t^6$. Thus a regular deck involution cannot be assumed in this argument either.

This is an abstract curve-cover obstruction, not a Calabi–Yau contraction or a proposed exceptional surface. It shows that the missing estimate must use further information about the conic surface and its embedding in the smooth threefold, or a compensating singular-conic charge $\Delta$.

## Remaining scope

The full-fibre normalization theorem applies to every primitive generic-$A_1$ endpoint with vertical nonnormality. It does not assume an ordinary blowup, a smooth centre, an irreducible special fibre, or a complete analytic classification.

The separate [cDV centre-type theorem](cdv-centre-type-two.md) now makes the type-two hypothesis automatic and closes the vertical Chern-floor question. The remaining unrestricted issue in this scope is a uniform margin $\Delta+4M\ge(6+\varepsilon)\delta$ with $\varepsilon>0$, or another proof of linear negative-cube growth. Gorenstein centre germs and the exact Brown–Wemyss germ satisfy the stronger threshold eight; the [reduced-conductor theorem](smooth-primitive-conductor-constraint.md) supplies threshold $15/2$ in its stated class. No such margin is proved for every nonreduced conductor over a non-Gorenstein centre.
