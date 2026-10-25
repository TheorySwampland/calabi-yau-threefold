# Detection of a quartic tangent by its constant value

Date: 2026-10-23. Status: new full-section-ring deduction, pending separate mathematical review. A finite base with bounded parameter multiplicity allows quartic constants to detect every weight-minus-four tangent. The proof first removes the quintic linear values and then varies the quadratic parameter to remove the sextic quadratic values. It uses actual conormal maps throughout.

## Result

Use the Calabi–Yau, birational finite-base, and residual general-position setting of [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md). Write

$$
r=h^0(Y,A),\qquad a=r-3,\qquad
\beta=\operatorname{length}B>0,\qquad
M=\sum_{p\in B}e(I_p)-\beta.
$$

Suppose the residual section $\Gamma$ has length $d$ and

$$
a\ge M+3,\qquad d\ge2a+1.
\tag{1}
$$

Let $R=P/I$ be a minimal weighted polynomial presentation. Its generator weights are at most three and its relation weights at most six. There are no ambient derivations in weight minus four. Thus restriction to the quartic equations defines a constant-value map

$$
c_4:T_R^1(-4)\longrightarrow
\operatorname{Hom}_{\mathbf C}((I/P_+I)_4,\mathbf C).
$$

Then

$$
\boxed{c_4\text{ is injective}.}
\tag{2}
$$

For the canonical ample model of a smooth strict Calabi–Yau threefold, (1) follows from

$$
1\le\beta\le5,\qquad V=H^3\ge366,\qquad
0\le c=c_2(X)H\le2V+24,
\tag{3}
$$

provided every base point is smooth or cDV. Combining (2) with [the quartic constant obstruction](quartic-cone-constant-obstruction.md) gives

$$
\boxed{
\kappa_2^{-1}(0)=\{0\}\subset T_R^1(-4),\qquad
\dim T_R^1(-4)\le\dim T_R^2(-8).
}
\tag{4}
$$

Thus every nonzero weight-minus-four tangent is already obstructed at second order in this range. The statement does not say that its tangent space is zero.

## Removing the quintic values

The argument is also recorded separately in [cubic-annihilator quintic vanishing](cubic-annihilator-quintic-tangent-vanishing.md), with its socle normalization and dual Koszul spanning step.

Take an actual $\varphi\in\ker c_4$. It is zero on every relation of weight at most four. Choose general linear parameters $S=\langle s_1,s_2,s_3\rangle$, write their intersection as $Z=Z_{\mathrm{base}}\sqcup\Gamma$, choose a quadratic parameter $\eta$ invertible on $Z$, and set $Q=R/(S,\eta)$. The induced flat deformation of $Q$ gives a degree-minus-four conormal map $\psi$ zero on all relations of weight at most four.

Fix one point $p\in\Gamma$. Let $E$ be the space of trace-zero cubic sections supported on

$$
T=Z_{\mathrm{base}}\sqcup\{p\}.
$$

The value at $p$ can correct any trace, so $E$ surjects onto the primitive cubic space $C=H^0(B,3A)$. Multiplication by every $z\in E$ factors through the restrictions of linear sections to $J_B(A)$ and to $A_p$. Therefore its rank from $Q_1$ to $Q_4$ is at most $M+1$, and

$$
\dim(\operatorname{ann}_{Q_1}z)\ge a-M-1\ge2.
\tag{5}
$$

By the linear-annihilator estimate in the preceding multiplicity note, a nonzero element of $Q_1$ has at most one independent annihilator in $Q_1$. If $y\in Q_2$ and $yz=0$ in $Q_5$, then

$$
x\,\psi(yz)=\psi(y(xz))=0
\quad(x\in\operatorname{ann}_{Q_1}z),
$$

because $xz$ is a quartic relation. Hence $\psi(yz)=0$.

Choose a linear space of primitive lifts inside $E$. Choose $y_0,z_0$ with $y_0z_0=s$, a nonzero socle generator, and write $h=y_0z_0$ as a polynomial representative. For $y\in Q_2$ and a chosen lift $z$, consider

$$
G(y,z)=yz-\langle y,z\rangle h.
\tag{6}
$$

For fixed $z$, its tangent value is zero on the kernel of the functional $\langle-,z\rangle$, so equals $\langle y,z\rangle\ell_z$. Bilinearity and independence of the pairing functionals make the $\ell_z$ equal; normalization at $(y_0,z_0)$ makes them zero. Thus $\psi$ vanishes on all relations (6).

These relations span the full minimal quintic space once some chosen lift has $Q_1z\ne0$. Indeed the dual quintic Koszul cycles, after removing the scalar Euler boundary, have $b_x=0$, $b_y\in(\operatorname{ann}Q_1)_2$, and $b_z\in(\operatorname{ann}Q_1)_3$. A cycle annihilating every (6) would satisfy $b_z=\lambda z$ for all chosen lifts. One lift with $Q_1z\ne0$ forces $\lambda=0$, and the perfect primitive pairings then make the entire cycle zero.

