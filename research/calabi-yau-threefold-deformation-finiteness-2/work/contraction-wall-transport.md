# Contraction support and marked cubic transport

Date: 2026-10-28. Status: a rank-two supporting-volume theorem and a finite marked-chart criterion, with complete arguments at the stated scope; awaiting independent review.

## Result

Fix finitely many integral cubic types for smooth strict projective Calabi–Yau threefolds of Picard rank two. The members admitting any divisorial contraction have a uniformly bounded integral nef-big cube. The other nef boundary is unrestricted. In particular, a curve-divisorial wall with nonzero exceptional cube is now allowed, including a globally nonnormal exceptional prime or a singular image curve.

The new argument is arithmetic on the source lattice. A primitive curve-divisorial support \(P\) and the exceptional prime \(E\) span a sublattice of index at most two and satisfy \(P^2E=0\). The binary cubic discriminant then bounds \(P^3\). A separate calculation handles a zero discriminant; that case is not discarded.

The same argument bounds a rank-two small-wall support whenever the actual flop admits an integral pointwise wall fold from [the small-flop criterion](small-flop-chart.md). It needs only the fold's polar orthogonality and index two, not preservation of the second-Chern functional or transport of the entire adjacent nef cone.

There is also a higher-rank criterion using finitely many actual cubic polynomials in compatible markings. It permits nonisometric adjacent cubics. Its finite marking hypothesis is stronger than a finite list of integral cubic isomorphism types; the distinction cannot be removed by assuming that every flop has a linear fold.

All resulting boundedness statements use the retained implication from a uniform integral nef-big cube to algebraic boundedness and finite smooth projective deformation classes. None counts the isomorphism classes of all minimal models in a birational orbit, supplies finitely many cubic types for the unrestricted problem, or bounds arbitrary flop length.

## Binary polar index

Let \(\Lambda\) have rank two, and let \(B:\Lambda^{\otimes3}\to\mathbf Z\) be symmetric. Put \(F(v)=B(v,v,v)\). Assume that \(B_h\) is nondegenerate for at least one real \(h\), as holds for the ample cubic of a smooth projective threefold.

In an integral basis, write

\[
F(x,y)=A x^3+3B_0x^2y+3C_0xy^2+D y^3.
\]

Define the normalized discriminant

\[
\mathfrak d(F)=\frac{\operatorname{Disc}(F)}{27}
=3B_0^2C_0^2-4AC_0^3-4B_0^3D-A^2D^2+6AB_0C_0D.
\tag{1}
\]

It is integral. For every integral matrix \(M\),

\[
\mathfrak d(F\circ M)=\det(M)^6\mathfrak d(F).
\tag{2}
\]

Thus \(\mathfrak d(F)\) is unchanged by an integral basis change.

**Arithmetic lemma.** Fix \(F\) and an integer \(I>0\). Let \(P,e\in\Lambda\) satisfy

\[
P\text{ primitive},\qquad P^3>0,\qquad B(P,P,e)=0,
\qquad 1\le |\det(P,e)|\le I.
\tag{3}
\]

Then \(P^3\) is bounded by a constant depending only on \((F,I)\). More precisely, writing \(\delta=|\det(P,e)|\):

* If \(\mathfrak d(F)\ne0\), then

    \[
    \boxed{P^3\mid\delta^6\mathfrak d(F),\qquad
    P^3\le I^6|\mathfrak d(F)|.}
    \tag{4}
    \]

* If \(\mathfrak d(F)=0\), write

    \[
    F=a\,u^2v,
    \qquad a\in\mathbf Z\setminus\{0\},
    \qquad u,v\in\Lambda^*\text{ primitive and independent},
    \qquad k=\det(u,v)\ne0.
    \tag{5}
    \]

    Then

    \[
    \boxed{3\mid k\delta,\qquad
    P^3\le\frac{4I^3}{27}|ak^3|.}
    \tag{6}
    \]

    In fact only finitely many literal classes \(P\) satisfy (3) in this case.

**Proof when the discriminant is nonzero.** In the ordered pair \((P,e)\), the vanishing in (3) gives

