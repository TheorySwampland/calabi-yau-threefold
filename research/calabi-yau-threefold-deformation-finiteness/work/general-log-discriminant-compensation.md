# Logarithmic discriminant and shared exceptional cost

Date: 2026-10-25. Status: a new discriminant inequality for arbitrary reduced divisors, a rational curve-cone consequence, an exact logarithmic surface identity, and a conditional shared-history compensation theorem. The theorem allows arbitrary intersection multiplicity at ordinary flop centers not contained in the exceptional support, provided that the old residue cycle misses every center and the initial logarithmic defect is nonnegative. These deductions await independent mathematical review. General canonical moving-part positivity, rational selection and unrestricted deformation finiteness remain unresolved.

Continuation: [central residue compensation](general-central-residue-compensation.md) proves that Chern-zero equality forces the initial shared moving part and total class to be nef when the initial support is SNC, its weighted logarithmic defect is nonnegative, and a finite directed ordinary-flop history ends nef. Residue along a center is allowed; other old residue components must avoid it. [Transverse residue transport](general-transverse-residue-transport.md) also admits strict compatible plane-branch product contacts. General noncentral residue debt and nonordinary zero-cost steps remain outside this equality-to-nef result.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\equiv0\), let \(L\) be nef and big, and let \(E\) be a reduced effective divisor. Put
\[
C=c_2(X)L,
\qquad e=EL^2,
\qquad R=\frac{e^2}{L^3}.
\tag{LC1}
\]
Then
\[
\boxed{3c_2(X)L+2LE^2+R\ge0.}
\tag{LC2}
\]
There is no smoothness, normality or log-canonicity assumption on \(E\). The proof uses a rank-three sheaf and retains the variance of its Harder–Narasimhan slopes.

There is a stronger intrinsic form of (LC2). Define the coherent sheaf
\[
\mathcal G_E=\Omega_X^1+\mathcal O_X\frac{df}{f},
\qquad
\mathcal F_E=\mathcal G_E^{**},
\tag{LC3}
\]
where \(f\) is a local reduced equation of \(E\). Let \(Z_E\) be the effective codimension-two cycle of \(\mathcal F_E/\mathcal G_E\), and set
\[
\Theta_E:=\frac16\Delta(\mathcal F_E)
=c_2(X)+\frac23E^2-[Z_E].
\tag{LC4}
\]
Here \(\Delta(\mathcal F)=2r c_2(\mathcal F)-(r-1)c_1(\mathcal F)^2\) for a rank-\(r\) sheaf. The refined estimate is
\[
\boxed{3\Theta_E L+R\ge0.}
\tag{LC5}
\]

If \(0\ne\alpha\) is nef, \(c_2(X)\alpha=0\), and \(\alpha\) is numerically trivial on every component of \(E\), then
\[
\boxed{\Theta_E\in\overline{\mathrm{NE}}(X)_{\mathbb Q},
\qquad \alpha\Theta_E=0.}
\tag{LC6}
\]
The notation in (LC6) means that the numerical curve class is rational and belongs to the closed cone of effective curves; it does not assert an effective rational cycle representative.

When \(E=\sum_iE_i\) has simple normal crossings, write
\[
D_i=(E-E_i)|_{E_i}.
\]
The correction and the surface pairing are explicit:
\[
\Theta_E=c_2(X)+\frac23\sum_iE_i^2
+\frac13\sum_{i<j}E_iE_j,
\tag{LC7}
\]
\[
\boxed{3\Theta_E E_i
=3e(E_i\setminus D_i)-(K_{E_i}+D_i)^2.}
\tag{LC8}
\]
Thus the relevant surface quantity for shared exceptional compensation is a logarithmic Bogomolov–Miyaoka–Yau defect, including the intersection boundary. Rationality of the individual exceptional surfaces does not ensure its nonnegativity.

There is also a complete conditional compensation statement. In the exact shared exceptional decomposition \(L=P_0+N_0\) below, suppose that a finite directed history makes \(P_0\) nef, every step is an ordinary Atiyah flop with center not contained in the current reduced support and disjoint from its residue cycle, and \(N_0\Theta_{E_X}\ge0\). Then
\[
\boxed{c_2(X)L\ge N_0\Theta_{E_X}\ge0.}
\tag{LC8a}
\]
The initial-defect assumption holds for a disjoint union of exceptional planes. There is no bound on the number of intersection points or on their multiplicities. The theorem proves positivity for these complete histories; its local cost can vanish, so it does not give an equality-to-nef assertion.

