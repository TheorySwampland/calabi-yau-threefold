# Nef attainment under a very general deformation

Date: 2026-10-25. Status: a proposed equality for the attained part of the movable cone, including irrational boundary classes. It rules out a deformation shortcut to the outstanding attainment problem. The new deduction awaits independent mathematical review; unrestricted deformation finiteness remains unresolved.

Continuation: [selection from a nef reduction](general-nef-reduction-selection.md) gives a rational nef Chern-zero class on the same smooth threefold once an irrational numerical-dimension-one Chern-zero class is attained and has nef dimension at most two. Nef dimension three remains the residual case. This selection theorem does not establish attainment of the original movable ray.

## Result

Let \(Y\) be a smooth strict projective Calabi–Yau threefold. Identify divisor classes on a sufficiently very general deformation \(Y^{\mathrm{gen}}\) with those on \(Y\) by parallel transport in a Kuranishi neighborhood. For any smooth projective threefold \(V\) in this setup, put

\[
\operatorname{Att}(V)
=\bigcup_{f:V\dashrightarrow Z}f^*\operatorname{Nef}(Z),
\tag{1}
\]

where the union runs over smooth projective marked small modifications. These are actual finite birational modifications. The union in (1) is not replaced by its closure.

**Theorem.** In the common marked divisor space,

\[
\boxed{
\operatorname{Att}(Y)
=\overline{\operatorname{Mov}}(Y)
\cap\operatorname{Att}(Y^{\mathrm{gen}}).
}
\tag{2}
\]

No finite-birational-group, Chern, wall-energy, rational-rank, or effectivity hypothesis is imposed. In particular, a closed movable irrational class which has no nef model on \(Y\) cannot acquire one merely by passing to a very general smooth deformation, even if the proposed nef model is a small modification appearing only after deformation.

The proof has two ingredients beyond the fixed-model cone comparison. A finite Coxeter inversion set folds a whole short segment toward one prescribed generic ample chamber while fixing its boundary point. A big movable relative program then realizes the folded chamber by actual flops of the central fiber.

This is an obstruction to a method of proving attainment, not a proof that every closed movable class is attained. The [single irrational radical ray](general-movable-lift-attainment.md) remains an open attainment case.

## Fixed-model comparison

Use the big and small Wilson root sets \(\Delta_Y^{\mathrm{big}}\) and \(\Delta_Y^{\mathrm{sm}}\), their closed fundamental chambers \(\overline{\mathcal C}^{\mathrm{big}}\) and \(\overline{\mathcal C}^{\mathrm{sm}}\), and the big Wilson group \(W_Y^{\mathrm{big}}\). A simple reflection has the form

\[
s_E(x)=x+(x\ell_E)E,
\qquad E\ell_E=-2.
\tag{3}
\]

The comparison in [Lutz, version 3, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS3) is

\[
\begin{aligned}
\operatorname{Nef}(Y)
&=\overline{\mathcal C}^{\mathrm{sm}}
\cap\operatorname{Nef}(Y^{\mathrm{gen}}),\\
\overline{\operatorname{Mov}}(Y)
&=\overline{\mathcal C}^{\mathrm{big}}
\cap\overline{\operatorname{Mov}}(Y^{\mathrm{gen}}).
\end{aligned}
\tag{4}
\]

Since \(\Delta_Y^{\mathrm{sm}}\subset\Delta_Y^{\mathrm{big}}\), these identities immediately give

\[
\boxed{
\operatorname{Nef}(Y^{\mathrm{gen}})
\cap\overline{\operatorname{Mov}}(Y)
=\operatorname{Nef}(Y).
}
\tag{5}
\]

Geometrically, a movable class has nonnegative degree on a curve which sweeps out a prime divisor. The extra inequalities defining the special nef cone are precisely of that kind. Thus deformation of one fixed marked model cannot remove an obstruction to nefness of a class already movable there.

Equation (5) alone does not handle a new generic small modification. That is the purpose of the next two steps.

## A finite folding lemma

Write \(V=N^1(Y)_{\mathbb R}\), \(W=W_Y^{\mathrm{big}}\), and \(C=\overline{\mathcal C}^{\mathrm{big}}\).

**Lemma.** Suppose \(d\in C\), and suppose \(a\in V\) has a finite Wilson translate in \(C\): there is \(w\in W\) with \(wa\in C\). Then there are \(\epsilon>0\) and \(v\in W\) such that

\[
vd=d,
\qquad
v(d+ta)\in C\quad(0<t<\epsilon).
\tag{6}
\]

The number of reflections needed for \(v\) is at most the Coxeter length of the chosen \(w\).

Here is a proof retaining the possibility of infinitely many dependent geometric roots. Introduce a free real vector space with basis \(e_E\), one for each simple Wilson root, and map it to \(V^*\) by

\[
e_E\longmapsto\ell_E.
\tag{7}
\]

Its reflection action is

\[
s_E(e_F)=e_F+(E\ell_F)e_E.
\tag{8}
\]

