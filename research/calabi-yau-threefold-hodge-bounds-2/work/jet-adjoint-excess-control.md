# Deleting jet points to remove the quartic nonruled image

Date: 2026-10-28. Starting state: `609cf17`. Status: new operation on the actual jet configuration, with a complete numerical and field argument below, pending separate mathematical review. It excludes a quartic nonruled canonical image for the newly chosen pencil. It does not improve the adjoint-loss bound for the original pencil, exclude the cubic branch, or prove the unrestricted Hodge bound.

## Result

Use the hypotheses and notation of [jet-adjoint-section-field.md](jet-adjoint-section-field.md). Thus $H$ is the actual nef-big minimum positive integral movable-volume selector, $V=H^3$, $c=c_2(X)H\ge0$, and the smooth flop class has no nontrivial fibration. Exclude the inherited Hodge-sum-$42$ alternative. Put

$$
m=\lfloor V^{1/4}\rfloor\ge27,
\qquad D_m=m(m+1)(m+2),
\qquad N_0=\left\lfloor\frac{V-186}{D_m}\right\rfloor.
\tag{1}
$$

Start with the actual very general $N_0$-point tuple used by that construction, and **delete twenty-one of its points**. Write $Q$ for the remaining tuple and

$$
N=N_0-21,
\qquad R_0=V-ND_m.
\tag{2}
$$

Form the full surviving-jet space and its full base ideal,

$$
U=H^0(X,H\otimes I_Q^m),
\qquad
\mathfrak b=\operatorname{im}(U\otimes H^{-1}\to\mathcal O_X),
\qquad
A=H^0(X,H\otimes\mathcal J(\mathfrak b)).
\tag{3}
$$

Choose a general pencil in this actual $U$, and let $S$ be its resolved geometric generic surface. Put $p=p_g(S)$ and $v=\operatorname{vol}(K_S)$.

**Theorem.** This operation gives

$$
\boxed{
0<v<29V^{3/4},
\qquad
v<8p-16.
}
\tag{4}
$$

The complete canonical map of $S$ is generically finite. Its degree $d_{\rm new}$ satisfies

$$
\boxed{
d_{\rm new}\le7;
\qquad
\text{if its geometric image is nonruled, then }d_{\rm new}\le3.
}
\tag{5}
$$

In particular, the newly chosen pencil cannot have a quartic properly elliptic canonical image. This uses the full multiplier ideal in (3); no equality with the prescribed point ideal is asserted.

There is also an actual field comparison. If $R_{\rm old}\subset F=\mathbf C(X)$ is the canonical field obtained from the original $N_0$ points and $R_{\rm new}$ is the one obtained from (3), then

$$
\boxed{
R_{\rm old}\subseteq R_{\rm new}\subseteq F,
\qquad
d_{\rm new}\mid d_{\rm old}.
}
\tag{6}
$$

For an existing quartic field, the outcome is therefore either a degree drop to one or two, or equality of the two target fields with a geometrically ruled generic canonical image over the new pencil parameter. The assertion concerns a newly chosen general pencil, rather than the old pencil viewed as a special member of a larger system.

## Positivity survives deletion

For $m\ge27$, the inherited point construction proves that on the blowup of the full tuple,

$$
a_0^*H-m\sum_{i=1}^{N_0}E_i
$$

