# Primitive type-III cube under a relative flop

Date: 2026-10-23; scope corrected 2026-10-27. Status: new deduction from Wilson's conic-scope Gromov–Witten calculation and Li–Ruan's coefficientwise flop theorem, pending separate mathematical review. For the same exceptional divisor over a fixed target, the cube is invariant between normal rational primitive type-III exposures. The earlier unrestricted assertion that normality is invariant at primitive endpoints is withdrawn. A degree-seven or degree-eight normal primitive divisor cannot become a normal primitive divisor of degree at most six, and a divisor with generically reducible conic fibres cannot become a normal primitive divisor. A nonnormal divisor with only vertical nonnormality requires separate treatment.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let

$$
f:X\longrightarrow Y,\qquad H=f^*A
\tag{1}
$$

be a birational morphism with fibres of dimension at most one, where $A$ is ample Cartier. Suppose that a prime divisor $E\subset X$ is the normal rational exceptional divisor of a primitive type-III contraction over $Y$:

$$
X\xrightarrow{g}Z\xrightarrow{h}Y.
\tag{2}
$$

Take any finite sequence of projective smooth threefold flops over $Y$,

$$
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_s=X^+,
\tag{3}
$$

and let $E^+$ be the strict transform of $E$. Assume that $E^+$ is again normal and is the exceptional divisor of a primitive type-III contraction over the same $Y$. Then

$$
\boxed{(E^+)^3=E^3.}
\tag{4}
$$

The intermediate strict transforms need not be normal, and they need not admit primitive divisorial contractions. The endpoint assumption is essential. Because $E^+$ is birational to $E$, it is rational automatically.

In particular,

$$
E^3\in\{7,8\}
\quad\Longrightarrow\quad
(E^+)^3\in\{7,8\}\text{ with the same value}.
\tag{5}
$$

This blocks the proposed normal endpoint escape from the residual case of [finite-minimum-type-iii-smoothing.md](finite-minimum-type-iii-smoothing.md). The result does not use the bounds $V>48$ or $e\le5$; it applies throughout the stated relative geometry.

## The generic fibre class survives every small step

The normal endpoint scope has an independent smooth-centre justification. Primitivity makes $-E$ relatively ample, so relative vanishing and the Cartier ideal sequence give $p_*\mathcal O_E=\mathcal O_C$. Since $E$ is normal, its Stein base is normal, hence the curve $C$ is smooth. Normality and connectedness give a smooth connected general rational fibre; the transverse resolution has a single exceptional $(-2)$-curve and therefore type $A_1$. Rationality gives $C\simeq\mathbf P^1$. The smooth-centre blowup and conic argument of [the nef-endpoint production theorem](nef-exceptional-centre-blowup-production.md) now applies; no unrestricted smooth-centre classification is needed. Let $F$ be a general smooth ruling fibre and write its class in the torsion-free integral homology lattice as

$$
[F]=m\beta,\qquad \beta\text{ primitive},\qquad m>0.
\tag{6}
$$

Adjunction gives $E\cdot F=-2$. Since $E$ is Cartier, $m$ divides two, so

$$
m\in\{1,2\}.
\tag{7}
$$

Every flopping curve in (3) is contracted by the map to $Y$. Its image is a point, and an elementary small contraction has only finitely many exceptional curves. Choose the ruling fibre away from the finite set of image points arising in the whole sequence. That fibre is unchanged in a common open subset of every model, and the standard flop homology identification sends its class to the class of this same curve.

At the final endpoint, the general ruling fibre is precisely this curve. Indeed, the map from the image curve of either primitive contraction to $f(E)$ is finite: a general fibre of $E\to f(E)$ has the same connected components as the primitive conic fibres. The two small models agree over a general point of $f(E)$, and so these components coincide. Thus both endpoints use the same marked class $F$, and the integral divisibility $m$ in (6) is unchanged.

Moreover neither $F$ nor $\beta$ can belong to the ray of any flop in the sequence. Otherwise the small contraction defining that flop would contract all the general ruling fibres, since they have that numerical ray. Those fibres cover the transformed prime divisor, contradicting smallness. This argument works even when the current surface is not normal or its ruling is not extremal.

## The half-fibre invariant determines the cube

For a normal primitive type-III divisor, all components of a singular conic fibre have numerical class $F/2$. Consequently, if $m=1$, there is no singular fibre. The surface is then a smooth $\mathbf P^1$-bundle over $\mathbf P^1$, and

$$
E^3=K_E^2=8.
\tag{8}
$$

The same applies at the final endpoint, proving (4) in this case.

Suppose $m=2$. Denote by $N_{0,\beta}(X)$ the genus-zero, unmarked Gromov–Witten invariant in the primitive free homology class $\beta$. If integral homology has torsion, use the sum over its finite torsion coset. This convention matches Wilson's numerical class calculation and is preserved by the integral homology identification of a flop.

Wilson proves

$$
\boxed{N_{0,\beta}(X)=n_1=2(8-E^3).}
\tag{9}
$$

