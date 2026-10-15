# Integral transport of the finite end-monodromy obstruction

Date: 2026-10-16. Batch 32 exploration. These are new author deductions awaiting independent review. The [batch 31 fundamental-group theorem](primitive-tale-fundamental-group.md) is retained without re-audit. All support hypotheses below concern the original manifold.

## Result

Primitive compact transport does not currently remove the finite-monodromy obstruction. There is an exact description of the information it loses.

Let \(W\) be a compact core of the original nonflat quartic TALE primitive limit, with connected boundary \(Y\). The retained results give

\[
H^2(W,Y;\mathbb Z)=H_4(W;\mathbb Z)=0,
\qquad H_1(W,Y;\mathbb Z)=0.
\tag{1}
\]

For an exhaustion embedding \(W\hookrightarrow X_i\), let

\[
V_i=X_i\setminus\operatorname{int}W,
\qquad
D_i=\operatorname{coker}\left(
H^2(X_i;\mathbb Z)\longrightarrow H^2(V_i;\mathbb Z)
\right).
\tag{2}
\]

The restriction in (2) is injective. For every positive integer \(m\), the integral transport sequence gives

\[
\boxed{
0\longrightarrow D_i[m]\longrightarrow
H_3(W;\mathbb Z)[m]\longrightarrow
H_3(X_i;\mathbb Z)[m].
}
\tag{3}
\]

Here \(A[m]=\ker(m:A\to A)\), and the last arrow is induced by inclusion. Thus ambient torsion vanishing would identify the bubble torsion with \(D_i[m]\); it would not force that torsion to vanish.

In the rank-one polarization setting, the torsion of \(D_i\) has two explicit sources: extra torsion one-cycles of the exterior, and divisibility of the restricted primitive polarization in the exterior cohomology lattice. Neither is controlled by unbounded cubic degree. A smooth family below realizes this failure while satisfying rank-one integral degree-two cohomology, arbitrarily large primitive cubic, \(H_4(W;\mathbb Z)=0\), and torsion-free ambient cohomology. It is a comparison for the transport mechanism, not a Kähler or TALE counterexample.

## Which middle torsion carries the monodromy

Write \(T^\vee=\operatorname{Hom}(T,\mathbb Q/\mathbb Z)\) for a finite abelian group. Define

\[
K=\ker\left(H_1(Y;\mathbb Z)\longrightarrow H_1(W;\mathbb Z)\right),
\qquad
C=\operatorname{coker}\left(H_2(Y;\mathbb Z)\longrightarrow H_2(W;\mathbb Z)\right).
\tag{4}
\]

Poincaré–Lefschetz duality and the universal coefficient theorem give

\[
H_2(W,Y;\mathbb Z)
\simeq H^4(W;\mathbb Z)
\simeq \operatorname{Tor}H_3(W;\mathbb Z)^\vee.
\tag{5}
\]

The last identification uses \(H_4(W;\mathbb Z)=0\). In particular, the relative group is finite. The homology sequence of the pair, together with (1), now gives

\[
0\longrightarrow C\longrightarrow H_2(W,Y;\mathbb Z)
\longrightarrow K\longrightarrow0.
\]

Dualizing finite groups yields

\[
0\longrightarrow K^\vee\longrightarrow
\operatorname{Tor}H_3(W;\mathbb Z)
\longrightarrow C^\vee\longrightarrow0.
\tag{6}
\]

The monodromy obstruction belongs specifically to the first subgroup in (6). Let

\[
a\in H^1(Y;\mathbb Z/m),\qquad
\eta=\delta_m a\in H^2(W,Y;\mathbb Z/m).
\tag{7}
\]

For the finite torus monodromy, \(m\in\{2,3,4,6\}\). The coefficient Bockstein is injective by (1), and identifies the obstruction with

\[
t:=\beta_{W,Y}\eta
\in H^3(W,Y;\mathbb Z)[m]
\simeq H_3(W;\mathbb Z)[m].
\tag{8}
\]

If \(b=\beta_Ya\in\operatorname{Tor}H^2(Y;\mathbb Z)\), naturality of the two connecting maps gives

\[
t=\pm\delta_{\mathbb Z}b.
\tag{9}
\]

Under duality, this is the image in \(H_3(W;\mathbb Z)\) of the boundary three-cycle \(\operatorname{PD}_Y(b)\). Equivalently, for \(z\in H_2(W,Y;\mathbb Z)\), the torsion linking evaluation is

