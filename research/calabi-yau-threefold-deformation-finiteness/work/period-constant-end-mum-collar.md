# A regular MUM collar with two constant ends

Date: 2026-10-16. Batch 34. Status: an explicit polarized horizontal finite-annulus model with fixed integral regular unipotent monodromy, vanishing total energy, and constant independently normalized limits at both ends, while the relative normalizations diverge. The final section gives a small quantitative refinement of the [finite-cluster bridge estimate](period-finite-cluster-escape.md#quantitative-size-of-a-separating-bridge). Neither result constructs a global degeneration of the ten-puncture family.

## Integral horizontal model

Use a real basis \((\ell_0,\ell_1,\ell_2,\ell_3)\) with integral alternating form

\[
Q(\ell_0,\ell_3)=-1,\qquad Q(\ell_1,\ell_2)=1,
\tag{1}
\]

all other independent pairings being zero. This lattice is unimodular. Define

\[
N\ell_0=\ell_1,\qquad N\ell_1=6\ell_2,\qquad
N\ell_2=\ell_3,\qquad N\ell_3=0.
\tag{2}
\]

Then \(N\in\mathfrak{sp}(Q)\), \(N^4=0\), \(N^3=6N_{\ell_3}\), where \(N_v=v\,v^tQ\), and

\[
T=e^N=
\begin{pmatrix}
1&0&0&0\\
1&1&0&0\\
3&6&1&0\\
1&3&1&1
\end{pmatrix}
\in\operatorname{Sp}(Q,\mathbf Z).
\tag{3}
\]

The positive sign of the cubic agrees with the cubic sign of the original MUM matrix in the ten-puncture family. No integral conjugacy between these matrices is asserted.

For \(\tau\) in the upper half-plane define

\[
\Omega(\tau)=(1,\tau,3\tau^2,\tau^3)^t,
\qquad
F^3(\tau)=\mathbf C\Omega(\tau),\qquad
F^2(\tau)=\langle\Omega(\tau),\Omega'(\tau)\rangle,
\qquad F^1=(F^3)^\perp.
\tag{4}
\]

One has \(\Omega'=N\Omega\) and

\[
Q(\Omega,\Omega')=0,\qquad
F(\tau+1)=T F(\tau).
\tag{5}
\]

The contact identity proves horizontality: \(F^2\) is isotropic and \(Q(\Omega,\Omega'')=0\).

Write \(y=\operatorname{Im}\tau\) and \(H(v,w)=iQ(v,\bar w)\). Direct calculation gives

\[
H(\Omega,\Omega)=8y^3,\qquad
H(\Omega',\Omega')=12y,\qquad
H(\Omega,\Omega')=12iy^2,
\tag{6}
\]

and therefore

\[
\det\operatorname{Gram}_{H}(\Omega,\Omega')=-48y^4.
\tag{7}
\]

The top line is positive and the isotropic two-plane has signature \((1,1)\). Thus (4) is an actual polarized CY-type period map on the entire upper half-plane.

The vector

\[
\eta=\Omega'+\frac{3i}{2y}\Omega
\]

is orthogonal to \(\Omega\) and has \(H(\eta,\eta)=-6y\). It follows that the outer Higgs coefficient is

\[
|\alpha|^2=\frac{3}{4y^2}.
\tag{8}
\]

The middle coefficient is \(|\beta|^2=y^{-2}\), obtained either from \(Q(\Omega',\Omega'')=6\) and the norm of \(\eta\), or from the symmetric cube of the weight-one upper-half-plane variation. The three arrow norms are consequently \(\sqrt3/(2y),1/y,\sqrt3/(2y)\).

## Vanishing energy and constant endpoint limit

On the period-one cylinder

\[
0<\operatorname{Im}z<L
\]

take the map \(F(z+ia)\), where \(a>0\). Its exact monodromy is the fixed integral matrix (3). Put \(b=a+L\). With the normalization in which total Hodge energy density is \(2|\alpha|^2+|\beta|^2\), the energy of one fundamental cylinder is exactly

\[
E(a,L)=\int_0^1\int_0^L
\frac{5\,dy\,dx}{2(a+y)^2}
=\frac52\left(\frac1a-\frac1b\right).
\tag{9}
\]

A different fixed Dirichlet-energy convention changes only the constant. The outer energy alone is \(\frac34(a^{-1}-b^{-1})\).

For \(t>0\), the real symplectic matrix

\[
D_t=\operatorname{diag}(t^{3/2},t^{1/2},t^{-1/2},t^{-3/2})
\tag{10}
\]

satisfies

\[
D_tF(\tau)=F(\tau/t),\qquad D_tND_t^{-1}=N/t.
\tag{11}
\]

Near the lower endpoint use \(z\) as coordinate, and near the upper endpoint use \(s=iL-z\). Then

\[
D_aF(z+ia)=F(i+z/a),\qquad
D_bF(iL-s+ia)=F(i-s/b).
\tag{12}
\]

If \(a\to\infty\), both normalized maps converge smoothly on every fixed-size coordinate neighborhood of their respective ends to the same polarized constant flag \(F(i)\). One can enlarge the cylinder slightly at either end, so this assertion is not restricted to boundary values.

The endpoint monodromies in these local coordinates are

\[
e^{N/a},\qquad e^{-N/b}.
\tag{13}
\]

Both tend to the identity. In any fixed matrix norm their cubes satisfy the exact scaling relation

\[
\|(D_tND_t^{-1})^3\|=t^{-3}\|N^3\|.
\tag{14}
\]

Thus neither limiting component chart retains a nontrivial nilpotent monodromy, despite every actual collar having regular monodromy.

## Divergent relative normalization

The relative normalization between the two ends is \(D_bD_a^{-1}=D_{b/a}\). Its Euclidean condition number in the basis (1) is exactly

\[
\operatorname{cond}(D_bD_a^{-1})=(b/a)^3.
\tag{15}
\]

This divergence is not an arbitrary gauge choice. Any other normalizations sending the same endpoint flags to \(F(i)\) differ from these by elements of its compact stabilizer. Also, in the lower normalization the upper endpoint itself is \(F(ib/a)\). Its top line approaches \(\mathbf C\ell_3\) as \(b/a\to\infty\); that line has zero polarization norm and lies outside the period domain. Hence the period image actually escapes every fixed compact subset.

For example, take \(a=\sqrt L\). Then

\[
E(a,L)\longrightarrow0,\qquad
\operatorname{cond}(D_bD_a^{-1})\asymp L^{3/2}\longrightarrow\infty.
\tag{16}
\]

The normalized cubic logarithms have sizes of order \(L^{-3/2}\) and \(L^{-3}\), respectively. Both endpoint maps converge to constant flags, yet the comparison of their frames is unbounded. The same example gives arbitrary choices \(a\to\infty\), \(L/a\to\infty\), so vanishing energy has no uniform rate that controls this relative normalization.

Consequently the [finite-neck comparison](period-finite-neck-image.md#bounded-relative-normalization) cannot be extended to regular unipotent collars merely by assuming that one or both independently normalized endpoint limits are constant, even if the entire collar energy tends to zero.

## Scope of the example

This is a finite-annulus statement. The reversed upper coordinate sees \(T^{-1}\), and the explicit expression \(F(i-s/b)\) ceases to be polarized once \(\operatorname{Im}s>b\). It therefore supplies no second infinite positive MUM cusp on that side.

Likewise, fixed-size endpoint neighborhoods are not prescribed complete algebraic components. The example does not glue the collar to the actual neighboring components of the ten-puncture degeneration, or simultaneously realize its nine original conifolds. Information from those global component representations may still exclude the bridge. The point is precisely that local constant endpoint limits and small energy alone do not do so.

## A vanishing factor in cubic transport

The zero outer arrow on the actual original MUM component does nevertheless improve the prefactor in the known bridge estimate. In its convergent pure normalization, write

\[
A_j=h_{0,j}T_jh_{0,j}^{-1},\qquad
\eta_j=\|(A_j-I)^3\|.
\tag{17}
\]

Then

\[
\eta_j>0,\qquad \eta_j\longrightarrow0.
\tag{18}
\]

Indeed, when the outer arrow vanishes, the pure component variation splits into a unitary real outer plane and a rank-two middle variation. The limit \(A_\infty\) is unipotent. Its unitary block is therefore the identity and its middle block has nilpotent index at most two, so \((A_\infty-I)^2=0\). Regularity of every original \(T_j\) gives the strict positivity in (18).

Let

\[
P_j=\prod_{e\in\mathcal P}(1+L_{e,j})^k
\]

be the norm-transport factor along the path from that component to an absolutely irreducible limiting carrier, with the fixed exponent from the [bridge argument](period-finite-cluster-escape.md#quantitative-size-of-a-separating-bridge). Transporting \((T_j-I)^3\) now gives carrier norm at most \(C\eta_jP_j^2\), in place of \(CP_j^2\). At least one trace against the sixteen bounded carrier words is nonzero. It is a multiple of \(4n_j^2\) in the common integral frame. Therefore

\[
\boxed{n_j\le C\sqrt{\eta_j}\,P_j,
\qquad \frac{n_j}{P_j}\longrightarrow0.}
\tag{19}
\]

For a path with \(m\) infinite edges this yields, with the same fixed transport exponent,

\[
1+\max_eL_{e,j}
\ge c\,n_j^{1/(km)}\eta_j^{-1/(2km)}.
\tag{20}
\]

There is no proved rate relating \(\eta_j\) to these moduli. The explicit model above illustrates why \(\eta_j\to0\) alone need not bound the relative normalization: a vanishing cubic and a growing bridge coexist. Thus (19) strengthens the necessary escape scale but does not eliminate the bridge.
