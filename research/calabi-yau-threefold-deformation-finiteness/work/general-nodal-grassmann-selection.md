# Nodal selection from the normalized cotangent Grassmannian

Date: 2026-10-24. Status: a complete proposed selection argument using the normalization of an actual cotangent Grassmannian. It removes the Euler sign condition for a nonempty nodal target. The new deduction awaits independent review; unrestricted deformation finiteness remains unresolved.

Continuation: [small-contraction deformation](general-small-contraction-deformation.md) records an actual obstruction to universal projective nodal deformation at virtual Euler number zero. The separate [triple-conductor obstruction](general-triple-conductor-obstruction.md) shows that the reduced-conductor pair for a \(cA_2\) germ is not log canonical and that its adjusted module has a negative asymptotic point correction. These results leave the nodal theorem below intact and identify obstacles to its nonnodal Euler-zero extension.

Continuation: [dual-ideal selection](general-dual-ideal-singular-selection.md) strictly extends the selector below to every nonempty isolated hypersurface target, with no Euler restriction under the same ample-section hypothesis. Its actual positive point modification does not require normalization or an auxiliary log-canonicity condition; the nodal normalization proof remains unchanged.

## Result

Retain the setup of the [nodal cotangent theorem](general-nodal-cotangent-selection.md): a projective nodal Gorenstein Calabi–Yau threefold \(Y\), a smooth strict projective small crepant resolution \(f:X\to Y\), and a nef class \(\beta\) with

\[
\nu(\beta)=2,\qquad c_Y(\beta)=c_2(X)f^*\beta=0.
\]

Let \(W\) be its minimal rational linear envelope, and assume that \(\beta|_S\) is ample on a general sufficiently ample Cartier surface avoiding the nodes. Write \(n\) for the number of nodes and

\[
\eta=\int_Yc_3^{\rm vir}(Y)=c_3(X)-2n.
\tag{1}
\]

**Theorem.** If \(n>0\), rational nef Chern-zero classes span \(W\), with no restriction on \(\eta\). The same conclusion holds when \(n=0\) and \(\eta\ne0\). Every selected class annihilates every original \(\beta\)-null curve and retains the constraints of the preceding null-flop history. If \(\beta^2W=0\), a nonzero selected class gives a fibration under the accepted numerical-semiampleness input, and the fibration transports through that history.

The negative-\(\eta\) case is the cotangent theorem. For positive \(\eta\), a different actual sheaf has the opposite virtual Chern term. Its normalization adds the strictly positive term

\[
\frac{n,m(m+1)}6
\tag{2}
\]

to the rank-normalized Euler characteristic. This term also detects \(\eta=0\): choose a sufficiently small positive linear growth rate for \(m\) and lattice approximants whose absolute error tends to zero. Tangency is not needed for the span statement.

For general isolated Gorenstein terminal targets with a smooth small crepant resolution, the [projective deformation and specialization argument](general-terminal-deformation-selection.md) now gives the same span whenever \(\eta_{\rm vir}\ne0\), of either sign, or whenever the target is not smoothable. In the latter case Namikawa's general nodal target remains singular, so the theorem above applies even if its virtual Euler number is zero. The smoothable, nonnodal, virtual-Euler-zero case is not covered by this deduction.

## Local geometry

Work over \(\mathbf C\). Let \(V=\mathbf C^4\) carry a nondegenerate quadratic form \(q\), let \(Y=\{q(x)=0\}\subset V\), and let \(B=\operatorname{Gr}(2,V)\) parametrize two-dimensional subspaces \(U\subset V\). Write \(\mathcal U\) for its tautological subbundle and
\[
\theta=\det\mathcal U^*=\det(V/\mathcal U).
\]
Line bundles from \(B\) will also be denoted by \(\theta\) after pullback. The local model of \(\operatorname{Gr}_Y(\Omega_Y^1,2)\) is
\[
G=\{(x,U):x\in U,\ q(x)=0\}\subset\operatorname{Tot}(\mathcal U).
\tag{L1}
\]
Indeed, a rank-two quotient of the cotangent presentation must kill the gradient vector; the quadratic form identifies that vector with \(x\). Let \(i:B\hookrightarrow G\) be the zero section.

