# Sublinear tensor twist and global holonomy reduction

Date: 2026-10-25. This note identifies an asymptotic global criterion that implies the fixed-degree tensor criterion, and an explicit obstruction to producing it by Euler positivity. The criterion is proved; independent mathematical review remains pending, and its manufacture from the attained Chern-zero class remains open. The Euler calculation is restricted to the smooth Euler-zero case and does not discard singular correction terms on a canonical target.

Continuation: [dynamical tensor reduction](general-dynamical-tensor-reduction.md) produces a degree-18 symmetric differential when an actual automorphism has an expanding nef eigenclass of numerical dimension two and fully null prime divisors have been excluded. Its rank-three auxiliary-bundle example shows why symmetric stability and Chern data alone cannot supply a general substitute for tangent geometry. Tensor production in the finite-birational-group and numerical-dimension-one residuals remains open.

## Result

Let \(Y\) be a normal projective canonical threefold with \(\omega_Y\simeq\mathcal O_Y\), and let \(\mathcal F\) be either \(\Omega_Y^{[1]}\) or \(T_Y\). Fix any norm on \(N^1(Y)_{\mathbb R}\). The following conditions are equivalent:

* \(\widetilde q(Y)>0\).
* \(\Omega_Y^{[1]}\) is pseudoeffective in the reflexive-symmetric, or weak tautological, sense.
* There are positive integers \(m_j\to\infty\) and line bundles \(L_j\) with
    \[
    H^0\!\left(Y,\operatorname{Sym}^{[m_j]}\Omega_Y^1\otimes L_j\right)\ne0,
    \qquad
    \frac{\|c_1(L_j)\|}{m_j}\longrightarrow0.
    \tag{ST1}
    \]
* \(H^0(Y,\operatorname{Sym}^{[36]}\Omega_Y^1)\ne0\).

Moreover, the version of (ST1) with \(\operatorname{Sym}^{[m_j]}T_Y\) also implies every condition above. For either choice of \(\mathcal F\), one nonzero section of \(\operatorname{Sym}^{[m]}\mathcal F\otimes P\), where \(P\) is numerically trivial, is sufficient: take its positive powers.

