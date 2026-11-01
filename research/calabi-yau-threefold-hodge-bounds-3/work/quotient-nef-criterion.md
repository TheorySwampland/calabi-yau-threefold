# A finite nefness criterion for the quotient trace

Date: 2026-11-01. Eighth-batch continuation from `32a76b3`. Status: new deductions, pending independent mathematical review. The actual ambient involution remains an assumption; no unrestricted Hodge bound is claimed.

Under a normal raw first image and the smooth genus-saturated fibre hypotheses, nefness of the unmodified Cartier trace in the [corrected quotient construction](primitive-trace-geometry.md) reduces to a finite elliptic character test. Every rational fibre component passes automatically, and the exceptional normal bundles are nef by actual invariant first jets. In the single-base-point sector the elliptic test is automatic. The complete quotient system is also proved movable under raw normality, connecting this direct criterion with the separate [movable quotient repair](quotient-movable-repair.md).

## Actual data and the invariant system

Let $X$ be the smooth strict CY source, $H$ the ample integral selector, and $B_0=\operatorname{Bs}|H|$ the finite reduced complete base. Retain section atomicity

$$
h^0(H-D)\le1\qquad(0<D\text{ integral effective}).
$$

Assume an actual polarized symplectic involution $\tau$ as in [primitive-trace-geometry.md](primitive-trace-geometry.md). In particular it preserves the selected smooth elliptic witness $C$ through $p$, acts nontrivially on $C$, and $H|_C=\mathcal O_C(p)$. Choose the unique linearization for which this curve's one-dimensional section space has character $+1$.

Write

$$
R=H^0(X,H)=R^+\oplus R^-,
\qquad
\operatorname{Fix}(\tau)=\bigsqcup_iF_i.
$$

Let $\varepsilon_i$ be the fibre character of $H$ along $F_i$, and put $F_-=\bigsqcup_{\varepsilon_i=-1}F_i$. The point $p$ lies on $F_-$ with this linearization. On the blowup of all fixed curves define

$$
\pi:\widehat X\to X,\qquad
\widehat H=\pi^*H-\sum_{\varepsilon_i=-1}E_i.
\tag{1}
$$

Invariant sections vanish along $F_-$ and therefore lift to actual sections of (1).

At $p$, the involution has one positive tangent direction, along its fixed curve, and two negative normal directions. Its action on $H_p$ is negative. Reducedness of the complete base means that the full first-jet map is onto $T_p^*X\otimes H_p$. Equivariance then makes the invariant part surject onto the two normal directions. In particular $\dim R^+\ge2$.

Section atomicity consequently excludes a fixed prime from $\operatorname{Bs}(R^+)$. Its curve components are finite. Some are the negative-character fixed curves themselves; denote the other irreducible curve components by $\mathcal D$.

## The exact finite curve and bundle test

For $D\in\mathcal D$, let $\nu_D:\widetilde D\to D$ be its normalization, and define

$$
m_-(D)=
\sum_{\varepsilon_i=-1}
\operatorname{length}\!\left(
\mathcal O_{\widetilde D}/I_{F_i}\mathcal O_{\widetilde D}
\right).
\tag{2}
$$

This is total contact on the normalization. In particular it retains branch multiplicity at a singular point.

For a negative fixed curve put

$$
\mathcal G_i=N_{F_i/X}^*\otimes H|_{F_i}.
$$

**Proposition.** With the preceding hypotheses, without assuming raw normality,

$$
\boxed{
\widehat H\text{ nef}
\iff
\begin{cases}
\mathcal G_i\text{ nef for every }\varepsilon_i=-1,\\
HD\ge m_-(D)\text{ for every }D\in\mathcal D.
\end{cases}}
\tag{3}
$$

**Proof.** On a negative exceptional surface the restriction of $\widehat H$ is the tautological line bundle of $\mathcal G_i$. On a positive exceptional surface it is the nef pullback of $H|_{F_i}$. These give exactly the exceptional tests.

For a source curve outside $\operatorname{Bs}(R^+)$, choose an invariant section not vanishing identically on it. After subtracting the negative exceptional divisors, its lift is an effective divisor of class $\widehat H$ not containing the strict transform, proving nonnegative intersection. Every remaining noncentral source curve is one of the finitely many curves in $\mathcal D$, and its exact strict-transform degree is $HD-m_-(D)$. These cases exhaust the curve test. $\square$

Thus even before the normal-image reduction, the obstruction is finite in this atomic scope. The tests in (3) still require the actual contact divisors and actual bundle nefness.

## Normality supplies the exceptional normal directions

Now assume that the ordinary graph

$$
\alpha:G=\operatorname{Bl}_{B_0}X\longrightarrow X,\qquad
b:G\longrightarrow Z\subset\mathbf P(R^*)
$$

