# Residue vanishing and movable-lift rigidity

Date: 2026-10-25.

Status: a new finite-intersection argument eliminating irrational movable-lift differences for the stated infinite wall tails. The deductions await independent mathematical review. Arbitrary residue contact, general reducible flop centers, and unrestricted deformation finiteness remain unresolved.

## Result

Use the actual divergent-wall setup of [the face reduction](general-divergent-face-reduction.md). Thus \(X\) is a smooth strict projective Calabi–Yau threefold with finite \(\operatorname{Bir}(X)\), \(0\ne D\in\overline{\operatorname{Mov}}(X)\) is nonbig, and its second mixed negative-wall moment diverges. Assume

\[
\mu(D)=0.
\tag{1}
\]

Let \(F\) be the exposed pseudoeffective face in the finite-energy hyperplane \(\mathcal E_D\), and let \(E_1,\ldots,E_k\) be all its actual prime divisors. They are the exact exceptional support of the finite crepant reduction \(X\dashrightarrow T\). Put

\[
E=E_1+\cdots+E_k,
\qquad
G=F\cap\overline{\operatorname{Mov}}(X),
\qquad
S=\operatorname{span}_{\mathbb R}G,
\qquad
K=\operatorname{span}_{\mathbb R}\{E_i\}.
\tag{2}
\]

For a reduced divisor \(B\) on any smooth model, use the intrinsic residue cycle

\[
Z_B=\left[
(\Omega^1+\mathcal O\,df/f)^{**}/(\Omega^1+\mathcal O\,df/f)
\right]_2.
\tag{3}
\]

Choose the actual directed wall history selected by \(D+tH\), with \(H\) integral ample and the wall parameters decreasing to zero. Suppose that, after a finite prefix, the following conditions hold at every step.

* The flop has one smooth exceptional \(\mathbb P^1\), denoted \(C\), on the source and one smooth exceptional \(\mathbb P^1\), denoted \(C^+\), on the target; both threefolds are smooth. Their normal bundles have one of the types
    \[
    \mathcal O(-1)\oplus\mathcal O(-1),\quad
    \mathcal O\oplus\mathcal O(-2),\quad
    \mathcal O(1)\oplus\mathcal O(-3).
    \tag{4}
    \]
* For the current transform of \(E\), write
    \[
    Z_E=z_- [C]+Z_E^{\mathrm{rem}}.
    \]
    The center avoids the other residue components:
    \[
    \operatorname{Supp}Z_E^{\mathrm{rem}}\cap C=\varnothing.
    \tag{5}
    \]

This includes a tail of ordinary Atiyah flops satisfying the existing noncentral-residue avoidance condition. The normal types in (4) are the standard types for a smooth irreducible flopping curve; they are stated explicitly to delimit the extension beyond ordinary flops. No assertion about arbitrary reducible centers is made.

Then every sufficiently late center has

\[
\boxed{(E_1C,\ldots,E_kC)\in\{-3,-2,\ldots,3\}^{k}.}
\tag{6}
\]

Consequently, every real class \(V\in S\cap K\) vanishes on all sufficiently late actual wall curves. If \(D\) has full rational rank, this forces

\[
\boxed{S\cap K=\{0\}.}
\tag{7}
\]

