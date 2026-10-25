# A reduced quadratic base permits the four-generator Serre repair

Date: 2026-10-25. Status: new structural extension, pending separate mathematical review. The quadratic-jet selection does not force a four-generator hull to have an ordinary base-free initial matrix. Nevertheless, its finite reduced exceptional-base sector admits a complete divisor repair. The actual point torsion is retained; only a fixed local correction of four must be restored.

## Result and budget scope

Retain the free-selector nonnegative budget and the full integral compatible Serre curves of the [ordinary higher-generator repair](ordinary-higher-generator-serre-repair.md#result-and-scope). Let $C=C_E$ be the larger-degree curve. Away from finitely many isolated coordinate-base points, retain Cartier containment in an integral determinant surface and invertibility of the divided plane-coordinate sheaf.

At each exceptional point suppose one hull is canonically generated with four minimal generators and the other hull is free. Let $\phi$ be its minimal $4\times2$ presentation matrix. Assume:

* Its linear initial maximal minors lie in a fixed isotropic plane for the Plücker quadric.
* Their common zero scheme on the first exceptional $\mathbf P^2$ is finite and reduced.
* The actual coordinate ideal $I_2(\phi)$ is primary to the point.

The general compatible canonical choices then admit the repair below, in either orientation of the two hulls. In particular,

$$
\boxed{c_2(X)H\le\frac74H^3+48+6\gamma.}
\tag{1}
$$

This is a conditional application of the same exact budget. The [actual quadratic-jet selection](rank-six-quadratic-jet-selection.md) supplies the isotropic condition at isolated order-two complete-base points. It does not supply reducedness of the remaining exceptional base, full integrality of the Serre curves, or the free-selector budget. A nonfree complete selector retains its separate curve correction unless that correction has independently been removed.

## The initial geometry forces the needed ordinary conditions

The [structural classification of the selected four-generator point](selected-quadratic-four-generator-boundary.md#a-finite-degeneracy-scheme-has-length-three) gives, in the finite-base case, a zero fourth row after a constant row change. The other three rows form a Hilbert–Burch matrix of three noncollinear points.

For completeness, the two ruling planes of the Plücker quadric have different interpretations. In one ruling the two-plane spanned by the columns lies in a fixed three-space; this gives the zero row. In the other it contains a fixed vector. Projection modulo that vector gives a rank-one linear matrix space. A fixed kernel forces a common linear factor in all minors, and a fixed image makes their span at most one. Both alternatives have positive-dimensional base, contrary to the hypothesis.

The three-row Hilbert–Burch resolution gives length three and no linear equation for its base scheme. Reducedness therefore makes its points noncollinear. After changing coordinates on $\mathbf P^2$ and constant row and column bases, the matrix can be written

$$
\phi_1=
\begin{pmatrix}
x&0\\
0&y\\
z&z\\
0&0
\end{pmatrix}.
\tag{2}
$$

A general column combination has its first three entries

$$
(\lambda x,\mu y,(\lambda+\mu)z),
\tag{3}
$$

which have no common projective zero when $\lambda\mu(\lambda+\mu)\ne0$. Thus the lower-column condition needed to extend the plane map is automatic after a permissible change of the two relation generators.

A general choice of three canonical rows projects isomorphically onto the three-dimensional initial row space. Its three-row minors still define the same three reduced tangent directions. Choose one of these rows to define the compatible free-hull curve. Its two initial linear forms are independent and vanish at a point $q$ outside those three directions. The compatible determinant surface has a general smooth conic as tangent curve, containing both the three directions and $q$.

These are open conditions on the canonical choices, and there are only finitely many exceptional points. They can therefore be imposed simultaneously. The strict four-generator Serre curve is smooth and transverse at its three exceptional points. The free-hull Serre curve is smooth and transverse at $q$. The strict determinant surface is smooth near its exceptional conic.

## Exact curve and residual corrections

Write the chosen three actual rows as $(A_i,B_i)$, $1\le i\le3$. The compatible curves and surface are

$$
\begin{gathered}
C_G=V(I_2(\phi_{\{1,2,3\}})),\qquad
C_{\rm free}=V(A_1,B_1),\\
S=V(A_1B_2-A_2B_1).
\end{gathered}
\tag{4}
$$

Their local intersection algebra is

$$
R/(A_1,B_1,A_2B_3-A_3B_2).
$$

Its initial forms have degrees $(1,1,2)$ and no common projective zero, since $q$ avoids the three tangent directions. Consequently the actual paired residual charges are

$$
\boxed{z_{E,p}=z_{F,p}=2.}
\tag{5}
$$

The isolated coordinate-base hypothesis rules out any fixed residual curve through the point.

The Hilbert–Burch tangent cone of $C_G$ has series

$$
\frac{1-3u^2+2u^3}{(1-u)^3}
=\frac{1+2u}{1-u}.
\tag{6}
$$

Its three ordinary branches have genus loss two upon blowing up the point. The free-hull curve is already smooth and has genus loss zero.

Let $R_p$ denote the exceptional conic on the strict determinant surface. Its numerical data are

$$
R_p^2=-2,\qquad C_G'R_p=3,\qquad
K_{S'}=\pi^*(H|_S)\quad\text{near }R_p.
\tag{7}
$$

The last equality follows from the multiplicity-two hypersurface formula. It is independent of the order of the higher terms in the fourth row of $\phi$.

## Retaining the actual point torsion

Let $\mathcal P_G$ be the exceptional points at which the larger curve $C$ is the four-generator curve, and put $N=\#\mathcal P_G$. On a smooth resolution of the normalization of the strict determinant surface, let $D_0$ be the total pullback of the strict transform of $C$. Put $P=\pi^*(H|_S)$, $V=P^2$, $a=PD_0$, and retain the actual total point torsion $t_E$ of the larger hull.

Adjunction and the genus losses above give

$$
D_0^2=t_E-4N.
\tag{8}
$$

The free rank-zero orientation contributes no correction. No assertion that the original local torsion length equals four is used here. The initial matrix now has exceptional base, and its actual torsion can be larger.

Set

$$
D=D_0+\sum_{p\in\mathcal P_G}R_p.
\tag{9}
$$

Each addition changes the square by $2\cdot3-2=4$. Therefore

$$
\boxed{D^2=t_E,\qquad PD=a.}
\tag{10}
$$

The effective divisor $D$ has one positive-$P$-degree component, with multiplicity one. All other components are $P$-null.

## Extending the net and paying its cost

Near the exceptional conic, divide the chosen lower-column entries by an equation of the ambient exceptional divisor. By (3), the resulting three functions have no common zero. They define a morphism on a neighborhood of $R_p$.

On the strict four-generator curve, the three-row matrix has rank one. Its complementary minors involving the fourth row consequently have exactly these three lower-column ratios. Thus this neighborhood morphism agrees with the divided plane map on the strict curve, even when all six original coordinates have additional vanishing in its three tangent directions.

It follows that the plane map extends to $C_G'+R_p$. Its line bundle has degree two on $R_p$, since it restricts to $\mathcal O_{R_p}(1)$. On the free-hull curve the map extends without an added divisor because that curve is smooth.

After total pullback, the resulting invertible net on $D$ has

$$
\ell=W/2+\Lambda,\qquad \Lambda=2N,
\qquad \Lambda\le z_E,\quad \Lambda\le z_F.
\tag{11}
$$

The three sections remain independent on the positive-degree component. Equation (5) pays for every added exceptional conic on both sides.

The rank-three discriminant estimate now gives, for $s<V/3$,

$$
t_E\le\frac32W+3\Lambda+
\frac{(a-V/2+3s/4)_+^2}{V}.
\tag{12}
$$

Using $a-t_E=W/2+z_E$ and $a\ge(V-s)/2$ as in the [ordinary repair](ordinary-higher-generator-serre-repair.md#absorption-in-the-global-budget), one obtains

$$
V\le4W+2z_E+6\Lambda+s+\frac{s^2}{8V}
\le4\mathcal B,
\tag{13}
$$

because $2z_E+6\Lambda\le4z_E+4z_F$. This proves (1). The original budget already gives a stronger bound when $s\ge V/3$.

## Remaining defect after quadratic selection

The [base-free isotropic quadratic bridge](isotropic-quadratic-spinor-ci-bridge.md) handles an empty exceptional base by reducing the actual coordinate ideal to a three-generator quadratic complete intersection. The present argument handles a generated four-generator hull with finite reduced exceptional base. Thus a failure of these local repairs must retain a nonreduced or positive-dimensional initial base, a different generator/evaluation configuration, or a separate global curve or budget defect.

Neither result proves that a selected relation avoids all those remaining configurations. In particular, no uniform control of the original nonfree-selector curve correction is inferred from the local divisor repair.