\[
\lambda_W(t,z)=\frac{a(\partial z)}m\pmod{\mathbb Z},
\tag{10}
\]

up to the fixed orientation convention. To see the formula, use \(H_1(W,Y;\mathbb Z)=0\) to identify \(H^2(W,Y;\mathbb Z/m)\) with \(\operatorname{Hom}(H_2(W,Y;\mathbb Z),\mathbb Z/m)\); the connecting class evaluates on a relative chain by evaluation of \(a\) on its boundary. The Bockstein inserts \(\mathbb Z/m\) in \(\mathbb Q/\mathbb Z\) by division by \(m\).

Consequently,

\[
t\in K^\vee,
\qquad
\operatorname{ord}(t)=|a(K)|.
\tag{11}
\]

This refines the statement that some \(2\)- or \(3\)-primary middle torsion is necessary. The relevant part is exactly the dual of the boundary one-cycles killed inside the core. Unrelated middle torsion does not obstruct extension of this monodromy.

There is also an integral line-bundle formulation:

\[
\eta=0
\quad\Longleftrightarrow\quad
b\in\operatorname{res}\operatorname{Tor}H^2(W;\mathbb Z).
\tag{12}
\]

Indeed, (8)–(9) reduce the assertion to exactness of the integral pair sequence. The restriction \(H^2(W;\mathbb Z)\to H^2(Y;\mathbb Z)\) is injective by (1); therefore a class restricting to the torsion class \(b\) must itself be torsion. The class \(b\) is the first Chern class of the flat complex line associated with the cyclic monodromy character. Extending that torsion Chern class is equivalent to extending the character in this setting. No extension of the asymptotic vertical distribution has been proved.

## The exterior is the exact transport kernel

Suppress the index \(i\). Excision identifies \(H^*(X,V;\mathbb Z)\) with \(H^*(W,Y;\mathbb Z)\). The integral pair sequence contains

\[
0\longrightarrow H^2(X;\mathbb Z)
\longrightarrow H^2(V;\mathbb Z)
\longrightarrow H^3(W,Y;\mathbb Z)
\longrightarrow H^3(X;\mathbb Z).
\tag{13}
\]

The initial zero is precisely \(H^2(W,Y;\mathbb Z)=0\). Thus (13) injects \(D\) into \(H^3(W,Y;\mathbb Z)\). Taking the subgroups killed by \(m\) and using duality proves (3). Extension by zero in cohomology corresponds to ordinary inclusion on the dual compact homology cycles.

The same phenomenon can be seen before taking the Bockstein. Set

\[
\alpha=e_m\eta\in H^2(X;\mathbb Z/m).
\]

For the decomposition \(X=W\cup_YV\), this class is the Mayer–Vietoris connecting image of \(a\), up to sign. Hence

\[
\alpha=0
\quad\Longleftrightarrow\quad
a\in\operatorname{res}H^1(W;\mathbb Z/m)
+\operatorname{res}H^1(V;\mathbb Z/m).
\tag{14}
\]

A character that fails to extend over \(W\) can extend over \(V\), after subtracting a character from \(W\). Its transported obstruction then vanishes. This is a concrete loss of information, not an issue resolved by increasing the exhaustion index.

The transported class satisfies

\[
\beta_X\alpha=e_{\mathbb Z}t,
\qquad \alpha^2=0.
\tag{15}
\]

For the second identity, \(\eta\) maps to zero in \(H^2(W;\mathbb Z/m)\) by exactness. Its relative square is the relative product with that ordinary image, hence zero; extension preserves cup products.

If one additionally assumes \(H^2(X;\mathbb Z)=\mathbb Z h\) and \(H^3(X;\mathbb Z)[m]=0\), then \(\alpha=r\bar h\). Equation (15) gives only

\[
r^2\bar h^2=0,
\qquad m\mid r^2\int_Xh^3.
\tag{16}
\]

These are finite congruences. They do not give the integer equality with a fixed nonzero cubic used in [the original support argument](primitive-collapse-support.md). In the low-Chern branch \(c_2(X)h=12\), Riemann–Roch gives \(\chi(X,h)=h^3/6+1\), so \(6\mid h^3\). The elementary mod-two and mod-three cubic congruences are therefore particularly ineffective here. Even when (16) forces \(\alpha=0\), equation (14) remains available to absorb a nonzero core obstruction.

