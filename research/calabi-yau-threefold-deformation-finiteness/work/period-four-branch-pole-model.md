# A double-pole model for the actual four-conifold branch

Date: 2026-10-16. This constructs polarized horizontal CY-type period maps with the exact null-radical four-conifold monodromy, four genuine infinite conifold cusps, and an arbitrarily long finite collar at the indefinite boundary \(P=DR^{-1}\). The construction extends the [terminal Eisenstein leaf](period-mum-eisenstein-leaf.md) by allowing a second-order pole at an ordinary point of its elliptic quotient. A logarithmic pole alone cannot realize the required nonzero real affine period.

The normalizing constant grows exponentially with the finite \(P\)-collar length. The construction therefore does not contradict the [indefinite collar estimate](period-indefinite-collar.md), and it does not supply the missing gluing to the distinguished \(Q\)-root. All statements about a further moving puncture below are explicitly separated from a uniform simultaneous degeneration.

## The actual five-puncture representation

Use the integral symplectic basis
\[
(k,e,f,\ell)=(r+d,d,p-w,-p)
\]
and write vectors as \((z,\xi,u)\), with \(\xi\in E=\langle e,f\rangle\). Thus
\[
Q((z,\xi,u),(z',\xi',u'))
=zu'-uz'+\omega(\xi,\xi'),
\qquad \omega(e,f)=1.
\tag{1}
\]

The four actual vanishing vectors from the [150-move braid](period-null-radical-braid.md) are
\[
v_0=e,\quad
v_1=-3k+5e-3f,\quad
v_2=-2k+4e-3f,\quad
v_3=-k+3e-3f.
\tag{2}
\]
Let \(M_i=\tau_{v_i}\). They fix \(k\), and their exact product is
\[
P=M_0M_1M_2M_3
=\begin{pmatrix}
1&0&1&-1\\
0&1&0&1\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}
=I+N_d-N_r.
\tag{3}
\]
In the three-block decomposition \((k,E,\ell)\), a matrix fixing \(k\) acts as
\[
(z,\xi,u)\longmapsto
\bigl(z+\omega(b,A\xi)+cu,\ A\xi+bu,\ u\bigr).
\tag{4}
\]
For the boundary seen from the branch, \(M_*=P^{-1}\), the data are
\[
\boxed{A_*=I,\qquad b_*=-e,\qquad c_*=1.}
\tag{5}
\]
The quotient boundary is trivial, but its real affine translation is nonzero.

The four quotient conifolds generate the group conjugate to \(\Gamma(3)\) described in the [Eisenstein leaf construction](period-mum-eisenstein-leaf.md#exact-representation-and-quotient). Let \(X=\mathbf P^1\), let \(D\) be its four-cusp divisor, and let \(\mathcal L\simeq\mathcal O(1)\) be the elliptic Hodge line. Fix an ordinary point \(p\in X\setminus D\). On
\[
Y_p=X\setminus(D\cup\{p\}),
\]
use the quotient local system pulled back from \(X\setminus D\), together with the exact affine cocycle of (2), (5). A marking identifies the four original peripheral loops with \(M_0,\ldots,M_3\); these loops freely generate \(\pi_1(Y_p)\).

## Why a logarithmic pole is insufficient

Choose a coordinate \(s\) centered at \(p\), a real flat symplectic frame for \(E\), and a nonzero local holomorphic generator \(\eta(s)\) of its elliptic Hodge line. Positivity gives
\[
i\omega(\eta,\bar\eta)<0.
\tag{6}
\]
In particular \(\mathbf C\eta(0)\) contains no nonzero real vector.

Consider the sufficient ansatz
\[
d\xi=g(s)\eta(s)\,ds.
\tag{7}
\]
If \(g\) has at most a simple pole at \(p\), its affine period is
\[
\oint d\xi=2\pi i\,c_{-1}\eta(0).
\]
It cannot equal the nonzero real vector \(b_*=-e\). Thus a logarithmic \(F^1\)-valued differential cannot realize this actual affine boundary.

This conclusion is conditional on (7). A general polarized rank-four period map does not automatically make its derivative in \(k^\perp/k\) a positive elliptic Hodge line. In particular this paragraph is not an exclusion of all actual four-branch maps.

## The double pole realizes the exact affine class

Allow
\[
g(s)=\frac{c_{-2}}{s^2}+\frac{c_{-1}}s+O(1).
\]
Then
\[
\operatorname{Res}_p(d\xi)
=c_{-1}\eta(0)+c_{-2}\eta'(0).
\tag{8}
\]
The Kodaira–Spencer map is an isomorphism on the uniformizing elliptic curve, so \(\eta(0)\) and \(\eta'(0)\) are linearly independent in this flat frame. Therefore (8) can equal any prescribed vector of \(E_{\mathbf C}\), including \(b_*/(2\pi i)\). The corresponding \(c_{-2}\) is necessarily nonzero by (6).

There is also a global differential with exactly these principal coefficients and no unwanted original-cusp residues. Such differentials form
\[
H^0\bigl(X,\mathcal L\otimes K_X(2p)\bigr)
=H^0(\mathcal O(1)).
\tag{9}
\]
The map from (9) to the two principal coefficients at \(p\) is an isomorphism. Its kernel is
\[
H^0(X,\mathcal L\otimes K_X)
=H^0(\mathcal O(-1))=0,
\]
and both spaces have dimension two. Being regular as an \(\mathcal L\)-valued ordinary differential at the four cusps means that, in the modular expression \(f(\tau)(\tau,1)^t\,d\tau\), the scalar weight-three form vanishes at every one of them. Thus its affine residue at each original conifold is zero.

These local classes determine the global affine class. Indeed the irreducible rank-two quotient system on \(Y_p\) has
\[
\dim H^1(Y_p,E)=6,\qquad
\dim H^1_{\mathrm{par}}(Y_p,E)
=(5-2)\cdot2-(4\cdot1+2)=0.
\tag{10}
\]
The four original local cohomology spaces have dimension one each, and the identity boundary has dimension two. The restriction map from \(H^1(Y_p,E)\) to their six-dimensional sum is therefore an isomorphism.

Choose the differential in (9) with residue \(b_*/(2\pi i)\), integrate it on the universal cover, and translate the primitive by one constant in \(E_{\mathbf C}\). Equation (10) then gives the exact affine transformation law
\[
\xi(\gamma z)=A_\gamma\xi(z)+b_\gamma
\tag{11}
\]
with the prescribed real cocycle of the four transvections (2).

## Central matching at four infinite cusps

Choose a holomorphic primitive
\[
dz=\omega(\xi,d\xi).
\tag{12}
\]
It transforms by
\[
z(\gamma z_0)
=z(z_0)+\omega(b_\gamma,A_\gamma\xi(z_0))+c_\gamma,
\tag{13}
\]
where the notation \(z_0\) denotes a point of the universal cover, and the constants are initially allowed to be complex.

At each original cusp, make a real parabolic change of frame sending its actual transvection to the split quotient transvection. In that frame the affine translation vanishes. The differential from (9) is cuspidal there, so \(\xi\) has a finite limit. Equation (12) then makes its contact primitive finite too. The additive central loop period is consequently zero in this frame.

Undoing the real change of frame proves that (13) has exactly the central constant of \(M_i\), for each \(i=0,1,2,3\). Since these four loops freely generate the group, the full rank-four monodromy is precisely the prescribed representation:
\[
\boxed{(M_0,M_1,M_2,M_3,M_*)\quad\text{with }M_*=P^{-1}.}
\tag{14}
\]
All central periods are real. They are not adjustable extra parameters in this construction.

## A polarized flag across every zero of the differential

For \(R>0\), define
\[
\Omega_R=(z-iR,\xi,1).
\]
The vector \(k\) is invariant, so adding \(-iRk\) does not change (14). Locally, with \(d\xi=g\eta\,ds\), put
\[
V_\eta=(\omega(\xi,\eta),\eta,0).
\tag{15}
\]
Then
\[
d\Omega_R=gV_\eta\,ds,\qquad
Q(\Omega_R,V_\eta)=0.
\]
Define
\[
F_R^3=\mathbf C\Omega_R,\qquad
F_R^2=\langle\Omega_R,V_\eta\rangle,\qquad
F_R^1=(F_R^3)^\perp.
\tag{16}
\]
These definitions agree when the local generator \(\eta\) is changed, and the flags are equivariant for (14).

Using \(V_\eta\), rather than the possibly zero derivative \(d\Omega_R\), makes (16) holomorphic even at a zero of \(g\). Differentiating the contact equation shows that \(dV_\eta\) is orthogonal to \(\Omega_R\), so (16) satisfies Griffiths transversality at those zeros as well.

Let
\[
h_R=iQ(\Omega_R,\overline{\Omega_R})
=2R-2\operatorname{Im}z+i\omega(\xi,\bar\xi)
=2R+h_0.
\tag{17}
\]
The real monodromy makes \(h_0\) single-valued. It has finite limits at all four original cusps. On the complement of a sufficiently small disk about \(p\), it is bounded below. Taking \(R\) sufficiently large makes \(h_R>0\) there.

Meanwhile
\[
iQ(V_\eta,\overline{V_\eta})
=i\omega(\eta,\bar\eta)<0.
\tag{18}
\]
The Hermitian Gram determinant on \((\Omega_R,V_\eta)\) is negative whenever \(h_R>0\). Thus (16) is a polarized CY-type flag on every such truncation. This proves:

**For every ordinary \(p\), and every finite truncation of its boundary, there is a polarized horizontal map with exact monodromy (14), retaining all four genuine infinite conifold cusps.**

The inner boundary can be arbitrarily close to \(p\); hence its finite \(P\)-collar can have arbitrarily large conformal modulus.

## The normalization has an exponential cost

The cost is visible directly in the local principal part. Write
\[
u=-c_{-2}\eta(0)\ne0,\qquad
v=\frac{b_*}{2\pi i}.
\]
Integrating (8) gives, on a sector,
\[
\xi(s)=\frac{u}s+v\log s+w+O(s).
\tag{19}
\]
Because \(\omega(u,u)=0\), the contact primitive in (12) has no term of order \(s^{-2}\). More precisely,
\[
z(s)=O\!\left(\frac{1+|\log s|}{|s|}+|\log s|^2\right).
\tag{20}
\]
Equation (6) gives the strictly positive constant
\[
\kappa=-i\omega(u,\bar u)>0.
\]
Substitution in (17) therefore yields, uniformly around a sufficiently small circle,
\[
h_0(s)
=-\frac{\kappa}{|s|^2}
+O\!\left(\frac{1+|\log|s||}{|s|}
              +|\log|s||^2\right).
\tag{21}
\]
The expression is single-valued, even though its primitives in (19) are not.

Fix \(p\) and a small outer radius \(r_0\). On the truncated surface \(|s|\ge r\), positivity at its inner circle forces
\[
R\ge c_p r^{-2}
\]
for all sufficiently small \(r\); conversely \(R=C_p r^{-2}\) with a sufficiently large constant gives positivity on the whole truncation. Since the annular modulus is
\[
L_P=\frac1{2\pi}\log\frac{r_0}r,
\]
the model has
\[
\boxed{R\asymp_p e^{4\pi L_P}.}
\tag{22}
\]
This exponential dependence is exactly the feature missing from the terminal regular MUM model, whose normalization was only cubic in its collar length. A nonzero real affine residue at a trivial elliptic quotient boundary is therefore a genuine obstruction to a logarithmic construction, but not to an arbitrarily long finite polarized collar.

The constants in (21)–(22) are for fixed \(p\). They are not asserted to remain uniform when \(p\) approaches another cusp.

## Available degeneration and the remaining root

One may also move the ordinary point \(p\) toward the fourth original cusp. On the source this makes the curve separating the first three original conifolds from the fourth cusp and \(p\) long. Its exact monodromy is the same regular MUM product \(M_0M_1M_2\) as in the earlier braid. For each finite value of this moving parameter and each finite outer truncation, the construction above still supplies an actual period map.

This gives a possible parameter for studying the nested MUM–indefinite hierarchy. No uniform estimate comparing the two collar lengths, normalization constants, and independently normalized component flags has been proved here. In particular it is not yet a prescribed simultaneous polarized degeneration.

Finally the distinguished \(Q\)-monodromy does not fix \(k=r+d\). The central shift \(-iRk\), which preserves all four branch monodromies, therefore cannot be continued across the \(Q\)-root by the same equivariance argument. Matching its actual period data and Hodge normalization remains an additional problem. The constructed four-branch maps alone are not a counterexample to the full constant-side obstruction or to the research question.

The [new algebraic certificate](period-four-branch-pole-model.py) checks the exact product (3), the ordinary-boundary affine data, the residue interpolation (8), and the contact identity underlying (15)–(16). It does not rerun an earlier braid or collar certificate.
