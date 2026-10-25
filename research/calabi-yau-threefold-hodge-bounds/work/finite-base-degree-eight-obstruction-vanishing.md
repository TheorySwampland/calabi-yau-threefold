# Degree-eight obstruction vanishing from a common annihilator

Date: 2026-10-25. Status: a new full-section-ring vanishing theorem, pending separate mathematical review. The entire degree-eight constant obstruction is killed by syzygies involving a common linear annihilator of supported primitive cubics. A decomposable quadratic representative of the socle makes these syzygies span the full degree-eight space. The argument applies to every nonempty finite base in the stated range, including reduced bases and the case \(M=0\).

## Result

Retain the Calabi–Yau, birational finite-base, exact cubic quotient, and residual general-position hypotheses of [the degree-eight syzygy count](finite-base-degree-eight-syzygy-count.md). Write

$$
a=h^0(Y,A)-3,\qquad
\beta=\operatorname{length}B>0,\qquad
g=\delta_2-1,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta.
$$

Assume

$$
a\ge M+3,\qquad d=\operatorname{length}\Gamma\ge2a-1.
\tag{1}
$$

Then the full section ring satisfies

$$
\boxed{T_R^2(-m)=0\qquad(m\ge8).}
\tag{2}
$$

The new endpoint is \(m=8\); the [top-obstruction theorem](top-cone-obstruction-linear-annihilator.md) supplies \(m\ge9\). The minimal degree-eight first-syzygy space still has dimension \(g\beta^2\). Its constants do not survive the relations in the full syzygy module.

In particular, the established smooth-or-cDV finite-base branch with

$$
1\le\beta\le5,\qquad V=H^3\ge366,\qquad
0\le c_2(X)H\le2V+24
\tag{3}
$$

satisfies (1). There, [quartic detection](finite-base-quartic-tangent-detection.md) and the preceding higher tangent vanishing give

$$
\boxed{T_R^1(-m)=0\qquad(m\ge4).}
\tag{4}
$$

No lower-weight tangent nonvanishing or primary-obstruction zero is asserted.

## A supported cubic and a decomposable socle

Fix three general linear parameters, their finite intersection \(Z=Z_{\mathrm{base}}\sqcup\Gamma\), and a quadratic parameter \(\eta\) invertible on \(Z\). Put

$$
Q=R/(s_1,s_2,s_3,\eta),\qquad
F_i=\operatorname{im}(R_i\to H^0(Z,iA)).
$$

The algebra \(Q\) is Artin Gorenstein with socle degree five. Its primitive quadratic and cubic spaces have dimensions \(g\) and \(\beta\). Fix \(p\in\Gamma\), and let \(E\subset F_3\) be the trace-zero cubic sections supported on \(Z_{\mathrm{base}}\cup\{p\}\). Restriction gives a surjection \(E\to C=H^0(B,3A)\). The subspace

$$
K=\ker\!\left[
F_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A))\oplus A_p
\right]
\tag{5}
$$

has dimension at least \(a-M-1\ge2\), and annihilates every section of \(E\) already on \(Z\). It is independent of \(\eta\).

There is a primitive lift basis \(z_0,\ldots,z_{\beta-1}\) in \(E\), and a linear form \(\ell\), such that

$$
h=\ell^2z_0\ne0\quad\text{in }Q_5.
\tag{6}
$$

Here is the simultaneous-choice argument. Choose \(\ell\in F_1\) with \(\ell(p)\ne0\). Identify \(E\) with arbitrary cubic data \(u\) on \(Z_{\mathrm{base}}\), correcting its value at \(p\) to make the trace zero. The functional on \(Q_5\) is the complete-intersection trace after division by \(\eta\). Therefore

$$
\operatorname{Tr}_Q(\ell^2z(u))
=
\operatorname{Tr}_{Z_{\mathrm{base}}}
\left[
\left(\frac{\ell^2}{\eta}
-\frac{\ell(p)^2}{\eta(p)}\right)u
\right],
\tag{7}
$$

