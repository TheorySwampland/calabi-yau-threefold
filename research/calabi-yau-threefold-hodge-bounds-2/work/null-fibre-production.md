# Production through a weighted null fibre

Date: 2026-10-28. Starting state: f2a94a1. Status: a new extension of the accepted whole-fibre operation to actual intersecting and nonreduced residual curve fibres, with a complete derivation subject to separate mathematical review. The auxiliary ideal construction is in [null-fibre-ideal-production.md](null-fibre-ideal-production.md).

The extension produces a smooth integral admissible pair, and a strict decrease from an actual preceding adjoint-volume comparison, under the stated global endpoint hypotheses. It does not derive unscaled generation or target-adjoint nefness from the two retained pencil sections.

## Actual endpoint and fibre

Let $T$ be smooth projective and birational to a smooth strict Calabi–Yau threefold $X$. Let
$$
f:T\longrightarrow Y
$$
be an E3, E4, or E5 Mori point contraction, with exceptional divisor $E$. Assume
$$
M=f^*M_0,\qquad
M_0\ \text{generated, Cartier, nef and big},\qquad
N_0=K_Y+M_0\ \text{nef}.
\tag{1}
$$
Then $N_0$ is big. Write
$$
a_E=
\begin{cases}
1,&\mathrm{E3/E4},\\
1/2,&\mathrm{E5},
\end{cases}
\qquad
c_E=E^3=
\begin{cases}
2,&\mathrm{E3/E4},\\
4,&\mathrm{E5}.
\end{cases}
$$

Let $\phi_M:T\to V$ be the actual complete $M$-map, and put $z=\phi_M(E)$. The hypothesis concerns its **whole scheme fibre**, not merely its support or the base of the retained $S$-pencil:
$$
I_z\mathcal O_T=\mathcal O_T(-E)\,I_C.
\tag{2}
$$
The support $E\cup\bigcup_i C_i$ is connected, where the $C_i$ are smooth curves not contained in $E$. Their pairwise intersections are transverse nodes, with no triple point. Every branch meets $E$ transversely in its smooth locus; a node may also lie on $E$ under this condition on both branches. A component may have no direct contact with $E$ and be attached through other components.

The actual residual ideal $I_C$ has the following local form, with positive integer widths $w_i$:
$$
(x,y^{w_i})\quad\text{along smooth support},\qquad
(x,y^{w_i}z^{w_j})\quad\text{at a node of }C_i,C_j.
\tag{3}
$$
Thus there are no omitted embedded or isolated components. Width one includes a reduced nodal curve; width two includes a doubled smooth branch. The multiplicity of $E$ in (2) is exactly one.

Put
$$
r_i=EC_i,\quad
k_i=K_TC_i,\quad
g_i=g(C_i),\quad
n_i=\deg N_{C_i/T}=2g_i-2-k_i,
$$
and let $e_{ij}$ count the nodes between $C_i$ and $C_j$. Define
$$
v_i=\sum_{j\ne i}w_j e_{ij},
\qquad
\sigma=\sum_iw_i r_i.
\tag{4}
$$

## Produced admissible pair

The actual ideal in (3) is principalized by successively blowing up its smooth residual curve centres. A component of width $w_i$ contributes $w_i$ such steps. At a node the local factorization is the one from $(x,y^{w_i}z^{w_j})$; no replacement by its radical is made.

Let $g:W\to T$ be the resulting smooth projective model, and write
$$
I_C\mathcal O_W=\mathcal O_W(-B).
$$
The construction proves the exact equality
$$
\boxed{B=K_{W/T}.}
\tag{5}
$$
Indeed every residual ideal order is one at its smooth codimension-two blowup centre, equal to that step's canonical discrepancy. This remains true at intersecting branches and through the full nonreduced width.

Set
$$
Z=g^*E+B,\qquad P=g^*M-Z,\qquad D=K_W+P.
\tag{6}
$$
The actual hyperplanes through $z$ generate $P$, and
$$
\boxed{
D=g^*(K_T+M-E),\qquad
h^0(W,P)=h^0(T,M)-1.}
\tag{7}
$$
The section-space equality also holds for the nonreduced ideal: any section obtained on $W$ pushes to a section of $M$ vanishing along $E$, hence has zero value at $z$; conversely every such point section is divisible by the actual principalized point ideal.