The precise source is [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Lemma 3.2, Proposition 3.3, and Theorem 3.5, pp. 8–11](https://arxiv.org/pdf/alg-geom/9707008#page=8). Lemma 3.2 expresses $K_E^2$ through the weighted singular conic fibres; Theorem 3.5 proves the corresponding $n_1$ formula for genus zero as well. The number is zero for a smooth bundle, including when $F/2$ happens to be integral but has no effective representative. Since $\beta$ is primitive, no positive-degree multiple-cover term enters its invariant.

This is a global invariant with a local computation. Any stable map in this class is contracted by $g$, because the pullback of an ample divisor from $Z$ has degree zero on its total class and nonnegative degree on every component. All its nonconstant components therefore lie in the exceptional locus $E$. This explains why other curves elsewhere in $X$ do not add an unaccounted contribution to (9).

## Coefficientwise invariance gives the endpoint equality

[Li–Ruan, *Symplectic surgery and Gromov–Witten invariants of Calabi–Yau 3-folds I*, Theorem A and Corollary A.1, p. 4](https://arxiv.org/pdf/math/9803036v4#page=4) preserve the individual Gromov–Witten invariant of a class which is not a multiple of an exceptional flopping class. The theorem applies to general smooth threefold flops: their §2 and Proposition 2.9 reduce these locally to deformed ordinary flops. The homology identification there agrees with the identification on curves disjoint from the flopping locus.

The nonexceptional-class condition holds for $\beta$ at every step by the covering-family argument above. Therefore

$$
N_{0,\beta}(X)=N_{0,\beta}(X_1)
=\cdots=N_{0,\beta}(X^+).
\tag{10}
$$

Apply (9) at the two normal primitive endpoints:

$$
2(8-E^3)=N_{0,\beta}(X)
=N_{0,\beta}(X^+)=2(8-(E^+)^3).
\tag{11}
$$

This proves (4). The argument uses coefficientwise invariance, rather than inferring a coefficient equality from analytic continuation of a quantum generating function. In Li–Ruan, the analytic continuation needed for quantum cohomology concerns the pure exceptional contribution; the nonexceptional equality used in (10) is the displayed theorem itself.

There is also a formula directly in the full fibre class. Wilson's $n_2=-2$ calculation for a rational base and his multiple-cover convention give

$$
N_{0,F}=n_2+\frac{n_1}{8}=-\frac{E^3}{4}.
\tag{12}
$$

Thus invariance of the full-fibre coefficient gives the same conclusion. The preceding proof uses only the half-fibre computation and the elementary divisibility split, so it does not require the additional $n_2$ theorem. Formula (12) is recorded as an equivalent numerical interpretation, using [Wilson, Remark 3.4 and §4](https://arxiv.org/pdf/alg-geom/9707008#page=9).

## Why a favorable local flop does not provide the smoothing

For a small elementary flop, let $\eta$ be the positive primitive numerical curve class on its source, and let $n_j\ge0$ be the local deformation counts in classes $j\eta$. Set

$$
a=\sum_{j>0}n_jj^3,\qquad
b=\sum_{j>0}n_jj.
$$

Wilson's [Proposition 2.1, equations (2.1.1)–(2.1.2), pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008#page=3) gives

$$
(E')^3=E^3-a(E\cdot\eta)^3,
\qquad
c_2(X')E'=c_2(X)E+2b(E\cdot\eta).
\tag{13}
$$

Thus a positive intersection can indeed lower the cube. Since $H\cdot\eta=0$, the mixed cubic formula also preserves $H^3,H^2E,HE^2$, and the Chern formula preserves $c_2H$. The carried polarization and its actual movable minimum are unchanged under these flops, as in [movable-volume-saturation.md](movable-volume-saturation.md).

At the initial primitive endpoint, an $H$-null curve contained in $E$ is a ruling component and belongs to the divisorial ray. Such a curve cannot be flopped independently by a projective small contraction. Hence the first flop affecting $E$ must have an external curve with positive intersection, rather than be a flop of a chosen line in one of its conic fibres.

Consider the simplest case: an ordinary external $(-1,-1)$-curve $B$ meets smooth $E$ transversely at one point on a smooth ruling fibre. Its flop replaces $E$ by the surface blowup at that point, and (13) lowers the cube by one. On the new surface, the exceptional curve $B^+$ and the strict transform $\widetilde F$ of that particular ruling fibre satisfy

$$
[B^+]=-[B],\qquad
[\widetilde F]=[F]+[B],\qquad
[F]=[\widetilde F]+[B^+].
\tag{14}
$$

Both summands in the last equality are effective. Their classes are independent: the original divisorial ruling class and the original small flopping class were independent. Thus the general ruling class is no longer extremal. The lower-degree surface is not the exceptional divisor of a primitive contraction over $Y$ on this chamber.

On the surface, contracting one of these two new $(-1)$-components either reverses the blowup or performs an elementary transformation of the ruling; either operation restores $K^2$. This local picture explains the immediate obstruction. The global theorem proves that every longer relative flop chain that restores a normal primitive exposure must restore the original cube, even when its intermediate geometry is more complicated.

The same warning applies to several disjoint external curves: their summed positive cubic charge can lower the displayed cube to six or below, but this alone does not make Gross's primitive smoothing theorem applicable.

## The total charge must cancel

For a chain (3), write $k_i=E_i\cdot\eta_i$ and use $a_i,b_i$ as in (13). Summing the cubic formula and applying (4) yields

$$
\boxed{\sum_i a_i k_i^3=0.}
\tag{15}
$$

The normal rational endpoints also satisfy $c_2(X)E=12-2E^3$ by adjunction and surface Riemann–Roch. Their Chern pairings therefore agree, and

$$
\boxed{\sum_i b_i k_i=0.}
\tag{16}
$$

In particular, a chain with every $k_i\ge0$ and at least one $k_i>0$ cannot end at another normal primitive exposure of this divisor. Any positive cubic gain must be canceled before such an endpoint is reached. The identity from constancy of $\chi(\mathcal O_E)=1$ alone would give only the difference between the two balances; the Gromov–Witten invariant supplies the missing separate equality.

## Generic fibre and the choice of primitive exposure

A relative flop is an isomorphism over a general point of $f(E)$, so it preserves the generic geometry of the same divisor. For the explicit nonnormal conic geometry of [Gross, Theorem 1.1(b) and Proposition 1.2](https://arxiv.org/pdf/alg-geom/9512002#page=5), the generic geometric fibre is a line pair and the nonnormal locus dominates the centre. That property rules out a normal primitive endpoint after relative flops.

It does not prove invariance of normality for every primitive endpoint. [Brown–Wemyss, Example 9.13, Proposition 9.14 and Remark 9.17](https://arxiv.org/pdf/2610.31073#page=49) give a smooth crepant primitive blowup with singular centre and generic transverse $A_1$, invalidating the unrestricted historical classification. This is a local construction, not a compact flop counterexample. The argument here does not exclude a primitive divisor whose nonnormal locus is vertical, or a change of normality involving such an endpoint. The cube theorem (4), which assumes both endpoints normal, is unaffected.

For the residual rational nonnormal degree-seven case, Wilson also explicitly provides the invariant calculation. In [§3, case (b), p. 7](https://arxiv.org/pdf/alg-geom/9707008#page=7), the nonnormal surface $\mathbb F_{3;2}$ has a rational base and two double fibres, and a local holomorphic deformation computes its invariants from the smooth degree-seven model. In the full conic class $F=2\eta$ this gives

$$
n_1=2,\qquad n_2=-2,\qquad N_{0,F}=-\frac74.
\tag{17}
$$

Thus the numerical formula has a primary-source extension to this specific nonnormal conic residue as well. No formula for an arbitrary nonnormal Cartier surface is inferred. Its generic line-pair fibre already excludes conversion to a normal low-degree primitive divisor by the relative flop procedure.

For the finite reduction, a normal primitive exposure fixes the cube at every other normal primitive exposure of the same prime. A primitive exposure with generic line-pair fibre cannot acquire a normal endpoint. These two statements suffice for the specified normal degree-seven/eight and standard nonnormal conic residues. They do not decide eligibility from an arbitrary nonnormal exposure with vertical nonnormality. After a genuine smoothing the target changes, and no invariance across that transition is asserted here.

## Scope of the obstruction

The theorem concerns the same prime divisor, the same carried target, and normal primitive type-III contractions at the endpoints. It allows arbitrary finite flop chains over that target, not just ordinary flops or a prescribed direction. It does not require a normal intermediate surface.

It does not rule out a nonprimitive simultaneous contraction and smoothing, changing the polarization or contraction centre, or using a different exceptional divisor. The cube theorem is stated for normal endpoints; the separate generic-fibre argument excludes a normal endpoint only when the starting generic fibre is a line pair. A broader transition involving a nonnormal divisor would require its own argument and is not supplied by a local decrease of the cube.

Accordingly the normal degree-seven/eight residues and the standard nonnormal conic residue cannot enter the normal $d\le6$ smoothing scope by the proposed relative flop-and-reexpose procedure. Arbitrary singular-centre nonnormal residues, the absolute Hodge-bound question, and the geometry of other endpoint operations remain open.

The subsequent [small-transition construction](small-transition-null-prime-decrease.md) gives a different mechanism: an actual small smoothing can remove a null prime detected by its contracted curve classes, and an eligible primitive small contraction does so without Hodge-sum loss. Its local joint model also exhibits a simultaneous smoothing with two adjoining small curves. These operations change the target through a genuine transition, so they are outside the invariant proved here; existence of the required compact projective contraction remains an explicit hypothesis.

The [joint attachment theorem](joint-attachment-conic-blowup.md) now gives a projective geometric route once an appropriate joint face exists. Ordinary transverse attachments on distinct ruling fibres can be flopped successively by a $(-E)$-directed program; the resulting sole exceptional divisor is automatically the blowup of its reduced smooth centre. Four attachments to a degree-eight scroll give an actual free conic smoothing at cost at most four. For a primitive degree-seven divisor, two attachments give an automatically nonresonant degree-five target at cost at most two. These endpoints are nonprimitive joint contractions followed by genuine transitions, so they do not contradict the primitive endpoint cube invariant.
