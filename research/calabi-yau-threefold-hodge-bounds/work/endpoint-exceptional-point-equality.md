# Endpoint exceptional-point equality

Date: 2026-10-26. Status: new completion of the endpoint attachment argument, pending separate mathematical review. The full core block and every outside component remain in the calculation. At the one point where the transverse parameter has zero leading coefficient on the last root, transverse kernel sections fill the second-order ideal and outside sections fill its first-order quotient. This removes the two boundary-divisibility hypotheses of the preceding unit-orbit theorem.

## Result

Use the actual smooth canonical resolution and fixed divisor, with

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad
|K|=|M|+Z,\qquad a=KZ\le\frac{3V}{10}+6.
\tag{1}
$$

Let \(F\) be a full minimal Francia core with a disjoint external \(A_{N-1}\) chain, trivial actual character, and endpoint parameter height

$$
e_N=N\ge2,\qquad m=\operatorname{coeff}_E Z>N.
\tag{2}
$$

The positive prime \(E\) is the unique positive component of \(F\), with coefficient one in \(F\). The core itself may be reducible or nonreduced. Write

$$
B_j=F+R_1+\cdots+R_j,\qquad
B=B_{N-1},\qquad
C_N=\sum_{j=0}^{N-1}B_j,\qquad A=C_N+B.
\tag{3}
$$

Let \(C\) be the entire part of \(Z\) supported on this intrinsic core block, and put \(D=Z-C\). Thus \(C\) retains every actual multiplicity on \(F\) and its null configuration. The supports of \(C\) and \(D\) have no common prime, and

$$
A\le C,\qquad Z=C+D,\qquad T=C\cap D
\quad\text{is finite}.
\tag{4}
$$

For a general line bundle \(G\) of canonical multidegree on \(Z\), the complete base-cluster length at this core satisfies

$$
\boxed{\ell_F\le N=b_F.}
\tag{5}
$$

No restriction on outside tangency, singularity, reducedness, or multiplicity is added.

