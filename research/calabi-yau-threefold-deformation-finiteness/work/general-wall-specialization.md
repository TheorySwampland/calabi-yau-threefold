# Conductor and log canonical control of projective walls

Date: 2026-10-22. Status: a geometric bound on all virtual flop degrees from a log canonical member of the transported linear system, together with an exact surface interpretation of the first-twist cohomology. The new deductions remain subject to independent review. The unrestricted deformation-finiteness problem is not solved.

The class is the smooth strict projective Calabi–Yau threefolds in the input. Fix a smooth seed \(Z\), a very ample integral divisor \(H\), a smooth birational model \(X\), and a marking \(\phi:X\dashrightarrow Z\). Write \(D=\phi^*H\) for strict transform. Retain the weights \(q_j\), Chern correction \(S=\sum_jq_j\), cubic correction \(G=\sum_jq_j^3\), and finite seed budgets \(B_Q(Z,H)\) from [the cohomology calculation](general-flop-cohomology-bound.md) and [the low-degree budget](general-dual-contact.md).

The earlier complete-spectrum obstruction left the actual projective wall condition uncontrolled. This note uses an effective divisor on the chosen model and its singularities. The deformation/model-closure equivalence already proved in [the model-realization note](general-model-realization.md) is not rederived here.

## Result

**Theorem.** Suppose some effective member \(T\in|D|\) satisfies

\[
(X,cT)\ \text{is log canonical},\qquad 0<c\le1.
\]

Then every virtual weight in a \(D\)-directed flop sequence from \(X\) to \(Z\) satisfies

\[
\boxed{q_j\le Q:=\left\lfloor\frac2c\right\rfloor.}
\tag{1}
\]

Consequently,

\[
\boxed{
S\le B_Q(Z,H),\qquad
h^1(X,D)\le\frac{Q^2-1}{6}B_Q(Z,H),
}
\tag{2}
\]

\[
c_2(X)D-c_2(Z)H\le2B_Q(Z,H),
\qquad
H^3-D^3\le Q^2B_Q(Z,H).
\tag{3}
\]

In particular, a semi-log-canonical general member of \(|D|\) gives

\[
\boxed{
q_j\in\{1,2\},\qquad
S\le B_2(Z,H),\qquad
h^1(X,D)\le\frac12 B_2(Z,H).
}
\tag{4}
\]

This is an actual geometric restriction on projective flops, including contractions with several components, nonprimitive global curve classes, and higher local length. It does not assume that a finite-support enumerative ray is realizable.

The proof needs the local deformation of a flop **together with the chosen divisor**. The relevant section lifts on the relatively positive side, where vanishing applies, and then transforms across the simultaneous flop. This removes a possible section-extension gap.

A second result identifies exactly what the first cohomology measures. For corresponding general members \(S_H\in|H|\) and \(T\in|D|\), let \(\nu:T^\nu\to T\) be normalization and set

\[
\mathscr Q_T=\nu_*\mathcal O_{T^\nu}/\mathcal O_T.
\]

Then

\[
\boxed{h^1(X,D)=h^0(T,\mathscr Q_T).}
\tag{5}
\]

Thus the missing uniform first-twist bound concerns global sections of the normalization defect of a transformed hyperplane surface. The theorem gives one way to bound it while allowing nonnormality. The still-unproved global requirement is a positive lower bound on an attainable coefficient \(c\) after choosing a marking.

## Normalization defect

The birational map defined by \(|D|\) agrees with the chosen marking followed by the embedding of \(Z\). Its general member \(T\) is integral and is birational to the corresponding smooth connected surface \(S_H\). This follows from Bertini on the common isomorphism locus and the absence of fixed divisorial components.

The divisor sequence

\[
0\longrightarrow\mathcal O_X(-D)
\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_T
\longrightarrow0
\]

and \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) give

\[
H^1(T,\mathcal O_T)
\simeq H^2(X,\mathcal O_X(-D))
\simeq H^1(X,\mathcal O_X(D))^\vee.
\tag{6}
\]

