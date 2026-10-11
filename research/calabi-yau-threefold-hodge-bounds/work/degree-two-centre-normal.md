# Degree-two centre and normal bundle

Research date: 2026-10-12. This note proves additional algebraic restrictions on a degree-two vertex of the original toric boundary-curve blowup class in [boundary-balance-cycle.md](boundary-balance-cycle.md). It does not assume that the ambient threefold is a projective-line bundle. The opposite-endpoint case has free rational blowup centres with trivial normal bundle. In the other case all host divisors lie on one toric ray line, and the actual logarithmic normal-residue extension on either bad double surface splits.

These are local restrictions on the remaining cycle problem. They do not exclude every cycle or identify the original class with a known construction of a toric degeneration.

## Setting

Let \(\overline V\) be a smooth complete toric threefold with full boundary \(\overline B\), lattice \(N\), and primitive ray vectors \(v_\rho\). Blow up pairwise disjoint smooth curves satisfying the original centre conditions: each lies in exactly one boundary divisor, is transverse to the remaining boundary, and avoids the boundary nodes on its containing surface. Let \((V,B)\) be the resulting pair, with exceptional divisors excluded from \(B\).

Suppose this pair occurs as a non-toric component of the semistable central fibre and has exactly two bad boundary surfaces, denoted \(S_+\) and \(S_-\). Write \(\overline D_+\), \(\overline D_-\) for their toric predecessors and \(v_+,v_-\) for the corresponding rays. A **host** is a toric boundary divisor \(\overline D\) containing at least one centre. Put

\[
w=v_++v_-.
\]

