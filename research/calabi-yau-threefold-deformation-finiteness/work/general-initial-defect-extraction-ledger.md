# Cotangent image ledger across crepant extraction

Date: 2026-10-27. Status: exact composition formula for the ordinary cotangent image, a reduction of the non-complete-intersection initial charge to one horizontal conormal degeneracy cycle, and a sufficient elementary-transform criterion. The formulas retain the torsion and width terms. An actual anticanonical-cone calculation exhibits the horizontal term and its sharp cancellation at the scalar quotient. No general upper bound for that term, and no automatic identification with the quotient universal-cluster tower, is proved. These deductions await independent mathematical review; unrestricted deformation finiteness remains unresolved.

This continues [complete-intersection cotangent compensation](general-nonquotient-cotangent-compensation.md) and the [partial-extraction calculation](general-crepant-extraction-compensation.md). Its invariant is attached to the actual differential lattice on one smooth model. It does not assume that reflexive symmetric powers commute with divisorial pullback.

## Setting

Let \(f:X\to Y\) be a projective crepant resolution of a Gorenstein canonical threefold, smooth away from finitely many singular points, with \(X\) smooth and \(K_X\sim0\). The local arguments take place over a neighborhood of one singular point \(y\), so every exceptional surface and every intersection with the supported divisor below is proper. Write
\[
N=\sum_i n_iE_i\ge0,
\qquad -N\text{ is }f\text{-nef},
\qquad M_N=(NE_iE_j)\succeq0.
\tag{EL1}
\]
The prepared actual negative part in the compensation argument has these properties. The square form is on all exceptional primes over the point, including primes whose coefficient in \(N\) is zero.

For a rank-three reflexive sheaf define
\[
\Theta(\mathcal B)
=-\operatorname{ch}_2(\mathcal B)
+\frac16c_1(\mathcal B)^2.
\tag{EL2}
\]
All Chern identities below are in codimension at most two and may be paired with a divisor supported in the proper fiber. Isolated sheaf defects do not affect them.

## Actual differential lattice

For any resolution map \(g:X\to Z\) occurring below, put
\[
\begin{aligned}
\mathcal A_g&=g^*\Omega_Z^1,&
\mathcal T_g&=\operatorname{tors}\mathcal A_g,\\
\mathcal M_g&=\operatorname{im}(dg)
=\mathcal A_g/\mathcal T_g,&
\mathcal B_g&=\mathcal M_g^{**}\subset\Omega_X^1,\\
\mathcal W_g&=\mathcal B_g/\mathcal M_g,&
\mathcal S_g&=\Omega_X^1/\mathcal B_g.
\end{aligned}
\tag{EL3}
\]
The equality defining \(\mathcal M_g\) holds because \(dg\) is an isomorphism at the generic point. Double dualizing its inclusion into the locally free sheaf \(\Omega_X^1\) gives the displayed inclusion for \(\mathcal B_g\). In particular, \(\mathcal B_g=(g^*\Omega_Z^1)^{**}\), whereas the ordinary image \(\mathcal M_g\) need not be reflexive.

The width sheaf \(\mathcal W_g\) has support of codimension at least two. The exact sequence
\[
0\longrightarrow\mathcal W_g
\longrightarrow\Omega_{X/Z}^1
\longrightarrow\mathcal S_g
\longrightarrow0
\tag{EL4}
\]
keeps its effective curve cycle visible. Put
\[
J_g=c_1(\mathcal S_g)=-c_1(\mathcal B_g)\ge0.
\tag{EL5}
\]
This is the divisor of the determinant of the actual differential image, not automatically the divisor of the full Jacobian ideal of the singular target.

## Exact extraction correction

Suppose
\[
f=h\circ r,
\qquad X\xrightarrow{r}W\xrightarrow{h}Y,
\tag{EL6}
\]
where \(W\) is a normal crepant partial model and \(h\) is an isomorphism away from the point under consideration. The differential gives genuine inclusions
\[
\mathcal M_f\subset\mathcal M_r,
\qquad
\mathcal B_f\subset\mathcal B_r.
\]
Define
\[
\mathcal C_{f/r}=r^*\Omega_{W/Y}^1,
\qquad
\mathcal U_{f/r}
=\operatorname{coker}(\mathcal T_f\to\mathcal T_r),
\qquad
\mathcal Q_{f/r}=\mathcal B_r/\mathcal B_f.
\tag{EL7}
\]
The torsion term \(\mathcal U_{f/r}\) can have divisorial support. It is not permissible to replace it by a curve cycle without an additional argument.

