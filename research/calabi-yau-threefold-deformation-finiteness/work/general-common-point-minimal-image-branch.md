# A branch bound for the reduced common-point obstruction

Date: 2026-10-26. Status: a new uniform volume bound in the actual expected-codimension common-point sector when its full exceptional scheme is reduced and the target is nonfibered. The deduction awaits independent mathematical review. It does not cover nonreduced exceptional schemes, divisorial rank drop, or arbitrary Fourier–Mukai kernels.

## The result and its scope

Use the actual nodal ideal-kernel setting of the [source constraint](general-common-point-source-constraint.md). Thus \(X,Y\) are smooth projective strict Calabi–Yau threefolds, an equivalence \(D^b(Y)\simeq D^b(X)\) is given by the ideals of a flat family of connected reduced nodal curves on \(X\), the general curve is smooth, and every curve contains one point \(x\in X\). Assume that the full maximal-minor scheme \(B\subset Y\) of the gradient at \(x\) has codimension two. Retain its line bundle \(L\) and integer

\[
b=h^0(B,\mathcal O_B),\qquad
L^3=2b,\qquad h^0(Y,L)=b+2.
\tag{1}
\]

**Theorem.** Suppose in addition that \(B\) is reduced. Then either \(Y\) admits a nontrivial fibration, or

\[
\boxed{\qquad b\le49,\qquad L^3\le98.\qquad}
\tag{2}
\]

The bound in (2) concerns the particular nef and big line bundle supplied by the common-point complex. It does not assert that this line bundle is ample. In particular, (2) alone is not a proof of finiteness of all smooth crepant models of its ample model or of all fixed-source Fourier–Mukai partners.

