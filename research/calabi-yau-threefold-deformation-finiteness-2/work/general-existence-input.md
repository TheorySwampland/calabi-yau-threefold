# General boundedness input and adjoint rigidity

Date: 2026-10-28. Status: theorem-interface exploration, with two direct deductions and one exact scaling calculation; awaiting independent review.

## Result

The supplied existence theorems do not currently combine with the general boundedness results located here to produce a universal integral nef-big selector. The most useful new deduction is a rigidity statement: in the birational class of a smooth projective variety with trivial canonical bundle, an anti-nef generalized adjoint with effective boundary and an absolute nef b-part has no nonzero numerical boundary or nef-part contribution. Its underlying model is necessarily canonical with trivial canonical bundle.

This prevents a proposed reduction to the bounded noncanonical log Calabi–Yau sector by birational minimal-model operations. A separate rank-one estimate identifies exactly where fixed-volume generalized-pair boundedness would already contain the sought primitive-volume bound. The external large-volume stability construction fixes the ample direction beforehand, and its numerical thresholds have an exact rescaling symmetry.

No universal bound or counterexample is claimed. The three supplied manuscripts retain the authority specified in [the input record](../input/README.md). The external 2026 papers below are ordinary primary research sources, not additional pre-authorized inputs; no independent audit of their proofs was undertaken.

## Anti-nef adjoint rigidity

The following statement applies in every positive dimension and does not require the cohomology vanishings of the problem.

**Proposition.** Let \(X\) be a smooth projective variety with \(K_X\simeq\mathcal O_X\). Let \(Z\) be a normal projective variety birational to \(X\). Suppose:

* \(B\ge0\) is an effective real divisor on \(Z\).
* \(f:Y\to Z\) is a projective birational model determining an absolute nef real Cartier divisor \(P\), and \(M_Z=f_*P\).
* \(K_Z+B+M_Z\) is real Cartier and its negative is nef.

Then

\[
B=0,\qquad K_Z\simeq\mathcal O_Z,\qquad Z\text{ is canonical},\qquad P\equiv0.
\tag{1}
\]

The case \(P=0\) is included. Generalized klt or lc singularities are not needed as an additional assumption for this implication.

**Proof.** Replace the determination model by a common smooth projective resolution \(W\) of \(X\), \(Y\), and \(Z\), and pull back \(P\); it remains nef. A nowhere-zero top form on \(X\) becomes a rational top form on \(W\) whose divisor is effective: it is the relative canonical divisor of the morphism \(W\to X\). Pushing that divisor to \(Z\) gives an effective canonical Weil divisor \(D_Z\ge0\), representing \(K_Z\).

Let \(A\) be an ample Cartier divisor on \(Z\), and put \(H=f^*A\) on the smooth common model. It is nef and big. The assumed anti-nefness and the projection formula give

\[
0\ge (K_Z+B+M_Z)A^{n-1}
=(D_Z+B)A^{n-1}+P H^{n-1}\ge0.
\tag{2}
\]

The first term on the right is the degree of an effective real divisor. Its vanishing forces \(D_Z=B=0\).

The second term also vanishes. To see that this forces \(P\equiv0\), choose an ample divisor \(A_W\) and, by the bigness of \(H\), write

\[
H\equiv\delta A_W+E,
\qquad\delta>0,\qquad E\ge0.
\]

Successively substituting one factor of \(H\) at a time, and using nonnegativity of the intersection of an effective divisor with nef divisors, gives

\[
0=P H^{n-1}\ge\delta^{n-1}P A_W^{n-1}\ge0.
\tag{3}
\]

A nef divisor with zero degree against an ample \((n-1)\)-fold product is numerically trivial. For \(n\ge2\), this follows from the Hodge index theorem applied to \(P\) orthogonal to \(A_W\), together with \(P^2A_W^{n-2}\ge0\); for curves it is the definition.

Finally \(D_Z=0\) means that the chosen rational top form trivializes the canonical Weil divisor on \(Z\). Thus \(K_Z\) is Cartier and linearly trivial. Its divisor upstairs is effective and exceptional over \(Z\), so all discrepancies on this resolution are nonnegative. This proves that \(Z\) is canonical. Numerical triviality of the pulled-back nef part descends to its original determination model. ∎

