# Integral endpoint and the single-node obstruction

Date: 2026-10-23. Status: an exact torsion criterion for a single exceptional curve, a Chern-divisibility constraint on returning flops, irreducibility of the cubic after one flop in rank at least four, and a surface inequality controlling actual wall degrees. A local symplectic quotient and a formal cone family identify the limits of parity and lattice-only selection. These deductions remain subject to independent review. The single-node exception and a uniform transition-volume bound remain unresolved.

Subsequent update: the [global quotient theorem](general-global-quotient-curve-selection.md) derives simultaneous free control classes from the actual double cover, making the nef slice uniformly contain a fixed coordinate box. It gives the explicit containing-surface multiple \(4A\cdot C\) and a normalized invariant decreasing across nearest-wall smooth transitions, without a supporting-polarization denominator bound. The single-node and finite-terminal-class gaps remain.

## Setup

Continue with the [intrinsic quotient endpoint](general-intrinsic-quotient-endpoint.md). Its smooth strict Calabi–Yau threefold \(M\) has a primitive ample class \(A\), integral classes \(D_1,\ldots,D_e\), and Picard rank \(r=e+1\). Put

\[
F(x,y)=\left(xA+\sum_i y_iD_i\right)^3
=xq(x,y),\qquad
q(x,y)=ax^2-6\sum_i\delta_i y_i^2,
\tag{1}
\]

\[
c_2(M)\left(xA+\sum_i y_iD_i\right)=c_Ax,
\qquad a,c_A,\delta_i>0.
\tag{2}
\]

The integral lattice modulo torsion satisfies

\[
\Lambda_0:=\mathbb ZA\oplus\bigoplus_i\mathbb ZD_i
\subseteq\Lambda_M
\subseteq\frac1k\mathbb ZA\oplus
\bigoplus_i\frac12\mathbb ZD_i,
\qquad k\in\{1,2\}.
\tag{3}
\]

Thus \(2\Lambda_M\subseteq\Lambda_0\), and

\[
g:=\operatorname{div}(c_2(M))=\frac{c_A}{j},
\qquad j\mid k.
\tag{4}
\]

For a free quotient source, \(k=j=1\). The preceding note forces a primitive small contraction when \(r\ge3\) and \(q\) is rationally isotropic, automatically when \(r\ge5\). The possible contraction of exactly one \((-1,-1)\)-curve is its nonsmoothable exception.

## Primitivity is a target torsion question

Let \(f:M\to Y\) contract precisely one curve \(C\simeq\mathbf P^1\) to an ordinary double point. Define its degree functional and divisibility by

\[
\ell(D)=D\cdot C,\qquad
m=\operatorname{div}(\ell)
=\gcd\{D\cdot C:D\in\operatorname{Pic}(M)\}>0.
\tag{5}
\]

Topologically \(Y\) is obtained by collapsing \(C\). The pair sequence gives

\[
H^2(M,\mathbb Z)\longrightarrow H^2(C,\mathbb Z)
\longrightarrow H^3(Y,\mathbb Z)
\xrightarrow{f^*}H^3(M,\mathbb Z)\longrightarrow0.
\]

Strictness identifies \(\operatorname{Pic}(M)\) with \(H^2(M,\mathbb Z)\), and the first displayed map has image \(m\mathbb Z\). Hence

\[
\boxed{
0\longrightarrow\mathbb Z/m
\longrightarrow H^3(Y,\mathbb Z)
\xrightarrow{f^*}H^3(M,\mathbb Z)
\longrightarrow0.
}
\tag{6}
\]

