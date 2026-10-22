# Common ample cone cancellation

Date: 2026-10-16. Status: a precise projective-cone alternative for unequal exceptional coefficients. Bounded local Gram data make the normalized actual restriction cones compact. If the mixed Fano degree escapes, at least one common ample restriction approaches a null ray perpendicular to its local normal class, and the opposite Fano degree cancels against the exceptional contributions on that side. This is a necessary boundary description, not an existence assertion for escaping gluing and not a universal bounded-polarization theorem.

## Setup and normalization

Use the ordered smooth-center K3 gluing format with bounded marked local families and finitely many local Gram matrices. On side \(i\in\{1,2\}\), write

\[
J_i=-K_{V_i}|_S,\qquad
A_i=\sum_{r=1}^{m_i}C_{ir},\qquad
n_i=J_i-A_i,
\qquad n_1=-n_2.
\tag{1}
\]

Assume \(A_i^2\le0\) and the strict Picard-one smoothing format. The accepted [entry argument](k3-higher-rank-gluing-entry.md) then gives \(n_i^2<0\), independence of each list \(J_i,C_{i1},\ldots,C_{im_i}\), and a Lorentzian local restriction span

\[
U_i=\langle J_i,C_{i1},\ldots,C_{im_i}\rangle_{\mathbf R}.
\tag{2}
\]

The literal intersection of the rational restriction images is the plane \(\langle n_1,L\rangle_{\mathbf Q}\), of dimension two. Its quotient by the normal direction has dimension one. This distinction matters: the common ample class is not the only shared numerical direction.

Let an actual common ample restriction be

\[
L=a_iJ_i-\sum_r b_{ir}C_{ir},
\qquad a_i>0,\qquad b_{ir}>0,
\tag{3}
\]

on each side. Here the corresponding divisors on the threefolds are ample in the total-transform basis. Their coefficients also satisfy the [strict proximity inequalities](k3-sequential-center.md): if \(r<s\) and \(C_{ir}C_{is}>0\), then \(b_{ir}>b_{is}\). Thus these are actual ample cones, with the curve tests on the blowups retained.

Normalize by the coefficient of the original Fano polarization:

\[
c_{ir}=\frac{b_{ir}}{a_i},\qquad
z_i=\frac L{a_i}=J_i-\sum_r c_{ir}C_{ir},
\qquad d_i=J_i z_i,
\qquad g_i=J_i^2.
\tag{4}
\]

The quantities \(a_i\) may vary and be unbounded. The normalized classes \(z_i\) are ample on the K3, but need not have a common Cartier denominator.

## Compact coefficient slice

Put \(e_{ir}=J_iC_{ir}>0\). Since \(z_i\) is ample,

\[
0<d_i=g_i-\sum_r c_{ir}e_{ir}\le g_i,
\qquad c_{ir}>0,
\qquad z_i^2>0.
\tag{5}
\]

Consequently the coefficient vectors lie in the bounded simplex \(c_{ir}\ge0\), \(\sum_r c_{ir}e_{ir}\le g_i\). Intersect that closed simplex with the condition that \(z_i\) belong to the closure of the positive cone containing \(J_i\). This gives a compact set determined solely by the local Gram matrix.

There is, moreover, a positive lower bound

\[
\boxed{\delta_i\le d_i\le g_i}
\tag{6}
\]

depending only on that Gram matrix. Indeed, if a point of the compact set had \(J_i z_i=0\), the Hodge index theorem and \(z_i^2\ge0\) would give \(z_i=0\). This contradicts the independence in (2), since the coefficient of \(J_i\) in \(z_i\) is one. The positive continuous function \(J_i z_i\) therefore has a positive minimum.

Let \(\mathcal K_i\) denote the closure of the actual normalized restriction cone in these coefficient coordinates. For a marked family, one may instead take the closure of the normalized classes that occur in the family; the same compact bound applies. Proximity remains as the weak inequality \(c_{ir}\ge c_{is}\) on the appropriate boundary. The compact numerical envelope used to prove (6) is not asserted to equal the actual restriction cone.

Define the exceptional boundary subset

\[
\mathcal Z_i
=\{z\in\mathcal K_i:z^2=0,\ n_i z=0\}.
\tag{7}
\]

Every member is nonzero, by (6).

## Exact cancellation identity

Consider a sequence of gluings with these fixed local data. Define

\[
x=J_1J_2,\qquad r=\frac{a_1}{a_2},
\qquad
\eta_1=\frac{J_2z_1}{x},\qquad
\eta_2=\frac{J_1z_2}{x}.
\tag{8}
\]

All quantities refer to the same term of the sequence. Effectivity of the center curves and (4) give

\[
\eta_i
=1-\sum_r c_{ir}\frac{J_{3-i}C_{ir}}x,
\qquad 0<\eta_i\le1.
\tag{9}
\]

Thus \(\eta_i\) measures the proportion of the opposite Fano intersection remaining after subtraction of the exceptional contributions on side \(i\).

The equality \(a_1z_1=a_2z_2=L\) gives the exact relations

\[
\eta_2=\frac{r d_1}{x},
\qquad
\eta_1=\frac{d_2}{r x},
\qquad
\boxed{\eta_1\eta_2=\frac{d_1d_2}{x^2}.}
\tag{10}
\]

