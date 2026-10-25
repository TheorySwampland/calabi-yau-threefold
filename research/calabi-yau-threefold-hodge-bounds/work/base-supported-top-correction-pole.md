# The pole of a base-supported top correction

Date: 2026-10-25. Status: a new explicit gluing criterion and limitation, pending separate mathematical review. The quadratic coefficient space used to normalize the degree-nine Artin obstruction is independent of the quadratic parameter. Nevertheless, a nonzero residual top value forces a genuine pole in the correction class. The pole cannot be removed by its symmetric-cubic ambiguity. The fixed coefficient space alone therefore does not supply a regular global correction.

## A fixed quadratic coefficient space

Fix three general linear parameters, their finite intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$, and the restriction spaces $F_j\subseteq H^0(Z,jA)$. Write $J_B=I_{B/Z}$, and let $C\simeq H^0(B,3A)$ be the primitive cubic space. Choose its cubic lifts $z_i\in F_3$ once, before varying the quadratic parameter. Put

$$
W_B=H^0\bigl(Z,\operatorname{Ann}J_B\otimes\mathcal O_Z(2A)\bigr).
\tag{1}
$$

This is a fixed vector space of dimension $\beta=\operatorname{length}B$, supported on $Z_{\mathrm{base}}$. It lies in $F_2$: every $x\in F_1$ belongs to $J_B$, so $xW_B=0$, and the trace identity $F_2=F_1^\perp$ applies. The dimension follows from Gorenstein duality on the local components of $Z$.

