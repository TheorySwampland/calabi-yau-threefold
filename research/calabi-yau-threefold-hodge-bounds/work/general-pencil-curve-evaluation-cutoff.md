# General pencil cutoff for curve evaluation

Date: 2026-10-23. Status: new global restriction on the generically non-lci curve branch, pending separate mathematical review. A general hyperplane pencil on the embedded minimum ample model has pullback order at most two along every curve. Combined with a determinant-order bound for rank-two modules and openness of a second-jet condition, this extends the generic curve-evaluation conclusion to relation components reached by the theta fixed-compression family. The coordinate base can remain non-lci, and point-supported reflexive defects remain uncontrolled.

## Result

Let

$$
f:X\longrightarrow Z\subset\mathbf P^N,
\qquad H=f^*\mathcal O_Z(1),
\tag{1}
$$

be a projective crepant birational morphism from a smooth threefold, where $Z$ is normal and has only compound Du Val singularities, and every fibre has dimension at most one. A sufficiently general pencil

$$
U\subset H^0(Z,\mathcal O_Z(1)),\qquad \dim U=2,
\tag{2}
$$

has the following property. For every nonzero $\ell\in U$ and every integral curve $\Gamma\subset X$ contained in its pullback divisor,

$$
\boxed{\operatorname{ord}_{\mathfrak m_\Gamma}(f^*\ell)\le2.}
\tag{3}
$$

If $f(\Gamma)$ is a curve, the order is exactly one. Consequently every finite-colength ideal in the regular local surface $R=\mathcal O_{X,\eta_\Gamma}$ containing $\ell$ is a parameter ideal in this positive-image case.

Now impose the free birational minimum-selector hypotheses of [paired curve evaluation](minimum-selector-paired-curve-evaluation.md). Suppose an actual rank-six relation $q_0$ has a supporting section $0\ne\ell\in U$. Then every irreducible rank-six relation component containing $q_0$ has a nonempty open subset on which the complete coordinate-base ideal has order at most two at every generic curve point. On the part of such a component with three-dimensional coordinate image, a general relation satisfies

$$
\boxed{M_E^{\mathrm{all}}=M_E,
\qquad M_F^{\mathrm{all}}=M_F}
\quad\text{at every generic base-curve point}.
\tag{4}
$$

