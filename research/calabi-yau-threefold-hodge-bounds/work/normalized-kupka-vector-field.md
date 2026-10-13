# The normalized vector field of a Kupka curve

## Result

Let \(X\) be a smooth complex projective threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one holomorphic foliation with normal line bundle \(N\). Let \(C\) be a reduced irreducible curve component of its singular locus which is generically Kupka. Assume

\[
N\cdot C=0.
\tag{1}
\]

The full foliation singular scheme along \(C\) may be nonreduced, and \(C\) itself may be singular. No canonical or nondicritical hypothesis is needed for the following conclusion.

If \(\nu:\widetilde C\to C\) is its normalization, there is a canonical nonzero section, after choosing a nonzero Calabi–Yau volume form,

\[
v_C\in H^0\bigl(\widetilde C,T_{\widetilde C}\otimes\nu^*N\bigr).
\tag{2}
\]

Its zero divisor \(D_C\) satisfies

\[
\operatorname{Supp}D_C
=\nu^{-1}\bigl(C\setminus\operatorname{Kupka}(\mathcal F)\bigr),
\qquad
\deg D_C=2-2g(\widetilde C).
\tag{3}
\]

Consequently precisely one of the following occurs.

* The curve \(C\) is a smooth elliptic curve consisting entirely of Kupka points; it meets no other singular-curve component, and \(N|_C\simeq\mathcal O_C\).
* The normalization is \(\mathbf P^1\), and its exceptional set over the non-Kupka locus consists of either one point of normalized vanishing order two or two points of normalized vanishing order one.

In particular, normalization genus at least two is impossible. The second alternative counts preimages, so a singular support point with several branches consumes one unit for each of its branches on \(C\).

In the full residual setting, nefness and the persistent-curve identity supply (1). Combining (3) with [the compact Kupka Euler theorem](compact-kupka-euler-sign.md) shows that, when \(e(X)<0\), every generically saddle-node Kupka component has rational normalization and at most two exceptional preimages. The genus-one alternative has no exceptional-point gap left to cross.

This is a global reduction of the remaining curve geometry, with complete proof below, pending independent review. It does not algebraize a separatrix over the remaining rational boundary points, and does not bound their local singularity complexity.

## Tensorial rotation along the singular curve

Fix a nowhere-zero holomorphic volume form \(\Omega\) on \(X\). Locally trivialize \(N\), and write the defining twisted one-form as an ordinary form \(\omega_i\) in that trivialization. Define the local holomorphic vector field \(V_i\) by

\[
\iota_{V_i}\Omega=d\omega_i.
\tag{4}
\]

Although the fields \(V_i\) need not glue on \(X\), their restrictions to the reduced singular curve glue as an \(N\)-valued vector field. Indeed, if \(\omega_i=g_{ij}\omega_j\), then

\[
d\omega_i=g_{ij}d\omega_j+dg_{ij}\wedge\omega_j.
\]

The second term restricts to zero on \(C\). Thus the same transition rule holds for \(V_i|_C\), giving

\[
V_C\in H^0(C,T_X|_C\otimes N|_C).
\tag{5}
\]

At a general Kupka point, the local product theorem writes

\[
\omega_i=A(x,y)\,dx+B(x,y)\,dy,
\qquad
d\omega_i=(B_x-A_y)\,dx\wedge dy.
\]