If \(x\to\infty\), at least one of \(\eta_1,\eta_2\) therefore tends to zero after passing to a subsequence. This conclusion uses both the upper and the strictly positive lower bounds in (6); it does not discard the possibility that the two Fano coefficients have very different scales.

## Geometric meaning of cancellation

For each term of the sequence, let \(\pi_i\) be orthogonal projection from the combined K3 Néron–Severi space to \(U_i\), and set

\[
w_i=\pi_i\left(\frac{J_{3-i}}x\right).
\tag{11}
\]

The orthogonal complement of \(U_i\) in the combined space is negative definite, because \(U_i\) contains the ample class \(J_i\). Hence

\[
J_iw_i=1,
\qquad
w_i^2\ge\frac{J_{3-i}^2}{x^2}>0,
\qquad
n_iw_i=\frac{n_iJ_{3-i}}x.
\tag{12}
\]

The numerator in the last expression is fixed by the opposite local data and normal matching. The vectors \(w_i\) belong to the compact positive-cone slice \(J_iw=1\), \(w^2\ge0\), in the fixed local Lorentzian space. This projection argument does not assume that \(J_{3-i}\) itself belongs to \(U_i\).

After taking a subsequence with \(x\to\infty\), write \(z_i\to\bar z_i\) and \(w_i\to\bar w_i\). Then

\[
J_i\bar w_i=1,
\qquad \bar w_i^2\ge0,
\qquad n_i\bar w_i=0,
\qquad
\lim\eta_i=\bar w_i\bar z_i.
\tag{13}
\]

Both vectors are nonzero and lie in the closure of the same positive cone. Two such Lorentzian vectors have pairing zero exactly when they are proportional null vectors. Therefore

\[
\boxed{
\eta_i\longrightarrow0
\quad\Longleftrightarrow\quad
\bar z_i=\bar d_i\bar w_i,
\quad \bar z_i^2=0,
}
\qquad \bar d_i=J_i\bar z_i>0.
\tag{14}
\]

In particular, cancellation on side \(i\) forces \(\bar z_i\in\mathcal Z_i\). Membership of \(\bar z_i\) in \(\mathcal Z_i\) alone is not sufficient for cancellation: the projected opposite class must approach that same null ray.

Equivalently, put \(\lambda_{ir}=\bar w_iC_{ir}\). The original opposite Fano class is ample, so \(\lambda_{ir}\ge0\). Normal matching gives

\[
\sum_r\lambda_{ir}=1,
\qquad
\lim\eta_i=1-\sum_r\bar c_{ir}\lambda_{ir}.
\tag{15}
\]

Thus cancellation has the precise coefficient form \(\sum_r\bar c_{ir}\lambda_{ir}=1\), with \(\lambda_i\) in the standard simplex. Positivity and strict proximity constrain \(c_i\), but their limiting weak inequalities do not supply a uniform positive lower bound for (15).

## Projective alternative

For a sequence with \(x\to\infty\), pass to a subsequence so that both \(\eta_i\) converge. There are exactly three alternatives:

* If \(\lim\eta_2>0\), then \(\eta_1\to0\), side one approaches \(\mathcal Z_1\), and \(r\) is comparable to \(x\).
* If \(\lim\eta_1>0\), then \(\eta_2\to0\), side two approaches \(\mathcal Z_2\), and \(r\) is comparable to \(x^{-1}\).
* If both limits vanish, both sides approach their respective exceptional boundary subsets, while \(r/x\to0\) and \(rx\to\infty\).

These statements follow directly from (6), (10), and (14). In particular, if both compact actual restriction slices avoid their exceptional boundary subsets, the mixed degree \(x\) is bounded. Otherwise an escaping mixed degree requires the boundary and alignment described in (14); the formulas do not assert that such an escape is realizable by gluing.

## Isolated center and arithmetic limit

The [isolated-center argument](k3-isolated-center-volume-bound.md) excludes \(\mathcal Z_i\) on a fixed actual block whenever \(N_i=-n_i=A_i-J_i\) is pseudo-effective and \(A_i^2<J_i^2\). Indeed, it supplies an isolated center \(\Gamma\) with \(J_i\Gamma=1\), occurring with positive coefficient in the negative part of \(N_i\). Every normalized actual ample restriction satisfies

\[
z_i\Gamma=1+2c_{i\Gamma}\ge1.
\tag{16}
\]

The inequality persists on the closed restriction cone. If a nef limit also had \(n_i z_i=0\), its pairing with the pseudo-effective decomposition of \(N_i\) would instead force \(z_i\Gamma=0\), a contradiction. This application needs the pseudo-effective normal hypothesis; coefficient positivity alone does not supply it.

Finally, compact projective coefficients are not bounded integral compatible polarizations. Normalizing \(L_i\) by \(a_i\) can introduce unbounded Cartier denominators. The shared rational plane \(\langle n,L\rangle\) can also vary inside the fixed local restriction space; the cone argument gives no bound for the lattice height of that plane or for the least integral ample class in it. The fixed restriction intersections and common denominator required by the isolated-center volume theorem have therefore not been recovered.

Even if cancellation is avoided on one chosen side, the identities only force the other side toward its exceptional boundary. To conclude bounded compatible polarizations one still needs, for example, a uniformly bounded integral class in the shared plane with actual ample lifts, or a separate bound controlling that plane and its integral ample cone. The analysis above isolates the projective degeneration and the arithmetic issue without assuming the opposite Fano polarization lifts.