For every quadratic parameter $\eta\in F_2$ invertible on all of $Z$, the accepted [annihilator representative identification](indecomposable-annihilator-top-tangent-vanishing.md#the-geometric-condition-that-remains) gives

$$
W_B\xrightarrow{\sim}U_\eta=(\operatorname{ann}_{Q_\eta}(Q_\eta)_1)_2,
\qquad Q_\eta=R/(s_1,s_2,s_3,\eta).
\tag{2}
$$

No square-zero condition on $J_B$ is needed for this identification. Multiplication by an invertible $\eta$ preserves the annihilator ideal, so the representative space (1) itself does not vary with $\eta$.

Let $\operatorname{Tr}_Z:H^0(Z,3A)\to\mathbf C$ be the complete-intersection trace. The perfect pairing with the primitive cubic space is

$$
D_\eta:W_B\xrightarrow{\sim}C^*,
\qquad D_\eta(q)(z_i)=\operatorname{Tr}_Z(z_iq/\eta).
\tag{3}
$$

Because $q$ is base-supported, (3) only uses the restriction of $\eta$ to the base. It remains defined and invertible whenever $\eta$ is a unit on $Z_{\mathrm{base}}$, even if $\eta$ vanishes at residual points and is no longer an Artin parameter.

Fix one everywhere invertible $\eta_*$. Multiplication by a regular function on the base preserves $W_B$. Hence

$$
\boxed{
D_\eta=D_{\eta_*}\circ m_{\eta_*/\eta},
\qquad
D_\eta^{-1}=m_{\eta/\eta_*}\circ D_{\eta_*}^{-1}.
}
\tag{4}
$$

In particular, the inverse pairing varies linearly with the base restriction of $\eta$. Both maps are regular and invertible near a parameter which is a unit on the base but has a residual zero.

## The correction as a rational function of the parameter

Consider an actual homogeneous map $h:N_R\to R$ of degree minus four which is zero on all syzygies through degree eight. Fix representatives for its degree-nine minimal syzygies. The canonical top-strand identification uses only the pure cubic coefficients: projecting a degree-nine syzygy to the cubic coefficients of its sextic equations gives the kernel of $C\otimes\operatorname{Sym}^2C\to\operatorname{Sym}^3C$. Lower equations contain a linear or quadratic variable and contribute no pure cubic triple. The established top-strand count and its spanning representatives identify this kernel with the minimal strand. Consequently the identification is unchanged when the quadratic parameter is eliminated. Differences between the corresponding representatives are lower syzygies, on which $h$ is zero.

Thus, after the fixed linear reduction, its top values can be written as fixed sections

$$
w_{ijk}\in H^0(Z,5A),\qquad
w_{ijk}=-w_{jik},\qquad
w_{ijk}+w_{jki}+w_{kij}=0.
\tag{5}
$$

Their reduced socle values are

$$
a_{ijk}(\eta)=\operatorname{Tr}_Z(w_{ijk}/\eta).
\tag{6}
$$

Use the [explicit top correction](weight-four-top-syzygy-normalization.md#the-artin-correction). Its Young-tensor splitting is

$$
b_{i;jk}(\eta)
=\frac{a_{ijk}(\eta)+a_{ikj}(\eta)}3,
\qquad
q_{jk}(\eta)=D_\eta^{-1}\bigl((b_{i;jk}(\eta))_i\bigr)\in W_B.
\tag{7}
$$

These are the values of the sextic equation cochain. For every everywhere invertible $\eta$, it removes the reduced top values while preserving all reduced values through degree eight. Formula (7) is generally rational, despite its fixed target space $W_B$ and the regular inverse in (4).

## A residual pole is intrinsic modulo the cubic ambiguity

Fix $p\in\Gamma$. By the [residual hyperplane separation](weight-four-top-syzygy-normalization.md#a-residual-pole-detects-a-fixed-quartic-value), choose $\eta_0\in F_2$ vanishing at $p$ and nonvanishing at every other closed point of $Z$. In particular it is a unit on the entire nonreduced base. Choose $\eta_1(p)\ne0$ and put $\eta(t)=\eta_0+t\eta_1$.

Every contribution to (6) except that at $p$ is regular at $t=0$. In fixed local trivializations, the residue is

$$
\operatorname{Res}_{t=0}a_{ijk}(\eta(t))
=\frac{\tau_p}{\eta_1(p)}w_{ijk}(p),
\qquad \tau_p\ne0.
\tag{8}
$$

The fixed Young splitting in (7) is injective, and $D_{\eta_0}^{-1}$ is invertible. Consequently the displayed correction is regular at $t=0$ if and only if every $w_{ijk}(p)$ is zero.

This criterion does not depend on choosing that splitting. Let

$$
\mathcal E=W_B\otimes\operatorname{Sym}^2C^*,\qquad
\mathcal K_\eta=(D_\eta^{-1}\otimes1)(\operatorname{Sym}^3C^*)\subseteq\mathcal E.
$$

Near $\eta_0$, these kernels form a regular subbundle of the constant coefficient space. The tensor exact sequence identifies its quotient with the fixed top dual space:

$$
\boxed{
\mathcal E/\mathcal K_\eta\xrightarrow{\sim}G_9^*,
\qquad
[q]\longmapsto\operatorname{Alt}((D_\eta\otimes1)q).
}
\tag{9}
$$

The correction class corresponds exactly to $a(\eta)$. Since the isomorphism (9) is regular at $\eta_0$, its nonzero residue (8) cannot be removed by adding an arbitrary symmetric-cubic kernel element. Equivalently,

$$
\boxed{
\begin{aligned}
&\text{the base-supported correction class extends regularly}\\[-2pt]
&\text{across a general parameter with its only residual zero at }p
\end{aligned}
\quad\Longleftrightarrow\quad
w_{ijk}(p)=0\text{ for every }i,j,k.
}
\tag{10}
$$

If the right side holds, the explicit correction (7) supplies a regular representative. If it fails, no regular representative can solve the alternation equation, whose right-hand side has the nonzero simple pole (8).

## What this would imply globally, and what remains missing

Suppose this correction class were known to extend regularly across every residual evaluation hyperplane for every sufficiently general linear reduction. Equation (10) would make every fixed top value vanish on the residual section. A nonzero actual section in $R_5$ has everywhere nonzero residual restriction after a general choice of the three linear parameters, by the birational degree-one map. Therefore that regularity assertion would force every actual top value to be zero. Together with the assumed lower vanishing and the first-syzygy bound of nine, it would give $h=0$.

The fixed coefficient space (1) does not prove this regularity assertion. At $\eta_0(p)=0$, the quadratic parameter vanishes on the residual $p$-component of the one-dimensional ring obtained after the three linear cuts. It is then a zero divisor; the Artin parameter quotient degenerates. Although the original map $h$ is fixed, a splitting that exists for the regular parameter quotients can have a pole along this degeneration. Equations (7)–(8) exhibit exactly that possibility.

Moreover, a general full-ring equation cochain need not restrict to a base-supported cochain. The criterion (10) concerns this specific normalization and its symmetric-cubic ambiguity; it is not an equivalence between regularity of that normalization and existence of every possible global coboundary. Lower full-ring rows may require additional corrections outside $W_B$.

The new conclusion is the explicit pole criterion (10). It isolates the remaining requirement as regularity of the correction class, rather than independence of its coefficient space. No injectivity of the degree-four constant map, bound for its kernel, or full-ring primary vanishing is proved here.