The last coefficient is nonzero, and the reduced singular support is the smooth product curve \((x=y=0)\). Equation (4) therefore makes \(V_i\) tangent to \(C\) and nonzero there. The product theorem is recorded in [Calvo-Andrade–Soares, Theorem 3.3(1), p. 1226](https://www.numdam.org/item/10.5802/aif.1431.pdf).

Tangency extends across every exceptional point. For a local function \(f\) in the reduced ideal of \(C\), the regular function \(V_i(f)|_C\) vanishes on a dense open subset, hence vanishes on all of \(C\). Thus each \(V_i\) induces a derivation of \(\mathcal O_C\). This step uses the reduced support but makes no replacement of the full nonreduced singular scheme in a dualizing-sheaf argument.

## Lift to the normalization

In characteristic zero, a derivation of a noetherian integral domain extends uniquely to its integral closure in its fraction field. This is [Seidenberg, *Derivations and integral closure*, §3 theorem, pp. 168–169](https://msp.org/pjm/1966/16-1/pjm-v16-n1-p16-s.pdf#page=3). Apply it to the local derivations above. Their unique extensions agree on overlaps, including multiplication by the pulled-back line-bundle transition factors. They therefore define (2).

At a general point, \(v_C\) agrees with the nonzero tangent field obtained from (4), so it is not the zero section. Compatibility with differentiation of the normalization map gives

\[
d\nu(v_C)=\nu^*V_C
\quad\text{in }\nu^*(T_X\otimes N).
\tag{6}
\]

This equality holds on the dense smooth locus and hence everywhere.

## Vanishing at the boundary

Every point above a singular point of \(C\) is a zero of \(v_C\). Here is the conductor argument, which also handles a support singularity with several local branches.

Let \(A\subset\overline A\) be a local curve ring and its finite normalization, and let \(\mathfrak c\) be their conductor. If \(D\) is a derivation of \(A\), its extension preserves \(\mathfrak c\): for \(a\in\mathfrak c\) and \(b\in\overline A\),

\[
D(a)b=D(ab)-aD(b)\in A.
\]

Thus \(D(a)\overline A\subset A\). This is also Seidenberg's conductor corollary on p. 169 of the same source.

At any normalization point above a singular curve point, the localized conductor is \((t^a)\) with \(a>0\). Write the extended derivation as \(h(t)\partial_t\). Preservation of that ideal gives

\[
a t^{a-1}h(t)\in(t^a),
\]

and therefore \(h(0)=0\). This proves the asserted vanishing. Equivalently, the local flow of a tangent derivation lifts to the normalization and preserves the finite inverse image of the singular set, so it fixes each such point.

At a smooth point of \(C\), its differential into \(X\) is injective. Equations (4) and (6) show that \(v_C\) vanishes precisely when \(d\omega_i\) does. Since \(\omega_i=0\) on \(C\), this is precisely failure of the Kupka condition. At a Kupka point the product theorem makes the singular support a unique smooth curve, so a singular point of \(C\), or an intersection with another singular component, cannot be Kupka.

These observations prove the support equality in (3), including singular and intersecting support points. They do not identify the vanishing multiplicity with an embedded-point length or a conductor exponent.

## Degree and the elliptic alternative

The degree of the line bundle in (2) is

\[
\deg(T_{\widetilde C}\otimes\nu^*N)
=2-2g(\widetilde C)+N\cdot C
=2-2g(\widetilde C).
\tag{7}
\]

The nonzero holomorphic section has an effective zero divisor, so (7) proves \(g(\widetilde C)\le1\) and the degree identity in (3).

If \(g(\widetilde C)=1\), its zero divisor is empty. The conductor argument excludes all singular points of \(C\), and the support equality excludes all non-Kupka points. Thus \(C\) is smooth and everywhere Kupka. No other singular-curve component can meet it by the product description. Finally \(v_C\) trivializes \(T_C\otimes N|_C\), and \(T_C\simeq\mathcal O_C\), so \(N|_C\simeq\mathcal O_C\).

If its generic transverse type is a saddle-node, this is exactly a compact curve to which [the compact Kupka Euler theorem](compact-kupka-euler-sign.md) applies under that theorem's residual hypotheses. No assumption that the singular scheme is reduced was used in reaching this conclusion.

## The rational alternative

If \(\widetilde C\simeq\mathbf P^1\), the degree-zero line bundle \(\nu^*N\) is trivial. After choosing a trivialization, \(v_C\) becomes a nonzero holomorphic vector field on \(\mathbf P^1\), with zero divisor of degree two. Up to a change of coordinate and nonzero scalar, the two possible forms are

\[
\partial_z
\quad\text{with a double zero at infinity},
\qquad
z\partial_z
\quad\text{with simple zeros at zero and infinity}.
\tag{8}
\]

Hence the smooth Kupka portion of the normalization is respectively \(\mathbf A^1\) or \(\mathbf G_m\). Every missing point is accounted for by (3); there is no additional finite boundary on the normalization.

For a generic saddle-node of fixed multiplicity \(k+1\), the weak eigenline has the finite character with values in \(\mu_k\) supplied by the jet comparison in [the strong-separatrix note](kupka-strong-separatrix.md). The rational base therefore eliminates that character on \(\mathbf A^1\), or after a cyclic cover of \(\mathbf G_m\). This is a statement on the punctured curve, not on full foliation holonomy. It does not assert extension of the eigenline with degree zero at the missing points, extension of an ambient cover, or algebraization of the strong surface across those points.

## Ramification is a different divisor

The degree-two bound controls the lifted tangent field, not the vanishing order of the ambient two-form in a saturated normal frame.

Let \(\mathcal T\subset\nu^*T_X\) be the saturated image of \(d\nu\). There is an effective ramification divisor \(R_\nu\) such that

\[
\mathcal T\simeq T_{\widetilde C}(R_\nu),
\qquad
d\nu:T_{\widetilde C}\longrightarrow\mathcal T
\text{ has zero divisor }R_\nu.
\]

Equation (6) then says that the ambient rotation, expressed in this saturated tangent line, has divisor

\[
D_C+R_\nu.
\tag{9}
\]

The divisor \(R_\nu\) is supported over singular support points and is not bounded by (3). In particular, replacing the normalized vanishing order by an ambient trace order would incorrectly discard ramification at a singular branch. All eigenline and weak-jet bookkeeping after normalization must retain this extra divisor.

## Scope

The prior smooth reduced-component argument required a reciprocal persistent dualizing section; the prior simple-singularity calculation read trace zeros from specified normal forms. This note uses neither restriction. It applies to an arbitrary reduced irreducible generically Kupka support, even when the foliation singular scheme has saddle-node thickness or punctual defects and the curve meets nonsimple exceptional points.

In a negative-Euler residual example, the unresolved saddle-node geometry is therefore a rational normalized curve with one or two marked points. The multiplicities, ramification, weak-jet pole orders, and topology of exceptional curves over those points remain separate data. The argument supplies no bound for the punctual defect and no extension of Pereira's smooth-curve algebraization theorem through this boundary.

Two companion results make that remaining step precise. [The eigenline boundary identity](kupka-eigenline-boundary.md) expresses the strong normal line in terms of the normalized divisor \(D_C\), ramification, eigenline collision, and a rational weak-jet divisor supported at the same one or two points; the integer coefficients of the last divisor remain uncontrolled. [The rational SNC chain criterion](rational-snc-separatrix-algebraization.md) algebraizes the continued strong surface when its smooth normalization on a projective resolution contains a negative semidefinite, nondefinite rational chain, or a reduced rational tree whose divisor has degree zero on every component. Neither boundary configuration follows from (3), and the resulting invariant prime still needs positive \(N\)-restriction before the effective-prime Euler theorem applies.