is small and birational and that the **raw projective first image $Z$ is normal**. These are explicit hypotheses, not consequences of the existence of $\tau$.

**Lemma.** Every negative fixed curve has nef $\mathcal G_i$. No semistability of $N_{F_i/X}$ is required.

**Proof.** Invariant sections give actual global first normal forms

$$
R^+\otimes\mathcal O_{F_i}
\longrightarrow N_{F_i/X}^*\otimes H|_{F_i}.
\tag{4}
$$

If $F_i$ is not contracted by the first map, smallness and normality make that map an isomorphism onto its image at the generic point of $F_i$, hence immersive there. Choose a nonzero anti-invariant section at that generic point. Ratios of invariant sections by this section are odd in the two normal directions; ratios of anti-invariant sections are even and have zero normal first derivatives. Immersivity therefore forces (4) to have generic rank two.

If $F_i$ is contracted, the complete restriction of $H$ to it has rank one. Its nonzero section has a zero because $HF_i>0$; every such zero is a complete base point. At a reduced base point on $F_i$, the full three-dimensional first-jet map is surjective. The fibre character is negative, so invariant sections supply the two normal jets and anti-invariant sections supply the tangent jet. Thus (4) has rank two there, and again has generic rank two.

A generically generated bundle on a smooth projective curve is nef: after any finite cover it remains generically generated, so every line quotient has a nonzero section and nonnegative degree. This applies to (4). $\square$

The argument for a noncontracted $F_i$ only needs raw normality at its generic image. Contracted fixed curves are handled by reduced base jets alone. In particular, outside the normal-image scope, a noncontracted negative fixed curve with deficient generic normal rank must lie over the raw nonnormal locus.

### The complete quotient system has no fixed divisor

Let $q:\widehat X\to Y$ and $A$ be the actual smooth quotient and descended Cartier divisor. There is an exact identification

$$
\boxed{H^0(Y,A)=R^+.}
\tag{4a}
$$

Indeed $H^0(\widehat X,\widehat H)=H^0(X,H I_{F_-})$, and every invariant section of $H$ already vanishes on $F_-$. Taking invariants gives (4a), including completeness.

Under raw normality the full system $|A|$ has no fixed prime. A fixed prime whose inverse image maps to a source prime would contradict atomicity and $\dim R^+\ge2$. A negative exceptional prime is not fixed because the actual first normal map (4) has generic rank two, so a lifted invariant section is not identically zero on that exceptional surface. A positive exceptional prime is not fixed because the full $H$-system is nonzero at its generic source point and all nonzero values there come from invariant sections.

These cases cover every prime on $\widehat X$, hence every prime on $Y$. Thus $A$ is an actual nonzero movable Cartier divisor, even when the elliptic sign test below prevents it from being nef. Its nonzero character also follows from $h^0(Y,A)\ge2$, since a numerically trivial line bundle on a projective variety has at most one independent section.

The [movable quotient repair](quotient-movable-repair.md) uses this complete system in a CY flop program. That program does not require bigness in advance: its nonbig nef endpoint gives a genuine fibration. Beyond raw normality, the same companion construction removes the actual fixed divisor of $|A|$ before running the program. The criterion below retains its separate purpose of deciding nefness of the original, unmodified $A$.

## Every remaining invariant-base curve is an actual first fibre

Outside the complete base, a point of $\operatorname{Bs}(R^+)$ maps to the negative projective eigenspace. Its image is fixed by the induced projective action, so

$$
\phi_H(x)=\phi_H(\tau x).
$$

If $x$ is not fixed and lies outside a nontrivial fibre, the normal small birational graph is locally an isomorphism there, which is impossible. Thus every curve in $\mathcal D$ is a component of a nontrivial first-map fibre. Such fibres are finite in number because a small birational morphism of threefolds cannot have a positive-dimensional family of positive-dimensional fibres.

The fibre containing a curve in $\mathcal D$ is $\tau$-invariant: its raw image is a fixed negative projective eigenpoint. This fact allows componentwise contact analysis without identifying distinct normalization branches of a nonnormal raw image.

## Smooth genus saturation reduces the contact test to a character

