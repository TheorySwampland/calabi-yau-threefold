# Rational base volume and conductor

Date: 2026-10-23. Status: new bounds on the normalized base ideal and normalized conductor of a degree-six primitive map, an all-degree low-curve reduction for base points, and an actual obstruction to extracting a bounded polarization from pluricanonical sections of the finite Stein model. No uniform primitive-volume bound is proved.

Subsequent update: the [complete-image degree theorem](general-small-degree-image.md) now gives \(H^3\le246\) for nonfree degree-five maps and \(H^3\le84\) for nonfree degree-six maps. The [conductor and pencil theorem](general-conductor-volume-selection.md) also bounds the actual nodal conductor's arithmetic genus and proves rationality of the normalization singularities. It uses the ambient fixed-part intersection identity to turn a genus-\(g\) pencil on a resolved general section into \(H^3\le72(g-1)+21\), in every generically finite primitive-map degree. The older normalized-curve estimates remain valid; arithmetic conductor data are no longer an uncontrolled step.

Let \(X\) be a smooth strict projective Calabi–Yau threefold in the [input class](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X)=1\), and let \(H\) be numerically primitive and ample. Suppose that its complete system is nonfree and generically finite. On the normalized graph \(\Gamma\), or a smooth resolution dominating it, write

\[
P=p^*H=M+F,
\qquad M=g^*A,
\qquad F\ge0,
\tag{1}
\]

where \(\mathfrak b\) is the base ideal, \(\mathfrak b\mathcal O_\Gamma=\mathcal O_\Gamma(-F)\), and \(A\) is the ample hyperplane pullback on the normalization of the image. Put

\[
d=H^3,
\quad s=h^0(X,H),
\quad c=c_2(X)H,
\quad \delta=\deg g,
\quad a=A^3,
\quad \ell=d-\delta a.
\tag{2}
\]

The [preceding selection note](general-primitive-rational-selection.md) proves \(\ell\ge1\), and, when \(\delta=6\),

\[
\ell=18-\frac c2-6\epsilon\le18,
\qquad
\epsilon=a-(s-3)\ge0.
\tag{3}
\]

The new estimates use this bounded loss of volume to control base data on the original \(X\).

## Exact base-curve contribution

For each irreducible base curve \(C\), let

\[
e_C=e(\mathfrak b_{\eta_C}),
\qquad h_C=H\cdot C,
\tag{4}
\]

where \(e\) denotes Hilbert–Samuel multiplicity in the regular two-dimensional local ring at its generic point. The codimension-two Segre identity is

\[
-p_*F^2=\sum_Ce_C[C].
\tag{5}
\]

One can read (5) directly from two general sections: their localized equations form a minimal reduction of the base ideal, so their intersection multiplicity along \(C\) is \(e_C\). Consequently

\[
u:=\sum_Ce_Ch_C=-PF^2=FPM.
\tag{6}
\]

Since \(P^2F=0\), expanding the difference of cubes gives the exact equality

\[
\boxed{\ell=\sum_Ce_Ch_C+FM^2.}
\tag{7}
\]

The nonfree nef-system argument in the preceding note gives \(FM^2\ge1\). Thus

\[
\sum_Ce_Ch_C\le\ell-1.
\tag{8}
\]

