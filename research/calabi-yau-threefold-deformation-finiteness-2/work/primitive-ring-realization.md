# Primitive ring realization

## Result

The full section ring of a smooth strict Calabi–Yau threefold admits a uniformly bounded presentation in the **original integral polarization grading**. Generators have degrees at most \(16\), and relations at most \(32\). If \(H^3\geq2\), these improve to \(12\) and \(24\). The number of generators remains equivalent, up to explicit linear bounds, to the primitive volume.

There is also a global obstruction to one proposed way of constructing increasingly complicated rings: a graded Gorenstein divisorial unprojection cannot have positive degree while its source remains the section ring of a smooth Picard-rank-one Calabi–Yau threefold. Every codimension-one graded Gorenstein quotient of that source is cut out by one homogeneous element.

These statements preserve actual smooth projective geometry and primitive polarization. They neither construct an infinite family of primitive Calabi–Yau threefolds nor bound \(d=H^3\). The [algebra note](primitive-ring-algebra.md) gives the full weighted-presentation and root-module calculation; the [projective note](primitive-ring-projective.md) identifies the precise defects left by projection and adjunction methods.

## Primitive finite presentation

Let

\[
R=R(X,H)=\bigoplus_{n\geq0}H^0(X,nH),\qquad
d=H^3,\qquad c=c_2(X)H,
\]

where \(X\) is smooth, strict and projective, and \(H\) is ample. No degree-one generation is assumed. The strict Calabi–Yau vanishings, Kodaira vanishing and duality give

\[
H^1(X,nH)=H^2(X,nH)=0
\quad(n\in\mathbb Z).
\]

Consequently \(R\) is a normal Cohen–Macaulay ring of dimension four, with \(\omega_R\simeq R\) and \(a(R)=0\).

Suppose \(mH\) is globally generated. Four general sections have no common projective zero and give a homogeneous system of parameters

\[
P=\mathbb C[s_0,s_1,s_2,s_3]\subset R,
\qquad \deg_Hs_i=m.
\]

Cohen–Macaulayness makes this a regular sequence. The Artinian quotient

\[
A=R/(s_0,s_1,s_2,s_3)
\]

is Gorenstein with socle degree \(4m\). A homogeneous basis of \(A\), lifted to \(R\), is a free \(P\)-basis. Thus the original \(H\)-grading has the exact free presentation

\[
R\simeq\bigoplus_{\lambda=1}^{m^4d}P(-b_\lambda),
\qquad0\leq b_\lambda\leq4m.
\tag{1}
\]

Indeed Riemann–Roch gives \(\operatorname{Hilb}_R(t)\sim d/(1-t)^4\), and multiplying by \((1-t^m)^4\) gives the rank \(m^4d\). The projective map \(X\to\mathbb P^3\) has degree \(m^3d\); the extra factor \(m\) in (1) is the radial cover and must not be discarded.

Writing the products of this free basis in that same basis gives defining relations of original degree at most \(8m\). These relations generate the entire algebra ideal: they reduce every expression to a \(P\)-linear combination of the basis, where linear independence is already known. This proves an algebra-presentation bound, not merely a module-presentation bound.