**Resolution of the normalization.** Define
\[
N=\{(\ell,U):\ell\subset U\subset V,\ \dim\ell=1,\ q|_\ell=0\}.
\]
Projection to the isotropic line makes \(N\) a \(\mathbf P^2\)-bundle over the smooth quadric \(Q^2\subset\mathbf P(V)\). Thus \(N\) is smooth of dimension four. Let \(\ell\) also denote its tautological line bundle, put
\[
Z=\operatorname{Tot}(\ell),\qquad E\subset Z\text{ the zero section},
\]
and define \(f:Z\to G\) by forgetting the line. This map is proper, since its incidence description is closed in \(G\times\mathbf P(V)\), and is an isomorphism over \(x\ne0\), where necessarily \(\ell=\mathbf Cx\).

The hypersurface \(G\) is reduced and irreducible: it is generically reduced, every component meets \(x\ne0\), and that open subset is isomorphic to an open subset of the irreducible variety \(Z\). Its Stein factorization is
\[
Z\xrightarrow{\rho}\overline G\xrightarrow{\nu}G,
\tag{L2}
\]
where \(\nu\) is the normalization. Here one may use the normality of \(Z\), or the explicit local normalization below, to identify the finite Stein factor with the integral closure.

Over \((0,U)\), the fiber of \(f\) consists of the isotropic lines in \(U\): there are two reduced points if \(q|_U\) has rank two, one point if it has rank one, and \(\mathbf P^1\) if \(U\) is totally isotropic. The totally isotropic locus is
\[
\operatorname{OGr}(2,4)\simeq\mathbf P^1\sqcup\mathbf P^1.
\]
Thus the positive-dimensional fiber locus in \(Z\) has dimension two. Proper quasi-finite birational maps to a normal variety are isomorphisms, so \(\rho\) is an isomorphism away from this locus. In particular, \(\rho\) is small: its exceptional locus has codimension three in the smooth fivefold \(Z\).

**Conductor and codimension-one crossing.** At a point of the zero section where \(q|_U\) has rank two, the equation is analytically a product of two independent linear fiber coordinates. Hence \(G\) has an ordinary double crossing there. The zero section is its only codimension-one singular locus. Since \(G\) is a reduced hypersurface, it is Cohen–Macaulay and satisfies \(S_2\). Together with the ordinary double crossing condition in codimension one, this makes \(G\) demi-normal. In particular, seminormality follows by the \(S_2\) extension property from seminormality at codimension-one points.

The behavior at the two deeper strata can also be written explicitly. Near a rank-one restriction, completing the square gives
\[
u^2+s v^2=0
\]
times three smooth coordinates. The discriminant parameter \(s\) is a smooth coordinate on \(B\), because the original quadratic form is nondegenerate. The normalization is \(u=t v,\ s=-t^2\), and its conductor is the reduced divisor \(v=0\).

Near a totally isotropic plane, the three coefficients of the restricted quadratic form are independent transverse coordinates. With one additional smooth coordinate \(w\), the equation is
\[
a x^2+2bxy+c y^2=0.
\tag{L3}
\]
Adjoin the rational function \(t\), characterized off the zero section by
\[
ty=ax+by,\qquad tx=-bx-cy.
\]
It satisfies \(t^2=b^2-ac\). The resulting finite birational algebra is the rank-at-most-one determinantal ring of
\[
\begin{pmatrix}
a&b+t&-y\\
b-t&c&x
\end{pmatrix},
\tag{L4}
\]
together with the free coordinate \(w\). This ring is normal: it is the affine Segre cone for \(\mathbf P^1\times\mathbf P^2\), whose coordinate semigroup is saturated, times a smooth factor. Therefore it is the normalization.

The conductor ideal in this normalized ring is exactly \((x,y)\). Containment in the conductor follows from the two displayed formulas for \(xt\) and \(yt\). For the reverse containment, after setting \(x=y=0\) the extension is
\[
\mathbf C[a,b,c,w]\subset
\mathbf C[a,b,c,w,t]/(t^2-b^2+ac),
\]
which is free of rank two with basis \(1,t\). No nonzero element of the base annihilates the quotient. The normalized conductor divisor is thus reduced, with equation \(x=y=0\); its local ring is the displayed quadratic ring. These descriptions show that, if \(D\) denotes the conductor divisor on \(\overline G\), its strict transform on \(Z\) is exactly \(E\), with coefficient one. In fact the conductor ideal pulls back to \(\mathcal O_Z(-E)\).