## Relation to the optimized pole inequality

Set \(N=\max\{0,-LE^2\}\). Equation (LC2) gives
\[
N\le\frac{3C+R}{2}.
\tag{LC9}
\]
The [earlier optimized pole bound](general-log-pole-wall-positivity.md) remains available:
\[
N\le2C+\sqrt{4C^2+8CR}.
\tag{LC10}
\]
The two estimates can be combined by taking their minimum. Equation (LC9) is particularly useful when \(R\) tends to zero: its limiting coefficient is \(3/2\), compared with \(4\) in (LC10). It is not uniformly stronger when \(R\) is large compared with \(C\); the older bound has square-root growth in that regime. In particular, (LC9) alone does not replace the earlier conclusion obtained from \(C\to0\) and merely bounded \(R\).

## The rank-three pole sheaf

Changing a local equation from \(f\) to \(uf\), with \(u\) a unit, adds the regular differential \(du/u\) to \(df/f\). Thus (LC3) defines a coherent subsheaf of \(\Omega_X^1(E)\).

There is an exact sequence
\[
0\longrightarrow\Omega_X^1
\longrightarrow\mathcal G_E
\longrightarrow\mathcal O_E
\longrightarrow0.
\tag{LC11}
\]
For injectivity of the residue description, work in a regular local ring. If \(a\,df\) is divisible by the reduced equation \(f\), then every irreducible factor of \(f\) divides \(a\): at the generic point of that factor, one coefficient of its differential is nonzero in characteristic zero. Hence \(f\mid a\). This proves the claimed kernel without assuming that \(E\) is smooth.

Taking reflexive hulls gives
\[
\Omega_X^1\subseteq\mathcal F_E\subseteq\Omega_X^1(E).
\tag{LC12}
\]
The quotient \(\mathcal F_E/\mathcal G_E\) has support in codimension at least two. Its degree-two Chern character is the effective cycle \([Z_E]\). Since
\[
\operatorname{ch}(\mathcal O_E)=1-e^{-E},
\]
(LC11) gives
\[
\operatorname{rk}\mathcal F_E=3,
\qquad c_1(\mathcal F_E)=E,
\qquad
\operatorname{ch}_2(\mathcal F_E)
=-c_2(X)-\frac12E^2+[Z_E].
\tag{LC13}
\]
For rank three, \(\Delta=c_1^2-6\operatorname{ch}_2\), proving (LC4). The cycle \(Z_E\) is supported in the singular locus of \(E\), because the pole sheaf is locally free along its smooth locus.

## Keeping the slope variance