The base-point-freeness theorem used is recorded in Liu, [*Note on quasi-polarized canonical Calabi–Yau threefolds*, Theorem 2](https://www.numdam.org/item/10.5802/crmath.55.pdf), and in the proof of Gallego–Purnaprajna, [Part 2, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036v3). It gives the following bounds:

| Scope | Parameter degree | Free rank of the full ring | Generator degree | Relation degree |
| --- | --- | --- | --- | --- |
| Every \(d>0\) | \(4\) | \(256d\) | \(\leq16\) | \(\leq32\) |
| \(d\geq2\) | \(3\) | \(81d\) | \(\leq12\) | \(\leq24\) |

The middle Artinian coefficient is

\[
\dim A_{2m}
=h^0(2mH)-4h^0(mH)+6
=\frac{2m^3d}{3}-\frac{mc}{6}+6\geq0.
\]

It follows that

\[
c\leq64d+9,\qquad
c\leq36d+12\ \text{if }d\geq2.
\tag{2}
\]

These are upper bounds for the Chern pairing in terms of volume, not upper bounds for volume.

The parameter map \(\operatorname{Spec}R\to\mathbb A^4\) is finite flat and generically étale. Its central Artinian fiber therefore smooths to \(m^4d\) reduced points. This additional geometric property is automatic for these actual rings. It is a smoothing of a zero-dimensional fiber inside the fixed cone, not a smoothing of the cone itself.

## What remains unbounded

Let

\[
\mu(R)=\dim_{\mathbb C}R_+/(R_+)^2
\]

denote the number of minimal homogeneous algebra generators. Every degree-one section is indecomposable. Riemann–Roch and \(c\geq0\), together with the presentation above, give

\[
\frac d6\leq h^0(X,H)\leq\mu(R)\leq256d+3,
\tag{3}
\]

with upper bound \(81d+3\) when \(d\geq2\).

Thus a uniform bound on \(\mu(R)\) is equivalent to a uniform primitive-volume bound. The generator and relation degrees are already uniformly bounded; their number is the unresolved size parameter. Bounded relation degree cannot be substituted for bounded presentation size.

In particular, the hypothetical data \(d=6s,\ c=12\) survive (2) for all \(s\geq1\). No existence of a corresponding smooth threefold is inferred from this numerical observation or from an Artinian Hilbert function.

## Primitive information in a Veronese ring

Assume now \(\rho(X)=1\), with \(H\) generating the free numerical divisor lattice. Write

\[
\operatorname{Pic}(X)=\mathbb Z[H]\oplus T_0,
\qquad T_0=\operatorname{Pic}(X)_{\mathrm{tors}}.
\]

The section-ring class-group formula is

\[
\operatorname{Cl}R(X,H)
\simeq\operatorname{Pic}(X)/\mathbb Z[H]
\simeq T_0.
\tag{4}
\]

Thus \(R(X,H)\) is factorial when the Picard group is torsion free. Its punctured spectrum is the multiplicative torsor of \(H^{-1}\) over smooth \(X\), so the vertex is its only possible singular point.

For the fixed \(121\)-st Veronese \(B=R(X,121H)\), retain the rank-one reflexive maximal Cohen–Macaulay module

\[
M_1=\bigoplus_{j\in\mathbb Z}H^0(X,(121j+1)H).
\]

Then

\[
\operatorname{Cl}B\simeq\mathbb Z/121\oplus T_0,
\qquad
[M_1]\text{ has exact order }121,
\qquad M_1^{[121]}\simeq B(1).
\tag{5}
\]

The graded shift is essential. The complete residue-module collection and its multiplication recover the original primitive ring. The [algebra note](primitive-ring-algebra.md#primitive-root-in-the-fixed-veronese) derives this from Watanabe's section-ring class-group and canonical-module formulas.

This is a way to preserve the integral selector when using the convenient Veronese presentation. Forgetting the module in (5) would erase the chosen primitive class. Retaining it supplies no bound on the rank in (1).

## Divisorial unprojection obstruction

The following statement concerns actual rings, with no classification of equation formats.

**Proposition.** Let \(X\) be a smooth strict projective Calabi–Yau threefold of Picard rank one, and let \(H\) be a primitive ample line bundle. If \(I\subset R(X,H)\) is a proper homogeneous ideal of height one such that \(R/I\) is graded Gorenstein, then \(I=(s)\) for one homogeneous element of positive degree \(k\). In particular,

\[
a(R/I)=k>0.
\tag{6}
\]

**Proof.** Put \(D=\operatorname{Proj}(R/I)\). On smooth \(X\), the Cohen–Macaulay codimension-one quotient is Cartier: locally the Auslander–Buchsbaum formula gives a locally free rank-one ideal. Thus \(D\) is a nonzero effective Cartier divisor. Picard rank one makes it ample, and its numerical class is \(kH\) for a positive integer \(k\).

Write \(\omega_{R/I}\simeq(R/I)(a_D)\). Sheafification and adjunction give

\[
\mathcal O_D(a_DH)\simeq\omega_D
\simeq\mathcal O_D(D).
\]

Intersecting the difference with \(H|_D\) gives \(a_D=k\). Therefore the line bundle

\[
T=\mathcal O_X(D-kH)
\]

is numerically trivial and restricts trivially to \(D\). Since \(\operatorname{Pic}^0(X)=0\), it is torsion. The sequence

\[
0\longrightarrow T(-D)\longrightarrow T
\longrightarrow\mathcal O_D\longrightarrow0
\]

has \(H^1(X,T(-D))=0\), by Serre duality and Kodaira vanishing for the ample line bundle \(T^{-1}(D)\). Hence \(T\) has a nonzero global section. A numerically trivial line bundle with such a section is trivial, so \(D\sim kH\).

Finally \(R/I\) is Cohen–Macaulay of dimension three, so the homogeneous ideal is saturated and agrees with the section ideal of \(D\). The latter is \(sR\), where \(s\in H^0(X,kH)\) cuts out \(D\). The regular-element canonical-module formula gives (6). ∎

In graded Kustin–Miller unprojection, the new variable has degree

\[
a(R)-a(R/I).
\]

This is the grading in Papadakis–Reid, [*Kustin–Miller unprojection without complexes*, §2](https://arxiv.org/pdf/math/0011094v2). Here it is \(-k<0\). For the principal ideal, the generator of the residue homomorphism is simply \(s\mapsto1\), and the resulting operation inverts \(s\). It is not a positive-degree projective unprojection.

The same argument applies to a fixed Veronese: graded Gorensteinness forces the Cartier divisor to be an integral positive multiple of that Veronese polarization, so its defining ideal is again principal.

Consequently an iteration of positive-degree Gorenstein divisorial unprojections cannot remain inside the section rings of smooth Picard-rank-one Calabi–Yau threefolds. A construction using such operations must pass through an intermediate object outside these hypotheses, for example a singular nonfactorial threefold or a center without the required Gorenstein quotient. This does not exclude smoothing a singular intermediate model afterward, and is not a bound on the possible smooth endpoints.

## Global projective constraint

The complementary projective calculation keeps the fixed embedding \(M=121H\). Set

\[
v=M^3,\qquad C=c_2(X)M,\qquad
e=h^0(X,M)-4,\qquad h=h^{2,1}(X).
\]

The [projective note](primitive-ring-projective.md) establishes the following exact constraints:

\[
3e+2\leq v\leq6e+24,\qquad
\Delta(X,M)=v-e-1\geq2e+1.
\tag{7}
\]

A generic projection to \(\mathbb P^6\) has double-point defect

\[
2\delta=v^2-35v+7C+2-2h.
\tag{8}
\]

A projection to \(\mathbb P^7\) can be an embedding, but it loses linear normality in general, so it does not give a bounded-codimension presentation of the full section ring. The natural outer and inner double-point divisors have classes

\[
D_{\mathrm{out}}\sim(v-5)M,\qquad
D_{\mathrm{inn}}\sim(v-e-4)M.
\tag{9}
\]

Their whole classes are larger multiples, rather than new small integral selectors. Standard first and second adjunction reductions are isomorphisms because their adjoints are already ample.

Finally the globally generated twisted normal bundle yields

\[
3C-10v+1\leq h\leq10v+C+1.
\tag{10}
\]

These statements use actual projection and normal-bundle geometry. Their bounds remain relative to \(v\); none controls its absolute size. A small target projective space comes with a defect or a loss of complete linear-series information.

## Remaining realization condition

The ring problem is now more precise than bounded regularity alone. An actual primitive ring has bounded generator and relation degrees, a finite free parameter presentation with a specified socle, a smoothable Artinian fiber, a smooth punctured cone, and the class-group data (4)–(5). Positive-degree divisorial Gorenstein unprojection cannot increase its complexity while staying in the same smooth rank-one category.

The unresolved step is a uniform bound on the number of generators for this geometric class, or another argument bounding primitive \(H^3\). No such bound follows from the presentation, unprojection obstruction, or projection formulas above. No actual unbounded family, and no smaller positive integral class than the primitive selector, is constructed here.
