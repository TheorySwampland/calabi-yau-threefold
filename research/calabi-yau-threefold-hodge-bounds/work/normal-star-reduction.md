# Normal star reduction

Date: 2026-10-14. Status: new deduction, pending independent review.

## Result

The smooth-prime assumption in [small-ray star reduction](small-ray-star-reduction.md) can be removed. The replacement is a comparison between the flop correction, effectivity of the transformed pairwise intersection, and the surface Hodge index theorem.

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Let \(S\) be an extremal ray with an actual projective small contraction. Suppose that \(E_1,\ldots,E_p\), \(p\geq2\), are distinct primitive type-III exceptional primes, with respective ruling rays \(R_i\), satisfying

\[
E_iS<0,\qquad
\overline{\operatorname{NE}}(X,E_i)=\operatorname{cone}(R_i,S).
\]

No global finite-polyhedral hypothesis is imposed. The two-ray condition is supplied by the primitive type-III incidence lemma in the applications already considered.

**Theorem.** The actual flop \(X\dashrightarrow X^+\) of \(S\) transforms the \(E_i\) into pairwise disjoint normal del Pezzo surfaces with at most Du Val singularities. Each transformed surface has one-dimensional ambient numerical curve space. There is an actual projective contraction

\[
X^+\xrightarrow{g}Y
\]

whose exceptional locus is exactly \(\bigcup_i E_i^+\), with each surface contracted to a different point, and

\[
\rho(Y)=\rho(X)-p.
\]

The target is \(\mathbf Q\)-factorial and canonical, with \(K_Y\sim0\). The contraction factors into primitive divisorial contractions in any order.

The total cubic flop coefficient is an integer \(m\in\{1,2,4\}\). In Wilson's local deformation notation,

\[
n_1=m,\qquad n_j=0\quad(j\geq2).
\]

The possible original degree, ruling degree, and transformed degree are

| \(m\) | \(q_i\) | \(E_i^3\) | \((E_i^+)^3\) |
| --- | --- | --- | --- |
| \(1\) | \(1\) | \(8\) | \(9\) |
| \(2\) | \(1\) | \(6\) | \(8\) |
| \(4\) | \(1\) | \(5\) | \(9\) |
| \(1\) | \(2\) | \(3\) | \(4\) |

Here \(q_i\) is the degree of an actual small curve over the ruling base of \(E_i\). The integer \(m\) counts local deformed \((-1,-1)\)-curves; it need not equal the number of actual irreducible curves before deformation. No conclusion that the original flop is a disjoint ordinary Atiyah flop is needed or asserted.

If \(D\neq0\) is a nef real class with \(D|_{E_i}\equiv0\) for every \(i\), then its transform is nef and descends uniquely to a nef class \(D_Y\) on \(Y\). Integral Cartier descent holds when \(D\) is Cartier. Writing \(q_D(A,B)=DAB\), one has

\[
\operatorname{rank}q_{D_Y}=\operatorname{rank}q_D,
\qquad
\operatorname{nullity}q_{D_Y}=\operatorname{nullity}q_D-p.
\]

This removes a local smoothness restriction from an actual rank reduction. It does not bound the number \(p\), nor assert that the canonical target has a finite-polyhedral cone or a smooth model of the same smaller Picard rank.

## Numerical input

The [surface-incidence argument](small-ray-surface-incidence.md) proves, without a smoothness assumption on any \(E_i\), that all of them are normal Du Val del Pezzo surfaces. Every actual irreducible small curve \(C_a\) has

\[
E_iC_a=-1.
\]

Thus all \(C_a\) have the same numerical class \(\eta\). This class is integral and primitive in the free numerical lattice, since an integral Cartier divisor takes the value \(-1\) on it.

For \(i\neq j\), the intersection cycle is supported on exactly these curves, and

\[
E_iE_j=m\eta,
\qquad
E_i^2E_j=E_iE_j^2=-m.
\tag{1}
\]

For two primes this defines \(m\). For three or more, the equality of all pairwise values follows by evaluating a triple intersection. Let \(u_i\) be the class of a whole general ruling fibre, as a functional on \(N^1(X)\). The input calculation gives

\[
m q_i(d_iq_i-4)=4,
\qquad d_i=E_i^3,
\tag{2}
\]

and hence precisely the four rows in the theorem. In particular \(m\leq4\), \(u_i(E_i)=-2\), and \(\eta(E_i)=-1\).

The complete rank-two intersection form is

\[
q_{E_i}
=\frac{u_i\otimes u_i}{m q_i^2}
+\frac{u_i\otimes\eta+\eta\otimes u_i}{q_i}.
\tag{3}
\]

One can obtain (3) directly on \(E_i\): the ambient restriction image is spanned by \(K_{E_i}\) and \(T=E_j|_{E_i}\), with \(K^2=d_i\), \(KT=T^2=-m\). Its dual curve functionals are the independent \(u_i\) and \(\eta\). The ruling fibre has self-intersection zero on the surface, \(K u_i=-2\), and \(T u_i=mq_i\); these identities together with (2) determine the displayed form.