**Theorem.** In the scope (1)–(3), $D$ is globally nef. Whenever $P$ is big, the pair $(W,D)$ is admissible for $\mu_{\mathrm{adj}}(X)$, and
$$
\boxed{
D^3=
\begin{cases}
\operatorname{vol}_T(K_T+M),&\mathrm{E3/E4},\\
\operatorname{vol}_T(K_T+M)-\frac12,&\mathrm{E5}.
\end{cases}}
\tag{8}
$$
In particular, an actual propagated endpoint with
$$
\operatorname{vol}_T(K_T+M)<\mu_{\mathrm{adj}}(X)
\tag{9}
$$
cannot satisfy all these hypotheses and a bigness criterion below: the produced pair contradicts attainment of that minimum. In E5, even the weak comparison with the minimum suffices.

The proof of global nefness is the new part of the extension; it includes the possible width-two E5 rounding case.

## Geometric positivity and the width budget

Since the ideal is the actual image-point ideal, $W$ maps to $\operatorname{Bl}_zV$ and $Z$ is the pullback of its exceptional divisor. If $e=\deg(\phi_M)$, then
$$
\boxed{Z^3=e\,\operatorname{mult}_z(V)>0.}
\tag{10}
$$
This is the positive Hilbert–Samuel exceptional degree of the point blowup. It remains valid when $V$ is nonnormal. It is stronger than treating $Z$ as an arbitrary supported numerical cycle.

All mixed intersections of $g^*M$ with $Z$ vanish, so
$$
P^3=M^3-Z^3.
\tag{11}
$$
Thus the projection has a genuine positive loss of moving cube. This identity is not by itself the smaller admissible objective; the latter is (8).

The transformed $E$ carries the hyperplane class of a quadric, or the conic class of a plane, with the actual contact clusters removed. Their total length is $\sigma$. Hence
$$
P^2\widetilde E=c_E-\sigma\ge0,
\qquad
\boxed{\sigma\le2\ \text{in E3/E4},\quad \sigma\le4\ \text{in E5}.}
\tag{12}
$$
The exceptional-surface restriction calculations in the companion note give
$$
\boxed{
k_i\ge2g_i-2+
\left(1+\frac1{w_i}\right)r_i+
\frac{v_i}{w_i}.}
\tag{13}
$$
For a reduced component, this becomes
$$
k_i\ge2g_i-2+2r_i+\sum_{j\ne i}e_{ij}.
\tag{14}
$$
Thus nodes carry an explicit canonical contribution. The geometry of a component of zero direct contact is retained through its weighted node valence.

For completeness, when $w_i\ge2$ let $\ell_i$ be the degree of the distinguished normal direction supplied by its actual curvilinear thickening. The full cube calculated by the construction is
$$
\begin{aligned}
P^3={}&M^3-c_E+\sum_iw_i(3r_i+n_i)
+\sum_iw_i(w_i-1)\ell_i\\
&+2\sum_{i<j}w_iw_j e_{ij}.
\end{aligned}
\tag{15}
$$
The normal and node terms are part of the actual construction; none has been replaced by a formal source cube.

## The E5 rounding exception is excluded

For E3/E4, (7) gives $D=g^*f^*N_0$, proving nefness immediately. Consider E5 and put
$$
P_0=M-E,\qquad
D_0=K_T+P_0=f^*N_0-\frac12E.
\tag{16}
$$
Nefness of $N_0$ implies
$$
k_i\ge\left\lceil\frac{r_i}{2}\right\rceil.
\tag{17}
$$

Equations (12), (13), and (17) imply $k_i\ge r_i$ except for the single numerical possibility
$$
w_i=2,\quad r_i=2,\quad g_i=0,\quad v_i=0,\quad k_i=1.
\tag{18}
$$
Indeed $r_i=0$ is settled by (17), while $r_i=1$ is settled by integrality there. For $r_i\ge2$, the contact budget leaves only $w_i=1$, or $(w_i,r_i)=(2,2)$. Width one satisfies (14); in the last case (13) excludes every $g_i>0$ or $v_i>0$.

