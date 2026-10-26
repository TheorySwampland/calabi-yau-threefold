# Exceptional deformation and Chern transport

Date: 2026-10-27. Status: a derived transport theorem for arbitrary intersecting point fibers, with an extension allowing intersecting curve components of irregularity zero; a persistence obstruction to splitting point fibers; and an exact statement of what target deformation or partial extraction still needs. The new deductions await independent mathematical review. No general simplification of multiprime nonquotient points, and no unrestricted finiteness theorem, is proved.

## Result

Let

\[
f:X\longrightarrow Y
\tag{ED1}
\]

be a projective crepant resolution, with \(X\) a smooth strict projective Calabi–Yau threefold and \(Y\) canonical and \(\mathbb Q\)-factorial. Write \(\Gamma_1,\ldots,\Gamma_s\) for the curve components of \(\operatorname{Sing}Y\). Impose the following condition only on exceptional primes whose images are curves:

\[
H^1(E,\mathcal O_E)=0
\qquad\text{whenever }\dim f(E)=1.
\tag{ED2}
\]

There is no condition on the number, normality, irregularity or incidence of the exceptional primes over points. Point primes may meet the curve-centered components. Normal rational conic components satisfy (ED2).

Choose an ample Cartier divisor \(H\) on \(Y\), and deform the smooth source very generally while retaining the contraction polarization \(L=f^*H\). Denote the resulting projective crepant morphism by

\[
f_t:X_t\longrightarrow Y_t.
\tag{ED3}
\]

**Transport theorem.** The original Cartier divisor classes transport injectively and rationally to \(Y_t\). For every real class \(D\in\overline{\operatorname{Mov}}(Y)\):

1. \(D_t\in\overline{\operatorname{Mov}}(Y_t)\). Rationality is preserved; if \(D\) is big, then \(D_t\) is big.
2. The intrinsic pairing is unchanged:
   \[
   c_{Y_t}(D_t)=c_Y(D),
   \qquad c_Y(D):=c_2(X)f^*D.
   \tag{ED4}
   \]
3. If \(D\Gamma_j=0\) for every original singular curve, then \(D_t\Gamma'_k=0\) for every singular curve \(\Gamma'_k\subset Y_t\).
4. If \(D\Gamma_j\ge0\) for all \(j\), then
   \[
   D_t\text{ nef}\quad\Longrightarrow\quad D\text{ nef}.
   \tag{ED5}
   \]

In particular, when \(Y\) has only isolated singularities, (ED2) and the curve conditions are empty. Both movable Chern nonnegativity and equality-to-nef descend from a sufficiently very general simultaneous source deformation. This covers arbitrary multiprime intersecting point fibers; the divisor being tested is retained, rather than replaced by a nearby polarization.

Under (ED2), the same conclusion holds on the full singular-curve annihilator even when point and curve components intersect. Thus a deformation into the completed quotient, hypersurface or single-fiber sector would be usable. The theorem does not assert that such a deformation exists.

## The actual projective family

The birational target is rational, and \(R^if_*\mathcal O_X=0\) for \(i>0\). Every small source deformation therefore extends the morphism by [Kollár, *Deformations of elliptic Calabi–Yau manifolds*, Theorem 35](https://arxiv.org/pdf/1206.5721#page=14). The existing [contraction transport argument](general-deformation-inertia-reduction.md#transport-through-a-projective-deformation) gives an equivalent construction from \(L\): a sufficiently divisible multiple is free, and nef-and-big vanishing extends its sections. Its relative section algebra produces (ED3).

All line classes on the smooth source extend because \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). An ample source class remains ample. The original target is also strict in these degrees, by rationality, so a finite basis of Cartier line classes on \(Y\) extends to the target family after shrinking. Their pullbacks are the corresponding marked source classes. This proves injectivity on numerical classes: a relation on \(Y_t\) pulls back to a relation on \(X_t\), and then transports to the same relation on \(X\) and \(Y\).