The degree-two conclusion of [boundary-balance-cycle.md](boundary-balance-cycle.md#bad-edge-degree) says that every centre meets precisely \(\overline D_+\) and \(\overline D_-\), once each, and has open part \(\mathbb C^*\). In particular it is a smooth rational curve.

Neither \(\overline D_+\) nor \(\overline D_-\) can itself be a host. Indeed, a centre in either one would need to meet at least two other distinct boundary divisors; both would become bad, whereas only the other listed bad surface is available.

## Ruling and fan relation

Fix a centre \(\Gamma\subset\overline D\), and let \(v_D\) be the host ray. The images \(u_+,u_-\) of \(v_+,v_-\) in

\[
N_D=N/\mathbb Z v_D
\]

are primitive opposite rays. Primitivity follows from the smoothness of the two-dimensional cones \(\langle v_D,v_\pm\rangle\). Hence

\[
u_-=-u_+,
\qquad
v_++v_-=k_Dv_D
\quad(k_D\in\mathbb Z).
\tag{1}
\]

The quotient \(N_D\to N_D/\mathbb Z u_+\) defines a toric morphism

\[
q_D:\overline D\longrightarrow\mathbb P^1.
\tag{2}
\]

To see regularity, the two opposite rays \(\mathbb R_{\ge0}u_+\) and \(\mathbb R_{\ge0}u_-\) divide the plane into two closed half-planes. Every cone of the surface fan lies in one of them; otherwise it would contain one of those existing rays in its interior. Its quotient image therefore lies in a cone of the fan of \(\mathbb P^1\).

The centre \(\Gamma\) is the closure of a translate of the one-dimensional subtorus with cocharacter \(u_+\). It is thus a fibre of (2) over the dense torus. In particular

\[
\Gamma^2_{\overline D}=0,
\qquad
N_{\Gamma/\overline D}\simeq\mathcal O_{\mathbb P^1}.
\tag{3}
\]

For any toric character, the degree of its principal divisor on \(\Gamma\) is zero. Equivalently, the usual toric numerical relation is

\[
\sum_\rho(\overline D_\rho\cdot\Gamma)v_\rho=0.
\]

The only nonzero terms can be the host and the two endpoints. The latter degrees are both one. Comparing with (1) gives

\[
\overline D\cdot\Gamma=-k_D.
\tag{4}
\]

This use of the divisor intersection formula remains valid for the host divisor containing \(\Gamma\): its intersection degree means the degree of its restricted line bundle.

## Normal bundle

The toric open neighbourhood formed by the affine charts whose cones contain \(v_D\) is the total space of \(N_{\overline D/\overline V}\). Indeed, quotienting those cones by \(v_D\) gives the fan of \(\overline D\); their integral lifts give the transition monomials of this line bundle. The zero section is \(\overline D\). Consequently the normal sequence for \(\Gamma\subset\overline D\subset\overline V\) splits. Combining (3) and (4),

\[
\boxed{
N_{\Gamma/\overline V}
\simeq
\mathcal O_{\mathbb P^1}\oplus
\mathcal O_{\mathbb P^1}(-k_D).
}
\tag{5}
\]

The exceptional divisor of its blowup is therefore the Hirzebruch surface

\[
E_\Gamma\simeq\mathbb F_{|k_D|}.
\tag{6}
\]

There are two distinct cases.

* If \(w=0\), then \(v_-=-v_+\) and every \(k_D=0\). Every centre has normal bundle \(\mathcal O\oplus\mathcal O\), and every exceptional divisor is \(\mathbb P^1\times\mathbb P^1\). In particular the centres are free rational curves in the toric predecessor. This does not assert a global projective-line bundle structure on \(\overline V\) or \(V\).
* If \(w\ne0\), then every host ray is parallel to \(w\). There are at most two hosts, with primitive vectors \(u\) and \(-u\). If both occur, their nonzero coefficients \(k_D\) in (1) have opposite signs. The assertion is “at most two opposite hosts,” not “at most one host.”

For example, the ray configuration of \(\mathbb F_k\times\mathbb P^1\), with endpoints \(e_1\) and \(-e_1+ke_3\), admits hosts in the directions \(e_3\) and \(-e_3\). Their coefficients are \(k\) and \(-k\), respectively. This is local component geometry; no semistable gluing of these components is asserted.

## Logarithmic section

There is also a direct formula valid in either case. Identify the global toric logarithmic one-forms with \(M_\mathbb C\), where \(M=\operatorname{Hom}(N,\mathbb Z)\). Then

\[
H^0(V,\Omega_V^1(\log B))
=
\{m\in M_\mathbb C:
\langle m,v_D\rangle=0
\text{ for every host }D\}.
\tag{7}
\]

Here a logarithmic form on the blowup descends away from the centres and extends over their codimension-two loci on the toric predecessor. It is consequently a toric character differential. Near a centre, take coordinates with host \(x=0\) and centre \(x=y=0\). In the chart \(x=uy\),

\[
d\log x=d\log u+d\log y.
\]

The strict host is \(u=0\), whereas the exceptional divisor \(y=0\) is excluded from the boundary. Thus the coefficient of \(d\log x\), which is \(\langle m,v_D\rangle\), must vanish. This condition is sufficient as well. Transverse intersections with the other boundary divisors impose no additional condition.

Now suppose \(w\ne0\), and choose a primitive vector \(u\) on the host line. Equation (7) gives

\[
h^0(V,\Omega_V^1(\log B))=2.
\tag{8}
\]

Consider either bad surface \(S=S_+\) or \(S_-\), with its triple boundary \(C\). It is obtained from its toric predecessor by internal point blowups on the boundary curves whose rays are the images of the hosts. These images lie on the single line generated by the image of \(u\). The same local calculation in dimension two gives

\[
h^0(S,\Omega_S^1(\log C))=1.
\tag{9}
\]

Write \(E=\Omega_V^1(\log B)|_S\). Its normal-residue sequence is

\[
0\longrightarrow\Omega_S^1(\log C)
\longrightarrow E
\xrightarrow{\operatorname{res}_S}\mathcal O_S
\longrightarrow0.
\tag{10}
\]

The cone generated by \(v_+\) and a host ray is smooth. There is therefore an integral character \(m\in M\) with

\[
\langle m,u\rangle=0,
\qquad
\langle m,v_+\rangle=1.
\]

The logarithmic form \(d\log\chi^m\) extends over every centre by (7). Its restriction to \(S_+\) has residue one and splits (10). On \(S_-\), relation (1) gives residue minus one, so its negative supplies a splitting there as well. In particular

\[
\boxed{
w\ne0
\quad\Longrightarrow\quad
E\simeq\Omega_S^1(\log C)\oplus\mathcal O_S,
\qquad h^0(S,E)=2.
}
\tag{11}
\]

The splitting form has integral boundary residues, so it also splits the normal-residue quotient in the integral boundary transport lattice. Equivalently, the logarithmic Atiyah class of \(N_{S/V}\) vanishes. The restriction map from the two-dimensional space in (8) to \(H^0(S,E)\) is an isomorphism: it is injective by evaluation in the toric logarithmic frame along the generic point of the surface, and both dimensions are two.

## Meridian and charge

Let \(n\) be the number of centres on \(V\). Every centre contributes one internal point blowup on each bad endpoint surface, so

\[
\boxed{\kappa(S_+)=\kappa(S_-)=n.}
\tag{12}
\]

This holds in both cases of (5). Since \(\kappa(S)\) is intrinsic to the double-surface pair, two degree-two vertices joined by a bad edge have the same number of centres. Thus this number is constant around every connected component of a bad graph all of whose vertices have degree two.

There is a sharper transport statement in the nonzero case. Let \(\mathscr E_C\) be the rank-three integral boundary local system defined by evaluating \(E\) along the rational boundary cycle, as in [log-meridian-normal-monodromy.md](log-meridian-normal-monodromy.md). Then its monodromy is integrally conjugate, up to reversing the meridian, to

\[
\boxed{
\begin{pmatrix}
1&n&0\\
0&1&0\\
0&0&1
\end{pmatrix}.
}
\tag{13}
\]

For the rank-two surface transport, an internal blowup on a boundary ray changes the toric identity transport by the elementary positive shear in that primitive ray direction. This follows directly by decreasing that boundary self-intersection by one in the boundary residue recurrence. The shears for opposite primitive ray vectors are identical. All \(n\) point blowups here occur on one ray line, so the shear factors commute and add to exponent \(n\). Equation (11), with its integral residue-one form, supplies the third trivial summand. In particular a regular unipotent Jordan block of size three cannot occur for these nonzero-\(w\) endpoint surfaces.

The parameter \(k_D\), which determines (5), does not enter the integral conjugacy type (13). Without the toric-link hypothesis, (13) is a statement about the boundary local system itself. If the edge link lies in the toric region, it is exactly the meridian of the toric local system used in the Hodge-localization argument. No identification with a loop in the toric region is asserted when that link hypothesis fails.

## Remaining gluing problem

The semistable normal equation on a double surface remains

\[
N_{S/V}\otimes N_{S/V'}\simeq\mathcal O_S(-C).
\tag{14}
\]

Because neither endpoint is a host, its normal bundle on either side is the pullback of the corresponding toric divisor normal bundle. In particular its degree is zero on every exceptional curve of that side's internal point blowdown. The blowdown systems from the two sides need not agree. Their comparison, subject to (14) and a global polarization, is an actual remaining compatibility problem.

Even when all vertices of a cycle have \(w\ne0\), (11) supplies compatible two-dimensional section spaces only along the bad double surfaces. Additional good intersections and transport through the toric complement can impose further conditions. The local splitting does not supply a global invariant subspace of the complement representation.

When \(w=0\), the host rays can span more than a line. Formula (7) need not supply a residue-one form at an endpoint, despite the trivial normal bundles of the blowup centres. Thus the proof of (11) does not extend to that case. The separate obstruction for actual globally split scrolls in [cyclic-scroll-normal-obstruction.md](cyclic-scroll-normal-obstruction.md) remains a proper subcase. Neither a global ruling nor a universal obstruction to the original degree-two cycles has been proved here.

[surface-blowdown-matching.md](surface-blowdown-matching.md) now proves that both interface normals must be non-nef and classifies the second blowdown for ray-line-aligned centres, excluding the nonzero-\(w\) two-host case. Actual compatible local pairs occur in [elementary-transform-interface.md](elementary-transform-interface.md) and the unaligned [cremona-pentagon-interface.md](cremona-pentagon-interface.md). [ample-degree-transport.md](ample-degree-transport.md) shows that fixed local logarithmic charge does not bound their common ample boundary degree or exceptional-curve degree. These interfaces still require full boundary gluing and semistable smoothing; they do not close the global cycle problem.