First take \(L\) ample and rational. Ricci-flat polystability makes \(\Omega_X^1\) slope polystable of slope zero for \(L^2\), as in the [preceding pole construction](general-log-pole-wall-positivity.md#slope-estimate). The inclusions (LC12) imply that all Harder–Narasimhan slopes \(\mu_i\) of \(\mathcal F_E\) lie in
\[
0\le\mu_i\le e.
\tag{LC14}
\]
For the lower bound, the image of \(\Omega_X^1\) in a torsion-free quotient of \(\mathcal F_E\) has the quotient's full rank and nonnegative degree; the remaining torsion contributes an effective divisor. The upper bound follows from the inclusion into the slope-\(e\) polystable bundle \(\Omega_X^1(E)\).

Let \(r_i\) be the ranks of the semistable quotients. Then
\[
\sum_i r_i=3,
\qquad \sum_i r_i\mu_i=e,
\qquad \overline\mu=\frac e3.
\tag{LC15}
\]
The elementary bound \(x^2\le ex\) on \([0,e]\) gives
\[
\sum_i r_i(\mu_i-\overline\mu)^2
\le e^2-\frac{e^2}{3}=\frac{2e^2}{3}.
\tag{LC16}
\]

For clarity, the discriminant estimate used here holds for any torsion-free sheaf \(\mathcal F\) of rank \(r\). Put \(\gamma_i=c_1(\mathcal Q_i)/r_i\) for its Harder–Narasimhan quotients. Additivity of the Chern character gives
\[
\Delta(\mathcal F)L
=\sum_i\frac r{r_i}\Delta(\mathcal Q_i)L
-\sum_{i<j}r_ir_j(\gamma_i-\gamma_j)^2L.
\tag{LC17}
\]
Bogomolov–Gieseker makes the first sum nonnegative, and Hodge index bounds each square in the second sum by \((\mu_i-\mu_j)^2/L^3\). Therefore
\[
\Delta(\mathcal F)L
\ge-\frac r{L^3}\sum_i r_i(\mu_i-\overline\mu)^2.
\tag{LC18}
\]
The torsion-free Bogomolov–Gieseker input is [Langer, Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11). Equation (LC17) uses the full slope variance; bounding the second Chern character of each quotient separately loses the contribution of the total first Chern class.

Apply (LC18) to (LC16). It gives
\[
\Delta(\mathcal F_E)L\ge-2R,
\]
which is (LC5). Dropping the nonnegative number \(Z_EL\) in (LC4) gives (LC2). Approximation by rational ample classes extends both estimates to real nef and big \(L\).

The same variance argument can also be inserted into the higher-degree fractional-pole filtration of the preceding note. With its notation \(r_m,a_m,S_m,T_m,d_m\), one obtains
\[
C+\left(\frac{S_m^2}{2r_ma_m}-\frac{T_m}{a_m}\right)LE^2
+\left(\frac{d_mS_m}{2a_m}-\frac{S_m^2}{2r_ma_m}\right)R\ge0.
\tag{LC19}
\]
Its already computed asymptotics yield the additional family
\[
\boxed{
C+\left(\epsilon-\frac{\epsilon^2}{3}\right)LE^2
+\frac{4\epsilon^2}{3}R\ge0
\qquad(0<\epsilon<1).
}
\tag{LC20}
\]
The rank-three estimate has a smaller \(R\)-coefficient at the endpoint \(\epsilon=1\). Formula (LC20) supplies small-pole estimates when that endpoint is not optimal; no reproof of the older filtration is required.

## A rational curve class on a null support

Assume the hypotheses preceding (LC6), and fix an ample class \(H\). Set \(L_t=t\alpha+H\). Numerical triviality on the support gives
\[
\alpha E^2=\alpha EH=\alpha^2E=\alpha Z_E=0.
\tag{LC21}
\]
Thus
\[
c_2(X)L_t=c_2(X)H,
\quad \Theta_E L_t=\Theta_EH,
\quad EL_t^2=EH^2.
\]
Because \(\alpha\ne0\) is nef, \(\alpha H^2>0\) and \(L_t^3\to\infty\). Hence \(R(L_t,E)\to0\). Equation (LC5) gives \(\Theta_EH\ge0\). This holds for every ample \(H\), hence for every nef \(H\) by continuity. Duality between the nef cone and the closed curve cone proves (LC6).

This produces an actual rational numerical curve functional on the null face. It does not make that curve class movable, represented by a covering family, or supported on a rationally selected nef divisor.

## The joint surface identity

Suppose \(E=\sum_iE_i\) is simple normal crossing. Both \(\mathcal F_E\) and \(\Omega_X^1(\log E)\) are reflexive and agree away from codimension two, so they coincide. The residue sequence
\[
0\longrightarrow\Omega_X^1
\longrightarrow\Omega_X^1(\log E)
\longrightarrow\bigoplus_i\mathcal O_{E_i}
\longrightarrow0
\]
compared with (LC13) gives
\[
[Z_E]=\sum_{i<j}E_iE_j.
\tag{LC22}
\]
This proves (LC7), including the coefficient of the crossing term.

Fix \(i\), set \(S=E_i\), and write \(D_i=\sum_jD_{ij}\) for its reduced intersection boundary. Adjunction gives
\[
E_i|_{E_i}=K_S,
\qquad c_2(X)E_i=c_2(S)-K_S^2.
\tag{LC23}
\]
For an SNC surface boundary,
\[
e(S\setminus D_i)
=c_2(S)+\sum_j(K_SD_{ij}+D_{ij}^2)
+\sum_{j<k}D_{ij}D_{ik}.
\tag{LC24}
\]
Expand \((K_S+D_i)^2\) and use (LC7) and (LC23). The result is (LC8). It is an exact adjunction identity, not an invocation of a log-BMY inequality under unstated positivity hypotheses. Its right side can be negative for a log-ruled surface pair.

## What the shared history would need

Use the [shared exceptional setup](general-shared-exceptional-selection.md). On the initial smooth model, let
\[
L=P_0+N_0,
\qquad N_0=\sum_i a_iE_i,
\qquad L|_{E_i}\equiv0.
\tag{LC25}
\]
The coefficients are nonnegative, and \(P_0\) is the movable positive part. A finite directed smooth flop history reaches a nef positive part \(P\) on \(Z\), with half Chern cost \(S\ge0\), so
\[
c_2(X)L=c_2(Z)P+2S+c_2(X)N_0.
\tag{LC26}
\]
For the reduced support on either model define
\[
Q_E=\frac23E^2-[Z_E],
\qquad \Theta_E=c_2+Q_E,
\]
and define the total logarithmic intersection change by
\[
U_Q=Q_{E_Z}P-Q_{E_X}P_0.
\tag{LC27}
\]
This definition retains changes in the residue cycle, including nonnormality created by a flop. It is not generally determined by cubic transport alone.

For the common contraction endpoint in the shared exceptional setup, \(\Theta_{E_Z}P\ge0\); the next section proves this without a zero-error hypothesis on \(R\). Since (LC25) makes \(LQ_{E_X}=0\), equations (LC26)–(LC27) give
\[
\boxed{
c_2(X)L\ge
2S-U_Q+N_0\Theta_{E_X}.
}
\tag{LC28}
\]
When the initial support is SNC, its last term is
\[
N_0\Theta_{E_X}
=\frac13\sum_i a_i
\left[3e(E_i\setminus D_i)-(K_{E_i}+D_i)^2\right].
\tag{LC29}
\]
Thus the precise sufficient compensation condition becomes
\[
U_Q-2S\le N_0\Theta_{E_X}.
\tag{LC30}
\]
It has not been proved for a general history. The ordinary-flop theorem below proves \(2S-U_Q\ge0\) under its explicit local hypotheses, so a nonnegative initial defect suffices there.

For initially disjoint exceptional planes, every initial logarithmic defect in (LC29) is zero. Using only the coarse term \(2E_{\mathrm{red}}^2/3\) at the endpoint recovers the sufficient inequality \(U\le3S\), where \(U\) is the total increase of \(PE_{\mathrm{red}}^2\). A general upper bound on this increase is still missing. The refined residue cycle can reduce \(U_Q\), so it should be retained when the transformed support becomes singular.

If \(P_0\) were already nef in (LC25), then \(L\) would be nef: outside the support use \(P_0\ge0\) and effectiveness of \(N_0\), and on the support use its numerical triviality. That special case does not supply a new moving-part theorem. The substantive issue in (LC30) is the actual history and its changing exceptional support.

## Positivity at the common endpoint

Apply the [common endpoint construction](general-shared-exceptional-selection.md#the-exact-shared-chern-identity) to the exact negative part. It gives a finite sequence of \(P\)-trivial smooth flops and a smooth crepant resolution
\[
g:Z'\longrightarrow T,
\qquad P_{Z'}=g^*\beta,
\tag{LC30a}
\]
where \(\beta\) is nef and the entire reduced exceptional divisor of \(g\) is the transform \(E_{Z'}\). This uses the accepted numerical-semiampleness input from that construction.

The pairing \(\Theta_E P\) is unchanged by the intervening \(P\)-trivial flops. Its Chern and cubic terms are unchanged by the usual flop formulas. The residue cycles agree away from the exceptional curves; their strict transforms have the same degree against a divisor pulled back from the common contraction, and all additional exceptional curve terms have degree zero. Thus it is enough to compute on \(Z'\).

For a singular curve \(C\subset T\), let \(r_C\) be the number of exceptional curves in the geometric generic transverse Du Val resolution, and let \(G_C\subset\mathrm{SL}_2(\mathbb C)\) be its local group. The reduced exceptional ADE tree has \(r_C\) vertices and \(r_C-1\) edges. Every vertex has square \(-2\); consequently its total reduced self-intersection is \(-2\). Its logarithmic residue correction has multiplicity one at each edge. Projection to \(T\) gives
\[
g_*(E_{Z'}^2)=-2\sum_C[C],
\qquad
g_*[Z_{E_{Z'}}]=\sum_C(r_C-1)[C].
\tag{LC30b}
\]
Components supported over isolated points push forward to zero. These calculations may be made after an étale extension of the generic curve to split the ADE configuration. They therefore include diagram monodromy, even when two locally crossing branches belong to the same global exceptional prime.

The accepted singular-curve comparison says
\[
c_2(Z')g^*\beta
=\widehat c_2(T)\beta
+\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C.
\]
Substituting (LC30b) into (LC4) cancels the dependence on the number of vertices:
\[
\boxed{
\Theta_{E_{Z'}}g^*\beta
=\widehat c_2(T)\beta
+\sum_C\left(\frac23-\frac1{|G_C|}\right)\beta C
\ge0.
}
\tag{LC30c}
\]
Indeed, nef orbifold Chern nonnegativity applies to \(T\), and every singular transverse group has order at least two. In particular, the inequality holds for every nef \(\beta\), including classes of zero cube. It supplies the endpoint term required in (LC28) independently of the slope-error term \(R\).

## A definite scalar-boundary gap

The local crepant resolution of \(\frac15(1,1,3)\) has an SNC exceptional pair
\[
E_1\simeq\mathbb F_3,
\qquad E_2\simeq\mathbb P^2,
\]
meeting in the negative section of \(\mathbb F_3\) and a line of \(\mathbb P^2\). This pair occurs inside smooth simply connected projective Calabi–Yau threefolds by [Szendrői, Propositions 1.3–1.4 and 1.7](https://arxiv.org/pdf/math/9911064#page=3). The intersection data, also explicitly recorded in his [Lemma 3.3](https://arxiv.org/pdf/math/9911064#page=8), are
\[
E_1^3=8,\quad E_2^3=9,\quad
E_1^2E_2=1,\quad E_1E_2^2=-3,
\qquad c_2E_1=-4,\quad c_2E_2=-6.
\tag{LC31}
\]

Write \(s^2=-3\) and \(f\) for the section and fiber on \(\mathbb F_3\), and \(h\) for the plane line. For \(F=aE_1+bE_2\),
\[
-F|_{E_1}=(2a-b)s+5af,
\qquad -F|_{E_2}=(3b-a)h.
\tag{LC32}
\]
Consequently \(-F\) is relatively ample precisely in the cone
\[
a>0,\qquad \frac a3<b<2a.
\tag{LC33}
\]

If a proposed numerical compensation has \(L=P+F\) and \(L|_{E_i}\equiv0\), it requires \(c_2P\ge4a+6b\). The zero-error SNC estimate provides only
\[
c_2P\ge
\frac23F(E_1^2+E_2^2)+\frac13FE_1E_2
=\frac{11a+17b}{3}.
\tag{LC34}
\]
The shortfall is \((a+b)/3\). Equivalently, both logarithmic surface defects in (LC8) equal \(-1\): for \((\mathbb F_3,s)\), the open Euler number is \(2\) and \((K+s)^2=7\); for \((\mathbb P^2,h)\), they are \(1\) and \(4\).

Even granting every corresponding scalar fractional-boundary estimate does not remove this gap. Put
\[
A=FE_1^2=8a+b,\quad
B=FE_2^2=-3a+9b,\quad
C_0=FE_1E_2=a-3b.
\]
The formal orbifold discriminant for coefficients \(x,y\in[0,1]\) would give the lower bound
\[
Q_F(x,y)=
A\left(x-\frac{x^2}{3}\right)
+B\left(y-\frac{y^2}{3}\right)
+\frac{C_0}{3}xy.
\tag{LC35}
\]
This comparison grants the inequalities; it does not require an unproved orbifold semistability theorem for these pairs. On the whole square, (LC33) gives
\[
\partial_xQ_F\ge\frac{9a-2b}{3}>0,
\qquad
\partial_yQ_F\ge\frac{-2a+6b}{3}>0.
\]
Thus its maximum is exactly (LC34). Nonnegative combinations of the scalar inequalities cannot improve that maximum.

Integral Chern degrees do not close the gap uniformly. For \(F=3(E_1+E_2)\), the strongest scalar bound is \(c_2P\ge28\), whereas compensation needs \(c_2P\ge30\); both are even. No global nef \(P\) with the smaller Chern degree is constructed here. The example identifies insufficient information in the proposed inequalities, not an actual negative canonical Chern pairing.

The compact realization also does not supply the residual irrational nef class. Moreover, this isolated quotient germ is excluded from the quotient branch where all representation indices vanish: its nonidentity elements have no eigenvalue one, unlike the orthogonal stabilizers in that residual. Its role is a limitation of general shared compensation before that reduction, not a counterexample inside the narrower all-zero-index branch.

## The absolute residue cost of an ordinary flop

Consider an ordinary Atiyah flop
\[
X\dashrightarrow X^+
\]
with center \(C\simeq\mathbb P^1\) and normal bundle \(\mathcal O(-1)^{\oplus2}\). Let \(E\) be a reduced divisor not containing \(C\), and assume
\[
\operatorname{Supp}Z_E\cap C=\varnothing.
\tag{LC36}
\]
For example, (LC36) holds if \(E\) is smooth along \(E\cap C\). No transversality condition is imposed on that intersection. Write
\[
k=EC\ge0,
\qquad P_0C=-\delta<0,
\qquad P^+C^+=\delta.
\tag{LC37}
\]
The claim is the local monotonicity
\[
\boxed{\Theta_{E^+}P^+\le\Theta_EP_0.}
\tag{LC38}
\]

For \(k>0\), the strict transform \(E^+\) contains \(C^+\). At its generic point complete the transverse regular local ring, writing
\[
R=K[[u,v]],\qquad K=\mathbb C(C^+).
\]
Choose a rational local coordinate \(s\) along \(C^+\). The common blow-up has exceptional quadric \(C\times C^+\). Its intersection with the strict transform of \(E\) is the product of the degree-\(k\) intersection divisor \(E|_C\) with \(C^+\). Consequently a local equation \(f\) for \(E^+\) can be normalized so that
\[
\operatorname{ord}_{(u,v)}f=k,
\qquad
f=f_k(u,v)+\text{terms of order at least }k+1,
\qquad f_k\in\mathbb C[u,v]
\tag{LC39}
\]
is homogeneous of degree \(k\). The factors of \(f_k\) may repeat. They record the possibly nonreduced divisor \(E|_C\), so (LC39) includes tangencies and arbitrary intersection multiplicities.

The residue multiplicity \(z\) along \(C^+\) is an **absolute** Jacobian length. In the completed rank-three differential module with basis \(du,dv,ds\), the pole sheaf has presentation
\[
0\longrightarrow R
\xrightarrow{(f_u,f_v,f_s,-f)}R^4
\longrightarrow\mathcal G_{E^+}\longrightarrow0.
\tag{LC40}
\]
Its reflexive hull is free over the two-dimensional regular local ring \(R\). If \(Q=\mathcal F_{E^+}/\mathcal G_{E^+}\), dualizing the presentation and using \(\operatorname{Ext}^1(\mathcal G_{E^+},R)\simeq\operatorname{Ext}^2(Q,R)\) gives, by finite-length local duality,
\[
\boxed{z=\operatorname{length}_R R/(f,f_u,f_v,f_s).}
\tag{LC41}
\]
One cannot omit \(f_s\) and substitute a relative plane-curve Tjurina number in a varying family.

Here the constant leading form in (LC39) provides enough control of that additional derivative. For \(k\ge2\), set
\[
e_0=f-\frac{uf_u+vf_v}{k}.
\]
Euler's formula and (LC39) show that the same ideal in (LC41) is generated by
\[
f_u,\ f_v,\ e_0,\ f_s,
\]
with respective orders at least
\[
k-1,\quad k-1,\quad k+1,\quad k+1.
\tag{LC42}
\]
Truncate at total degree \(n\ge k-1\). Counting the possible multiples of each of these four generators gives
\[
z\ge
\binom{n+2}{2}
-2\binom{n-k+3}{2}
-2\binom{n-k+1}{2}.
\tag{LC43}
\]
The last binomial is zero when its upper argument is zero or one. This is an upper bound on the dimension of the image of the four generator maps, so no independence assumption is needed.

The polynomial on the right of (LC43) is
\[
\frac23k^2-\frac{13}{8}
-\frac32\left(n-\left(\frac43k-\frac32\right)\right)^2.
\]
Choose an integer nearest to \(4k/3-3/2\); it satisfies \(n\ge k-1\) for \(k\ge2\). The rounding loss is at most \(3/8\). Hence
\[
\boxed{z\ge\frac23k^2-2.}
\tag{LC44}
\]
For \(k=1\), the transformed divisor is smooth at the generic point of \(C^+\), so \(z=0\). For \(k=0\), both supports miss the flop loci, and again there is no new residue contribution.

Assumption (LC36) implies that the old residue cycle and its strict transform have the same pairing with the corresponding divisor. The only additional codimension-two contribution is \(z[C^+]\). The ordinary cubic and Chern flop formulas therefore give
\[
(E^+)^2P^+-E^2P_0=\delta k^2,
\qquad
c_2(X^+)P^+-c_2(X)P_0=-2\delta,
\]
\[
\Theta_{E^+}P^+-\Theta_EP_0
=-\delta\,\kappa(k,z),
\qquad
\kappa(k,z)=2-\frac23k^2+z\ge0.
\tag{LC45}
\]
This proves (LC38). The costs for \(k=0\) and \(k=1\) are \(2\delta\) and \(4\delta/3\), respectively. For \(k\ge2\), the proof only asserts nonnegativity. In particular, its numerical bound permits zero cost at multiplicities divisible by three, including multiplicities larger than three; no classification of the equality case is proved.

## A complete conditional compensation theorem

Return to the rational shared setup (LC25), with its exact divisorial \(\sigma\)-decomposition and the finite directed history to a nef positive part. Assume the following at each directed step: the center is one ordinary Atiyah curve; it is not contained in the current reduced transform of the support; and the current residue cycle misses it. Assume also
\[
N_0\Theta_{E_X}\ge0.
\tag{LC46}
\]
After the directed steps, append the \(P\)-trivial flops from the common endpoint construction. Those steps may be arbitrary smooth flops, because they preserve the relevant pairing as shown above. Applying (LC45) to the directed steps and (LC30c) at the endpoint yields the exact identity
\[
\boxed{
c_2(X)L
=N_0\Theta_{E_X}
+\Theta_{E_{Z'}}g^*\beta
+\sum_j\delta_j\kappa(k_j,z_j)
\ge N_0\Theta_{E_X}\ge0.
}
\tag{LC47}
\]
Indeed, numerical triviality of \(L\) on the initial support gives \(LQ_{E_X}=0\), and hence
\[
c_2(X)L=\Theta_{E_X}L
=\Theta_{E_X}P_0+\Theta_{E_X}N_0.
\]
The remaining terms in (LC47) are precisely the telescoping change in \(\Theta_E P\). Equivalently, this proves the sufficient shared-history inequality (LC30) for the stated class of histories.

For SNC initial support, condition (LC46) is exactly the nonnegativity of the weighted logarithmic defect in (LC29). For disjoint exceptional planes, \(c_2(X)E_i=-6\), \(E_i^3=9\), and \(\Theta_{E_X}E_i=0\), so (LC46) holds with equality. Thus the theorem closes this shared-compensation subcase for arbitrary numbers of planes and arbitrary intersection multiplicities at the allowed directed centers. The scalar gap example above shows why a nonnegative initial defect cannot simply be assumed for every SNC exceptional configuration.

Equality in (LC47) forces the nonnegative endpoint term, initial weighted defect and every local cost to vanish. Since the local estimate permits zero-cost directed steps, equality does not imply that \(P_0\) was already nef. The theorem therefore does not by itself supply the rational equality-to-nef conclusion needed by the full selector.

## Remaining implication

The rank-three argument gives a new inequality and a rational curve-cone class; the SNC identity identifies the shared surface contribution; and (LC47) proves compensation for complete histories satisfying the specified local and initial-defect hypotheses. The endpoint positivity no longer requires a further error estimate.

The subsequent [general reflexive compensation theorem](general-reflexive-flop-compensation.md) removes all local restrictions: arbitrary reduced support, old residue contact, nonordinary centers and reducible flopping configurations are included. It proves monotonicity of both \(\Theta_E\) and \(\Psi_E=c_2(X)+E^2/2-Z_E\). Zero cost for the latter forces every old flopping curve into the support, which is exactly the hypothesis needed by the [contained-history obstruction](general-toroidal-zero-history.md).

The [invariant-selection theorem](general-initial-log-defect-selection.md) uses the matching endpoint formula for \(\Psi_E\) and removes the initial weighted-sign hypothesis on the canonical Hilbert resolution of an \(A_1/V_4\) quotient target, including arbitrary normalized base genus and global self-incidences. General exceptional support can still have a negative initial \(\Psi_E\)-defect; a plane already illustrates that limitation. The unresolved [full selector](general-square-zero-chern-hyperplane.md#remaining-boundary) therefore needs further global geometry and rational selection, rather than another local smooth-flop compensation estimate. Unrestricted deformation finiteness remains unresolved.
