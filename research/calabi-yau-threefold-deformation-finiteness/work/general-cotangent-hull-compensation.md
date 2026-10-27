# Cotangent compensation from a finite complete intersection cover

Date: 2026-10-27. Status: a derived extension of whole-movable Chern positivity to arbitrary finite isolated complete intersection quotients, together with a strict initial functional over every genuinely singular cover. The construction descends an actual determinant-normalized cotangent tower from a smooth equivariant resolution of the fiber product. That resolution need not be crepant. Higher direct images and the reflexive hull have favorable curve signs after relative preparation. This bypasses, rather than discards, the quartic finite hull correction of the ordinary codimension-two symmetric module. The deductions await independent mathematical review. Arbitrary canonical germs without such a cover, and the remaining equality contribution from ordinary quotient points, are not settled here.

## Result

Let \(Y\) be a projective canonical threefold with \(K_Y\sim0\), isolated singularities, and a smooth strict projective crepant resolution. Suppose each singular germ has a presentation
\[
(Y,y)\simeq(V,0)/G,
\tag{HC1}
\]
where \(V\) is a normal isolated local complete intersection threefold germ, a smooth germ is allowed, and the finite group \(G\) acts freely on \(V\setminus\{0\}\). No abelian hypothesis is imposed. The cover need not admit a smooth crepant resolution. Then
\[
\boxed{
c_Y(D)=\widehat c_2(Y)D\ge0
\quad\text{for all }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{HC2}
\]
For every rational effective movable \(D\), there is a prepared smooth crepant model and a fixed nonnegative linear functional on its exceptional divisors such that
\[
\boxed{
c_Y(D)\ge\Gamma_f(N)+\widehat c_2(T)\beta
\ge\Gamma_f(N)\ge0.
}
\tag{HC3}
\]
Here \(f^*D=P+N\), and \(T,\beta\) are the full-exceptional endpoint and its nef class. The functional \(\Gamma_f\) is strictly positive on every nonzero effective relatively anti-nef part over a point whose chosen cover \(V\) is singular. It vanishes for the construction with a smooth cover.

Consequently, for a real movable class with \(c_Y(D)=0\), every limiting negative-part coefficient over a singular-cover point vanishes. If every singular point admits a singular cover as in (HC1), then
\[
\boxed{c_Y(D)=0\quad\Longrightarrow\quad D\text{ is nef}.}
\tag{HC4}
\]
In a mixture with ordinary quotient points, only the coefficients over the smooth-cover points remain to be treated by another argument. Neither (HC3) nor (HC4) identifies Chern equality with vanishing of all local symmetric-cotangent depth defects.

## Relative preparation

For a rational effective movable \(D\), the established finite preparation gives
\[
f:X\longrightarrow Y,
\qquad L=f^*D=P+N,
\qquad N\ge0,
\qquad -N\text{ is }f\text{-nef}.
\tag{HC5}
\]
The original singularities are isolated, so every component of \(N\) maps to a point. Relative preparation, the finite list of marked models, and strict positivity of the cube of a nonzero real effective relatively anti-nef point divisor are proved in the [ordinary complete intersection argument](general-nonquotient-cotangent-compensation.md#relative-nef-preparation).

The new proof uses the following supported-square observation. It is valid on an arbitrary smooth point resolution, without a crepancy assumption, so it can be applied after a finite cover and additional blowups.

## An anti-nef point divisor has a positive square form

Let \(h:Z\to W\) be a proper birational morphism from a smooth threefold, an isomorphism off an isolated point. Let \(E_1,\ldots,E_s\) be its exceptional prime divisors, and let
\[
F=\sum_i a_iE_i\ge0,
\qquad -F\text{ is }h\text{-nef}.
\tag{HC6}
\]
All the surfaces in this statement are proper. Set \(M_{ij}=FE_iE_j\). For \(i\ne j\), the intersection \(E_iE_j\) is an effective vertical curve cycle, so \(M_{ij}\le0\). Also
\[
(Ma)_i=F^2E_i\ge0,
\tag{HC7}
\]
because \(-F\) restricts to a nef divisor on the normalization of \(E_i\).

If \(a_i=0\), then \(F|_{E_i}\) is effective while its negative is nef. Its intersection with an ample divisor is both nonnegative and nonpositive, and an effective nonzero curve has positive ample degree. Thus \(F|_{E_i}\) is numerically zero, and the entire \(i\)-th row and column of \(M\) vanish.

On the remaining indices put \(A=\operatorname{diag}(a_i)\) and \(B=AMA\). Its off-diagonal entries are nonpositive, and its row sums are \(a_iF^2E_i\ge0\). For every real vector \(z\),
\[
z^{\mathsf T}Bz
=\sum_{i<j}(-B_{ij})(z_i-z_j)^2
+\sum_i a_iF^2E_i\,z_i^2
\ge0.
\tag{HC8}
\]
Therefore
\[
\boxed{(FE_iE_j)\succeq0.}
\tag{HC9}
\]
The zero-coefficient primes are included. No assumption that every exceptional prime occurs in \(F\), and no simple-normal-crossing assumption, is used.

## A smooth equivariant upper model

Fix one point \(y\) and its cover (HC1). Let \(Z\) be the normalization of the dominant component of \(X\times_YV\). Choose a projective \(G\)-equivariant resolution of \(Z\), isomorphic over its smooth locus. This gives
\[
\begin{array}{ccc}
\widetilde X&\xrightarrow{p}&X\\
\widetilde f\downarrow&&\downarrow f\\
V&\xrightarrow{\pi}&Y.
\end{array}
\tag{HC10}
\]
The map \(p\) factors through the finite normalization \(Z\to X\), is generically finite of degree \(|G|\), and is equivariant for the trivial action on \(X\). The map \(\widetilde f\) is a smooth resolution of \(V\), isomorphic off the origin. The construction exists by functorial resolution: [Bierstone–Milman, *Functoriality in Resolution of Singularities*, Theorem 1.1](https://arxiv.org/pdf/math/0702375#page=2) is functorial for isomorphisms, hence lifts the finite group action, and also applies to analytic germs after shrinking.

There is no assertion that \(\widetilde f\) or \(p\) is crepant. Put
\[
F=p^*N_y,
\tag{HC11}
\]
where \(N_y\) is the part over \(y\). Then \(F\) is effective, supported over the origin of \(V\), and relatively anti-nef: a curve over that origin maps either to a point or to a curve in the original fiber. Consequently (HC9) applies to the full exceptional support of \(\widetilde f\).

The cover is étale on the puncture. The fixed global volume form on \(Y_{\mathrm{reg}}\) pulls back to a \(G\)-invariant trivialization of the canonical bundle on \(V\setminus\{0\}\). This fixes the later descent identification, including the determinant twist.

## The complete intersection charge upstairs

Define the actual rank-three reflexive sheaf
\[
B=(\widetilde f^*\Omega_V^1)^{**}.
\tag{HC12}
\]
It need not be locally free. Its nonfree locus is finite because \(\widetilde X\) is a smooth threefold.

Write a minimal local complete intersection embedding as \(V\subset\mathbb C^{c+3}\), defined by \(c\) equations. The conormal gradients give
\[
\mathcal O_{\widetilde X}^{c}
\longrightarrow\mathcal O_{\widetilde X}^{c+3}.
\]
Saturate their image to a rank-\(c\) sheaf \(K\), and put \(Q=\mathcal O^{c+3}/K\). At every exceptional discrete valuation ring the torsion-free ordinary differential pullback is this quotient, so \(Q^{**}=B\). A saturated flag of the first \(i\) gradient columns has rank-one quotients with line hulls \(\mathcal O(J_i)\). These divisors are exceptional. Off the origin all the conormal columns are independent, so every curve defect of this flag is vertical. If \(Z_i\) are those effective curve defects and \(Z_0=[B/Q]_2\), then
\[
-\operatorname{ch}_2(B)
=\frac12\sum_{i=1}^{c}J_i^2-\sum_{i=0}^{c}Z_i,
\qquad
J:=\sum_iJ_i=-c_1(B).
\tag{HC13}
\]
This is the same saturated conormal calculation as in the [ordinary complete intersection proof](general-nonquotient-cotangent-compensation.md#the-saturated-conormal-flag). It depends on the complete intersection presentation and the supported-square sign, not on the canonical class of \(\widetilde X\).

By (HC9) and relative anti-nefness,
\[
\Theta(B)F
:=\left(-\operatorname{ch}_2(B)+\frac16c_1(B)^2\right)F
\ge\frac16FJ^2\ge0.
\tag{HC14}
\]
The stronger sum of square terms in (HC13) is retained implicitly; the displayed lower bound is enough for strictness.

If \(V\) is singular, \(J\) is effective with strictly positive coefficient on every exceptional prime. Its coefficient is the valuation of the ideal of maximal Jacobian minors. All these minors vanish at the origin in a minimal singular complete intersection embedding, and every exceptional divisor is centered at that origin.

If \(N_y\ne0\), the point-fiber cube lemma gives \(N_y^3>0\). Projection formula then gives
\[
F^3=|G|N_y^3>0.
\tag{HC15}
\]
Each \(F^2E_i\) is nonnegative. Since \(F^3>0\) and every coefficient of \(J\) is positive, \(F^2J>0\). The Cauchy inequality for the positive semidefinite form (HC9) gives
\[
(F^2J)^2\le F^3\,FJ^2,
\qquad
\boxed{\Theta(B)F>0.}
\tag{HC16}
\]
This also holds for real coefficient limits. If \(V\) is smooth, \(B\) is the trivial cotangent pullback and \(\Theta(B)=0\); no strict contribution is obtained from that cover.

## A determinant-normalized actual tower

For positive \(m\) divisible by three, form
\[
A_m=
\left(\operatorname{Sym}^mB\otimes(\det B)^{-m/3}\right)^{**},
\qquad
r_m=\binom{m+2}{2},
\qquad
a_m=\binom{m+3}{4}.
\tag{HC17}
\]
The natural equivariant structure of \(B\) determines those of the line twist and \(A_m\). In codimension at most two, the rank-three symmetric-character identity gives
\[
c_1(A_m)=0,
\qquad
-\operatorname{ch}_2(A_m)=a_m\Theta(B).
\tag{HC18}
\]
Reflexive hulls can change the point class but do not change this identity. The chosen volume form identifies \(A_m\) on the puncture with \(\operatorname{Sym}^m\Omega_V^1\), equivariantly.

Unlike the ordinary module \(\operatorname{Sym}^{[m]}\Omega_V^1\), this tower is built after taking the rank-three cotangent pullback. It is an actual reflexive sheaf on the smooth upper model. Its purpose is to produce an actual extension of the correct punctured tower on \(X\), not to assert that symmetric power commutes with divisorial pullback.

## Equivariant odd Riemann–Roch

Temporarily scale the rational divisor \(N_y\) so that it is integral. Let
\[
\alpha_{N_y}=\frac{\mathcal O_X(N_y)-\mathcal O_X(-N_y)}2,
\qquad
\operatorname{ch}(\alpha_{N_y})=N_y+\frac16N_y^3.
\tag{HC19}
\]
This is a rational virtual class with proper support in the fiber. Its pullback is \(\alpha_F\). The equivariant action on each of its two pulled-back line bundles has trivial stabilizer character, since the bundles come from \(X\).

Set \(\mathcal K_m=(Rp_*A_m)^G\), a virtual coherent class of rank \(r_m\) on \(X\). Projection formula and averaging over \(G\) give
\[
\chi_X(\mathcal K_m\alpha_{N_y})
=\frac1{|G|}\sum_{g\in G}
\operatorname{Tr}\!\left(g,\chi_{\widetilde X}(A_m\alpha_F)\right).
\tag{HC20}
\]
This may equivalently be calculated on the smooth quotient stack \([\widetilde X/G]\). The fixed-locus formula used here is [Edidin, *Riemann–Roch for Deligne–Mumford stacks*, Theorem 4.19 and Corollary 5.3](https://arxiv.org/pdf/1205.4742#page=21), applied with proper support; the latter supplies the relative formula for a proper map from the quotient stack to \(X\). Reflexive sheaves on the smooth space have perfect classes; the formula is additive on those classes.

For the identity element, (HC18) and ordinary Riemann–Roch give
\[
\chi_{\widetilde X}(A_m\alpha_F)
=-a_m\Theta(B)F
+r_m\left(\frac16F^3+
\frac1{12}(c_1(\widetilde X)^2+c_2(\widetilde X))F\right).
\tag{HC21}
\]
The possible noncrepancy of \(\widetilde X\) occurs only in the displayed rank term, which is \(O(m^2)\). There is no \(c_1(A_m)\)-term.

For \(g\ne1\), its fixed locus has dimension at most two: the action is faithful on the puncture. On a fixed surface the restriction of \(B\), away from its finitely many nonfree points, splits into eigensubbundles. The symmetric monomials and the determinant twist give the elementary bounds
\[
\operatorname{ch}_0^g(A_m)=O(m^2),
\qquad
\operatorname{ch}_1^g(A_m)=O(m^3).
\tag{HC22}
\]
Indeed there are \(r_m\) monomials, their eigenvalues have absolute value one, and the absolute sum of their first Chern coefficients is bounded by a constant times \(mr_m\). The fixed normal-bundle denominator and Todd factor are independent of \(m\).

The rank-zero factor \(\alpha_F\) begins in degree one on every fixed component because its stabilizer character is trivial. Therefore a fixed surface uses only (HC22), a fixed curve uses only \(\operatorname{ch}_0^g\), and a fixed point contributes zero. Point singularities of the reflexive sheaf can only change classes supported at points of the fixed locus; they cannot enter the degrees that remain after multiplication by \(\alpha_F\). Hence the complete nonidentity contribution is \(O(m^3)\).

On the smooth crepant \(X\), odd Riemann–Roch has the form
\[
\chi_X(\mathcal K_m\alpha_{N_y})
=\operatorname{ch}_2(\mathcal K_m)N_y
+r_m\left(\frac16N_y^3+\frac1{12}c_2(X)N_y\right).
\]
Combining it with (HC20)–(HC22) proves
\[
\boxed{
-\operatorname{ch}_2(\mathcal K_m)N_y
=a_m\Gamma_{f,y}(N_y)+O(m^3),
\qquad
\Gamma_{f,y}(N_y)=\frac1{|G|}\Theta(B)p^*N_y.
}
\tag{HC23}
\]
The functional is fixed and linear once the prepared model and upper resolution are fixed. By (HC14) and (HC16), it is nonnegative, and strictly positive for every nonzero part over a singular cover. The error statement is made for a fixed divisor; no interchange of its limit with a changing-model limit is needed.

## Passing from the derived class to an actual sheaf

Define
\[
P_m=(p_*A_m)^G,
\qquad H_m=P_m^{**}.
\tag{HC24}
\]
The sheaf \(P_m\) is torsion-free. It is locally free off the original point fiber by étale descent, and it agrees there with the prescribed symmetric-cotangent tower. Thus \(H_m/P_m\) has only vertical curve and point support.

Factor \(p\) as a resolution followed by a finite map. Its positive-dimensional fibers lie over subsets of codimension at least two in \(X\). Accordingly \(R^1p_*A_m\) has support of dimension at most one, and \(R^2p_*A_m\) has only point support. All these supports are over \(y\). Taking invariants is exact. The second Chern character identity is therefore
\[
\begin{aligned}
-\operatorname{ch}_2(H_m)N_y
={}&-\operatorname{ch}_2(\mathcal K_m)N_y\\
&-N_y[(R^1p_*A_m)^G]_2
-N_y[H_m/P_m]_2\\
\ge{}&-\operatorname{ch}_2(\mathcal K_m)N_y.
\end{aligned}
\tag{HC25}
\]
Both displayed curve cycles are effective and vertical. This is the [finite-cover pushforward correction](general-local-depth-chern-charge.md#finite-cover-pushforward-correction). It retains all higher-image and hull terms; it does not require local freeness of \(A_m\).

Equations (HC23) and (HC25) give the actual initial estimate
\[
\boxed{
-\operatorname{ch}_2(H_m)N_y
\ge a_m\Gamma_{f,y}(N_y)-O(m^3).
}
\tag{HC26}
\]
The sheaf \(H_m\) is a newly constructed lattice. No equality with \((f^*\operatorname{Sym}^{[m]}\Omega_Y^1)^{**}\) is claimed or needed. Its agreement with that tower on the regular puncture is the matching condition used in the bulk and endpoint arguments.

## Global compensation and real equality

Carry out (HC10)–(HC24) independently near the finitely many singular points. On the overlap with the complement of their fibers, each \(H_m\) has its specified identification with \(\operatorname{Sym}^m\Omega_X^1\). These identifications glue the local sheaves to an actual global reflexive sheaf, again denoted \(H_m\). For analytic quotient germs this is analytic coherent gluing on the projective \(X\), followed by GAGA. A global quasi-étale cover of \(Y\) is not required.

Let
\[
\Gamma_f(N)=\sum_y\Gamma_{f,y}(N_y).
\tag{HC27}
\]
The initial estimate sums to \(-\operatorname{ch}_2(H_m)N\ge a_m\Gamma_f(N)-O(m^3)\). Since all original singularities are isolated, the global bulk identity is exact:
\[
-\operatorname{ch}_2(H_m)L=a_mc_Y(D).
\tag{HC28}
\]
Every difference from the smooth symmetric-cotangent Chern character is supported over point fibers and pairs trivially with \(L=f^*D\).

Follow the finite \(P\)-directed smooth-flop history and contract the full original exceptional support at its endpoint, obtaining \(g:X_r\to T\) and \(P_r=g^*\beta\). The determinant of \(H_m\) is exceptional. The final reflexive pushforward is \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\), by codimension-one agreement. The [smooth reflexive transport formula](general-reflexive-flop-compensation.md#result) and the [Du Val endpoint charge](general-canonical-escape-cost.md#a-nonnegative-charge-on-a-du-val-surface-resolution) give
\[
a_m\bigl(c_Y(D)-\widehat c_2(T)\beta\bigr)
=-\operatorname{ch}_2(H_m)N+Q_m+R_m,
\qquad Q_m,R_m\ge0.
\tag{HC29}
\]
The ADE contribution is retained inside \(R_m\), and isolated nonquotient endpoint points are allowed. Divide (HC29) by \(a_m\asymp m^4\), let \(m\to\infty\) through multiples of three, and use (HC26). This proves (HC3). Rational approximation then proves (HC2) on the whole closed movable cone.

For real equality, approximate \(D\) by rational effective movable \(D_\nu\). The finite preparation theorem permits a subsequence on one smooth model \(f\); the negative coefficients are bounded. Pass to a coefficient limit \(N_\nu\to F_0\ge0\), with \(-F_0\) relatively nef. The inequality already proved for each \(D_\nu\) gives
\[
0\le\Gamma_f(N_\nu)\le c_Y(D_\nu)\longrightarrow0,
\qquad\Gamma_f(F_0)=0.
\tag{HC30}
\]
Strictness (HC16) makes the part of \(F_0\) over every singular-cover point zero. If all the singular covers are singular, then \(F_0=0\). Hence \(f^*D\) is a limit of the movable positive parts and has zero smooth Chern pairing. The smooth movable zero-Chern theorem makes \(f^*D\), and therefore \(D\), nef. This proves (HC4) without assuming continuity of the divisorial Zariski decomposition.

The usual ample-shift argument also gives non-strict orbifold Chern monotonicity at a projective canonical wall whose old target has the singularity types (HC1). The new target need not remain in that class. No strict wall claim is inferred solely from the existence of a singular cover at a point with zero fixed coefficient.

## Why the ordinary hull shortcut remains invalid

The new actual tower avoids a concrete obstruction in the ordinary symmetric module. A three-dimensional rational isolated complete intersection has embedding dimension at most five, without a weighted-homogeneous hypothesis; see [Chen–Xie–Yau–Yau–Zuo, Theorem 4.4](https://archive.ymsc.tsinghua.edu.cn/pacm_download/59/11166-Shing-Tung_Yau_345.pdf#page=9). A finite quasi-étale cover of a canonical germ is canonical, hence rational. Thus the additional singular cover case beyond hypersurfaces has embedding codimension two. The proof above does not use a classification of those germs.

For such a minimal codimension-two ring \(R\), let \(S_m=\operatorname{Sym}^m\Omega_R^1\), \(M_m=S_m^{**}\), and \(C_m=M_m/S_m\). For \(m\ge2\), the actual minimal symmetric Koszul resolution has length two. Its last free rank is \(\binom{m+2}{4}\). The module \(S_m\) has depth one, while local duality identifies the finite hull correction as
\[
C_m^\vee=\operatorname{Ext}^2_R(S_m,R),
\qquad
\dim\operatorname{Soc}(C_m)=\binom{m+2}{4}.
\tag{HC31}
\]
This quartic socle is not a computation of the number of generators of either \(C_m\) or \(M_m\). The exact Tor sequence can cancel generators when \(S_m\subset M_m\). The [reflexive complete intersection tower note](general-reflexive-lci-tower.md#the-quartic-hull-correction) retains that distinction and gives an actual maximal Cohen–Macaulay replacement.

Even virtual cancellation of the ambient Koszul ranks does not remove the saturation corrections. For a pulled-back three-term complex, write \(H_2\to H_1\to H_0\) for its reflexive terms, \(K_2\) and \(K_1\) for the saturated images, and \(A_1=(H_1/K_2)^{**}\). Let \(T_2=K_2/H_2\), \(T_1=K_1/A_1\), let \(W_1\) and \(W_0\) be the two codimension-two hull widths, and let \(Q_{\mathrm h}\) be the divisorial lattice change from \(S_m\) to its downstairs reflexive hull. At codimension one, right exactness over a discrete valuation ring identifies the actual ordinary final pullback. Additivity gives
\[
\begin{aligned}
-\operatorname{ch}_2(B_m^{\mathrm{ref}})
={}&-\operatorname{ch}_2(H_0-H_1+H_2)\\
&+\operatorname{ch}_2(T_1)-\operatorname{ch}_2(T_2)
-\operatorname{ch}_2(Q_{\mathrm h})+W_1-W_0.
\end{aligned}
\tag{HC32}
\]
The signed terms in the second line need not vanish. In particular, a finite downstairs correction can change an exceptional divisorial lattice, and an alternating virtual rank calculation is not an actual-sheaf estimate.

There is a useful but insufficient character cancellation. For tangent representation \(A\) of dimension five and equation representation \(W\) of dimension two, the virtual Koszul character has generating function
\[
\sum_m\operatorname{Tr}(g,v_m)t^m
=\frac{\det(1-tg|_W)}{\det(1-tg|_A)}.
\tag{HC33}
\]
At the identity the coefficients are quadratic. If every nonidentity element is nonscalar on \(A\), each remaining pole has order at most four, so every virtual irreducible multiplicity is \(O(m^3)\). This is only a virtual estimate under the stated extra hypothesis. It does not bound the second line of (HC32), and no claim that the nonscalar condition is automatic is used. The successful proof instead obtains its subquartic nonidentity contribution on the smooth upper model, where the odd factor forces the fixed-locus degree drop.

## What depth and finite width do not measure

The [local depth and Chern charge note](general-local-depth-chern-charge.md#exact-depth-bridge) gives an exact duality relation for an ordinary full reflexive pullback \(B=(f^*M)^{**}\):
\[
\ell\operatorname{Ext}^1(M,\mathcal O_Y)
=e_X(B)+h_1(B)+h_1(B^*)-h_2(B^*).
\tag{HC34}
\]
For an integral exceptional divisor \(F\) with \(-F\) relatively ample, the paired actual colength polynomial has this depth defect, corrected by \(e_X(B)\), as its constant coefficient. The Chern pairing occurs in its linear coefficient. They are different data of the polynomial.

Two actual local cotangent examples show why no identification was made. On the crepant resolution of a cubic hypersurface cone, the ordinary initial charge is exactly \(2m\binom{m+2}{2}\), whereas the symmetric depth defect grows at least quintically. On the scalar \(\boldsymbol\mu_3\) quotient, \(\Omega/\mathrm{tors}\subset\Omega^{[1]}\) has finite cokernel of length eight, yet the two torsion-free pullbacks coincide as vector bundles on the crepant resolution. The [cubic-cone](general-local-depth-chern-charge.md#cubic-cone-calibration) and [scalar-hull](general-local-depth-chern-charge.md#scalar-cotangent-hull-width) computations establish both statements directly.

The strictness in (HC16) uses the actual Jacobian determinant and supported-square form on a singular complete intersection cover. It does not follow from a lower bound for those local lengths, and it does not force local depth to vanish at a point carrying zero fixed coefficient. The ordinary quotient equality remainder, arbitrary canonical germs without a finite complete intersection cover, and nonquotient enhancements along singular curves remain outside the theorem proved here. The unrestricted Calabi–Yau deformation-finiteness objective is therefore still unresolved.
