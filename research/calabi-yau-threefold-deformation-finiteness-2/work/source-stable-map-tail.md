# Retaining a tail node by its ordinary Hilbert image

Date: 2026-10-28. Status: new actual-sector node-order and support bounds, awaiting independent review. This note compares the actual nodal family with stable maps or hyperplane-marked curves through a common semistable refinement. It does not assume that the rational source Hilbert map extends across its nonflat locus. Earlier notes remain unchanged.

## Result and retained setting

Retain the actual common-point ideal-kernel equivalence, the bounded parameter pairs \((Y,H)\), and the proper flat nodal original family

\[
e:\mathcal Z\longrightarrow Y,\qquad
p:\mathcal Z\longrightarrow X.
\tag{T1}
\]

Its connected reduced fibers \(C_y\subset X\) are smooth in general. The ordinary source open is \(U=X\setminus\Sigma\), with \(\dim\Sigma\le1\). The Hilbert map identifies \(U\) with an open in a bounded projective Hilbert target \(Z\), giving a rational map

\[
\varphi:X\dashrightarrow Z.
\tag{T2}
\]

The ordinary transposed curve degree is \(d=H\gamma\le K\), and its polynomial is \(dn-b\), with \(1\le b\le49\). The [actual original-genus theorem](source-marked-presentation.md) gives \(2\le g(C_y)\le G\).

**Node-retention theorem.** Let \(R\subset Y\) be an integral curve in a bounded embedded family, along which a specified original node is fixed. Suppose that, for general \(y\in R\), each irreducible component supplying either branch of that node meets \(U\). Then the node's generic symbolic normal smoothing order is uniformly bounded.

The two branches may belong to the same component. Their Hilbert limits at the node need not agree. The proof permits inserted bubbles, collisions of unrelated markings, and a finite ramified base extension. It controls the full old node thickness, not just one piece of a subdivided path.

**Smooth proper-residual theorem.** Let the full noncommon divisorial support \(S\subset Y\) be smooth and integral, and assume that its residual lci curve \(C\) has no component in \(S\), allowing \(C=\varnothing\). Then the support divisors and their actual transformed point objects are bounded in the original parameter frame for every \(1\le b\le49\).

This includes the previously unresolved horizontal zero-Hessian contact and fully fixed zero-charge tangent systems. A precise normal extension below requires Cartierness only for multiply occurring fixed primes not already controlled by a whole contained Cartier residual curve. Arbitrary nonnormal active supports and general contained or mixed residual schemes remain outside the theorem.

The finite-type stable-map presentation and valuation bound are proved in [source-stable-map-presentation.md](source-stable-map-presentation.md). The exact branch and kernel arguments are in [source-tail-hilbert-limit.md](source-tail-hilbert-limit.md). This note supplies the common-refinement comparison and combines the results.

## The total generic map degree is bounded

Let \(\mathscr W\subset Z\times Y\) be the bounded universal incidence from the ordinary source Hilbert map, and polarize \(Z\) by its fixed Hilbert embedding \(A_Z\). For general \(y\), the smooth original \(C_y\) is the normalization of the integral evaluation fiber \(\mathscr W_y\). It therefore has a canonical map

\[
f_y:C_y\longrightarrow Z,
\qquad
\deg f_y^*A_Z=A_Z[\mathscr W_y].
\tag{T3}
\]

Flattening the bounded projective evaluation families gives finitely many fiber Hilbert polynomials. Thus

\[
1\le\deg f_y^*A_Z\le D
\tag{T4}
\]

for a uniform \(D\). This is the total map degree. No degree of a discarded exceptional component has been omitted.

Normalizing and spreading these generic evaluation fibers gives finite-type generic families of stable maps to the bounded \(Z\)'s. The resulting rational classifying maps from \(Y\) have bounded graph closures. A chosen resolution of those coarse graphs is bounded, as is a common resolution with \(\operatorname{Bl}_RY\) for bounded \(R\).