**Log crepancy and semi-log canonicity.** All canonical-bundle calculations below use the convention that \(\mathbf P_B(\mathcal U)\) parametrizes lines and \(\mathcal O(-1)=\ell\). Since \(K_B=\theta^{-4}\),
\[
K_{\operatorname{Tot}(\mathcal U)}
=\pi^*(K_B\otimes\det\mathcal U^*)=\theta^{-3}.
\]
The equation \(q(x)=0\) is a principal hypersurface equation on this total space. Adjunction therefore gives
\[
\omega_G\simeq\theta^{-3}.
\tag{L5}
\]
On \(\mathbf P_B(\mathcal U)\),
\[
K_{\mathbf P_B(\mathcal U)}=\theta^{-3}\otimes\ell^2.
\]
The subvariety \(N\) is the zero divisor of the section \(q|_\ell\) of \(\ell^{-2}\). A second adjunction gives \(K_N=\theta^{-3}\). Finally, for \(p:Z\to N\),
\[
K_Z=p^*(K_N\otimes\ell^{-1}),\qquad
\mathcal O_Z(E)=p^*\ell,
\]
so
\[
\boxed{K_Z+E=f^*K_G.}
\tag{L6}
\]
This is also an equality of canonical divisors chosen compatibly on the common smooth open subset. The coefficient of \(E\) is one by the ordinary double crossing calculation, and there is no additional exceptional divisor because \(\rho\) is small.

The normalization formula for a demi-normal Gorenstein variety gives
\[
K_{\overline G}+D=\nu^*K_G.
\]
Equivalently, this follows from the simple pole of the residue form along each conductor branch at a general double crossing and extension of the resulting equality of Weil divisors on the normal variety \(\overline G\). Thus
\[
K_Z+E=\rho^*(K_{\overline G}+D).
\tag{L7}
\]
The smooth pair \((Z,E)\) has a smooth reduced boundary and is log canonical. Equality (L7) identifies its discrepancies with those of \((\overline G,D)\), so the latter pair is log canonical as well. Since \(G\) is demi-normal and \(K_G\) is Cartier, this proves
\[
\boxed{G\text{ is semi-log-canonical}.}
\tag{L8}
\]

**Normalization quotient.** There is an exact sequence on \(G\)
\[
\boxed{
0\longrightarrow\mathcal O_G
\longrightarrow\nu_*\mathcal O_{\overline G}
\longrightarrow i_*\mathcal O_B(-\theta)
\longrightarrow0.
}
\tag{L9}
\]
This includes the totally isotropic locus and identifies the quotient as a sheaf, not only generically. To see this, let \(h:\mathbf P_B(\mathcal U)\to B\). For each fiber degree \(d\ge0\), push forward
\[
0\longrightarrow\mathcal O(d-2)
\xrightarrow{q}\mathcal O(d)
\longrightarrow\mathcal O_N(d)\longrightarrow0.
\]
For \(d\ge1\), \(R^1h_*\mathcal O(d-2)=0\), so the degree-\(d\) piece is precisely the degree-\(d\) piece of the algebra defining \(G\). In degree zero,
\[
R^1h_*\mathcal O(-2)=\det\mathcal U=\mathcal O_B(-\theta),
\]
and this gives the additional quotient. Since \(Z\) is the total space of \(\ell\), the direct sum of these pushed-forward pieces is \(f_*\mathcal O_Z=\nu_*\mathcal O_{\overline G}\). Positive fiber-degree functions annihilate the additional quotient, proving its stated support and scheme structure. The trace map also gives
\[
(N\to B)_*\mathcal O_N
=\mathcal O_B\oplus\mathcal O_B(-\theta),
\qquad R^1(N\to B)_*\mathcal O_N=0.
\]
Consequently, twisting (L9) by \(\theta^m\), the local normalization correction has Euler characteristic
\[
\chi\bigl(B,\mathcal O_B((m-1)\theta)\bigr)
=\frac{m(m+1)^2(m+2)}{12},\qquad m\ge1.
\tag{L10}
\]
The last identity is the dimension formula for the \(\mathrm{GL}_4\)-representation with partition \((m-1,m-1)\); higher cohomology vanishes for this nonnegative Grassmannian line bundle.