The same sequence on \(Z\), with Kodaira vanishing and duality, gives \(H^1(S_H,\mathcal O_{S_H})=0\). Take a smooth resolution \(r:\widetilde T\to T^\nu\). Since \(\widetilde T\) is birational to \(S_H\), birational invariance of surface irregularity gives \(H^1(\widetilde T,\mathcal O_{\widetilde T})=0\). Normality and Leray supply an injection

\[
H^1(T^\nu,\mathcal O_{T^\nu})
\hookrightarrow H^1(\widetilde T,\mathcal O_{\widetilde T}),
\]

so the group on the left vanishes.

Both \(T\) and \(T^\nu\) are integral and projective, hence their global regular functions are exactly \(\mathbb C\). The normalization sequence

\[
0\longrightarrow\mathcal O_T
\longrightarrow\nu_*\mathcal O_{T^\nu}
\longrightarrow\mathscr Q_T
\longrightarrow0
\]

therefore gives

\[
H^0(T,\mathscr Q_T)\simeq H^1(T,\mathcal O_T).
\tag{7}
\]

Equations (6)–(7) prove (5). The argument also applies to every \(mD\), \(m>0\), using a general member of \(|mH|\).

No rational-singularity assumption on \(T^\nu\) is needed. The vanishing of its first cohomology follows from its resolution, whereas its higher direct image under that resolution may be nonzero.

## Ordinary flop

