# A common endpoint for shared exceptional compensation

Date: 2026-10-23. Status: derived contraction of all fixed components while preserving a rational nef positive part, an exact shared Chern identity, and an orbifold wall formula for arbitrary primitive crepant four-weight models. The total compensation inequality for arbitrary canonical flops remains unresolved. The accepted numerical-semiampleness input is used as specified below; no claim of unrestricted deformation finiteness is made.

## Result

Let \(Z\) be a smooth strict projective Calabi–Yau threefold. Suppose that \(P\) is rational and nef, \(N\ge0\) is a rational divisor, and

\[
N_\sigma(P+N)=N.
\tag{1}
\]

There is a finite \(P\)-trivial MMP which contracts precisely the prime components of \(N\). Its endpoint \(T\) is projective, \(\mathbb Q\)-factorial and canonical, with \(K_T\sim0\), and \(P\) descends to a rational nef class \(\beta\) on \(T\).

If \(P\) has a numerically semiample representative, there is moreover a diagram

\[
Z\dashrightarrow Z'\overset{g}{\longrightarrow}T,
\tag{2}
\]

where the first map is a finite sequence of \(P\)-trivial smooth projective flops and \(g\) is a smooth crepant resolution. In particular

\[
P_{Z'}=g^*\beta,
\qquad c_2(Z)P=c_2(Z')g^*\beta=c_T(\beta).
\tag{3}
\]

The [accepted numerical-semiampleness theorem](../input/README.md) supplies this representative for every rational nef \(P\) in the present setting. Thus the compatible endpoint required by the preceding [multiple-component compensation criterion](general-canonical-compensation-selection.md#why-several-fixed-planes-require-a-new-estimate) exists; it need not be imposed as an additional hypothesis.

The remaining numerical issue is genuine. For an initial decomposition \(L=P_0+\sum a_iE_i\), after moving \(P_0\) to a nef model and applying (2), one obtains the exact identity

\[
c_2(X)L=
\widehat c_2(T)\beta
+\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C
+2S+\sum_i a_i c_2(X)E_i.
\tag{4}
\]

Here \(S\) is the half Chern cost of the initial directed flop history, and each singular curve \(C\) of \(T\) is counted once with its complete transverse configuration. No estimate proving nonnegativity of the whole right side for arbitrary initial fixed components is established here.

A second result identifies a useful distinction. The intrinsic functional \(c_T\) need not have a favorable local change under a canonical flop. By contrast, the orbifold functional \(\widehat c_2\) strictly decreases along every directed flop in the full family of primitive crepant four-weight quotient models. This yields a conditional positivity and equality theorem when a canonical movable-divisor MMP has such local models. The missing general input is a corresponding positive orbifold cost for arbitrary canonical flops, together with control of the quotient-singularity hypothesis along the MMP.

## The negative part is constant along the nef ray

First, (1) implies

\[
\boxed{\ N_\sigma(tP+N)=N\quad(t>0).\ }
\tag{5}
\]

All inequalities below are coefficientwise. Since \(P\) is nef, \(N_\sigma(P)=0\). Subadditivity therefore gives

\[
N=N_\sigma(P+N)\le N_\sigma(N)\le N,
\]

so \(N_\sigma(N)=N\).

If \(0<t\le1\), subadditivity applied to \(P+N=(tP+N)+(1-t)P\) gives \(N\le N_\sigma(tP+N)\); adding the nef class \(tP\) to \(N\) gives the reverse inequality.

If \(t\ge1\), write

\[
P+N=\frac1t(tP+N)+\left(1-\frac1t\right)N.
\]

Homogeneity and subadditivity give

\[
N\le\frac1tN_\sigma(tP+N)
   +\left(1-\frac1t\right)N,
\]

hence \(N\le N_\sigma(tP+N)\). Again the reverse inequality follows by adding a nef class to \(N\). This proves (5), without an assumption about the numerical dimension of \(P\).

In particular, a positive combination of fixed components cannot become movable merely by increasing the positive coefficient of \(P\). This excludes a complete movable fiber combination from an exact fixed part. Numerical configurations consistent with intersection budgets alone need not satisfy this stronger condition.

## Contracting every fixed component

Choose a small rational \(\epsilon>0\) such that \((Z,\epsilon N)\) is klt. By [Birkar–Hu, *On log minimal models and Zariski decompositions II*, Theorem 3.2 and Corollary 1.5](https://arxiv.org/pdf/1302.4015), for sufficiently large rational \(\alpha\) there is a terminating \(P\)-trivial MMP for

\[
K_Z+\epsilon N+\alpha P.
\tag{6}
\]

The divisor in (6) is pseudoeffective, so the endpoint is a minimal model rather than a Mori fiber space. Every step contracts only \(P\)-trivial curves. The class \(P\) remains nef and descends through each contraction or flip.

Since \(K_Z\sim0\), each step is crepant for the canonical divisor. The resulting models have canonical singularities and trivial canonical class. One may keep a fixed rational volume form: its canonical divisor is zero on the initial model and on every model obtained by a contraction or a small modification. The inherited klt pair also keeps the models \(\mathbb Q\)-factorial.

Equation (5) gives

\[
N_\sigma(\epsilon N+\alpha P)=\epsilon N.
\tag{7}
\]

The birational compatibility of the \(\sigma\)-decomposition under this MMP, as in Lemma 4.1 of Birkar–Hu, preserves its positive part under pushforward. At the nef endpoint the negative part is zero, so the transform of every component of \(N\) has been contracted. Conversely, no other prime can be contracted: a covering family of curves in a different prime has nonnegative intersection with the effective transform of \(N\), and the MMP is \(P\)-trivial. Such a family cannot be negative for (6).

Thus the contracted divisorial valuations are exactly the components of \(N\). This is a simultaneous statement about the whole fixed part; it makes no separate charge to the image curve of each prime.

## A smooth crepant model over the same base

Take a numerically semiample representative of \(P\), and let

\[
h:Z\longrightarrow B,\qquad P=h^*H,
\tag{8}
\]

be its connected-fiber morphism, with \(H\) ample and rational on its image. Numerical equivalence is enough here; the equalities may be read in \(N^1\). If \(P=0\), use a point as \(B\).

Every step of the preceding MMP is over \(B\), because its contracted curves are \(P\)-trivial. Thus \(T\) also maps to \(B\). Choose a projective \(\mathbb Q\)-factorial terminalization \(g:Z'\to T\). Existence can be taken from [Esser–Totaro–Wang, *Calabi–Yau varieties of large index*, Proposition 2.2 and the paragraph following its proof](https://www.math.ucla.edu/~totaro/papers/public_html/largeindex.pdf), with trivial group action.

Both \(Z\to B\) and \(Z'\to B\) are terminal minimal models with trivial canonical class. [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), applied over \(B\), connects them by finitely many flops over \(B\). A flop from a smooth threefold remains smooth, by the same [Kollár, *Flops*, Theorem 2.4](https://doi.org/10.1017/S0027763000001240) used in the existing smooth descent. Hence every model in this factorization, including \(Z'\), is smooth.

These flops are \(P\)-trivial. Their Chern correction therefore vanishes, and (3) follows. A terminalization extracts precisely the discrepancy-zero divisors over \(T\). Since \(Z\) is already terminal and is crepant birational to \(T\), those divisors are the components of \(N\) contracted above. Thus \(g\) contracts their transforms and introduces no unrelated exceptional divisor.

This construction preserves the entire morphism (8). In particular the common-base zero-curve condition is retained throughout. It does not identify the positive part of an arbitrary initial divisor with that divisor on every curve; any earlier constraints on the initial divisor must still be kept separately.

## The exact shared Chern identity

Return to a smooth strict threefold \(X\) and a rational \(\mathbb Q\)-effective class

\[
L=P_0+N_0,
\qquad N_0=\sum_i a_iE_i=N_\sigma(L).
\tag{9}
\]

The preceding [effective-class argument](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class) makes \(N_0\) rational. The rational closed movable class \(P_0\) reaches a nef class \(P\) after finitely many smooth projective extremal flops, with reducible fibers allowed. Let their total half Chern cost be \(S\ge0\). Then

\[
c_2(X)L=c_2(Z)P+2S+\sum_i a_i c_2(X)E_i.
\tag{10}
\]

The transform \(N\) is still the exact negative part of \(P+N\), so the simultaneous endpoint construction applies. The [singular-curve Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction) on its smooth crepant resolution gives

\[
c_T(\beta)=\widehat c_2(T)\beta
+\sum_C\delta_C\beta C,
\qquad
\delta_C=r_C+1-\frac1{|G_C|}>0.
\tag{11}
\]

Combining (3), (10), and (11) proves (4). The orbifold second Chern functional only needs quotient singularities in codimension two here; the new target need not have exclusively quotient singularities at its isolated points.

For initial disjoint planes with normal bundle \(\mathcal O(-3)\), put \(b_i=3a_i\). Since \(c_2(X)E_i=-6\), (4) specializes to

\[
c_2(X)L=
\widehat c_2(T)\beta
+\sum_C\delta_C\beta C
+2S-2\sum_i b_i.
\tag{12}
\]

Nef orbifold Chern nonnegativity makes the first term nonnegative. A sufficient remaining estimate is therefore

\[
\sum_C\delta_C\beta C
\ge 2\left(\sum_i b_i-S\right).
\tag{13}
\]

Unlike the previous conditional certificate, the compatible target in (13) now exists for every rational effective initial class in (9). What is not proved is the lower bound itself. The full transverse configuration must be used once for each image curve; adding estimates attached to individual primes can count the same contribution several times.

If \(L=f^*D\) for a crepant canonical target, (10) still evaluates the original functional \(c_Y(D)\). Any retained equations \(D\Gamma_\lambda=0\) remain conditions on that same initial divisor. The construction does not replace those equations by an unconstrained choice of \(\beta\) on \(T\), and does not yet furnish a constrained rational selector.

## A universal four-weight orbifold wall calculation

There is an alternative local route to (13), using orbifold Chern change rather than estimating each exceptional prime. The following calculation covers all primitive four-weight models at once.

Take positive integers \(a,b,c,d\) satisfying

\[
a+b=c+d,
\qquad \gcd(a,b,c,d)=1.
\tag{14}
\]

Let \(\mathbb G_m\) act on \(\mathbb A^4\) with weights
\(w=(a,b,-c,-d)\). The two quotient stacks

\[
\mathcal X_{ab}=
[(\{(x,y)\ne0\}\subset\mathbb A^4)/\mathbb G_m],
\qquad
\mathcal X_{cd}=
[(\{(z,w)\ne0\}\subset\mathbb A^4)/\mathbb G_m]
\tag{15}
\]

give the two sides of the crepant wall crossing. These are the weighted-line models defined in [Jiang, §2.1, equations (6)–(7)](https://arxiv.org/pdf/1512.00508). Their canonical bundles are trivial. The primitivity and crepant relation imply that the gcd of any three weights is one. Thus there is no divisorial stabilizer, and these smooth stacks are the canonical orbifolds of their quotient coarse spaces. Stabilizers along curves are allowed.

Write \(h=c_1(\mathcal O(1))\) for the character-one class and \(D=qh\). Choose \(q\) divisible enough that the class under discussion is Cartier on the coarse spaces. The direction from \(\mathcal X_{ab}\) to \(\mathcal X_{cd}\) is \(D\)-negative exactly when \(q<0\).

The local changes, with new minus old convention, are

\[
\boxed{\ \Delta(D^3)=-\frac{q^3}{abcd},
\qquad
\Delta(\widehat c_2D)
=\frac{a^2+b^2+c^2+d^2}{2abcd}\,q.\ }
\tag{16}
\]

Here is a direct localization computation. Introduce generic auxiliary torus characters \(\lambda_i\). For a polynomial integrand \(p(z)\) of degree at most three, the old chamber integral is the sum of residues

\[
\sum_{w_i>0}\operatorname{Res}_{z=-\lambda_i/w_i}
\frac{p(z)}{\prod_{j=1}^4(w_jz+\lambda_j)},
\tag{17}
\]

and the new chamber integral is minus the corresponding sum over \(w_i<0\). Subtracting gives minus the sum of all finite residues, which is minus the leading coefficient of \(p\) divided by \(abcd\). This difference is independent of the auxiliary characters and is the localized wall contribution.

For the cube, the leading coefficient is \(q^3\). The equivariant Euler sequence for the quotient stack gives

\[
[T_{\mathcal X}]=\sum_{i=1}^4[\mathcal O(w_i)]-[\mathcal O],
\qquad
\operatorname{coeff}_{h^2}(c_2)
=\sum_{i<j}w_iw_j
=-\frac12\sum_iw_i^2.
\tag{18}
\]

Using this coefficient in (17) gives the second formula in (16). In particular every nontrivial directed wall of this type has strictly positive orbifold half-cost

\[
\frac{\widehat c_2(\mathcal X_{ab})D
-\widehat c_2(\mathcal X_{cd})D^+}{2}
=\frac{a^2+b^2+c^2+d^2}{4abcd}(-q)>0.
\tag{19}
\]

For \(a=b=c=d=1\), (16) recovers the ordinary Atiyah cubic and Chern formulas. This is a local wall identity, not a claim that the affine models in (15) are compact Calabi–Yau threefolds.

## Why the intrinsic functional is not the right monotone quantity

The distinction between \(c_Y\) and \(\widehat c_2(Y)\) matters even if the starting singularities are isolated. Take

\[
(a,b;c,d)=(1,5;3,3),\qquad q=-15.
\tag{20}
\]

The old coarse space has one isolated quotient point of type \(\frac15(1,2,2)\). The new coarse space has a curve of transverse \(A_2\) singularities. The divisor is Cartier on both sides, and locally movable on the old side: the two sections \(z^5,w^5\) have only the contracted curve as common base locus.

Equation (16) gives

\[
\Delta(D^3)=75,
\qquad \Delta(\widehat c_2D)=-\frac{22}{3}.
\tag{21}
\]

On the new coarse exceptional curve \(C\), the transformed divisor has degree five. Its intrinsic-versus-orbifold correction is

\[
\left(3-\frac13\right)D^+C
=\frac{40}{3}.
\]

The old side has no singular-curve correction. Therefore the localized intrinsic change is

\[
\Delta c_Y(D)=-\frac{22}{3}+\frac{40}{3}=6>0.
\tag{22}
\]

Thus a directed canonical flop can have an unfavorable intrinsic local Chern change when it creates a singular curve. No global compactification or counterexample to movable Chern nonnegativity is claimed. The calculation rules out treating favorable intrinsic local monotonicity as an automatic replacement for shared compensation.

## The conditional orbifold route

The subsequent [complete-intersection wall theorem](general-joint-chern-cost-selection.md) extends the positive-cost calculation to arbitrarily many coordinate and equation weights, including a finite nonreduced neutral fixed scheme. Smallness and the full Jacobian rank force a positive aggregate difference of squared weights. A proper virtual-localization hypothesis identifies its residue with the actual orbifold change. The theorem does not establish that every canonical wall has this presentation or preserves quotient singularities.

Suppose a rational effective movable divisor \(D\) on a projective canonical Calabi–Yau threefold admits a finite directed MMP to a nef divisor, with all intermediate varieties having quotient singularities and every contracted germ governed by (16). Then summing the strictly positive costs (19), and using nef orbifold Chern nonnegativity at the endpoint, gives

\[
\widehat c_2(Y)D\ge0.
\tag{23}
\]

If equality holds, the MMP has no nontrivial directed step, so \(D\) was already nef. At an initial isolated quotient target, \(c_Y=\widehat c_2(Y)\). More generally they agree on the annihilator of the initial singular curves. Thus this conditional route gives positivity and the rational equality-to-nef implication on that constrained cone.

If the same type of history is available for every rational movable generator on an initial isolated quotient target, continuity extends positivity to its whole closed movable cone. This uses approximation in the whole cone, followed by restriction to any retained curve-annihilator conditions; it does not assume effective approximation within those conditions.

The hypotheses about local models and intermediate quotient singularities are not consequences established here. General orbifold curve-counting statements cannot simply be substituted for them. Together with the missing inequality (13), they describe the precise remaining alternatives: prove a global shared compensation bound on the compatible endpoint, or establish a positive orbifold Chern wall formula for the arbitrary canonical flops arising from the movable-divisor program.