Thus, for arbitrary \(k\), every class of the target face \(F_T\) has a unique movable lift, and that lift is linear on \(\operatorname{span}F_T\). The exact initial-slope transport from [reduced-face geometry](general-reduced-face-geometry.md#transfer-of-the-initial-slope) now applies without the one-prime restriction. If the initial slope is zero, the target class has volume \(o(t)\) but divergent volume divided by \(t^2\), and is not nef on any projective \(\mathbb Q\)-factorial small modification.

No initial simple-normal-crossings hypothesis and no sign condition on an initial weighted logarithmic surface defect are imposed. The zero residue limit below replaces the finite-endpoint argument used in the earlier compensation theorem. The continuing restriction is (5), together with the specified flop geometry and full rational rank for (7).

## The residue degree tends to zero

For generic \(t>0\), let \(Y_t\) be the selected smooth model and let \(L_t=(D+tH)_{Y_t}\) be ample. The divergent-face theorem gives

\[
Q_t(E,E)=L_tE_{Y_t}^{,2}\longrightarrow0,
\qquad
R_t(E)=\frac{(L_t^2E_{Y_t})^2}{L_t^3}\longrightarrow0.
\tag{8}
\]

The first limit uses (1): all of \(F\), hence every \(E_i\), lies in \(\operatorname{rad}Q_{\mathcal E}\). The second is the transverse complete-intersection estimate and does not require a zero initial volume slope. The Chern boundary formula gives

\[
C_t=c_2(Y_t)L_t\longrightarrow\mu(D)=0.
\tag{9}
\]

The [refined logarithmic discriminant inequality, (LC5)](general-log-discriminant-compensation.md#result) retains the effective residue cycle. Applied on each changing model, it yields

\[
\boxed{
0\le L_tZ_{E_{Y_t}}
\le C_t+\frac23Q_t(E,E)+\frac13R_t(E)
\longrightarrow0.
}
\tag{10}
\]

This is a statement about the actual residue cycles of the transformed divisor. No boundedness or convergence of those cycles is being assumed.

## A newly created residue curve cannot persist

Start after the finite prefix in the hypothesis. At a directed flop, the transformed divisor satisfies

\[
DC<0,\qquad D^+C^+>0.
\tag{11}
\]

The pole sheaves agree away from the exceptional curves. Under (5), the noncentral old residue components are disjoint from the center and are preserved in its complement. Thus the only possible newly appearing residue component is \(C^+\).

Suppose it occurs with positive coefficient. At a later step whose center is different from that curve, condition (5) forces the center to be disjoint from it. Such a flop preserves the curve, its residue coefficient, and its degrees against the common classes \(D\) and \(H\). A later center cannot equal this curve, since its \(D\)-degree is positive and every directed center has negative \(D\)-degree. Therefore the curve would persist forever, with a fixed positive \(D\)-degree \(\delta\).

On all sufficiently late selected nef models it would contribute at least

\[
z\bigl(\delta+tH\Gamma\bigr)\longrightarrow z\delta>0
\tag{12}
\]

to \(L_tZ_{E_{Y_t}}\), contradicting (10). Hence no tail step creates a residue component:

\[
z_+=0\quad\text{at every step after the chosen prefix}.
\tag{13}
\]

There are only finitely many residue components at the start of this tail. A step whose center is one of them removes it by (13); all other old components are preserved and disjoint from that center. Consequently only finitely many tail centers can themselves be residue components. After discarding those finitely many steps,

\[
z_-=z_+=0.
\tag{14}
\]

The generic multiplicity estimate [in (CR12)](general-central-residue-compensation.md#a-generic-multiplicity-bound) is independent of the ordinary-flop calculation. For a reduced divisor of generic multiplicity \(r\ge2\) along a smooth curve, it gives

\[
z_\Gamma\ge
\left\lceil\frac{2r^2-r-4}{3}\right\rceil>0.
\tag{15}
\]

Thus (14) forces the total generic multiplicities of \(E\) along both \(C\) and \(C^+\) to be at most one. Every individual prime \(E_i\) has generic multiplicity at most one there as well.

## A finite set of intersection vectors

We record the curve-class normalization, since a primitive global curve class need not be the class of the actual exceptional curve. Over the complete local base of a simple flop, [Van den Bergh, *Three-dimensional flops and non-commutative rings*, Theorem B](https://arxiv.org/pdf/math/0207170#page=3) identifies the Picard group with \(\mathbb Z\) by degree on the reduced exceptional curve. Strict transform identifies the two Picard groups through the local divisor class group and reverses relative ampleness. Its action on these degree groups is therefore \(-1\). The explicit identification of the generating line bundles with their inverses is also given in [Section 4.3 and Lemma 4.4.1](https://arxiv.org/pdf/math/0207170#page=18). For every corresponding divisor,

\[
B^+C^+=-BC.
\tag{16}
\]

This identity concerns the actual curves, so no unproved bound on their divisibility in the global numerical lattice is used.

The normal-bundle types in (4) are recorded in [Donovan–Wemyss, *Noncommutative deformations and flops*, the introduction](https://arxiv.org/pdf/1309.0698#page=2), with the classical source there. Let \(E_i\) contain \(C\) with generic multiplicity one. Its first-order equation gives a generically nonzero bundle map

\[
N_{C/Y}\longrightarrow\mathcal O_C(E_i).
\tag{17}
\]

If \(e_i=E_iC\), the existence of a nonzero map from one of the summands in (4) implies \(e_i\ge-3\). This argument permits the map to vanish at finitely many points; it needs only the generic multiplicity-one conclusion. If \(C\not\subset E_i\), effectivity already gives \(e_i\ge0\). Apply the same argument to \(E_i^+\) and \(C^+\), whose generic multiplicity is also at most one. By (16), it gives \(-e_i\ge-3\). Hence

\[
-3\le E_iC\le3
\qquad(1\le i\le k),
\tag{18}
\]

proving (6).

For ordinary Atiyah flops, the set can be sharpened. On the common blowup, the individual multiplicities satisfy

\[
E_iC=b_i-a_i,
\qquad a_i,b_i\in\mathbb Z_{\ge0},
\qquad\sum_i a_i\le1,\quad\sum_i b_i\le1.
\tag{19}
\]

The only apparent additional vector, \(e_j-e_i\) for \(i\ne j\), would mean \(C\subset E_i\), \(C\not\subset E_j\), and \(E_jC=1\). Thus \(C\) meets a curve in \(E_i\cap E_j\). The reduced union has multiplicity at least two generically along that intersection, so it is a noncentral residue component by (15). This contradicts (5). Therefore the ordinary tail has the smaller set

\[
(E_1C,\ldots,E_kC)\in\{0,\pm e_1,\ldots,\pm e_k\}.
\tag{20}
\]

The broader finite set (6) suffices for the theorem.

## Finite moment excludes irrational cancellation

The [stronger movable-face moment](general-reduced-face-geometry.md#rational-directions-in-a-movable-lift-fiber) gives

\[
\sum_{\beta\in J_D}W_\beta h_\beta(V\beta)^2<\infty
\qquad(V\in S),
\tag{21}
\]

where \(h_\beta=H\beta\) is a positive integer. This estimate includes real linear combinations of movable face classes, and so applies to every real lift difference.

It implies square summability against the actual curves in the specified tail. To see that normalization introduces no gap, write an actual local curve class as \([C_j]=d_j\beta\). Its local cubic contribution to \(W_\beta\) is at least \(d_j^3\): the local positive integral cubic spectrum is nonempty and is supported in positive multiples of \([C_j]\). If a wall has several local contributions, they are added in \(W_\beta\). Since \(h_\beta\ge1\) and \(d_j\ge1\), (21) therefore gives

\[
\sum_j(VC_j)^2<\infty,
\qquad VC_j\longrightarrow0.
\tag{22}
\]

Now let \(V=\sum_i v_iE_i\in S\cap K\), allowing arbitrary real coefficients. By (6), every sufficiently late value \(VC_j\) belongs to the finite set

\[
\left\{\sum_i v_i n_i:
n_i\in\{-3,-2,\ldots,3\}\right\}.
\tag{23}
\]

A sequence in a finite set that tends to zero is eventually zero. Thus

\[
VC_j=0\quad\text{for every sufficiently late wall curve}.
\tag{24}
\]

This is the point where the actual residue geometry controls irrational coefficients; rational lattice discreteness alone would not give (24).

Let \(W(V)\) be the smallest rational linear subspace containing \(V\). The exceptional span \(K\) is rational, so \(W(V)\subseteq K\). Each curve pairing in (24) is rational, and therefore annihilates all of \(W(V)\). Every rational \(U\in W(V)\) consequently has finite support in the negative-wall set of \(D\).

By (1) and the divergent-face theorem, \(K\subseteq\operatorname{rad}Q_{\mathcal E}\). On a sufficiently late smooth model \(Y\), all walls with \(U\beta\ne0\) have been crossed. Hence

\[
D_YU_Y^2=Q_{\mathcal E}(U,U)=0.
\tag{25}
\]

If \(D\) has full rational rank, the rational functional \(U_Y^2\) vanishing on \(D_Y\) must vanish identically. The [exceptional-square rigidity lemma](general-reduced-face-geometry.md#exceptional-square-rigidity) then gives \(U=0\). If \(V\ne0\), its rational envelope would contain a nonzero rational vector, a contradiction. This proves (7).

## The resulting target statement

Pushforward maps \(G\) onto \(F_T\), and its numerical kernel is \(K\). Equation (7) makes its restriction to \(S\) injective. Therefore its inverse on \(\operatorname{span}F_T\) is linear and is the unique movable lift.

On a simultaneous smooth morphism model \(g:Y\to T\), this lift is

\[
U\longmapsto P_\sigma(g^*U),
\qquad
P_\sigma(g^*D_T)=D_Y.
\tag{26}
\]

The [positive-product and volume argument](general-reduced-face-geometry.md#transfer-of-the-initial-slope) now applies for arbitrary exceptional rank. Write \(\langle D_Y^2\rangle=\lambda\xi_D\). For every ample \(A_T\),

\[
\lim_{t\downarrow0}
\frac{\operatorname{vol}_T(D_T+tA_T)}t
=3\lambda\xi_T(A_T).
\tag{27}
\]

Thus source zero slope and target zero slope are equivalent under the present hypotheses. The already proved quadratic-ratio divergence needs no uniqueness assumption. If \(\lambda=0\), it combines with (27) to give, for every big \(A_T\),

\[
\operatorname{vol}_T(D_T+tA_T)=o(t),
\qquad
\frac{\operatorname{vol}_T(D_T+tA_T)}{t^2}\longrightarrow\infty.
\tag{28}
\]

The nef-cubic argument of the preceding note excludes nef attainment of \(D_T\) on any projective \(\mathbb Q\)-factorial small modification. This is a transported obstruction; it does not establish \(\lambda=0\).

There is also a geometric consequence on the late smooth models when \(D\) has full rational rank. Any old residue component never removed is frozen by (5), and (10) forces its \(D\)-degree to be zero. Full rational rank excludes a numerically nonzero effective curve of degree zero. Hence all old residue components are eventually removed and

\[
Z_{E_{Y_j}}=0\quad\text{for every sufficiently late }j.
\tag{29}
\]

The divisors \(E_{i,Y_j}\) are then pairwise disjoint and normal: an intersection curve between distinct components or a singular curve of one component would have positive residue by (15), while each prime Cartier surface satisfies the \(S_2\) condition. Isolated surface singularities are not excluded.

## Remaining scope

The theorem replaces the previous one-exceptional-prime restriction by actual control of the infinite flop tail. It permits arbitrary singular initial support and the three displayed smooth irreducible normal types. It does not require a deformation extending the prescribed divisor across a nonordinary flop.

Condition (5) still forbids a center from meeting a different residue component. Such a contact can change that component's degree and defeats the freezing argument. Arbitrary reducible centers and the possible absence of full rational rank are further unresolved cases. No general rational effective selector, initial zero-Chern-to-zero-slope implication, or deformation-finiteness conclusion is asserted.