The external input is [Gachet, Theorem 1.2](https://arxiv.org/pdf/2009.10044v2#page=2): on a projective klt variety with numerically trivial canonical divisor, pseudoeffectivity of the tangent or reflexive cotangent sheaf implies positive augmented irregularity. This theorem includes codimension-two singularities. The last equivalence is the [fixed-degree tensor result](general-fixed-degree-tensor-selection.md#result).

Here weak pseudoeffectivity means that for an ample Cartier divisor \(H\), there are sections of \(\operatorname{Sym}^{[m_j]}\mathcal F\otimes\mathcal O_Y(k_jH)\) with \(k_j/m_j\to0\). It does not mean generic generation of those sheaves, and it does not assert that the whole tangent sheaf becomes flat: a product \(K3\times E\) already has pseudoeffective cotangent sheaf through its elliptic summand.

## Numerical twist and extension

We justify that the numerical condition in (ST1), allowing arbitrary line bundles rather than ample powers, is sufficient. Use an adapted projectivization

\[
\pi:P\longrightarrow Y,
\qquad
\pi_*\mathcal O_P(m\zeta)=\operatorname{Sym}^{[m]}\mathcal F
\quad(m\ge0).
\tag{ST2}
\]

Here \(P\) is a smooth projective modification of the dominant component of \(\mathbb P(\mathcal F)\), and the tautological class \(\zeta\) includes a fixed exceptional correction. This construction, and the equivalence between pseudoeffectivity of \(\zeta\) and reflexive pseudoeffectivity of \(\mathcal F\), are recalled in [Gachet, Definition 2.9 and the following paragraph](https://arxiv.org/pdf/2009.10044v2#page=5).

A nonzero section in (ST1) gives an effective divisor of numerical class

\[
m_j\zeta+\pi^*c_1(L_j).
\]

After division by \(m_j\), these classes converge to \(\zeta\). The pseudoeffective cone is closed, so \(\zeta\) and hence \(\mathcal F\) are pseudoeffective. Gachet's theorem now gives \(\widetilde q(Y)>0\). Conversely, the degree-\(36\) section has nonzero powers of unbounded degree, which satisfy (ST1) with \(L_j=\mathcal O_Y\). This proves the stated equivalence.

This also gives a precise extension target. Suppose a meromorphic symmetric tensor of degree \(m_j\) is regular outside an effective Cartier pole divisor \(D_j\), with poles bounded by \(D_j\), and

\[
\frac{\|[D_j]\|}{m_j}\longrightarrow0.
\tag{ST3}
\]

Then it defines a section with \(L_j=\mathcal O_Y(D_j)\), so the same conclusion follows. Codimension-two extension is supplied by reflexivity. The substantive requirement is sublinear divisorial pole growth. Taking powers of one meromorphic tensor with a fixed nonzero pole class only gives linear pole growth and does not establish (ST3).

Under the geometric hypotheses of the [holonomy selection theorem](general-holonomy-inertia-selection.md#result), (ST1) or (ST3) therefore gives the required nonzero rational semiample selector preserving every \(\beta\)-null curve. This changes the tensor-production target from one untwisted tensor to a sequence with sublinear numerical twisting.

## Symmetric Chern character

For the calculation below, let \(X\) be a smooth projective threefold with \(\omega_X\simeq\mathcal O_X\). Set

\[
E_m=\operatorname{Sym}^m\Omega_X^1,
\qquad
r_m=\binom{m+2}{2},
\qquad
b_m=\binom{m+3}{4}.
\]

The splitting principle gives

\[
\operatorname{ch}_1(E_m)=0,
\qquad
\operatorname{ch}_2(E_m)=-b_m c_2(X),
\qquad
\frac{b_m}{r_m}=\frac{m(m+3)}{12}.
\tag{ST4}
\]

For completeness, write the Chern roots of \(\Omega_X^1\) as \(x_1,x_2,x_3\), with \(x_1+x_2+x_3=0\). The weights of \(E_m\) are \(ax_1+bx_2+cx_3\) for \(a+b+c=m\). Put \(A=\sum a^2\) and \(B=\sum ab\), with both sums over these triples. Symmetry gives

\[
\sum(ax_1+bx_2+cx_3)^2=(A-B)\sum x_i^2.
\]

The elementary generating-function identities are

\[
B=\binom{m+2}{4},
\qquad
\sum a(a-1)=2\binom{m+2}{4},
\qquad
\sum a=\binom{m+2}{3}.
\]

Thus \(A-B=\binom{m+3}{4}\). Since \(\sum x_i^2=-2c_2(X)\), the quadratic term of the exponential proves (ST4).

Hirzebruch–Riemann–Roch, with \(\operatorname{td}(X)=1+c_2(X)/12\), now gives, for any line bundle \(L\),

\[
\frac{\chi(X,E_m\otimes L)}{r_m}
=\frac{c_1(L)^3}{6}
+\frac{1-m(m+3)}{12}\,c_2(X)c_1(L)
+\frac{\chi(X,E_m)}{r_m}.
\tag{ST5}
\]

The final constant vanishes for every \(m\) if \(c_3(X)=0\): the cubic symmetric polynomial defining \(\operatorname{ch}_3(E_m)\), subject to \(c_1=0\), is a scalar multiple of \(c_3(X)\). Conversely, already \(\chi(X,\Omega_X^1)=-c_3(X)/2\). Thus vanishing of all untwisted symmetric indices is exactly \(c_3(X)=0\) in this smooth setting.

## Euler obstruction

Assume

\[
c_3(X)=0,
\qquad
0\ne\beta\in\operatorname{Nef}(X),
\qquad
\beta^3=c_2(X)\beta=0,
\qquad
H\text{ ample},\quad c_2(X)H>0.
\tag{ST6}
\]

When a line bundle has numerical class \(c_1(L)=t\beta+sH\), (ST5) becomes

\[
\frac{\chi(X,E_m\otimes L)}{r_m}
=s\left[
\frac{t^2}{2}\beta^2H
+\frac{ts}{2}\beta H^2
+\frac{s^2}{6}H^3
+\frac{1-m(m+3)}{12}c_2(X)H
\right].
\tag{ST7}
\]

Only actual integral line bundles are being assigned Euler characteristics; (ST7) is otherwise just the corresponding polynomial identity on the real numerical space. If \(s>0\) and \(t,s=o(m)\), the bracket is negative for all sufficiently large \(m\). Consequently Euler positivity cannot produce sections in this sublinear-twist regime.

The first obstruction appears at a linear scale in numerical dimension two. If \(\beta^2H>0\), \(t/m\to\lambda\), and \(s/m\to0\), then

\[
\frac{\chi(X,E_m\otimes L)}{r_msm^2}
\longrightarrow
\frac{\lambda^2}{2}\beta^2H-\frac{c_2(X)H}{12}.
\tag{ST8}
\]

The sign changes at \(\lambda^2=c_2(X)H/(6\beta^2H)\), which lies outside the sublinear range. In numerical dimension one, \(\beta^2H=0\); with \(s\) fixed, the positive term instead requires \(t\) of order \(m^2\). These are thresholds for Euler positivity, not thresholds for actual section existence.

### Irrational approximation

The same obstruction applies directly to bounded-error lattice approximation of an irrational class. Suppose line bundles \(L_j\) satisfy

\[
c_1(L_j)=t_j\beta+\varepsilon_j,
\qquad
t_j\ge0,\quad t_j=o(m_j),
\tag{ST9}
\]

where the \(\varepsilon_j\) lie in a fixed compact subset of the ample cone and \(c_2(X)\varepsilon_j\ge\delta>0\). Formula (ST5) gives

\[
\frac{\chi(X,E_{m_j}\otimes L_j)}{r_{m_j}}
=O(t_j^2+t_j+1)
-\frac{m_j(m_j+3)-1}{12}c_2(X)\varepsilon_j.
\tag{ST10}
\]

The right side is eventually at most \(-\delta m_j^2/24\). Thus

\[
\chi(X,E_{m_j}\otimes L_j)
\le-\frac{\delta}{24}r_{m_j}m_j^2.
\tag{ST11}
\]

This is exactly a numerically sublinear twist as in (ST1), but its Euler characteristic has a negative quartic lower scale in the tensor degree.

### Cohomological location

In (ST9), each \(L_j\) is ample. The Ricci-flat metric makes \(\operatorname{Sym}^{m_j}T_X\) polystable of slope zero for any ample polarization. Twisting by \(L_j^{-1}\) gives negative slope, hence no section. Serre duality therefore gives

\[
H^3(X,E_{m_j}\otimes L_j)=0.
\]

It follows from (ST11) that

\[
h^1(X,E_{m_j}\otimes L_j)
=h^0(X,E_{m_j}\otimes L_j)
+h^2(X,E_{m_j}\otimes L_j)
-\chi(X,E_{m_j}\otimes L_j)
\ge\frac{\delta}{24}r_{m_j}m_j^2.
\tag{ST12}
\]

Thus the obstruction is accompanied by unavoidable first cohomology. A fixed-representation vanishing argument cannot simply be made uniform in growing symmetric degree in this range. Equations (ST11)–(ST12) do not prove the vanishing of \(H^0\); they show why the sign of the index cannot manufacture its nonvanishing.

## Remaining step

The fixed-degree detector can now be reached from a broader global object: weakly pseudoeffective cotangent, a numerically trivial twisted tensor, or meromorphic tensors with sublinear pole growth. The existing attained equality \(c_Y(\beta)=0\) has not been shown to supply any of them, even after excluding fully \(\beta\)-null prime divisors.

There is a precise mismatch with the fixed-representation index method. That method lets the twist approach \(t\beta\) with tensor degree fixed; the new criterion requires the tensor degree to dominate the entire numerical twist. The smooth calculation proves a systematic Euler obstruction in the latter range. Any successful continuation through this route must control actual sections or their extension despite the large \(H^1\), or establish weak pseudoeffectivity by a different global mechanism. Singular orbifold and reflexive Riemann–Roch corrections must be retained separately before transferring this calculation to a singular target.
