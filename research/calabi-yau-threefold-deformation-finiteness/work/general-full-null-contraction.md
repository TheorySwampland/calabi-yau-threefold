# Full null contraction with a compatible smooth model

Date: 2026-10-25. Status: derived contraction and smooth-lifting theorem, with exact transport of the minimal rational envelope, its nef cone and its Chern functional. The deductions await independent review. Unrestricted deformation finiteness remains unresolved.

Continuation: [reflexive-duality selection](general-reflexive-duality-selection.md) applies on this canonical target once the incidence theorem supplies an ample surface restriction, and reduces selection to local symmetric Ext defects. Sufficient growth is proved for [suitable surface cones](general-local-symmetric-defect-selection.md) and for [isolated germs with a singular hypersurface quasi-étale cover](general-canonical-defect-cost.md). The latter note also gives a uniform Chern lower bound for the complete exceptional support; compensation along an arbitrary preceding history remains open.

The [irrational square-zero extension](general-square-zero-null-contraction.md) now proves the same compatible contraction and exact transport in numerical dimension one, with at most \(\rho(X)-2\) fully null primes. Its canonical target has an auxiliary surface-ample cone inside the rational envelope; the square-zero class itself does not have ample surface restriction.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(\alpha\in N^1(X)_{\mathbb R}\) be nef of numerical dimension two. A prime divisor is **fully null** if the pullback of its restricted class to a resolution of its normalization is numerically trivial. No rationality or semiampleness assumption is imposed on \(\alpha\).

There are finitely many fully null primes \(E_1,\ldots,E_r\). Their numerical classes are linearly independent. There is a diagram

\[
X\dashrightarrow Z\overset{g}{\longrightarrow}Y,
\qquad
\alpha_Z=g^*\beta,
\tag{1}
\]

with the following properties.

* The first map is a finite sequence of smooth projective \(\alpha\)-null flops.
* The morphism \(g\) is a projective smooth crepant resolution of a projective \(\mathbb Q\)-factorial canonical Gorenstein threefold \(Y\), with \(\omega_Y\simeq\mathcal O_Y\) and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\).
* The exceptional prime divisors of \(g\) are exactly the transforms of \(E_1,\ldots,E_r\). In particular, \(\rho(Y)=\rho(X)-r\).
* The class \(\beta\) is nef of numerical dimension two, and \(Y\) has no fully \(\beta\)-null prime divisor.

Let \(W_X\) and \(W_Y\) be the minimal rational linear envelopes of \(\alpha\) and \(\beta\), respectively. Strict transform followed by inverse pullback defines a rational linear isomorphism

\[
\Psi:W_X\overset{\sim}{\longrightarrow}W_Y,
\qquad
\Psi(\alpha)=\beta,
\qquad
\Psi\bigl(W_X\cap\operatorname{Nef}(X)\bigr)
=W_Y\cap\operatorname{Nef}(Y).
\tag{2}
\]

For \(c_Y(D)=c_2(Z)g^*D\), the same isomorphism satisfies

\[
c_2(X)u=c_Y\bigl(\Psi(u)\bigr)
\qquad(u\in W_X).
\tag{3}
\]

Every original null-curve equation is retained: if an integral curve \(C\subset X\) satisfies \(\alpha C=0\), then \(uC=0\) for every \(u\in W_X\). The analogous statement holds for any rational curve functional retained from an earlier null-flop history.

Thus rational nef Chern-zero selection **inside the minimal rational envelope** is equivalent on \(X\) and on \(Y\). This statement does not permit replacing a selector in \(W_Y\) by an arbitrary class in the larger Chern-zero face of \(Y\).