Apply the snake lemma to the torsion-quotient diagrams for \(\mathcal A_f\to\mathcal A_r\). Since \(\mathcal M_f\to\mathcal M_r\) is injective, one obtains
\[
0\longrightarrow\mathcal U_{f/r}
\longrightarrow\mathcal C_{f/r}
\longrightarrow\mathcal M_r/\mathcal M_f
\longrightarrow0.
\tag{EL8}
\]
Equivalently, ordinary cotangent transitivity becomes
\[
0\longrightarrow\mathcal U_{f/r}
\longrightarrow r^*\Omega_{W/Y}^1
\longrightarrow\Omega_{X/Y}^1
\longrightarrow\Omega_{X/W}^1
\longrightarrow0.
\tag{EL9}
\]
Combining this with the two width sequences gives the exact identity in the Grothendieck group
\[
\boxed{
[\mathcal Q_{f/r}]
=[r^*\Omega_{W/Y}^1]-[\mathcal U_{f/r}]
+[\mathcal W_r]-[\mathcal W_f].
}
\tag{EL10}
\]
Consequently the raw initial correction is
\[
\begin{aligned}
-\operatorname{ch}_2(\mathcal B_f)N
={}&-\operatorname{ch}_2(\mathcal B_r)N
+N\operatorname{ch}_2(r^*\Omega_{W/Y}^1)
-N\operatorname{ch}_2(\mathcal U_{f/r})\\
&+N[\mathcal W_r]_2-N[\mathcal W_f]_2.
\end{aligned}
\tag{EL11}
\]
All width curves lie over \(y\), but their two signs are opposite. Relative anti-nefness alone therefore does not allow both width terms to be discarded.

The normalized correction has the compact form
\[
\boxed{
\mathfrak e_{f/r}(N)
:=N\bigl(\Theta(\mathcal B_f)-\Theta(\mathcal B_r)\bigr)
=N\operatorname{ch}_2(\mathcal Q_{f/r})
+\frac16N(J_f^2-J_r^2).
}
\tag{EL12}
\]
This is additive along every chain of partial models dominated by this fixed \(X\). The quotients of the nested \(\mathcal B\)-lattices are additive in the Grothendieck group, the determinant-square differences telescope, and each intermediate width occurs once with each sign in (EL10). Thus (EL12), rather than the divisor multiplicity alone, is an actual composition invariant.

## Nash determinant

Let
\[
\mathfrak n_{1,Y}
=\operatorname{im}\!\left(
\bigwedge^3\Omega_Y^1\longrightarrow\omega_Y
\right)\otimes\omega_Y^{-1}.
\]
Crepancy identifies the target volume form with a nowhere-zero volume form on \(X\). At every exceptional prime,
\[
\operatorname{coeff}_{E_i}J_f
=\operatorname{ord}_{E_i}(\mathfrak n_{1,Y}).
\tag{EL13}
\]
No factorization of \(f\) through the Nash blow-up is needed for this divisorial equality.