When \(L\) is generated, the earlier [polarization bound](general-common-point-polarization-bound.md) already gives \(b\le9\). We therefore treat the residual case in which \(L\) is not generated and \(b\ge2\). The [trace-selection theorem](general-common-point-trace-selection.md#the-reduced-exceptional-case) and the [canonical-vertex theorem](general-common-point-canonical-vertex.md#the-minimal-degree-image-in-the-reduced-case) give all of the following actual geometric input:

* The base locus is one connected component \(B_0\) of \(B\), a reduced chain of smooth rational curves.
* The rational map \(|L|\) has generic degree two, with a three-dimensional minimal-degree image \(Z\subset\mathbf P^{b+1}\) of degree \(b-1\).
* The function-field involution extends to a regular involution of the canonical ample model \(W\) of \(L\), and \(K_W\simeq\mathcal O_W\).

These conclusions concern the actual kernel. An arbitrary double cover with the same Hilbert polynomial need not satisfy the canonical geometry used below.

## Resolving the full base ideal

The base ideal of \(|L|\) is exactly \(I_{B_0}\). Indeed, all sections vanish on the reduced \(B_0\), and the three gradient minors generate its ideal locally. Outside \(B_0\), the full system is generated. Blow up this ideal:

\[
\beta:\Omega=\operatorname{Bl}_{B_0}Y\longrightarrow Y,
\qquad E=\operatorname{Exc}(\beta),\qquad
M=\beta^*L-E.
\tag{3}
\]

Then \(M\) is globally generated. The blowup is smooth above the smooth locus of \(B_0\). At a node the center has local ideal \((z,uv)\), and its only singular blowup chart is \(uv=sz\). Consequently \(\Omega\) is normal Gorenstein canonical, with only ordinary threefold nodes. The blowup formula gives

\[
K_\Omega=E,
\qquad E\text{ is reduced and effective}.
\tag{4}
\]

We choose the canonical divisor in (4) using the nowhere-vanishing three-form on \(Y\). Since \(L|_{B_0}\simeq\mathcal O_{B_0}\), the blowup intersection formulas give

\[
(\beta^*L)^2E=\beta^*L\,E^2=0,
\qquad E^3=-\deg N_{B_0/Y}=2,
\tag{5}
\]

where \(\det N_{B_0/Y}=\omega_{B_0}\) and \(p_a(B_0)=0\). In particular,

\[
M^3=2b-2,
\qquad M^2E=2.
\tag{6}
\]

Write the Stein factorization of the morphism given by \(M\) as

\[
\Omega\xrightarrow{\rho}D\xrightarrow{\pi}Z.
\tag{7}
\]

Here \(D\) is normal, \(\rho\) is birational, and \(\pi\) is finite of degree two. Minimal-degree varieties are normal; the relevant classification is recalled in [Prokhorov, *On birational involutions of* \(\mathbf P^3\), Theorem 2.5.1](https://arxiv.org/pdf/1206.4985#page=5). Let \(H=\mathcal O_Z(1)\), so \(M=\rho^*\pi^*H\).

## The invariant degree-two divisor

Put

\[
E_D=\rho_*E,
\qquad \Delta=\pi_*E_D.
\tag{8}
\]

The divisor \(E_D\) represents \(K_D\) for the same rational three-form used in (4). It is invariant under the quadratic involution. To see this without assuming that the involution lifts to \(\Omega\), use its regular action on \(W\). The one-dimensional space \(H^0(W,\omega_W)\) is preserved, so the three-form changes by a scalar. Its divisor on \(D\) is therefore invariant. Finite pullback and pushforward of Weil divisors now give the exact cycle identity

\[
\boxed{\qquad \pi^*\Delta=2E_D.\qquad}
\tag{9}
\]

Projection formula and (6) give

\[
\boxed{\qquad H^2\Delta=2.\qquad}
\tag{10}
\]

Let \(R\) be the reduced branch divisor of \(\pi\). The trace decomposition has the form

\[
\pi_*\mathcal O_D=\mathcal O_Z\oplus\mathcal O_Z(-Q),
\qquad R\sim2Q
\tag{11}
\]

for a Weil divisor class \(Q\). This does not require flatness over the singular locus of \(Z\): the anti-invariant summand is rank-one reflexive, and the multiplication and ramification statements can be checked at every codimension-one discrete valuation ring. Normality of \(D\) makes every branch coefficient either zero or one. Hurwitz and the norm of a rational function give

\[
\boxed{\qquad
R\sim-2K_Z+\Delta,
\qquad [\Delta]=2[K_Z+Q]\text{ in }\operatorname{Cl}(Z).
\qquad}
\tag{12}
\]

Thus \(\Delta\) has both degree two and an even divisor class. The latter condition applies also when neither \(K_Z\) nor \(Q\) is Cartier.

## The discrepancy condition

There is one further restriction which records the canonical origin of the cover:

\[
\boxed{\qquad
\left(Z,\frac12R-\frac12\Delta\right)
\text{ has strictly positive log discrepancies.}
\qquad}
\tag{13}
\]

The boundary in (13) may have negative coefficients, so this is a klt subpair statement. Its log canonical divisor is rationally principal by (12).

Here is a proof which also keeps track of the choice of canonical divisor. By (9), finite Hurwitz pulls the subpair in (13) back to \((D,-E_D)\). With compatible canonical forms, \(K_D-E_D=0\), and its pullback to \(\Omega\) is represented by \(K_\Omega-E=0\). Therefore every divisorial valuation \(w\) over \(D\) satisfies

\[
A_{(D,-E_D)}(w)
=A_\Omega(w)+w(E)\ge1.
\tag{14}
\]

The last inequality uses that \(\Omega\) is canonical and \(E\) is effective Cartier. If \(w\) lies above a valuation \(v\) of \(Z\), with ramification index \(e\), the finite-cover discrepancy formula is

\[
A_{(D,-E_D)}(w)
=e\,A_{(Z,(R-\Delta)/2)}(v).
\tag{15}
\]

Equations (14)–(15) prove (13). The finite morphism formula applies to rational subboundaries as well as effective boundaries; see [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Proposition 5.20](https://doi.org/10.1017/CBO9780511662560). Equivalently, one can derive (15) directly from the ramification formula at the discrete valuation rings on a common normalization of models.

This step is essential. Effectivity of the class in (12), without (13), allows branch singularities incompatible with the canonical threefold \(\Omega\).

## A smooth scroll forces a fibration

Suppose

\[
Z=\mathbf P_{\mathbf P^1}
\bigl(\mathcal O(a)\oplus\mathcal O(c)\oplus\mathcal O(d)\bigr),
\qquad 1\le a\le c\le d.
\tag{16}
\]

Write \(F\) for a ruling plane and \(s=a+c+d=H^3\). The standard projective-bundle formulas are

\[
\operatorname{Pic}(Z)=\mathbf ZH\oplus\mathbf ZF,
\qquad H^2F=1,
\qquad K_Z=-3H+(s-2)F.
\tag{17}
\]

If \(\Delta\sim pH+qF\), then (10) gives \(q=2-ps\). Effectivity requires \(p\ge0\) and \(q+pd\ge0\); the latter follows by writing a section in \(\operatorname{Sym}^p(\mathcal O(a)\oplus\mathcal O(c)\oplus\mathcal O(d))\otimes\mathcal O(q)\). Hence

\[
p(a+c)\le2.
\tag{18}
\]

The even class in (12) makes \(p\) even. Since \(a+c\ge2\), equation (18) forces \(p=0\). Thus

\[
\Delta\in|2F|.
\tag{19}
\]

Every surface component of the image of \(E\) consequently lies in a ruling plane. The chain geometry shows that all of \(E\) maps into a single such plane. For completeness, when \(B_0\) has at least two components, its endpoint components have normal bundle \(\mathcal O\oplus\mathcal O(-1)\), and its interior components have normal bundle \(\mathcal O^{\oplus2}\), as restrictions of the normal bundle of the full nodal chain. The corresponding exceptional surfaces map, respectively, to planes and to lines under \(M\). Adjacent surfaces share an exceptional ruling fiber, and that fiber maps to a line. Thus all the intervening lines agree and lie in both endpoint planes. Distinct ruling planes in the smooth scroll are disjoint, so the endpoint planes agree. For a one-component chain, the image of \(E\) is irreducible, and (19) gives the same conclusion.

It follows that the composite \(\Omega\to Z\to\mathbf P^1\) is constant on every fiber of \(\beta\). Since \(Y\) is normal, this morphism descends to \(Y\to\mathbf P^1\); its Stein factorization is a nontrivial fibration. Thus a nonfibered \(Y\) cannot have a smooth scroll as its minimal-degree image. No bound on the scroll degree is needed in this case.

## A scroll with a point vertex

Now let

\[
Z=S(0,a,c),\qquad 1\le a\le c,
\qquad s=a+c=\deg Z=b-1.
\tag{20}
\]

Its standard small resolution is

\[
\eta:\widetilde Z
=\mathbf P_{\mathbf P^1}(\mathcal O\oplus\mathcal O(a)\oplus\mathcal O(c))
\longrightarrow Z.
\tag{21}
\]

The exceptional locus is the zero section \(C_0\simeq\mathbf P^1\). Since \(\eta\) is small,

\[
\operatorname{Cl}(Z)=\mathbf ZH\oplus\mathbf ZF,
\qquad K_Z=-3H+(s-2)F,
\tag{22}
\]

and sections of a divisorial sheaf are computed on \(\widetilde Z\). These assertions, including the distinction from the line-vertex case below, are [Ferraro, *Weil divisors on rational normal scrolls*, Proposition 2.1, Corollary 2.2 and Proposition 3.9](https://arxiv.org/pdf/math/0105081#page=3).

As above, write \(\Delta\sim pH+(2-ps)F\). Effectivity gives \(pa\le2\), and (12) makes \(p\) even. There are only two possibilities:

\[
\Delta\in|2F|,
\quad\text{or}\quad
a=1,\quad \Delta\in|2H-2cF|.
\tag{23}
\]

The case \(a=c=1\) already has \(b=3\). If \(a=1,c\ge2\), the second linear system in (23) consists of twice the plane \(G\sim H-cF\), because its only projective-bundle monomial is the square of the highest-degree coordinate. Then

\[
R\in|8H+(2-4c)F|.
\tag{24}
\]

Use fiber coordinates \(u,v,w\) associated to \(\mathcal O,\mathcal O(1),\mathcal O(c)\). A term with exponent at most one in \(w\) has coefficient degree at most \(9-3c\). If \(c>3\), every section in (24) is divisible by \(w^2\), so its divisor contains \(2G\). This contradicts reducedness of the branch divisor. Thus this horizontal alternative has

\[
c\le3,\qquad b\le5.
\tag{25}
\]

It remains to handle the vertical alternative \(\Delta\in|2F|\). Its branch class is

\[
R\in|6H+(6-2a-2c)F|.
\tag{26}
\]

Near the generic point of \(C_0\), set \(u=1\), and use transverse coordinates \(v,w\) corresponding to degrees \(a,c\). A monomial \(v^i w^j\) in the branch equation can occur only if

\[
i,j\ge0,\qquad i+j\le6,
\qquad ai+cj+6-2a-2c\ge0.
\tag{27}
\]

The generic point of \(C_0\) is outside the vertical divisor \(\widetilde\Delta\). Because \(\eta\) is small, it is crepant for the subpair (13). The transverse weighted valuation of weights \((r,t)\) therefore has log discrepancy

\[
r+t-\frac12\min\{ri+tj:\text{the corresponding coefficient is nonzero}\}>0.
\tag{28}
\]

Only two weights are needed.

First suppose \(a>6\). For weights \((1,1)\), equation (28) requires a term of ordinary degree at most three. Among the terms satisfying \(i+j\le3\), every term except \(w^3\) has coefficient degree at most \(6-a<0\): at fixed total degree the coefficient degree increases with \(j\), and the largest alternative is \(vw^2\). Thus \(w^3\) must be allowed, which gives

\[
c\ge2a-6.
\tag{29}
\]

For weights \((1,2)\), equation (28) requires a term with \(i+2j\le5\). The largest possible coefficient degrees for \(j=0,1,2\) are respectively

\[
3a-2c+6,\qquad a-c+6,\qquad 6-a.
\tag{30}
\]

At least one must be nonnegative. Since \(a>6\), the last is negative, and the first two possibilities imply

\[
c\le\max\left\{\frac32a+3,a+6\right\}
=\frac32a+3.
\tag{31}
\]

Combining (29) and (31) gives

\[
a\le18,\qquad c\le30,\qquad a+c\le48.
\tag{32}
\]

If instead \(a\le6\), reducedness of \(R\) gives a sufficient simpler estimate. A term with exponent at most one in \(w\) has coefficient degree at most \(3a+6-c\). If that number were negative, every section of (26) would contain \(w^2\), contradicting reducedness along the prime divisor \(w=0\). Hence

\[
c\le3a+6\le24,
\qquad a+c\le30.
\tag{33}
\]

All point-vertex cases therefore satisfy

\[
\boxed{\qquad b=a+c+1\le49.\qquad}
\tag{34}
\]

The estimate is a necessary condition, not an existence assertion at its endpoint. The two valuations simply exclude branch equations whose transverse double cover would have nonpositive log discrepancy.

## A scroll with a line vertex

The remaining scroll type is

\[
Z=S(0,0,c)\simeq\mathbf P(1,1,c,c),
\qquad c=\deg Z=b-1.
\tag{35}
\]

Let \(P\) denote its positive Weil generator, so \(H=cP\), \(H^2P=1\), and

\[
K_Z=-(2c+2)P,\qquad
\Delta\in|2P|,\qquad
R\in|(4c+6)P|.
\tag{36}
\]

Assume \(c>6\). Write the weighted coordinates as \(x,y,u,v\), of weights \(1,1,c,c\). The divisor \(\Delta\) is a binary quadratic in \(x,y\). Every monomial defining \(R\) has transverse \((x,y)\)-degree at least six, since that degree is nonnegative and congruent to six modulo \(c\).

At the generic point of the vertex line, the transverse quotient is \(\mathbf A^2/\mu_c(1,1)\). Its first toric divisor has valuation \(\nu(x)=\nu(y)=1/c\) and log discrepancy \(2/c\). Therefore

\[
\nu(\Delta)=\frac2c,\qquad
\nu(R)\ge\frac6c,
\tag{37}
\]

and the subpair log discrepancy is

\[
A_{(Z,(R-\Delta)/2)}(\nu)
\le\frac2c-\frac12\left(\frac6c-\frac2c\right)=0.
\tag{38}
\]

This contradicts (13). Thus

\[
\boxed{\qquad c\le6,\qquad b\le7.\qquad}
\tag{39}
\]

The calculation uses the quotient valuation with its rational normalization; scaling it to an integral divisorial valuation does not change the sign of (38).

## Completion and remaining scope

The minimal-degree classification leaves only projective space, a quadric, and the cone over the Veronese surface besides the scroll cases. Their degrees are at most four, so \(b\le5\). The smooth scroll case gives a fibration, the point-vertex case gives (34), and the line-vertex case gives (39). This proves (2), together with the prior \(b\le9\) theorem when \(L\) is generated.

For a fixed source \(X\), the fibered alternative lies in the already finite collection of [actual fibered Fourier–Mukai partners](general-counterexample-construction.md). The new conclusion is a bounded common-point nef volume on the remaining reduced sector. It does not bound all kernels over those partners, nor replace the missing argument for arbitrary geometric partner components.

Reducedness is used twice in an essential way: to identify the full base ideal with the ideal of a rational chain, making \(\Omega\) canonical with \(K_\Omega=E\ge0\), and in the established hyperelliptic argument giving the actual degree-two minimal-degree image. The companion on [nonreduced trace geometry](general-common-point-nonreduced-trace.md) keeps track of the further nilpotent obstruction. The [quotient-index companion](general-common-point-quotient-index.md) gives an independent description of the remaining involution quotient at the isolated base point; the present branch estimate does not assume that its polarization is Cartier.