Combining (5) with the [all-height interior equality](interior-parameter-attachment-equality.md#result) and the previously closed types gives the actual full weighted count:

$$
\boxed{
Q_4(R)\simeq\mathcal Q(Z)\simeq\mathcal Q(D_{\mathrm{wt}}),
\qquad q_4(R)=w=\sum_F b_F,
\qquad 2q_4(R)\le10+V-3r.
}
\tag{6}
$$

Here \(D_{\mathrm{wt}}\) is the actual weighted Francia divisor. This conclusion removes the internal attachment excess; it does not bound the remaining Chern deficit \(V-3r\).

## A generic outside restriction fills the last-root intersection

The outside statement needed below is

$$
\boxed{H^1(D,G-B-R_{N-1})=0}
\tag{7}
$$

for a general canonical-multidegree \(G|_D\).

The chosen intrinsic block contains every null prime meeting it. Indeed its external chain is a whole connected component of the null locus, and the internal null configurations of the full core are also retained. An omitted null prime meeting \(F\) would give another active contact, contrary to the [full-core contact classification](minimal-core-parameter-weight.md#the-null-contact-classification-applies-to-the-full-core). In particular, a pure null subcycle of \(D\) has zero intersection with \(B\), \(C_N\), and \(R_{N-1}\).

Suppose (7) fails for a general class. Choose a coefficientwise minimal supporting cycle \(P\le D\). The [generic obstruction calculation](isolated-core-and-first-cutoff.md#a-generic-restriction-obstruction-has-a-numerical-cost) gives \(h^0(\mathcal O_P)=1\) and a generically regular dual section. Put

$$
b=KP,\qquad c=P^2,\qquad
x_j=PB_j,\qquad n=\sum_{j=0}^{N-1}x_j,\qquad
Q=\sum_{j=0}^{N-1}x_j^2,\qquad \tau=c+Q.
\tag{8}
$$

Because \(P\) shares no component with the core block,

$$
0\le x_0\le x_1\le\cdots\le x_{N-1},
\qquad
P(B+R_{N-1})=2x_{N-1}-x_{N-2}.
\tag{9}
$$

The same generic Abel-divisor estimate, now for the invertible line \(G-B-R_{N-1}\), gives

$$
c\ge-b-2,\qquad
c+4x_{N-1}-2x_{N-2}\ge b+2.
\tag{10}
$$

For \(b=0\), the preceding null-support observation makes the second intersection in (9) zero, whereas a minimal pure null support has \(c=-2\). This contradicts (10). Hence \(b\ge1\).

The orthogonal prefix calculation gives

$$
B_iB_j=-\delta_{ij},\qquad
L=K+C_N\text{ nef and big},\qquad L^2=V+N.
\tag{11}
$$

Hodge index for \(P+\sum_jx_jB_j\) therefore yields

$$
(V+N)\tau\le(b+n)^2,\qquad
Q\le\tau+b+2,\qquad n^2\le NQ,\qquad n\le Q.
\tag{12}
$$

If \(\tau\ge b\), the numerical calculation in the [weighted lifting proof](weighted-francia-section-lifting.md#a-minimal-obstruction-and-hodge-index) applies verbatim to (12). When \(N\ge b\), it uses

$$
(b+n)^2\le b^2+(2b+N)Q\le(3b+4N+6)\tau;
\tag{13}
$$

when \(b\ge N\), it uses \((b+n)^2\le(b+N)(\tau+2b+2)\). In both cases,

$$
V\le3(b+N)+6\le3a+6\le\frac{9V}{10}+24,
\tag{14}
$$

which is impossible.

It remains to consider \(\tau<b\). Equations (10) and (12) imply

$$
Q-4x_{N-1}+2x_{N-2}\le-3.
\tag{15}
$$

Rewrite the left side plus four as

$$
\sum_{j=0}^{N-3}x_j^2
+x_{N-2}(x_{N-2}+2)
+(x_{N-1}-2)^2.
\tag{16}
$$

The sum is at most one. Nonnegativity and monotonicity force

$$
(x_0,\ldots,x_{N-1})=(0,\ldots,0,q),
\qquad q\in\{1,2,3\}.
\tag{17}
$$

Using adjunction parity, (10), and \(\tau<b\), the possibilities are

| \(q\) | \(\tau\) | \(c\) | \(p_a(P)\) |
| --- | --- | --- | --- |
| \(1\) | \(b-1\) | \(b-2\) | \(b\) |
| \(2\) | \(b-2\) | \(b-6\) | \(b-2\) |
| \(3\) | \(b-1\) | \(b-10\) | \(b-4\) |

For \(q=1\), equality \(p_a(P)=KP\) and the actual degree-two exclusion force \(b=1\). Thus \(P\) is a Francia cycle whose minimal core meets the same null chain as \(F\). The outside null primes cannot supply that contact, so its positive prime does. This contradicts [separation of distinct minimal cores through the null locus](francia-block-adjoint-contraction.md#maximality-prevents-a-null-connection).

For \(q=2\) and \(b\ge3\), or \(q=3\) and \(b\ge4\), Hodge index in (12) respectively gives

$$
V+N\le\frac{(b+2)^2}{b-2}\le b+22,
\qquad
V+N\le\frac{(b+3)^2}{b-1}\le b+13.
\tag{18}
$$

Both contradict (1), since \(b\le a\). Nonnegativity of \(p_a(P)=h^1(\mathcal O_P)\) removes smaller \(b\) from the \(q=3\) row.

The sole remaining row is \(q=b=2\), with \(c=-4\). Its dual zero divisor has length

$$
c+P(B+R_{N-1})=-4+4=0.
\tag{19}
$$

The dual section is therefore a unit, giving \((P+B+R_{N-1})\Gamma=0\) for every prime \(\Gamma\) of \(P\). Set

$$
Q_0=P+2B.
\tag{20}
$$

Then \(KQ_0=4\) and \(Q_0^2=0\). Equation (17) says that \(P\) meets this core block only on \(R_{N-1}\), with total intersection two. Consequently \(Q_0\) has intersection zero with \(F\) and every null component of the core block. On a component of \(P\), the difference between \(P+B+R_{N-1}\) and \(Q_0\) is

$$
R_{N-1}-B=-(F+R_1+\cdots+R_{N-2}),
\tag{21}
$$

which has zero intersection there. Thus \(Q_0\) has degree zero on every component of its connected support and is nef. Its primitive connected reduction has positive canonical degree at most four, contradicting the [actual primitive nef-cycle floor](atomic-nef-genus-two-cycle-exclusion.md#result). This proves (7).

Because \(R_{N-1}\) is Cartier on \(D\), (7) has the useful consequence

$$
\boxed{
H^0(D,G-B)\twoheadrightarrow
H^0(D\cap R_{N-1},(G-B)|_{D\cap R_{N-1}}).
}
\tag{22}
$$

This is restriction to the full finite intersection scheme, not only its reduced points.

## The parameter has one exceptional point

The [whole-block restriction calculation](endpoint-unit-orbit-bound.md#the-entire-core-block-restricts-onto-the-first-overflow) gives

$$
H^0(C,\mathcal O_C)\twoheadrightarrow H^0(A,\mathcal O_A),
\qquad
H^0(C,G)\twoheadrightarrow H^0(A,G),
\qquad
H^0(A,\mathcal O_A)=\mathbf C[t]/(t^{N+1}).
\tag{23}
$$

Choose a nilpotent lift \(t\in H^0(C,\mathcal O_C)\). It vanishes on the full \(B\), since \(H^0(B,\mathcal O_B)=\mathbf C\). Its leading coefficient is therefore a section of \(\mathcal O_B(-B)\). On \(F\) this line is the trivial actual character and the coefficient is a unit, because \(t\) has transverse order one. On the earlier external roots it has degree zero and remains a unit by propagation.

On the last root the line has degree one. Its coefficient is nonzero at the preceding chain contact, by the same propagation, so it has exactly one simple zero \(q\), away from that contact. Away from \(q\), the function \(t\) generates \(I_{B/C}\). At \(q\), choose regular parameters \(u,v\) of the smooth surface such that

$$
R_{N-1}=(u),\qquad
C=(u^\rho),\qquad
A=(u^2),\qquad
t=uv\text{ on }C,\qquad \rho\ge2.
\tag{24}
$$

The last equality is obtained by taking \(v\) to be a lift of \(t/u\); the simple zero of its restriction to the root makes \(u,v\) regular parameters. A further lift of \(t\) from \(A\) to \(C\) changes no first-order coefficient, since \(I_{A/C}\subseteq(u^2)\).

If \(T\) avoids \(q\), the preceding unit-orbit theorem already gives (5). Assume \(q\in T\).

## The overlap kernel fills every transverse cut

Put \(Y=C-A\) and

$$
\mathcal L=(G-A)|_Y,\qquad K_G=H^0(Y,\mathcal L)
=\ker[H^0(C,G)\to H^0(A,G)].
\tag{25}
$$

If \(M=\rho-2>0\), let \(s\) be any regular local parameter at \(q\) whose zero curve is transverse to \(R_{N-1}\). The cluster

$$
\zeta_s=(s,u^M)\subset Y
\tag{26}
$$

is Cartier on \(Y\), supported at \(q\), and has length \(M\). Its multidegree is one on \(R_{N-1}\) and zero on the other components. The multidegree of \(\mathcal L\) is two on the positive prime, one on \(R_{N-1}\), and zero on every other null prime. Thus \(\mathcal L(-\zeta_s)\) has exactly the multidegree of \(2K\) on \(Y\).

Every subcycle of the intrinsic block has genus at most one, and a pure null subcycle has genus at most zero. The all-subcurve vanishing criterion therefore gives

$$
\boxed{
H^1(Y,\mathcal L(-\zeta_s))=0,\qquad
K_G\twoheadrightarrow H^0(\zeta_s,\mathcal L|_{\zeta_s}).
}
\tag{27}
$$

Equivalently, for a nonzero subcycle \(P'\le Y\), writing \(a'=KP'\) and \(d'=\operatorname{coeff}_{R_{N-1}}P'\), the cut has length \(d'\) on \(P'\), and the required degree difference is \(a'-(P')^2-1\ge0\). The intersection form of the intrinsic block is negative definite. This also verifies (27) directly with all multiplicities retained.

For \(M=0\), there is no kernel on the root at \(q\), but \(u^2\mathcal O_{T,q}=0\); the later second-order step is then vacuous.

## Differentiate the actual gluing incidence

Fix general line bundles on the full \(C\) and \(D\), and vary their identification on \(T\). Choose a section \(\sigma_C\in H^0(C,G)\) which lifts the nonzero core section. Its sole zero on the core has moving support \(p\), and \(p\) avoids \(T\); \(\sigma_C\) is a unit on all of \(T\).

Use it to trivialize the boundary line bundle, and put

$$
\mathcal B=H^0(T,\mathcal O_T),\qquad
E_{\mathrm{out}}=\operatorname{im}[H^0(D,G)\to\mathcal B],
\qquad
J=\operatorname{im}[K_G\to\mathcal B].
\tag{28}
$$

For each local factor of \(\mathcal B\), let \(u\) denote a local equation of the full \(B\); these choices define the ideal \(u\mathcal B\). The containments \(A\ge2B\) and \(C_N\ge B\) imply

$$
J\subseteq u^2\mathcal B,\qquad
\eta_C|_T\in u\mathcal B
\tag{29}
$$

for any lift \(\eta_C\) of a top section \(\eta\in\ker[H^0(A,G)\to H^0(C_N,G)]\).

Suppose a general gluing has \(\ell_F>N\). The [two-dimensional first-overflow quotient and degree-two restriction](endpoint-unit-orbit-bound.md#a-longer-base-cluster-forces-a-unit-orbit) give, for a general gluing unit \(h\in\mathcal B^*\),

$$
h(tp_h(t)+k_h)\in E_{\mathrm{out}},
\qquad p_h(0)=1,\qquad k_h\in J.
\tag{30}
$$

They also say that the full section image on \(A\), modulo

$$
V_0=t\,H^0(A,\mathcal O_A)\sigma_C|_A,
\tag{31}
$$

is one-dimensional. This uses only the unconditional restriction onto \(D_2=2F+R_1\), not restriction from \(Z\) onto \(C_N\) or \(A\).

Take a smooth point of an irreducible component of the incidence in (30) which dominates the unit group. The projection differential is onto in characteristic zero. With \(p,k\) denoting that point, its differentiated relation gives

$$
r\mathcal B\subseteq
S:=E_{\mathrm{out}}+h(t^2\mathbf C[t]+J),
\qquad r=tp(t)+k.
\tag{32}
$$

Unlike the preceding theorem, it is not asserted that \(r\mathcal B=t\mathcal B\).

Away from \(q\), \(t=u\) times a unit and \(k\in u^2\mathcal B\), so \(r=u\) times a unit. The product decomposition of the finite algebra therefore gives

$$
u\mathcal B_x\subseteq S
\quad\text{as a localized subspace for every }x\in T,\ x\ne q.
\tag{33}
$$

At \(q\), write the outside divisor as \(d(u,v)=0\). It shares no component with the root, so \(u\nmid d\), but \(d\) may be singular or nonreduced and may have arbitrary tangency. The local algebra and the incidence element are

$$
\mathcal B_q=\mathbf C[[u,v]]/(u^\rho,d(u,v)),\qquad
r=u\,s,\qquad
s=v\,p(uv)+u\,g(u,v).
\tag{34}
$$

Here \(k=u^2g\); a representative \(g\) can be chosen in the formal surface ring. Since \(p(0)=1\), the equation \(s=0\) is a smooth curve transverse to \(u=0\).

## Absorb the second-order and first-order ideals

Modulo \(r\mathcal B_q=(us)\), every \(u^2\)-multiple is represented by \(u^2f(u)\): the implicit equation \(s=0\) eliminates \(v\), and \(u^2s\) already belongs to \((us)\). Terms \(u^{\rho-2}\) in \(f\) do not matter. The transverse restriction (27), with this particular \(s\), therefore gives

$$
\boxed{
J\longrightarrow
\frac{u^2\mathcal B_q}
     {u^2\mathcal B_q\cap r\mathcal B_q}
\quad\text{surjectively after projection to the }q\text{ factor}.
}
\tag{35}
$$

Indeed a kernel section is locally \(u^2\) times a section on \(Y=(u^{\rho-2})\); its restriction to \(\zeta_s\) can be prescribed arbitrarily by (27). Multiplication by the unit \(h\) preserves both ideals in (35), so the same conclusion holds for \(hJ\).

The other boundary components of these kernel sections lie in \(u^2\mathcal B_x\subseteq u\mathcal B_x\), and are removable using (33). Since \(r\mathcal B\subseteq S\), equation (35) consequently gives

$$
u^2\mathcal B_q\subseteq S
\quad\text{as a localized subspace}.
\tag{36}
$$

Next use (22). Sections of \(G-B\) on \(D\), included in sections of \(G\), have boundary values in \(E_{\mathrm{out}}\cap u\mathcal B\). Their values modulo \(u^2\) at \(q\) fill

$$
u\mathcal B_q/u^2\mathcal B_q
\simeq (G-B)|_{D\cap R_{N-1},q}
\quad\text{in the chosen local frames}.
\tag{37}
$$

The isomorphism follows because \(u\) is a nonzerodivisor on \(\mathcal O_D\) and \(\rho\ge2\). The entire finite intersection, including its tangency and nilpotents, is covered by (22). Outside \(q\), these boundary values again lie in the already contained subspaces (33). Together with (36), this proves

$$
\boxed{u\mathcal B\subseteq S.}
\tag{38}
$$

Choose \(\eta\) whose class in \(H^0(A,G)/V_0\) is the top class independent from the class of a section nonzero on \(F\), and lift it to \(\eta_C\) using (23). By (29), its boundary and its \(h\)-multiple lie in \(u\mathcal B\). Equation (38) writes

$$
h(\eta_C|_T)
=e+h(a(t)+k'),\qquad
e\in E_{\mathrm{out}},\quad
a(t)\in t^2\mathbf C[t],\quad k'\in J.
\tag{39}
$$

Choose \(\kappa\in K_G\) with boundary \(k'\). Then \(\eta_C-a(t)\sigma_C-\kappa\) glues to an outside section. On \(A\), modulo \(V_0\), it still has the nonzero top class of \(\eta\). The unconditional core restriction supplies a global section with nonzero bottom class. This contradicts the one-dimensional image forced by \(\ell_F>N\), proving (5).

## The full weighted quotient

The [torsion-free base-ideal pencil](higher-core-base-cluster-bound.md#a-torsion-free-pencil-bounds-the-quadratic-quotient) gives \(\dim\mathcal Q(Z)\le\sum_F\ell_F\). The existing no-contact, nontrivial-character, rational-overlap, full-parameter, and interior-cutoff results bound each of those lengths by its actual intrinsic weight. Equation (5) supplies the only remaining endpoint row. Hence \(\dim\mathcal Q(Z)\le w\).

The independent [weighted section restriction](weighted-francia-section-lifting.md#result) gives the reverse quotient of dimension \(w\), and the actual fixed-quotient theorem identifies \(\mathcal Q(Z)\) with \(Q_4(R)\). The weighted adjoint budget then gives the last inequality in (6).

The argument retains the positive-dimensional overlap \(C-A\) through its full section space \(K_G\). It also retains the complete outside intersection scheme in (22), (34), and (37). The parameter-zero point introduces neither an extra quartic term nor an unaccounted gluing condition.
