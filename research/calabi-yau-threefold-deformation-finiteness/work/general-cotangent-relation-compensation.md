# Cotangent compensation from fixed module presentations

Date: 2026-10-27. Status: a derived extension of whole-movable Chern positivity to isolated finite quotients of hypersurface germs, including nonquotient canonical germs whose hypersurface covers have no smooth projective crepant resolution. The mechanism is a subquartic bound for an actual presentation by a fixed finite collection of modules. Horizontal flag defects need not vanish: their multiplicity is controlled by that presentation. Ordinary isolated complete intersection germs can be included by the previously proved normalized cotangent construction. These deductions await independent mathematical review. General non-LCI canonical germs, higher-codimension complete intersection quotients, and equality-to-nef for the new quotient class remain open.

## Result

Let \(Y\) be a projective canonical threefold with \(K_Y\sim0\), with isolated singularities, and admitting a smooth strict projective crepant resolution. Suppose each singular germ is either an ordinary local complete intersection or a finite quotient
\[
(Y,y)\simeq(V,0)/G,
\qquad
V=\{F=0\}\subset\mathbb C^4,
\tag{RC1}
\]
where \(V\) is a normal isolated hypersurface germ and the finite group \(G\) acts freely on \(V\setminus\{0\}\). A smooth cover is allowed. There is no abelian hypothesis on \(G\), and no smooth crepant resolution of \(V\) is required. Then
\[
\boxed{
c_Y(D)=\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{RC2}
\]
Here \(c_Y(D)=c_2(X)f^*D\) is the intrinsic functional of a smooth crepant resolution. It equals the orbifold functional because the original singularities are isolated.

The theorem is an application of a more general criterion: an actual symmetric-cotangent presentation whose two terms are positive sums of finitely many fixed punctured bundles with torsion determinants, with total multiplicity \(o(m^4)\), gives the required initial lower bound. The fixed bundles need not split into line bundles, be projective over an endomorphism algebra, or have vanishing horizontal degeneracy cycles.

For a rational effective movable \(D\), choose a relatively prepared smooth crepant model and write
\[
f:X\longrightarrow Y,
\qquad L=f^*D=P+N,
\qquad P\text{ is }f\text{-nef}.
\tag{RC3}
\]
The previously proved preparation and supported-square arguments give
\[
NC\le0\text{ for every curve in a point fiber},
\qquad
M_N=(NE_iE_j)\succeq0
\tag{RC4}
\]
on the span of all original exceptional primes. These are the [relative preparation and supported-square results](general-nonquotient-cotangent-compensation.md#relative-nef-preparation); the full exceptional support is used, including primes having zero coefficient in \(N\).

For this model and its full-exceptional endpoint \(X\dashrightarrow X_r\to T\), the argument proves the stronger comparison
\[
\boxed{c_Y(D)\ge\widehat c_2(T)\beta\ge0.}
\tag{RC5}
\]
If ordinary complete intersection points are also present, their positive initial functional can be retained in (RC5), as stated below. The preparation is needed for the vertical-curve sign; (RC5) is not asserted for an arbitrary unprepared history.

## A fixed module and its flag

Work first over one isolated germ \((Y,y)\), with puncture \(U=Y\setminus\{y\}\). Let \(M\) be a fixed reflexive coherent module on \(Y\), locally free of rank \(d\) on \(U\), generated there by a finite collection of local sections, and with
\[
(\det M|_U)^{\otimes e}\simeq\mathcal O_U
\tag{RC6}
\]
for some positive integer \(e\). Put \(H=(f^*M)^{**}\).

Choose \(d-1\) generic sections from that finite generating collection. On \(U\), the rank-drop locus of the first \(j\) sections has expected codimension at least \(d-j+1\). Thus for \(j<d\) it has no divisorial component. Saturate the resulting spans on \(X\), and use \(H\) itself as the last flag term. The rank-one torsion-free quotients have line hulls
\[
R_j^{**}=L_j,
\qquad c_1(L_j)=J_j\in
\operatorname{span}_{\mathbb Q}\{E_i\}.
\tag{RC7}
\]
For \(j<d\), the determinant framing comes from the chosen generic sections. For the last quotient use the finite-order determinant in (RC6). Its \(e\)-th power extends as a line divisor supported on the exceptional fiber. This proves the rational exceptional support in (RC7); it requires no local factoriality of \(Y\).

Let \(Z_j=[L_j/R_j]_2\). Its horizontal part is the closure in \(X\) of the codimension-two defect of the fixed punctured flag. Write
\[
Z_j=Z_j^{\mathrm v}+Z_j^{\mathrm h},
\qquad
P_M=\sum_j Z_j^{\mathrm h}.
\tag{RC8}
\]
Both parts are effective. Every vertical component maps to \(y\); every horizontal component is not contained in the exceptional fiber. Once \(M\), the model and the flag are fixed, \(P_M\) is fixed. In a generic flag only the final rank-one quotient needs a horizontal curve defect, but the summed notation also accommodates a different fixed flag.

The exact Chern identity is
\[
\operatorname{ch}_2(H)
=\frac12\sum_jJ_j^2
-\sum_jZ_j^{\mathrm v}-P_M.
\tag{RC9}
\]
It is an identity for pairing with proper exceptional divisors. The [syzygy and fixed-flag note](general-cotangent-syzygy-defect.md) supplies the detailed flag construction and its specialization to the conormal module.

The point of (RC9) is not that \(P_M\) is zero. Rather, a fixed module has a fixed horizontal defect. That fact persists when its flag is transported through an arbitrary injection that is a subbundle injection on the puncture.

## The actual presentation criterion

For each \(m\), suppose there is an actual exact sequence of coherent modules on the germ
\[
0\longrightarrow E_m^0
\xrightarrow{u_m}F_m^0
\longrightarrow\operatorname{Sym}^{[m]}\Omega_Y^{[1]}
\longrightarrow0,
\tag{RC10}
\]
where \(E_m^0\) and \(F_m^0\) are positive direct sums of a fixed finite collection \(M_1,\ldots,M_s\) satisfying (RC6). Denote the multiplicities by \(e_{m,\alpha}\) and \(f_{m,\alpha}\), and suppose
\[
t_m:=\sum_\alpha(e_{m,\alpha}+f_{m,\alpha})
=o(a_m),
\qquad a_m=\binom{m+3}{4}.
\tag{RC11}
\]
The main application has \(t_m=O(m^3)\). The direct-sum multiplicities are nonnegative integers; a virtual resolution with alternating multiplicities does not meet this hypothesis.

On \(X\), form the actual reflexive pullbacks
\[
E_m=(f^*E_m^0)^{**},
\qquad F_m=(f^*F_m^0)^{**},
\qquad
B_m=\left(f^*\operatorname{Sym}^{[m]}\Omega_Y^{[1]}\right)^{**}.
\tag{RC12}
\]
The induced \(E_m\to F_m\) is injective because it is generically injective and its source is torsion-free. Let \(K_m\) be its saturation in \(F_m\), and put \(Q_m^0=F_m/K_m\). Then
\[
(Q_m^0)^{**}=B_m,
\qquad W_m=[B_m/Q_m^0]_2\ge0.
\tag{RC13}
\]
To verify the first assertion, work at a codimension-one point of the smooth \(X\), where all torsion-free modules are free over a discrete valuation ring. The ordinary pullback of (RC10) is right exact. Saturating the source image removes precisely the torsion of the final quotient, so \(Q_m^0\) and the reflexive pullback in (RC12) agree there. Reflexive uniqueness proves (RC13). Its width cycle is vertical because the sequence is a sequence of vector bundles on the puncture.

This checks invariant matching: the construction estimates the globally defined ordinary reflexive pullback of the actual downstairs symmetric-cotangent module. It does not substitute a virtual bundle, exchange symmetric power with divisorial pullback, or silently change the downstairs module by a finite-length quotient.

## Why the horizontal contribution stays bounded

Fix one flag for each \(H_\alpha=(f^*M_\alpha)^{**}\), as above. Concatenate these flags on the direct-sum source \(E_m\), and saturate their images inside \(F_m\). On the puncture, (RC10) is a subbundle injection with locally free cokernel. It therefore identifies each successive source quotient with its image quotient there. Consequently the horizontal codimension-two defects are exactly the fixed source defects, repeated according to their multiplicities:
\[
P_{K_m}=\sum_\alpha e_{m,\alpha}P_{M_\alpha}.
\tag{RC14}
\]
The map \(u_m\) can create additional exceptional divisorial orders and vertical curve defects. It cannot change the horizontal cycle in (RC14), whose generic point lies in the common punctured bundle locus.

Every resulting rank-one line hull has rationally exceptional first Chern class. Applying (RC4) to its square and to every vertical defect in the flag gives
\[
\operatorname{ch}_2(K_m)N
\ge-\sum_\alpha e_{m,\alpha}\,NP_{M_\alpha}.
\tag{RC15}
\]
The individual exceptional flag orders may grow with \(m\); no bound on them is needed. Their squares already have the favorable sign.

Since the target is a direct sum of fixed reflexive pullbacks,
\[
\operatorname{ch}_2(F_m)N
=\sum_\alpha f_{m,\alpha}\operatorname{ch}_2(H_\alpha)N.
\tag{RC16}
\]
Additivity and (RC13) now yield
\[
\begin{aligned}
-\operatorname{ch}_2(B_m)N
&=-\operatorname{ch}_2(F_m)N
+\operatorname{ch}_2(K_m)N-NW_m\\
&\ge
-\sum_\alpha f_{m,\alpha}
\left|\operatorname{ch}_2(H_\alpha)N\right|
-\sum_\alpha e_{m,\alpha}\,NP_{M_\alpha}\\
&\boxed{\ge-C_f(N)t_m.}
\end{aligned}
\tag{RC17}
\]
Here \(C_f(N)\) is a finite constant depending on the fixed model, modules, flags and \(N\). The intersections \(NP_{M_\alpha}\) are nonnegative because \(N\) is effective and a horizontal curve is not contained in a point fiber. Each is a fixed linear function of the exceptional coefficients of \(N\). Thus the estimate is also uniform when those coefficients range over a bounded set on the same model. This uniformity is available but is not needed for the positivity limit in \(m\).

Equation (RC17) is a lower bound, not an absolute \(O(t_m)\) estimate. The favorable exceptional square terms may be much larger. Only the lower bound is needed in the Chern comparison.

## Completing the Chern comparison

Globally use the ordinary sheaves \(B_m\) in (RC12). Since the original singularities are isolated and the sheaves agree with \(\operatorname{Sym}^m\Omega_X^1\) away from the point fibers,
\[
-\operatorname{ch}_2(B_m)L=a_mc_Y(D).
\tag{RC18}
\]
Every difference cycle is contracted to a point and is null against \(L\). This bulk identity is exact.

Follow the finite absolute \(P\)-directed smooth-flop history and use the full-exceptional endpoint \(g:X_r\to T\), with \(P_r=g^*\beta\). The determinant of \(B_m\) is exceptional. Its final reflexive pushforward is \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\). The [smooth reflexive transport theorem](general-reflexive-flop-compensation.md#result) and the [exact Du Val endpoint charge](general-canonical-escape-cost.md#a-nonnegative-charge-on-a-du-val-surface-resolution) give
\[
a_m\bigl(c_Y(D)-\widehat c_2(T)\beta\bigr)
=-\operatorname{ch}_2(B_m)N+Q_m+R_m,
\qquad Q_m,R_m\ge0.
\tag{RC19}
\]
Combining (RC11), (RC17) and (RC19), then dividing by \(a_m\), proves (RC5). Rational approximation proves (RC2) on the whole closed movable cone.

The endpoint may have singular curves and isolated nonquotient points. The endpoint surface charge retains the ADE correction; no assumption that the final target remains a quotient or a hypersurface quotient is made.

The same ample-shift argument used in the [canonical wall comparison](general-canonical-escape-cost.md#orbifold-monotonicity-at-a-canonical-wall) gives non-strict orbifold Chern monotonicity for a projective canonical flop whose old target has the isolated singularity types in (RC1). This assertion also retains the full endpoint ADE correction.

## The hypersurface quotient presentation

Let \(R=\mathcal O_{V,0}\), where \(V\subset\mathbb C^4\) is an isolated normal hypersurface. Choose the ambient coordinate representation \(A\) of dimension four and the character \(\chi\) of its defining equation. The action can be presented this way by choosing an equivariant basis of the cotangent space at the fixed point, lifting it by averaging, and choosing an equivariant generator of the principal defining ideal.

The conormal map is the equivariant injection
\[
R\otimes\chi\xrightarrow{dF}R\otimes A.
\]
Multiplication by its nonzero linear form in the symmetric algebra gives, for every \(m\ge1\),
\[
0\longrightarrow
R\otimes\chi\otimes\operatorname{Sym}^{m-1}A
\longrightarrow
R\otimes\operatorname{Sym}^{m}A
\longrightarrow
\operatorname{Sym}^{m}\Omega_R^1
\longrightarrow0.
\tag{RC20}
\]
It is injective because \(R\) is a domain. This is the same actual hypersurface symmetric-cotangent presentation used in [the module obstruction calculation](general-nonquotient-kernel-obstruction.md#the-symmetric-cotangent-module).

The last module has depth at least two: \(R\) is Cohen–Macaulay of dimension three, and (RC20) is a length-one free resolution. It is locally free away from the isolated point. It is therefore torsion-free and reflexive, so
\[
\operatorname{Sym}^{m}\Omega_R^1
=\operatorname{Sym}^{[m]}\Omega_R^{[1]}.
\tag{RC21}
\]

Take \(G\)-invariants in (RC20). This is exact in characteristic zero. Let \(S=R^G\) and, for each irreducible representation \(\rho\), let
\[
M_\rho=(R\otimes\rho)^G.
\tag{RC22}
\]
The first two invariant terms are positive sums of these finitely many fixed covariant modules. Their restrictions to the puncture are associated bundles of the finite étale \(G\)-torsor, so their determinants have finite order. Their modules have finite generating sets. Thus they satisfy the flag hypotheses, whether or not \(G\) is abelian.

The invariant final term is the actual reflexive symmetric-cotangent module on \(Y\). Indeed, on the puncture this follows from étale descent. At the isolated point, local cohomology of the finite pushforward is the upstairs local cohomology, and taking invariants is a direct summand operation. The vanishing in degrees zero and one from (RC21) is preserved. The invariant module is therefore reflexive and is determined by its punctured restriction:
\[
\left(\operatorname{Sym}^{m}\Omega_R^1\right)^G
\simeq\operatorname{Sym}^{[m]}\Omega_S^{[1]}.
\tag{RC23}
\]
This gives precisely (RC10), not merely a presentation of a module differing at the singular point.

The two representation dimensions are
\[
\dim\operatorname{Sym}^{m-1}A=\binom{m+2}{3},
\qquad
\dim\operatorname{Sym}^{m}A=\binom{m+3}{3}.
\tag{RC24}
\]
Their total irreducible multiplicity is at most the sum of these dimensions. Hence
\[
t_m=O(m^3)=o(a_m),
\qquad
-\operatorname{ch}_2(B_m)N\ge-O(m^3).
\tag{RC25}
\]
The presentation criterion applies. This proves the new hypersurface quotient case of (RC2).

This proof uses the quotient cover only to produce a fixed finite collection of modules and a cubic-size actual presentation. It never pulls a movable class to a purported crepant resolution of the cover. Such a resolution need not exist.

## Including ordinary complete intersection points

Partition the isolated singular points into ordinary complete intersection points and points treated by (RC10). At a complete intersection point use
\[
A_m=
\left(\operatorname{Sym}^m B\otimes(\det B)^{-m/3}\right)^{**},
\qquad B=(f^*\Omega_Y^1)^{**},
\qquad 3\mid m.
\tag{RC26}
\]
At the other points use the ordinary \(B_m\) from (RC12). These are actual reflexive sheaves. They glue on the two opens obtained by removing the two disjoint collections of point fibers: on the intersection, the chosen canonical volume form identifies both with \(\operatorname{Sym}^m\Omega_{Y_{\mathrm{reg}}}^1\).

The [complete intersection calculation](general-nonquotient-cotangent-compensation.md#the-isolated-quotient-extension) supplies the fixed functional
\[
\Gamma_f(N)=
\sum_{y\ \mathrm{LCI}}
\left(-\operatorname{ch}_2(B)N_y+\frac16N_yJ_y^2\right)\ge0.
\tag{RC27}
\]
It strictly detects every nonzero complete intersection part, including coefficient limits satisfying (RC4). The glued sheaf has initial pairing at least
\(a_m\Gamma_f(N)-O(m^3)\).
The same endpoint comparison gives
\[
\boxed{
c_Y(D)\ge\Gamma_f(N)+\widehat c_2(T)\beta
\ge\Gamma_f(N)\ge0.
}
\tag{RC28}
\]

For a real zero-Chern class, use the finite list of prepared models and bounded negative-part coefficients as in the complete intersection proof. Every coefficient limit then has zero part over the ordinary complete intersection points. Any remaining fixed part is supported over the new quotient germs. No equality-to-nef assertion for that remainder follows from the subquartic lower bound.

## What the general relation flag still measures

For an arbitrary isolated Gorenstein germ embedded in a smooth ambient space, let \(K\) be the saturated relation kernel in the ambient trivial cotangent bundle, and let \(B=(f^*\Omega_Y^1)^{**}\). A generic flag of only \(\operatorname{rk}K-1\) relation sections makes all its determinant line classes exceptional. The final quotient is the ideal of an effective horizontal degeneracy curve on the puncture, with its closure \(P\) on \(X\). The exact normalized initial charge is
\[
\begin{aligned}
\left(-\operatorname{ch}_2(B)+\frac16c_1(B)^2\right)N
&=\frac12\sum_jNJ_j^2+\frac16NJ^2\\
&\quad-NZ_{\mathrm v}-NW-NP.
\end{aligned}
\tag{RC29}
\]
All terms except \(-NP\) have favorable sign under (RC4). A last chosen conormal section and its horizontal determinant divisor are unnecessary; the canonical determinant supplies the final line. Thus cancellation of a principal horizontal divisor does not eliminate the genuine codimension-two term.

The new theorem uses this obstruction rather than discarding it. In (RC14) the horizontal curve is fixed for each module, and only \(O(m^3)\) copies appear. For a completely unrestricted germ no such bound on an actual symmetric-cotangent presentation has been established.

Failure of determinant detection is not the issue: the extraction ledger shows that the ordinary cotangent determinant has order at least two along every prime mapped to an isolated point. The unresolved general inequality concerns the horizontal polar degree after that positive determinant contribution has been included.

There is a rigorous limit to the most direct free-resolution shortcut. [Briggs, *Vasconcelos’ conjecture on the conormal module*, Theorem A and its geometric form A′](https://arxiv.org/pdf/2006.04247#page=1) proves that a perfect conormal module for an immersion into a regular ambient space forces that immersion to be a local complete intersection. Passing from a free conormal module to one of finite projective dimension therefore does not give a larger germ class. A finite ambient Pfaffian resolution has additional Tor terms after restriction to the germ; its self-duality does not cancel the conormal second Chern class. The [syzygy note](general-cotangent-syzygy-defect.md) records the precise parity obstruction and an actual nonzero horizontal defect on a Pfaffian cone.

## The extraction invariant and remaining scope

The ordinary normalized cotangent charge also has an exact compositional form. For an actual partial crepant extraction with fixed smooth upper model
\[
X\xrightarrow{r}W\xrightarrow{h}Y,
\qquad f=h\circ r,
\]
write \(B_f=(f^*\Omega_Y^1)^{**}\), \(B_r=(r^*\Omega_W^1)^{**}\), \(J_f=-c_1(B_f)\) and \(J_r=-c_1(B_r)\). The natural inclusion \(B_f\subset B_r\), with quotient \(Q_{f/r}\), gives
\[
\boxed{
\Theta_f-\Theta_r
=\operatorname{ch}_2(Q_{f/r})
+\frac16(J_f^2-J_r^2),
\quad
\Theta_\bullet=-\operatorname{ch}_2(B_\bullet)
+\frac16J_\bullet^2.
}
\tag{RC30}
\]
These differences telescope through an actual chain. The [extraction ledger](general-initial-defect-extraction-ledger.md) expands the quotient using the relative cotangent module, both hull-width cycles and the torsion correction, and derives the determinant-degree condition for each elementary layer. Those terms have not been proved to have a universal favorable sign. In a non-LCI germ the determinant is the Nash divisor; replacing it by the full Jacobian divisor also loses the separate LCI-defect contribution.

## A higher codimension boundary

The completed result should not be extended termwise to a quotient of a complete intersection of codimension \(c\ge2\). Its usual Koszul symmetric-power resolution has individual ranks of order \(m^{c+2}\), already quartic when \(c=2\). The bound (RC17) on separate positive terms is then insufficient.

There is also an invariant-matching obstruction before any asymptotic estimate. Let \(R\) be an isolated normal local complete intersection of dimension three and embedding codimension \(c\ge2\), given in a minimal embedding. The degree-two Weyman complex is the exact minimal free resolution
\[
0\longrightarrow\bigwedge^2R^c
\longrightarrow R^c\otimes R^{c+3}
\longrightarrow\operatorname{Sym}^2R^{c+3}
\longrightarrow\operatorname{Sym}^2\Omega_R^1
\longrightarrow0.
\tag{RC31}
\]
The Jacobian entries belong to the maximal ideal, and the first term is nonzero. Hence the last module has projective dimension two and depth one. It is torsion-free, because it is locally free off the closed point and has no finite-length torsion there, but it is not reflexive. This is the dimension-three specialization of the argument in [Simis–Ulrich–Vasconcelos, *Tangent Algebras*, proof of Theorem 3.7 and Corollary 3.8](https://arxiv.org/pdf/math/0606453#page=17).

Thus already in degree two the usual symmetric-power resolution does not end in the reflexive symmetric-cotangent module required by (RC10). Its finite-length hull correction downstairs can change the divisorial pullback lattice upstairs. It cannot be dismissed merely because it is supported at the original point. An actual shorter presentation of the reflexive tower with subquartic multiplicity, or an estimate preserving alternating cancellation together with this hull correction, is still needed. No impossibility theorem for such a shorter presentation is asserted.

Nor does the argument cover nonquotient enhancement points on singular curves: their flag defects and determinant twists can have horizontal degrees along the singular curve itself. The isolated-fiber signs in (RC4) no longer control those contributions.

The new class is substantively larger than disjoint mixtures of quotient and complete intersection points. The [rigid hypersurface-quotient family](general-cotangent-rigid-hyperquotient.md) supplies nonquotient canonical germs with many crepant primes, while their factorial terminal hypersurface covers have no smooth projective crepant resolution. The positivity mechanism applies to those germs without using rigidity or a favorable coefficient on a chosen weighted partial extraction. These local examples are not an infinite family of compact Calabi–Yau deformation classes, and the unrestricted finiteness objective remains unresolved.

The complementary [hypersurface quotient detector](general-cotangent-hypersurface-detector.md#result) proves that a genuinely singular hypersurface cover forces a nonzero symmetric-cotangent depth defect in some degree at most \(|G|\), and a quartic cumulative lower bound. That local module obstruction and the present movable Chern positivity theorem control different quantities. Neither alone identifies a zero Chern pairing with vanishing of the local depth defects.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [finite complete intersection cover theorem](general-cotangent-hull-compensation.md) now proves positivity beyond the hypersurface restriction, without a crepant resolution of the cover. Its determinant-normalized tower is constructed on an arbitrary smooth equivariant upper model and descended by actual pushforward; odd Riemann–Roch leaves only subquartic nonidentity terms. The ordinary codimension-two hull correction discussed here remains real and is explicitly retained in [the reflexive tower note](general-reflexive-lci-tower.md). For isolated targets, the new functional is strict over a genuinely singular cover, so real equality removes those limiting fixed coefficients. Ordinary quotient equality remains separate.