Ambient Brauer torsion cannot silently be excluded either. [Batyrev–Kreuzer, introduction, pages 1–2](https://arxiv.org/pdf/math/0505432#page=2) identify the Brauer group with \(\operatorname{Tor}H^3(X;\mathbb Z)\) and exhibit simply connected projective Calabi–Yau threefolds with nonzero groups of orders two and three. Simple connectedness removes degree-two torsion, not this middle torsion.

## Exterior polarization divisibility and extra one-cycles

Now assume the actual compact hypotheses

\[
H^2(X;\mathbb Z)/\operatorname{tors}=\mathbb Z h,
\qquad b_1(X)=0.
\tag{17}
\]

Let \(A=\operatorname{Tor}H^2(X;\mathbb Z)\), \(T_V=\operatorname{Tor}H^2(V;\mathbb Z)\), and let \(\nu\ge1\) be the divisibility of \(h|_V\) in the free group \(H^2(V;\mathbb Z)/\operatorname{tors}\). The class has nonzero free image because the restriction in (13) is injective. Elementary finitely generated abelian-group algebra gives

\[
0\longrightarrow T_V/\operatorname{res}A
\longrightarrow \operatorname{Tor}D
\longrightarrow\mathbb Z/\nu\longrightarrow0.
\tag{18}
\]

For completeness, first quotient \(H^2(V;\mathbb Z)\) by \(\operatorname{res}A\). In its free part write \(h|_V=\nu u\) for a primitive vector \(u\). Quotienting by the full class \(h|_V\), including its possible torsion component, leaves the old torsion as a subgroup and adds a cyclic quotient of order \(\nu\). This proves (18); the extension need not split.

There is a homological description of the first term. The pair sequence shows that \(H^1(X;\mathbb Z)\to H^1(V;\mathbb Z)\) is surjective, so \(H_1(V;\mathbb Z)\) is finite. Excision and \(H_1(W,Y;\mathbb Z)=0\) also give a surjection \(H_1(V;\mathbb Z)\to H_1(X;\mathbb Z)\). Thus

\[
T_V/\operatorname{res}A
\simeq
\ker\left(H_1(V;\mathbb Z)\longrightarrow H_1(X;\mathbb Z)\right)^\vee.
\tag{19}
\]

Equations (3), (18), and (19) isolate three possible carriers of a nonzero monodromy obstruction at a prime \(p\in\{2,3\}\):

* Ambient Brauer \(p\)-torsion.
* Extra \(p\)-torsion one-cycles of the exterior that die in \(X\).
* Divisibility of \(h|_V\) by \(p\) in the exterior free cohomology lattice.

In particular, suppose for one sufficiently large exhaustion embedding that the ambient Brauer group and the kernel in (19) have no \(2\)- or \(3\)-primary torsion, and \(\gcd(\nu,6)=1\). Then (3) and (18) imply that \(H_3(W;\mathbb Z)\) has no such torsion. The finite end monodromy extends, and the retained theorem gives virtually \(\mathbb Z^2\) fundamental group. This is a sufficient new hypothesis, not a consequence of the available primitive degree argument.

When \(H^2(X;\mathbb Z)=\mathbb Z h\), a simpler sufficient package is torsion-free \(H_1(V;\mathbb Z)\), primitive \(h|_V\), and absence of ambient Brauer torsion at the relevant primes. Under (17), the first condition makes \(H_1(V;\mathbb Z)=0\). No condition on a finite cover of \(M\) has been substituted for these conditions on the original embedding.

## A smooth family where all of the torsion is lost

The following construction disproves the corresponding inference from smooth integral transport and primitive cubic growth alone.

Embed \(\mathbb{RP}^2\) smoothly in \(S^4\), and let \(N\) be a closed tubular neighborhood. One explicit embedding sends the line through a unit vector \(x\in\mathbb R^3\) to the normalized traceless symmetric matrix

\[
\sqrt{\frac32}\left(xx^{\mathsf T}-\frac13I\right)
\in S^4\subset\operatorname{Sym}^2_0(\mathbb R^3).
\tag{20}
\]

Thus \(N\simeq\mathbb{RP}^2\). For each \(d>0\), choose a rank-two \(SU(2)\) bundle \(E_d\to S^4\) with

\[
c_2(E_d)=-d u,
\qquad \int_{S^4}u=1,
\]

and set \(X_d=\mathbb P(E_d)\). Such bundles are obtained by clutching along \(S^3\) using a map to \(SU(2)\simeq S^3\) of the appropriate degree. Let \(h=c_1(\mathcal O_{\mathbb P(E_d)}(1))\). The projective bundle relation and Leray–Hirsch give

\[
H^*(X_d;\mathbb Z)
\simeq\mathbb Z[h,u]/(u^2,h^2-du),
\qquad |h|=2,\quad |u|=4,
\tag{21}
\]

where \(u\) denotes its pullback. In particular,

\[
H^2(X_d;\mathbb Z)=\mathbb Z h,
\qquad H^3(X_d;\mathbb Z)=0,
\qquad \int_{X_d}h^3=d.
\tag{22}
\]

All integral cohomology groups of \(X_d\) are torsion-free, and \(X_d\) is simply connected.

The bundle \(E_d|_N\) is trivial because \(N\) retracts onto a two-dimensional complex and \(BSU(2)\) is three-connected. Therefore the same smooth core

\[
W=N\times S^2
\tag{23}
\]

embeds in every \(X_d\) as the inverse image of \(N\). Künneth gives

\[
\pi_1(W)=\mathbb Z/2,
\quad H_2(W;\mathbb Z)=\mathbb Z,
\quad H_3(W;\mathbb Z)=\mathbb Z/2,
\quad H_4(W;\mathbb Z)=0.
\tag{24}
\]

The restricted integral class \(h\) has period one on the \(S^2\) factor; no ample-line-bundle assertion is being made. Also \(H^2(W,Y;\mathbb Z)=0\) and \(H_1(W,Y;\mathbb Z)=0\). Thus this example retains the integral core vanishings, a positive primitive two-period, finite fundamental group, and the unbounded ambient primitive cubic.

Let \(\xi\) generate \(H^2(N,\partial N;\mathbb F_2)=\mathbb F_2\). Its extension to \(S^4\) is zero because \(H^2(S^4;\mathbb F_2)=0\); consequently its ordinary restriction to \(N\) is zero. The pullback

\[
\eta=\operatorname{pr}_N^*\xi
\in H^2(W,Y;\mathbb F_2)
\]

is nonzero and lies in the image of \(H^1(Y;\mathbb F_2)\) under the connecting map. Its Bockstein generates \(H_3(W;\mathbb Z)=\mathbb Z/2\). Naturality with the bundle projection gives

\[
e_2\eta=\pi^*(e_2\xi)=0
\quad\text{in }H^2(X_d;\mathbb F_2).
\tag{25}
\]

Thus a nonzero character-extension obstruction and its torsion three-cycle disappear in every ambient manifold, for every value of \(d\).

The exterior formula identifies the carrier explicitly. If \(C_0=S^4\setminus\operatorname{int}N\), Alexander duality gives \(H_1(C_0;\mathbb Z)=\mathbb Z/2\). The exterior \(V_d=\pi^{-1}(C_0)\) has the same first homology, because its fiber is simply connected. Leray–Hirsch gives \(H^2(V_d;\mathbb Z)=\mathbb Z h\oplus\mathbb Z/2\), so

\[
D_d\simeq\mathbb Z/2,\qquad \nu_d=1.
\tag{26}
\]

The missing class comes entirely from an exterior one-cycle; even primitive exterior polarization does not remove it.

This construction does not equip \(X_d\) or \(\operatorname{int}W\) with the required Calabi–Yau metrics or complex structures. It also does not have the required TALE end: for the standard embedding, \(\partial N\) is the quaternion space \(S^3/Q_8\), so \(Y=(S^3/Q_8)\times S^2\) has finite fundamental group. See [Katanaga–Saeki, *Embeddings of quaternion space in* \(S^4\), abstract](https://www.austms.org.au/Publ/JAustMS/V65P3/abs/h38/). A quartic TALE end has a finite-index \(\mathbb Z^2\) subgroup. The comparison proves a limitation of the transport data; it does not produce a finite-fundamental-group primitive TALE bubble.

## Remaining geometric input

The finite alternative is reduced more sharply, but remains open. The original compact support theorem kills integral four-cycle homology; it does not kill the boundary-linked middle torsion in (6). Compact transport then loses exactly the exterior cokernel in (3), and the primitive degree supplies no bound for either constituent in (18).

A successful continuation can therefore target extension of the monodromy line class in (12), injectivity on its particular boundary-linked three-cycle, or the exterior homology and polarization conditions in (18)–(19). Proving ambient Brauer torsion-freeness alone would still leave an explicit unresolved exterior obstruction.
