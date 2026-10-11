# Chern budget beyond a toric smoothing

Date: 2026-10-12. Scope: arbitrary projective smoothings of the Stanley–Reisner threefold \(Z_r=\operatorname{Proj}\mathbf C[K_r]\), without assuming a Gross–Siebert toric model. Write \(v=36+7r\) and \(d=210+42r=6(v-1)\).

## Result

Every hypothetical Calabi–Yau smoothing has an unconditional local Euler budget

\[
\boxed{\quad\sum_{p\in P}\chi(M_p)=c_2(X)H=12.\quad}
\tag{1}
\]

Here \(P\) is a finite set on the singular locus of a general central hyperplane section, and \(M_p\) is its local smoothing fiber. The set includes every polygonal \(E_n\) point and any additional point where the nearby-cycle Euler function changes on a double line. Neither smoothness of the total space nor a toroidal model is required. The proof below is independent of the affine argument in [smoothing-affine.md](smoothing-affine.md).

For an algebraic projective smoothing, the local charges in (1) are nonnegative. The argument below combines van Straten's first-Betti-number formula with Moraga–Svaldi's local complexity theorem. Thus at most twelve points have positive charge. This is a derived result, not a theorem quoted directly from either source, and awaits separate review.

No bound on \(r\) presently follows. Strictly positive local charge cannot be inferred from large polygonal valence: toric local smoothings with \(M_p\simeq(S^1)^2\) exist for every \(E_n\). A useful obstruction therefore needs a global compatibility condition that prevents all the relevant local charges from vanishing.

Two tempting replacements for that missing condition fail in actual projective smoothings. Toricity at the original coordinate strata is not automatic, even after base change; see [smoothing-modification.md](smoothing-modification.md). Integral extension of the Chern class is not automatic even for primitive Picard-one Gorenstein, Cohen–Macaulay, semi-log-canonical Stanley–Reisner smoothings; see [smoothing-cotangent.md](smoothing-cotangent.md).

## Hyperplane budget