up to the fixed nonzero normalization of the socle trace. Local trivializations make this an equality of scalar trace pairings. At each base support, \(\ell\) is nilpotent and \(\eta\) is a unit. The parenthesized coefficient is a unit, being a nilpotent minus a nonzero scalar. Perfectness of the local Gorenstein trace pairing makes (7) nonzero for some \(u\).

If that section has nonzero primitive class, include it in a lift basis. If it has zero primitive class, add a suitable multiple of it to a chosen primitive lift. This gives (6), while every lift remains in \(E\) and is annihilated by the same \(K\). This argument also covers \(M=0\); it does not require a trace correction supported in \(J_B\).

## A basis for the degree-eight first syzygy

Choose primitive quadratic generators \(y_1,\ldots,y_g\). Normalize the socle trace by \(\operatorname{Tr}_Q(h)=1\), and write

$$
y_jz_i=b_{ji}h\quad\text{in }Q_5,\qquad q=\ell^2.
$$

Use the following actual polynomial relations of \(Q\):

$$
F_{ik}=z_iz_k,\qquad
G_{ji}=y_jz_i-b_{ji}qz_0.
\tag{8}
$$

The first has weight six and the second weight five. They can be included in the free relation module; redundant relations of these weights cause no issue for maps of degree minus eight. Define

$$
T_{j;i,k}
=z_k[G_{ji}]-y_j[F_{ik}]+b_{ji}q[F_{0k}].
\tag{9}
$$

These are exact polynomial syzygies of weight eight, for every \(j,i,k\).

They span the entire minimal degree-eight first-syzygy space. To see this directly, the associated degree-eight Koszul two-cycles are

$$
\kappa_{j;i,k}
=z_i[y_j]\wedge[z_k]
-b_{ji}\ell z_0[\ell]\wedge[z_k].
\tag{10}
$$

Their differential is zero in \(Q\): the first term gives \(b_{ji}h[z_k]\), and the second cancels it. Lifting the differential to the polynomial ring yields

\[
G_{ji}[z_k]-F_{ik}[y_j]+b_{ji}\ell F_{0k}[\ell],
\]

whose relation-module comparison is exactly (9).

