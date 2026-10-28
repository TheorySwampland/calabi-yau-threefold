# Producing and changing the actual model

Date: 2026-10-28. Batch baseline: b151f8f. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** The current constructions change actual point configurations, normalization data, rational fields, and singular-transition polarizations. Their remaining global positivity, branch, and denominator conditions are retained below. [ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work; the preceding [residual synthesis](residual-production-route.md) records the completed earlier batch. New mathematical deductions await separate review.

The strongest new quantitative conclusion is a sublinear bound for the **full Hodge sum** on the actual high-volume residual minimum:
$$
\boxed{h^{1,1}(X)+h^{2,1}(X)
<36\,243\,581\,184\,V^{3/4},\qquad V=H^3\ge168^4.}
$$
The inherited Hodge-sum-$42$ alternative is separate. No absolute bound for $V$, or new numerical constant for the lower-volume alternatives, is asserted.

## A three-generator conductor forces positive exceptional charge

The [three-generator conductor theorem](higher-conductor-production.md) produces an effective integral nef-big Cartier divisor $D$ on an $H$-trivial smooth flop model $X^+$, together with its projective crepant ample-model contraction

$$
\beta:X^+\longrightarrow W.
$$

Its hypotheses are the actual free minimum selector with $V=H^3\ge730$, $0\le c=c_2(X^+)H\le2V$, three primitive quadratic generators, and the specified normalization-module incidence of constant kernel rank one on the whole parameter plane with surface image. Here $H$ denotes the nef transform on $X^+$. The theorem supplies an integer $d\ge3$ and the exact identities

$$
\boxed{
H^2D=2d^2,\qquad
HD^2=4d(d-2),\qquad
D^3=8(d-2)^2,\qquad
c_2(X^+)D=8d^2+4d-16.
}
\tag{1}
$$

Every $\beta$-exceptional prime divisor maps to a point and is disjoint from $D$, and there is at least one such divisor. The theorem already excludes this incidence sector in Picard rank one. The following synthesis gives an additional necessary property of the actual exceptional configuration.

**Lemma.** Under these hypotheses there is an effective rational divisor

$$
A=\sum_i a_iE_i,\qquad a_i\in\mathbf Q_{\ge0},
$$

supported on the actual point-exceptional prime divisors of $\beta$, such that

$$
\boxed{
H\equiv\frac{d}{2(d-2)}D-A.
}
\tag{2}
$$

It satisfies the exact charge identity

$$
\boxed{
\sum_i a_i\bigl(c_2(X^+)E_i-2H^2E_i\bigr)
=\frac{2d(d^2+d-4)}{d-2}+(2V-c)>0.
}
\tag{3}
$$

Consequently at least one actual point-exceptional prime $E_i$ satisfies

$$
\boxed{c_2(X^+)E_i>2H^2E_i.}
\tag{4}
$$

**Proof.** Put

$$
\alpha=\frac{d}{2(d-2)},\qquad
\eta=H-\alpha D,
\qquad q_D(u,v)=Duv.
$$

Equation (1) gives

$$
D^2\eta=0,\qquad D\eta^2=0.
\tag{5}
$$

For a nef-big divisor $D$, the form $q_D$ is negative semidefinite on the primitive divisor subspace $D^2u=0$. This follows directly by approximating $D$ with ample rational classes, subtracting the corresponding primitive projection, and taking the limit in the ordinary Hodge-index inequality. Since $\eta$ has square zero in that negative semidefinite form, it pairs to zero with the entire primitive subspace. It also pairs to zero with $D$ by (5), so it lies in the radical of $q_D$.

The strict Calabi–Yau condition $H^2(X^+,\mathcal O_{X^+})=0$ makes all rational degree-two cohomology algebraic. Poincaré duality therefore identifies this radical with the kernel of

$$
D\cup-:H^2(X^+,\mathbf Q)\longrightarrow H^4(X^+,\mathbf Q).
\tag{6}
$$

For a projective birational map from a smooth threefold and a line bundle pulled back from an ample target class, that kernel is exactly the span of the classes of surface components contracted to points. This is the threefold description in [de Cataldo–Migliorini, *The Hodge Theory of Algebraic Maps*, §2.4, printed pp. 704–705, especially Table 2 and the subsequent Lefschetz display](https://www.numdam.org/item/10.1016/j.ansens.2005.07.001.pdf). The point-supported degree-minus-one perverse contribution is the top homology of each surface fibre; the degree-zero contribution satisfies hard Lefschetz. For finitely many surface fibres the point terms form their direct sum. Applying this to a multiple of $D$, which defines $\beta$, gives

$$
\eta\equiv\sum_i b_iE_i,\qquad b_i\in\mathbf Q.
\tag{7}
$$

The exceptional rational divisor on the right is $\beta$-nef: numerically it is $H-\alpha D$, with $H$ nef and $D$ pulled back from the target. The birational negativity lemma makes every $b_i\le0$. Taking $a_i=-b_i$ proves (2). This use of negativity is on the same actual contraction; it does not replace its exceptional divisors by primitive contractions on other models.

Every $E_i$ is disjoint from the effective divisor $D$. All mixed intersections involving both $D$ and $A$ consequently vanish. Equation (2) then gives

$$
\begin{aligned}
V&=\alpha^3D^3-A^3
=\frac{d^3}{d-2}-A^3,\\
c&=\alpha\,c_2(X^+)D-c_2(X^+)A,\\
H^2A&=A^3.
\end{aligned}
\tag{8}
$$

Substituting (1) into (8) yields the full calculation

$$
\begin{aligned}
\sum_i a_i\bigl(c_2(X^+)E_i-2H^2E_i\bigr)
&=c_2(X^+)A-2A^3\\
&=\frac{d(8d^2+4d-16)}{2(d-2)}-c
-2\left(\frac{d^3}{d-2}-V\right)\\
&=\frac{2d(d^2+d-4)}{d-2}+(2V-c).
\end{aligned}
\tag{9}
$$

The first term is positive for $d\ge3$, and the second is nonnegative by the source hypothesis. Thus the weighted sum is positive. Since every weight is nonnegative, one of its terms with positive weight has the strict inequality (4). ∎

The conclusion concerns a prime on the actual smooth model $X^+$. It does not prove that this prime is primitive, normal, smoothable, or part of a bounded inventory. Exposing it by the separate [directed-flop theorem](global-configuration-production.md) changes its Chern and cubic data, so (4) is not silently transported to that primitive endpoint. The rational coefficients in (2) have no asserted common denominator bound. Neither this lemma nor the underlying conductor contraction supplies an integral minimum-volume descent or an absolute Hodge bound.

## The cubic residual boundary can be made effective in a new sector

The [trace-division theorem](cubic-effectivity-production.md) starts with the actual non-Galois cubic field and a smooth target prepared with full branch simple normal crossing. On the common smooth source resolution, retain
$$
K_W^\Omega=q^*C+Z,\qquad C,Z\ge0,\qquad
\Lambda=\Delta-\frac13q_*Z,
$$
with $q^*C$ and $Z$ exceptional over the original smooth Calabi–Yau source. Finite duality produces the actual common divisorial factor of the trace functional. If its coefficient at a target prime is
$$
b_D=\min_i\left\lfloor z_i/e_i\right\rfloor,
$$
the resulting effective integral divisor $B$ satisfies
$$
\boxed{
q^*B\le Z,\qquad C^*=C+B,\qquad
Z^*=Z-q^*B\ge0,\qquad \Lambda^*=\Lambda+B.
}
$$
Rationality of the prepared finite normalization makes the divided canonical form regular on the smooth resolution. This supplies the all-valuation effectivity assertion; it is more than a subtraction at the finite-cover prime divisors.

The improved sub-pair remains $1/3$-sub-lc, and $C^*$ remains rigid with entirely exceptional pullback. Every three-cycle coefficient is now positive. The only possible negative profiles are geometric identity sheets $(0,0,k)$ with $k>0$, or a transposition with $(z_{\rm ram},z_{\rm unram})=(0,k)$ and $k\ge2$.

If no such negative prime has a sheet represented by a divisor on the original source, every negative prime lies in $C^*$. Raising precisely those coefficients to zero preserves the prepared uniformly klt support and rigid adjoint. The accepted good MMP then produces an actual same-field endpoint
$$
\boxed{\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},\qquad
3(K_{Q_0}+\Gamma_0)\sim0.}
$$
Thus this sector now has an effective norm boundary without an initial $\Lambda\ge0$ hypothesis. The new $C^*$ need not be the original pencil divisor or image polarization. Complete branch marking and canonicality of the finite normalization are not concluded. The remaining external mixed profiles survive the local trace constraints, as the note's explicit tame example demonstrates.

The [reverse-branch theorem](reverse-branch-production.md) separately identifies type B on the original source double cover $y^2=b$, with the actual anti-invariant section $s$. Its target valuations correspond exactly to source curves satisfying
$$
\boxed{\operatorname{ord}_C b=2\operatorname{ord}_C s+3.}
$$
The represented companion is a ruled prime with the global contact $b-s^2=d_D^3h$. Consequently even generic multiplicity along every branch singular curve excludes type B. When the half-branch bundle $N$ is ample, the stated global contact criterion also excludes it: every singular curve must have either reduced tangent cone of multiplicity $2$, $3$, or $5$, or coprime actual branch/section initial forms with order gap $1$ or $3$. Ordinary quadruple contact and higher common-tangent contact are not removed.

Combining either reverse-branch criterion with an effective model, including the newly produced sector above, permits the preceding type-A absorption theorem to bound the normal-closure canonical volume and the source Hodge numbers. The contact criterion includes ordinary quintuple branch curves, beyond the klt half-branch condition. General effectivity and the remaining reverse-contact geometry are still open.

## A new point configuration can lower the actual adjoint objective

The [point-replacement theorem](point-model-replacement.md) first moves an admissible weighted point blowup to a very general ordered tuple on the same source. Both integral nef-big conditions, their cubes, and attainment of the minimum are preserved; the canonical section surplus does not decrease.

Write the original adjoint weights as $r_i\ge2$, put $M=\max r_i$, and let $V=H^3$. If $V\ge8M^3$, the global multipoint positivity theorem constructs a new tuple of
$$
m=\left\lfloor V/M^3\right\rfloor-3\ge5
$$
points, discarding every old exceptional point valuation. On its actual blowup,
$$
A'=\pi'^*H-M\sum F_j,\qquad
L'=\pi'^*H-(M-2)\sum F_j
$$
are both integral nef-big, with
$$
3M^3\le(A')^3<4M^3.
$$
The new objective is smaller exactly when
$$
\boxed{m(M-2)^3>\sum_i(r_i-2)^3.}
$$
This is a genuine change of divisorial model with both positivity tests supplied. At a minimum and $M\ge3$, it forces
$$
\sum_i r_i^3\left[
\left(1-\frac2M\right)^3-
\left(1-\frac2{r_i}\right)^3
\right]<4(M-2)^3.
$$
Equal-weight configurations near capacity and $V<8M^3$ remain. Convex reweighting and the established local splitting construction cannot decrease the objective; reversing a splitting still needs a new positivity theorem.

The complementary [crossing-curve theorem](crossing-centre-production.md) applies to arbitrary overlapping smooth blowup chains with the original source trace and only the two final nef-big conditions. For an integral source curve through a packed point,
$$
H^1(C,\mathcal O_C(H))\ne0
\quad\Longrightarrow\quad HC\ge V/4.
$$
The two final mixed-square budgets and relative negativity then force every extraction weight over that curve to be zero, including later centres with arbitrary mapping degree and containment. Thus a nonzero-weight crossing centre must have $HC<V/4$ and $H^1(C,\mathcal O_C(H))=0$. Zero-weight steps can still change the canonical divisor; they are not removed from a complete operation. Neither theorem produces a descent in every remaining configuration.

## The propagated adjoint pencil reaches an obstructed singular point

The [continuation theorem](adjoint-continuation-production.md), with [its incidence proof](adjoint-null-incidence.md), starts after the previously produced first smooth curve blowdown. If
$$
w=M^3>d^2+2d,\qquad d=M^2S\le35,
$$
every subsequent smooth negative-adjoint step is $M$-trivial. It preserves $M^3$, $M^2S$, $MS^2=0$, the actual complete two-section pencil, and both full section rings. The original threshold $A^3>1400$ suffices.

At the attained adjoint minimum, the finite sequence cannot end with a nef adjoint of smaller cube. It must reach a singular E3/E4/E5 point contraction. The pushed pencil produces an external $M$-null base curve meeting its exceptional surface $E$, so
$$
\boxed{(kM-tE)C<0\qquad(k,t>0).}
$$
The isolated-point repair therefore fails for every multiple of this retained polarization. Generation of a larger multiple cannot change this intersection or generate the point ideal. This is an actual obstruction at the produced endpoint, beyond the earlier missing-generation condition.

In the separate birational line-conductor model $f:W\to Z$, the [generated-endpoint theorem](generated-endpoint-production.md) proves a stronger ring-preserving obstruction. Here $M=f^*P$, $K_W$ is $f$-ample, and every projective terminal $Y\to Z$ with transported $M_Y$ and relatively nef $K_Y+kM_Y$ is $W$ itself. At each nontrivial conductor fibre the target is non-$\mathbf Q$-Gorenstein; every terminal model over that point still has a positive-dimensional fibre. Thus no point ideal $I_p(kM_Y)$ is generated there.

The actual charge-one Francia calculation makes the distinction between cube and volume explicit: the proposed repair has cube $V-1$, but its full section ring is $R(X,H)$ and its volume is $V$; an attached null curve has degree $-1$. A successful conductor operation must instead control a different class or the whole base configuration. No smaller admissible class follows from retaining the same generated ring.

## A singular transition has an actual polarization cost

The [movable-specialization theorem](singular-transition-production.md) treats an actual projective small transition. If an integral endpoint nef-big class with pair $(v,c')$ specializes to a movable source class, directed smooth flops produce a nef integral class with
$$
(D^+)^3=v+\Phi,\qquad
c_2D^+=c'-2B,\qquad
0\le B\le\left\lfloor c'/2\right\rfloor,\qquad
B\le\Phi\le B^3.
$$
Hence the source minimum satisfies the effective bound
$$
\boxed{\mu(X)\le v+\left\lfloor c'/2\right\rfloor^3.}
$$
The same budget gives the exact excess of sections $(m^3\Phi-mB)/6$. Fixed divisorial specialization remains outside this effective argument.

The [rational-transfer theorem](singular-polarization-comparison.md) handles that fixed part when the smoothing total space is smooth. A relative MMP and smooth crepant terminalization produce a rational nef-big source class $P$ with the endpoint's exact pair,
$$
P^3=v,\qquad c_2P=c'.
$$
Every denominator occurs along at most the actual Picard drop many crepant exceptional divisors. If $dP$ is the least integral multiple, then
$$
\boxed{\mu(X)\le d^3v.}
$$
For a source-minimum-induced transition this gives
$$
\mu(W)\le\mu(X)\le d^3\mu(W).
$$
A smaller endpoint minimum therefore requires a fractional divisorial correction in this construction. A final small crepant model has no such denominator. No bound for $d$ follows from the rank, node count, Milnor sum, or Riemann–Roch congruence here.

Every actual projective nodal full transition admits a transverse smoothing representative with smooth total space and the same endpoint nef-model spectrum, so the rational-transfer result covers that class without imposing transversality on the originally given arc. A separate circuit theorem shows that, for a complete exceptional circuit, all labelled node discriminants are the same smooth hypersurface germ. Perturbing a nearby global smoothing curve cannot distribute those nodes among different fibres. These are controlled comparisons for existing transitions, not production of an arbitrary new transition.

## The full Hodge sum has a sublinear estimate on the actual source

The [positive-Hodge theorem](positive-hodge-production.md) constructs an actual smooth surface on the packed small ample model. Outside the inherited Hodge-sum-$42$ sector and for the high-volume residual minimum $V\ge168^4$, put
$$
m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor,\qquad
k=m-2,\qquad q=1536.
$$
Perverse weak Lefschetz injects the entire source $H^2$, including the classes corresponding to non-Cartier divisors on its small target. The even divisor class makes its mod-two image totally isotropic; the torsion terms cancel. The resulting exact inequality is
$$
\boxed{
h^{1,1}(X)+N
\le\frac{q^3(V-Nk^3)+2q^2Nk^2+qc-2}{2}.
}
$$
Using the inherited $c<48V^{3/4}-36$ gives
$$
\boxed{h^{1,1}(X)<18\,121\,789\,440\,V^{3/4}.}
$$
On this same small ample model, the inherited intrinsic Chern theorem gives $e(X)+96c\ge0$, hence $h^{2,1}(X)\le h^{1,1}(X)+48c$. Combining the two results, with $s(X)=h^{1,1}(X)+h^{2,1}(X)$, gives
$$
\boxed{
s(X)\le q^3(V-Nk^3)+2q^2Nk^2+(q+48)c-2N-2
<36\,243\,581\,184\,V^{3/4}-2N-57\,026.
}
$$
This covers the full residual nef selector in the same $V\ge168^4$ scope, without requiring an ample minimum on a smooth model. It implies $s(X)/V\to0$ along a hypothetical unbounded-volume sequence. The middle-Hodge term comes from the inherited Chern inequality, not an injection into the surface or the unadopted October premise. The minimum volume remains an explicit unbounded parameter.

## Every crepant prime can be exposed individually

The [primitive-exposure theorem](global-configuration-production.md) applies to every exceptional prime $E$ of one fixed projective crepant resolution, including nonprimitive, nonnormal and intersecting primes. Finite smooth $E$-directed flops expose it to its first primitive divisorial contraction. The exact arithmetic-irregularity budget is
$$
\boxed{
h^1(E,\mathcal O_E)
=h^1(S,\mathcal O_S)
+\sum_{j,d}n_{j,d}\binom{a_jd+1}{3}.
}
$$
Only terms with $a_jd\ge2$ consume this budget. When $E$ is smooth, the steps are ordinary flops inducing disjoint $(-1)$-curve blowdowns on the surface; they can have zero irregularity cost.

The original polarization need not remain nef through this exposure, and its Chern pairing has a nonzero transport term. Different-prime exposures do not therefore yield an additive budget against the original source class. They also preserve the fixed target's discrepancy-zero inventory and class-group defect. A cluster of at least three shared-section $\mathbb F_1$ divisors in this fixed inventory is necessarily point-centred, since a curve-centred cluster would violate the transverse ADE tree. This restricts the earlier cluster operation's role without discarding its valid point-centred application.

The exceptional-charge lemma above supplies a positive prime in one actual conductor contraction. The exposure theorem supplies an operation on that prime, but not a common bound for zero-cost steps, the full point inventory, rational ADE curve chains, or the class-group defect.

## The birational conductor has a scheme fibre and an intrinsic base width

The [conductor-base theorem](conductor-base-production.md) retains the exact smooth Picard-one, ample free minimum and smooth elliptic inverse-conductor scope of the birational projection. On $W=\operatorname{Bl}_D X$, with $K_W=E$, $M=\pi^*H-E$ and $A=M-E$, semistability of the dual evaluation bundle bounds every scheme fibre of $E\to Z$ by length two.

The relatively ample canonical algebra is generated in degree one, and the full small fibre has no embedded point. It is exactly a reduced line, a smooth plane conic, two transverse plane lines, or a planar double line. This is scheme-theoretic classification of the existing fibres, without assuming that the global anticanonical base is reduced.

For every reduced canonical-degree-one fibre, the intrinsic relative inverse-canonical evaluation ideal has formal normal form
$$
\boxed{\mathfrak c=(x,t^n)}
$$
for a finite width $n\ge1$. An actual smooth algebraic family realizes every width with reduced fibre and normal rational Cohen–Macaulay target. Reducedness alone therefore cannot supply the old reduced-base hypothesis. Nevertheless $n$ successive smooth curve blowups principalize this ideal with fixed divisor equal to the relative canonical discrepancy.

If every nontrivial fibre is a reduced degree-one line and the **whole global** base ideal of $|A|$ equals this intrinsic relative ideal, the smooth principalization produces an actual admissible pair
$$
\boxed{L_T^3=V-6,\qquad
L_T-K_T\text{ free and big},\qquad
(L_T-K_T)^3=V-24,\qquad
\sum_i n_i\le8.}
$$
The last bound comes from the original $A^2E=8$, and uses the compact global system. It does not contradict the arbitrary-width local family.

The actual global canonical module has generators of degrees $(0,1,1)$, but dualizing that generation does not generate its inverse. The complete global base ideal can be strictly smaller than the intrinsic relative ideal. Section atomicity leaves $E$ as its only possible fixed prime, and the actual second jet $\theta_2\ne0$ removes that prime; neither this rank condition nor the full base-ideal equality is produced. The other three fibre types also retain their inverse-canonical ideal problem. Thus the global base and a new ring-changing operation remain separate from the completed scheme-fibre classification.

## A bounded-codimension common projection bounds its inherited defect

The [common-defect theorem](common-defect-production.md) retains the actual common-frame finite quasi-étale quotient
$$
q:X\longrightarrow T_P,\qquad H=q^*A_P,\qquad
V=d\,w,\qquad w=A_P^3,\qquad r=h^0(T_P,A_P)=g_P+4.
$$
The source remains the specified standard graded Picard-one minimum sector with finite fundamental group. No extra frame symmetry is assumed.

For any fixed $k$, an **actual** subspace containing the original four-frame and of codimension at most $k$, with nonbirational image, bounds the original $w$, $g_P$, and source Hodge numbers in terms of $k$. The frame makes the map finite, and its degree is at most $6(k+4)$.

In the RC branch, finite canonical norm-pair boundedness supplies a controlled divisor on a codimension-one target model. Pulling it through the original finite map to $X$ produces an integral movable source class of volume at most $d\,C(6(k+4))$. The original minimum $V=dw$ applies, so the uncontrolled degree $d$ cancels and
$$
w\le C(6(k+4)).
$$
In the nonuniruled branch, maximal frame symmetry identifies the map with the cyclic canonical-torsion cover. The actual étale surface and residue representation give
$$
r-k-1\le r/m,\qquad
\boxed{r\le2(k+1),\qquad w\le12(k+1).}
$$
The complete and codimension-one nonbirational images must therefore be RC and give absolute inherited-volume bounds. The previous degree-independent quotient transfer then bounds the original source.

The remaining high-defect case has a birational complete image and no useful nonbirational projection of bounded codimension. Normalizing that complete image keeps the same field, Cartier class and defect. The theorem supplies a bounded geometric sector; it does not produce the required projection for every source or replace the inherited class by a target minimum.

## The retained quartic field has a descended rational target

The [ruled-target theorem](ruled-target-production.md), with [its descent proof](ruled-rational-surface-descent.md), applies after the actual partial jet deletion when the quartic field remains unchanged. Its geometric generic canonical image has irregularity zero and is geometrically rational. A surface MMP over the actual pencil field $k=\mathbf C(t)$ produces
$$
\boxed{
\mathbf C(t,u,z)\subset R\subset F,\qquad
[R:\mathbf C(t,u,z)]\in\{1,2\},\qquad
[F:\mathbf C(t,u,z)]\in\{4,8\}.
}
$$
The original pencil coordinate $t$ is retained. The argument uses an actual conic-bundle or del Pezzo endpoint over $k$; it does not identify geometric rationality with $k$-rationality.

At a conic-bundle endpoint, outside $V<256^4$, the actual curve extension over $\mathbf C(t,u)$ is regular and $F/R$ is primitive. Otherwise a proper quartic intermediate would give a source involution excluded by the inherited packing bound. A degree-two projection of the conic can preserve every old horizontal branch value without collision and add exactly eight reduced ramification points on the source curve. A split conic allows degree one and adds none.

The old genus is still constrained below by the source polarization:
$$
2g-2=4a+\deg Z_D,\qquad g\ge2a+1.
$$
The new lower-field boundary is exactly
$$
\boxed{\Lambda'=\Delta_q+\tfrac12q_*\Lambda.}
$$
For the generic controlled projection, every old nonzero coefficient becomes $\lambda/2$ at a separate new point. Old negative coefficients therefore remain negative. If the entire negative support is an actual degree-two reduced divisor with coefficients at least $-1$, a different prescribed projection can ramify precisely there and make this generic boundary effective. That support condition is not automatic, and no vertical coefficient is controlled by it.

The surface construction gives bounded relative equation degree and, in the stated ruling-degree range, functions from the actual generic canonical section space. Their coefficients in $t$ can have unbounded height. Original horizontal branch, fixed-part mass, vertical height and source extraction therefore remain. No bounded-degree field assertion is substituted for a finite morphism from a canonical Calabi–Yau model or for a bounded global marked pair.

## An exact split quartic cover produces an incomparable field and a bounded sector

The [quadratic-algebra theorem](subfield-replacement-production.md) starts with a different, explicit geometric sector: an actual finite complete canonical cover of degree four, exact canonical pullback, geometrically split cover algebra, and a smooth minimal-degree scroll target, with geometric $q=0$ and $p_g\ge30$. These hypotheses are not supplied by numerical ruledness of the general jet image.

Normality forces the scroll invariant $e\le2$. Multiplication in the actual rank-four cover algebra then preserves the distinguished summand
$$
\mathcal O_T\oplus\mathcal O_T(-V),
$$
which is already normal. It descends over the original $\mathbf C(t)$ and produces
$$
\boxed{R\subset F_1\subset F,\qquad
[F_1:R]=[F:F_1]=2,}
$$
where $F_1$ has an RC complex threefold model. The actual quadratic extension of the original source field gives a birational involution with RC quotient, so this exact sector is Hodge bounded by the inherited quotient theorem. No Galois hypothesis on the original quartic extension is used.

In the current retained jet setting there is the sharper inherited packing consequence $V<256^4$: this involution fixes $F_1\supset R$, hence every ratio in the actual adjoint space. Equivalently, its proper quartic intermediate is excluded by the primitive-extension conclusion above the same threshold.

A further explicit projection from this quadratic algebra produces a rational field $K_{\rm new}$, incomparable with $R$, with
$$
[F:K_{\rm new}]\in\{48,84,120\}.
$$
This changes the embedded subfield rather than its coordinates. The new generic-surface branch term has degree at most $174$, while the inherited branch of $F/F_1$ and vertical height are still present. The Hodge conclusion above comes from the actual quadratic RC quotient, not from declaring this rational presentation globally branch-bounded.

For the general primitive retained quartic extension over the fixed conic base $K_0=\mathbf C(t,u)$, there is a complementary obstruction. Every actual $z\in F\setminus R$, with $n=[F:K_0(z)]$, satisfies
$$
\boxed{n\ge1+\left\lceil g/3\right\rceil
\ge1+\left\lceil(2a+1)/3\right\rceil.}
$$
Thus $a\ge11$ forces $n\ge9$. In that range, every degree-at-most-eight rational field over the same $K_0$ stays inside $R$. A low-degree replacement escaping $R$ must change the two-dimensional base. The exact split-cover operation supplies a different sector in which such an actual subfield change is available; it does not make its hypotheses automatic in the retained general case.

## The actual second conductor subsystem gives a degree-six field

The [second-conductor theorem](conductor-selector-production.md) uses the complete actual subsystem
$$
U_2=H^0(X,\mathcal I_D^2(H)),\qquad \dim U_2=r-6
$$
in the same smooth Picard-one birational line-conductor scope. Outside the inherited Hodge-sum-$42$ alternative, its field has transcendence degree three and
$$
\boxed{1\le[F:K_2]\le6.}
$$
Resolving the whole base ideal gives a generated moving divisor $B\le b^*M$ with $B^3\le V-6$; the independent sections give image degree at least $r-9$. Thus the field estimate retains all base corrections and does not substitute the non-nef formal cube $A^3=V-24$.

On an actual smooth canonical surface through $D$, the subsystem is exactly $H^0(S,K_S-2D)$, and its second jet is restriction to $H^0(D,L_D^3)$. In particular
$$
h^1(S,K_S-3D)=7-\operatorname{rank}\theta_2.
$$
Rank at least four makes the exceptional image a surface. In the scalar normal-bundle case $N=\tau\oplus\tau$ with nontrivial two-torsion $\tau$, every actual jet subsystem factors through the degree-two map $p\times\nu_2$ onto $S(2,2)$. If the **total threefold image** is normal at the generic point of that surface, the residue-degree inequality forces $K_2$ to be proper, with degree between two and six.

Neither the rank nor this generic normality is produced universally. Birationality can instead retain nonnormality along the exceptional image. A proper second field also has no new RC or extraction-support bound here. This is an actual additional field construction and a geometric properness test, distinct from a global base-ideal repair or a completed Hodge bound.

## Batch manifest

| Route | New mathematical note |
| --- | --- |
| Common trace and reverse branch | [cubic-effectivity-production.md](cubic-effectivity-production.md), [reverse-branch-production.md](reverse-branch-production.md) |
| Birational conductor base and second field | [conductor-base-production.md](conductor-base-production.md), [conductor-selector-production.md](conductor-selector-production.md) |
| Higher conductor | [higher-conductor-production.md](higher-conductor-production.md) |
| Point replacement and crossing curve | [point-model-replacement.md](point-model-replacement.md), [crossing-centre-production.md](crossing-centre-production.md) |
| Adjoint continuation and generated endpoint | [adjoint-continuation-production.md](adjoint-continuation-production.md), [adjoint-null-incidence.md](adjoint-null-incidence.md), [generated-endpoint-production.md](generated-endpoint-production.md) |
| Ruled target and subfield replacement | [ruled-target-production.md](ruled-target-production.md), [ruled-rational-surface-descent.md](ruled-rational-surface-descent.md), [subfield-replacement-production.md](subfield-replacement-production.md) |
| Common quotient defect | [common-defect-production.md](common-defect-production.md) |
| Singular-transition polarization | [singular-transition-production.md](singular-transition-production.md), [singular-polarization-comparison.md](singular-polarization-comparison.md) |
| Direct Picard and primitive exposure | [positive-hodge-production.md](positive-hodge-production.md), [global-configuration-production.md](global-configuration-production.md) |

These eighteen frozen route-owned mathematical notes, this synthesis including its exceptional-charge lemma, and the two shared records [result.md](../output/result.md) and [continuation.md](continuation.md) form the twenty-one-path batch after b151f8f. The independent canonical-surface direction produced no new mathematical note, and the metric direction remained stopped. Synthesis changes no frozen route-owned note and makes no commit.

## Remaining production

The batch produces an effective cubic norm boundary in a new sheet configuration, excludes reverse type B under actual global source criteria, and bounds the exact split quartic-cover and common-projection sectors. It also constructs a new point model, a second conductor field, a rational retained-quartic target, and controlled polarization transfers across existing singular transitions. The unrestricted proposition remains open.

The principal remaining constructions are:

* Remove the external mixed negative cubic sheets, or control the surviving reverse contact at ordinary quadruple or higher common-tangent curves.
* Prove the actual global conductor base-ideal equality, treat the other scheme fibre types, or make the second conductor field proper with controlled RC target and full extraction support.
* Control rank-jumping higher-generator incidence and lower-dimensional normalization defects. The new point contraction and its positive exceptional prime do not yet bound their inventory.
* Produce a useful bounded-codimension nonbirational projection of every high-defect common quotient, or control its birational complete image.
* Change the retained conic base or control original branch, fixed part and coefficient height. A generic lower-field projection preserves the old negative coefficients.
* Complete a model change with both global nef-big conditions outside the point-replacement descent range. The attached-null-curve obstruction and the fixed-ring canonical uniqueness rule out the isolated-point repair for the actual retained classes.
* Bound the fractional exceptional correction in singular-transition polarization transfer, or obtain movable specialization with an effective Chern budget.
* Bound minimum volume or the remaining global crepant charge. The new $O(V^{3/4})$ full-Hodge estimate and individual primitive exposure retain those unresolved quantities.

The optional October middle-Hodge premise remains unadopted and unused. No unbounded-Hodge strict projective Calabi–Yau family has been constructed, and no numerical or local obstruction here is presented as a counterexample to the fixed proposition.
