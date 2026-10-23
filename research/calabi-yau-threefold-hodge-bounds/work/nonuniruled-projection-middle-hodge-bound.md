# Nonuniruled projection and middle Hodge bound

Date: 2026-10-23. Status: new deduction from the established generic-period selection, canonical covers, and bounded projective families, pending independent mathematical review. For a period-general strict Calabi–Yau threefold, a generically finite rational map of bounded degree to a nonuniruled threefold of bounded projective degree bounds $h^{2,1}$. The map may have an arbitrary base locus. This conclusion does not bound $h^{1,1}$, the selector volume, or the Hodge sum.

## Result

Fix positive integers $N,D,e_0$. Let $X$ be a smooth strict complex projective Calabi–Yau threefold satisfying

$$
H^3(X,\mathbf Q)\cap
\bigl(H^{2,1}(X)\oplus H^{1,2}(X)\bigr)=0.
\tag{1}
$$

Suppose there is a dominant generically finite rational map

$$
\phi:X\dashrightarrow T\subset\mathbf P^N,
\qquad \deg\phi=e\le e_0,
\qquad \deg T\le D,
\tag{2}
$$

where $T$ is integral, three-dimensional, and nonuniruled. Then there is a constant depending only on the displayed integers such that

$$
\boxed{h^{2,1}(X)\le C(N,D,e_0).}
\tag{3}
$$

The [generic-period theorem](generic-period-orthogonality-and-semismall-genus.md) supplies (1) on a very general full deformation, and preserves it through smooth flops. Consequently the theorem applies to a projection chosen after that generic-source selection. It does not assert that a previously chosen rational map survives a generic deformation.

More directly, if $Z$ is any smooth projective threefold with $p_g(Z)>0$ and $\psi:X\dashrightarrow Z$ is dominant and generically finite, its graph correspondence induces a surjection

$$
\boxed{H^3(Z,\mathbf Q)\twoheadrightarrow H^3(X,\mathbf Q).}
\tag{4}
$$

The canonical index of a minimal model of $T$ divides $e$. A rational lift to its canonical cover reduces (3) to (4), while the bound on $e$ makes the covers birationally bounded. The construction uses neither a bound on the canonical index of arbitrary threefolds nor boundedness of arbitrary finite covers of $T$.

## The graph correspondence captures all middle cohomology

Resolve $\psi$ by smooth projective maps

$$
X\xleftarrow{\pi}W\xrightarrow{g}Z,
\qquad \pi\text{ birational},\quad g\text{ generically finite}.
\tag{5}
$$

The map

$$
\alpha=\pi_*g^*:H^3(Z,\mathbf Q)\longrightarrow H^3(X,\mathbf Q)
\tag{6}
$$

is a morphism of rational pure Hodge structures. A nonzero holomorphic three-form on $Z$ pulls back nontrivially to $W$ because $g$ is generically finite in characteristic zero. Birational invariance of holomorphic top forms identifies that pullback with a nonzero multiple of the volume form of $X$. Since $h^{3,0}(X)=1$, the image of (6) contains all of $H^{3,0}(X)$ and its complex conjugate.

Let $U=\operatorname{im}\alpha$. Polarizability of the rational Hodge structure $H^3(X)$ gives a rational Hodge complement to $U$. That complement has no $(3,0)$ or $(0,3)$ component, and hence has only types $(2,1)$ and $(1,2)$. Property (1) forces it to be zero. Thus (6) is surjective, proving (4) and

$$
h^{2,1}(X)\le h^{2,1}(Z).
\tag{7}
$$

This argument does not require injectivity of the graph pullback. The resolution $W$ can have additional third-cohomology classes from blowup centres; pushing to $X$ discards those classes without affecting the top-form argument.

## The canonical index divides the map degree

Let $Z\to T$ be a smooth projective resolution. Nonuniruledness gives pseudoeffectivity of $K_Z$ by [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2). Apply the accepted September 24 [minimal-model theorem, Theorem 1.1 and its ordinary-pair corollary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), followed by [log abundance, Theorem 1.1](../input/openai/log-abundance/sections/introduction.tex). Their hypotheses hold for the smooth projective pair $(Z,0)$. We obtain a minimal model $Z_0$ with canonical singularities and semiample $K_{Z_0}$.

Resolving $X\dashrightarrow Z$ gives pullback injections of pluricanonical sections