The exceptional possibility (18) exhausts $\sigma=4$. Connectedness of the whole support and $v_i=0$ then exclude every other residual component: none can meet $E$, and none can be joined to this component.

Here $n_i=-3$. The two exceptional-surface inequalities in the width-two construction reduce to
$$
1+\ell_i\ge0,\qquad -1-\ell_i\ge0.
$$
Thus $\ell_i=-1$. Both exceptional surfaces have zero $P^2$-degree, and (12) gives $P^2\widetilde E=0$. Since $Z$ is supported on exactly these surfaces,
$$
Z^3=P^2Z=0,
$$
contrary to the actual image-point positivity (10). Therefore (18) cannot occur, and
$$
\boxed{D_0C_i=k_i-r_i\ge0\quad\text{for every residual component}.}
\tag{19}
$$

The remaining global argument is precisely the accepted [E5 nefness mechanism](null-configuration-repair.md#global-nefness-in-e5). Its hypotheses are now produced in the enlarged fibre scope:

* Because $P=g^*P_0-B$ is nef and $B$ is effective, $P_0$ is nonnegative on every curve outside the finite support $\bigcup C_i$.
* Equation (19) makes $D_0$ nonnegative on that support.
* Any $D_0$-negative extremal ray must therefore be $K_T$-negative. Its exceptional surface cannot be $E$ and must meet $E$.
* The whole-fibre condition excludes an additional $M$-null exceptional surface. A point-type exceptional surface is impossible; in the E1 case, the ruled-surface intersection calculation gives multiplicity one along $E$.
* Its general ruling would have $M$-degree one and $f^*N_0$-degree $-1/2$, contradicting (1).

Thus $D_0$ and $D$ are globally nef. If $P$ is big, $D=P+K_W^\Omega$ is big. Point-exceptional intersection and section-ring invariance give (8), exactly as in the accepted reduced-star theorem.

## Produced bigness sector

Each of the following suffices.

* The actual complete $M$-map is birational. Its image is nonuniruled, so projection from $z$ cannot have surface image: that would make the original image covered by the vertex lines.
* E3/E4 has $\sigma=1$ and $h^0(T,M)\ge5$.
* E5 has $1\le\sigma\le3$ and $h^0(T,M)\ge8-\sigma$.
* The point ideal twisted by the polarization on the actual normal ample model is generated.

For the numerical criteria, $P^2\widetilde E>0$ forces $\widetilde E$ to dominate the image if $P^3=0$. Restriction would then inject all $h^0(T,M)-1$ sections of $P$ into the restricted system on $\widetilde E$. Its dimension is three for the quadric through one point, and $6-\sigma$ for plane conics through the actual length-$\sigma$ contact scheme. Every length at most three subscheme of the plane imposes independent conditions on conics; distinct-point replacement is unnecessary. The resulting contradiction proves bigness.

The maximal-contact raw cone case is still retained. At a node on $E$, the actual restriction cluster has length $w_i+w_j$; components of zero direct contact do not change this restricted-system argument.

## Consequence and remaining production gap

The operation now treats actual reduced intersecting residual curves and actual curvilinear nonreduced residual curves, including the local forms of two crossing branches and a doubled smooth branch. It retains the full ideal, every extraction, and its canonical discrepancy. With a nef target adjoint and one of the produced bigness sectors, it yields a genuine strict $\mu_{\mathrm{adj}}$ descent from (9).

The retained adjoint pencil supplies two local equations for its own base curve; it does not identify those equations with the complete $M$-fibre ideal. Consequently (2)–(3), unscaled generation of $M$, and target-adjoint nefness are not asserted for every propagated endpoint. Multiplicity greater than one along $E$, nonplanar or embedded residual structure, and failure of target-adjoint nefness remain outside the proved operation.

The original-target nefness gap has therefore not been removed universally. The substantive advance is an actual operation on a larger whole-scheme configuration, together with the new contact/width budget, exact node correction, and the geometric exclusion of the only additional E5 rounding case.