This is a graph construction over the already bounded \(Y\). It does not bound, or assume the existence of a morphism resolving, the unknown graph of \(X\dashrightarrow Z\).

## The stable-map valuation input

The [presentation theorem](source-stable-map-presentation.md#a-uniform-valuation-bound-at-a-bounded-curve) proves one uniform constant \(B_{\mathrm{map}}\) with the following meaning. Let \(v_R\) be the valuation of the generic exceptional divisor of \(\operatorname{Bl}_RY\). Take a stable-map limit of the generic map (T3) over this DVR after a finite extension with ramification index \(e\). If \(\tau_j\) are the node parameters of its domain, then

\[
\boxed{\frac1e\sum_j\operatorname{ord}(\tau_j)
\le B_{\mathrm{map}}.}
\tag{T5}
\]

The argument pulls the total domain-node line from the prestable-curve stack to the finite-type stable-map stack. A fixed power descends to coarse moduli. Its section pulls back to a bounded effective divisor on the bounded coarse-graph resolution and the bounded common resolution with \(\operatorname{Bl}_RY\). Its coefficient along the divisor representing \(v_R\) is uniformly bounded. Properness supplies the stack-valued DVR limit, and the ramification factor cancels exactly in (T5).

There is no assumption that the stable-map coarse map extends over \(Y\), or that a global universal family exists on the coarse graph. Nor is the node locus of the possibly singular stable-map stack asserted to be Cartier: the proof uses the line with its pulled-back section.

## A common semistable refinement preserves the whole node path

Pull the actual original family to the valuation DVR. Its generic curve is the same smooth curve underlying the generic stable map. After a further finite extension, there is a common semistable model dominating both the actual nodal model and the stable-map domain. A precise reference is [Amini–Baker–Brugallé–Rabinoff, Proposition 5.21][common], applied to the identity of the generic curve. The refinement is used for comparison only; no bound on its number of components is assumed.

At the specified original node, the local equation is

\[
uv=\pi^k\cdot\text{unit},
\tag{T6}
\]

where \(k=v_R(\Delta)\) is the required symbolic order. A ramification of index \(e\) changes the thickness to \(ek\). In the common semistable refinement, this edge is subdivided into a path of total length \(ek\). This follows either from the metric-graph description of semistable models or by repeatedly using the local plumbing rule: contraction of a two-pointed rational bridge multiplies the node parameters and adds their valuations.

Let \(B_1,B_2\) be the original components supplying the two branches. Suppose both meet \(U\). At the generic point of each component, the actual map \(\varphi\circ p\) is defined and nonconstant, because \(\varphi|_U\) is an open immersion and \(B_i\subset X\) is a curve. On the common refinement, the map to \(Z\) from the stable-map domain agrees with \(\varphi\circ p\) on this dense open: the maps agree on the generic fiber and the target is separated. Therefore the strict transforms of \(B_1,B_2\) have positive map degree.

Neither can be contracted in map stabilization. The full path over (T6) lies between these retained branches. It cannot disappear as a rational tail. Contracting intermediate degree-zero bridges only adds their thicknesses, while positive-degree inserted bubbles remain in the stable-map domain. Hence

\[
ek\le\sum_j\operatorname{ord}(\tau_j).
\tag{T7}
\]

If the branches lie on the same irreducible component, use its two distinct local branches as the path endpoints; contraction gives a self-node rather than deleting the loop. The same inequality holds.

Equations (T5) and (T7) prove \(k\le B_{\mathrm{map}}\). Further ramified extensions scale both sides by the same factor and do not weaken the bound. This proves the node-retention theorem.

The proof does not descend a map through the original node. If its two branch limits in \(Z\) differ, the stable-map limit must contain connecting components. Their presence is compatible with (T7); it is not an identification of the two limits.

## Two hyperplanes give an equivalent pointed construction

There is a variant that does not require a map on any special nodal domain. Choose two general hyperplanes of the fixed Hilbert embedding of \(Z\). On a generic smooth \(C_y\), their pullbacks give an unordered reduced marking divisor of degree

\[
n=2\deg f_y^*A_Z\le2D.
\tag{T8}
\]

The hyperplanes vary in a finite-type parameter space. On a dense open of \(Y\), the marks are distinct, lie in the ordinary locus, and define a finite-presentation map to the quotient of \(\overline{\mathcal M}_{g,n}\) by the permutation group. Only finitely many \((g,n)\) occur. Its coarse moduli is proper and projective, and a fixed power of the pointed boundary line descends. The same bounded-graph and \(\operatorname{Bl}_RY\) argument used for (T5) bounds the total normalized node thickness in the pointed stable limit.

At the generic fiber over the selected \(R\), each branch component meeting \(U\) has a nonconstant map from its normalization to \(Z\). Choose the two hyperplanes so that each meets that component at a smooth ordinary point, the two chosen points are distinct, and neither is a node or an indeterminacy point. These are open conditions on the hyperplanes, imposed on finitely many components. They can be satisfied simultaneously.

Near such a point the actual family is smooth, \(\varphi\circ p\) is defined, and the hyperplane intersection is transverse. Its point is therefore the specialization of one of the generic marks, after a residue-field extension if needed. Thus the two branch components each carry two distinct smooth marks in the limit. A rational component through the specified node then has at least three special points and is retained by pointed stabilization.

The remaining marks may collide or approach nodes. A finite ordering cover and pointed stable reduction can insert bubbles, but the two selected marks stay at their distinct smooth points. The common-refinement path argument again retains the entire thickness (T6). No uniform degree of the ordering extension is needed, because the valuation is normalized as in (T5).

This construction makes the role of the two hyperplanes explicit: they protect every adjacent component with a nonconstant ordinary Hilbert image. They do not mark a component wholly inside \(\Sigma\) by assumption. That alternative is handled by the actual tangent argument next.

## A source component inside the nonflat locus gives a square bound

Now let \(S\) be the full smooth integral noncommon support, and let \(C\) meet it properly. For a nonzero actual tangent section, write

\[
A=M+F,\qquad
\lambda=K_S+A\text{ nef},\qquad
\lambda|_A=\omega_A,
\qquad HA+HC=d.
\tag{T9}
\]

Every reduced fixed component \(R\) is outside the residual curve and parametrizes original nodes at the specified source point \(x\). The node Hessian gives \(\lambda R=0\).

For a coefficient-one fixed component, smooth surface adjunction gives

\[
(A-R)R=2-2p_a(R),\qquad p_a(R)\le1.
\tag{T10}
\]

The curve \(R\) is Cartier on the smooth \(S\), so it is lci in \(Y\), even when it is singular of arithmetic genus one. Let \(D_R=C\cap R\), \(\delta=\deg D_R\), and normalize \(R\) when measuring line degrees.

Suppose the quadratic parameter jet is zero. After removing the full fixed factor and the common zero divisor, the divided tangent covector has a generated quotient line \(J\). Its restriction to the source node plane has zero divisor \(E\) satisfying

\[
E\le\nu^*D_R.
\tag{T11}
\]

This remains valid for singular \(R\). The [companion calculation](source-tail-hilbert-limit.md) works in
\(\operatorname{gr}_{(h,t)}\mathcal O_Y=\mathcal O_R[H,T]\)
for the regular sequence defining the lci curve, rather than treating a singular curve equation as a smooth parameter. Normalization is used only to saturate the line map and measure (T11).

Assume one of the original node-branch components is generically contained in \(\Sigma\). The locus \(\Sigma\) has only finitely many irreducible curve components and finitely many local branches at \(x\). Thus on a dense open of the parameter curve this source branch is fixed, with a constant tangent line.

The [nonflat-arc specialization lemma](source-residual-integrability.md#a-branch-in-the-nonflat-locus-annihilates-the-tangent-system) puts its tangent in \(\ker V\). Its hypotheses are important: the full special support is integral and has multiplicity one. Closing the generic divisorial fiber over the source-arc DVR then gives exactly \(S\), so differentiating the common Cartier factor annihilates the actual tangent determinant.

Consequently this constant source line is the kernel isotropic branch of the divided tangent map, not its complementary branch. The complementary branch is \(J(-E)\). Taking determinants of the source node plane gives

\[
AR-\delta=\deg J-\deg E.
\]

Since \(J\) is generated and (T11) holds,

\[
\boxed{AR=\deg J+\delta-\deg E\ge0.}
\tag{T12}
\]

For a horizontal rational curve in a free pencil, \(J=\mathcal O_R(M)\) and this is the earlier bound \(R^2\ge MR-2\). Formula (T12) also handles the fully fixed case \(M=0\), where \(J\) is trivial. It does not require every ordinary transposed curve to be integral.

## Closure of the smooth proper-residual support

If the full tangent system is zero, the support is already covered by the passive-support theorem. Otherwise choose the actual Cartier \(A\) in (T9). The complete-system surface-image case has \(H^2S\le K^2\); outside it, the residual extension calculation gives

\[
0\le SC\le K+2.
\tag{T13}
\]

Take a coefficient-one reduced fixed \(R\). If its quadratic symbolic jet is nonzero, its order is two. If that jet is zero and one original branch lies generically in \(\Sigma\), (T12) gives \(AR\ge0\). In the remaining case both original branches meet \(U\), so the node-retention theorem bounds its first nonzero symbolic order by \(B_{\mathrm{map}}\).

The fixed-order symbolic-jet theorem therefore gives one uniform \(a\ge0\) such that every coefficient-one fixed component satisfies

\[
AR\ge-aHR.
\tag{T14}
\]

This applies equally to a smooth rational component, a smooth elliptic component, or a singular arithmetic-genus-one component. The proof uses the lci graded calculation for (T12) and the symbolic-jet sheaf for the retained-node alternative.

The remaining fixed components have coefficient \(n_R\ge2\). Smooth surface adjunction, \(\lambda R=0\), the curve genus bound, and the projective intersection bound give the retained aggregate estimate

\[
\sum_{n_R\ge2}n_R^2(-R^2)_+
\le2K(K-3)_+.
\tag{T15}
\]

No bigness of \(\lambda\) or connectedness of \(A\) is needed. Since the moving part has no fixed curve, \(AM\ge0\). For \(n_R\ge2\), the remaining effective divisor \(A-n_RR\) has nonnegative intersection with \(R\), so \(n_R AR\ge n_R^2R^2\). Combining (T14)–(T15),

\[
\boxed{A^2\ge-2K(K-3)_+-aK.}
\tag{T16}
\]

This includes \(M=0\) and \(b_A=0\); no free moving pencil is required at this final step. Finally,

\[
S\gamma=2b_A-A^2+SC,
\qquad S+3H\text{ nef},
\qquad b_A\le b.
\]

The all-genus nef-functional estimate yields, outside the already bounded complete-system case,

\[
\boxed{H^2S\le18K^2
\bigl(3K+2b+K+2+2K(K-3)_++aK\bigr).}
\tag{T17}
\]

The full support-degree criterion bounds the residual schemes, torsion lines, and actual point objects. This proves the smooth proper-residual theorem.

## A normal extension with controlled multiple fixed primes

The same argument gives two exact extensions to normal integral full support. Assume \(V\ne0\), and write the actual Cartier tangent divisor as \(A=F+M\). Either of the following is sufficient for boundedness.

* The residual curve meets \(S\) properly, and every reduced fixed prime of coefficient at least two is Cartier on \(S\).
* The whole residual scheme \(C\subset S\) is an effective Cartier divisor, and every reduced fixed prime outside \(C\) of coefficient at least two is Cartier on \(S\).

Coefficient-one fixed primes need not be Cartier on the normal surface. Here is the additional argument needed for them.

For \(R\not\subset C\), the actual curve adjunction \(\omega_A=\lambda|_A\) and the node condition \(\lambda R=0\) give the [degree-two conductor reduction](source-nonzero-pencil.md#the-coefficient-one-conductor-has-degree-two). If \(R\) meets the rest of \(A\), it is a smooth rational curve. Its support-equation conormal defect is a divisor \(B_R\) of degree at most two. The exact zero-Hessian estimate is

\[
E\le D_R+B_R.
\tag{T18}
\]

If an original branch component lies in \(\Sigma\), its constant tangent is again the kernel isotropic line. The source-arc specialization uses only integrality and multiplicity one of \(S\), so it remains valid here. Taking determinants as in (T12) gives

\[
AR=\deg J+\deg D_R-\deg E\ge-\deg B_R\ge-2.
\tag{T19}
\]

If \(R\) is instead isolated in \(A\), it equals the Cartier divisor \(A\) in a neighborhood of its support. It is therefore Cartier on \(S\), and the regular-sequence graded argument giving (T12) applies, even if this arithmetic-genus-one curve is singular. In all other cases, either the quadratic jet is nonzero or both branch components meet \(U\); the symbolic-jet estimate and node-retention theorem give (T14). Enlarging \(a\) to at least two controls every coefficient-one fixed prime.

For a multiply occurring fixed prime assumed Cartier on the Gorenstein \(S\), Cartier adjunction is legitimate. The same component identity and genus estimate used for (T15) hold. Intersections with the remaining effective divisor are bounded by the [normal-surface degree inequality](source-contained-cartier.md#a-degree-bound-for-curve-intersection-on-a-normal-surface). Thus (T15) still holds for these primes.

Finally, the moving Weil divisor has \(M^2\ge0\): two general moving members have no common component and have nonnegative Mumford numerical intersection. Likewise \(FM\ge0\), so \(AM\ge0\). This avoids assuming that \(M\) is Cartier or using an integer lower bound for its positive square.

In the proper-residual case this proves (T16)–(T17) unchanged. In the whole-contained-Cartier case, the [bounded residual conormal data](source-pencil-residual.md#the-contained-residual-conormal-data-are-bounded) already bound \(AR\) on every reduced component \(R\subset C\), regardless of its multiplicity in \(F\). Apply the preceding argument only to fixed primes outside \(C\), and use \(SC\le K^2/16\) in the final support estimate. This proves the second extension.

In particular, smooth full support with a whole schematically contained Cartier residual curve is now bounded without a separate hypothesis on its fixed part or its higher discriminant order. Merely having the residual support set inside \(S\) does not imply this Cartier scheme-containment condition; nilpotent transverse structure is not discarded.

## Scope of the advance

The stable-map and pointed constructions retain an actual tail node whenever both adjacent components have a nonconstant ordinary Hilbert image. They do so through a common semistable refinement, not by assuming agreement of its branch limits or a morphism on the original nodal fiber. Boundedness concerns the generic classifying graph over \(Y\), not the unknown exceptional graph of \(X\dashrightarrow Z\).

For smooth integral proper-residual support, the only obstruction to that retention would be a branch component inside \(\Sigma\). Actual source-arc tangency then supplies (T12), so the dichotomy closes the remaining coefficient-one case. The earlier warning about merely general ordinary integrality is preserved throughout.

The remaining normal-support issue includes multiply occurring non-Cartier fixed primes outside the controlled contained residual curve. Nonnormal or reducible active supports, and arbitrary contained or mixed residual schemes, still need compatible intersection and normal-data arguments. The retained ideal-kernel existence problem and unrestricted Calabi–Yau deformation finiteness are not resolved here.

[common]: https://www.math.ens.psl.eu/~amini/Publications/hmmcI.pdf