$$
H^0(Z,mK_Z)\hookrightarrow H^0(X,mK_X)=\mathbf C
\qquad(m>0).
\tag{8}
$$

Here one first pulls back to a common smooth resolution and then uses birational invariance of pluricanonical sections on smooth varieties. Nonvanishing from the good minimal model and (8) imply $\kappa(Z)=0$. Semiampleness therefore gives $K_{Z_0}\sim_{\mathbf Q}0$.

Let $q$ be the least positive integer with $qK_{Z_0}\sim0$, where this means actual integral linear equivalence of the reflexive canonical power. Equivalently, $q$ is the least $m>0$ for which $H^0(Z,mK_Z)\ne0$. Indeed, on $Z_0$ an effective numerically trivial divisor is zero, and birational invariance identifies its plurigenera with those of $Z$.

Choose a nonzero section $s\in H^0(Z,qK_Z)$ and a rational three-form $\eta$ on $Z$. At the generic point write

$$
s=a\eta^{\otimes q},\qquad a\in\mathbf C(Z)^*.
\tag{9}
$$

If the pulled-back rational form is $\phi^*\eta=b\Omega_X$, equation (8) gives

$$
\phi^*a\,b^q=c\in\mathbf C^*.
\tag{10}
$$

Absorb a $q$th root of $c$ into $b$. Thus $a$ has a $q$th root in $\mathbf C(X)$.

The polynomial $u^q-a$ is irreducible over $\mathbf C(Z)$. Otherwise, since this field contains all roots of unity, $a$ is a $p$th power for some prime $p\mid q$. Writing $a=a_1^p$, the rational section $a_1\eta^{\otimes q/p}$ has effective divisor: its divisor multiplied by $p$ is the effective divisor of $s$. It is therefore a nonzero global section of $(q/p)K_Z$, contradicting the definition of $q$. Consequently

$$
\mathbf C(Z)\subset\mathbf C(Z)(a^{1/q})\subset\mathbf C(X),
\qquad [\mathbf C(Z)(a^{1/q}):\mathbf C(Z)]=q,
\tag{11}
$$

and in particular

$$
\boxed{q\mid e,\qquad q\le e_0.}
\tag{12}
$$

The argument works even when $p_g(Z)=0$. The extra pluricanonical power is precisely what the canonical cover removes.

## The lifted target has a holomorphic volume form

