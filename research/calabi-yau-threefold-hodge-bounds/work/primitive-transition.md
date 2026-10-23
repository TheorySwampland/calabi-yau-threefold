# Primitive transition sign

Research date: 2026-10-12. This continues [the birational route](birational-route.md), addressing singular exceptional divisors rather than repeating the conifold calculation.

Write $S(X)=h^{1,1}(X)+h^{2,1}(X)$. For a transition $X\to Z\rightsquigarrow Y$, all changes below mean the invariant of the smooth projective smoothing $Y$ minus that of the smooth projective resolution $X$. The strict Calabi–Yau assumptions of the input question remain in force.

## Result

The transition-sign gap can be substantially narrowed:

* If the exceptional divisor is normal of degree at most four, every smoothing has $\Delta S\geq0$. This includes singular rational del Pezzo surfaces and elliptic cones.
* If the exceptional divisor has degree at least five and the contraction is smoothable, Gross's construction supplies a compatible smoothing component with $\Delta S\geq0$. On this component the Hodge change equals that for a smooth exceptional del Pezzo surface of the same degree.
* In particular, a nonnormal exceptional divisor, necessarily of degree seven, has a compatible smoothing with $(\Delta h^{1,1},\Delta h^{2,1})=(-1,1)$ and $\Delta S=0$.
* For type III with rational image curve and $d=E^3\leq6$, every smoothing has $\Delta S\geq12-2d\geq0$, including nonnormal exceptional divisors.
* For type III with positive-genus image curve, Gross's deformation construction gives a compatible nondecreasing smoothing branch.

These are derived consequences of known local deformation and homology results. The quantifier in the second and third statements is existence of a suitable smoothing component. This note does not prove that every smoothing component of every primitive contraction has nonnegative Hodge-sum change.

The conclusion is useful for a directed transition strategy: type II and the guaranteed-smoothable type-III cases admit suitable nondecreasing arrows. It does not prove that all varieties reach a bounded terminal class, nor does it settle the independent Picard-rank-one terminal problem. Rational type III with $E^3=7$ or $8$ remains outside the sign conclusion.

## Type-II formula

Let $E$ be the exceptional divisor and let $M$ be the local Milnor fiber of the chosen smoothing of the contracted point. The known formula is