The target fibers are normal Gorenstein canonical, and the morphisms are crepant. The standard openness of \(\mathbb Q\)-factoriality for these rational threefold deformations permits shrinking to \(\mathbb Q\)-factorial targets; this is also recalled in [Imagi, Theorems 1.8–1.9 and the following discussion](https://arxiv.org/html/2609.00758v1#S1). Only this openness, not the new generic-rigidity theorem discussed below, is used in the transport proof.

## The fixed point-exceptional space

For any projective resolution of a threefold by a smooth threefold, put

\[
K_L=\ker\bigl(L\smile-:H^2(X,\mathbb Q)\longrightarrow H^4(X,\mathbb Q)\bigr).
\]

The threefold case of perverse hard Lefschetz gives

\[
\boxed{
K_L=\bigoplus_{\dim f(E_i)=0}\mathbb Q[E_i].
}
\tag{ED6}
\]

The relevant explicit decomposition is [de Cataldo–Migliorini, *The Hodge theory of algebraic maps*, §2.4, printed pp. 704–705](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/HTAMAnnENS.pdf#page=12). Divisors over point strata contribute the degree-two perverse piece; cup product by \(L\) is injective on the remaining degree-two piece. Their class map is injective. Summing the point strata gives (ED6), with no normal-crossing assumption on their fibers.

Both the cup product and \(L\) are fixed in the smooth source family. Consequently

\[
K_{L_t}=K_L,
\qquad
\#\{\text{point-centered exceptional primes of }f_t\}
=\dim K_L.
\tag{ED7}
\]

An individual old point-prime class need not remain effective. Nevertheless, its transported class remains a rational linear combination of the new point-prime classes, hence pushes forward to zero. This is the needed numerical statement. It avoids assuming that every old exceptional component has its own effective deformation.

Equation (ED7) also gives a geometric limitation: a simultaneous smooth-source deformation with this fixed contraction polarization cannot remove the point-exceptional space. It could in principle distribute its primes among several points, but it cannot decrease their total number.

If \(K_L\ne0\), no such simultaneous deformation can have a terminal target: a crepant morphism to a terminal threefold has no exceptional divisor. In particular, the target deformations to smooth or nodal fibers furnished by smoothing theorems cannot lift to this smooth source family when the original contraction has a point-exceptional divisor. A possible hypersurface endpoint in this route must still be nonterminal at enough points to retain (ED7).

## Persistence of a curve component

An exceptional prime \(E\subset X\) is an integral Cartier Gorenstein surface. Adjunction and the sequence

\[
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_X(E)
\longrightarrow\omega_E
\longrightarrow0
\]

give

\[
H^1(X,\mathcal O_X(E))
\simeq H^1(E,\omega_E)
\simeq H^1(E,\mathcal O_E)^*.
\tag{ED8}
\]

Under (ED2), cohomology and base change therefore lift the defining section of \(E\). Its zero divisor is flat and effective after shrinking. Because

\[
L_t^2 E_t=L^2E=0,
\]

every component of that effective divisor is \(f_t\)-exceptional: a component mapping onto a surface would have strictly positive intersection with \(L_t^2\). Thus every curve-exceptional class used in a fixed-part decomposition remains in the exceptional divisor space. The argument neither requires disjointness from point fibers nor computes any local residue coefficient.

More generally, (ED2) can be replaced by the concrete assumption that these defining sections extend along the chosen source deformation. The vanishing is a convenient sufficient condition available for normal rational components. It must not be inferred merely from rationality of the singular target.

## Movability survives

There is a decomposition

\[
f^*D=P+N,
\qquad
P\in\overline{\operatorname{Mov}}(X),
\qquad N=\sum_i n_iE_i,\quad n_i\ge0.
\tag{ED9}
\]

For a rational effective movable approximant, take the moving part of the pullback of a movable linear system; its only fixed divisors are exceptional. For an arbitrary closed movable \(D\), take such approximants \(D_\nu\to D\). If \(A\) is a fixed ample source class, then

\[
0\le A^2N_\nu\le A^2f^*D_\nu.
\]

The exceptional support is finite and each \(A^2E_i>0\), so the coefficients are bounded. Passing to a subsequence proves (ED9). This does not invoke continuity of an asymptotic fixed-part map.

[Lutz, Lemma 3.3(5)–(6)](https://arxiv.org/html/2410.05949v3#S3.SS1) gives

\[
P_t\in\overline{\operatorname{Mov}}(X_t),
\]

and preserves bigness when \(P\) is big. Split \(N\) into its point-centered and curve-centered parts. The former transports into (ED6), and the latter stays exceptional by (ED8). Hence

\[
f_{t*}N_t=0,
\qquad
D_t=f_{t*}P_t\in\overline{\operatorname{Mov}}(Y_t).
\tag{ED10}
\]

Pushforward of a movable linear system has no fixed prime downstairs, and taking closures proves the final inclusion. If \(D\) is big, its pullback moving part can be chosen big; (ED10) then proves bigness of \(D_t\). In particular, an actual rational big movable negative-pairing witness is transported as the same rational numerical class.

## Null equation and orbifold correction

Constancy of the smooth Chern class and of pullback Cartier classes proves (ED4). Every original rational linear equation in marked source homology remains an equation after transport. This includes equations recorded during a preceding null-flop history; the representing old curves are not required to remain effective.

For singular curves, more is true. After a finite base change, a generic singular curve \(\Gamma'_k\subset Y_t\) specializes to an effective one-cycle supported on \(\operatorname{Sing}Y\). Indeed, relative smoothness holds near every smooth point of the central fiber, so the relative singular locus is closed away from those neighborhoods. Properness of the relative cycle space supplies the specialization. Its one-dimensional part is

\[
\sum_j a_{kj}\Gamma_j,
\qquad a_{kj}\ge0.
\]

Degrees of extended line bundles are constant, giving

\[
D_t\Gamma'_k=\sum_j a_{kj}D\Gamma_j.
\tag{ED11}
\]

Thus all the original singular-curve zero equations survive. In the point-only case, a sufficiently small target deformation has no singular curve at all.

Keep the intrinsic and orbifold functionals separate. In the notation of [the singular-curve comparison](general-canonical-null-selection.md#the-singular-curve-correction),

\[
c_{Y_t}(D_t)=\widehat c_2(Y_t)D_t
+\sum_k\kappa_{k,t}D_t\Gamma'_{k,t},
\qquad \kappa_{k,t}>0.
\tag{ED12}
\]

Consequently the exact comparison is

\[
\widehat c_2(Y_t)D_t-\widehat c_2(Y)D
=\sum_j\kappa_{j,0}D\Gamma_j
-\sum_k\kappa_{k,t}D_t\Gamma'_{k,t}.
\tag{ED13}
\]

It vanishes on the annihilator in (ED11). Outside that annihilator, a negative orbifold pairing is not automatically preserved by (ED4); the entire weighted singular-curve contribution in (ED13) must be controlled. Initial point–curve intersections do not invalidate the intrinsic transport theorem, but they do not authorize dropping this correction.

## Nefness returns to the original target

Set \(x=f^*D\). Suppose \(D_t\) is nef on a sufficiently very general target of the source Kuranishi family. Then \(x_t\) is nef on the corresponding smooth source.

Wilson's cone comparison, in [Lutz, Proposition 3.10](https://arxiv.org/html/2410.05949v3#S3.SS3), says that \(x\) is nef once it satisfies the additional inequalities

\[
x\ell_E\ge0
\tag{ED14}
\]

for surfaces \(E\subset X\) quasi-ruled over elliptic curves, with ruling class \(\ell_E\). Each inequality follows from the hypotheses:

* If \(E\) maps to a point, then \(x\ell_E=0\).
* If \(E\) maps to a curve \(\Gamma_j\), its ruling cycle pushes forward to zero or to a positive multiple of \(\Gamma_j\), so \(x\ell_E\ge0\).
* Otherwise its ruling cycles sweep out the divisor \(f(E)\). A closed movable class has nonnegative degree on such a family: verify this for movable linear systems and then take limits.

This proves (ED14), hence nefness of \(x\), and nefness descends to \(D\). Notice that \(x\) was not assumed movable on \(X\); the exceptional fixed part in (ED9) was allowed. This is why the target statement is stronger than directly applying the smooth fixed-model comparison to \(f^*D\).

Combining (ED4), (ED10), (ED11) and (ED5) proves the claimed descent of positivity and equality-to-nef from any settled sufficiently very general target sector.

## An incidence obstruction to splitting

Suppose two different point-centered exceptional primes satisfy

\[
H^1(\mathcal O_{E_1})=H^1(\mathcal O_{E_2})=0,
\qquad A E_1E_2>0.
\tag{ED15}
\]

Both defining sections extend by (ED8); geometric integrality is open, so their nearby divisors remain different primes. They remain point-centered because \(L_tA_tE_{i,t}=0\), while an effective prime mapping to a curve would have positive \(L_tA_t\)-degree. Finally,

\[
A_tE_{1,t}E_{2,t}=AE_1E_2>0,
\]

so they still meet. Their point images must therefore coincide. A connected incidence graph of such primes remains a multiprime point fiber in every sufficiently small smooth-source deformation.

In particular, a configuration of intersecting smooth rational exceptional surfaces cannot be turned into disjoint single-prime point fibers by this deformation method. This is an obstruction to that proposed simplification, not an obstruction to deformation into a hypersurface or quotient point with several exceptional primes. The local source may also have genuine deformation directions which the compact source cannot reach; the actual small-contraction counterexample in [the earlier deformation note](general-small-contraction-deformation.md) shows that global source unobstructedness does not ensure local versality.

## What the general literature supplies

The following statements concern different deformation spaces and must not be interchanged.

| Input | Applicable conclusion | Missing ingredient for the present reduction |
| --- | --- | --- |
| [Gross, *Deforming Calabi–Yau Threefolds*, Theorem 3.8](https://arxiv.org/pdf/alg-geom/9506022v2) | Isolated canonical complete intersections with a smooth crepant resolution admit a target deformation smoothing the nonnodes. | The original smooth resolution and movable class need not deform along that target direction. |
| [Gross, Definition 4.2, Theorem 4.3 and Lemma 4.6](https://arxiv.org/pdf/alg-geom/9506022v2#page=32) | A \(\mathbb Q\)-factorial target with his specified “good” non-complete-intersection germs smooths, using directions leaving the blow-up deformation image. | The hypotheses include an irreducible exceptional divisor of the point blow-up and control of the local deformation map; they are not a theorem for arbitrary multiprime fibers. |
| [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, Theorem 1.1 and §1 discussion](https://arxiv.org/pdf/2203.11738#page=3) | Good crepant local resolutions realize first-order smoothing sections of their reduced exceptional divisor. | This is local source deformation. It does not establish surjectivity from the compact source deformation space. |
| [Liu, *Optimal bounds for local volumes of threefold singularities*, §3 and §4.4](https://arxiv.org/html/2512.05429v2) | Crepant extraction and, when needed, étale local factorization reduce local-volume inequalities. | Étale local factors do not supply a global Calabi–Yau family with a marked movable divisor; local volume monotonicity is not a Chern-pairing comparison. |

There is a newer target result beyond the complete-intersection setting. [Imagi's September 2026 preprint, Theorems 1.8–1.9](https://arxiv.org/html/2609.00758v1#S1), states that an isolated projective \(\mathbb Q\)-factorial canonical Calabi–Yau threefold has a dense open set of target deformations whose singularities satisfy

\[
b^{1,1}=\ell^{1,1}=0,
\tag{ED16}
\]

and hence are rigid. This is a reduction to rigid germs, not a classification as quotient germs. It supplies neither the given smooth crepant resolution nor a marked movable linear system on the new target. The transport theorem above does not assert that this dense target locus meets the image of \(\operatorname{Def}(X)\).

## A marked target-only deformation

Some numerical transport survives without a simultaneous crepant resolution. For any projective flat family of Gorenstein canonical threefolds with trivial canonical class and an extended Cartier class \(D_t\), define its intrinsic Riemann–Roch functional by

\[
\chi(Y_t,\mathcal O_{Y_t}(mD_t))
=\frac{m^3}{6}D_t^3+\frac m{12}c_{Y_t}^{\mathrm{RR}}(D_t).
\tag{ED17}
\]

The Euler polynomial and cubic are constant. Hence \(c^{\mathrm{RR}}_{Y_t}(D_t)\) is constant; when a smooth crepant resolution exists, it equals the pairing in (ED4). This removes a purely numerical obstruction to using a target-only family, but does not preserve movability.

A concrete sufficient condition is available. Suppose \(mD\) is Cartier, its complete linear system has no fixed prime, and

\[
H^1(Y,\mathcal O_Y(mD))=0.
\tag{ED18}
\]

Then all central sections lift. The relative base locus of their lifted subsystem has central dimension at most one. Properness and upper semicontinuity of fiber dimension make its nearby fiber dimension at most one as well. Thus \(D_t\) is movable. Alternatively, an explicitly constructed relative linear system with this property is enough. Neither (ED18) nor such a system follows simply from the fact that \(D\) is big and movable on a singular central fiber.

The singular-curve specialization calculation (ED11) and the complete correction (ED13) still apply to this marked family. What is not supplied by general target smoothing is nef descent to the original singular target: the proof of (ED5) used a common smooth source deformation and Wilson's comparison.

## Partial extraction does not erase the coefficient

One can extract an individual crepant point valuation by a projective morphism

\[
\mu:Z\longrightarrow Y
\]

with a single exceptional prime \(E\) and \(-E\) relatively ample; see [Liu, Proposition 2.17](https://arxiv.org/html/2512.05429v2#S2.SS3). The source \(Z\) is generally singular. Other crepant valuations survive over \(Z\), with centers inside \(E\); this is not the smooth single-fiber situation of [the completed coefficient theorem](general-single-fiber-chern-selection.md).

In fact, if the original point has at least two crepant prime valuations, a one-prime extraction cannot have smooth source: a second valuation would remain exceptional and crepant over that smooth source, contradicting terminality. The extraction changes the centers of the remaining valuations instead of eliminating them.

For a movable linear system representing a rational \(D\), write its transformed class as

\[
\mu^*D=D_Z+nE,
\qquad n\ge0,
\tag{ED19}
\]

where \(D_Z\) is movable. Rationality of \(\mu\) and Riemann–Roch give the exact identity

\[
c_Y^{\mathrm{RR}}(D)
=c_Z^{\mathrm{RR}}(D_Z)+n\,c_Z^{\mathrm{RR}}(E).
\tag{ED20}
\]

The coefficient \(c_Z^{\mathrm{RR}}(E)\) has no automatic nonnegative sign. Furthermore, for a new singular curve \(\Gamma\subset E\) contracted by \(\mu\),

\[
D_Z\Gamma=-nE\Gamma,
\tag{ED21}
\]

which is positive when \(n>0\). The old pullback annihilator therefore does not become a zero equation for the new movable strict transform. Any induction through extractions must retain both (ED20) and the singular-curve contribution generated by (ED21). Discarding either would reproduce the coefficient gap instead of solving it.

The remaining global problem is now precise. A useful source deformation must reach a settled target sector despite (ED7) and (ED15); a target-only deformation must carry the marked movable system and an appropriate return argument; an extraction induction must prove the missing Chern compensation on its singular intermediate model. The transport theorem resolves the divisor and null-equation issue for arbitrary point configurations and for the mixed sector satisfying (ED2), but none of these geometric existence or compensation statements follows from the cited local results alone.