[De Fernex–Docampo, *Jacobian discrepancies and rational singularities*, Proposition 2.10 and Proposition 3.4](https://arxiv.org/html/1106.2172v3#S2.SS4) identify the relevant ideals and valuations. In the Gorenstein case their relation gives
\[
\overline{\mathfrak n_{1,Y}\mathfrak d_{1,Y}}
=\overline{\mathfrak j_Y},
\qquad
\operatorname{coeff}_{E_i}J_f
=\operatorname{ord}_{E_i}(\mathfrak j_Y)
-\operatorname{ord}_{E_i}(\mathfrak d_{1,Y}),
\tag{EL14}
\]
where \(\mathfrak d_{1,Y}\) is the LCI-defect ideal. Treating the full Jacobian divisor as \(J_f\) in the non-complete-intersection case inserts the extra LCI-defect divisor.

The correct determinant still detects every point divisor. At the generic discrete valuation ring of \(E_i\), every function pulled back from \(Y\) is constant along \(E_i\). Modulo the uniformizer, its differential lies in the one-dimensional conormal direction. Thus the differential matrix has rank at most one modulo that parameter, and at least two of its three Smith exponents are positive. Hence
\[
\boxed{\operatorname{coeff}_{E_i}J_f\ge2
\quad\text{if }f(E_i)=y.}
\tag{EL15}
\]
The determinant does not lose the exceptional support outside the complete-intersection class. The uncontrolled information is in codimension two.

## One horizontal conormal cycle

Embed a sufficiently small affine neighborhood of \(y\) into a smooth affine space of dimension \(c+3\), and let
\[
\mathcal K_f
=\ker\!\left(\mathcal O_X^{c+3}\to\mathcal M_f\right).
\tag{EL16}
\]
This is a saturated reflexive sheaf of rank \(c\). On the smooth puncture \(U=Y\setminus\{y\}\) it is the conormal bundle of the embedding. The canonical volume form trivializes its determinant there.

Choose finitely many sections of the full conormal syzygy module that generate this bundle on \(U\), and choose \(c-1\) general linear combinations. For \(j<c\), their first \(j\) sections have rank-drop locus of codimension at least \(c-j+1\ge2\) on \(U\). Their image \(\mathcal O_U^j\) is saturated: the cokernel has a length-one locally free resolution, has no codimension-one rank failure, and therefore has no torsion at a prime of any codimension. In particular, saturation does not change that image on \(U\).

Let \(\mathcal K_j\) be the saturation of the first \(j\) pulled-back sections in \(\mathcal O_X^{c+3}\), with \(\mathcal K_0=0\) and \(\mathcal K_c=\mathcal K_f\). Put
\[
\mathcal R_j=\mathcal K_j/\mathcal K_{j-1},
\qquad
\mathcal R_j^{**}=\mathcal O_X(J_j),
\qquad
Z_j=[\mathcal R_j^{**}/\mathcal R_j]_2.
\tag{EL17}
\]
Each \(\mathcal R_j\) is torsion-free of rank one. For \(j<c\), its restriction to \(U\) is the trivial line. The last quotient has trivial determinant and is an ideal sheaf there. Therefore every \(J_j\) is exceptional and
\[
\sum_{j=1}^cJ_j=J_f,
\qquad
Z_j|_U=0\ (j<c),
\qquad
\mathcal R_c|_U\simeq I_{P_U}.
\tag{EL18}
\]
Here \([P_U]_2\) is the effective degeneracy curve of the \(c-1\) conormal sections. Define \(P\) to be its closure cycle on \(X\). This is a specific conormal degeneracy cycle, not a claim that all conventions for a polar variety of a singular space coincide with it. When \(c=1\), use the empty collection and \(P=0\).

Write
\[
Z_{\mathrm v}
=[\mathcal W_f]_2+\sum_jZ_j^{\mathrm v},
\qquad
Z_c=Z_c^{\mathrm v}+P,
\tag{EL19}
\]
where the superscript denotes components contained in the fiber. Additivity of \(\operatorname{ch}_2\) in the flag and in
\(0\to\mathcal K_f\to\mathcal O_X^{c+3}\to\mathcal M_f\to0\)
now gives
\[
\boxed{
-\operatorname{ch}_2(\mathcal B_f)N
=\frac12\sum_jNJ_j^2-NZ_{\mathrm v}-NP,
}
\tag{EL20}
\]
and
\[
\boxed{
\Theta(\mathcal B_f)N
=\frac12\sum_jNJ_j^2+\frac16NJ_f^2
-NZ_{\mathrm v}-NP.
}
\tag{EL21}
\]
These identities apply without a local Q-factorial assumption. The exceptional framings follow from the generic flag and the canonical volume form, rather than from replacing arbitrary horizontal divisors by pullbacks.

Under (EL1), all square terms in (EL21) are nonnegative, and \(-NZ_{\mathrm v}\ge0\). The remaining term has the opposite sign: \(NP\ge0\), because its components are not contained in the effective divisor \(N\). This identifies the missing initial estimate as an upper bound for one actual horizontal conormal degree.

For instance, the sufficient condition
\[
NP\le
\frac12\sum_jNJ_j^2+\frac16NJ_f^2-NZ_{\mathrm v}
\tag{EL22}
\]
is exactly the desired normalized initial sign, expressed through an explicit evaluation degeneracy cycle. An independent geometric estimate for the left side would close this step; the identity itself is not such an estimate. The cruder sufficient bound
\[
NP\le\frac{c+3}{6c}NJ_f^2-NZ_{\mathrm v}
\tag{EL23}
\]
follows from Cauchy–Schwarz for \(M_N\), but loses the variance of the \(J_j\) and need not hold even when (EL22) is sharp. One must not vary the flag, discard that variance, and regard its changing polar degree as a new intrinsic obstruction.

The existing positive-cube argument and (EL15) give \(NJ_f^2>0\) for a nonzero prepared anti-nef point cycle. Thus a geometric strict margin in (EL22), uniform on the fixed-model coefficient slice, would also give the strict initial estimate required by the real equality argument.

## Actual cone calibration

Let \(S\subset\mathbf P^d\) be a smooth del Pezzo surface embedded by \(H=-K_S\), with \(H^2=d\), whose anticanonical ideal is generated by quadrics. Let
\[
X=\operatorname{Tot}(K_S),
\qquad E=S,
\qquad f:X\to Y
\]
be the contraction to the anticanonical cone. This is an actual smooth crepant resolution of an isolated canonical point. It is a relative example with proper \(E\), so no absolute noncompact ambient Chern number is being assigned.

The example includes the degree-five Pfaffian cone. Its five quadratic equations are described in [Bauer–Catanese, *S5-equivariant syzygies for the Del Pezzo surface of degree 5*, Introduction and Theorem 1.1](https://link.springer.com/article/10.1007/s12215-020-00483-9). It also includes the degree-nine cubic Veronese cone \(\mathbf A^3/\boldsymbol\mu_3\), whose quadratic relations are the usual exchanges between products of degree-three monomials.

In a chart with a nonvanishing anticanonical section, the coordinate differentials generate
\(dt,t\,dx,t\,dy\). Consequently
\[
\mathcal M_f=\mathcal B_f
=\Omega_X^1(\log E)(-E),
\qquad
J_f=2E,
\qquad
\mathcal W_f=0.
\tag{EL24}
\]
The saturated syzygy bundle is the pullback of
\[
G=N_{S/\mathbf P^d}^*(1),
\qquad
c=d-2,
\qquad
c_1(G)=-2H,
\qquad
\deg c_2(G)=4d-12.
\tag{EL25}
\]
For completeness, the exact normal sequence gives
\(c_1(N_{S/\mathbf P^d})=dH\) and
\(\deg c_2(N_{S/\mathbf P^d})=\binom{d}{2}d-c_2(S)\),
with \(c_2(S)=12-d\). Twisting its dual by \(H\), of rank \(d-2\), yields (EL25).

Quadratic gradients generate \(G(H)\). Choose \(c-1\) general such sections. Their degeneracy on the surface is zero-dimensional with degree \(c_2(G(H))\); its inverse image under \(X\to S\) is precisely the horizontal cycle \(P\). There are no vertical flag cycles. The saturated flag has
\[
J_1=\cdots=J_{c-1}=E,
\qquad J_c=(3-c)E,
\qquad
EP=4d-12+\frac{(c-1)(c-4)}2d.
\tag{EL26}
\]
The last equality is the rank-\(c\) twisting formula for \(c_2(G(H))\). These curves are actual fiber lines meeting the zero section, not formal intersection vectors.

Substitution into (EL20)–(EL21) gives
\[
-\operatorname{ch}_2(\mathcal B_f)E=12-2d,
\qquad
\Theta(\mathcal B_f)E=12-\frac43d.
\tag{EL27}
\]
Two values display the role of the polar term:

| \(d\) | \(c\) | \(\frac12\sum_jEJ_j^2\) | \(EJ_f^2/6\) | \(EP\) | \(\Theta(\mathcal B_f)E\) |
| --- | --- | --- | --- | --- | --- |
| \(5\) | \(3\) | \(5\) | \(10/3\) | \(3\) | \(16/3\) |
| \(9\) | \(7\) | \(99\) | \(6\) | \(105\) | \(0\) |

The degree-five point is not a complete intersection. It is also nonquotient: the punctured cone retracts to the circle bundle with first Chern class \(K_S\); on the simply connected degree-five del Pezzo surface that class is primitive, so the bundle has trivial fundamental group. A nontrivial isolated quotient of a smooth threefold has its nontrivial quotient group as the punctured fundamental group. The degree-nine point, in contrast, is the scalar quotient. The latter already has a horizontal conormal contribution of \(105\), exactly cancelled by the square and determinant terms. Dropping that cycle would falsely convert the known zero initial charge into a strict positive charge. This calculation calibrates the new ledger; it does not claim a new cone-positivity theorem beyond the existing one-prime result.

## Elementary-transform criterion

The quotient \(\mathcal Q_{f/r}\) in (EL7) is pure of dimension two. At a codimension-two point both reflexive lattices are free, so their quotient has no associated prime of codimension two. At a closed point the depth lemma gives depth at least one, excluding an isolated associated point.

It therefore admits a finite filtration with quotients \(i_*F\), where \(i:E\hookrightarrow X\) is one reduced exceptional component and \(F\) is torsion-free on \(E\). Here is a construction that retains the lower-dimensional information. For a component equation, take the kernel of multiplication
\(\mathcal Q\to\mathcal Q(E)\).
That kernel is annihilated by the component equation and is pure of dimension two; the quotient embeds into \(\mathcal Q(E)\), so it remains pure. Repetition reduces the generic divisor length and terminates. Preimages inside \(\mathcal B_r\) are reflexive by the same depth argument. Thus this is a filtration by actual intermediate lattices, not only a decomposition of their generic Smith lengths.

Consider one resulting step
\[
0\longrightarrow\mathcal B^-
\longrightarrow\mathcal B^+
\longrightarrow i_*F
\longrightarrow0,
\qquad
q=\operatorname{rank}_E F\in\{1,2,3\},
\qquad J^+=-c_1(\mathcal B^+).
\tag{EL28}
\]
Assume in this paragraph that \(E\) is smooth. The codimension-two part of the closed-immersion Riemann–Roch formula is
\[
\operatorname{ch}_2(i_*F)
=i_*\!\left(c_1(F)-\frac q2E|_E\right),
\qquad J^-=J^++qE.
\tag{EL29}
\]
It follows that
\[
\boxed{
N\bigl(\Theta(\mathcal B^-)-\Theta(\mathcal B^+)\bigr)
=N|_E\cdot
\left(c_1(F)+\frac q3J^+|_E
-\frac{q(3-q)}6E|_E\right).
}
\tag{EL30}
\]
The determinant \(c_1(F)\) includes the information that would appear as width curves in a nonsaturated quotient presentation. No such curve has vanished from the ledger.

Since \(N|_E\) is anti-nef, a concrete sufficient condition for this step to have nonnegative correction is
\[
-\left(c_1(F)+\frac q3J^+|_E
-\frac{q(3-q)}6E|_E\right)
\text{ is nef on }E.
\tag{EL31}
\]
For \(q=3\), the quotient \(\mathcal B^+|_E\to F\) has equal rank and is an isomorphism in codimension one on \(E\). Thus \(c_1(F)=c_1(\mathcal B^+|_E)=-J^+|_E\), and (EL30) is zero. Only rank-one and rank-two layers require a surface determinant estimate. Applied along a complete extraction chain, (EL31) transports any already-established initial sign for the actual starting lattice.

For the elementary differential quotient
\(\Omega_X^1\to i_*\Omega_E^1\)
from (EL24), \(q=2\), \(J^+=0\), and adjunction gives the class inside (EL30) as \(2K_E/3\). It is anti-nef on a weak del Pezzo surface. This verifies a geometric case of the criterion. It does not make (EL31) automatic for arbitrary intersecting point fibers or for singular exceptional surfaces; (EL10) and (EL12) remain valid in those cases.

## Certificate and remaining gap

A nonnegative value in (EL21) can be used without an asymptotic rank limit. The actual reflexive sheaf on \(X\)
\[
\mathcal F_{10}
=\bigl(\operatorname{Sym}^3\mathcal B_f\bigr)^{**}
\otimes(\det\mathcal B_f)^{-1}
\]
has
\[
\operatorname{rank}\mathcal F_{10}=10,
\qquad c_1(\mathcal F_{10})=0,
\qquad
-\operatorname{ch}_2(\mathcal F_{10})
=15\Theta(\mathcal B_f).
\tag{EL32}
\]
This is the splitting-principle identity on the smooth model, valid in codimension two for reflexive \(\mathcal B_f\). For a pullback \(L=f^*D\), all corrections from \(\mathcal B_f\subset\Omega_X^1\) and \(J_f^2\) are supported over points, so
\[
\Theta(\mathcal B_f)L=c_2(X)L.
\tag{EL33}
\]
Thus a proof of (EL22) for the prepared models supplies the initial input to the existing determinant-normalized compensation argument. A uniform strict margin supplies the corresponding real equality input.

There are two distinct remaining requirements. First, canonicality and the Nash valuation relation have not provided the upper bound for the horizontal cycle in (EL22), nor the determinant nefness in (EL31). Second, the universal-cluster bundle used at a quotient point is a different construction. It is not identified here with a symmetric power of \(\mathcal B_f\). If two such actual lattices are not nested, one must pass to their common reflexive intersection and retain both quotient corrections with their signs. A partial extraction does not by itself identify the quotient tower with the ordinary differential lattice.

The next geometric target is therefore the conormal evaluation cycle or the rank-one/rank-two quotient determinant, with its width retained. The divisorial Nash data and the existence of a crepant partial extraction alone do not complete that step.