## Flop coefficient

The actual flop is again a smooth projective Calabi–Yau threefold. Under the identification of divisor spaces by strict transform, [Wilson, §2, Proposition 2.1 and equations (2.1.1)–(2.1.2), pp. 3–5](https://arxiv.org/pdf/alg-geom/9707008#page=3), gives nonnegative integers \(n_j\), with finite support, such that

\[
A^+B^+C^+
=ABC-\lambda\,(A\eta)(B\eta)(C\eta),
\qquad
\lambda=\sum_{j\geq1}j^3n_j.
\tag{4}
\]

These integers count the local deformed isolated curves in classes \(j\eta\). The flop changes the sign of the relative curve ray: in the identified dual vector space the new effective ray is generated by \(-\eta\).

**Lemma.** \(\lambda=m\).

**Proof.** Since \(E_i\eta=-1\), equations (3)–(4) give

\[
q_{E_i^+}
=\frac{u_i\otimes u_i}{m q_i^2}
+\frac{u_i\otimes\eta+\eta\otimes u_i}{q_i}
+\lambda\,\eta\otimes\eta.
\tag{5}
\]

In the independent coordinates \((u_i,\eta)\), its determinant is

\[
\det
\begin{pmatrix}
1/(m q_i^2)&1/q_i\\
1/q_i&\lambda
\end{pmatrix}
=\frac{\lambda-m}{m q_i^2}.
\tag{6}
\]

If \(\lambda>m\), this is a positive-definite form in two independent directions. However, \(E_i^+\) is an effective integral Cartier surface in the smooth projective threefold \(X^+\). Pulling ambient Cartier restrictions to a resolution of its normalization expresses \(q_{E_i^+}\) as a restriction of a surface intersection form, which has at most one positive direction. Therefore \(\lambda\leq m\). This argument does not presuppose normality of \(E_i^+\).

On the other hand, (1) and (4) give the numerical curve identity

\[
E_i^+E_j^+=(m-\lambda)\eta.
\tag{7}
\]

The left-hand side is an effective intersection cycle. An ample class on \(X^+\) pairs negatively with \(\eta\), since \(-\eta\) generates its flopped ray. Consequently (7) implies \(\lambda\geq m\). Thus equality holds. ∎

Since \(m\leq4<2^3\), nonnegativity of the \(n_j\) now gives \(n_j=0\) for \(j\geq2\) and \(n_1=m\). The Chern correction is therefore also fixed:

\[
c_2(X^+)A^+=c_2(X)A+2m(A\eta).
\tag{8}
\]

In particular, it vanishes for every divisor annihilating the flopping ray.

## Transformed surface

Equation (7) is now zero. Distinct Cartier prime divisors in a smooth threefold either have empty intersection or a nonzero effective intersection curve. An ample divisor has strictly positive degree on every such curve. Hence the \(E_i^+\) are pairwise disjoint as sets.

Put

\[
\ell_i=u_i+m q_i\eta.
\]

Equation (5) becomes

\[
q_{E_i^+}=\frac{\ell_i\otimes\ell_i}{m q_i^2}.
\tag{9}
\]

This rank-one identity also implies that the ambient restriction image in \(N^1(E_i^+)\) is one-dimensional. Indeed, pass to a smooth resolution of the normalization. The restricted ambient ample class has positive square. The surface Hodge index theorem makes the intersection form nondegenerate on any subspace containing that class: its orthogonal complement is negative definite. Thus the rank of the pulled-back restriction image equals the rank of its intersection form. Pullback preserves numerical equivalence of Cartier divisors on the integral surface, so this proves the assertion for \(E_i^+\) itself.

It remains to fix the canonical sign. Let \(L\) be the pullback of an ample Cartier divisor from the actual small contraction target. It is a common big nef class before and after the flop, with

\[
L\eta=0,
\qquad
Lu_i>0.
\]

The second inequality holds because a general ruling fibre does not lie in the small ray. Hence \(\ell_i(L)>0\). If \(A^+\) is ample, then \(A^++tL\) is ample for every \(t\geq0\), and (9) gives

\[
(A^++tL)^2E_i^+
=\frac{\ell_i(A^++tL)^2}{m q_i^2}>0.
\]

The affine function \(\ell_i(A^++tL)\) cannot cross zero and is positive for large \(t\); therefore \(\ell_i(A^+)>0\). But

\[
\ell_i(E_i)=-2-mq_i<0.
\]

Consequently \((E_i^+)^2A^+<0\). Since the ambient restriction image is one-dimensional, \(-E_i^+|_{E_i^+}\) is a positive multiple of the restricted ample class and is ample. Adjunction identifies this line bundle with \(-K_{E_i^+}\).

Normality and the Du Val assertion follow independently from log-pair geometry. The original normal Du Val surface makes \((X,E_i)\) plt by inversion of adjunction. The actual flop is also the \((K_X+E_i)\)-flip, since \(E_i\) is negative on the original ray and positive on the new ray. Preservation of dlt, followed by the one-component boundary criterion, makes \((X^+,E_i^+)\) plt. Adjunction makes \(E_i^+\) klt; its canonical divisor is Cartier, so its discrepancies are integral and it is a canonical surface, hence Du Val. The exact source chain is recorded in [Du Val star flop](du-val-star-flop.md): Kollár–Mori, Corollary 3.44, Theorem 5.50 and Proposition 5.51.

Finally, (4) gives

\[
(E_i^+)^3=d_i+m,
\]

which yields the degree column in the theorem.

There is also an actual surface morphism \(E_i\to E_i^+\), rather than merely a birational correspondence. Indeed, \(E_i^+\) contains no curve of the flopped ray: relative positivity of \(E_i^+\) conflicts with the negativity of \(K_{E_i^+}\) on every contained curve. Its map to the common surface image in the small-contraction target is therefore finite birational, hence the normalization. Normality of \(E_i\) factors its original morphism through this normalization. Thus the morphism contracts precisely the original small curves; the [normality note](du-val-star-flop.md#actual-surface-contraction) gives the full argument.

## Actual contraction

The contraction construction from [small-ray star reduction](small-ray-star-reduction.md#contraction) now applies with no additional local assumption. Its relevant steps are included to distinguish an actual projective reduction from a numerical quotient.

Choose an ample Cartier divisor \(A\) on \(X^+\). Since each ambient restriction image has rank one and \(-K_{E_i^+}\) is ample, there is a unique rational \(a_i>0\) with

\[
A|_{E_i^+}\equiv-a_iK_{E_i^+}.
\]

The pairwise disjointness makes

\[
M=A+\sum_i a_iE_i^+
\]

nef and big, with zero curves precisely the curves in the selected surfaces. For sufficiently small rational \(\epsilon>0\), the pair with boundary \(\Delta=\epsilon\sum_i a_iE_i^+\) is klt, and

\[
M-(K_{X^+}+\Delta)\equiv(1-\epsilon)M+\epsilon A
\]

is ample. Basepoint-freeness and contraction descent therefore give a projective birational morphism contracting exactly the selected surfaces. These are [Fujino, Theorems 1.2 and 1.4(iii)–(iv)](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2).

Their curve rays are independent: pairing them with the \(E_i^+\) gives a diagonal matrix with strictly negative diagonal. The relative Picard number is thus exactly \(p\). The same construction for any subset proves factorization in any order and separates the image points.

For completeness, the target is \(\mathbf Q\)-factorial because the Cartier strict transform of any Weil divisor downstairs can be adjusted by rational multiples of the \(E_i^+\) to have degree zero on all contracted curves. A Cartier multiple then descends by the same contraction theorem. A nowhere-vanishing top form on \(X^+\) gives \(K_Y\sim0\), and the resulting crepant morphism from a smooth variety shows that \(Y\) is canonical.

## Transport and remaining issue

Suppose \(D|_{E_i}\equiv0\). Then \(D\eta=0\), so the flop is trivial for \(D\): its pullbacks to a common resolution coincide numerically, its transform is nef, and the cubic and Chern corrections vanish. Restrict those equal pullbacks to the strict transform of \(E_i\); the original restriction is numerically zero, and its proper surjective map to \(E_i^+\) then gives \(D^+|_{E_i^+}\equiv0\). Thus \(D^+\) descends through \(g\), numerically for real classes and as an actual line bundle for Cartier classes.

The flop preserves the entire form \(q_D\). The subsequent contraction has exactly \(p\) exceptional primes, relative Picard number \(p\), and \(D^+\) trivial on all those primes. The [birational Hessian rank formula](chern-null-hessian-transport.md#birational-rank-formula) therefore preserves the rank and decreases nullity by \(p\). For Cartier \(D\), all section spaces also agree through the flop and through \(g\); noneffectivity of every positive power is preserved.

The theorem needs neither simultaneous contractibility of arbitrary small rays nor a smoothing. It uses the one given small contraction, its actual flop, and an explicitly constructed contraction of the resulting disjoint divisors. The unresolved global issue is still the number of primes incident to one small ray, and the geometry of further rays on the smaller canonical target. Terminalization alone cannot supply a smaller smooth model, by [small-model rank](small-model-rank.md#rank-restoration-under-terminalization).

Some information does remain available on this smaller target. [Canonical null restriction](canonical-null-restriction.md) transports the exceptional-divisor restriction and the incidence block estimate through a smooth crepant morphism, and makes the Hessian rank conclusion automatic for a Chern-null nef pullback. [Canonical centre avoidance](canonical-centre-avoidance.md) lifts and flops one further actual small contraction whose exceptional locus avoids the new singular points, while retaining the reduced Picard number. Neither result supplies automatic centre avoidance or a bound on the size of the star.