This includes non-lci ideals, the residue-rank pair $(0,0)$, and $H$-null curves. In the notation of the [curve-defect calculation](minimum-selector-generic-curve-defect-budget.md#sections-detected-on-the-curve), it gives

$$
\boxed{\gamma=0.}
\tag{5}
$$

The [minimum ample-model theorem](minimum-selector-cdv-ample-model.md) supplies the cDV and fibre-dimension hypotheses in (1). The endpoint is [normally embedded](free-endpoint-projective-normality.md), so the theorem applies to the original general pencil used to construct its theta curve. In particular it applies to a rank-six member of the [fixed three-factor compression](endpoint-theta-rank-six-common-vertex.md#the-fixed-compression-and-common-curve), whose support contains $W_0$ and hence the line $W_0\cap U$.

## A pencil without positive-dimensional contact

Let $\mathcal N_Z$ be the closure of the conormal incidence over $Z_{\mathrm{sm}}$ in $Z\times(\mathbf P^N)^\vee$. If it is empty, the tangency assertion is immediate. Otherwise it is irreducible of dimension $N-1$, and its second projection is proper.

If its image has codimension at least two in the dual projective space, a general pencil misses the image entirely. If its image is a hypersurface, the general fibre has dimension zero. Proper upper semicontinuity then makes the locus of positive-dimensional fibres a proper closed subset of that hypersurface, of ambient codimension at least two. Here the dimension statement is [Stacks, Lemma 37.30.5](https://stacks.math.columbia.edu/tag/0D4I). A general pencil misses that subset as well.

Thus no member of a general pencil is tangent to $Z_{\mathrm{sm}}$ along a curve. Normality gives $\dim\operatorname{Sing}Z\le1$. Hyperplanes containing any fixed singular curve component form a linear subspace of codimension at least two, so the pencil can also avoid all these finitely many subspaces.

Every positive-image curve in a pencil member therefore meets the smooth locus of $Z$, and the member is nonsingular at its generic point. A crepant birational morphism to a smooth locus is an isomorphism there. This proves the order-one assertion in (3). It requires no dual-nondefectivity or uniruledness theorem.

The local-complete-intersection assertion is elementary. If $\ell\in\mathfrak m_R\setminus\mathfrak m_R^2$ and $I\supset(\ell)$ is $\mathfrak m_R$-primary, then $R/(\ell)$ is a discrete valuation ring. Its image ideal is principal, so

$$
I=(\ell,a)
\tag{6}
$$

for some $a$, and these two elements are a regular sequence.

## A pencil has contact order at most two with the image curve

Fix any integral image curve $C\subset Z$. A general pencil has no base point on $C$ and no member containing $C$. At smooth points of a non-linear embedded curve, evaluation of ambient linear forms on two-jets has rank three outside a finite set. Indeed, generic rank two would make the tangent-line map have zero derivative; in characteristic zero that map would be constant, forcing the curve to be a line.

At the points where the two-jet rank is three, hyperplanes with contact order at least three impose three linear conditions. Letting the point vary gives a locus of dimension at most $N-2$ in $(\mathbf P^N)^\vee$. At the finitely many exceptional smooth points, hyperplanes tangent to the curve already impose two conditions. A general pencil avoids the closures of these loci. For a line, a nonzero restricted linear form has a simple zero unless the hyperplane contains the entire line, which was excluded.

Consequently, away from any prescribed finite subset of $C$, every zero of every pencil member on $C$ has order one or two. The finitely many singular or exceptional points will be treated by the cDV section theorem below. There are finitely many exceptional image curves, so all these pencil conditions can be imposed together.

## Order along a null fibre

Choose a finite set $P\subset Z$ containing the isolated exceptional image points, the special points of the exceptional image curves, and all points where the following generic fibre description fails. Outside $P$, every curve in a fibre lies in an exceptional prime $E$ mapping onto a smooth image curve $C$, with $E$ smooth at the generic point of that fibre component and with reduced fibre there. Such a finite exclusion exists by generic flatness and generic smoothness for the finitely many maps $E\to C$, or after their normalizations and finite Stein covers.

Let $\Gamma$ be a fibre curve over $p\in C\setminus P$, and set $R=\mathcal O_{X,\eta_\Gamma}$. A local equation $u$ of $E$ is a parameter of this regular local ring, and a local parameter $t$ on $C$ becomes a parameter of the discrete valuation ring $R/(u)$. Since $H|_E$ is pulled back from $C$, a pencil member through $p$ satisfies

$$
\ell\bmod u=t^k\cdot\text{unit},
\qquad k\in\{1,2\}.
\tag{7}
$$

Therefore $\ell\notin\mathfrak m_R^{k+1}$, proving (3) at every such fibre curve. Arbitrarily large coefficients in a transverse ADE fundamental cycle do not affect this argument: the restriction modulo $E$ already supplies the order bound.

For each $p\in P$, choose the pencil so that its unique member through $p$ is a general hyperplane section at that cDV point. The bad directions form a proper closed subset of the hyperplanes through $p$, hence have ambient codimension at least two and can be avoided by one general pencil. The section is Du Val at $p$.

[Reid, *Minimal Models of Canonical 3-Folds*, Theorem 1.14(iii), printed p.142, PDF p.7](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf#page=7), states that such a section pulls back normally and crepantly. Its proof establishes nonsingularity at the generic point of every curve in the fibre. Thus the pullback section has order one there. This finishes (3), including all exceptional fibre components over the finite special set.

All conditions on the pencil used above are nonempty open conditions. They can be imposed together with the original conditions making the double-hyperplane theta curve smooth.

## Determinant order bounds the number of module generators

Let $(R,\mathfrak m)$ be a two-dimensional regular local ring, and let $M\subset R^2$ have finite colength. Write

$$
m=\mu_R(M),\qquad I(M)=\operatorname{im}\bigl(\bigwedge^2M\to\bigwedge^2R^2\simeq R\bigr).
$$

Then

$$
\boxed{\operatorname{ord}_{\mathfrak m}I(M)\ge m-2.}
\tag{8}
$$

Take a minimal free presentation of $M$, followed by its inclusion in $R^2$:

$$
0\longrightarrow R^{m-2}\xrightarrow{B}R^m
\xrightarrow{A}R^2\longrightarrow Q\longrightarrow0.
\tag{9}
$$

The entries of $B$ lie in $\mathfrak m$. Over the fraction field, the complementary maximal minors of $A$ and $B$ are proportional by a common nonzero scalar $\tau$. The ideal $I_2(A)$ is $\mathfrak m$-primary because $Q$ has finite length. The ideal $I_{m-2}(B)$ is likewise $\mathfrak m$-primary: it presents the finite-length module $\operatorname{Ext}^2_R(Q,R)=\operatorname{coker}B^{\mathsf t}$.

At every height-one prime, both minor ideals are units, so $\tau$ has valuation zero. A regular local ring is factorial; hence $\tau$ is a unit of $R$. Thus

$$
I(M)=I_2(A)=I_{m-2}(B)\subseteq\mathfrak m^{m-2},
\tag{10}
$$

proving (8). When $M=R^2$, the assertion is the usual empty-minor convention. In the cyclic case $M=R\oplus J$, it specializes to the familiar Hilbert–Burch inequality $\mu(J)\le\operatorname{ord}(J)+1$.

At a generic rank-six coordinate-base curve, the determinant ideal of either canonical spinor module is the coordinate-base ideal $I$. If its full global evaluation module is $M^{\mathrm{all}}$, then

$$
I\subseteq I(M^{\mathrm{all}}).
$$

If $\operatorname{ord}I\le2$, (8) gives

$$
\boxed{\mu_R(M^{\mathrm{all}})\le4.}
\tag{11}
$$

The [paired generic-evaluation theorem](minimum-selector-paired-curve-evaluation.md#result) says that a proper stationary enlargement requires at least five local generators. Consequently (11) forces equality with the canonical module for both chiralities. In particular, every surviving proper stationary enlargement necessarily lies on a curve where all coordinate sections vanish to order at least three. The earlier $R\oplus\mathfrak m^3$ stationary mechanism is consistent with this precise threshold.

## The order condition is open on the relation component

The theta relation need not itself be a general point of the whole rank-six relation component. This does not obstruct the preceding argument.

On the exact-rank-six locus, the six-dimensional support of the quadratic form is a vector subbundle of the constant section space. Compose its universal evaluation with the second-jet evaluation into the locally free principal-parts bundle $\mathcal P_X^2(H)$. Its simultaneous zero scheme

$$
\mathcal J_2\subset X\times\mathcal R_6
\tag{12}
$$

is closed. This can equivalently be defined without choosing a support frame, using the image of the universal symmetric matrix $q:V^*\to V$ and taking the second jets of all its resulting sections.

In characteristic zero, a curve $\Gamma$ lies in the fibre $\mathcal J_2(q)$ exactly when the coordinate ideal at its generic point is contained in $\mathfrak m_\Gamma^3$. On the smooth locus of the curve this is the Taylor criterion in two normal parameters; passing to a dense open of the curve identifies it with the corresponding symbolic third-power condition.

Since $X$ is projective, the projection of (12) is proper. Upper semicontinuity of fibre dimension makes

$$
\mathcal R_6^{\le2}
=\{q:\dim\mathcal J_2(q)\le0\}
\tag{13}
$$

a Zariski-open subset. Minimum-selector divisor exclusion ensures that no divisorial coordinate base intervenes. Thus (13) is exactly the required order-at-most-two condition at every base-curve generic point, with arbitrary isolated higher-order points allowed.

For the relation $q_0$ in the result, every curve in its coordinate base lies in the zero divisor of its supporting pencil section $\ell$. Equation (3) makes $q_0\in\mathcal R_6^{\le2}$. Every irreducible relation component containing $q_0$ therefore meets this open subset. Intersecting it with the flat generic open used in paired curve evaluation proves (4) at a general relation of each such component whose coordinate image has dimension three.

If the general coordinate image instead has dimension two, the separate surface-projection argument applies; no three-dimensional spinor calculation is imposed on that case.

## Consequence and remaining point defect

The pure codimension-two dual of a one-dimensional cokernel detects every section nonzero at a generic curve point. Therefore (4), together with the existing canonical-complex duality, gives

$$
h^0(E)-4=h^2(F),
\qquad h^0(F)-4=h^2(E),
\tag{14}
$$

and proves (5). Every extra section maps into the maximal zero-dimensional subsheaf of its canonical cokernel.

If both hulls are locally free, their canonical cokernels are pure, so $h^0(E)=h^0(F)=4$. Their higher cohomology in degrees two and three vanishes as in the paired evaluation calculation. Writing $s_\Delta=H\cdot[Q_E]_1=H\cdot[Q_F]_1\ge0$, its Riemann–Roch identity then gives, for $c_2(X)H\ge2d$,

$$
\frac{d+3s_\Delta}{6}
\le\chi(E)+\chi(F)\le8,
\qquad \boxed{d\le48.}
\tag{15}
$$

This bundle consequence does not require a generically lci curve base. For arbitrary reflexive hulls, (14) confines the extra sections to point-supported data but does not bound that data. Nor does it make rank-zero canonical sections into unit sections along a non-lci curve, so the integral Serre-curve argument cannot automatically be imported from the lci branch.

The new conclusion is the removal of the order-three stationary curve-evaluation mechanism from every rank-six component reached in the stated way by the theta family. It does not remove the coordinate base itself or prove an unrestricted Hodge bound.

## Subsequent numerical and charge extension

The [null Serre-curve descent](null-serre-curve-numerical-descent.md) now handles the retained null components numerically. For an actual three-dimensional-image relation whose positive-$H$-degree base curves are generically lci, it proves $c_3(E)\ge3h^2(E)$ and $c_3(F)\ge3h^2(F)$ without assuming $\gamma=0$. With $\gamma=0$, as supplied here on the appropriate general component, it also gives the exact defect budget and $V\le48-4s_\Delta$. The [nonplane-charge extension](null-curve-nonplane-charge-bound.md) works on the cDV ample model and bounds all nonplane charge by $182294$. Arbitrary null non-lci curves therefore cease to be a gap in these numerical and charge estimates; their coordinate base is not claimed to disappear.

The [witness-transport argument](null-serre-curve-numerical-descent.md#witness-transport) keeps the selection scope explicit. Proper images of universal first-jet zeros preserve positive-degree generic lci, the second-jet condition above supplies generic stationarity, and intersection with a fixed general $H$-surface preserves the positive cycle bound. Applied to the completed theta witness at the standard $j=6$ endpoint, this yields $\gamma=0$ and $s_\Delta\le2$ on a reached whole component with three-dimensional coordinate image. This endpoint existence statement is distinct from the actual-relation theorem and is not asserted in every high-Chern row.