Such a lift exists. Choose $x\in F_1$ nonzero at $p$. The function $x^2/\eta$ is nilpotent on $Z_{\mathrm{base}}$ and nonzero at $p$, hence is not constant on $T$. Perfect Gorenstein trace pairing shows that it is nonzero on some trace-zero cubic section in $E$. That section has $Q_1z\ne0$. If its primitive class is zero, add it to one chosen primitive lift; this preserves (5) and produces a suitable lift basis.

Consequently all induced quintic linear values vanish. The actual values in $R_1$ therefore lie in $S$ for every general parameter triple. Their intersection is zero. Thus $\varphi$ is zero on every relation of weight at most five.

## A multiplier independent of the quadratic parameter

Suppose some actual sextic relation has nonzero value $q\in R_2$. Choose $S$ generally so that $q$ is nonzero at every point of $\Gamma$: the general complementary linear section of the birational image avoids the image of the divisor of $q$ outside the base. Keep this $S$ fixed.

Again choose $p\in\Gamma$, and now fix a nonzero element

$$
x\in K_S:=
\ker\!\left[F_1\longrightarrow H^0(J_B(A))\oplus A_p\right].
\tag{7}
$$

Its dimension is at least $a-M-1\ge2$. Both $K_S$ and this choice of $x$ are independent of $\eta$. All primitive cubics have trace-zero lifts supported on $T$, also chosen independently of $\eta$. For each such lift $z$, the product $xz$ is zero already on $Z$, before quotienting by $\eta$.

The identity $x(zw)=w(xz)$ and the vanishing of the quartic values imply that $x$ annihilates every induced sextic value in $Q_2$. The canonical identification of the minimal sextic space with $\operatorname{Sym}^2C$ identifies these with the reductions of the actual sextic values: parameter equations add only weights one and two, and lower relation values are now zero. Consequently the fixed actual $q$ satisfies

$$
xq\in\eta F_1\quad\text{inside }F_3
\quad\text{for every general quadratic parameter }\eta.
\tag{8}
$$

This uses reduction of the actual conormal map, not a division of a relation by the linear base ideal.

The [fixed quadratic-value exclusion](fixed-quadratic-value-parameter-exclusion.md) contradicts (8). Explicitly, $q|_\Gamma$ is invertible and the zero set of $x|_\Gamma$ has size $t\le a-1$. For an invertible $\eta$, an equality $xq=\eta g$ forces $g\in F_1$ to have exactly these zeros. This $g$-space has dimension $a-t$; $\eta$ is then determined elsewhere and has only $t$ free values at the zero set. Thus the bad parameter locus has dimension at most $a$. But the image of $F_2$ on $\Gamma$ contains the weighted trace-orthogonal of $F_1$, so has dimension at least $d-a>a$. General invertible $\eta$ avoids the bad locus.

Hence every actual sextic quadratic value is zero. As all relations have weight at most six, $\varphi=0$, proving (2).

## The explicit range and the obstruction

Lech's inequality gives $M\le11\beta\le55$ and $e_B\le12\beta\le60$ at smooth or cDV base points. Under (3),

$$
r=\frac{2V+c}{12}\ge\frac V6\ge61,\qquad
d=V-e_B\ge V-60>2a.
\tag{9}
$$

The upper bound $r\le V/3+2$ verifies the second inequality directly; $V\ge366$ is more than sufficient. Thus (1) holds.

In the finite-base branch, the obstruction cutoff $T_R^2(-m)=0$ for $m\ge10$ means that a weight-minus-four primary quadratic zero integrates. The quartic cyclotomic theorem then forces its constant quartic component to vanish under the Chern ceiling. Injectivity (2) leaves only the zero vector. The dimension inequality in (4) follows from the height bound for homogeneous quadratic equations over $\mathbf C$.

Together with the weight-minus-five vanishing in the multiplicity note, this removes all unobstructed negative directions of weight at most minus four in the stated range. Weights minus one through minus three, and the general Hodge bound, remain unresolved.

## Lower-weight continuation

The [cubic residue theorem](cubic-cone-tangent-parameter-residue.md) proves that an actual weight-minus-three conormal map vanishing on equations through degree five is zero. Its quartic linear and quintic quadratic residues, modulo cubic-generator translations, remain. Independently, the [top obstruction theorem](top-cone-obstruction-linear-annihilator.md) gives $T_R^2(-9)=0$ in the stated high-volume finite-base scope. Weight three therefore has only a primary quadratic obstruction, while the present weight-four obstruction result is unchanged.

The [exact degree-eight syzygy count](finite-base-degree-eight-syzygy-count.md) gives the further bound $\dim T_R^1(-4)\le\dim T_R^2(-8)\le\beta^2(\delta_2-1)$. It is at most 225 in the additional high-Chern range and zero when $\beta=\delta_2=1$. Its residual-position and volume hypotheses remain explicit.

The subsequent [degree-eight annihilator theorem](finite-base-degree-eight-obstruction-vanishing.md) kills the entire obstruction group $T_R^2(-8)$ under this note's numerical hypotheses. Hence $T_R^1(-4)=0$ throughout the stated $V\ge366$ finite-base range, for every permitted base scheme. The earlier statement that every nonzero quartic tangent is quadratically obstructed is therefore strengthened to absence of such tangent vectors.