\[
F(xP+ye)=p x^3+3qxy^2+r y^3,
\qquad p=P^3>0,\quad q=Pe^2,\quad r=e^3.
\tag{7}
\]

Equations (1)–(2) give the exact identity

\[
\delta^6\mathfrak d(F)=-p(4q^3+pr^2).
\tag{8}
\]

Its right side is an integer multiple of \(p\), and its left side is nonzero. This proves (4). No sign or bound for \(e^3\) is used.

**Proof when the discriminant is zero.** A rational binary cubic with a repeated factor has a rational repeated linear factor: an irreducible factor of degree at least two cannot occur twice in degree three. A triple linear factor would make every \(B_h\) have rank at most one, contrary to the assumption. Thus (5) holds; primitive integral factors and Gauss's lemma make \(a\) an integer.

Set

\[
p_0=u(P),\quad q_0=v(P),\quad a_0=u(e),\quad b_0=v(e),
\quad \varepsilon=\det(P,e)\in\mathbf Z\setminus\{0\}.
\]

Since \(F(P)>0\), both \(p_0\) and \(q_0\) are nonzero. Polar orthogonality and the determinant identity give

\[
2q_0a_0+p_0b_0=0,
\qquad p_0b_0-q_0a_0=k\varepsilon.
\]

Solving these two equations yields

\[
\boxed{3q_0a_0=-k\varepsilon,
\qquad 3p_0b_0=2k\varepsilon.}
\tag{9}
\]

In particular \(a_0,b_0\ne0\), \(3\mid k\delta\), and

\[
|q_0|\le\frac{|k|\delta}{3},\qquad
|p_0|\le\frac{2|k|\delta}{3}.
\tag{10}
\]

Multiplication proves (6). For each of the finitely many choices \(0<|\varepsilon|\le I\), (9) also restricts \(p_0,q_0\) to divisors of two fixed nonzero integers. Their finite possibilities determine \(P\), since \(u,v\) are independent. This proves the last assertion. \(\square\)

The quantity \(|ak^3|\) in (6) is independent of the integral basis and of the sign choices for the primitive factors. For the index-two applications below, a degenerate cubic with \(3\nmid k\) cannot support such a polar pair at all.

There is an intrinsic formulation of the index. For primitive \(P\) with \(P^3>0\), let

\[
g(P)=\gcd\{B(P,P,D):D\in\Lambda\}.
\]

The kernel of the nonzero integral covector \(B(P,P,-)\) has a primitive generator \(e_0\), and direct calculation in an integral basis gives

\[
\boxed{\iota_F(P):=|\det(P,e_0)|=\frac{P^3}{g(P)}.}
\tag{11}
\]

Every \(e\) in (3) is an integral multiple of \(e_0\). Thus the arithmetic lemma can equivalently assume \(\iota_F(P)\le I\). Over finitely many fixed binary cubics, a uniform bound on this polar index is equivalent to a bound on \(P^3\): the lemma gives one direction, and \(g(P)\ge1\) gives the other. This numerical reformulation does not itself bound the index on arbitrary small walls.

## The actual type-III index

Let \(f:X\to Z\) be a primitive projective divisorial contraction from a smooth strict CY threefold, with exceptional prime \(E\) mapping to an integral curve. Put

\[
W=f^*N^1(Z)_{\mathbf R}=\ker\ell,
\]