The [dual degree-eight calculation](finite-base-degree-eight-syzygy-count.md#dual-degree-eight-koszul-cycle) says that, after subtracting the scalar boundaries, a dual homology class is freely parametrized by

$$
u_{y_j,z_k}\in U=(\operatorname{ann}_Q Q_1)_2\simeq C^*,
\qquad A_{\ell,z_k}=0.
\tag{11}
$$

Pairing it with (10) gives precisely \(\operatorname{Tr}_Q(z_i u_{y_j,z_k})\). The primitive cubic basis and \(U\) pair perfectly. Hence the \(g\beta^2\) displayed cycles pair independently with all dual coordinates, and their syzygies span the required strand.

The decomposability \(q=\ell^2\) is essential here. It puts the correction in a component \(A_{\ell,z_k}\) removed by the scalar boundary. Replacing \(q\) with an arbitrary primitive quadratic generator would not give this spanning argument.

## The common annihilator removes every constant

For any \(x\in K\), write \(R_i=xz_i\) for the quartic relations and define

$$
\begin{aligned}
U_{x;j i}&=x[G_{ji}]-y_j[R_i]+b_{ji}q[R_0],
&\deg U_{x;j i}&=6,\\
V_{x;i k}&=x[F_{ik}]-z_k[R_i],
&\deg V_{x;i k}&=7.
\end{aligned}
\tag{12}
$$

All these expressions are exact syzygies. Direct expansion gives

$$
\boxed{
xT_{j;i,k}
=z_kU_{x;j i}-y_jV_{x;i k}
+b_{ji}qV_{x;0 k}.
}
\tag{13}
$$

Let \(\theta_Q\) be a degree-minus-eight homomorphism from first syzygies modulo Koszul syzygies to \(Q\). It vanishes on the weight-six and weight-seven syzygies on the right. Its value on \(T_{j;i,k}\) is a scalar. A single nonzero \(x\in K\) therefore forces that scalar to vanish. By the spanning result, every degree-eight constant is zero.

For completeness, a possible degree-nine linear value is removed by the [top common-annihilator identity](top-cone-obstruction-linear-annihilator.md#a-common-annihilator-kills-the-top-cotangent-value). That identity makes each such value annihilated by every \(x\in K\). Residual general position permits at most one independent linear annihilator for a nonzero element of \(Q_1\), while \(\dim K\ge2\). Thus the degree-nine values vanish as well. The first-syzygy bound is nine and the relation weights are at most six, so

$$
T_Q^2(-8)=0.
\tag{14}
$$

One common nonzero linear form is enough for the degree-eight constants; the two-dimensional common annihilator is used for this final Artin degree-nine tail.

## Passage to the actual section ring

This step uses an actual full-ring class and the established constant detector. Let \(N_R\) denote first syzygies modulo Koszul syzygies. Since relations have weights at most six, a class in \(T_R^2(-8)\) has a unique representative \(\theta:N_R\to R\) of degree minus eight.

The regular-parameter calculation gives \(N_Q\simeq N_R\otimes_R Q\). Indeed, adding one regular parameter to the equation Koszul complex changes its first homology to its quotient by that parameter; the possible extra term is its annihilator on the zeroth homology, which is zero. Iterating proves the identification and shows that added mixed parameter syzygies introduce no extra constants.

Consequently \(\theta\) reduces to an actual class \(\theta_Q\), which is zero by (14). Its original degree-eight constant values are unchanged by coefficient reduction, and hence are zero. The [injective full-ring constant detector](cubic-cone-tangent-parameter-residue.md#a-constant-detector-for-the-weight-eight-obstruction) then gives \(\theta=0\). This proves the new endpoint of (2). It does not use an unrestricted injection from arbitrary full-ring obstruction groups to an Artin quotient.

Under (3), the preceding quartic primary-zero theorem gives \(\dim T_R^1(-4)\le\dim T_R^2(-8)\). The right-hand side is now zero. Together with full tangent vanishing in weights at most minus five, this proves (4).

## The lower obstruction residue

Strengthen the residual hypothesis to \(d\ge2a+1\), keeping \(a\ge M+3\). Let \(G_7=\operatorname{Tor}_2^P(R,\mathbf C)_7\). The same identity gives

$$
\boxed{
T_R^2(-7)\hookrightarrow
\operatorname{Hom}_{\mathbf C}(G_7,\mathbf C).
}
\tag{15}
$$

To prove this, suppose an actual degree-minus-seven syzygy map is zero on all syzygies through weight seven. Its reduced weight-eight values are linear. Equation (13) annihilates them by every \(x\in K\), so residual general position makes them zero. Each original linear value therefore lies in the three-linear-parameter span. Varying that span forces the original weight-eight values to vanish. The existing degree-nine tail theorem in weight minus seven then kills the remaining map. There are no relation-module coboundaries in weight minus seven, so this is precisely the injective constant detector (15).

There is also no independent weight-eight residue in the weight-minus-six obstruction. If an actual degree-minus-six syzygy map is zero through degree seven, equation (13) makes each of its reduced weight-eight quadratic values annihilated by the fixed \(K\). Suppose one original value \(q_R\in R_2\) is nonzero. Choose the linear parameters so that \(q_R\) is nonzero on every residual point, and fix \(0\ne x\in K\) before varying \(\eta\). The annihilator identity yields \(xq_R\in\eta F_1\) for every general quadratic parameter. The [fixed quadratic-value lemma](fixed-quadratic-value-parameter-exclusion.md) rules this out when \(d\ge2a+1\). All actual degree-eight values vanish, and the existing degree-nine tail theorem in weight minus six removes the rest.

Thus \(T_R^2(-6)\) is detected by compatible syzygy values through degree seven, modulo the corresponding restrictions of relation-module coboundaries. If those lower values agree with a coboundary, subtract it and apply the preceding argument. No arbitrary lower value tuple is claimed to extend.

Finally, (2) shortens the integration window: a weight-minus-two direction has only its obstructions at orders two and three, and a weight-minus-one direction needs a compatible jet only through order seven. A weight-minus-three direction still has its primary quadratic obstruction in \(T_R^2(-6)\). The present theorem does not supply a nonzero zero of that primary quadratic.
