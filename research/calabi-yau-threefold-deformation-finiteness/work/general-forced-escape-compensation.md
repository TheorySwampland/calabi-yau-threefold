# Shared compensation for canonical quotient targets

Date: 2026-10-27. Status: orbifold Chern nonnegativity on the whole closed movable cone of an initial canonical quotient target, using a universal-cluster transform of its symmetric cotangent tower. This gives intrinsic Chern nonnegativity on the original singular-curve annihilator. A full-exceptional-endpoint refinement and an exact ADE surface charge retain the complete shared compensation. A relative example shows why the endpoint ADE contribution cannot be omitted. These deductions await independent mathematical review. Arbitrary nonquotient initial points and equality-to-nef remain separate.

## Result

Let \(Y\) be a projective Gorenstein Calabi–Yau threefold with quotient singularities at every point, admitting a smooth strict projective crepant resolution. Quotient singular curves and their quotient enhancement points are allowed. For the proof choose the global canonical-stack Hilbert resolution \(f:X\to Y\). Let \(D\) be a rational effective movable divisor class on \(Y\), and write

\[
L=f^*D=P_0+N,\qquad N=N_\sigma(L).
\tag{FE1}
\]

Use the finite directed smooth-flop history for \(P_0\) from [canonical compensation](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class). The common endpoint can be chosen as

\[
X\dashrightarrow X_r\xrightarrow{g}T,\qquad
P_r=g^*\beta,
\tag{FE2}
\]

where \(\beta\) is rational and nef, and the exceptional divisors of \(g\) are exactly the strict transforms of **all** exceptional divisors of \(f\), including those whose coefficient in \(N\) is zero. The proof of this refinement is below.

Let \(S\) be the total half-Chern cost of the directed smooth history. At each singular curve \(C\subset T\), let \(G_C\subset\mathrm{SL}_2\) be its generic transverse group and let \(r_C\) be the number of exceptional curves in the corresponding geometric minimal resolution. Then

\[
\boxed{
\widehat c_2(Y)D\ge \widehat c_2(T)\beta,
}
\tag{FE3}
\]

