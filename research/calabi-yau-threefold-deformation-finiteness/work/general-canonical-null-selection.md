# Chern-zero selection on a canonical target

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: derived Chern comparison, strengthened numerical-dimension-two selection criterion, and a complete projective obstruction to unrestricted canonical Chern descent; independent mathematical review remains pending. General deformation finiteness remains unresolved.

Subsequent update: the [canonical annihilator theorem and example](general-canonical-annihilator-selection.md) show that singular-curve annihilation does not preserve movable crepant pullback, even for an isolated canonical singularity: the exceptional asymptotic multiplicity can equal one half. A finite quasi-étale cover admitting a small smooth crepant resolution does give constrained positivity and a nef Chern-zero endpoint. General positivity on the annihilator remains open.

## Result

For a projective canonical threefold \(Y\) with a smooth crepant Calabi–Yau resolution \(f:X\to Y\), the resolution pairing

\[
c_Y(D)=c_2(X)f^*D
\tag{1}
\]

is intrinsic on rational Cartier classes: it is the linear term of Cartier Riemann–Roch on \(Y\). It is nonnegative on nef classes. Its difference from the orbifold second Chern functional is an explicit positive combination of the singular curves.

Consequently a nef class \(\beta\) with \(c_Y(\beta)=0\) has degree zero on every singular curve. Applied to [the preceding numerical-dimension-two contraction](general-null-face-realization.md#a-short-divisorial-reduction), this proves a stronger conclusion: every negative-Chern prime \(E\) satisfying \(\alpha^2E=0\) is actually \(\alpha\)-trivial when \(\alpha\) is nef, \(\nu(\alpha)=2\), and \(c_2(X)\alpha=0\).

Thus the transverse rational-envelope selection criterion now applies whenever there is no \(\alpha\)-trivial negative-Chern prime. In particular, it applies if the form \(q_\alpha(u,v)=\alpha uv\) is nondegenerate.

The hoped-for unrestricted induction on canonical targets fails. A projective \(\mathbb Q\)-factorial Gorenstein canonical threefold constructed below has a movable Cartier divisor \(D\) with

\[
c_Y(D)=-16.
\tag{2}
\]

On this same target there are prime Cartier divisors with \(c_Y\)-degree tending to \(-\infty\). Hence both movable Chern nonnegativity and the smooth prime lower bound fail in the canonical category. The example does not refute a statement restricted to the rational envelope of an existing nef null class: that envelope annihilates the singular curves, whereas the divisor in (2) has negative degree on them.

## The intrinsic Riemann–Roch functional

Assume \(Y\) is projective and canonical with \(K_Y\sim0\), and admits a smooth projective crepant resolution \(f:X\to Y\), where \(X\) is strict Calabi–Yau. Canonical singularities are rational. For a Cartier divisor \(D\), projection formula and \(Rf_*\mathcal O_X=\mathcal O_Y\) give

\[
\chi(Y,\mathcal O_Y(D))
=\chi(X,\mathcal O_X(f^*D))
=\frac{D^3}{6}+\frac{c_2(X)f^*D}{12}.
\tag{3}
\]

The right side therefore defines the same linear functional for every smooth crepant resolution. It extends to \(N^1(Y)_{\mathbb Q}\), and then to the real divisor space. On the Cartier lattice it is an even integer. Its value on a prime \(\mathbb Q\)-Cartier divisor need not be integral.

For nef \(\beta\), the pullback \(f^*\beta\) is nef, so the usual smooth Chern nonnegativity gives \(c_Y(\beta)\ge0\). This is also the birational second Chern functional of [Graf–Kirschner, Definition 5.3](https://arxiv.org/pdf/1701.04749). The resolution is minimal in codimension two because it is crepant.

These assertions establish a well-defined functional and its nef nonnegativity. They do not establish its nonnegativity on movable classes.

## The singular-curve correction

Let \(C_i\) be the irreducible one-dimensional components of \(\operatorname{Sing}Y\). At a general point of \(C_i\), the transverse surface singularity is Du Val. Denote its ADE rank by \(r_i\) and its local subgroup of \(\mathrm{SL}_2(\mathbb C)\) by \(G_i\). If \(\widehat c_2(Y)\) denotes the orbifold functional, then

\[
c_Y
=\widehat c_2(Y)
 +\sum_i\left(r_i+1-\frac1{|G_i|}\right)[C_i].
\tag{4}
\]

Here a curve denotes its numerical intersection functional on divisors. Every coefficient in the sum is strictly positive.

To see the identity, take a general sufficiently ample Cartier surface \(T\subset Y\), avoiding the finitely many exceptional points of the transverse description. Its pullback is the minimal resolution \(\widetilde T\) of its Du Val singularities. Adjunction computes the two Chern intersections as

\[
c_Y(T)=e(\widetilde T)-T^3,
\qquad
\widehat c_2(Y)T=e_{\mathrm{orb}}(T)-T^3.
\]

At each intersection with \(C_i\), the exceptional ADE tree has Euler number \(r_i+1\), while the orbifold point contributes \(1/|G_i|\). This gives (4) on ample integral classes and hence on the entire numerical divisor space by linearity. Isolated singularities contribute nothing to this divisor-pairing identity. Monodromy can permute exceptional curves along \(C_i\), but the transverse Euler number used here is unchanged.

Orbifold Miyaoka positivity gives

\[
\widehat c_2(Y)\beta\ge0
\quad\text{for every nef }\beta,
\tag{5}
\]

by continuity from ample classes. The required projective canonical statement is [Graf–Kirschner, Proposition 6.9](https://arxiv.org/pdf/1701.04749). Since every term on the right of (4) is nonnegative on a nef class,

\[
c_Y(\beta)=0
\quad\Longrightarrow\quad
\widehat c_2(Y)\beta=0,
\qquad \beta C_i=0\text{ for every }i.
\tag{6}
\]

Let \(W_Y\) be the minimal rational linear envelope of such a \(\beta\). Curve intersection is rational, so (6) implies

\[
W_Y\subseteq V_Y:={\bigcap}_i C_i^\perp.
\tag{7}
\]

Moreover \(c_Y\) and \(\widehat c_2(Y)\) agree on \(V_Y\), and both vanish on \(W_Y\).

## A stronger numerical-dimension-two criterion

Let \(X\) be smooth strict Calabi–Yau, and suppose

\[
\alpha\text{ is nef},\qquad
\nu(\alpha)=2,\qquad c_2(X)\alpha=0.
\]

**Proposition.** If a prime divisor \(E\) satisfies \(c_2(X)E<0\) and \(\alpha^2E=0\), then \(\alpha|_E\equiv0\).

The [preceding attained-wall theorem](general-null-face-realization.md#attainment-of-a-null-contraction-wall) contracts \(E\) after at most two \(\alpha\)-trivial smooth flops. Write the resulting divisorial contraction as

\[
f:X'\longrightarrow Y,
\qquad \alpha'=f^*\beta.
\]

The flop transformation law preserves \(c_2(X')\alpha'=0\), since every flopped curve has zero \(\alpha\)-degree. Hence \(c_Y(\beta)=0\).

If \(f(E')\) is a point, its pullback class is numerically trivial on \(E'\). If \(f(E')\) is a curve, that curve is a codimension-two singular component of the canonical target: a crepant divisorial contraction from a smooth threefold cannot have a smooth curve as its generic target germ. Equation (6) gives zero \(\beta\)-degree on the curve. Again \(\alpha'|_{E'}\equiv0\). Nullity transfers back through the \(\alpha\)-trivial flops, proving the proposition. \(\square\)

Now let \(W\) be the minimal rational envelope of \(\alpha\), and assume \(\alpha^2|_W\ne0\). The integral approximation theorem in the preceding note says that failure of rational null selection forces a negative-Chern prime \(E\) with \(\alpha^2E=0\). The proposition strengthens this to an \(\alpha\)-trivial prime. Therefore

\[
\left.
\begin{array}{c}
\alpha^2|_W\ne0,\\
\text{no negative-Chern prime is }\alpha\text{-trivial}
\end{array}
\right\}
\Longrightarrow
\operatorname{Nef}(X)_{\mathbb Q}\cap c_2(X)^\perp
\ne\{0\}.
\tag{8}
\]

For nef numerical dimension two, an \(\alpha\)-trivial prime lies in the radical of \(q_\alpha\), as established in [the null-divisor contraction note](general-null-contraction.md#finite-support-without-a-rationality-assumption). Thus nondegeneracy of \(q_\alpha\) is one sufficient condition in (8). The selected rational class may be big.

The birational saturation argument also extends to this numerical dimension. There are finitely many \(\alpha\)-trivial primes, say \(r\). With \(d=\dim W\), their classes lie in the negative definite \(W^{\perp_{q_H}}\), so \(r\le\rho(X)-d\). Their contraction preserves \(W\), as in the preceding note. If \(r=\rho(X)-d\), the target divisor space equals the descended \(W\); a rational ample target class pulls back through the \(W\)-trivial steps to a rational nef big class in \(c_2(X)^\perp\). This uses no positivity statement for movable classes on the target.

## A canonical target with negative movable Chern degree

The failure below occurs on one projective canonical threefold with a smooth crepant resolution. It is not an infinite family of deformation classes.

### The smooth fiber product

Choose generic quadratic sections \(a_i,b_i\in H^0(\mathbb P^1,\mathcal O(2))\), and let \(S_i\to\mathbb P^1\) be the minimal resolution of

\[
y^2=x(x-a_i)(x-b_i),\qquad i=1,2.
\tag{9}
\]

Arrange that the zeros of \(a_i,b_i,a_i-b_i\) are simple and distinct, and that the two discriminant sets are disjoint. Each \(S_i\) is a rational elliptic surface with six fibers of type \(I_2\). This explicit six-\(I_2\) model is described in [Ciliberto–Grassi–Miranda–Verra–Zanardini, §2.4](https://arxiv.org/pdf/2602.11725).

The zero section and the three visible two-torsion sections are four disjoint \((-1)\)-curves. Their apparent intersections in the Weierstrass equation separate on the minimal resolution: at a simple collision of two roots, the two sections meet different points of the resolving component. Fiberwise inversion fixes exactly these four sections. On an \(I_2\) fiber it acts by inversion on each component, with two fixed smooth points on each, and interchanges the two nodes. This is also the even-fiber case of [Kapustka–Kapustka, Lemma 2.2](https://arxiv.org/pdf/0802.3760).

The disjoint discriminant condition makes the fiber product

\[
Z^+=S_1\times_{\mathbb P^1}S_2
\tag{10}
\]

smooth. It is projective strict Calabi–Yau by the standard Schoen construction, recalled in §1 of the same source. In particular, adjunction gives \(K_{Z^+}\sim0\); the rational elliptic-surface cohomology gives \(H^1(\mathcal O_{Z^+})=H^2(\mathcal O_{Z^+})=0\).

The involution \(\iota=(-1,-1)\) preserves the three-form. Its fixed locus consists of the sixteen paired sections \(C_1^+,\ldots,C_{16}^+\). Every such curve has normal bundle

\[
N_{C_i^+/Z^+}\simeq\mathcal O_{\mathbb P^1}(-1)^{\oplus2}.
\tag{11}
\]

Indeed, the two normal directions are the normal bundles of the chosen sections in the two rational elliptic surfaces.

### The projective flop and quotient

Blow down the four disjoint sections on each \(S_i\) to obtain a smooth projective surface \(T_i\). The induced morphism

\[
Z^+\longrightarrow T_1\times T_2
\]

is birational onto its image and has positive-dimensional fibers exactly the sixteen \(C_i^+\). A curve contracted by both component morphisms must project into a selected section on both surfaces; the fiber-product condition then makes it one of those paired sections. Stein factorization therefore gives a projective small contraction of sixteen disjoint ordinary double-point curves. Its simultaneous Atiyah flop is projective; denote the other smooth Calabi–Yau model by \(Z^-\).

The involution extends over the flop. On the common blowup

\[
B=\operatorname{Bl}_{\coprod_iC_i^+}Z^+
 =\operatorname{Bl}_{\coprod_iC_i^-}Z^-,
\tag{12}
\]

it fixes every exceptional \(E_i\simeq\mathbb P^1\times\mathbb P^1\) pointwise and acts by \(-1\) in the normal direction. This follows directly from its scalar \((-1,-1)\) action on the two normal directions in (11). Blowing down the other ruling shows that its fixed locus on \(Z^-\) consists exactly of the sixteen \(C_i^-\), with the same transverse scalar action.

Consequently

\[
Y=Z^-/\langle\iota\rangle
\tag{13}
\]

is projective, \(\mathbb Q\)-factorial and Gorenstein canonical, with \(K_Y\sim0\). Its singular locus consists of sixteen disjoint curves with transverse type \(A_1\). The quotient

\[
X=B/\langle\iota\rangle
\overset{f}{\longrightarrow}Y
\tag{14}
\]

is a smooth projective crepant resolution. Locally the quotient of the blowup replaces the scalar sign action by squaring the normal coordinate. The exceptional divisors \(F_i\subset X\) satisfy

\[
F_i\simeq\mathbb P^1\times\mathbb P^1,
\qquad N_{F_i/X}\simeq\mathcal O(-2,-2).
\tag{15}
\]

The invariant volume form gives \(K_X\sim0\), and finite-quotient cohomology gives \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Thus the resolution is again strict Calabi–Yau.

### A movable Cartier class

Let \(H\) be the abelian-surface fiber class on \(Z^+\), and let \(M\) be its strict transform on \(Z^-\). The class \(M\) is movable, with

\[
MC_i^-=-1.
\tag{16}
\]

The square of the naturally linearized line bundle \(\mathcal O_{Z^-}(M)\) descends through the quotient to a Cartier line bundle \(\mathcal O_Y(D)\), since every stabilizer acts trivially on the square. Thus

\[
\pi^*D=2M,
\qquad \pi:Z^-\to Y.
\tag{17}
\]

Sections across a flop agree equivariantly. The sections of \(2M\) correspond to those of \(2H\), and these are invariant because \(\iota\) fixes the base \(\mathbb P^1\). Hence \(D\) is effective and movable. It has degree \(-2\) on each singular curve of \(Y\).

Let \(A\) be the fiber class of the inherited morphism \(X\to\mathbb P^1\). A general fiber is the Kummer K3 resolution of the quotient of the product of two elliptic curves. Therefore

\[
c_2(X)A=24.
\tag{18}
\]

Adjunction on (15) gives

\[
c_2(X)F_i=e(F_i)-K_{F_i}^2=4-8=-4.
\tag{19}
\]

For the two blowdown maps in (12), the usual common-blowup divisor relation is

\[
b_-^*M=b_+^*H+\sum_iE_i.
\]

It can also be read off on \(E_i\): the restrictions of the first two terms have bidegrees \((0,-1)\) and \((1,0)\), while \(E_i|_{E_i}\) has bidegree \((-1,-1)\). For the finite quotient \(q:B\to X\), we have \(q^*A=b_+^*H\) and \(q^*F_i=2E_i\). Combining with (17) yields

\[
f^*D\equiv2A+\sum_{i=1}^{16}F_i.
\tag{20}
\]

Equations (18)–(20) prove directly, without an orbifold computation,

\[
c_Y(D)=c_2(X)f^*D=2\cdot24+16\cdot(-4)=-16.
\tag{21}
\]

This is compatible with nef nonnegativity: \(D\) is movable and has negative degree on the singular curves. Its pullback acquires exceptional fixed divisors, exactly the possibility absent from the smooth movable argument.

### Unbounded negative prime degree

Fix a very ample Cartier divisor \(B_0\) on this \(Y\). The class \(nD+B_0\) is big and movable. Its complete linear system has no fixed prime component, since products of sections of \(nD\) and \(B_0\) already have this property. Its rational map is birational onto its image: for any nonzero section \(s\) of \(nD\), the subsystem \(sH^0(B_0)\) gives the very ample map on the open set where \(s\ne0\).

Bertini irreducibility therefore makes a general member \(P_n\in|nD+B_0|\) a prime Cartier divisor. Its degree is

\[
c_Y(P_n)=-16n+c_Y(B_0)\longrightarrow-\infty.
\tag{22}
\]

There are thus infinitely many negative-Chern primes on one fixed canonical target, with no lower bound even for Cartier primes. This directly prevents carrying the preceding smooth finite-negative-support argument to all canonical targets.

## Restricted positivity with a smooth finite cover

There is a positive result on the subspace (7). Suppose that \(Y\) admits a finite quasi-étale cover \(\pi:Z\to Y\), with \(Z\) smooth projective and \(K_Z\equiv0\). Then

\[
c_Y(D)\ge0
\quad\text{for every }
D\in\overline{\operatorname{Mov}}(Y)\cap V_Y.
\tag{23}
\]

Indeed, finite pullback preserves movable divisors: the inverse image of a base locus of codimension at least two still has codimension at least two. Continuity gives the assertion for the closed movable cone. The orbifold Chern projection formula and (4) therefore give

\[
c_Y(D)=\widehat c_2(Y)D
=\frac{c_2(Z)\pi^*D}{\deg\pi}\ge0.
\tag{24}
\]

The final inequality is the smooth movable Chern inequality. Its proof by directed flops and Miyaoka positivity works for smooth projective \(K\)-trivial threefolds without a vanishing-irregularity hypothesis. Thus (23) includes finite smooth covers which are abelian threefolds or products. It also applies to the quotient (13), explaining why its negative class must lie outside \(V_Y\).

For a canonical target without such a cover, (4) still reduces restricted positivity to \(\widehat c_2(Y)D\ge0\) for movable \(D\in V_Y\). Orbifold Miyaoka positivity supplies nef tests; it does not supply this movable-divisor statement. Also, \(DC_i=0\) makes the crepant pullback numerically trivial on divisors over \(C_i\), but does not make the global restriction map of sections nonzero. Local ADE intersection calculations alone therefore do not establish vanishing of the exceptional asymptotic fixed coefficients.

## The restricted continuation problem

The example refutes two proposed unrestricted induction inputs. It does not refute deformation finiteness, and it does not exhibit an infinite family of smooth deformation types. Its smooth resolution is explicitly K3-fibered.

For an actual descended nef null class \(\beta\), equations (6) and (7) retain additional information:

\[
W_Y\subseteq V_Y,
\qquad
c_Y|_{W_Y}=\widehat c_2(Y)|_{W_Y}=0.
\tag{25}
\]

The movable divisor in (21) lies outside \(V_Y\), since its degree on every singular curve is \(-2\). Restricted nonnegativity has been proved above for targets with a smooth finite quasi-étale cover. The general restricted statement, and a selection theorem using the entire constrained space \(W_Y\), remain unproved. Restricted nonnegativity would not by itself restore the smooth lower bound for arbitrary fixed prime components.

The completed positive advance is (8): in the transverse numerical-dimension-two branch, every obstruction is now a fully null divisor, and the absence of such a divisor gives rational selection on the original smooth model. The remaining continuation must respect (25), rather than applying smooth Chern descent to the full movable cone of the canonical target. The tangent-envelope and strict divisor-deficit cases remain unresolved.

Continuation on 2026-10-27: [shared compensation](general-forced-escape-compensation.md) now proves whole-movable orbifold Chern positivity for quotient starting targets, keeping both initial and endpoint singular-curve corrections. This does not assert positivity of the intrinsic functional on arbitrary unconstrained movable classes. The [single-point-fiber theorem](general-single-fiber-chern-selection.md) supplies real intrinsic equality-to-nef for disjoint nonplane integral point fibers and the stated disjoint conic combination. The [scalar first-wall reduction](general-real-scalar-quotient-selection.md) isolates the remaining orbifold-negative obstruction on one adjacent target with a nonquotient point.