The associated generalized Cartan entries are \(a_{EF}=-E\ell_F\). They are integral, have diagonal entry two and nonpositive off-diagonal entries, and give the Wilson Coxeter matrix. The only odd finite edge has order three and entries \((-1,-1)\), so there is no odd asymmetry.

For this formal root representation, positive real roots are nonnegative finite combinations of the \(e_E\), and a simple reflection permutes the positive roots other than its own simple root. Every finite word \(w\) has a finite inversion set

\[
N(w)=\{r>0:wr<0\},
\qquad |N(w)|=\ell(w).
\tag{9}
\]

The precise finite-rank facts are [Donnelly, Proposition 2.1, Lemma 3.8, and Corollaries 3.7 and 3.10](https://arxiv.org/html/0707.3310v3). They apply to any finite principal submatrix here. For the possibly infinite root set, every word and root expression uses finitely many indices. Let \(J\) be the finite support of a word for \(w\). Its inversion set in the subsystem on \(J\) already has \(\ell(w)\) elements. In any larger finite principal subsystem its inversion set contains these elements and still has exactly \(\ell(w)\) elements, since length is unchanged in a standard parabolic subgroup. Thus enlarging the finite subsystem adds no inversion. Every candidate root is contained in one such finite subsystem, proving (9) globally. The map (7) is equivariant. Images of positive roots are nonzero because an ample class pairs positively with every simple ruling class. Linear dependence of the geometric roots therefore causes no sign ambiguity.

For a divisor class \(x\), write \(r(x)\) for evaluation of the image of a formal root. Set

\[
I(a)=\{r>0:r(a)<0\}.
\]

If \(r\in I(a)\), then \((wr)(wa)=r(a)<0\). Since \(wa\in C\), the root \(wr\) must be negative. Thus \(I(a)\subset N(w)\) is finite. Also \(r(d)\ge0\) for every positive root. Choose \(\epsilon>0\) smaller than all the finitely many positive ratios

\[
\frac{r(d)}{-r(a)}
\qquad
\bigl(r\in I(a),\ r(d)>0\bigr).
\tag{10}
\]

If this set is empty, choose any positive \(\epsilon\). For every \(0<t<\epsilon\), the negative positive-root set of \(x_t=d+ta\) is now the same finite set

\[
I(x_t)=J:=\{r\in I(a):r(d)=0\}.
\tag{11}
\]

If \(x_t\notin C\), choose a simple root \(e_E\in I(x_t)\). It vanishes on \(d\), so \(s_Ed=d\). The root permutation rule gives

\[
I(s_Ex_t)=s_E\bigl(I(x_t)\setminus\{e_E\}\bigr).
\tag{12}
\]

This decreases the finite cardinality by one. Every root in the new negative set still vanishes on \(d\), since the reflection fixes \(d\). Repeat. The choices can be made from the same sets (11)–(12) for all sufficiently small \(t\), so one finite word \(v\) works throughout the segment. After at most \(|I(a)|\le\ell(w)\) steps there is no negative simple root, which is exactly (6).

The fixed class \(a\) is essential. This argument is not an assertion that arbitrary irrational boundary folding terminates. Its finite budget comes from one prescribed class in the Tits cone.

## A generic chamber meeting the original movable cone

Let \(\mathcal A\) be the marked ample cone of a smooth small modification of a very general fiber. Suppose

\[
\mathcal A\cap\overline{\operatorname{Mov}}(Y)\ne\varnothing.
\tag{13}
\]

Then there is an actual smooth small modification \(Y\dashrightarrow Y'\) whose generic ample cone, in the same marking, is \(\mathcal A\).

To prove this, first choose a rational class \(q\) in the intersection and in the interior of the original movable cone. Such a choice is possible: starting at any point of (13), move slightly toward an ample class of \(Y\); the generic ample cone is open, and rational points are dense in the resulting open intersection. The class \(q\) is big on both fibers. The equality of the relevant big cones on the closed movable intersection is [Lutz, Lemma 3.3(5)](https://arxiv.org/html/2410.05949v3#S3.SS1).

Run the finite relative \(q\)-program used in [Lutz, the proof of Theorem 4.15(2)](https://arxiv.org/html/2410.05949v3#S4.SS4), stopping when \(q\) is relatively nef and before its final corrective map back to the original central model. That construction distinguishes steps which induce actual central flops from steps whose central restriction is an isomorphism and whose cohomological action is a Wilson reflection.

In this program the latter kind cannot occur. Before the first such step, all central operations are small modifications, so the current transform of \(q\) remains movable. A reflected step would require \(q\ell_E<0\) on a ruling class covering a divisor, contradicting movability. Induction therefore shows that every step is an actual central flop. The final central fiber \(Y'\) is smooth, and the divisor marking is the ordinary strict-transform marking of \(Y\dashrightarrow Y'\).

On a sufficiently very general fiber, the \(q\)-nef model is the prescribed smooth target of \(\mathcal A\). Indeed, small modifications preserve the section ring of \(q\), and \(q\) is ample on that target. The resulting semiample morphism from the final smooth fiber to the prescribed target is small. A projective small birational morphism to a \(\mathbb Q\)-factorial target is an isomorphism. Consequently

\[
\operatorname{Amp}((Y')^{\mathrm{gen}})=\mathcal A.
\tag{14}
\]

This uses one rational big class in one chamber. It makes no compactness or local-finiteness assertion at its nonbig boundary.

## Proof of attainment descent

Take

\[
d\in\overline{\operatorname{Mov}}(Y)
\cap\operatorname{Att}(Y^{\mathrm{gen}}).
\]

Choose a smooth marked generic target \(Z^{\mathrm{gen}}\) on which \(d\) is nef, and an ample class \(a\) on that target. Regard both classes in \(V\). Then

\[
d+ta\in\operatorname{Amp}(Z^{\mathrm{gen}})
\qquad(t>0).
\tag{15}
\]

The class \(a\) is generic big movable, so the big-cone folding theorem [Lutz, Theorem 4.15(2)](https://arxiv.org/html/2410.05949v3#S4.SS4) supplies a finite \(w\) with \(wa\in C\). Also \(d\in C\) by (4). Apply the finite folding lemma to obtain \(v\) as in (6).

The geometric action [Lutz, Proposition 5.9](https://arxiv.org/html/2410.05949v3#S5.SS3) realizes \(v\) by a small modification between very general fibers, covering an automorphism of the Kuranishi base. Consequently

\[
\mathcal A'=v\operatorname{Amp}(Z^{\mathrm{gen}})
\tag{16}
\]

is again the marked ample cone of a smooth generic target. Reparametrize by that base automorphism; the central fiber is still \(Y\). No assertion that \(v\) is a birational selfmap of the original fixed fiber is needed.

For \(0<t<\epsilon\), the class \(v(d+ta)\) belongs to \(C\), and remains generic big movable under the Wilson action. Equation (4) places it in \(\overline{\operatorname{Mov}}(Y)\). Thus \(\mathcal A'\) meets the original movable cone. The preceding chamber realization gives an actual smooth small modification \(Y'\) satisfying (14) with \(\mathcal A'\) in place of \(\mathcal A\).

Since \(vd=d\), equations (15)–(16) imply \(d\in\operatorname{Nef}((Y')^{\mathrm{gen}})\). Its ordinary transform on \(Y'\) is still closed movable. Apply (5) on \(Y'\) to conclude that \(d\) is nef there. This proves the reverse inclusion in (2).

For the forward inclusion, deform a finite actual smooth flop sequence and its final model. A nef real class stays nef on a sufficiently very general fiber: use the relative Hilbert schemes of curves and specialization, taking the complement of the countably many exceptional loci. The class is movable on the original fiber because it is the transform of a nef class. This proves the other inclusion and completes the theorem.

All generic fibers here are taken after the finitely many required constructions and reparametrizations. One may spread the chosen target and its rational ample class before applying the relative program, as in the existing [reverse-extension argument](rank-two-closure.md#reverse-extension-from-a-general-model). No simultaneous finite list of all generic models is assumed.

## Consequence for the radical ray and nodal selection

Apply (2) to the nonattained movable class in the [finite-energy single-ray theorem](general-movable-lift-attainment.md). Deforming a smooth marked source and allowing a finite generic flop sequence cannot turn this same class into a nef endpoint. If that construction succeeded, the proof above would already return an actual nef model of the original source. Thus a deformation argument must supply additional geometry; disappearance of special walls alone cannot resolve the residual.

There is also a separate numerical restriction on using the [normalized Grassmannian nodal selector](general-nodal-grassmann-selection.md). Suppose a nonzero class \(\beta\) on a projective threefold \(T\) is nef and retains the established contact

\[
\operatorname{vol}_T(\beta+tA)=o(t)
\tag{17}
\]

for an ample class \(A\). Since \(\beta+tA\) is ample and \(\beta\) is nonbig,

\[
\operatorname{vol}_T(\beta+tA)
=3t\beta^2A+3t^2\beta A^2+t^3A^3.
\tag{18}
\]

Hence \(\beta^2A=0\). Nefness then gives numerical dimension one for a nonzero \(\beta\). In particular, on any sufficiently ample surface section \(S\),

\[
(\beta|_S)^2=0,
\tag{19}
\]

so the restriction is not ample. The current nodal selector requires numerical dimension two and an ample surface restriction. It therefore does not apply directly to an endpoint preserving the zero first volume slope of this radical ray. A positive-slope zero-Chern contact is a different possible input to that selector.

The theorem is local to a very general deformation and to classes already movable on the original fiber. It does not assert constancy of the attained set along arbitrary marked paths where a class leaves the movable cone. It also does not construct a terminal contraction, control singular canonical deformation, prove the initial zero-Chern-to-zero-slope implication, or prove the original finiteness proposition.