Let \(\mathcal X\to\Delta\) be a projective flat smoothing of \(Z_r\) with strict Calabi–Yau general fiber \(X\). The central hyperplane bundle extends and stays very ample after shrinking the base, as proved in [smoothing-picard.md](smoothing-picard.md#extension-of-the-polarization). Choose a general relative hyperplane \(\mathcal S\subset\mathcal X\). Its central fiber \(S_0\) is a union of \(d\) planes, its nearby fiber \(S_t\) is a smooth member of \(|H|\), and the hyperplane avoids the coordinate vertices of \(Z_r\).

The singular locus of \(S_0\) is a union of double lines. A triangle of \(K_r\) supplies a double line, and an edge \(e\) supplies a point of type \(E_{\nu(e)}\), where \(\nu(e)\) is the length of its polygonal link. On each plane the double locus consists of four lines in general position. Thus the smooth part of each plane has Euler characteristic

\[
\chi\bigl(\mathbf P^2\setminus(L_1\cup\cdots\cup L_4)\bigr)
=3-4\cdot2+6=1.
\tag{2}
\]

Consider the constructible function

\[
\psi(p)=\chi(M_p)
\]

on \(S_0\), obtained from nearby cycles of \(\mathcal S\to\Delta\). Proper specialization gives

\[
\chi(S_t)=\int_{S_0}\psi\,d\chi.
\tag{3}
\]

This is the usual nearby-cycle constructible function: its value is the Euler characteristic of the local Milnor fiber, and its proper pushforward computes the Euler characteristic of the nearby proper fiber. These operations are reviewed in [Schürmann, *Nearby cycles and characteristic classes of singular spaces*, §3](https://arxiv.org/abs/1003.2343).

At a smooth point of \(S_0\), flatness and smoothness of the central fiber imply that the family is smooth, so \(\psi=1\). At a general point of a double line, the analytic local smoothing has the form

\[
uv=t^m\cdot\text{unit},\qquad m\ge1,
\]

with one additional parameter along the line. Its local fiber is an annulus times a disk, and therefore \(\psi=0\). Constructibility leaves only finitely many exceptional points on those lines. Let \(P\) contain them and all the \(E_n\) points. Equations (2)–(3) then give

\[
\chi(S_t)=d+\sum_{p\in P}\chi(M_p).
\tag{4}
\]

Adjunction on the smooth threefold gives

\[
c_2(TS_t)=\bigl(c_2(TX)+H^2\bigr)|_{S_t},
\qquad
\chi(S_t)=d+c_2(X)H=d+12,
\]

which proves (1). This proof uses the actual smoothing and its nearby-cycle function, so it remains valid when the total space has nonisolated singularities or when a semistable modification inserts additional components.

The finite set \(P\) cannot generally be replaced by only the combinatorial \(E_n\) points. For example, a zero of a smoothing coefficient at an otherwise ordinary point of a double line can contribute nonzero local Euler characteristic. The charge is the ordinary Euler characteristic \(\chi(M_p)\), not its reduced version.

For comparison, the central Euler characteristic is

\[
\chi(S_0)=d-f_2+f_1=v.
\]

Thus the total vanishing-cycle Euler characteristic is \(d+12-v\), which grows with \(r\). The fixed number 12 appears only after removing the universal contribution of the smooth plane strata and the zero contribution of the generic double-line strata.

## Local nonnegativity

Assume that the smoothing is algebraic over a smooth pointed curve. This suffices for an existence obstruction for \(Z_r\): an analytic projective smoothing places its Hilbert point in the closure of the smooth locus, where algebraic curve selection gives an algebraic smoothing. The argument here makes no assertion about extending a particular nonalgebraic analytic arc.

At a point \(p\in P\), let \(Y\to\Delta\) denote the local surface smoothing and let \(B=Y_0=\sum_{i=1}^nD_i\). The central germ is either an ordinary double crossing or an \(E_n\) germ. It is Gorenstein, Cohen–Macaulay, and semi-log-canonical. Consequently the total germ \(Y\) is normal and Gorenstein, and inversion of adjunction makes \((Y,B)\) log canonical. Its dimension is three.

Let \(r_C\) be the rank of the span of the central components in the analytic local Weil/Cartier class group. [Van Straten, *On a Theorem of Greuel and Steenbrink*, Theorem 2, pp. 2 and 10; class-group definition on p. 9](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/60.On%20a%20theorem%20of%20Greuel%20and%20steenbrink.pdf), proves for a reduced equidimensional weakly normal central germ that

\[
b_1(M_p)=n-r_C-1.
\tag{10}
\]

The fixed algebraic divisors have the same rank in the algebraic local class group: Cartierness of their divisorial sheaves descends across the faithfully flat analytic local extension. Let \(r_A\) denote their span rank after further quotienting Weil divisors by local algebraic equivalence. Then \(r_A\le r_C\).

[Moraga–Svaldi, *A geometric characterization of toric singularities*, Definition 3.27, Remark 3.29, and Corollary 5.4](https://air.unimi.it/retrieve/handle/2434/944768/3236299/1-s2.0-S0021782424001181-main.pdf), give nonnegativity of local orbifold complexity and hence of the fine complexity of this boundary decomposition. Therefore

\[
0\le3+r_A-n\le3+r_C-n=2-b_1(M_p).
\tag{11}
\]

The connected smooth Milnor fiber is a Stein surface and has the homotopy type of a finite CW complex of dimension at most two. If \(b_1(M_p)\le1\), then

\[
\chi(M_p)=1-b_1(M_p)+b_2(M_p)\ge0.
\tag{12}
\]

It remains to consider \(b_1(M_p)=2\). Both inequalities in (11) are then equalities, and the orbifold complexity is zero. [Moraga–Svaldi, Theorem 8.2 and the discussion following Definition 3.45](https://air.unimi.it/retrieve/handle/2434/944768/3236299/1-s2.0-S0021782424001181-main.pdf), identify the pair with a toric pair in a common étale neighborhood. Their zero-complexity construction supplies an lc place centered at \(p\), equivalently the point is an lc center. The following argument verifies the full-boundary issue rather than assuming it from the word “toric.”

Write the resulting invariant boundary as \(B_T\le\Delta_T\), where \(\Delta_T\) is the full toric boundary. If a boundary component through the point were omitted, then

\[
D=\Delta_T-B_T
\]

would be a nonzero effective \(\mathbf Q\)-Cartier divisor through that point: \(K_T+\Delta_T=0\) and \(K_T+B_T\) is \(\mathbf Q\)-Cartier. Every divisorial valuation \(F\) centered at that point has \(\operatorname{ord}_F(D)>0\), whereas the full toric pair is lc. Thus

\[
A(F,T,B_T)=A(F,T,\Delta_T)+\operatorname{ord}_F(D)>0,
\]

contradicting the lc place centered there. Hence \(B_T\) is the full toric boundary near the point; the existence of a zero-dimensional lc center also places the point in the closed toric orbit.

The smoothing function is now a unit times a character, \(f=u\chi^m\), with \(\langle m,v_\rho\rangle=1\) on every boundary ray because the central divisor is reduced. In particular \(m\) is primitive. Choose \(w\) in the cocharacter lattice with \(\langle m,w\rangle=1\). The analytic torus-action map \(x\mapsto w(u(x))\cdot x\) is an invertible germ and pulls \(\chi^m\) back to \(f\); it removes the unit. The local fiber of the character is a convex logarithmic domain times \((S^1)^2\), by the argument in [smoothing-milnor-torus.md](smoothing-milnor-torus.md#the-local-fiber). Thus \(\chi(M_p)=0\) in this last case as well.

Combining (10)–(12) with the toric equality case proves

\[
\chi(M_p)\ge0\quad\text{for every }p\in P.
\tag{13}
\]

Together with (1), it follows that at most twelve of the exceptional points have positive Euler characteristic. This does not imply that every zero-charge point is toric: the proof also permits \(b_1=1,b_2=0\). No classification of that equality case is claimed.

## Local zero charge

The absence of a positive lower bound at large \(E_n\) points is stronger than the familiar triple-point example \(xyz=t\). Let \(v_1,\ldots,v_n\) be the primitive rays of a smooth complete two-dimensional fan, in cyclic order, and let \(h\) be a strictly convex integral support function with positive values \(h_i=h(v_i)\). The toric semigroup family generated by

\[
t,\qquad X_i=t^{h_i}\chi^{v_i}
\]

is flat with central fiber \(\operatorname{Spec}\mathbf C[E_n]\) and general fiber \((\mathbf C^*)^2\). Smooth complete two-dimensional fans exist with every \(n\ge3\), by subdivision starting with the fan of \(\mathbf P^2\).

This assertion also controls the local fiber, rather than only the noncompact general fiber. Write \(\chi^v=e^{\langle v,y\rangle}\) in modulus, with \(y\in\mathbf R^2\). The intersection of a fixed nearby fiber with a small ambient Euclidean ball is

\[
\left\{y:\sum_i|t|^{2h_i}e^{2\langle v_i,y\rangle}<\epsilon^2-|t|^2\right\}
\times(S^1)^2.
\tag{5}
\]

The region in braces is nonempty for small \(t\), strictly convex, and bounded because the rays positively span \(\mathbf R^2\). It is contractible. Hence the local Milnor fiber has the homotopy type of a two-torus and Euler characteristic zero for every \(n\). The detailed semigroup argument, boundary-transversality check, and explicit fan for every large \(n\) are recorded in [smoothing-milnor-torus.md](smoothing-milnor-torus.md).

This does not construct a projective smoothing of \(K_r\), or compatible local toric data on all its strata. It shows that any successful lower bound must use compatibility among the local models, the global polarization, or global deformation equations.

## Integral extension

For a Picard-one smoothing, [smoothing-integral.md](smoothing-integral.md#specialization-image) proves that the free integral image of central \(H^4\) is exactly \(\mathbf ZH^2\). The Chern-class image in the integral specialization cokernel, and hence in global integral vanishing cycles, has order divisible by

\[
\frac{d}{\gcd(d,12)}
=\frac{7(r+5)}{\gcd(r+5,2)}.
\tag{6}
\]

Consequently a fixed extension multiple for \(c_2\) would yield a bound. Gorenstein or Cohen–Macaulay Riemann–Roch does not give such an extension multiple. Fausk's degree-13 Pfaffian smoothing has primitive \(H\), \(\rho=1\), and \(c_2H=58\); its free specialization cokernel is \(\mathbf Z/13\), and the Chern class has order 13 there. In particular neither \(c_2\) nor \(12c_2\) extends. The complete argument and primary reference are in [smoothing-cotangent.md](smoothing-cotangent.md#primitive-counterexample).

There is a valid positive statement: if the relative cotangent complex is perfect, its dual supplies an integral extension of the tangent class. More generally it suffices that \([T_X]\) extend to a perfect \(K\)-class on the total space. Extension would imply

\[
d\mid c_2(X)H.
\]

It is therefore impossible for a \(K_r\) smoothing to have that perfect tangent extension. This is a restriction on a hypothetical smoothing, not an exclusion of all Gorenstein smoothings. Singular Riemann–Roch instead specializes a homology class toward the central fiber, which is not the needed integral cohomology extension in the opposite direction.

## Modification gap

The affine argument in [smoothing-affine.md](smoothing-affine.md) gives \(r\le8\) within a positive toric framework retaining the original unit tetrahedra, primitive edges, regular vertices, and canonical quotient-fan compatibility. Its exact budget is \(\sum\kappa=12\). Equation (1) does not yet identify arbitrary local Euler charges with those nonnegative affine coefficients.

The explicit quintic family in [smoothing-modification.md](smoothing-modification.md) shows why a new bridge is required. One may choose the first smoothing coefficient to vanish at a single coordinate vertex while remaining nonzero generically on every positive-dimensional coordinate stratum. The family is an actual projective smoothing, but the leading local deformation class at that vertex lies in \(\mathfrak mT^1\), whereas the required toric chart has a unit class. The discrepancy persists after finite base change. The fixed general-fiber Chern intersection does not encode this incidence at the coordinate vertex.

A modification supported over such a vertex introduces components on which the pulled-back hyperplane class is trivial. Their polarized moment polytopes have zero volume, but that does not imply trivial affine corrections. The explicit quartic degeneration discussed in the same note has trivial pulled-back polarization on exceptional components and nontrivial affine monodromy after contraction. Its full blowup is SNC but not crepant; the separate small-resolution example has an \(H\)-trivial exceptional curve and changes boundary self-intersection.

There are genuine affine theorems for a modified model. In particular, Nicaise–Xu–Yu construct an integral affine torus fibration away from codimension-two faces of a good minimal dlt dual complex. The model-dependent dual complex and its affine charts are different data from the original polarized intersection complex. The precise statement and the newer metric fibration theorem are recorded in [metric-skeleton.md](metric-skeleton.md). Neither result supplies the affine contraction theorem needed to recover the original unit-cell argument.

## Smooth topological realization

The numerical topology itself allows all the degrees in question. Fix an integer \(h\ge1\). For every \(r\ge0\), there is a closed simply connected smooth spin six-manifold \(M_r\) with torsion-free cohomology and

\[
H^2(M_r,\mathbf Z)=\mathbf ZH,\qquad
b_3(M_r)=2h+2,\qquad
H^3=d,
\qquad p_1(M_r)H=-24.
\tag{7}
\]

To apply Wall's realization theorem, take the cubic form \(\mu(H,H,H)=d\) and the linear form \(p_1(H)=-24\). Its parity congruence holds since \(ab(a+b)\) is even for all integers \(a,b\). Its remaining congruence is

\[
4\mu(aH,aH,aH)-p_1(aH)=4da^3+24a\equiv0\pmod{24},
\]

because \(6\mid d\). The prescribed third Betti number is even. These are the required realization conditions; see [Kanazawa–Wilson, Theorem 1.1](https://atsushi-kanazawa.github.io/TrilinCY.pdf) and [Schreieder–Tasin, §2.1.2](https://arxiv.org/pdf/1606.09237).

Every closed spin six-manifold admits an almost complex structure with \(c_1=0\), by [Schreieder–Tasin, Proposition 8](https://arxiv.org/pdf/1606.09237). Choose that structure on \(M_r\). The identity \(p_1=c_1^2-2c_2\) gives

\[
c_2(M_r)H=12,\qquad c_3(M_r)=\chi(M_r)=2-2h.
\tag{8}
\]

The class \(H\) is primitive. It is the first Chern class of a topological line bundle, and its twisted Dirac index is

\[
\int_{M_r}e^{mH}\widehat A(M_r)
=\frac d6m^3+m,
\tag{9}
\]

the required Calabi–Yau Hilbert polynomial. Thus fixed Betti numbers, simple connectivity, primitive integral polarization data, and all these Chern integrality conditions coexist with unbounded \(d\) on actual smooth manifolds. No integrable complex structure, Kähler form, projective polarization, or degeneration to \(K_r\) is asserted. Those additional geometric conditions are precisely what a genuine obstruction must use.

## Remaining condition

The continuation [smoothing-zero-local.md](smoothing-zero-local.md) proves \(b_2(M)\ge1\) by a nonzero residue period, and hence identifies every algebraic zero-charge polygon-cone smoothing with the toric equality case. [smoothing-zero-class.md](smoothing-zero-class.md) expresses the remaining Picard obstruction through the global sheaf of local Cartier relations. [smoothing-zero-affine.md](smoothing-zero-affine.md) gives the exact multiplicative compatibility that would remove the missing three-dimensional affine shear, while retaining its unproved marked node-parameter identification.

The most concrete unrestricted route is now the nonnegative budget (1), (13): prove that the \(4+r\) cyclic summands cannot all carry zero-charge local smoothings compatibly. The local torus construction prevents proving that assertion from valence alone. A uniform bound for the Chern-class order in (6), under the special hypothesis \(c_2H=12\), would provide a different route. The primitive Pfaffian example excludes automatic extension, but does not exclude such a low-Chern bound.