The proof is numerical at the nef-part step and retains the actual top form at the canonical-singularity step. It does not presume that the separate trace \(M_Z\) is nef or Cartier before the conclusion.

### Consequence for boundedness routes

The boundedness of noncanonical klt Calabi–Yau threefolds, for example [Jiang, *A gap theorem for minimal log discrepancies of non-canonical singularities in dimension three*, Theorem 1.6](https://arxiv.org/pdf/1904.09642v3), cannot be reached by changing the birational model of a smooth member of the target class while retaining a log Calabi–Yau adjoint. Proposition (1) forces the endpoint back into the canonical zero-boundary sector.

Likewise, generalized log Calabi–Yau boundedness that requires a nontrivial absolute nef b-part cannot be activated inside this birational class by adding an effective boundary. A formal cancellation such as \(-tH+tH\) uses a negative boundary and leaves the relevant pair hypotheses.

[Han–Jiang, *Birational boundedness of rationally connected log Calabi–Yau pairs with fixed index*, Theorem 1.2](https://arxiv.org/pdf/2204.04946v2) additionally requires rational connectedness. A smooth variety with a nonzero top holomorphic form does not have that property. A bounded Cartier index is not a replacement for it.

The natural one-dimension-higher cone construction also fails to enter the positive-discrepancy weak-Fano setting, but this was already established in the predecessor's [primitive-volume note](../../calabi-yau-threefold-deformation-finiteness/work/general-primitive-volume.md). Its zero-discrepancy and birational rational-connectedness obstruction is retained rather than reproduced as a new result here.

## Fixed-volume presentation in rank one

There is a quantitative obstruction to obtaining a new bound merely by normalizing an adjoint volume.

Let \(X\in\mathcal C\) have Picard number one, let \(H\) be the primitive positive numerical class, and put \(d=H^3\). Suppose

\[
D\equiv B+M_X,
\qquad
B=\sum_i b_iB_i\ge0,
\qquad
M_X=f_*\left(\sum_j\mu_jP_j\right),
\tag{4}
\]

where \(B_i\) are prime divisors and \(P_j\) are absolute nef Cartier divisors on a smooth projective birational model. Assume all nonzero \(b_i,\mu_j\) are at least \(\delta>0\), and \(D\) is big.

Every prime divisor on \(X\) has numerical class \(a_iH\) with positive integer \(a_i\). The trace of each \(P_j\) is an integral divisor whose numerical class is \(e_jH\), with \(e_j\ge0\): nef divisors are pseudoeffective and proper pushforward preserves pseudoeffectivity. Thus

\[
D\equiv sH,
\qquad
s=\sum_i b_i a_i+\sum_j\mu_j e_j\ge\delta.
\tag{5}
\]

At least one term contributes because \(D\) is big. Consequently

\[
\boxed{\operatorname{vol}(D)\le v
\quad\Longrightarrow\quad
H^3\le v/\delta^3.}
\tag{6}
\]

A fixed DCC coefficient set has a positive lower bound on its nonzero coefficients. If the nef data are only rational Cartier with a common denominator \(q\), clearing that denominator replaces the lower bound in (5) by \(\delta/q\), and (6) becomes \(H^3\le q^3v/\delta^3\).

Thus a uniformly bounded-volume presentation with these coefficient and index controls would already produce the missing rank-one selector. Scaling a boundary coefficient toward zero, or allowing the nef Cartier index to grow, is exactly how a normalized volume can coexist with unbounded primitive degree. The supplied existence of minimal models does not provide those uniform presentation controls.

This explains the interface with [Birkar, *Geometry of polarised varieties*, Corollaries 1.4 and 1.6](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf). The first gives a uniform birational multiple of a supplied big integral divisor, and hence a lower volume bound. The second gives boundedness after an upper volume bound is supplied. Their combination does not change a lower bound into an upper one. Taking positive multiples of one ample class on a fixed variety already demonstrates that a uniform birationality exponent is compatible with arbitrarily large supplied cubes; it does not give an infinite deformation family.

## The new fibration theorem

[Zhu, *Boundedness of Polarized Calabi–Yau Fibrations*, arXiv:2610.13178v1, Definitions 1.1–1.2 and Theorem 1.3](https://arxiv.org/html/2610.13178v1), dated 2026-10-09, upgrades boundedness in codimension one to actual boundedness. Its fixed inputs include an actual fibration, a base polarization of bounded degree, and an integral relatively ample divisor of bounded volume on the general fiber, as well as singularity and coefficient data.

For \(X\to\mathrm{pt}\), the general-fiber volume hypothesis is the missing volume bound on \(X\) itself. For the identity map, the base-degree hypothesis is already a global polarization bound. For an intermediate-dimensional base, the theorem still needs the actual fibration and controlled fiber polarization. Numerical semiampleness produces that fibration from a given nonzero rational nef nonbig class; it does not assert existence of such a class on arbitrary nonfibered threefolds. Thus the theorem is useful after a geometric selector or fibration has been constructed, but is not a new existence mechanism for the residual class.

## External large-volume charge construction

The manuscript *Prescribed large-volume charges on threefolds with trivial canonical bundle*, 2026-09-24, was read at repository commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. Its presence at that snapshot does not add it to this unit's list of pre-authorized inputs.

In [`01-introduction.tex`](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/01-introduction.tex), `thm:geometric-sector` fixes \(X,B_*,H_*\) before supplying an open sector and a threshold \(T\). It constructs stability conditions. The phrase “prescribed charges” does not assert existence of sheaves with arbitrary prescribed Chern character. The same file's `thm:uniform-inequality` has constants depending on \((X,H,B_0)\); its uniformity concerns the semistable object and the twist variable.

The numerical dependence is visible in [`05-wall.tex`](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/05-wall.tex), `prop:apex-transport`, where the chosen constants satisfy

\[
R_0=A+\frac{3C}{A},\qquad
k_0=\max\left\{C+\frac{A^2}{6},\frac{CR_0}{A}\right\}.
\tag{7}
\]

In [`06-ambient.tex`](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/06-ambient.tex), `lem:uniform-ambient-deformation`, the threshold is chosen through an inequality of the form \(D(C_1\eta+C_2/T)<\sin(\pi\epsilon)\), retaining geometric embedding, support, and correction data. No dimension-only bound for these data is part of those statements.

There is also an exact elementary scaling test. For tilt parameters \(a,b\), replace

\[
H'=mH,\qquad a'=a/m,\qquad b'=b/m.
\tag{8}
\]

The twist \(B_0+b'H'\) is unchanged. The first tilt heart is unchanged, and direct substitution into the tilt slope gives \(\nu'=\nu/m\), so its semistability relation is unchanged. A valid inequality constant and cutoff transform as

\[
k'=k/m^2,\qquad R_*'=R_*/m,
\qquad (H')^3=m^3H^3.
\tag{9}
\]

For the full geometric central charge, \(t'H'=tH\) when \(t'=t/m\), so this is the same stability datum in rescaled coordinates. A small numerical large-volume threshold therefore need not indicate a small integral polarization. The quantity \(T^3H^3\), rather than \(T\) alone, is unchanged by this reparametrization; no upper bound for it or lower bound for primitive \(T\) is supplied here.

For a derived partner \(Y\), transporting a stability condition from an unknown \(X\) transports its already chosen ample direction and support constants as well. It does not give one fixed controlled stability condition on a bounded \(Y\) for all possible geometric point systems. This is the remaining compatibility needed before applying bounded moduli of stable objects to the source-selection problem.

## Remaining target

The inspected general inputs give strong consequences once effective rational data, a fibration, or a bounded-volume polarization has been produced. Proposition (1) rules out one hoped-for way to manufacture a nontrivial log Calabi–Yau presentation inside the original birational class. Estimate (6) identifies the quantitative content hidden in a normalized fixed-volume presentation, and (8)–(9) excludes extracting an integral selector from a coordinate threshold alone.

A useful next mechanism must supply actual geometric data with uniform coefficient/index/volume control, or construct a bounded birational presentation by a route not requiring these quantities as inputs. None of the theorem chains examined here supplies that step. This is a precise obstruction to these combinations, not an exhaustive certification that no other general existence theorem applies.