where \(\ell\in\Lambda^*\) is primitive and positive on the contracted curve ray. The retained [divisorial-lattice calculation](contraction-divisorial-lattice.md#type-iii-identity-and-the-ruling-index) gives

\[
B(E,W,W)=0,\qquad -\ell(E)=\delta\in\{1,2\}.
\tag{12}
\]

For clarity, the second assertion uses only a generic transverse surface, not a global normal-conic hypothesis. Choose a general very ample surface on \(Z\). Its pullback is smooth by Bertini and gives a crepant surface resolution at general intersection points with \(f(E)\), hence a Du Val minimal resolution. Over a suitable dense open subset of the image curve, the exceptional fiber has the connected ADE dual graph. The fiber of the integral surface \(E\) is generically reduced in characteristic zero, so its components enter \(E\)'s transverse restriction with multiplicity one. The irreducibility of \(E\) makes these components a single transitive monodromy orbit. A finite connected vertex-transitive tree has one or two vertices. Thus the generic graph is \(A_1\) or \(A_2\).

The restriction of \(E\) to the transverse resolution is the reduced sum of these exceptional curves. Its degree on a component \(C\) is therefore

\[
E\cdot C=-2\quad(A_1),\qquad E\cdot C=-1\quad(A_2).
\tag{13}
\]

The generic \(A_2\) possibility with an irreducible but locally reducible \(E\) is explicitly recorded in [Wilson's 1993 erratum, first page](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0114/00000237?_format=xml). The generic ruling degrees are also retained in the pinned [type-III conductor analysis, §The generic conic and the Stein base](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/type-iii-conductor.md). The generic argument permits singularities elsewhere on the image curve and nonnormality of \(E\); it does not restore an unrestricted bound for \(c_2(X)E\).

Because \(C\) is an actual integral curve, its functional on the Cartier lattice is \(m\ell\) for an integer \(m\ge1\). Equation (13) gives \(m\delta\in\{1,2\}\), proving (12). No primitivity of the curve class is assumed.

Now suppose \(\rho(X)=2\), and let \(P\) be the primitive positive generator of the supporting ray. It is integral nef and big. Since \(\ker\ell\cap\Lambda=\mathbf ZP\),

\[
|\det(P,E)|=|\ell(E)|=\delta\le2,
\qquad P^2E=0.
\tag{14}
\]

The arithmetic lemma gives

\[
\boxed{
\eta(X)\le P^3\le
\begin{cases}
64|\mathfrak d(F_X)|,&\mathfrak d(F_X)\ne0,\\[2mm]
\dfrac{32}{27}|ak^3|,&F_X=a u^2v.
\end{cases}}
\tag{15}
\]

This is a source selector. It requires neither a bound on the target's polarization nor a transfer back from a singular model. A line bundle representing the primitive numerical class \(P\) is already nef and big on \(X\). Its descent to \(Z\), although available from the retained exact descent lemma, is unnecessary for (15).

## Rank-two consequence

**Theorem.** Let \(\mathcal A\) be a collection of strict smooth projective CY threefolds of Picard rank two with finitely many integral cubic types. The subcollection of members having a nontrivial divisorial contraction is algebraically bounded and has finitely many of the specified smooth projective deformation classes.

**Proof.** For a primitive type-III contraction, (15) bounds \(\eta\) using only its cubic type. No restriction on its other nef boundary is imposed.

For type II, the retained [point-wall calculation](contraction-divisorial-lattice.md#type-ii-contraction) identifies the supporting line with \(\operatorname{rad}B_E\), where \(B_E\) has rank one and \(E^3\ne0\). A fixed binary cubic has at most two such exceptional directions, hence finitely many supporting lines and primitive positive supporting cubes. These give a uniform \(\eta\) bound as well.

Any nontrivial birational contraction from a rank-two source to a projective threefold has relative Picard number one, so the divisorial alternatives just considered exhaust the statement. A finite union of the bounds gives a uniform integral nef-big cube. The retained bounded-volume theorem and finite smooth stratification give the conclusion. \(\square\)

The bounded-volume input is [Martinelli–Schreieder–Tasin, Corollary 10](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/BddPairs.pdf), in the form already used in [the bounded-source argument](conifold-source-selector.md#consequence-for-bounded-source-selectors). The conclusion is about bounded families and deformation classes. No numerical discriminant calculation by itself counts all minimal models or their isomorphism classes.

**Corollary.** A rank-two collection with finitely many integral cubic types and no projective small contraction is bounded.

**Proof.** Members with a divisorial contraction are handled by the theorem. For the remaining members there are no birational contractions. The retained [contraction-free cubic selector](finite-action-position.md#cubic-only-selector-without-birational-contraction) supplies the bound, independently of any nonbig nef boundary. \(\square\)

This corollary removes the zero-exceptional-cube restriction from the earlier rank-two divisorial sector. More generally, the theorem already bounds a member with one divisorial wall even if its other wall is small. Within a fixed finite list of binary cubics, the untreated members therefore have a small wall and no divisorial contraction, unless another selector is available.

## An integral small-wall fold

Let a rank-two member have a primitive small contraction with support \(\mathbf R_{\ge0}P\) and primitive contracted-ray functional \(\ell\). In the natural divisor marking across its flop, write

\[
F^+=F-T\ell^3,\qquad T>0.
\]

The exact criterion in [the small-flop note](small-flop-chart.md#proof-of-the-wall-fold-criterion) says that an integral cubic isomorphism fixing \(\ker\ell\) pointwise and swapping its sides must have

\[
r(D)=D-\ell(D)e,
\qquad \ell(e)=2,\qquad B(e,\ker\ell,\ker\ell)=0,
\qquad e^3=4T.
\tag{16}
\]

In particular

\[
|\det(P,e)|=2,\qquad P^2e=0.
\tag{17}
\]

Thus the same bound (15) applies to the source. The relation \(e^3=4T\), the Chern condition, and compatibility with other walls are not needed for this deduction. It is enough to have the actual polar partner (17).

Consequently finitely many binary cubic types also bound every member having at least one small wall with such an integral fold. The generic \((2,4)\) hypersurface gives an actual instance. The retained 16-node flop has no real cubic isomorphism, and a single globally primitive ordinary curve violates the necessary even-weight condition. These examples and their precise scopes are in [the small-flop note](small-flop-chart.md); no automatic fold is asserted.

After combining the divisorial, contraction-free and folded-small sectors, the remaining rank-two wall problem is concrete: members with no divisorial contraction and with all available small walls lacking a controlled polar partner. For a primitive small support, a bound on \(\iota_F(P)\) in (11) would suffice. Neither the local flop multiplicity nor a finite list of unmarked adjacent cubic types has been shown to give that bound.

## Finite marked cubic criterion

The following independent criterion works in arbitrary rank and does not require a small-wall fold.

Fix a lattice \(\Lambda\) and a finite set of literal integral cubics

\[
\mathcal F=\{F_1,\ldots,F_s\}.
\]

For each \(i\), let \(\mathscr P_i\) be the positive nondegenerate Hodge-index domain of \(F_i\), as defined in [the cubic-domain argument](contraction-cubic-induction.md#cubic-domain). Put

\[
\mathscr D_i=
\{\ker\ell:F_j-F_i=a\ell^3\ne0\text{ for some }j\},
\tag{18}
\]

where proportional linear forms define the same hyperplane. This is a finite rational hyperplane set. Define

\[
\Gamma_i=
\{g\in\operatorname{GL}(\Lambda):F_i\circ g=F_i,
\ \{F_j\circ g:1\le j\le s\}=\mathcal F\}.
\tag{19}
\]

The group \(\Gamma_i\) preserves both \(\mathscr P_i\) and \(\mathscr D_i\).

**Theorem.** Suppose every member of a collection admits a marking to some \((\Lambda,F_i)\), and each elementary big nef facet on that member satisfies at least one of the following:

* It is point-divisorial.
* Its supporting hyperplane belongs to \(\mathscr D_i\).
* Its supporting hyperplane is fixed pointwise by an integral reflection in \(\Gamma_i\).

Then the collection has a uniform integral ample-cube bound, and hence is algebraically bounded with finitely many smooth projective deformation classes.

**Proof.** The semialgebraic set

\[
\mathscr P_i\setminus\bigcup_{H\in\mathscr D_i}H
\tag{20}
\]

has finitely many connected components \(U\). In each \(U\), take the full arrangement of mirrors of reflections in \(\Gamma_i\) that meet \(U\). The positive-form argument in [the preceding reflection theorem](contraction-cubic-induction.md#cubic-domain) makes \(\Gamma_i\) act properly on \(\mathscr P_i\), so these mirrors are locally finite. A reflection whose mirror meets \(U\) fixes a point of \(U\) and preserves (20), hence preserves \(U\). Conjugation preserves the mirror arrangement. The same finite-path crossing argument as in [the reflection chamber lemma](contraction-cubic-induction.md#reflection-chamber-lemma) therefore acts transitively on its chambers in \(U\).

An actual ample cone contains a point avoiding the finite hyperplanes and the locally finite mirror set. Its mirror chamber \(\Omega\) is wholly inside that ample cone. Indeed, a boundary point in \(\Omega\) would be nef and big. Local rational polyhedrality supplies an elementary facet through it. A point-divisorial facet is outside the nondegenerate domain; the other two permitted types lie in the removed hyperplane or mirror set, a contradiction.

For each of the finitely many components \(U\), choose an integral point in one reference mirror chamber, by clearing denominators in a rational point. Chamber transitivity transports it into \(\Omega\) by an element of \(\Gamma_i\), preserving its \(F_i\)-cube. The maximum of the finitely many chosen cubes is the asserted bound. \(\square\)

If there are no walls of the third type, the theorem is simply finite semialgebraic chamber sampling. If \(\mathcal F\) has one element, it reduces to the previous integral-reflection criterion. With several cubics, requiring a zero-cube reflection to preserve the entire finite set in (19) is an explicit compatibility condition; preservation of its source cubic alone is insufficient for this proof.

An actual adjacent small flop supplies the second wall type whenever its cubic in the natural strict-transform marking is one of the \(F_j\), since \(F_i-F_j=T\ell^3\). The two cubics need not be linearly isomorphic. A verified nonzero-cube type-III family return can also supply such a witness: the identity

\[
F_i\circ r_E-F_i=-2E^3
\left(\frac{\ell}{\ell(E)}\right)^3
\tag{21}
\]

identifies its wall as soon as that actual returned tensor belongs to the finite marked list. The normal-conic positive-genus family-return sector and its exact deformation-class conclusion are recorded in [type-III deformation transport](type-iii-deformation-transport.md). That geometric return is not claimed for every type-III contraction.

The main unresolved requirement in this higher-rank criterion is the finite compatible marked list itself. Choosing a fresh integral basis separately on each flop model does not produce it. Even actual finite flop orbits can have nonisomorphic adjacent cubics, so cubic-isometry chart transitions cannot replace this requirement without additional geometry.

## Boundary and provenance

The generic ruling input and index-two identity are retained from [the divisorial contraction note](contraction-divisorial-lattice.md). The new rank-two contribution is (8) together with the degenerate calculation (9), and the resulting source-volume theorem for every divisorial wall. The discriminant change-of-basis formula also appears in the predecessor's [formal rank-two fan](../../calabi-yau-threefold-deformation-finiteness/work/formal-rank-two-fan.md); there it distinguishes formal cubic types rather than bounding an actual divisorial support. Equations (1), (2) and (8) were checked by exact symbolic expansion with `uv` and SymPy; this numerical check is not an independent audit of the geometric input.

The small-flop algebra, parity obstruction and actual examples are delegated in [the small-flop note](small-flop-chart.md). The nonzero-cube normal-conic family compensation, preservation of \(\eta\) through an actual returning family, and conditional moment obstruction are delegated in [type-III deformation transport](type-iii-deformation-transport.md). Neither note supplies a uniform finite marked atlas for arbitrary models.

The predecessor's [Chern budget](../../calabi-yau-threefold-deformation-finiteness/work/general-polarization-reduction.md) already bounds directed flop loss by \(S\le G\le S^3\) and relates it to \(h^1(2D)\). Those formulas are not new here and are not used to infer a universal flop-length bound. The present rank-two selector bypasses that budget by finding a bounded nef-big class on the original source.

Finite cubic types remain an input. The binary argument uses the bounded index of a rank-two polar pair and does not directly extend to arbitrary higher rank. The marked-chart theorem retains its finite marking and wall-compatibility hypotheses. Thus the unrestricted deformation-finiteness question remains open.
