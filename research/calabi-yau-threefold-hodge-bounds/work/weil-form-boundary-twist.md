# A Weil form forces a boundary twist

Batch-forty extension: [boundary scalar acyclicity](weil-boundary-acyclicity-and-collar-obstruction.md) holds for every actual nonzero isotropic Weil twist. The [boundary form structure](boundary-weil-form-structure.md) puts every occupied degree on one ray, bounds the one-form space by one, forces its invariant elliptic zero scheme and controls isolated cyclic indices. Boundary exclusion and form-free tensor production remain open.

Date: 2026-10-16. Status: new exploration theorem, pending separate independent review. The proof extends the finite-section and Koszul arguments to genuine Weil twists. At an isolated singular point, a unit twisted pairing forces the local cyclic index cover of the twist to be smooth. This supplies the quotient charts needed for the final formal-neighbourhood and Atiyah argument; quotient singularities are not assumed at the outset.

## Result

Keep the square-null-prime-free canonical endpoint. Thus $g:X\to Y$ is projective and crepant, $X$ is a smooth simply connected strict Calabi–Yau threefold, $Y$ is projective, $\mathbf Q$-factorial and canonical, and $K_Y\simeq\mathcal O_Y$. The nef Cartier divisor $D$ has numerical dimension two, $c_2(X)g^*D=0$, and no positive multiple has a section. Also

$$
D^2T>0\qquad\text{for every prime divisor }T\subset Y.
\tag{1}
$$

Use the accepted notation

$$
R=\operatorname{rad}q_D,\qquad W=\mathbf RD\oplus R,
\qquad
\mathcal F_D=\overline{\operatorname{Eff}}^1(Y)\cap(D^2)^\perp.
$$

The [Lorentz-face theorem](lorentz-radical-nef-face.md) identifies

$$
\mathcal F_D=\{B\in W:Q(B,B)\ge0,\ Q(D,B)\ge0\},
\qquad
AB=Q(A,B)D^2.
\tag{2}
$$

For an integral Weil divisor $B$, write

$$
\Omega_Y^{[p]}[B]
=\bigl(\Omega_Y^{[p]}\otimes\mathcal O_Y(B)\bigr)^{**}.
$$

If $p\in\{1,2\}$ and

$$
0\ne\sigma\in H^0(Y,\Omega_Y^{[p]}[B]),
\qquad D^2B=0,
\tag{3}
$$

then $B$ is numerically nonzero and

$$
\boxed{B\in\partial\mathcal F_D\setminus\{0\},
\qquad Q(B,B)=0,\qquad \nu(B)=1.}
\tag{4}
$$

In particular, if $R=0$, every such Weil-twisted one-form or two-form vanishes. This removes the Cartier-determinant assumption from the occupied-form exclusion at that endpoint. It does not produce a tensor or exclude the form-free endpoint.

## Accepted input

The following results are used without reopening their proofs.