For a single Atiyah flop, the defect can be calculated geometrically. Let \(C\subset Z\) be the positive-side \((-1,-1)\)-curve, let \(C'\subset X\) be its replacement, and put \(q=HC\). A general \(S_H\) meets \(C\) transversely in \(q\) distinct points \(p_1,\ldots,p_q\).

In the common blowup of \(Z\) and \(X\), the strict transform of \(S_H\) is

\[
\widetilde T=\operatorname{Bl}_{p_1,\ldots,p_q}S_H.
\]

Its \(q\) exceptional curves \(E_i\) each map isomorphically onto \(C'\). Away from these curves the map \(\widetilde T\to T\) is an isomorphism. It is therefore proper and quasi-finite, hence finite; since \(\widetilde T\) is smooth, this is the normalization of \(T\).

Each \(E_i\) has normal bundle \(\mathcal O_{\mathbb P^1}(-1)\) in \(\widetilde T\). Filtering \(\mathscr Q_T\) by order transverse to \(C'\), the degree-\(r\) map is

\[
\operatorname{Sym}^r
\bigl(\mathcal O_{C'}(1)^{\oplus2}\bigr)
\longrightarrow
\mathcal O_{C'}(r)^{\oplus q}.
\tag{8}
\]

It evaluates binary forms at the \(q\) distinct constant tangent directions corresponding to the points \(p_i\) in
\(\mathbb P(N_{C'/X})\simeq C'\times\mathbb P^1\).
The evaluation matrix has rank \(\min(r+1,q)\). The initial equation is the product of the \(q\) distinct linear factors, so the filtration is strict: the associated graded normalization map has precisely that equation as kernel. Hence

\[
\boxed{
\operatorname{gr}_r\mathscr Q_T
\simeq
\mathcal O_{C'}(r)^{\oplus(q-r-1)}
\quad(0\le r\le q-2),
}
\tag{9}
\]

with no higher graded terms.

All the displayed line bundles have vanishing \(H^1\). Consequently

\[
h^0(T,\mathscr Q_T)
=\sum_{r=0}^{q-2}(r+1)(q-r-1)
=\frac{q^3-q}{6}.
\tag{10}
\]

For \(q=1\), the normalization map is an isomorphism and \(T\) is smooth. For \(q=2\), its two branches are identified along \(C'\), with \(\mathscr Q_T\simeq\mathcal O_{C'}\), so \(h^1(X,D)=1\).

The common blowup is also a log resolution of \((X,T)\): its strict transform is smooth and meets the exceptional divisor transversely in the disjoint \(E_i\). The multiplicity of \(T\) along \(C'\) is \(q\), while blowing up a smooth curve in a smooth threefold has discrepancy one. It follows that

\[
\operatorname{lct}(X,T)=\min\left\{1,\frac2q\right\}.
\tag{11}
\]

This gives the coefficient in (1) a direct geometric meaning: it limits the number of branches and their transverse vanishing order.

## Local pair specialization

We prove the step of the theorem that controls an arbitrary smooth flop. Consider

\[
X_-\xrightarrow{f_-}W\xleftarrow{f_+}X_+
\]

with \(T_-\) effective Cartier, \(T_+\) its strict transform, and \(L_\pm=\mathcal O_{X_\pm}(T_\pm)\). Assume \(L_-\) is relatively anti-ample, \(L_+\) is relatively ample, and \((X_-,cT_-)\) is log canonical.

Work in a sufficiently small algebraic or analytic neighborhood of one contracted point. The local flop has a simultaneous deformation in which the exceptional locus becomes a disjoint union of ordinary \((-1,-1)\)-curves, and every central Picard class extends to the total space. Precise inputs are [Nabijou–Wemyss, Lemma 2.9, equation (2.H), and Appendix A](https://www.maths.gla.ac.uk/~mwemyss/GVGW171123.pdf). The simultaneous flop and divisor calculation also appear in [Wilson, §2, pp. 4–5](https://arxiv.org/pdf/alg-geom/9707008). These are local holomorphic or algebraic families; no global deformation of the compact threefold is asserted.

Start on the positive side and extend \(L_+\) to \(\mathcal L_+\) on its total space. After shrinking the neighborhood, relative ampleness persists. Relative Kawamata–Viehweg vanishing gives

\[
R^1(f_+)_*L_+=0.
\tag{12}
\]

This lifts the **chosen** central section defining \(T_+\), not only an unspecified effective divisor of the same class. To see the base-change step explicitly, let \(t\) be the deformation parameter and \(F_+\) the contraction of total spaces. The sequence

\[
0\longrightarrow\mathcal L_+
\xrightarrow{\ t\ }\mathcal L_+
\longrightarrow L_+
\longrightarrow0
\]

makes multiplication by \(t\) surjective on \(R^1(F_+)_*\mathcal L_+\), using (12). Coherence and Nakayama make that sheaf zero near the central contracted point. The resulting map

\[
(F_+)_*\mathcal L_+
\longrightarrow (f_+)_*L_+
\]

is surjective there. Thus the central section lifts locally on the contraction base. Flatness over that base is not required.

The total flop is small, and both total source spaces are smooth after shrinking. Transport the lifted section across their common codimension-one locus. The corresponding line bundle extends over the negative total space, and the section extends regularly by normality. Its restriction to the central fibre equals the original section defining \(T_-\): they agree away from the exceptional curves, and a section of a line bundle is determined on that dense open set. The resulting divisor \(\mathcal T_-\) is Cartier and flat over \(t\), since its central restriction is a nonzero Cartier divisor.

By [Kawakita's inversion-of-adjunction theorem](https://arxiv.org/pdf/math/0511254), log canonicity of \((X_-,cT_-)\) gives log canonicity of

\[
(\mathcal X_-,X_{-,0}+c\mathcal T_-)
\]

near the central fibre. Restricting to a general fibre gives \((X_{-,t},cT_{-,t})\) log canonical near its exceptional curves. The exceptional locus is proper over the parameter after taking a good local representative, so these curves remain in the neighborhood where this conclusion applies.

Let \(C_t\) be any exceptional \((-1,-1)\)-curve in such a general fibre, and write

\[
L_{-,t}C_t=-q,\qquad q>0.
\]

For its ideal \(I\), one has

\[
(I^r/I^{r+1})\otimes L_{-,t}
\simeq
\mathcal O_{\mathbb P^1}(r-q)^{\oplus(r+1)}.
\tag{13}
\]

These bundles have no sections for \(r<q\). Starting with restriction to \(C_t\) and applying (13) successively, every section of \(L_{-,t}\) vanishes to order at least \(q\) along \(C_t\). If \(b=\operatorname{mult}_{C_t}(T_{-,t})\), then \(b\ge q\).

Blow up \(C_t\). Log canonicity bounds the discrepancy of its exceptional divisor:

\[
1-cb\ge-1.
\]

Therefore

\[
\boxed{cq\le cb\le2.}
\tag{14}
\]

The degrees of these deformed ordinary curves are exactly the virtual weights of the original contraction, with their local multiplicities. The Picard identification in (2.H) preserves these degrees even if a local curve class maps to a nonprimitive class in the global lattice. Thus (14) controls every weight, not only a shortest curve on the extremal ray.

## Global geometric bound

Start with the effective member \(T\) in the theorem and run a \(D\)-directed sequence to \(Z\). Each step is also a negative flip for the pair \((X,cT)\), since \(K_X=0\) and \(c>0\). Log discrepancies do not decrease under these flips, so all transformed pairs remain log canonical.

At every step, the local pair argument applies. It gives (1) for every virtual contribution. The preceding seed estimate then supplies

\[
S=\sum_jq_j\le B_Q(Z,H).
\]

Also

\[
G=\sum_jq_j^3\le Q^2\sum_jq_j=Q^2S,
\]

and the established identity \(6h^1(X,D)=G-S\) gives (2)–(3).

For a reduced Cartier surface \(T\) in a smooth threefold, semi-log-canonicity of \(T\) is equivalent to log canonicity of \((X,T)\) by inversion of adjunction: on the normalization the different is the conductor boundary. Taking \(c=1\) proves (4).

As a consequence, suppose polarized seeds range over a bounded family and every required smooth birational model admits a marking and an effective member with the same positive coefficient \(c\). The budgets \(B_Q\) are uniform on that seed family, so (2)–(3) give the previously required cohomology and Chern-height bounds. The [movable boundedness bridge](general-polarization-reduction.md#boundedness-bridge) then gives finitely many deformation classes. For a fixed seed, the [fixed-orbit criterion](general-polarization-reduction.md#exact-criterion-for-one-birational-orbit) gives finitely many ordinary isomorphism classes.

This implication applies equally when the seed's birational automorphism group is finite. The singularity bound concerns an actual member of a global transported linear system; it is not an inference from an intrinsic contraction algebra or a numerical ray spectrum.

## Normality and first-order base behaviour

Equation (5) gives the simpler sufficient condition

\[
\text{general }T\in|D|\text{ normal}
\quad\Longrightarrow\quad
h^1(X,D)=0.
\tag{15}
\]

The exact flop formula then forces every virtual weight to be one, and the unit budget bounds \(S\le B_1(Z,H)\).

There is a weak Bertini hypothesis that ensures this condition. Let \(\mathfrak b(|D|)\) be the base ideal. If, at the generic point \(\eta_C\) of every base curve \(C\),

\[
\mathfrak b(|D|)_{\eta_C}
\not\subset\mathfrak m_{\eta_C}^{\,2},
\tag{16}
\]

then some section has a nonzero linear term there. A general section has that property simultaneously for the finitely many base curves, making \(T\) regular at their generic points. Bertini gives regularity off the base locus. The hypersurface \(T\) is Cohen–Macaulay, so regularity in codimension one implies normality. Thus (16) yields (15) and the unit bound.

For the doubled system, normality exactly detects nefness:

\[
\boxed{
\text{general }T_2\in|2D|\text{ normal}
\quad\Longleftrightarrow\quad
D\text{ nef}.
}
\tag{17}
\]

The forward implication combines (5) for \(2D\) with the established criterion \(h^1(X,2D)=0\Rightarrow D\) nef. Conversely, a nef \(D\) defines its ample model \(Z\). The resulting birational morphism from smooth \(X\) to smooth \(Z\) is crepant, hence cannot contract a divisor; a nontrivial small morphism to the factorial target \(Z\) is also impossible. It is therefore an isomorphism, \(D\) is very ample, and Bertini applies.

Condition (16) and normality are useful sufficient tests. They are too strong to be available for every prescribed seed polarization after re-marking, as the next example shows.

## A finite-group minimization obstruction

Use the already established [16-curve example](flop-volume.md). Its seed

\[
Z\subset\mathbb P^1\times\mathbb P^4
\]

has nef cone \(\operatorname{Cone}(h,H_2)\), where \(h\) defines the K3 fibration and \(H_2\) contracts the sixteen ordinary curves. Its full smooth birational orbit has exactly two nonisomorphic models \(Z\) and \(X\). Put

\[
A=h+H_2.
\]

It is very ample, \(A^3=17\), and every one of the sixteen exceptional curves has \(A\)-degree one.

Every birational selfmap of \(Z\) must preserve its nef chamber: the only other marked chamber represents \(X\), which is not isomorphic to \(Z\). Such a selfmap is therefore regular. It fixes both primitive nef generators, because their cubes are respectively zero and five, and hence fixes \(A\). The polarized automorphism group is finite, since \(H^0(Z,T_Z)=0\). Thus this is an actual finite-\(\operatorname{Bir}\) example.

Every marking \(X\dashrightarrow Z\) differs from the given flop by such a selfmap of \(Z\), so every marking transports the same line bundle \(A\). For the prescribed very ample seed polarization \(mA\), the sixteen weights are all \(m\). Consequently

\[
\boxed{
\min_{\phi:X\dashrightarrow Z}
h^1(X,\phi^*(mA))
=16\,\frac{m^3-m}{6}.
}
\tag{18}
\]

For \(m=2\), this minimum is sixteen; no marking has a normal general transformed member. Its sixteen double curves are nevertheless semi-log-canonical, so the bound (4) allows precisely this kind of nonzero conductor defect.

For \(m\ge3\), every member has multiplicity at least \(m\) along each replacement curve, and a general member has the ordinary \(m\)-branch geometry above. Thus the best achievable general-member threshold is

\[
\boxed{
\sup_{\phi:X\dashrightarrow Z}
\operatorname{lct}(X,T_{\phi,m})
=\min\left\{1,\frac2m\right\}.
}
\tag{19}
\]

In particular, even finite \(\operatorname{Bir}\) does not guarantee a semi-log-canonical transformed member for an arbitrary prescribed very ample polarization. A coefficient smaller than one is genuinely necessary.

The seed volume is \(17m^3\), so letting \(m\) grow is not a counterexample to a threshold bound over bounded polarized seeds. The example instead separates the viable requirement of a uniform positive coefficient from the false requirement that normality, or coefficient one, always be attainable.

## Remaining gap

The surface normalization formula makes the first-twist cohomology concrete. The local pair-specialization lemma gives a genuine upper bound on every virtual degree whenever an actual transported member is log canonical with coefficient \(c>0\). It therefore bounds conductor sections and the Chern correction through the existing finite-degree budget.

What remains is to select markings with a coefficient bounded away from zero over the required smooth models of bounded seeds. No argument here obtains that selection from finiteness of \(\operatorname{Bir}\), the fixed section ring, or bounded seed data alone. The ordinary-flop computation explains the failure of a naive Bertini argument: the general transformed surface may have many branches identified along a base curve, and its threshold falls as their number grows.

The exact next geometric target is thus a uniform positive log canonical coefficient for some effective transported hyperplane member after re-marking. Establishing it would close the high-degree and first-twist gap for bounded seeds. It would still not supply bounded seeds for the nonfibered rank-one sector of the unrestricted problem.