## The actual global sheaf

Let

\[
\pi:G=\operatorname{Gr}_Y(\Omega_Y^1,2)\longrightarrow Y,
\qquad \theta=\det Q,
\qquad \nu:\overline G\longrightarrow G
\tag{3}
\]

be the rank-two quotient Grassmannian, its tautological determinant, and its normalization. They are intrinsic constructions. The local calculation applies at each node, while over the smooth locus \(G\) is the projective bundle associated to \(T_Y\), using \(K_Y\simeq\mathcal O_Y\). Hence \(G\) is an integral projective fivefold, and \(\overline G\) is normal and projective. Write \(\overline\pi=\pi\nu\) and use \(\theta\) for its pullback as well. If \(D\) is the conductor divisor, then

\[
(\overline G,D)\text{ is log canonical},\qquad
K_{\overline G}+D=\nu^*K_G=-3\theta.
\tag{4}
\]

For the global canonical formula, take a local cotangent presentation \([M\to V]\), with \(M\) a line bundle and \(V\) of rank four. Inside \(\operatorname{Gr}_Y(V,2)\), the condition that the quotient kill \(M\) is the zero scheme of the rank-two bundle \(Q\otimes M^*\). Adjunction gives \(K_G=\pi^*(K_Y+2\det\Omega_Y^{\rm vir})-3\theta=-3\theta\). This also glues the local residue calculation in (L5).

For \(m\ge1\), define actual coherent sheaves

\[
F_m=\pi_*\mathcal O_G(m\theta),\qquad
\overline F_m=\overline\pi_*\mathcal O_{\overline G}(m\theta).
\tag{5}
\]

The relative Grassmannian Koszul sequence, tensored by \(\det Q^m\), has terms \(\det Q^{m-1}\otimes M^2\), \(Q^*\otimes\det Q^m\otimes M\), and \(\det Q^m\). Their positive relative cohomology vanishes. The standard Grassmannian section calculation therefore gives the local free resolution

\[
0\longrightarrow
\mathbb S_{(m-1,m-1)}V\otimes M^2
\longrightarrow
\mathbb S_{(m,m-1)}V\otimes M
\longrightarrow
\mathbb S_{(m,m)}V
\longrightarrow F_m\longrightarrow0,
\tag{6}
\]

and

\[
R^i\pi_*\mathcal O_G(m\theta)=0\qquad(i>0).
\tag{7}
\]

One can see exactness in (6) directly by pushing the Koszul complex: all its terms are acyclic, and the derived pushforward of the degree-zero sheaf has no negative cohomology. These are the local Schur complexes of the perfect cotangent class, so their class is globally \(\mathbb S_{(m,m)}[\Omega_Y^{\rm vir}]\). Away from the nodes this is the ordinary bundle \(\operatorname{Sym}^mT_Y\).

