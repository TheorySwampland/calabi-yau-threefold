# Surface blowdown matching

Research date: 2026-10-12. This note addresses the remaining two-sided surface problem in [degree-two-centre-normal.md](degree-two-centre-normal.md). When one side's internal point blowups lie on a single toric ray line, the semistable normal equation forces the other side's exceptional curves to be the complementary components of the same ruled fibres. Applied to the original degree-two component class, this excludes the nonopposite-endpoint case with centres on both opposite hosts and forces additional ambient fan rays in the surviving one-host case.

The argument does not assume a global scroll, a standard affine discriminant, or a bound on the toric fan. It is a local compatibility theorem, not a universal obstruction to degree-two cycles.

## Two exceptional systems

Let \((S,C)\) be a smooth rational anticanonical surface pair, with \(C\) a reduced simple normal crossing cycle. Suppose

\[
\pi_a:(S,C)\longrightarrow(\overline S_a,\overline C_a),
\qquad a=1,2,
\]

are blowups of smooth complete toric surface pairs at distinct smooth boundary points, with exceptional curves excluded from \(C\). Write their exceptional systems as \(E_1,\ldots,E_n\) and \(F_1,\ldots,F_n\), with \(n\ge1\). The two numbers agree: each is \(e(S\setminus C)\). Curves within either system are pairwise disjoint.

Assume line bundles \(L_1,L_2\) satisfy

\[
L_1\cdot E_i=0,
\qquad L_2\cdot F_j=0,
\qquad L_1+L_2=-C
\quad\text{in }\operatorname{Pic}(S).
\tag{1}
\]

Additive notation denotes tensor product. In the original degeneration class, \(L_a=N_{S/V_a}\). Neither endpoint is a host for a centre, so these normal bundles are pullbacks from their respective toric predecessors; the last equation is precisely the semistable normal matching condition.

Adjunction gives \(C\cdot E_i=C\cdot F_j=1\). Therefore

\[
\boxed{
L_1\cdot F_j=-1,
\qquad L_2\cdot E_i=-1.
}
\tag{2}
\]

Consequently neither normal class can be nef. In particular a numerically trivial endpoint normal cannot be matched to a positive endpoint in the original component class. No positivity assumption on \(C\) is required. Also no curve can belong to both exceptional systems, since (1) would then give \((-C)\cdot E_i=0\), contrary to \(C\cdot E_i=1\).

Put

\[
m_{ij}=E_i\cdot F_j\ge0,
\qquad G_j=\pi_1(F_j).
\]

Since \(F_j\) is not contracted by \(\pi_1\), \(G_j\) is an irreducible curve not contained in the toric boundary. The usual blowup intersection identities give