\[
\Delta h^{1,1}=-1,\qquad
\Delta h^{2,1}=\frac{c'+c''}{2},
\]

where

\[
c'=b_2(E)-b_3(E)-1,\qquad
c''=1-\chi(M)=b_3(M)-b_2(M).
\tag{1}
\]

In particular,

\[
\Delta S=\frac{b_2(E)-b_3(E)+b_3(M)-b_2(M)-3}{2}.
\tag{2}
\]

These formulas apply to type II because its singular target is $\mathbf Q$-factorial and the Picard rank of the smoothing is one below the resolution rank. They must not automatically be applied to type III. [Rossi, *Homological Type of Geometric Transitions*, Theorem 5.2 and its proof](https://arxiv.org/pdf/1001.0457).

An equivalent formula particularly convenient for the local deformation argument is

\[
e(X)-e(Y)=\chi(E)-\chi(M)
             =2\bigl(1+\Delta h^{2,1}\bigr).
\tag{3}
\]

It follows by excision outside a neighborhood of the exceptional divisor.

## Normal rational low-degree divisor

**Proposition.** Suppose $E$ is a normal rational del Pezzo surface and $d=K_E^2\leq4$. Then every smoothing satisfies $\Delta S\geq0$.

**Proof.** Such an $E$ has only rational double points. In its minimal resolution $\widehat E\to E$, the exceptional curves form disjoint ADE trees. Their intersection matrix is negative definite, so their classes are linearly independent in $H_2(\widehat E,\mathbf Q)$. The relative homology sequence, together with $b_3(\widehat E)=0$, then gives $b_3(E)=0$. Also $b_2(E)\geq1$: an ample Cartier divisor has positive square and hence a nonzero cohomology class.

The contracted point is an isolated complete intersection singularity for $d\leq4$, and Rossi's Theorem 5.3 identifies $c''$ with its Milnor number $\mu$. Since the point is singular, $\mu>0$. Consequently

\[
2\Delta h^{2,1}=b_2(E)-1+\mu>0.
\]

The left side is an even integer. Thus $\Delta h^{2,1}\geq1$, and $\Delta S=\Delta h^{2,1}-1\geq0$.

The proof deliberately uses neither a classification of individual ADE configurations nor an explicit Milnor number. The input about the singularity and formula is [Rossi, Theorem 5.3](https://arxiv.org/pdf/1001.0457); negative definiteness and the short argument above supply the sign.

## Elliptic divisor

**Proposition.** Suppose $E$ is a normal del Pezzo surface with an elliptic singularity. Then every smoothing satisfies $\Delta S\geq0$.

**Proof.** Here $d\leq3$, the contracted point is a hypersurface singularity, and

\[
b_2(E)=1,\qquad b_3(E)=2,\qquad c'=-2,\qquad c''=\mu.
\]

Moreover $\mu$ is even. [Rossi, Theorem 5.7 and Corollary 5.8](https://arxiv.org/pdf/1001.0457). It therefore suffices to exclude $\mu=0$ and $\mu=2$.

The singular point has $\mu>0$. If an isolated hypersurface germ in four variables has $\mu=2$, the holomorphic splitting lemma writes its equation as a nondegenerate quadratic form plus a germ $g$ of order at least three in the remaining variables. If $r$ variables remain, the Jacobian ideal of $g$ lies in the square of the maximal ideal, so its Jacobian algebra has dimension at least $r+1$. Hence $r\leq1$. The case $r=0$ has Milnor number one, while $r=1$ and $\mu=2$ give the analytic $A_2$ equation

\[
z_1^2+z_2^2+z_3^2+z_4^3=0.
\]

This is an isolated compound Du Val threefold singularity, hence terminal. A crepant divisorial contraction from a smooth threefold cannot have a terminal target point: the exceptional divisor would have discrepancy zero. Thus $\mu=2$ is impossible, and $\mu\geq4$. Formula (1) gives

\[
\Delta S=\frac{\mu-4}{2}\geq0.
\]

The standard isolated-cDV terminality criterion used here is also part of the local singularity framework in [Gross, *Deforming Calabi–Yau Threefolds*, §3](https://arxiv.org/pdf/alg-geom/9506022v2). The displayed estimate is intentionally weak; it suffices to determine the sign.

## Compatible smoothing of a singular high-degree divisor

For $d\geq5$, an exceptional divisor is either normal rational or one of the two nonnormal degree-seven types. Gross proves that its **local resolved germ** deforms to a smooth resolved germ with smooth exceptional del Pezzo surface $E_t$ of the same degree. The image of this local resolution deformation space lies in a smoothing component of the singularity. His global argument explicitly chooses such a component and produces a projective smoothing on it. See [Gross, Lemma 5.6, Definition 4.2, and the proofs of Theorems 4.3 and 5.8](https://arxiv.org/pdf/alg-geom/9506022v2). The exceptions $E\simeq\mathbf P^2$ and $E\simeq\mathbf F_1$ do not admit the relevant smoothing.

The following local calculation extracts a Hodge-change statement from this construction. It does not assume that the exceptional surface can be smoothed inside a global deformation of the original projective threefold.

**Relative surgery lemma.** Let a local crepant resolution germ with exceptional divisor $E_0$ deform through smooth resolved germs to one with exceptional divisor $E_t$. Suppose a smoothing component of the contracted germ contains these deformation parameters and supports a smoothing of the latter contracted germ. Let $M_0$ and $M_t$ be the corresponding compatible Milnor fibers. Then

\[
\chi(E_0)-\chi(M_0)=\chi(E_t)-\chi(M_t).
\tag{4}
\]

**Proof.** Choose a sufficiently small fixed outer Milnor ball at the central contracted point, with transverse boundary, and pull it back to the family of local resolutions. Shrink the deformation parameter so that these inverse images $W_t$ form a proper smooth family of compact manifolds with boundary. Ehresmann's theorem then gives

\[
\chi(W_t)=\chi(W_0)=\chi(E_0).
\]

Inside $W_t$ choose a smaller neighborhood of $E_t$ and write its complement as $R_t$. The common boundary is a closed five-manifold, hence has Euler characteristic zero. Additivity gives

\[
\chi(W_t)=\chi(R_t)+\chi(E_t).
\]

Smoothing the inner contracted germ replaces that smaller resolution neighborhood by $M_t$. The resulting whole smooth fiber is a Milnor fiber $M_0$ on the compatible component, so

\[
\chi(M_0)=\chi(R_t)+\chi(M_t).
\]

Subtracting proves (4). A fixed outer neighborhood is essential: the small inner exceptional neighborhood need not itself have constant topology.

Combining (3) and (4), the compatible transition has exactly the same $\Delta h^{2,1}$ as the smooth-del-Pezzo transition. The known values are:

| Degree $d$ | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- |
| Compatible $\Delta h^{2,1}$ | 4 | 1 or 2 | 1 | 1 |
| Compatible $\Delta S$ | 3 | 0 or 1 | 0 | 0 |

The smooth-divisor values come from [Kapustka–Kapustka, *Primitive contractions of Calabi–Yau threefolds I*, Theorem 3.3](https://arxiv.org/pdf/math/0703810). In degree six, the statement is that the constructed component yields one of the listed values; no claim is needed that every local component globalizes.

For clarity about globalization: in Gross's proof of Theorem 4.3, the chosen local smoothing component is fixed before the global deformation is constructed. The constructed local parameter stays in that component and exits the local resolution locus. The remaining singularities are hypersurface singularities, whose local deformation spaces are smooth, so their further smoothing stays on the chosen component. Thus (4) applies to the resulting global smoothing.

## Nonnormal degree-seven consequence

For either nonnormal type, $b_3(E_0)=0$ and $b_2(E_0)\in\{1,2\}$. Its smooth degree-seven deformation has $\chi(E_t)=5$ and its compatible Milnor fiber has $\chi(M_t)=1$. Hence (4) gives

\[
\chi(M_0)=\chi(E_0)-4=b_2(E_0)-2\in\{-1,0\}.
\tag{5}
\]

In the notation of (1),

\[
c'=b_2(E_0)-1,\qquad c''=3-b_2(E_0),\qquad c'+c''=2.
\]

Therefore this compatible smoothing has $\Delta h^{2,1}=1$ and $\Delta S=0$. The exceptional topology and smooth degree-seven Milnor Euler value are recorded in [Rossi, Theorem 5.13 and Remark 5.6](https://arxiv.org/pdf/1001.0457).

Equation (5) is an actual constraint on the Milnor fiber of the constructed branch, stronger than its parity alone. It provides a concrete target for an explicit local computation if that becomes useful.

## Type-II component gap

The existence result above does not imply the stronger statement

\[
\text{every smoothing component of every primitive type-II target has }\Delta S\geq0.
\]

Gross's argument selects a component containing the local resolution deformation locus. It does not identify all smoothing components at a special singular exceptional divisor. A component supported over a special part of that locus requires separate control.

Accordingly, this note proves the needed sign for every low-degree normal type-II smoothing, and constructs a suitable sign-controlled branch in the high-degree case. It supplies no negative-sign example. For an existence-based chain argument, controlling the unchosen branches is unnecessary; proving endpoint coverage remains a different problem.

## Picard lower bound

For a primitive birational contraction $X\to Z$ and any smooth projective smoothing $Y$ of $Z$,

\[
h^{1,1}(Y)\geq h^{1,1}(X)-1.
\tag{6}
\]

Here is a justification that does not assume equality for type III. Rational singularities give $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$. After shrinking a smoothing disk these vanish on every fiber. The relative Picard scheme is separated for geometrically integral fibers; its obstruction space vanishes by $H^2=0$, and its tangent space vanishes by $H^1=0$, so it is étale near the central fiber. A finite basis of $\operatorname{Pic}(Z)\otimes\mathbf Q$ therefore extends over a common small analytic disk. For any integral combination of these extensions, the locus where it equals the identity section is both open, by étaleness, and closed, by separatedness. Hence a relation on a nearby fiber would already hold centrally. This gives an injection on rational Picard groups. Primitivity gives $\rho(Z)=\rho(X)-1$, and the strict Calabi–Yau condition gives $\rho=h^{1,1}$ for the smooth fibers. The Picard-scheme facts are [Kleiman, *The Picard Scheme*, Theorems 4.8 and 5.11, Proposition 5.19](https://arxiv.org/pdf/math/0504020).

## Rational type-III divisor

**Proposition.** Let $X\to Z$ be a primitive type-III contraction with exceptional divisor $E$ and image $C\simeq\mathbf P^1$. Put $d=E^3\leq6$. For every smooth projective smoothing $Y$ of $Z$,

\[
e(X)-e(Y)=28-4d,\qquad
\Delta S\geq12-2d\geq0.
\tag{7}
\]

This includes nonnormal $E$. The Euler formula and sign are derived here from Gross's differential sequence and deformation results; they are not asserted to be the wording of a theorem in the source.

**Normal case.** Let $j:E\hookrightarrow X$ and $p:E\to C$. Gross proves that $Z$ has hypersurface singularities, that $E\to C$ is a conic bundle with only the specified Du Val surface singularities when $E$ is normal, and that there is an exact sequence

\[
0\longrightarrow j_*G\longrightarrow\pi^*\Omega_Z
\longrightarrow\Omega_X\longrightarrow j_*\Omega_{E/C}
\longrightarrow0,
\qquad
G=\omega_E\otimes p^*\mathcal O_C(d-4).
\tag{8}
\]

See [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.1 and the proof of Theorem 1.4, equation (1.4.4), pp. 8–11](https://arxiv.org/pdf/alg-geom/9512002). His proof of Theorem 1.9 explicitly observes that the calculations of Theorem 1.4(b,c) use the blowup and normal-conic hypotheses; they do not require the resolution to be general in moduli.

Write $k=c_1(\omega_E)$, and let $f$ be the numerical class of a fiber of $p$. Then

\[
k^2=d,\qquad kf=-2,\qquad f^2=0.
\]

Since $E$ is a normal rational surface with rational double points, $\chi(\mathcal O_E)=1$. It is a Cartier divisor in smooth $X$, hence a local complete intersection. If $c_2^{\mathrm{vir}}(E)$ denotes its virtual second Chern class, Riemann–Roch gives

\[
\int_Ec_2^{\mathrm{vir}}(E)=12\chi(\mathcal O_E)-k^2=12-d.
\]

The conormal presentation of $\Omega_E$ is left injective because $E$ is integral and generically smooth. Thus its class equals that of its cotangent complex. Similarly $p^*\Omega_C\to\Omega_E$ is injective, so the virtual class

\[
A=[\Omega_{E/C}]-[G]
\]

has rank zero and satisfies

\[
\operatorname{ch}_1(A)=(6-d)f,\qquad
\operatorname{ch}_2(A)=-c_2^{\mathrm{vir}}(E)-(d-4)kf.
\]

The normal bundle of $E$ in $X$ is $\omega_E$. Grothendieck–Riemann–Roch for $j$ therefore yields

\[
\begin{aligned}
\int_X\operatorname{ch}_3(j_*A)
&=\int_E\left(\operatorname{ch}_2(A)
 -\frac{k}{2}\operatorname{ch}_1(A)\right)\\
&=-(12-d)+2(d-4)+(6-d)\\
&=2d-14.
\end{aligned}
\]

Locally, pulling the hypersurface presentation of $\Omega_Z$ back to smooth integral $X$ preserves left injectivity: its gradient column is nonzero at the generic point. Hence $[\pi^*\Omega_Z]=[L\pi^*L_Z]$. Equation (8) now identifies $j_*A$ with the difference between the cotangent class of $X$ and the pullback of the virtual cotangent class of $Z$. Both have first Chern class zero, and for such a rank-three cotangent class, $\operatorname{ch}_3=-c_3(T)/2$. Consequently

\[
e(X)-e_{\mathrm{vir}}(Z)
=-2(2d-14)=28-4d.
\]

Here $e_{\mathrm{vir}}(Z)=\int_Zc_3(T_Z^{\mathrm{vir}})$. A proper flat local-complete-intersection deformation has constant virtual Chern numbers, so $e_{\mathrm{vir}}(Z)=e(Y)$ on every smoothing component.

**Nonnormal case.** When $C\simeq\mathbf P^1$, the exceptional divisor persists under deformation of the resolution. Deform the contraction to a general member. Gross's Theorem 1.4(a) says its exceptional divisor is normal if $d\ne7$, in particular if $d\leq6$. The contraction deformation is the blowdown map on deformation spaces used in the proof of Theorem 1.7. Along a small smooth parameter arc, $e(X)$ and $E^3$ remain constant. The target remains a flat family of local complete intersections, so its virtual Euler number also remains constant. The normal-case calculation therefore transports back to the original nonnormal target, and then to every smoothing of that target. No assumption of a global smooth ambient fourfold is required.

Finally put $a=h^{1,1}(Y)-h^{1,1}(X)\geq-1$ by (6). The strict Calabi–Yau Euler identity and (7) give

\[
\Delta h^{2,1}=a+14-2d,\qquad
\Delta S=2a+14-2d\geq12-2d.
\]

This proof intentionally needs only the Picard lower bound. An elliptic-scroll transition demonstrates why replacing that bound by equality for all type III would be incorrect.

## Positive-genus type-III divisor

First, every smoothable primitive small contraction has nonnegative Hodge-sum change, even if its target is not nodal. Write $n$ for the total number of irreducible exceptional curves and $m$ for the sum of the target Milnor numbers. The small-transition formula gives

\[
\Delta h^{1,1}=-1,\qquad
\Delta h^{2,1}=\frac{n+m-2}{2},\qquad
\Delta S=\frac{n+m-4}{2}.
\tag{9}
\]

The target has isolated cDV hypersurface singularities, and its exceptional fibers are rational-curve trees. These facts and (9) are [Rossi, Theorems 4.1 and 4.3](https://arxiv.org/pdf/1001.0457). Both $n$ and $m$ are positive. The case $n+m=2$ consists of one exceptional curve over one ordinary double point and cannot smooth projectively. Also $n+m$ is even, by (9). Thus $n+m\geq4$ and $\Delta S\geq0$.

Now suppose the type-III image curve has positive genus. Gross deforms the resolution and contraction together until the contraction is either a smoothable primitive small contraction or an isomorphism. See [Gross, *Primitive Calabi–Yau Threefolds*, Proposition 1.2 and proof of Theorem 1.3](https://arxiv.org/pdf/alg-geom/9512002). In the first case (9) gives a compatible smoothing with nonnegative Hodge-sum change. In the second, the resulting smooth threefold is deformation equivalent to the original resolution, so the change is zero. This supplies an existence statement for the smoothing branch constructed in that proof; no assertion about all branches in the isomorphism case is needed.

## Remaining transition gap

The sign-controlled arrows now include every smoothable primitive type I, a chosen smoothing of every type-II case covered above, every rational type-III smoothing with $E^3\leq6$, and a chosen positive-genus type-III smoothing.

Two stronger statements remain unproved here:

* Every high-degree type-II smoothing component has nonnegative Hodge-sum change.
* Every smoothable rational type-III contraction with $E^3=7$ or $8$ has a nondecreasing branch. Gross's smoothability theorem says “unless” for these degrees; it must not be cited as a theorem that they are always nonsmoothable.

For a normal rational type-III divisor the Euler calculation still gives $28-4d$ in degrees seven and eight, but this no longer supplies a nonnegative sign using (6). These cases require additional information on actual smoothing existence and its Picard group.

Even full primitive-arrow monotonicity would not solve the research proposition. A theorem supplying directed paths to a bounded terminal class is still missing, and Picard-rank-one Calabi–Yau threefolds remain an unavoidable terminal subclass.

Follow-up (2026-10-23): in the minimum-selector reduction, the same rational primitive degree-seven/eight residual cannot be moved into the degree-at-most-six range by [relative flops over its fixed full-ring target](primitive-type-iii-cube-flop-invariance.md) or by the [small smooth deformations of the exposed contraction](rational-null-prime-deformation-persistence.md). The [residual divisor calculation](residual-ruled-divisor-numerical-obstruction.md) shows that $H-E$ has at most one section and $H+kE$ adds no new section. These statements concern the same primitive residual and the indicated operations; they do not exclude nonprimitive simultaneous transitions, changes of target or polarization, or other paths to a bounded class.
