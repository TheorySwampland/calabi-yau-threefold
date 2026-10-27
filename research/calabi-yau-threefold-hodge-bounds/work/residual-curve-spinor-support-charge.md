# Residual curve and spinor support charge

Date: 2026-10-27. Status: new conditional theorem for the remaining smooth residual-curve branch, pending separate mathematical review. In the degree-two isotropic plane case, the low triple can retain a curve after the two elliptic blowups. Its actual quadratic Koszul class removes the elliptic component but retains the full residual scheme. The resulting annihilator curve has a global minimum-selector degree charge. At the attachment point, the two spinor point charges and the complete-system base ideal are determined by the order of that class. A general opposite Serre curve has local delta at most one, even when the residual curve is null and remains in the coordinate base.

Within the same residual-curve hypotheses, the [subsystem-hull theorem](subsystem-spinor-hull-charge.md#result) strengthens the estimates $H[Z]\le V-1$ and at most three connected components to $H[Z]\le3V/4-1$ and at most two connected components; the original proof and weaker estimates below remain valid.

## Actual hypothesis and conclusion

Work on a smooth strict Calabi–Yau threefold with an integral nef-big minimum selector $H$ in the nonfibred branch. Put

$$
V=H^3,\qquad r=h^0(X,H),
\qquad h^0(X,H-B)\le1\quad(B>0).
\tag{1}
$$

Use the smooth nontrivial-two-torsion elliptic setting of [the free-plane theorem](isotropic-plane-spinor-localization.md#actual-hypothesis-and-conclusion):

$$
L=H|_C,\quad \deg L=1,\quad
N^*_{C/X}=T^{\oplus2},\quad
T=\mathcal O_C(p)L^{-1}\ne\mathcal O_C,\quad T^2=\mathcal O_C.
\tag{2}
$$

Let $F_m=H^0(X,I_C^m(H))$. The actual good rank-six relation has zero restriction to the adjacent span, one second-jet direction, and a Witt presentation

$$
ua+vc+bd=0,\qquad
u,v\longmapsto\text{a basis of }H^0(X,H)/F_2,
\qquad b\in F_2\setminus F_3,\quad a,c,d\in F_3.
\tag{3}
$$

All six sections in (3) are independent. After blowing up $C$ and then the fibre over $p$, write

$$
D=C\times\mathbf P^1,\qquad G=\mathbb F_1,\qquad
A=D\cap G,\qquad H_2|_G=A+2h.
\tag{4}
$$

Assume that the low triple $u,v,b$ gives the degree-two plane row on $G$: it has exactly one reduced restricted basepoint $q\in G\setminus A$, and blowing up $q$ resolves its restricted system. This note treats the curve alternative of [the local Artin-or-curve dichotomy](isotropic-plane-artin-base-charge.md#the-actual-residual-artin-algebra): in analytic coordinates at $q$,

$$
\boxed{J_2=(u_2,v_2,b_2)=(x,y),\qquad G=(z=0).}
\tag{5}
$$

Thus the actual transformed low base contains the smooth curve $(x,y)=0$. Its image is an integral residual component $N\subset X$, smooth at $p$, with tangent direction $q$ distinct from $[T_pC]$. No assumption is made that $N$ is positive for $H$, or that its remaining global attachment is reduced.

Name the spinor hulls so that the first canonical section of $E$ has wedges $u,v,b$ with its other three canonical sections. The full residual dualizing class constructed below is nonzero globally. Near $p$, its restriction to the smooth residual component is a function $h_N(z)$. There are two alternatives:

$$
\begin{array}{c|c|c|c}
\text{Residual class on }N&(t_{E,p},t_{F,p})&I_{W,2}\text{ at }q&\text{general }E\text{-Serre germ}\\ \hline
h_N=z^\nu\cdot\text{unit},\ \nu\ge2&(\nu,2)&(x,y,z^\nu)&\text{smooth at }p\\
h_N=0&(0,2)&(x,y)&\text{avoids }C.
\end{array}
\tag{6}
$$

Here $I_{W,2}$ is the actual ideal of all six transformed coordinates, and $t_{E,p}=\ell\mathcal Ext^1(E,\mathcal O_X)_p$, with the analogous definition for $F$. Both hulls are free along $C\setminus\{p\}$. A general canonical $F$-Serre curve avoids that punctured curve and has

$$
\boxed{\delta_p(C_F)\le1.}
\tag{7}
$$

There is an actual three-coordinate canonical subspace whose general section has an ordinary node at $p$ and hence equality in (7). Whenever the usual integral Serre-descent hypotheses apply, the Stein map is an isomorphism near every Serre point on $C$, including the inactive alternative. Consequently the correction for the complete series on the Stein curve satisfies

$$
\boxed{\eta_E|_C=0,\qquad \eta_F|_C\le1.}
\tag{8}
$$

The active alternative also determines the possible complete-system base. Its transformed ideal $I_{H,2}$ contains $I_{W,2}$, so

$$
\boxed{I_{H,2}=(x,y,z^{a_H}),\qquad 0\le a_H\le\nu.}
\tag{9}
$$

The value $a_H=0$ means that the complete system is free at $q$. In the inactive alternative, $I_{H,2}$ is either $(x,y,z^{a_H})$ for some finite $a_H\ge0$, or $(x,y)$; no finite upper bound on $a_H$ follows from the relation. If the finite alternative occurs, then $HN\ge a_H+2$.

Globally, the annihilator of the full residual class defines a nonempty pure Cohen–Macaulay curve $Z$. It excludes $C$, retains all nilpotent and null attachments on which the class is supported, and satisfies

$$
\boxed{
\frac V4\le H[Z]\le V-1,\qquad
H[Z_i]\ge\frac V4,\qquad
\rho_{Z_i}\ge\left\lceil\frac{r-1}{2}\right\rceil
}
\tag{10}
$$

for every connected component $Z_i$, where $\rho$ is the actual ambient restriction rank. In particular $Z$ has at most three connected components. The lower degree charge in (10) belongs to each entire annihilator component, including its attachment. It is not assigned to the reduced curve $N$ alone.

## The actual low base has two units of embedded length

Choose coordinates $(t,\xi,\upsilon)$ at $p$ with $C=(\xi,\upsilon)$. The quadratic initial forms of the low triple are

$$
u^{[2]}=t\xi+Q_u(\xi,\upsilon),\qquad
v^{[2]}=t\upsilon+Q_v(\xi,\upsilon),\qquad
b^{[2]}=Q_b(\xi,\upsilon)\ne0.
\tag{11}
$$

They form a net of conics on $\mathbf P(T_pX)$. By the restricted degree-two hypothesis, its common projective scheme consists of the two reduced points $o=[T_pC]$ and $q$. There is no further infinitely near basepoint. The actual low system is free on $D$, so any additional low-base curve meeting $C$ must pass through $q$ on the transformed space. Equation (5) supplies exactly one smooth branch there. Therefore the unmixed low base is locally $C\cup N$ near the entire curve $C$, and

$$
C\cap N=\{p\},\qquad \ell(C\cap N)=1.
\tag{12}
$$

Let $P=\mathbf C[t,\xi,\upsilon]$, let $Q$ be the ideal of the three quadrics in (11), and let $I_{o,q}$ be the saturated ideal of the two points. The latter is a complete intersection of degrees one and two. The canonical-module calculation for top Koszul homology used in [the free-plane proof](isotropic-plane-spinor-localization.md#the-conic-net-and-its-exact-embedded-length) gives

$$
H_1(K(Q))\simeq
\operatorname{Ext}^2_P(P/Q,P)(-6)
\simeq(P/I_{o,q})(-3).
\tag{13}
$$

Finite embedded modules do not change this Ext group. Since $\operatorname{Hilb}(P/I_{o,q},z)=(1+z)/(1-z)$, the Koszul Euler series yields

$$
\operatorname{Hilb}(P/Q,z)
=\frac{(1-z^2)^3}{(1-z)^3}
+\frac{z^3(1+z)}{1-z}
=\frac{1+z}{1-z}+z+z^2.
\tag{14}
$$

The two actual smooth transverse branches can be analytically straightened simultaneously. Thus the associated graded ring of their reduced union has ideal $I_{o,q}$. If $J=(u,v,b)$, its initial ideal contains $Q$ and is contained in $I_{o,q}$. The finite kernel between the actual low base and its unmixed union has dimension at most two by (14). Its degree-one dimension is one because $J\subset\mathfrak m_p^2$, whereas $I_{o,q}$ has a linear generator. Its degree-two dimension is also one because the three independent quadratic generators span only three of the four dimensions of $(I_{o,q})_2$. Hence

$$
\boxed{
\mathcal T=I_{C\cup N}/J,\qquad
\ell\mathcal T_p=2,\qquad \operatorname{in}(J)=Q.
}
\tag{15}
$$

There is no embedded module along $C\setminus\{p\}$, where the first jets of $u,v$ generate $I_C$.

## Remove only the elliptic component from the dualizing class

Let $B=V(u,v,b)$ globally, and let $B^{\mathrm u}$ be its full unmixed curve, retaining every generic multiplicity. The low triple has no common divisor by (1), so it has grade two. The high triple in (3) defines an actual global Koszul class

$$
\sigma\in H^0\!\left(B^{\mathrm u},\omega_{B^{\mathrm u}}(-H)\right).
\tag{16}
$$

This is the same identification as $\mathcal H_1(K(u,v,b)(2H))=\mathcal Ext_X^2(\mathcal O_B,\mathcal O_X)(-H)$; finite embedded modules have zero Ext in degrees one and two on the smooth threefold.

Write $R$ for the full residual scheme to the reduced component $C$ in $B^{\mathrm u}$. Near $p$ it is the smooth $N$; elsewhere every component, nilpotent layer and null attachment is retained. The actual union at (12) gives

$$
0\longrightarrow\mathcal O_C(-p)
\longrightarrow\mathcal O_{B^{\mathrm u}}
\longrightarrow\mathcal O_R\longrightarrow0.
\tag{17}
$$

Duality for these Cohen–Macaulay curves gives

$$
0\longrightarrow\omega_R
\longrightarrow\omega_{B^{\mathrm u}}
\longrightarrow\omega_C(p)\longrightarrow0.
\tag{18}
$$

Now $\omega_C(p)\otimes L^{-1}=T$ has no section. Therefore (16) has a unique lift

$$
\boxed{\eta\in H^0(R,\omega_R(-H)).}
\tag{19}
$$

This removes $C$, not the remaining scheme $R$. In particular no null component is normalized away or deleted.

The class $\sigma$ cannot be zero globally. If it were zero, the cycle $(a,c,d)$ would be a global Koszul boundary. The boundary sheaf has the exact presentation

$$
0\longrightarrow\mathcal O_X(-H)
\longrightarrow\mathcal O_X^3
\longrightarrow\mathcal B_1\longrightarrow0.
\tag{20}
$$

Nef-big vanishing gives $H^1(X,-H)=0$, so every global boundary is a constant skew-symmetric combination of $u,v,b$. That would put $a,c,d$ in their span, contradicting the six-dimensional support of (3). Thus $\eta\ne0$.

Define its full annihilator curve by

$$
\mathcal O_Z=\mathcal O_R/\operatorname{Ann}_{\mathcal O_R}(\eta).
\tag{21}
$$

As in [the section-atomic Serre construction](section-atomic-serre-cohomology.md#from-dual-cohomology-to-an-actual-serre-curve), multiplication by $\eta$ embeds $\mathcal O_Z$ in the pure dualizing sheaf. Hence $Z$ is pure Cohen–Macaulay and generically Gorenstein, and the induced section of $\omega_Z(-H)$ generates at every generic point.

This is also the actual zero scheme of the first canonical section $s_0$ of $E$. Indeed, the wedges $s_0\wedge s_i$ are $u,v,b$. A divisorial zero of $s_0$ would be a common divisor of those sections, which (1) excludes. Its actual Serre sequence is therefore

$$
0\longrightarrow\mathcal O_X\xrightarrow{s_0}E
\longrightarrow I_Z(H)\longrightarrow0.
\tag{22}
$$

To identify its class, lift the three low sections through this sequence. Their three remaining pairwise wedges form a Koszul cycle. Under the canonical-module identification in (16), its class is the image of the Serre class under finite duality $\omega_Z\hookrightarrow\omega_{B^{\mathrm u}}$. This can equally be checked in a local two-generator presentation of $I_Z$. The Serre class generates generically, so its annihilator in $\mathcal O_{B^{\mathrm u}}$ is precisely $I_Z$. Thus (21) agrees with the zero scheme in (22), and (19) identifies its local class near $p$ without a choice of another rank-two sheaf.

## The active class determines both point charges

Near $p$, write $N=(\rho,\tau)$ and let $z$ be its smooth parameter. If $\eta|_N$ is not identically zero, choose a trivialization in which it is $h_N(z)$. Then $Z=N$ near $p$, and the actual Serre presentation is

$$
E\simeq\operatorname{coker}
\left[
\mathcal O\xrightarrow{(h_N,-\tau,\rho)}\mathcal O^3
\right].
\tag{23}
$$

Let $e_0,e_1,e_2$ be these three generators. The determinant identifications can be chosen as $e_0\wedge e_1=\rho$, $e_0\wedge e_2=\tau$, and $e_1\wedge e_2=h_N$.
Write the other three canonical sections as

$$
s_i=\gamma_i e_0+\alpha_i e_1+\beta_i e_2,
\qquad f_i=\rho\alpha_i+\tau\beta_i,
\qquad(f_1,f_2,f_3)=(u,v,b).
\tag{24}
$$

All $\alpha_i,\beta_i$ vanish at $p$, since the low sections have ordinary order two. Along $N$, the matrix of these coefficients has the form

$$
\begin{pmatrix}\alpha_1&\alpha_2&\alpha_3\\
\beta_1&\beta_2&\beta_3\end{pmatrix}\Big|_N
=zM_1+O(z^2),\qquad \operatorname{rank}M_1=2.
\tag{25}
$$

The rank statement is exactly the reducedness of the conic-net basepoint $q$: its three conics have two independent transverse first derivatives there. Thus their two-by-two coefficient minors have common order exactly two on $N$. By (24), the high coordinates restrict to $h_N$ times these minors.

On the other hand, every $s\in F_3$ has ordinary order at least four at $p$. Its cubic normal coefficient is a section of

$$
L\otimes\operatorname{Sym}^3N^*_{C/X}
\simeq\mathcal O_C(p)^{\oplus4},
\tag{26}
$$

and therefore vanishes at $p$. Equivalently, $s\in tI_C^3+I_C^4$ locally. It follows that

$$
\nu:=\operatorname{ord}_p(h_N)\ge2,
\qquad \min\operatorname{ord}_p\{a|_N,c|_N,d|_N\}=\nu+2.
\tag{27}
$$

In particular $HN\ge\nu+2$, since at least one of these global sections of $H|_N$ is nonzero. Dualizing (23) gives the exact point charge

$$
t_{E,p}=\ell\bigl(\mathcal O_{X,p}/(\rho,\tau,h_N)\bigr)=\nu.
\tag{28}
$$

If $\eta$ vanishes identically on $N$, its annihilator support is empty near $p$. Then (22) makes $E$ free there with $s_0$ a unit. This proves the inactive $E$ assertion in (6), even if $\eta$ is nonzero elsewhere on $R$.

For the other hull there is a uniform calculation. Dropping the coefficient of $s_0$ identifies the kernel of the four canonical sections with the syzygies of the low triple. Thus

$$
F^*\simeq M:=\operatorname{Syz}(u,v,b).
\tag{29}
$$

Locally $M$ is rank-two reflexive with trivial determinant, so $M^*\simeq M$. From $0\to M\to\mathcal O^3\to J\to0$ and $0\to J\to\mathcal O\to\mathcal O_B\to0$,

$$
\mathcal Ext^1(F,\mathcal O_X)_p
\simeq\operatorname{Ext}^3_{\mathcal O_{X,p}}(\mathcal O_{B,p},\mathcal O_{X,p}).
\tag{30}
$$

Local duality identifies the last module with the Matlis dual of the full finite embedded module in (15). Consequently $t_{F,p}=2$ in both alternatives.

## Compare the coordinate and complete ideals

The chart of $Y_2$ at $q$ is also the ordinary blowup chart of $p$ in the direction $q$. Every section of $H$ has ordinary order at least two at $p$, and its transform is obtained there by dividing by $z^2$. Equation (25) shows that the high coordinates modulo the low ideal $(x,y)$ generate $(h_N)$ after this division. Hence the six-coordinate ideal is exactly the one in (6).

Every ideal containing $(x,y)$ is the inverse image of an ideal in the discrete valuation ring $\mathbf C\{z\}$. This proves (9), including the full scheme structure and every nilpotent layer. In the inactive case it gives precisely the finite-or-curve alternative stated after (9). When the complete ideal is finite of exponent $a_H$, one actual complete section restricts to $N$ with order $a_H+2$ at $p$, proving $HN\ge a_H+2$. In particular an $H$-null $N$ can only occur in the inactive alternative, and then the complete ideal retains the curve.

The curvilinear ideals have a direct adjoint accounting. Resolving only $(x,y,z^n)$ takes $n$ ordinary point blowups in the normal $z$ direction, each with multiplicity one. Using $H_2^3=V-7$ and $K_{Y_2}H_2^2=6$, the partially transformed line bundle satisfies

$$
\boxed{\widehat H^3=V-7-n,\qquad
K_{\widehat X}\widehat H^2=6+2n.}
\tag{31}
$$

For the six-coordinate system in the active case, $n=\nu$; for the actual complete system at this point, $n=a_H\le\nu$. Other base loci remain untouched, and no global nefness of this partial transform is asserted. Neither $a_H$ nor $\nu$ is identified with a finite first-image cohomology length: the contracted-ruling issue of [the canonical-residue note](first-image-canonical-residue.md) remains relevant to that separate comparison.

## The opposite Serre node retains the null branch correctly

The three coordinate projections $M\to\mathcal O$ in (29) are three actual canonical sections of $F$. A general constant combination can be changed to the third projection after a constant change of basis $f,g,k$ of the low triple. Its zero curve is

$$
I_{C_F}=(f,g):k=(f,g):J=(f,g):I_{B^{\mathrm u}}.
\tag{32}
$$

The finite embedded module does not alter the last colon: it would otherwise give a finite-length submodule in the one-dimensional Cohen–Macaulay ring $\mathcal O_X/(f,g)$. Thus (32) links away the full unmixed base, including both $C$ and $N$ near $p$.

Two general conics in the net meet transversely at $o$, $q$ and two further distinct moving points. After blowing up $p$, the complete intersection of the corresponding actual sections is smooth and transverse to the exceptional plane at all four points. Its four local branches are therefore smooth with distinct tangent directions. Linking away $C$ and $N$ leaves two smooth branches with distinct tangents. Their union is analytically an ordinary node, proving equality in (7) for this three-coordinate subspace.

The full four-coordinate canonical family contains this family. Its relative Serre quotients give a flat local family of pure Cohen–Macaulay curves on an open parameter neighborhood: the universal section is fibrewise injective, and its rank-one quotient is the corresponding ideal sheaf. The same analytic delta-semicontinuity argument used in [the finite Artin theorem](isotropic-plane-artin-base-charge.md#the-first-point-blowup-costs-exactly-two-units-of-genus) gives (7) for a nonempty open set of the full canonical family. Reducedness near $p$ also holds on that open set.

In the active case a general canonical section of $E$ has a unit coefficient of $e_0$ in (23). Eliminating $e_0$ makes its Serre ideal

$$
(\rho-h_N B,\ \tau+h_N A),\qquad A,B\in\mathfrak m_p.
\tag{33}
$$

Its linear terms are $\rho,\tau$, so the curve is smooth at $p$, tangent to $N$. In the inactive case the unit section instead makes the general curve avoid $p$.

Both canonical families avoid $C\setminus\{p\}$. For $E$, use a local frame with $s_0$ a unit. The other columns are $(\alpha_i,f_i)$. The three high wedges lie in $I_C^3$, while the first jets of $u,v$ are independent and that of $b$ is zero. Their first-order wedge equations force every $\alpha_i|_C=0$. Thus only $s_0$ has nonzero canonical residue there. In the syzygy presentation for $F$, the projection corresponding to $b$ is a unit along the punctured curve; the other projections and the fourth canonical section have zero residue. General constant coefficients give the asserted avoidance along the entire punctured curve.

It remains to justify descent without discarding an $H$-null $N$. Any $H$-null integral curve through $p$ is contained in the complete base: every $H$-section vanishes at $p$, and a section of a degree-zero line bundle on its normalization that vanishes at a point is zero. Such a curve is therefore contained in the six-coordinate base. In the inactive alternative its only possible local tangent directions are $o$ and $q$. The node in (32) has the two different moving tangent directions, so neither local branch can be a contracted component. The active $E$ curve is also not contracted: the active six-coordinate base has only the curve $C$ near $p$, whose tangent direction differs from that in (33).

The full-ring ample morphism has fibres of dimension at most one by [the minimum ample-model theorem](minimum-selector-cdv-ample-model.md#every-crepant-valuation-is-already-visible-on-the-smooth-source). There are finitely many irreducible components in its fibre through $p$. For each such component, the condition that a canonical section vanish identically on it is closed and linear. The displayed three-coordinate nodal family avoids all of them through $p$. A general section in the full family therefore does so as well.

Under the integral Serre-descent hypotheses, let $g:C_F\to\overline C_F$ be the actual Stein map, with $g_*\mathcal O_{C_F}=\mathcal O_{\overline C_F}$. No contracted curve component passes through $p$. Consequently $p$ is an isolated point of its fibre. Connectedness of a Stein fibre forces that fibre to be zero-dimensional; properness then makes $g$ finite near it, and $g_*\mathcal O=\mathcal O$ makes it an isomorphism there. The same argument applies to the active smooth $E$ curve. A complete-series base blowup on the integral Stein curve is finite birational locally and loses at most its local delta invariant. This proves (8), while retaining every null attachment elsewhere in the full Serre scheme.

## The global charge lies on the full annihilator support

For each connected component $Z_i$ of (21), the restricted class generates $\omega_{Z_i}(-H)$ generically. Nef-big vanishing produces its actual reflexive Serre extension. All three independent low sections vanish on $Z_i$, so that sheaf has at least four global sections. The [minimum-selector small-Serre theorem](minimum-selector-small-serre-curve.md#result) gives

$$
H[Z_i]\ge V/4.
\tag{34}
$$

Duality also gives $H^1(Z_i,H)\ne0$, so [section atomicity](section-atomic-serre-cohomology.md#result) supplies the restriction-rank inequality in (10). These arguments apply to the entire actual scheme $Z_i$, including its nilpotent and null attachments.

Two general low sections form a complete intersection of class $H^2$. Its cycle contains $C$ and $Z$, with their actual multiplicities. The scheme $Z$ has no component $C$, and $HC=1$. Nefness therefore gives

$$
H[Z]+1\le H\cdot H^2=V.
\tag{35}
$$

Equations (34)–(35) prove (10) and the bound of three on the number of connected components. In particular, the active residual dualizing support cannot be entirely null or contained scheme-theoretically in the complete base.

There is a sharper numerical specialization when the full annihilator support is exactly the integral curve $N$. Put $e=HN$ and $g=p_a(N)$. The active class embeds $\mathcal O_N$ in $\omega_N(-H)$ and has a zero of order $\nu$ at the smooth point $p$. Hence

$$
2g-2-e\ge\nu.
\tag{36}
$$

The section-atomic rank bound and Clifford's inequality for the invertible sheaf $H|_N$ give $e\ge2\lceil(r-1)/2\rceil-2\ge r-3$. Here the multiplication pairing $H^0(N,H)\times H^0(N,\omega_N(-H))\to H^0(N,\omega_N)$ has no zero divisors because $N$ is integral. The Hopf dimension inequality, combined with Riemann–Roch, gives $2h^0(N,H)\le e+2$. The needed nonvanishing of $H^1(N,H)$ is supplied by the same dualizing class.

If $N$ is also globally lci, the two-by-two low normal-jet minors are sections of $\omega_N^{-1}(2H)$, and some such section is nonzero. By (25) it vanishes to order two at $p$, so $2e-(2g-2)\ge2$, or $g\le e$. Thus this integral lci specialization satisfies

$$
\boxed{
\max\{V/4,\ r-3,\ \nu+2\}\le e\le V-1,
\qquad \frac{e+\nu+2}{2}\le g\le e.
}
\tag{37}
$$

With additional residual attachment, (34) and the restriction-rank charge remain statements about the full annihilator component. No genus bound for its reduced $N$ is inferred by dropping the attachment. The degree-one plane row, its infinitely near pair, the line-image branch, and a uniform choice of an actual relation avoiding every residual curve remain open.