or equivalently, by the [exact shared Chern identity](general-shared-exceptional-selection.md#the-exact-shared-chern-identity),

\[
\boxed{
c_2(X)N+2S+
\sum_{C\subset T}\left(r_C+1-\frac1{|G_C|}\right)\beta C
-\sum_{\Gamma\subset Y}
\left(r_\Gamma+1-\frac1{|G_\Gamma|}\right)D\Gamma
\ge0.
}
\tag{FE4}
\]

Each sum counts a complete transverse ADE configuration once per singular image curve. This is a joint inequality. On the retained annihilator \(D\Gamma=0\), its initial sum vanishes. It neither assumes a nonnegative initial logarithmic pairing nor asserts that \(c_2(X)N+2S\) is nonnegative.

Nef orbifold Chern nonnegativity makes the right side of (FE3) nonnegative. Approximating in the whole movable cone therefore gives

\[
\boxed{
\widehat c_2(Y)D\ge0,\qquad
c_Y(D)\ge
\sum_{\Gamma\subset Y}
\left(r_\Gamma+1-\frac1{|G_\Gamma|}\right)D\Gamma
\quad
(D\in\overline{\operatorname{Mov}}(Y)).
}
\tag{FE5}
\]

In particular \(c_Y(D)\ge0\) on the whole closed movable cone intersected with the original singular-curve annihilator. The finite history is used for rational effective approximants; no finite history is asserted for an arbitrary real boundary class. The intrinsic and orbifold functionals are resolution independent, so this conclusion applies to any given smooth crepant resolution.

The stronger endpoint comparison (FE3) uses a history starting on the Hilbert resolution that carries the universal-cluster bundles. It is not declared for every prescribed history on another resolution. For an initial target with only isolated quotient points, the elementary reflexive-pullback variant below does prove (FE3) for an arbitrary prescribed smooth crepant resolution and its full-exceptional endpoint. The complete tower and surface proof is in [the canonical escape-cost note](general-canonical-escape-cost.md).

## A full exceptional endpoint

Put \(E=\operatorname{Exc}(f)_{\mathrm{red}}\). Since \(D\) is movable, every component of \(N_\sigma(f^*D)\) is \(f\)-exceptional. The birational additivity formula is

\[
N_\sigma(f^*D+F)=N_\sigma(f^*D)+F
\quad\text{for every effective }f\text{-exceptional }F.
\tag{FE6}
\]

One precise source is [Liu–Meng–Xie, *Minimal model program for algebraically integrable foliations on klt varieties*, Lemma 2.24(1), printed p. 3226](https://doi.org/10.1112/S0010437X25102807). The lemma is a statement about the ordinary divisorial \(\sigma\)-function; it does not require a foliation for this application.

There is also a direct explanation of the exceptional shift. For a big rational divisor \(B\) downstairs and divisible \(m\),

\[
H^0(X,mf^*B+mF)=H^0(Y,mB).
\tag{FE7}
\]

Indeed an effective divisor in the left system pushes to an effective member downstairs; pulling it back shows that its exceptional order is the original pullback order plus the coefficient of \(mF\). The big-divisor asymptotic multiplicities therefore shift by \(F\). Taking a limit along a big pullback \(f^*H\) gives (FE6) for pseudoeffective \(D\).

Apply (FE6) with \(F=E\). The positive part of \(L+E\) is the same \(P_0\), while its exact negative part is \(N+E\). Follow the same directed \(P_0\)-history to its nef endpoint. The [common-endpoint theorem](general-shared-exceptional-selection.md#contracting-every-fixed-component), applied there to \(P_r+(N+E)_r\), contracts every component of \(E_r\) by a \(P_r\)-trivial program. Its smooth crepant refinement is also \(P_r\)-trivial, so it changes no Chern cost.

This proves (FE2). It works for an arbitrary crepant initial contraction, including one with singular curves. Its use in (FE3) is that the cotangent tower differs from the ordinary symmetric cotangent sheaf only along divisors which the final \(g\) contracts. No commutation of symmetric powers with divisorial reflexive pullback is used.

## Why the asymptotic tower pays the initial defect

Let \(\mathcal Y\) be the smooth canonical stack of \(Y\). The global Hilbert resolution carries its universal cluster correspondence
\[
X\xleftarrow{p}\mathcal Z\xrightarrow{q}\mathcal Y.
\]
It is compatible with the ordinary \(G\)-Hilbert construction in quotient charts by [Chen–Tseng, *A note on derived McKay correspondence*, Theorem 1.1, Lemma 2.2, and Proposition 2.3](https://arxiv.org/pdf/math/0609737). In dimension three the required fiber-product bound is at most four: a two-dimensional exceptional fiber occurs only over a point. Thus the distinguished Hilbert component is smooth and crepant.

The family over \(X\) is a tame family of zero-dimensional stacks. It need not be a representable finite morphism. On a quotient chart, its covering cluster is finite and flat of length \(|G|\); taking invariants is exact. Consequently
\[
\mathcal V_m=\operatorname{Sym}^m\Omega_{\mathcal Y},\qquad
\mathcal B_m=p_*q^*\mathcal V_m,\qquad
r_m=\binom{m+2}{2},\qquad
a_m=\binom{m+3}{4}
\tag{FE8}
\]
defines an actual vector bundle \(\mathcal B_m\) of rank \(r_m\) on \(X\). Away from \(E\), it is the usual symmetric cotangent bundle. The kernel is fixed as \(m\) varies.

The two needed estimates are
\[
-\operatorname{ch}_2(\mathcal B_m)f^*D
=a_m\widehat c_2(Y)D+O(m^2),
\tag{FE9}
\]
for every fixed rational Cartier \(D\), and
\[
\left|\operatorname{ch}_2(\mathcal B_m)N\right|=O(m^3).
\tag{FE10}
\]
The latter improves to \(O(m^2)\) on exceptional primes mapping to points. These estimates do not assume a product neighborhood along a singular curve.

Here is a support argument for (FE10). For an exceptional prime \(A\subset X\), use the rational \(K\)-class
\[
\alpha_A=\frac12\bigl([\mathcal O_X(A)]-[\mathcal O_X(-A)]\bigr).
\]
It is supported on \(A\) and has \(\operatorname{ch}(\alpha_A)=A+A^3/6\). Push the universal kernel tensored with \(p^*\alpha_A\) to a fixed perfect complex \(\mathcal W_A\) on the smooth stack \(\mathcal Y\). Its support lies over \(f(A)\), of dimension at most one. The equality of Euler pairings is
\[
\chi(X,\mathcal B_m\otimes\alpha_A)
=\chi(\mathcal Y,\mathcal V_m\otimes\mathcal W_A).
\]
Orbifold Riemann–Roch on this support uses only weighted rank and weighted first Chern character of \(\mathcal V_m\). Their Chern-root sums contain \(r_m\) terms; the coefficients of a degree-one term have absolute value at most \(m\). The right side is therefore \(O(mr_m)=O(m^3)\), or \(O(r_m)\) for point support.

Ordinary Riemann–Roch on the smooth Calabi–Yau \(X\) gives
\[
\chi(X,\mathcal B_m\otimes\alpha_A)
=\operatorname{ch}_2(\mathcal B_m)A
+r_m\left(\frac{A^3}{6}+\frac{c_2(X)A}{12}\right).
\]
There is no first Chern cross term because \(\operatorname{ch}_2(\alpha_A)=0\). This proves (FE10) by linearity in the fixed negative coefficients.

For (FE9), use the same odd insertion for \(L=f^*D\). The fixed perfect complex \(Rq_*\mathcal O_{\mathcal Z}\) equals \(\mathcal O_{\mathcal Y}\) off the singular locus, so it has rank one and zero first Chern class. In the identity sector, the degree-two symmetric-power formula
\[
-\operatorname{ch}_2(\mathcal V_m)=a_m\widehat c_2(Y)
\]
is the only term of order \(m^4\). All nonidentity inertia sectors have dimension at most one. The pulled-back Cartier odd insertion has weighted rank zero, so those sectors see only the weighted rank of \(\mathcal V_m\), which is \(O(r_m)\). Ordinary Riemann–Roch upstairs removes only further rank terms. This proves (FE9). The companion note supplies the full orbifold Riemann–Roch formulation and the source for that transformation.

The [smooth reflexive transport theorem](general-reflexive-flop-compensation.md#result) applies to each \(-\operatorname{ch}_2(\mathcal B_m)\), giving nonnegative costs along the entire history. At the endpoint, the reflexive pushforward of the transformed \(\mathcal B_m\) is \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\): they agree off the full exceptional divisor, and reflexivity identifies them across codimension two.

The remaining endpoint inequality is
\[
-\operatorname{ch}_2(\mathcal B_{m,r})P_r
\ge a_m\widehat c_2(T)\beta.
\tag{FE11}
\]
It follows from an exact surface Riemann–Roch comparison. A general ample surface in \(T\) avoids its finitely many nonquotient points and meets only generic Du Val strata. Its pullback is a crepant surface resolution. The determinant difference of the bundle upstairs is exceptional and has zero intersection with the canonical class. The cohomological width and height are nonnegative. The remaining local orbifold term has the form
\[
\delta_G(V)=\frac1{|G|}
\sum_{g\ne1}
\frac{\operatorname{tr}(g\mid V)}
     {2-\operatorname{tr}(g\mid\mathbb C^2)}.
\tag{FE12}
\]
Every denominator is a positive real number because \(G\subset\mathrm{SL}_2\). Since the real part of a finite-group character is at most its rank,
\[
\delta_G(V)-\operatorname{rk}(V)\delta_G(\mathcal O)\le0.
\tag{FE13}
\]
Thus this term also has the favorable sign in the upstairs-minus-orbifold negative-second-character comparison. The formula and its normalization are supplied by [Lim–Rota, *Riemann–Roch coefficients for Kleinian orbisurfaces*, equations (4), (7), and Proposition 3.6](https://arxiv.org/pdf/2103.10767v2#page=4). Ample approximation gives (FE11) for nef \(\beta\).

Combining (FE9)–(FE11) yields
\[
a_m\widehat c_2(Y)D
\ge a_m\widehat c_2(T)\beta-O(m^3).
\tag{FE14}
\]
Since \(a_m\) has order \(m^4\), this proves (FE3). The initial defect is controlled after normalization by a tower whose bulk Chern coefficient grows faster. It need not have a favorable sign at any fixed value of \(m\).

## A canonical-wall consequence

The [wall corollary](general-canonical-escape-cost.md#orbifold-monotonicity-at-a-canonical-wall) proves nonnegative orbifold Chern change for an arbitrary projective canonical flop whose old side satisfies the quotient and resolution hypotheses:
\[
Y\to Z\leftarrow Y^+,\qquad
-D\text{ old relatively ample},\quad
D^+\text{ new relatively ample}
\quad\Longrightarrow\quad
\widehat c_2(Y)D-\widehat c_2(Y^+)D^+\ge0.
\]
The new side may have isolated nonquotient canonical points. Add a sufficiently positive divisor from \(Z\) so that the transformed divisor is ample on \(Y^+\), apply (FE3) using that ample model, and cancel the equal common-base pairings. The full-exceptional endpoint maps to \(Y^+\) by a small morphism, so its orbifold pairing against the pulled-back ample divisor agrees with that on \(Y^+\).

This supplies a target-level joint charge without a local complete-intersection presentation. Strict wall cost is not proved. The intrinsic functional still has the extra singular-curve correction and need not be monotone, as the next relative example shows.

## An isolated-source variant on any resolution

If \(Y\) has only isolated quotient points, no Hilbert-resolution choice is needed. For an arbitrary smooth crepant \(f:X\to Y\), use instead
\[
\mathcal F_m=
\bigl(f^*\operatorname{Sym}^{[m]}\Omega_Y^{[1]}\bigr)^{**}.
\]
Near an isolated quotient point \(\mathbb C^3/G\), the reflexive cotangent symmetric-power module decomposes into the finitely many covariant modules of irreducible \(G\)-representations. The sum of their multiplicities is \(O(r_m)\). Its reflexive pullback is therefore a direct sum of fixed reflexive modules with total multiplicity \(O(r_m)\), proving
\[
\left|\operatorname{ch}_2(\mathcal F_m)N\right|=O(m^2).
\]
The total pullback \(L\) is null on the full exceptional support, so its bulk identity is exact:
\[
-\operatorname{ch}_2(\mathcal F_m)L=a_m c_Y(D)
=a_m\widehat c_2(Y)D.
\]
The same smooth transport and endpoint surface argument proves (FE3) for this prescribed resolution and history.

These are the actual reflexive pullbacks of the symmetric-power modules. Replacing them by \(\operatorname{Sym}^{[m]}(f^{[*]}\Omega_Y^{[1]})\) changes the divisorial lattice and is not used.

## An actual relative negative raw ledger

The endpoint term in (FE4) is essential. The unfavorable intrinsic wall in [the shared-endpoint note](general-shared-exceptional-selection.md#why-the-intrinsic-functional-is-not-the-right-monotone-quantity) can be realized by an exact relative negative part and a complete one-flop smooth history.

Let \(\mathbb G_m\) act on coordinates \((x,y,z,w)\) with weights

\[
(1,5,-3,-3),
\tag{FE15}
\]

and let \(Z\) be the affine invariant quotient. The positive chamber \(Y_+\) has one isolated quotient point of type \(\frac15(1,2,2)\). In its lattice

\[
\Lambda=\mathbb Z^3+\mathbb Z\frac{(1,2,2)}5
\]

use

\[
a=(1,0,0),\quad b=(0,1,0),\quad c=(0,0,1),
\quad d=\frac{(-1,3,3)}5,
\]
\[
s=\frac{(3,1,1)}5,\qquad t=\frac{(1,2,2)}5.
\tag{FE16}
\]

The smooth crepant subdivision has maximal cones

\[
bct,\quad abs,\quad bst,\quad acs,\quad cst,\quad bcd.
\tag{FE17}
\]

All have determinant of absolute value \(1/5\). Subdivide first at \(t\), then at \(s\) on the edge \(at\); this also proves projectivity. The relations \(a+t=2s\) and \(b+c+s=3t\) identify its proper exceptional divisors as

\[
S\simeq\mathbb F_3,\qquad T\simeq\mathbb P^2,
\]

meeting along the negative section of \(S\) and a line of \(T\).

Take the coarse Cartier character \(-15\), and put \(L=\pi^*\mathcal O_{Y_+}(-15)\). A monomial section of \(mL\) has

\[
u+5v-3p-3q=-15m,\qquad u,v,p,q\ge0,
\]
\[
\operatorname{ord}_S
=\frac{3u+p+q}{5}
=m+\frac{2u+v}{3},
\qquad
\operatorname{ord}_T
=\frac{u+2p+2q}{5}
=2m+\frac{u+2v}{3}.
\tag{FE18}
\]

Both minima are attained by \(z^{5m}\) and by \(w^{5m}\). These sections have no common prime divisor downstairs. Therefore the complete relative section module gives

\[
\boxed{N_\sigma(L;X/Z)=S+2T,\qquad P=L-N\sim5D_b.}
\tag{FE19}
\]

The relative big-divisor identification with the \(\sigma\)-part is the same one used in [the earlier actual toric obstruction](general-relative-initial-defect-obstruction.md#the-exact-relative-fixed-part).

There is one ordinary directed flop: replace \(bc\) by \(td\), using

\[
b+c=t+d,\qquad PC=-5.
\tag{FE20}
\]

It is projective over \(Z\). For example, \(-2S-T+D_d\) has degree zero precisely on \(bc\), and has positive degrees \(10,3,3,1,1,1\) on the other internal walls \(as,bs,cs,st,bt,ct\).

The resulting fan is

\[
abs,\quad bst,\quad btd,\quad acs,\quad cst,\quad ctd.
\tag{FE21}
\]

Since \(s=(2a+d)/3\) and \(t=(a+2d)/3\), it is the crepant resolution of the negative chamber \(Y_-\). Its two exceptional divisors resolve the transverse \(A_2\) singularity along the coarse exceptional curve \(C_-\simeq\mathbb P^1\). The final positive part is the pullback of \(\mathcal O_{Y_-}(-15)\), whose degree on \(C_-\) is five.

The initial numerical data are exactly

\[
S^3=8,\quad T^3=9,\quad S^2T=1,\quad ST^2=-3,
\quad c_2S=-4,\quad c_2T=-6.
\]

Hence

\[
\boxed{c_2N=-16,\qquad S_{\mathrm{half}}=5,
\qquad c_2N+2S_{\mathrm{half}}=-6<0.}
\tag{FE22}
\]

The full endpoint ADE contribution is

\[
\left(3-\frac13\right)\cdot5=\frac{40}{3},
\]

so the complete shared correction is

\[
\boxed{-6+\frac{40}{3}=\frac{22}{3}>0.}
\tag{FE23}
\]

The full-boundary logarithmic calculation is consistent with this. Its initial value is \(N\Theta_{S+T}=-1\), and the one ordinary cost is \(20/3\). At the endpoint, the matrix is

\[
\bigl(P_rE_{i,r}E_{j,r}\bigr)
=
\begin{pmatrix}-10&5\\5&-10\end{pmatrix}
=-5\,\mathrm{Cartan}(A_2),
\tag{FE24}
\]

which gives an endpoint logarithmic excess of \(5/3\) over the orbifold pairing. Thus \(-1+20/3+5/3=22/3\).

These are proper-support and localized differences on a noncompact relative Calabi–Yau model. No compact strict Calabi–Yau embedding or absolute negative-part realization is asserted. The example rules out a raw local compensation inequality under the relative hypotheses, not the projective theorem (FE3).

## Remaining direction

The [escape-moment note](general-escape-moment-budget.md) isolates additional constraints on an ordered ordinary-flop history which are absent from its moment equations. A surviving curve's intersection vector changes by nonnegative integral multiples of crossed-wall vectors. If its positive-part degree becomes negative, it must eventually be contracted and consumes future Chern cost. This gives a future lattice and curve-debt condition. It is useful geometric information, but no arbitrary-support numerical estimate replacing the cotangent tower is claimed.

The universal-cluster proof handles quotient curves and their quotient enhancement points simultaneously. It does not prove an \(O(m^3)\) estimate for the ordinary reflexive-pullback tower on every other chosen resolution. That stronger resolution-specific assertion is unnecessary for (FE5).

At an isolated nonquotient initial point, a smooth canonical stack and its universal-cluster correspondence are unavailable. A possible extension would supply actual reflexive sheaves \(\mathcal B_m\) on a suitable smooth crepant model, with
\[
\begin{gathered}
-\operatorname{ch}_2(\mathcal B_m)f^*D
=a_m\widehat c_2(Y)D+o(a_m),\\
\operatorname{ch}_2(\mathcal B_m)N=o(a_m),
\end{gathered}
\tag{FE25}
\]
whose endpoint reflexive pushforwards are the corresponding symmetric cotangent sheaves. The transport and endpoint arguments would then apply unchanged. No construction satisfying these requirements at arbitrary nonquotient points is supplied.

Finally, the limiting inequality (FE14) does not force individual transport charges to vanish when \(\widehat c_2(Y)D=0\); they can be lower order than \(a_m\). Thus neither rational nor real equality-to-nef follows from the present asymptotic argument alone. The theorem does provide the missing movable orbifold positivity input for any separate strict first-wall argument whose new target remains a quotient threefold.

Continuation on 2026-10-27, thirty-seventh batch: The [isolated LCI extension](general-nonquotient-cotangent-compensation.md) supplies a strict rank-three initial certificate after relative nef preparation, proving positivity and real equality-to-nef for arbitrary intersecting point fibers in that class. Isolated quotient/LCI mixtures also have positivity; general non-LCI starts and quotient equality remain outside that extension.