is nef and big. The exact established input is the [defect-bound calculation in jet-adjoint-section-field.md](jet-adjoint-section-field.md#the-defect-bound), using the published multipoint Seshadri theorem recorded there. No new assertion about maximal multipoint Seshadri constants is used.

Nefness persists after deleting points. For every curve on $X$, the sum of its multiplicities over the remaining points is at most its sum over the full tuple. The degree inequality for the full tuple therefore gives the one for the subset. On the remaining-point blowup $a:X_Q\to X$,

$$
P_m=a^*H-m\sum_{i=1}^N E_i
\tag{7}
$$

is nef, and $P_m^3=V-Nm^3>0$. Thus it is big. The weaker class $P_{m-2}$ used in the canonical-volume comparison is nef as well.

The tuple can be chosen very generally for all its relevant subsets at once: there are finitely many subsets of the specified cardinality, and each projection from the configuration space is dominant. Deletion does not replace the actual points by an unrelated abstract polarization.

The elementary bounds on the original point count are

$$
m-3\le N_0\le m+1.
\tag{8}
$$

The lower bound follows from $(m-3)D_m=m^4-7m^2-6m\le V-186$. For the upper bound, $(m+2)D_m>(m+1)^4>V$. Consequently

$$
\boxed{m-24\le N\le m-20,\qquad N\ge3.}
\tag{9}
$$

If $R_{\rm old,0}=V-N_0D_m$, then $186\le R_{\rm old,0}<186+D_m$. Hence

$$
\boxed{
186+21D_m\le R_0<186+22D_m.
}
\tag{10}
$$

The larger residual term in (10) is the section reserve created by the operation.

## The full adjoint loss remains present

The inherited adjoint-section lemma applies to (3). Its general member is integral, and the minimum-selector argument gives the pencil connected generic fibre and integral movable trace $H$. The new jet system contains the old one, so its image still has dimension three outside the already separated bounded alternative.

Define its actual loss by

$$
\delta_{\rm adj}
=h^0(X,H\otimes I_Q^{m-2})-\dim A.
$$

The inclusion of the full base ideal into its multiplier ideal and the first point-blowup valuation give exactly the same established bound

$$
\boxed{0\le\delta_{\rm adj}\le Nm^2.}
\tag{11}
$$

Nothing here removes old base curves, assumes ordinary tangent cones, or drops conductor corrections. Nefness and bigness of (7), together with $K_{X_Q}=2\sum E_i$, give the same vanishing for the $(m-2)$-jet space as before. Thus the actual geometric genus is

$$
\boxed{
p=\frac{R_0}{6}+\frac c{12}+Nm^2-1-\delta_{\rm adj}
\ge\frac{R_0}{6}+\frac c{12}-1.
}
\tag{12}
$$

The normalization-safe canonical-volume comparison also remains valid:

$$
\boxed{
v\le V-mN(m-2)^2
=R_0+N(7m^2-2m).
}
\tag{13}
$$

Both statements use the full system at the new point count. They are not claims about the geometric genus or volume of the old pencil.

## The quartic inequality becomes impossible

Combining (12)–(13) gives

$$
8p-16-v
\ge\frac{R_0-N(21m^2-6m)+2c-72}{3}.
\tag{14}
$$

Using (9)–(10),

$$
\begin{aligned}
R_0-N(21m^2-6m)-72
&\ge186+21m(m+1)(m+2)\\
&\hspace{1em}-(m-20)(21m^2-6m)-72\\
&=489m^2-78m+114>0.
\end{aligned}
\tag{15}
$$

Since $c\ge0$, equations (14)–(15) prove $v<8p-16$ even at the largest loss allowed by (11).

Equivalently, if $u$ is the hyperplane square of a hypothetical degree-four canonical image and $\eta=u-2p+4$, then $4u\le v$ gives

$$
\boxed{
\eta\le\frac v4-2p+4
\le-\frac{489m^2-78m+114+2c}{12}<0.
}
\tag{16}
$$

A nonruled image has $u\ge2p-4$, so it requires $\eta\ge0$; the properly elliptic sector's stronger positive-excess requirement is also impossible. The mechanism is the larger actual section reserve, not a smaller value of $\delta_{\rm adj}$ for a fixed configuration.

The canonical-image degree estimates used here are the inherited Beauville inequalities from [the exact global canonical-field calculation](jet-adjoint-section-field.md#the-exact-global-canonical-field):

$$
d_{\rm new}(p-2)\le v,
\qquad
d_{\rm new}(2p-4)\le v
\quad\text{when the image is nonruled}.
$$

Together with $v<8(p-2)$ and $p>2$, they prove (5).

For the volume estimate, (9), (10), and (13) give

$$
\begin{aligned}
v
&<186+22D_m+(m-20)(7m^2-2m)\\
&=29m^3-76m^2+84m+186\\
&<29m^3\le29V^{3/4}.
\end{aligned}
$$

Positivity of $v$ is the inherited general-type conclusion for the actual connected pencil with big trace $H$. This proves (4).

## Monotonicity produces an actual field inclusion

The deleted points impose additional conditions in the old construction, so

$$
U_{\rm old}\subseteq U_{\rm new},
\qquad
\mathfrak b_{\rm old}\subseteq\mathfrak b_{\rm new}.
$$

Multiplier ideals are monotone with this inclusion. This follows directly from their valuation inequalities: the smaller ideal has at least as large an order at every valuation, hence imposes at least as strong a multiplier-ideal condition. Therefore

$$
\mathcal J(\mathfrak b_{\rm old})
\subseteq\mathcal J(\mathfrak b_{\rm new}),
\qquad A_{\rm old}\subseteq A_{\rm new}.
\tag{17}
$$

Choose any nonzero $a_0\in A_{\rm old}$. The actual global canonical fields are generated inside the same $F=\mathbf C(X)$ by the ratios $a/a_0$ for the respective adjoint spaces. Equation (17) proves $R_{\rm old}\subseteq R_{\rm new}$, and the tower formula proves (6).

For $d_{\rm old}=4$, the new degree is $1,2$, or $4$. In the last case the two fields are equal, and (5) forces the geometric generic canonical image for the new pencil to be ruled. For $d_{\rm old}=8$ or $9$, (5)–(6) force a degree drop to a divisor at most $4$ or $3$, respectively. These conclusions concern actual inclusions of function fields; they do not assume an independent quotient construction.

## Scope and remaining branch

Deleting twenty-one points raises the constant in the sublinear volume bound from the earlier value to $29$, while preserving its $V^{3/4}$ growth and eliminating the quartic nonruled alternative for the newly selected pencil. No adjoint-ideal equality or uniform generation of $P_m$ was needed.

The operation does not make the existing worst-case estimate (11) smaller. For the original maximal-point-count pencil, large adjoint loss can still occur within the recorded bounds. The cubic nonruled branch also remains: the present comparison approaches the ratio six as the reserved section space grows, whereas excluding canonical degree three by the nonruled-image inequality would require a strict improvement past that ratio. Its fixed divisor remains subject to [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md).

The movable trace on $X$ is still $H$, and a degree drop or a ruled generic target does not itself control the normalization's source extraction. Thus (4)–(6) are new selection and field operations, not a universal Hodge bound or a strict decrease of the integral movable volume.