In particular, the degree-six branch has weighted base-curve degree at most 17. Under the established [very ample multiple \(10H\)](numerical-route.md#bounded-volume-lemma), its reduced base curve has projective degree at most 170. This statement concerns the curve inside its own linear span; it is not a bound on the degree of \(X\).

## Every Rees divisor has a finite budget

On \(\Gamma\), write \(F=\sum_Eb_EE\). These exceptional primes are exactly the Rees valuations of \(\mathfrak b\), and \(b_E=v_E(\mathfrak b)>0\). Unlike the previous trace estimate, the next bound includes Rees divisors whose image on the target is only a curve.

If \(E\) dominates a base curve \(C\), let

\[
m_E=\deg(M|_{E_{\eta_C}})>0.
\]

Positivity follows because \(-F\) is relatively ample for the normalized blowup. The local multiplicity formula gives

\[
e_C=\sum_{E\to C}b_Em_E.
\tag{9}
\]

If \(E\) is centered at a point, \(P|_E\) is trivial and \(M|_E=-F|_E\) is ample. Hence

\[
w_E=M^2E\in\mathbb Z_{>0}.
\]

All \(h_C,m_E,w_E\) are positive integers. Combining (7) and (9) proves

\[
\boxed{\sum_{E\text{ Rees}}b_E\le\ell.}
\tag{10}
\]

Thus a degree-six system has at most 18 Rees divisors and total Rees base order at most 18. By the valuative characterization of integral closure, one also has

\[
(\sqrt{\mathfrak b})^{18}\subset\overline{\mathfrak b}
\qquad (\delta=6).
\tag{11}
\]

Indeed, a function in \(\sqrt{\mathfrak b}\) has value at least one at each normalized Rees valuation, whereas every \(b_E\le18\).

For an isolated base point \(x\), its contribution to \(FM^2\) is its three-dimensional multiplicity:

\[
e_x=e(\mathfrak b_x)=\sum_{E\to x}b_EM^2E.
\]

Therefore

\[
\sum_Ce_Ch_C+\sum_{x\text{ isolated}}e_x\le\ell.
\tag{12}
\]

A three-generator minimal reduction in the regular local ring gives

\[
\operatorname{length}(\mathcal O_{X,x}/\mathfrak b_x)\le e_x.
\tag{13}
\]

These isolated ideals contain \(\mathfrak m_x^\ell\), so they are determined by jets of order at most \(\ell-1\). For degree six their total colength is at most \(18-u\). This assertion does not concern embedded defects at special points on a base curve.

## Generic transverse type

For a general \(D\in|H|\), Kawamata's lc/slc theorem used in the [primitive base-locus argument](general-primitive-base-locus.md#local-bound-over-a-base-curve) makes its transverse equation along a curve smooth or nodal. After completion and algebraic closure of \(k(C)\), the localized ideal has one of the forms

\[
(u,v^r),
\qquad
(uv,u^a,v^b),
\qquad
(uv,u^a+v^b),
\quad a,b\ge2.
\tag{14}
\]

For the smooth case, take a general equation as the parameter \(u\); the quotient ideal in the regular one-dimensional ring is \((v^r)\). For the nodal case, take a general equation to be \(uv\). Modulo \(uv\), let \(a,b\) be the minimal branch orders. Normalize a general element attaining both orders to \(u^a+v^b\) by formal coordinate changes. Multiplication by \(u,v\) supplies \(u^{a+1},v^{b+1}\). The remaining leading-term subspace either spans \(u^a,v^b\), or is their diagonal line. This gives (14).

Their multiplicities are respectively \(r,a+b,a+b\). In the nodal cases the integral closure is \((uv,u^a,v^b)\). The Rees data \((b_E,A_X(E))\) are

\[
(r,r+1)
\quad\text{in the smooth case},
\]

\[
(a,a),\ (b,b)
\quad\text{in the nodal case},
\tag{15}
\]

with the two nodal valuations coinciding when \(a=b=2\). In particular, every curve-centered Rees divisor satisfies

\[
a_X(E)\le b_E.
\tag{16}
\]

For degree six, (8) bounds the generic geometric types by \(r\le17\) or \(a+b\le17\). This is a finite list after the stated field extension; it does not bound descent data or variation at special points of the curve.

If there is no point-centered Rees divisor, (16) improves the previous signed-trace bound to

\[
\delta A^2\Delta^-\le E_pM^2\le FM^2=\ell-u,
\tag{17}
\]

where \(\Delta=\delta^{-1}g_*(R_g-E_p)\). The separate contribution of point-centered valuations is precisely what prevented this sharper estimate in the general case.

## Conductor support

Let \(C_{\mathrm{nn}}\) be the reduced curve along which a general \(D\in|H|\) is nonnormal. Every component has nodal transverse type, so its local base multiplicity is at least four. Equation (8) gives

\[
H\cdot C_{\mathrm{nn}}
\le\left\lfloor\frac{\ell-1}{4}\right\rfloor.
\tag{18}
\]

The normalization of the conductor has generic degree two over this support. In particular, for degree six the reduced conductor image has total \(H\)-degree at most four, and its normalized double cover has pullback \(H\)-degree at most eight.

The support may be singular. The next argument bounds the genera of the normalized conductor without assuming smoothness of that support.

Fix an integral component \(C\subset C_{\mathrm{nn}}\), and write

\[
\nu:\widetilde C\longrightarrow C\subset X,
\qquad h=H\cdot C,
\qquad g_C=g(\widetilde C).
\]

Saturate \(d\nu(T_{\widetilde C})\) in \(\nu^*T_X\). The resulting line subbundle and quotient have the form

\[
L=T_{\widetilde C}(R),\quad R\ge0,
\qquad N=\nu^*T_X/L,
\qquad r=\deg R.
\]

Since \(K_X\sim0\),

\[
\deg N=2g_C-2-r.
\tag{19}
\]

The local equation \(f\) of \(D\) and its first derivative vanish along the reduced \(C\subset\operatorname{Sing}(D)\). Its second derivative therefore transforms tensorially under coordinate changes and changes of local trivialization of \(H\). Differentiating \(df\circ\nu=0\) shows that this Hessian annihilates the tangent image, and hence its saturation. It gives a global quadratic form

\[
q\in H^0\!\left(\widetilde C,
\operatorname{Sym}^2N^*\otimes\nu^*H\right).
\tag{20}
\]

The transverse ordinary node makes \(q\) generically nondegenerate. Its discriminant is a nonzero section of \((\det N^*)^{\otimes2}\otimes(\nu^*H)^{\otimes2}\), of degree

\[
b_{\mathrm{disc}}=2h-4g_C+4+2r.
\tag{21}
\]

Embed \(X\) by \(10H\). Two general hyperplanes induce a basepoint-free pencil on \(\widetilde C\), of degree \(10h\). Its differential factors through \(d\nu\), so its ramification divisor contains \(R\). Riemann–Hurwitz gives

\[
r\le2g_C-2+20h.
\]

Substituting into (21) proves

\[
\boxed{b_{\mathrm{disc}}\le42h.}
\tag{22}
\]

The conductor's quadratic function-field extension is obtained by adjoining the square root of this discriminant. After normalization, its branch divisor consists of the odd-order discriminant zeros, so its branch degree is at most \(42h\).

A generic plane projection of the \(10H\)-embedded curve is birational onto a plane curve of degree \(10h\). Thus

\[
g_C\le\frac{(10h-1)(10h-2)}2.
\tag{23}
\]

If the normalized conductor double cover is connected, Riemann–Hurwitz and (22)–(23) give

\[
g(\widetilde{\overline C})
\le2g_C-1+21h
\le100h^2-9h+1.
\tag{24}
\]

If the cover is disconnected, its two components are copies of \(\widetilde C\), and their total genus also satisfies the last bound.

For degree six, the sum of the positive integral \(h\)'s is at most four. Since \(100h^2-9h+1\) is superadditive on positive integers, the combined bounds are

\[
\boxed{\text{total normalized-conductor branch degree}\le168,}
\]

\[
\boxed{\text{sum of normalized-conductor genera}\le1565.}
\tag{25}
\]

When \(C\) is smooth one can use \(r=0\) directly: the discriminant degree is \(2h-4g_C+4\), and a connected conductor double cover has genus at most \(h+1\). The larger constants in (25) permit singular support uniformly.

These conclusions concern the normalizations and their finite double-cover ramification. They do not bound the arithmetic genus or gluing data of a singular conductor scheme. Nevertheless, a morphism from such a normalized conductor to a smooth curve of genus greater than 1565 must be constant, which can be used when a surface pencil has already been constructed.

## What normalized base data do not control

Rees valuations alone do not bound the discrepancy between a base ideal and its integral closure. The local ideals

\[
I_N=(u^2,v^2,z^Nuv)\subset\mathbb C[u,v,z]
\tag{26}
\]

have constant integral closure \((u,v)^2\) and constant generic transverse multiplicity four, while

\[
\overline I_N/I_N\simeq\mathbb C[z]/(z^N).
\tag{27}
\]

General members are transversely nodal near the origin. Thus the lc/slc condition does not itself remove hidden special-point length. This is a local warning, not a constructed global complete primitive system. Global completeness, the bounded curve degree, and the moving-volume contribution may still impose additional restrictions.

## An all-degree reduction for a base point

There is a separate numerical restriction that does not depend on \(\delta\). [Kawamata, *On Fujita's freeness conjecture for 3-folds and 4-folds*, Theorem 3.1 and Introduction, Conjecture 2](https://arxiv.org/html/alg-geom/9510004#S3) proves generation of \(K_X+H\) at a smooth point \(x\) when

\[
H^3>27,
\qquad H^2S\ge9\text{ for every surface }S\ni x,
\qquad HC\ge3\text{ for every curve }C\ni x.
\tag{28}
\]

For the present rank-one primitive class, every effective prime surface has numerical class \(mH\) with \(m\ge1\). Thus \(H^3\ge28\) makes the surface condition automatic. Since \(K_X\sim0\), the contrapositive gives

\[
\boxed{d\ge28,\quad x\in\operatorname{Bs}|H|
\ \Longrightarrow\ \exists C\ni x\text{ with }H\cdot C\le2.}
\tag{29}
\]

The curve supplied by (29) need not be a component of the base locus. Its existence alone is insufficient for a cube bound: controlling the family of these degree-one and degree-two curves is a further geometric step.

## Canonical sections of the finite Stein model can increase

A possible alternative would be to use the effective canonical divisor of the finite Stein model. It is essential not to assume that its reflexive pluricanonical section space has dimension one merely because it is birational to \(X\).

Here is an actual primitive complete-system example. In \(\mathbb P(1,1,1,1,2,3)\), with coordinates \(x_0,x_1,x_2,x_3,y,z\), take

\[
X=\{yx_0+F_3(x)=0,\quad z^2+y^3+F_6(x)=0\},
\tag{30}
\]

for general cubic and sextic forms in the weight-one coordinates. This is smooth: outside \(x_0=\cdots=x_3=0\), the variable cubic and sextic forms give Bertini smoothness; at the unique point on the weighted line \(\mathbb P(2,3)\), both \(y,z\) are nonzero and the two Jacobian rows are independent. The two quotient vertices of the ambient space do not lie on \(X\).

Weighted complete-intersection adjunction, cohomology and Picard theory give

\[
K_X\sim0,
\qquad \rho(X)=1,
\qquad H=\mathcal O_X(1),
\qquad H^3=3,
\qquad h^0(X,H)=4.
\tag{31}
\]

The cohomology vanishings make \(X\) strict, and the cube three makes \(H\) numerically primitive. The relevant primary statements are [Dolgachev, *Weighted projective varieties*, Theorems 3.2.4, 3.3.4 and 3.4.4](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/weighted82.pdf#page=20).

The complete system consists of the four \(x_i\) and has one reduced base point \(P\). Locally, \(x_1,x_2,x_3\) are coordinates and the first equation makes \(x_0\) vanish to order three. Blowing up \(P\) resolves the map, with exceptional plane \(E\) and

\[
M=p^*H-E,
\qquad M^3=2.
\tag{32}
\]

Eliminating \(y\) gives its normal finite Stein model

\[
T=\{w^2=x_0F_3^3-x_0^4F_6\}
\subset\mathbb P(1,1,1,1,5),
\qquad w=zx_0^2.
\tag{33}
\]

For general forms the branch is reduced, so this double cover is normal. If \(\pi:T\to\mathbb P^3\) is its finite map, the degree-ten branch formula gives

\[
K_T=\pi^*\mathcal O_{\mathbb P^3}(1)\text{ ample},
\qquad K_T^3=2,
\]

\[
h^0(T,mK_T)
=h^0(\mathbb P^3,\mathcal O(m))
+h^0(\mathbb P^3,\mathcal O(m-5)).
\tag{34}
\]

In particular, \(h^0(T,K_T)=4\).

The disappearing divisor is also explicit. The prime \(D=(x_0=0)\in|H|\) maps to the plane cubic \(C=(x_0=F_3=0)\); its general fiber is an elliptic curve in \(\mathbb P(1,2,3)\). On the blowup, its strict transform is \(D'=p^*H-3E\). If \(h:W\to T\) is the Stein birational morphism, then

\[
K_W=2E=h^*K_T-D'.
\tag{35}
\]

The negative discrepancy explains why the pluricanonical sections in (34) do not extend to regular pluricanonical forms on \(X\). It also shows that a divisor lost from the original source need not be contracted along rational curves: here it is contracted along elliptic curves.

The conditional statement remains valid. If every prime divisor of \(X\) survives as a prime on a normal birational model \(T\), any reflexive pluricanonical section on \(T\) is regular at every divisorial valuation represented on \(X\). It therefore extends to \(X\), and its section space has dimension at most one. Example (30) shows that survival cannot be assumed for a complete primitive map.

For \(s\ge3\), a lost source divisor cannot map to a point: all hyperplanes through that point would pull back to sections vanishing along the divisor, whereas primitivity permits at most one independent such section. If it maps to a curve, the same argument says that this curve spans at least a hyperplane of \(\mathbb P^{s-1}\), so its hyperplane degree is at least \(s-2\). Controlling such curve contractions is the missing global hypothesis in this pluricanonical approach.

The present results bound substantial base and conductor data in degree six, and locate every large-volume base point on a low-degree curve for all map degrees. They do not yet select an ample divisor of uniformly bounded cube on the remaining rank-one sources, and the behavior in (34) prevents substituting finite-Stein canonical volume for that selection.