Impose the smooth genus-saturated fibre scope of [elliptic-serre-nef.md](elliptic-serre-nef.md#genus-saturation-controls-the-entire-base-fibre): every base point has a selected smooth elliptic degree-one witness, and

$$
r-9\Delta\ge2,\qquad V-\Delta>8\Delta.
\tag{5}
$$

The whole reduced first fibre is its actual source curve. Its selected elliptic components exhaust its arithmetic genus; every other component is a smooth rational curve. Intercomponent gluing is minimal. In particular two distinct components meet at most once, and any such intersection is reduced of length one.

Consider $D\in\mathcal D$.

**Paired components.** If $\tau D\ne D$, every contact with the fixed locus lies in $D\cap\tau D$. Minimal gluing leaves at most one such point. Since both components are smooth and their intersection has length one, their tangent lines are distinct. The tangent of $D$ cannot be the fixed tangent line; hence its contact with the smooth fixed curve is transverse and has length one. Therefore

$$
m_-(D)\le1\le HD.
$$

This argument retains contact multiplicity. For singular components, reduced gluing length one would not by itself imply normalization contact one.

**Invariant rational components.** Suppose $D\simeq\mathbf P^1$ is invariant and not pointwise fixed. Its involution has two fixed points, both transverse to the fixed curves of $X$. Thus $m_-(D)\le2$, which suffices when $HD\ge2$.

If $HD=1$, the unique nonzero complete restricted section has a single simple zero at a complete base point. This point is fixed by $\tau$. Since $D\subset\operatorname{Bs}(R^+)$, the section has character $-1$. Its simple zero and the tangent eigenvalue $-1$ make the fibre character at that zero positive. Only the other fixed point can contribute to $m_-(D)$, so $m_-(D)\le1$ again.

**Invariant elliptic components.** Every positive-genus component is a selected smooth elliptic degree-one curve. If its action is nontrivial, invariance of its degree-one line bundle fixes its unique zero $p_D$, so the action is inversion with four fixed points. Translation by a nonzero two-torsion point cannot preserve this degree-one line bundle.

Let $\eta_D\in\{+1,-1\}$ be the character of its one-dimensional complete section space. At $p_D$ the fibre character is $-\eta_D$, while at the other three fixed points it is $\eta_D$. All contacts are transverse. Hence

$$
\boxed{
m_-(D)=
\begin{cases}
1,&\eta_D=+1,\\
3,&\eta_D=-1.
\end{cases}}
\tag{6}
$$

The positive-character case is not in $\mathcal D$: an invariant global section restricts nontrivially. It nevertheless has corrected degree zero, as (6) confirms. The negative-character case belongs to $\mathcal D$ and has corrected degree $1-3=-2$.

A pointwise fixed component is a whole fixed curve $F_i$, not a noncentral curve in (3). Its exceptional restriction has already been proved nef. In particular a negative character on a pointwise fixed elliptic curve must not be confused with the obstruction in (6).

**Theorem.** Under the normal small-graph and smooth genus-saturation hypotheses,

$$
\boxed{
\widehat H\text{ is nef}
\iff
\text{no invariant nonpointwise elliptic fibre component has }\eta_D=-1.
}
\tag{7}
$$

Equivalently, every selected invariant elliptic witness on which $\tau$ acts by inversion must have negative fibre character on its unique complete base point. This is a finite sign test on actual components. All paired components, all rational components, and all exceptional-surface restrictions pass automatically.

## The single-base-point gate is automatic

Assume the ample single-base-point scope

$$
B_0=\{p\}\text{ reduced},\qquad r\ge11,\qquad V>9,
$$

with the supplied smooth elliptic witness $C$, the actual polarized ambient involution, and the normal small raw first image. The [single-point fibre classification](elliptic-second-threshold.md#rational-fibres-are-actual-threshold-one-curves) says that $C$ is the only elliptic fibre component and all other nontrivial fibres are smooth rational degree-one curves.

The linearization was chosen with $\eta_C=+1$. Therefore the bad list in (7) is empty, proving

$$
\boxed{\widehat H\text{ is nef in this entire stated sector}.}
\tag{8}
$$

The corrected Cartier divisor $A$ on the new smooth CY quotient is consequently nef. Its actual cube is the one in [primitive-trace-geometry.md](primitive-trace-geometry.md#the-volume-dichotomy): it is either zero, producing a genuine CY fibration, or positive and strictly less than $V/2$. In Picard rank one the exact Hodge comparison and the projective ruled contraction there apply as stated.

Thus in this sector direct global nefness is no longer an additional unproved gate. Existence of the polarized ambient involution and the normal small raw first image remain hypotheses of this direct theorem. The companion movable repair treats the original quotient operation more generally and does not identify the raw-normality assumption with an unavoidable existence condition.

## Scope beyond the theorem

For a raw nonnormal first image, a nonfixed point and its involution partner can have the same projective image on different finite normalization branches without belonging to one contracted fibre. Additional components of $\mathcal D$ can then occur. The exact finite criterion (3) remains available in the atomic scope, but the fibre character argument does not test those extra branches automatically.

Likewise noncontracted negative fixed curves over the raw nonnormal locus may lack the generic rank-two normal map in (4). Their bundle test must be retained. Contracted negative fixed curves still receive both normal directions from a reduced base point.

If selected genus-one components are singular, normalization contact can exceed the reduced gluing length, and (6) need not describe all negative contacts. If a complete base point is nonreduced, the full first-jet surjectivity used in (4) can also fail. These cases are not included in (7) or (8); their actual tests remain (2)–(3).