* The [canonical irregularity theorem](canonical-augmented-irregularity.md) gives $\widetilde q(Y)=0$. The [tangent-stability theorem](canonical-boundary-tangent-stability.md) supplies ample stability of $T_Y$ and $\Omega_Y^{[1]}$, and pseudoeffectivity of the negative determinant of a saturated subsheaf of either sheaf. The same determinant argument applies to a subsheaf of $\Omega_Y^{[2]}\simeq T_Y$.
* The [Cartier null-twist Euler identity](null-form-koszul-isolated-defect.md#acyclicity-for-every-fixed-null-twist) gives $\chi(Y,\Omega_Y^{[p]}(A))=0$ for every Cartier $A\in W$ and $0\le p\le3$.
* Every actual $D$-null curve is smooth elliptic; distinct such curves are disjoint, and a curve meeting $Y_{\mathrm{reg}}$ avoids the singular locus. The singular curves are constant ADE products. The remaining singular points are isolated.
* The [formal elliptic zero-twist theorem](elliptic-zero-twist-torsion.md) and its [ADE extension](ade-curve-twist-torsion.md) apply on a finite étale formal uniformizing cover of each singular elliptic curve. The lifted conormal bundle is semistable of degree zero with trivial determinant. The corresponding conormal assertion also holds for smooth-locus null curves.
* The [isolated-point pairing lemma](null-form-koszul-isolated-defect.md#pairing-at-an-isolated-klt-point) says that an ordinary reflexive one-form and an ordinary holomorphic vector field on an isolated klt singularity cannot pair to a unit.

In particular, zero augmented irregularity and exclusion of a numerically trivial tangent determinant are prior inputs, not new conclusions of this note.

## Finitely many Weil degrees

Put $\alpha=D^2$ and fix $E=\Omega_Y^{[p]}$, $p=1$ or $2$. Consider all sections of $E[B]$ over Weil divisor classes with $\alpha B=0$. Choose homogeneous sections $s_1,\ldots,s_d$, of degrees $B_1,\ldots,B_d$, whose generic vectors form a basis of the span of all such sections. Let $S\subset E$ be the saturation of this generic span.

The full wedge gives a nonzero morphism of rank-one reflexive sheaves

$$
\mathcal O_Y\left(-\sum_iB_i\right)
\longrightarrow\det S.
$$

Its divisor of zeros is an effective Weil divisor $Z_0$, so

$$
c_1(S)=-\sum_iB_i+Z_0.
\tag{5}
$$

The determinant positivity input gives $-c_1(S)$ pseudoeffective. For $S=E$, its determinant is trivial and the same numerical assertion holds. Since $\alpha$ is nonnegative on pseudoeffective classes, (5) yields

$$
0\le\alpha(-c_1(S))=-\alpha Z_0\le0.
$$

Equation (1) forces $Z_0=0$. Thus the full wedge identifies the reflexive determinant with $\mathcal O_Y(-\sum_iB_i)$.

For any further section $s$ of degree $B$, its $i$th omitted-basis wedge is consequently a scalar section of

$$
\mathcal O_Y(B-B_i).
\tag{6}
$$

A nonzero scalar section of an $\alpha$-null Weil class has zero divisor by (1), and therefore trivializes that Weil class. Hence the coordinate in (6) can be nonzero only if $B\sim B_i$. For equal classes its space is one-dimensional, since $Y$ is connected and projective. All coordinates together give an injection into $\mathbf C^d$. In particular,

$$
\boxed{
\sum_{[B]\in\operatorname{Cl}(Y),\,\alpha B=0}
h^0(Y,E[B])\le d\le3.
}
\tag{7}
$$

No torsion-freeness assumption on $\operatorname{Cl}(Y)$ and no Cartier assumption on the determinant were used. Equation (7) is the needed extension of the finite-section argument.

For a single nonzero section, the same saturation argument shows that it has no divisorial zero and that $B$ is pseudoeffective. Ample stability excludes $B\equiv0$: the saturated rank-one subsheaf $\mathcal O_Y(-B)\subset E$ would have ample slope zero. Thus an occupied degree is a nonzero class of $\mathcal F_D$. This also excludes every torsion Weil degree.

## Rebase an interior twist

Suppose, toward a contradiction, that the occupied class $B$ in (3) is in the relative interior of $\mathcal F_D$. Choose $r>0$ with

$$
A=rB\quad\text{Cartier}.
\tag{8}
$$

Here and below this is the actual divisor multiple, so $\mathcal O_Y(rB)=\mathcal O_Y(A)$ globally. By (2),

$$
A^2=r^2Q(B,B)D^2,
\qquad A^3=0,\qquad\nu(A)=2.
\tag{9}
$$

The divisor $A$ is nef, has positive square degree on every prime divisor, and is cohomologically $1$-ample by the accepted numerical criterion. The accepted identity $c_2(X)g^*W=0$ gives $c_2(X)g^*A=0$. No positive multiple of $A$ has a section: its effective divisor would be $D^2$-null, while $A$ is numerically nonzero.

Because both $D$ and $A$ are in the relative interior of the same nef face, there are positive real numbers $u,v$ such that $uD-A$ and $vA-D$ are nef. Consequently

$$
AC=0\quad\Longleftrightarrow\quad DC=0
\tag{10}
$$

for every effective curve $C$. In particular, all singular curves are $A$-null, and the accepted elliptic geometry applies to the actual $A$-null curves.

The [Weil scalar theorem](weil-null-twist-periodicity.md) applies with distinguished divisor $A$ and relation $rB=A$. It gives

$$
H^i(Y,\mathcal O_Y(mB))=0
\qquad(m\ne0,\ 0\le i\le3).
\tag{11}
$$

If $C$ is an actual $A$-null elliptic curve, then $\mathcal O_C(A)$ is nontorsion. Indeed, (11) and $1$-ampleness in the sequence for $\mathcal I_C(kA)$ give

$$
H^1(C,\mathcal O_C(kA))=0\qquad(k\gg0).
\tag{12}
$$

A torsion restriction would violate (12) at arbitrarily large multiples of its order.

## Differential cohomology in each Weil residue

Write $F_{p,s}=\Omega_Y^{[p]}[sB]$ for $p=1,2$ and $s\in\mathbf Z$. The following argument establishes the differential input needed for Koszul, with singular contributions retained.

Let $a=c_1(\mathcal O_Y(A))$, and let $\tau$ denote the singular Todd transformation. The polynomial

$$
P_p(u)=\deg\left[\exp(ua)\cap\tau(\Omega_Y^{[p]})\right]_0
$$

is identically zero, since it vanishes at every integer by the accepted Cartier Euler identity. Define

$$
\Delta_{p,s}
=\tau(F_{p,s})
-\exp\left(\frac sr a\right)\cap\tau(\Omega_Y^{[p]}).
\tag{13}
$$

On $Y_{\mathrm{reg}}$, the two terms agree by the line-bundle twist formula. Chow localization therefore supports $\Delta_{p,s}$ on $\operatorname{Sing}Y$, in dimensions at most one. Its one-dimensional part has zero $A$-degree, since every singular curve is $A$-null. The same actual-sheaf calculation as in the scalar periodicity theorem gives

$$
\chi(Y,F_{p,s+kr})
=P_p\left(k+\frac sr\right)
+\deg(\Delta_{p,s})_0
+k\deg\bigl(a\cap(\Delta_{p,s})_1\bigr)
=\chi(Y,F_{p,s}).
\tag{14}
$$

Thus these Euler values are periodic, including the unspecified zero-dimensional singular correction. That correction has not been discarded.

For every fixed $s$, equation (7) kills $H^0(Y,F_{p,s+kr})$ for $k\gg0$, while $1$-ampleness of $A$ kills the groups in degrees at least two. Hence every residue satisfies

$$
\chi(Y,F_{p,s})\le0.
\tag{15}
$$

The [local-duality defect identity](reflexive-cotangent-duality-defect.md#local-duality-defect) applies to any reflexive sheaf on this Gorenstein threefold. Its only possible positive sheaf Ext is $Q_{p,s}=\mathcal Ext^1(F_{p,s},\mathcal O_Y)$, of finite support. Since

$$
F_{p,s}^*\simeq F_{3-p,-s},
$$

the identity is

$$
\chi(Y,F_{p,s})+\chi(Y,F_{3-p,-s})
=\operatorname{length}Q_{p,s}\ge0.
\tag{16}
$$

Both Euler values on the left are nonpositive by (15). Therefore both are zero and $Q_{p,s}=0$. This proves, for every $s$,

$$
\boxed{
F_{p,s}\text{ is maximal Cohen–Macaulay},
\qquad\chi(Y,F_{p,s})=0.
}
\tag{17}
$$

The already established eventual vanishing in degrees zero and at least two now kills degree one as well. There are only $r$ residue classes, and duality treats the negative direction, so

$$
\boxed{H^i(Y,\Omega_Y^{[p]}[mB])=0
\quad\text{for }|m|\gg0,\ p=1,2,\ 0\le i\le3.}
\tag{18}
$$

This uses no smooth resolution carrying the non-Cartier twist and no smooth Riemann–Roch formula for $F_{p,s}$.

## A reflexive Koszul complex with scalar final target

Fix the global volume form. For $p=2$, write $\sigma=\iota_v\Omega$ with $v\in H^0(Y,T_Y[B])$ and set

$$
\mathcal I_v
=\operatorname{im}\bigl(\Omega_Y^{[1]}[-B]
\xrightarrow{\ \iota_v\ }\mathcal O_Y\bigr).
\tag{19}
$$

For $p=1$, set

$$
\mathcal I_\sigma
=\operatorname{im}\bigl(T_Y[-B]
\xrightarrow{\ \sigma\ }\mathcal O_Y\bigr).
\tag{20}
$$

Let $\mathcal I$ denote the applicable ideal in (19) or (20). These are ordinary image ideals, and $Z=V(\mathcal I)$ retains its complete scheme structure. Absence of divisorial zeros gives $\dim Z\le1$.

In the vector case use the complex

$$
\mathcal O_Y(-3B)
\longrightarrow\Omega_Y^{[2]}[-2B]
\longrightarrow\Omega_Y^{[1]}[-B]
\longrightarrow\mathcal O_Y.
\tag{21}
$$

In the one-form case use

$$
\mathcal O_Y(-3B)
\longrightarrow\Omega_Y^{[1]}[-2B]
\longrightarrow\Omega_Y^{[2]}[-B]
\longrightarrow\mathcal O_Y.
\tag{22}
$$

The differentials are the usual contraction or wedge maps on the smooth locus, extended to the reflexive terms. Their compositions vanish because they vanish there. Both complexes have last cokernel $\mathcal O_Z$.

They are exact off $Z$, including at singular points in that open set. For example, where (19) is surjective, choose a local section $\eta$ of $\Omega_Y^{[1]}[-B]$ with $\eta(v)=1$. Wedge multiplication by $\eta$ defines the Koszul contracting homotopy on the smooth locus. Each map extends to the reflexive terms, and its homotopy identity extends as an identity of morphisms between torsion-free sheaves. The one-form case uses a local twisted vector partner in the same way. This argument neither trivializes $B$ downstairs nor tensors an exact sequence by a noninvertible divisorial sheaf.

Tensor (21) or (22) only by the Cartier line bundle $\mathcal O_Y(kA)$. The four resulting Weil degrees, in order, are

$$
(kr-3)B,\quad(kr-2)B,\quad(kr-1)B,\quad krB.
$$

For $k\gg0$, equation (11) makes both scalar endpoints acyclic and (18) makes both differential middle terms acyclic. No acyclicity of a fixed small differential twist is asserted. Each homology sheaf is supported on $Z$, so its cohomology has only degrees zero and one. The homology-to-hypercohomology spectral sequence consequently degenerates and gives

$$
H^i(Z,\mathcal O_Z(kA))=0
\qquad(k\gg0,\ i\ge0).
\tag{23}
$$

A finite-support subsheaf of $\mathcal O_Z$ would contradict its degree-zero vanishing. Thus $Z$ is empty or pure Cohen–Macaulay of dimension one. Its Hilbert polynomial in (23) gives

$$
A[Z]=0,\qquad\chi(\mathcal O_Z)=0.
\tag{24}
$$

By (10) and the accepted curve-separation theorem, $Z_{\mathrm{red}}$ is a disjoint union of smooth elliptic curves, each entirely in the smooth locus or entirely in the ADE singular locus. In particular, it avoids every isolated singular point of $Y$.

## An isolated point acquires a smooth cyclic cover

Let $y\in Y$ be an isolated singular point. Equation (24) and null-curve separation give $\mathcal I_y=\mathcal O_{Y,y}$. In the vector case there is therefore a local oppositely Weil-twisted one-form $\eta$ such that

$$
\eta(v)=1.
\tag{25}
$$

The one-form case gives the same pairing with the roles exchanged. This does not contradict the Cartier pairing lemma on $Y$, because the twist need not be Cartier there.

Take a sufficiently small neighbourhood $U$ of $y$ containing no other singular point, choose a trivialization of a Cartier multiple $r_yB|_U$, and form the local cyclic index cover

$$
\gamma:\widetilde U\longrightarrow U.
\tag{26}
$$

It is finite, cyclic and quasi-étale, and $\gamma^{[*]}\mathcal O_U(B)\simeq\mathcal O_{\widetilde U}$. The cover is klt. This standard construction for an arbitrary rank-one $\mathbf Q$-Cartier reflexive sheaf is described explicitly in [Greb–Kebekus–Peternell, *Projectively flat klt varieties*, proof of Proposition 4.1, second step, p. 1018](https://www.numdam.org/item/10.5802/jep.164.pdf#page=15).

Over $U\setminus\{y\}$ the cover is étale and smooth. Hence any singular point of $\widetilde U$ is isolated and lies over $y$. Quasi-étale reflexive pullback identifies the differential and tangent sheaves on the large smooth open sets, and then reflexively. The two factors in (25) therefore become an ordinary reflexive one-form and an ordinary vector field on $\widetilde U$, still pairing to $1$.

The accepted isolated klt pairing lemma rules out a singular point of $\widetilde U$. Thus the cover is smooth near its fibre over $y$. We conclude

$$
\boxed{\text{Every isolated singular point of an occupied interior branch is a cyclic quotient.}}
\tag{27}
$$

Its local group acts without divisorial ramification and with determinant one, since $K_Y$ is trivial. Only a local index cover has been used. The non-torsion global twist has not been trivialized on an asserted global cyclic cover.

## The stack zero set disappears

The ADE curve charts and (27) show that $Y$ now has quotient singularities everywhere. Let $\pi:\mathcal Y\to Y$ be its smooth canonical stack, with $\mathcal L=\mathcal O_{\mathcal Y}(B)$. The correspondence between Weil divisors and stack line bundles gives the actual global equality

$$
\mathcal L^r=\pi^*\mathcal O_Y(A).
\tag{28}
$$

The form $\sigma$ lifts to a section of $\Omega^p_{\mathcal Y}\otimes\mathcal L$. On a quotient chart, its coefficient ideal has exact invariant pushforward equal to (19) or (20). Consequently its stack zero scheme $\mathcal Z$ satisfies

$$
\pi_*\mathcal O_{\mathcal Z}=\mathcal O_Z.
\tag{29}
$$

In particular, the image of its reduced support is precisely $Z_{\mathrm{red}}$.

Suppose this support contains an elliptic curve $C$. In the smooth-locus case use its ordinary formal neighbourhood. In the ADE case use the accepted finite étale formal uniformizing cover along $C$, whose central curve $C'\to C$ is finite étale. The lifted conormal bundle is semistable of degree zero with trivial determinant. The lifted form vanishes along $C'$ and has no divisorial zero.

The formal elliptic zero-twist theorem permits arbitrary vanishing order and nonreduced curve zero schemes. Applied to this actual lifted section, it makes the restriction of the lifted $\mathcal L$ to $C'$ torsion. By (28), the pullback of $\mathcal O_C(A)$ is then torsion. Taking the norm along $C'\to C$ makes $\mathcal O_C(A)$ torsion, contrary to (12). The smooth-locus case is the same argument with the identity cover.

Therefore $\mathcal Z$ is empty. This removes its entire scheme structure, including the possible nilpotent divergence residue from the preceding batch.

For $p=2$, the resulting nowhere-zero vector field defines a regular rank-one foliation with tangent line $\mathcal L^{-1}$. The [stack Atiyah-square argument](weil-null-twist-periodicity.md#consequence-on-a-smooth-canonical-stack) applies: exact coarse pushforward and (11) give $H^2(\mathcal Y,\mathcal L^{-1})=0$, and the conormal determinant factorization makes $c_1(\mathcal L)^2=0$. Pairing with an ample Cartier divisor $H$ contradicts

$$
c_1(\mathcal L)^2\cdot\pi^*H
=B^2H=Q(B,B)D^2H>0.
\tag{30}
$$

For $p=1$, the nowhere-zero one-form is integrable: its Frobenius obstruction is a section of $\mathcal L^2$, whose global section space is zero by (11). Its regular codimension-one foliation has normal line $\mathcal L$. Bott's partial connection places the first Chern class in the conormal-line contribution, so its square factors through the exterior square of a line bundle and vanishes. The same intersection (30) is a contradiction.

This excludes every occupied interior twist. Since its class was already a nonzero point of the closed Lorentz face, (4) follows.

## Tensor and tangent consequence

If $R=0$, the face has no nonzero isotropic boundary. Thus there are no null Weil-twisted one-forms or two-forms at all.

In particular, $T_Y$ is strictly $D^2$-stable on this $\mathbf Q$-factorial endpoint. Semistability follows from the accepted nef-limit argument. A proper saturated subsheaf $F\subset T_Y$ of equal slope would give

$$
\det F\longrightarrow\bigwedge^{[\operatorname{rk}F]}T_Y
\simeq\Omega_Y^{[3-\operatorname{rk}F]},
$$

and hence a prohibited null Weil-twisted form, whether or not $\det F$ is Cartier.

The same closure applies to the [null tensor conversion argument](null-tensor-form-conversion.md). Its generic instability flag and determinant degree inequalities remain valid for $\mathbf Q$-Cartier Weil determinants: saturated lines and determinant character lines are rank-one reflexive sheaves; their generic maps extend across every codimension-one point; and their zero divisors are effective Weil divisors. Clearing Cartier indices does not change the sign of the $D^2$ degree. Thus its inequality chain still has the form

$$
0\le\deg_\alpha N\le\deg_\alpha\ell
\le\frac{\sum_i a_i\deg_\alpha F_i}{r_0}\le0,
\qquad a_i\ge0,\quad\sum_i a_i>0.
$$

An unstable generic tensor therefore supplies an equal-slope tangent flag step and a null Weil-twisted ordinary form. A semistable generic tensor instead supplies a nonzero scalar invariant in a positive power of its Cartier twist. The accepted injection $\operatorname{Pic}(Y)\hookrightarrow\operatorname{Pic}(X)$ makes $\operatorname{Pic}(Y)$ torsion-free, so a nontrivial null Cartier twist has no such scalar section by (1). Both alternatives are excluded. Therefore, if $R=0$, $\rho$ is any finite-dimensional representation of $\mathrm{SL}_3$, $E_\rho$ is the associated reflexive tensor sheaf, and $M\in\operatorname{Pic}(Y)$ is nontrivial with $D^2M=0$, then

$$
\boxed{H^0(Y,E_\rho\otimes\mathcal O_Y(M))=0.}
\tag{31}
$$

For general $R$, any equal-$D^2$-slope proper tangent subsheaf must instead have negative determinant a nef class of numerical dimension one on $\partial\mathcal F_D$. This includes an extended rank-one tangent line arising from the collar construction. The boundary case is not excluded: its square is zero, its positive Cartier multiple is not covered by the $\nu=2$ rebase above, and no tensor-production mechanism is supplied here.