The extension in (11) is the function field of the connected global canonical cover $\widehat Z_0\to Z_0$. On the smooth locus this is the cyclic cover associated with a trivialization of $qK_{Z_0}$; normalizing extends it over the singular locus. See [Kollár, *Canonical Models*, Example 51](https://web.math.princeton.edu/~kollar/book/chap2.pdf#page=23) for the index-cover construction.

The cover is étale in codimension one, has Cartier trivial canonical divisor, and is canonical. For the last assertion, the finite canonical ramification formula gives, for divisorial valuations above one another,

$$
A_{\widehat Z_0}(F)=r_FA_{Z_0}(E)\ge r_F\ge1,
\tag{13}
$$

where $r_F$ is the valuation ramification index. This verifies canonicity directly from that of $Z_0$. On a smooth projective resolution $\widehat Z\to\widehat Z_0$, the canonical section extends without poles, so $p_g(\widehat Z)=1$.

The field inclusion in (11) gives a generically finite rational lift

$$
X\dashrightarrow\widehat Z,
\qquad \deg(X\dashrightarrow\widehat Z)=e/q.
\tag{14}
$$

Apply (7) to this lift. It remains to bound the Hodge number of a suitable smooth resolution of the cover using only $N,D,e_0$.

## A bounded family of cover resolutions

Integral threefolds of degree at most $D$ in the fixed $\mathbf P^N$ form a bounded algebraic collection, for instance by the finite union of their Chow parameter spaces and the universal support construction. After flattening and stratifying, their smooth projective resolutions can be represented by finitely many smooth projective families

$$
\mathcal Z_i\longrightarrow B_i.
\tag{15}
$$

Only some resolution of each target is needed. One can obtain finiteness by resolving the generic fibre on each irreducible parameter component, spreading the resolution over a nonempty open subset, and repeating on its closed complement. Dimension decreases at each stage. Alternatively, [Encinas–Nobile–Villamayor, §4, especially Theorems 4.8 and 4.10](https://arxiv.org/pdf/math/0010228#page=20), supplies the corresponding equiresolution partition for embedded families. No boundedness of all birational models of a target is asserted.

For each $i$ and each $1\le q\le e_0$, stratify $B_i$ further so that cohomology and base change hold for

$$
\mathcal E_{i,q}=(\pi_i)_*\omega_{\mathcal Z_i/B_i}^{\otimes q}.
\tag{16}
$$

The nonzero sections in the fibres of these finite-rank bundles form finite-type parameter spaces. On such a space take the universal section $s$ and form the finite cyclic cover with algebra

$$
\mathcal O_{\mathcal Z_i}\oplus\omega_{\mathcal Z_i/B_i}^{-1}
\oplus\cdots\oplus\omega_{\mathcal Z_i/B_i}^{-(q-1)},
\qquad u^q=s.
\tag{17}
$$

Using the nonzero total space of the section bundle avoids a tautological-line-bundle ambiguity in (17). The construction is finite over a projective family, and hence is itself a projective family of finite type. Restrict to the constructible integral-fibre locus, stratify it, and resolve as in (15). This yields finitely many smooth projective families of resolutions of the relevant cyclic covers. Normalization need not commute with every original specialization: resolving on these strata provides the required smooth birational models directly.

For the particular target $Z$ and section (9), the normalization of (17) has the field (11), so it is birational to $\widehat Z_0$. Some smooth fibre in the constructed finite collection can therefore be used as $\widehat Z$ in (14). In each smooth proper family its Hodge numbers are constant on connected components. There are finitely many such components, giving

$$
h^{2,1}(\widehat Z)\le C(N,D,e_0).
\tag{18}
$$

Together with (7), this proves (3). Although a different smooth resolution may add third cohomology from further blowups, the construction selects one bounded family of resolutions; no uniform claim about every resolution is needed.

## Rank-six application and remaining issue

In the [mixed-linkage setting](minimum-selector-mixed-linkage-budget.md), a general rank-six coordinate projection with generically lci curve base has moving cube

$$
e\deg T=2Ae\le48,
\qquad T\subset Q^4\subset\mathbf P^5.
\tag{19}
$$

The six coordinates are independent, so $T$ is nondegenerate. An effective divisor of class $A=1$ on $Q^4$ is a hyperplane section and is degenerate in $\mathbf P^5$. Thus $A\ge2$, and (19) gives $\deg T\le48$ and $e\le12$.

If $X$ was selected period-generally before the polarization and relation, and $T$ is nonuniruled, then

$$
\boxed{h^{2,1}(X)\le C(5,48,12).}
\tag{20}
$$

This removes unbounded middle-Hodge growth in that specific projection branch. For $e=1$, the source is birational to a bounded-degree target; all Hodge numbers of a smooth Calabi–Yau source are then bounded by a bounded family of resolutions and common-resolution cohomology. For $e>1$, (20) gives no Picard-rank bound. An unbounded Hodge sum in the nonuniruled branch would have to come from $h^{1,1}$.

The uniruled rational-target branch also remains separate. The [bounded-degree morphism theorem](bounded-degree-rationally-connected-map.md) requires a morphism from the smooth Calabi–Yau or the established divisorial-base criterion; resolving an arbitrary rational projection does not preserve its source hypothesis. Neither (4) nor the canonical-cover construction applies to a target without pluricanonical sections. The current theorem therefore supplies a middle-Hodge reduction, not an absolute Hodge-sum bound.

## Stronger conclusion with bounded exceptional-image support

In the specific mixed-linkage branch, the subsequent [branch-support theorem](minimum-selector-nonuniruled-branch-support.md) supplies additional geometry absent from the general statement (2): the finite cover is étale outside the singular locus and a reduced surface union of degree at most $118817$. The [tame-cover compactification theorem](bounded-tame-cover-compactification.md) then gives a smooth projective model of its function field with bounded Betti numbers. The [birational low-degree Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md) transfers both $h^{1,1}$ and $h^{2,1}$ to the smooth Calabi–Yau source, without a generic-period hypothesis. Thus the nonuniruled mixed-linkage branch is now uniformly Hodge bounded.

The general theorem (3) remains useful when only the target degree and map degree are bounded: it requires no bound on branch support or on a coordinate-exceptional image, but retains (1) and controls only $h^{2,1}$. The new stronger branch result does not resolve the uniruled target or generically non-lci base alternatives.