This is the one-curve specialization of the sequence in [Kuznetsov–Shinder, *Derived categories of Fano threefolds and degenerations*, proof of Lemma A.11, p. 35](https://arxiv.org/pdf/2305.17213#page=35).

The curve class is primitive modulo torsion exactly when \(m=1\), or equivalently when the kernel in (6) vanishes. Torsion-free \(H^3(Y,\mathbb Z)\) suffices. Torsion-freeness of \(H^3(M,\mathbb Z)\) does not remove a possible additional kernel.

Projectivity guarantees a divisor of nonzero degree on \(C\), and therefore rational surjectivity of the degree map. It does not by itself justify integral surjectivity. This distinction is explicit in [Kuznetsov–Shinder, *Categorical absorptions of singularities and degenerations*, Proposition 6.13 and Lemma 6.14, pp. 36–37](https://epiga.episciences.org/12838/pdf#page=36). Their Fano primitivity argument uses a smoothing with torsion-free second homology. That hypothesis is unavailable for the single-node Calabi–Yau exception.

The ancestry lattice gives a modest extra constraint. Since \(2\Lambda_M\subseteq\Lambda_0\subseteq\Lambda_M\),

\[
\gcd\bigl(\ell(A),\ell(D_1),\ldots,\ell(D_e)\bigr)
\in\{m,2m\}.
\tag{7}
\]

Even if \(m=1\), this controls only a common divisor, not the sizes of the individual wall degrees.

## Chern divisibility across one ordinary flop

For the flop of one \((-1,-1)\)-curve, identify divisor lattices by strict transform. The standard formulas are

\[
F^+=F-\ell^3,\qquad
c^+=c+2\ell.
\tag{8}
\]

Here \(\ell\) is the actual curve functional, which need not be primitive. The local formulas and their multiplicities are given in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §2 and Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008#page=3).

Let \(g^+=\operatorname{div}(c^+)\). Taking the ideal generated jointly by the values of \(c\) and \(c^+\) yields

\[
\boxed{\gcd(g,g^+)=\gcd(g,2m).}
\tag{9}
\]

Indeed, subtracting their values on each integral divisor leaves \(2\ell\), whose image is \(2m\mathbb Z\).

If the flopped threefold is deformation equivalent to \(M\), then \(g^+=g\), so

\[
g\mid2m.
\tag{10}
\]

For a primitive curve this forces \(g\le2\). Without primitivity, any such return requires

\[
A\cdot C\ge m\ge g/2.
\tag{11}
\]

Thus a primitive single-node flop cannot return to the same deformation class when the inherited Chern divisibility exceeds two. This is a restriction on the other side of the flop, not an exclusion of the contraction itself.

There is no universal Riemann–Roch congruence obstruction to a single node. For every integral \(D\), (8) changes the Euler characteristic by

\[
\chi^+(D)-\chi(D)
=\frac{\ell(D)-\ell(D)^3}{6}\in\mathbb Z.
\tag{12}
\]

The integrality holds for every integer \(\ell(D)\), including the values on half-coordinate lattice classes. The large divisibility in (4) can decrease after a flop.

## One flop destroys the factored cubic in higher rank

**Theorem.** Suppose \(r\ge4\). After any primitive flop from \(M\), the resulting cubic form is irreducible over \(\mathbb R\). In particular, the flopped model is not deformation equivalent to \(M\) and does not retain the intrinsic quotient cubic (1).

**Proof.** A primitive flop has

\[
F^+=xq-N\lambda^3,\qquad N>0,
\tag{13}
\]

where \(\lambda\) is the primitive wall functional and \(N\) is the total cubic local multiplicity. An actual big nef wall cannot have \(\lambda\) proportional to \(x\), because every nonzero nef class has \(x>0\).

If the cubic were reducible over \(\mathbb R\), it would have a real linear factor \(L\). Restrict (13) to the hyperplane \(H=\{L=0\}\). If \(x|_H=0\), then \(\lambda|_H=0\), which forces \(\lambda\) proportional to \(x\), already excluded.

Otherwise, in the polynomial ring of \(H\),

\[
x_Hq_H=N\lambda_H^3.
\]

Since \(x_H\) is a nonzero linear polynomial, unique factorization forces \(\lambda_H\) to be proportional to \(x_H\), including the possibility \(\lambda_H=0\). Thus \(q_H\) has rank at most one.

But \(q\) is a nondegenerate quadratic form on an \(r\)-dimensional space. Its restriction to a hyperplane has rank at least \(r-2\), which is at least two. This contradiction proves irreducibility. \(\square\)

This theorem applies to a single-node flop and to a primitive flop with several local curves. It shows why the original lattice and Chern divisibility cannot simply be reimposed after moving to an adjacent chamber. In ranks two and three, the quadratic restriction can have smaller rank, and this argument does not apply.

## Reflection orbit does not supply a nodal relation

Write a contracted curve functional as

\[
\ell\left(xA+\sum_i y_iD_i\right)
=\alpha x+\sum_i\beta_i y_i,\qquad
\alpha=A\cdot C>0.
\tag{14}
\]

At least one \(\beta_i\) is nonzero, since otherwise \(\ell\) cannot vanish on a nonzero nef class. Under the elliptic sign reflections, its orbit consists of the independent sign choices for its nonzero \(\beta_i\). If their number is \(t\), the orbit has \(2^t\) members.

Even when the reflections preserve the generic nef cone and the local curve invariants, invariance is compatible with multiplicity one at every orbit member. It gives equal multiplicities on different curve classes; it supplies no evenness at a single class. The stabilizer only changes coordinates whose \(\beta_i\) vanish.

Moreover, for every nonzero nef class \(P\),

\[
\sum_{\ell'\in W\ell}\ell'(P)
=2^t\alpha\,x(P)>0.
\tag{15}
\]

Thus no nef class contracts the whole orbit. Its members cannot automatically be pooled into one nodal contraction to invoke Friedman's relation criterion. Monodromy also must not be replaced by an automorphism acting on the finite set of curves in one fiber.

## A local symplectic quotient with one primitive nodal curve

There is an actual local model showing that branch parity need not pair downstairs curves.

Let \(\Gamma\) be an elliptic curve and let \(L\in\operatorname{Pic}^0(\Gamma)\) be nontrivial. Consider

\[
X_{\mathrm{loc}}=\operatorname{Tot}(L\oplus L^{-1}).
\]

It has trivial canonical bundle. Inversion on \(\Gamma\) exchanges \(L\) and \(L^{-1}\), so it lifts to an involution exchanging the two summands. Using a degree-zero flat presentation on the universal cover, this is

\[
(z,u,v)\longmapsto(-z,v,u).
\]

It preserves \(dz\wedge du\wedge dv\). Its fixed locus consists of four affine lines over \(\Gamma[2]\).

Blow up these fixed lines and quotient by the lifted involution. The resulting \(Z_{\mathrm{loc}}\) is the smooth crepant resolution of the quotient. The strict zero section \(\widehat\Gamma\) maps two-to-one onto

\[
C=\Gamma/\{\pm1\}\simeq\mathbf P^1.
\]

Near each of the four ramification points, choose coordinates in which the involution is

\[
(s,u,v)\longmapsto(-s,u,-v),
\]

the fixed center is \(s=v=0\), and the zero section is \(u=v=0\). In the blowup chart \(v=sw\), the quotient coordinates are

\[
(s^2,u,w).
\]

This proves that \(C\) is smooth and gives

\[
\pi_\Gamma^*N_{C/Z_{\mathrm{loc}}}
=N_{\widehat\Gamma/W}
\hookrightarrow L\oplus L^{-1}.
\]

The last injection is the elementary transform induced by the four blowups. Since \(L\) is nontrivial of degree zero, both summands have no global sections. Thus \(H^0(N_C)=0\). Crepancy and adjunction give \(\deg N_C=-2\), and splitting on \(\mathbf P^1\) yields

\[
\boxed{N_{C/Z_{\mathrm{loc}}}\simeq
\mathcal O(-1)\oplus\mathcal O(-1).}
\tag{16}
\]

The curve therefore has a local contraction to a single ordinary double point. Each exceptional divisor meets it once:

\[
E_iC=1,\qquad
\left(\frac12\sum_{i=1}^4E_i\right)C=2.
\tag{17}
\]

The first equality makes the curve numerically primitive locally; the second is compatible with the actual half-branch line bundle of the double cover. The connected lift of \(C\) is the elliptic curve \(\Gamma\), rather than a pair of rational curves.

This is not a compact rank-one quotient endpoint. Its fixed curves are affine, and no global complete-map realization is asserted. It rules out an exclusion based only on the local symplectic cover and the parity of the branch divisor.

## Fixed-lattice supporting-height obstruction

The following formal family shows that lattice containment, reflection symmetry, and local flop congruences do not by themselves bound a supporting polarization.

Fix

\[
a=12,\qquad c_A=36,\qquad e=4,\qquad\delta_i=5,
\]

\[
\Lambda=\mathbb ZA+\sum_{i=1}^4\mathbb ZD_i+
\mathbb ZB,\qquad B=\frac12\sum_iD_i.
\tag{18}
\]

This includes the full branch half-sum. Its scalar free-source data can be

\[
d=24,\qquad c=12,\qquad s=5,\qquad
\sum_i\delta_i=20=4s.
\]

The lattice coordinates have \(x\in\mathbb Z\), with the \(y_i\) either all integral or all half-integral. Riemann–Roch is integral:

\[
\chi(xA+y)=2x^3+3x-5x\sum_i y_i^2\in\mathbb Z.
\tag{19}
\]

For every odd \(N\ge5\), set

\[
\mathcal C_N=\{x\ge N|y_i|\text{ for }1\le i\le4\}.
\tag{20}
\]

It is rational polyhedral, sign-symmetric, contains \(A\) in its interior, and has strictly positive cube at every nonzero point:

\[
F(x,y)\ge
\left(12-\frac{120}{N^2}\right)x^3>0.
\tag{21}
\]

Every nonzero integral boundary class has \(x\ge N\). Indeed, equality on a facet gives \(x=N|y_i|\); oddness of \(N\) excludes half-integral \(y_i\), and a nonzero integral \(y_i\) has absolute value at least one. Conversely \(P_N=NA+D_1\) is primitive and lies in a facet interior. Therefore

\[
\boxed{
\min_{\partial\mathcal C_N\cap\Lambda\setminus\{0\}}c_2P=36N,
\qquad
P^3\ge12N^3-120N
}
\tag{22}
\]

for every nonzero integral boundary class \(P\). The boundary height and volume diverge with all cubic and lattice data fixed.

The primitive integral dual facet functionals are

\[
\lambda_{i,\pm}=2x\pm2Ny_i.
\tag{23}
\]

They have value \(2\) on \(A\) and value \(\pm N\) on \(B\), so they are primitive for odd \(N\). Thus the formal wall curves even have fixed \(A\)-degree two.

Across any one facet, either local update

\[
F^+=F-\mu\lambda^3,\qquad
c^+=c+2\mu\lambda,\qquad \mu\in\{1,2\},
\]

preserves Riemann–Roch integrality. The cubic and its Hessian agree on the wall, and the Chern values agree there; positive cube and the Lorentz signature persist in a sufficiently small adjacent neighborhood. The choice \(\mu=2\) gives the numerical data of two homologous ordinary nodal curves, whose relation would allow simultaneous smoothing. Thus this formal obstruction does not depend on retaining the single-node exception.

No projective realization, effective cone, global chamber fan, or complete source topology is claimed. In particular, the fixed \(A\)-degree in (23) does not defeat bounds using actual Hilbert or Chow families. It shows exactly what the lattice and local wall formulas fail to encode.

## A geometric wall-degree bound from a containing surface

There is a concrete geometric input that the formal family omits.

**Proposition.** Suppose \(C\subset M\) is a \((-1,-1)\)-curve contained in a smooth surface \(S\in|mA|\). Set

\[
\alpha=A\cdot C,\qquad \beta_i=D_i\cdot C.
\]

Then

\[
\boxed{
\sum_i\frac{\beta_i^2}{\delta_i}
\le 2m^2\alpha+4m+\frac{2\alpha^2}{a}.
}
\tag{24}
\]

**Proof.** Put \(H=A|_S\), so \(H^2=ma\), and write \(d_i=D_i|_S\). The endpoint cubic gives

\[
Hd_i=0,\qquad d_id_j=-2m\delta_i\delta_{ij}.
\]

Adjunction on \(S\), or the normal sequence of \(C\subset S\subset M\), gives

\[
C^2_S=-m\alpha-2.
\]

Thus the \(H\)-orthogonal component \(C_\perp=C-\alpha H/(ma)\) has

\[
-C_\perp^2=m\alpha+2+\frac{\alpha^2}{ma}.
\]

The Hodge index theorem makes the intersection form negative definite on \(H^\perp\). Orthogonal projection to the span of the \(d_i\) yields

\[
\sum_i\frac{\beta_i^2}{2m\delta_i}
\le -C_\perp^2,
\]

which is (24). \(\square\)

Such a smooth containing surface exists for sufficiently large \(m\), by generation of the ideal and conormal bundle of \(C\) and Bertini. A useful application requires control of how large \(m\) must be.

In rank two, if \(C\) defines a big boundary ray, an integral class on that ray is

\[
P_0=|\beta_1|A-\operatorname{sgn}(\beta_1)\alpha D_1.
\]

Its primitive generator \(P\) therefore satisfies

\[
x(P)\le|\beta_1|,\qquad
P^3\le a|\beta_1|^3,
\]

so (24) gives an explicit supporting-volume bound in terms of \(a,\delta_1,\alpha,m\). This is conditional geometric control; it is not uniform in the source volume.

For the formal family (18)–(23), an actual curve with the displayed degrees would have \(\alpha=2\) and \(\sum_i\beta_i^2/\delta_i=4N^2/5\). Equation (24) then forces

\[
\frac{4N^2}{5}\le4m^2+4m+\frac23.
\tag{25}
\]

Hence an actual realization would require the degree of a smooth containing surface to grow with \(N\). Uniform boundedness of such surfaces for actual bounded-degree curves would exclude this formal divergence. The missing geometric data are therefore explicit.

## Remaining step

The inherited lattice does not force a single exceptional curve to be primitive; the exact issue is the target torsion kernel (6). Even primitive curves satisfy all universal flop congruences. Reflection symmetry distributes curve classes among different walls, and the local symplectic quotient above allows a single primitive nodal curve.

There are nevertheless useful restrictions: a single ordinary flop returning to the same deformation class must satisfy (10), and in rank at least four any primitive flop leaves the factored cubic class altogether. The surface inequality (24) supplies a concrete way to bound actual wall degrees once containing surfaces and curve degree are controlled.

A uniform selection theorem still needs global information from the original rank-one complete map: either an exclusion of the single-node geometry, or quantitative control of actual contracted curves and their supporting polarizations. None of the local model or formal cone constructions is a Calabi–Yau counterexample to the original finiteness problem.