For the normalized space, apply the relative form of [Fujino's vanishing theorem, Theorem 8.1](https://www.math.kyoto-u.ac.jp/~fujino/fundamental-rims01.pdf#page=25) to the log-canonical pair (4), with the empty union of lc centers. The difference \(m\theta-(K_{\overline G}+D)=(m+3)\theta\) is relatively ample. Thus

\[
R^i\overline\pi_*\mathcal O_{\overline G}(m\theta)=0
\qquad(i>0).
\tag{8}
\]

The normalization sequence (L9), (7), and the Grassmannian cohomology in (L10) give an exact sequence on \(Y\)

\[
0\longrightarrow F_m\longrightarrow\overline F_m
\longrightarrow\bigoplus_{p\in\operatorname{Sing}Y}
\mathbf C_p^{\,d_m}\longrightarrow0,
\qquad d_m=\frac{m(m+1)^2(m+2)}{12}.
\tag{9}
\]

Both sheaves are torsion-free: a section vanishing over the dense smooth locus would vanish on the integral space from which it is pushed. In particular,

\[
\overline F_m|_{Y_{\rm reg}}=\operatorname{Sym}^mT_{Y_{\rm reg}}.
\]

Restrict a section of \(\overline F_m\otimes L\) to this open set and pull it to \(X\). The omitted locus on \(X\) has codimension two; the locally free bundle \(\operatorname{Sym}^mT_X\otimes f^*L\) extends the section uniquely. Consequently

\[
H^0(Y,\overline F_m\otimes L)
\hookrightarrow H^0(X,\operatorname{Sym}^mT_X\otimes f^*L).
\tag{10}
\]

The established tensor-section obstruction makes the right side zero whenever \(L\) is not pseudoeffective. Smallness identifies pseudoeffectivity of these pulled-back classes with that on \(Y\). No equality with a reflexive dual of the cotangent sheaf is used.

## Vanishing with a small linear growth rate

Let \(L_j=t_j\beta+\delta_j\) be integral Cartier classes, with \(t_j\to\infty\) and \(\delta_j\) bounded. Besides \(m_j=o(t_j)\), higher-cohomology vanishing holds for

\[
m_j=\lfloor c t_j\rfloor
\tag{11}
\]

for every sufficiently small fixed \(c>0\). The allowed positive constant depends on the actual ample restriction of \(\beta\).

Here is the full estimate. Put \(H=[S]\), choose positive integers \(a,b\) such that \(\theta+a\overline\pi^*H\) and all \(\delta_j+bH\) are ample, and set \(g_j=a(m_j+3)+b\). The adjoint difference of

\[
m_j\theta+\overline\pi^*(L_j+g_jH)
\]

from \(K_{\overline G}+D\) is

\[
(m_j+3)(\theta+a\overline\pi^*H)
+\overline\pi^*(L_j+bH),
\]

which is ample. The same log-canonical vanishing theorem and (8) give

\[
H^q(Y,\overline F_{m_j}(L_j+g_jH))=0\quad(q>0).
\tag{12}
\]

The thickened surface \(g_jS\) avoids the nodes. Its successive restriction layers are \(\operatorname{Sym}^{m_j}T_Y|_S\otimes(L_j+kH)|_S\), for \(1\le k\le g_j\). On the associated smooth projective bundle over \(S\), the canonical class is \(-3\theta+\pi_S^*H|_S\). The worst base term in its adjoint difference is

\[
\bigl(L_j-a(m_j+3)H\bigr)|_S.
\tag{13}
\]

Choose \(c>0\) so small that \((\beta-acH)|_S\) is ample. Then (13) is ample for all sufficiently large \(j\) under (11), including the bounded error and rounding. It is also ample whenever \(m_j=o(t_j)\). Ordinary Kodaira vanishing therefore kills the positive cohomology of every restriction layer. The thickening exact sequence and (12) imply

\[
H^q(Y,\overline F_{m_j}\otimes L_j)=0
\qquad(q\ge2,\ j\gg0).
\tag{14}
\]

This uses a small positive linear rate only; it does not claim vanishing for arbitrary \(m_j/t_j\).

## Exact Euler characteristic

Write

\[
r_m=\binom{m+2}{2},\qquad
B_m=\frac{m(m+3)(2m+3)}{120}.
\]

Apply the Schur character to the perfect cotangent class in (6). Through cohomological degree six, the rank-three identity \(\mathbb S_{(m,m)}E=\operatorname{Sym}^mE^*\otimes(\det E)^m\) gives the tangent sign of the third Chern term. This remains valid for the virtual class: its Chern character through degree six is computed by the same universal rank-three character polynomial, and its determinant is trivial. Equivalently one can insert the three alternating terms of (6) into the character formula. Locally complete intersection Riemann–Roch therefore gives

\[
\frac{\chi(Y,F_m\otimes L)}{r_m}
=\frac{L^3}{6}
+\frac{1-m(m+3)}{12}\,c_2^{\rm vir}(Y)L
+B_m\eta.
\tag{15}
\]

The exact sequence (9) is the additional term that the virtual character alone does not see. Since

\[
\frac{d_m}{r_m}=\frac{m(m+1)}6,
\]

it yields the exact formula

\[
\boxed{
\frac{\chi(Y,\overline F_m\otimes L)}{r_m}
=\frac{L^3}{6}
+\frac{1-m(m+3)}{12}\,c_2^{\rm vir}(Y)L
+B_m\eta+\frac{n,m(m+1)}6.
}
\tag{16}
\]

In particular, the final correction is positive for every \(m\ge1\) when there is a node. It is independent of the twisting class \(L\), because the quotient is supported at points.

## Rational selection at every Euler value

Let \(W_0\) be the rational span of rational pseudoeffective classes in \(W\). If it is proper, minimality of \(W\) implies \(\beta\notin W_0\). Any sequence of integral approximants \(L_j=t_j\beta+\delta_j\), with \(\delta_j\) bounded and \(t_j\to\infty\), is outside \(W_0\) for large \(j\), and hence is not pseudoeffective. All these classes satisfy \(c_2^{\rm vir}(Y)L_j=0\).

If \(\eta>0\), use \(m_j=\lfloor t_j^{3/4}\rfloor\). Equations (10) and (14) imply \(\chi(Y,\overline F_{m_j}\otimes L_j)\le0\). But \(L_j^3=O(t_j^2)\), while \(B_{m_j}\eta\) is positive of order \(t_j^{9/4}\), and the last term of (16) is nonnegative. This is impossible. If \(\eta<0\), the already proved cotangent argument gives the same contradiction with \(-B_{m_j}\eta>0\).

Suppose now that \(\eta=0\) and \(n>0\). Choose the lattice approximants more carefully:

\[
L_j=t_j\beta+\delta_j,\qquad
t_j\longrightarrow\infty,\qquad \delta_j\longrightarrow0.
\tag{17}
\]

Such a sequence exists by the elementary simultaneous-approximation argument: multiples of \(\beta\) in the compact torus of \(W\) modulo its Cartier lattice have arbitrarily large return times arbitrarily close to zero. If the orbit is finite, use its exact return multiples; otherwise the pigeonhole argument gives unbounded approximate returns. Each \(L_j\) lies in \(W\), and it is still outside the proper rational subspace \(W_0\) for large \(j\).

Because \(\beta^3=0\), (17) gives

\[
L_j^3
=3t_j^2\beta^2\delta_j
+3t_j\beta\delta_j^2+\delta_j^3
=o(t_j^2).
\tag{18}
\]

Choose any of the sufficiently small positive constants \(c\) permitted by (11), and let \(m_j=\lfloor ct_j\rfloor\). Vanishing and the section obstruction again imply a nonpositive Euler characteristic. Instead, (16) gives

\[
\frac{\chi(Y,\overline F_{m_j}\otimes L_j)}{r_{m_j}}
=o(t_j^2)+\frac{nc^2}{6}t_j^2>0
\tag{19}
\]

for all sufficiently large \(j\), a contradiction. This proves that rational pseudoeffective classes span \(W\) also at virtual Euler number zero.

Finally pull the spanning classes to \(X\) and apply the established integral small-fixed-part selection, as in the [cotangent rational-selection argument](general-nodal-cotangent-selection.md#rational-selection). It gives a rational nef span inside \(f^*W\), which descends to \(Y\). Every original null curve defines a rational linear equation vanishing on \(\beta\), hence on \(W\). Tangency and the existing null-flop transport prove the remaining assertions of the theorem.

## Terminal continuation and remaining boundary

Apply the [terminal deformation proof](general-terminal-deformation-selection.md) with the theorem above in place of its negative-Euler nodal input. Its Cartier-lattice transport, virtual-Chern constancy, very general nefness, ample-section persistence, pseudoeffective specialization and smooth small-fixed-part selection are unchanged.

If \(\eta_{\rm vir}(Y)\ne0\), both a smooth general target and a singular nodal general target are now detected. If \(Y\) is not smoothable, the general nodal target supplied by Namikawa cannot be smooth, so its positive node count detects \(\eta_{\rm vir}=0\) as well. A nodal original target is covered directly, whether or not it is smoothable. These assertions do not require projectivity of an auxiliary partial resolution used in a node-relation smoothing criterion.

The remaining terminal case for this method is a smoothable nonnodal target with virtual Euler number zero, unless a suitable deformation with a nonempty nodal target and a smooth projective small resolution is separately supplied. No such deformation is asserted here. The ample-section hypothesis, attainment of the nef target, nonterminal canonical geometry and the universal primitive-volume and ordinary-model finiteness problems remain. The proof supplies a new selector, not a proof of the original unrestricted proposition.