\[
\begin{aligned}
\pi_1^*G_j&=F_j+\sum_i m_{ij}E_i,\\
G_j^2&=-1+\sum_i m_{ij}^2,\\
\overline C_1\cdot G_j&=1+\sum_i m_{ij},\\
G_j\cdot G_{j'}&=\sum_i m_{ij}m_{ij'}\qquad(j\ne j').
\end{aligned}
\tag{3}
\]

If \(L_1=\pi_1^*A_1\), equation (2) becomes \(A_1\cdot G_j=-1\). Formula (3) is valid even when the image curve acquires a singularity at a blown-down point.

## Classification on one ray line

Suppose all points blown up by \(\pi_1\) lie on toric boundary components whose primitive ray vectors belong to a single line \(\mathbb R u\), for a primitive vector \(u\). Thus there is one such component, or two components with opposite rays. Then:

1. The fan of \(\overline S_1\) contains both rays \(u\) and \(-u\), and the quotient by \(\mathbb Zu\) gives a toric ruling \(q:\overline S_1\to\mathbb P^1\).
2. All \(n\) blown-up points lie on distinct fibres of \(q\) over its dense torus.
3. After reindexing, \(F_i\) is the strict transform of the fibre through the point of \(E_i\). In particular

\[
\boxed{
E_i\cdot F_j=\delta_{ij},
\qquad F_i=f-E_i,
\qquad L_1\cdot f=L_2\cdot f=-1,
}
\tag{4}
\]

where \(f\) is the pullback class of a ruling fibre. Thus the second exceptional system is uniquely determined by the first toric model and its blown-up points. Its contraction is the elementary transformation exchanging the two components of each affected ruled fibre.

**Proof.** Fix \(F=F_j\) and its image \(G\). The exceptional curve \(F\) meets \(C\) transversally once, at the smooth part of exactly one component \(C_{\rho_0}\). For each toric boundary curve \(\overline C_\rho\),

\[
G\cdot\overline C_\rho
=F\cdot C_\rho+
\sum_{i:\,\pi_1(E_i)\in\overline C_\rho}E_i\cdot F.
\tag{5}
\]

All terms in the sum occur on the line \(\mathbb R u\). The toric balancing relation, obtained by intersecting character principal divisors with \(G\), is

\[
\sum_\rho (G\cdot\overline C_\rho)u_\rho=0.
\tag{6}
\]

The one contribution from \(F\cdot C\) has vector \(u_{\rho_0}\) and coefficient one. Hence (6) forces \(u_{\rho_0}\) onto \(\mathbb R u\) as well. All boundary intersections of \(G\) therefore occur on this line. Both opposite rays must be present and met, because a positive combination of only one nonzero ray cannot vanish.

Choose a primitive toric character perpendicular to \(u\). On the normalization of \(G\), its divisor has degree contributions only from these two boundary rays, where the character has order zero. The character is thus a nonzero constant. It follows that \(G\) is the closure of a fibre of the primitive torus character, a translate of \(\mathbb C^*\).

The two opposite fan rays make the quotient to \(\mathbb P^1\) a toric morphism: each cone lies on one side of their common line. The curve \(G\) is a fibre over the dense torus, hence is smooth and meets each of the two boundary sections once. This argument also rules out a singular or tangent image at a blown-down point; smoothness of the image was not assumed. Consequently

\[
\overline C_1\cdot G=2,
\qquad \sum_i E_i\cdot F=1
\tag{7}
\]

by (3). Thus every \(F_j\) meets exactly one \(E_i\), once. Two different \(F_j\)'s cannot meet the same \(E_i\): their images would both be the unique ruling fibre through \(\pi_1(E_i)\), and their strict transforms would coincide. There are \(n\) curves in each system, so the assignment is a bijection.

If two blown-up points lay on the same fibre, its strict transform would meet both corresponding exceptional curves, contradicting (7) for the curve assigned to either point. Hence the points lie on distinct fibres and \(F_i=f-E_i\). Finally (2) and \(L_1E_i=0\) give \(L_1f=-1\). Since \(C\cdot f=2\), matching gives \(L_2f=-1\) as well. This proves (4).

The ruling survives both blowdowns. On \(S\), its affected fibres are the reduced unions \(E_i\cup F_i\), and either contraction replaces one component by a smooth point of the surviving component. Thus this classification identifies the actual exceptional curves, not merely an abstract lattice isometry.

## Consequence for an ambient component

Return to an original degree-two component \(V\), with endpoint toric rays \(v_+,v_-\) and host rays as in [degree-two-centre-normal.md](degree-two-centre-normal.md). Suppose

\[
w=v_++v_-\ne0.
\]

Every host ray lies on one ambient line, with at most the two primitive possibilities \(u,-u\). On either endpoint surface, their quotient rays also lie on one line. The classification above therefore applies to its actual adjacent component, whether or not that adjacent component itself has nonopposite endpoint rays.

If centres used both opposite ambient hosts, the toric ruling on either endpoint surface would join the boundary rays coming from \(u\) and \(-u\). A general fibre \(\overline f\) of this ruling has numerical relation in the ambient lattice

\[
u+(-u)+
(N_{\overline S/\overline V}\cdot\overline f) v_\pm=0.
\]

Thus its normal degree is zero. Blowup does not change the normal bundle's degree on the general fibre, whereas (4) requires degree minus one. This is a contradiction. Hence

\[
\boxed{
\text{A realizable degree-two vertex with }w\ne0
\text{ has exactly one host divisor.}
}
\tag{8}
\]

The same argument rules out an endpoint adjacent to both opposite ambient host-direction rays even if only one of those divisors actually contains centres. For example, the local two-host possibility in \(\mathbb F_k\times\mathbb P^1\) does not supply a compatible positive semistable endpoint.

Let \(u\) now denote the unique actual host ray. On the endpoint \(\overline S_+\), the ruling's opposite boundary ray has a unique ambient lift \(r_+\) adjacent to \(v_+\). Smoothness makes the quotient rays primitive. Its general fibre meets the host and this opposite divisor once each, so toric numerical balancing gives

\[
u+r_++
(N_{\overline S_+/\overline V}\cdot\overline f_+)v_+=0.
\]

Using the forced normal degree minus one, and similarly at the other endpoint, yields

\[
\boxed{
r_+=v_+-u,
\qquad r_-=v_--u.
}
\tag{9}
\]

In particular these vectors must be primitive rays of the actual ambient fan, with the two-dimensional cones \(\langle v_+,r_+\rangle\) and \(\langle v_-,r_-\rangle\), in addition to the host cones. They are necessary fan conditions; no assertion that they determine the whole fan or force a global bundle is made.

## Common ample class and remaining scope

For any ample class \(H\) on the common surface, (4) gives

\[
H\cdot E_i>0,
\qquad H\cdot F_i>0,
\qquad
H\cdot E_i+H\cdot F_i=H\cdot f.
\tag{10}
\]

Thus each side uses a complementary positive part of the same fibre degree. This identity alone gives no bound on that degree and no contradiction. The elementary-transform configuration is the only possible matching in the aligned case; the existence of a compatible normal class and of global ample extensions still matters.

For endpoint blowups on several noncollinear boundary rays, (2) and (3) remain valid, but the classification proof fails at (6): the different ray contributions can balance a third direction. In particular the opposite-endpoint case \(v_-=-v_+\) can have host rays spanning more than a line. Its general two-sided blowdown problem is not resolved here.

The surviving one-host configurations must still satisfy normal matching, the complementary-fibre exchange, global polarization, and compatibility around the entire bad cycle. None of the results above proves that all those conditions can be met simultaneously, or that they cannot.