The finite contraction portion strengthens the earlier [null-divisor reduction](general-null-contraction.md) by supplying the compatible smooth source in (1). The essential additional step lifts each canonical flip over its own contraction base. Unlike the previous [common-base construction for a rational nef class](general-shared-exceptional-selection.md#a-smooth-crepant-model-over-the-same-base), this requires no global morphism associated with \(\alpha\).

## Finite independent support

Fix an ample integral divisor \(H\) on \(X\). For a prime \(E\), nefness and surface Hodge index give

\[
\alpha|_E\equiv0
\quad\Longleftrightarrow\quad
\alpha EH=0.
\tag{4}
\]

For the reverse implication, pull back to a resolution of the normalization of \(E\). The restricted class is nef and orthogonal to the big nef pullback of \(H|_E\). Its square is nonnegative, whereas Hodge index makes that orthogonal complement negative definite. Hence the restricted class is zero.

Since \(\nu(\alpha)=2\), one has \(\alpha^2H>0\). The threefold Hodge form \(q_H(u,v)=Huv\) is therefore negative definite on \(\alpha^{\perp_{q_H}}\). Every fully null prime lies in this hyperplane. Distinct primes have nonnegative mutual intersection against \(H\).

Suppose a finite collection of fully null primes were linearly dependent. Splitting a nonzero relation into its positive and negative parts would give effective real divisors \(D_+,D_-\) with disjoint prime support and the same nonzero numerical class. Both signs occur because every nonzero effective divisor has positive \(H^2\)-degree. Then

\[
q_H(D_+,D_+)=q_H(D_+,D_-)\ge0,
\tag{5}
\]

contradicting negative definiteness. Every finite collection is independent, so the entire collection has at most \(\rho(X)-1\) members. This establishes finiteness without any rationality assertion about \(\alpha\) or its intersection kernel.

## A terminating null minimal model program

If \(r=0\), take \(Y=Z=X\). Otherwise put \(D=\sum_{j=1}^rE_j\), and choose a sufficiently small positive rational \(\epsilon\) such that \((X,\epsilon D)\) is klt. The pair is projective and \(\mathbb Q\)-factorial, and \(K_X+\epsilon D\) is pseudoeffective. [Das–Hacon, *On the minimal model program for Kähler 3-folds*, Theorem 1.4](https://arxiv.org/pdf/2306.11708) applies to every \(\mathbb Q\)-factorial compact Kähler dlt threefold pair with pseudoeffective log canonical divisor. It supplies a finite sequence of log flips and divisorial contractions ending with a nef log canonical divisor. In the present projective setting all models and contractions are projective.

Write the models as \(X_i\), the effective transforms as \(D_i\), and the descended nef classes as \(\alpha_i\). Inductively, \(\alpha_i\) is numerically trivial on every prime component of \(D_i\). A \(D_i\)-negative extremal curve is contained in that support, so it is \(\alpha_i\)-null.

Descent of the real class is an exact numerical statement. The contracted ray has a rational curve generator, and its annihilator has a rational basis. Cartier multiples of basis classes descend through the extremal contraction by [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1(4)(iii) and (5)](https://arxiv.org/pdf/0909.4445). Their real linear combinations descend as well. On the target the descended class is nef, since any curve can be dominated by a curve upstairs. At a flip, first descend to its common contraction and then pull back to the new model.

In particular, on a common resolution the two nef classes have equal pullbacks. A surviving prime is fully null before a step if and only if its transform is fully null afterward. This follows by restricting the equal pullbacks to a common resolution of the two prime divisors. At a divisorial step the same assertion holds for every prime that is not contracted. These observations prove the induction and prevent creation of a new fully null prime from a previously non-null one.

Every step is crepant for the canonical divisor. To retain the Cartier assertion, choose a nowhere-zero volume form on \(X\) and regard it as a rational top form in the common function field. Its canonical Weil divisor is zero after every divisorial contraction and every small modification, because these maps introduce no new prime divisor. Thus \(K_{X_i}=0\) as a Weil divisor, which is Cartier, and its pullback across each morphism is zero. Canonicity follows inductively from crepancy. The klt log MMP keeps each \(X_i\) \(\mathbb Q\)-factorial. Canonical singularities are rational and Cohen–Macaulay; together with Cartier \(K\), they are Gorenstein.

Let \(Y\) be the final model and \(\beta\) its descended class. Equality of nef pullbacks preserves numerical dimension, so \(\nu(\beta)=2\). The endpoint transform \(D_Y\) is effective and nef. For an ample Cartier divisor \(A\) on \(Y\),

\[
\beta D_YA=0,
\qquad \beta^2A>0,
\qquad D_Y^2A\ge0.
\tag{6}
\]

Restrict to a general ample surface section and resolve it. Surface Hodge index forces the nef restricted class of \(D_Y\), orthogonal to the positive-square restricted class of \(\beta\), to vanish. Hence \(D_YA^2=0\). A nonzero effective divisor has positive ample degree, so

\[
D_Y=0.
\tag{7}
\]

All original fully null primes have been contracted. Conversely, a divisorial step can remove only a component of the current \(D_i\): its exceptional prime is covered by negative curves, each contained in \(\operatorname{Supp}D_i\). There are exactly \(r\) divisorial steps. The absence of new fully null primes then shows that none remains on \(Y\).

## Lifting one flip over its actual base

We now lift the entire preceding sequence while keeping a smooth crepant source. Suppose inductively that there is a projective smooth crepant resolution

\[
g_i:Z_i\longrightarrow X_i,
\tag{8}
\]

where \(Z_i\) is reached from the original \(X\) by finitely many smooth \(\alpha\)-null flops, and the transported class is \(g_i^*\alpha_i\). Initially take \(Z_0=X\).

For a divisorial step \(X_i\to X_{i+1}\), keep \(Z_{i+1}=Z_i\) and compose the morphisms. The composition is again projective, smooth on the source and crepant.

For a flip, write its actual contraction diagram as

\[
X_i\overset{f_i}{\longrightarrow}T_i
\overset{f_i^+}{\longleftarrow}X_{i+1}.
\tag{9}
\]

The class \(\alpha_i\) descends to a nef real class \(\gamma_i\) on \(T_i\), and \(\alpha_{i+1}=(f_i^+)^*\gamma_i\). Choose a projective \(\mathbb Q\)-factorial terminalization \(g_{i+1}:Z_{i+1}\to X_{i+1}\). Its existence, with crepancy over a canonical target, follows for example from [Esser–Totaro–Wang, *Calabi–Yau varieties of large index*, Proposition 2.2 and the paragraph following its proof](https://www.math.ucla.edu/~totaro/papers/public_html/largeindex.pdf), with trivial group action.

Both \(Z_i\to T_i\) and \(Z_{i+1}\to T_i\) are projective terminal minimal models with trivial canonical divisor. Apply [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013) over \(T_i\), with boundary zero. It factors their birational map into finitely many flops over \(T_i\). Starting from smooth \(Z_i\), each model in this sequence is smooth by [Kollár, *Flops*, Theorem 2.4](https://doi.org/10.1017/S0027763000001240). Consequently the chosen terminalization \(Z_{i+1}\) is smooth.

Every curve flopped in this factorization maps to a point of \(T_i\). The class on every smooth model is the pullback of \(\gamma_i\); it is therefore nef and zero on every flopped curve. All these flops are \(\alpha\)-null. This proves the inductive lifting assertion.

Only the common base of the current flip is used. The original \(X\) need not map to that base, and no single global base for all steps is required. The current smooth model \(Z_i\) does map to it, which is exactly the hypothesis needed by the relative flop theorem.

At the end, take \(Z=Z_n\) and \(g=g_n:Z\to Y\). Since flops preserve prime divisors, the exceptional primes of \(g\) are precisely the original primes removed by the canonical sequence. There are no additional extracted prime valuations: the map from \(X\) to \(Z\) is small. The Picard-number statement follows either from the \(r\) divisorial MMP steps or from (1). Birational invariance of \(H^i(\mathcal O)\) on smooth projective varieties gives the strict condition on \(Z\); rationality of the singularities of \(Y\) then gives the stated vanishing on \(Y\).

## Exact transport of the rational envelope

For a real class \(a\) in a rational numerical vector space, denote by \(W(a)\) its smallest rational linear subspace. If a rational linear functional \(\ell\) satisfies \(\ell(a)=0\), then

\[
W(a)\subseteq\ker\ell.
\tag{10}
\]

This elementary observation controls every step. At a canonical MMP contraction, its rational ray annihilator contains the entire current envelope. The descent is injective on that envelope, since it is inverse to pullback. At a flip the identification is rational and carries one minimal envelope onto the next. Thus the original envelope descends through the whole sequence.

Alternatively, on the smooth lift strict transform is a rational isomorphism of the full numerical divisor spaces. It carries \(W_X\) onto \(W_Z=W(\alpha_Z)\). Since \(g^*N^1(Y)_{\mathbb R}\) is a rational subspace containing \(\alpha_Z=g^*\beta\), minimality gives

\[
W_Z=g^*W_Y.
\tag{11}
\]

This proves the linear isomorphism in (2), including preservation of rational classes and of nonzero classes.

Triple intersection is also preserved on this envelope. At every lifted flop all three classes descend to the common contraction, and at the final morphism they are pullbacks from \(Y\). Consequently \(uvw=\Psi(u)\Psi(v)\Psi(w)\) for \(u,v,w\in W_X\). In particular, the tangent condition \(\alpha^2W_X=0\) is equivalent to \(\beta^2W_Y=0\).

For nefness, consider one lifted smooth flop. Every flopping curve defines a rational intersection functional vanishing on the current \(\alpha\), hence on the whole current envelope by (10). A nef envelope class therefore descends to the common contraction and pulls back as a nef class on the other side. The argument is symmetric. Iteration proves equivalence of nefness between \(X\) and \(Z\) inside their envelopes. Finally, \(g^*v\) is nef if and only if \(v\) is nef, by lifting curves through the surjective projective morphism \(g\). This proves the nef-cone identity in (2).

In particular, a rational nef class selected in \(W_Y\) returns to a rational nef class on the original smooth \(X\) directly. No separate conversion of a movable class to a nef class is needed. This exact statement relies on membership in the minimal rational envelope; arbitrary target nef classes can fail to annihilate the earlier flop curves.

## Chern invariance and retained constraint

For every class in the envelope, the smooth-flop Chern correction vanishes because all flopping-curve intersections vanish. This gives (3) after iteration. One can also verify the same assertion without the explicit local flop formula. For a rational envelope class, a Cartier multiple descends to each common contraction. That contraction has rational singularities, so the two pullbacks have equal Euler characteristic. They also have equal cube. Smooth Calabi–Yau Riemann–Roch,

\[
\chi\bigl(Z_i,\mathcal O(L)\bigr)
=\frac{L^3}{6}+\frac{c_2(Z_i)L}{12},
\tag{12}
\]

then gives equality of their Chern pairings. Extend from a rational basis to the full real envelope.

The functional \(c_Y\) is rational and is intrinsic on Cartier numerical classes: rationality of \(Y\) gives \(\chi(Y,\mathcal O_Y(L))=\chi(Z,\mathcal O_Z(g^*L))\), and (12) determines \(c_Y(L)\) from this Euler characteristic and \(L^3\). In particular, no Chern-comparison assertion through the intermediate singular MMP is needed.

If \(c_2(X)\alpha=0\), rationality of \(c_2(X)\) and minimality give

\[
c_2(X)|_{W_X}=0,
\qquad c_Y|_{W_Y}=0.
\tag{13}
\]

Every original null curve \(C\) supplies another rational functional \(u\mapsto uC\), so (10) gives \(uC=0\) for every returned selector. The same reasoning applies to a rational functional transported from any preceding null-flop history. There is no need to discard such a constraint or to replace it by a condition concerning singular curves alone.

Combining (2), (3) and (13), rational nef Chern-zero classes span \(W_X\) if and only if they span \(W_Y\). More generally, any specified collection of rational linear equations vanishing on \(\alpha\) remains valid for every selector in the transported envelope.

## Selection consequence and boundary

The absence of fully null primes on \(Y\) supplies the geometric hypothesis needed by the canonical selection arguments. By the [null-incidence theorem](general-null-incidence-selection.md#result), for every very ample Cartier \(A\) a general normal member \(S\in|2A|\) satisfies

\[
\beta|_S\text{ is ample}.
\tag{14}
\]

Thus full-null contraction produces both a compatible smooth crepant source and the ample-section condition, while retaining the exact rational envelope and every null constraint. Whenever an applicable selector on this canonical \(Y\) produces rational nef classes in \(W_Y\), equation (2) returns them to the original \(X\) with their Chern pairings unchanged.

The contraction theorem itself constructs no new rational point of the nef cone. It does not establish the missing selector for every possible canonical singularity of \(Y\), nor does it imply that the residual intersection kernel vanishes. The [existing surviving-kernel example](general-null-contraction.md#an-actual-surviving-rational-kernel) still applies. What is removed is the need to assume rationality or semiampleness merely to obtain the smooth crepant model and preserve the selection problem through full-null contraction.
