# Global quotient curve and normalized transition

Date: 2026-10-23. Status: simultaneous free control polarizations inherited from the global double cover; explicit smooth containing surfaces for actual rational curves; a degree bound in a detected contraction branch; a prime-divisor multiplicity inequality; and a normalized transition invariant that removes the supporting-polarization denominator problem. These new deductions remain subject to independent review. A general exclusion of the single-node exception and a finite terminal class remain unproved.

Subsequent update: [intrinsic transition selection](general-intrinsic-transition-selection.md) uses an actual movable inherited divisor with \(a/6<\delta_J\le s-2\) to select a big first small wall on the original endpoint. Its mixed and cubic flop budgets bound every actual first-wall curve by \((AC)^3\le(a-2\delta_J)^3/(6\delta_J-a)^2\). A suitable subset, smoothability of the selected single-node alternative, and bounded terminal numerical forms remain unproved.

## Scope and notation

Work in the free complete quasi-étale double-map branch. Thus \(X\) is a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), \(H\) is primitive, ample and globally generated, and its complete map has degree two. Let \(\sigma\) be the symplectic deck involution and \(f:X\to Y=X/\sigma\). Write

\[
d=H^3,\quad c=c_2(X)H,\quad a=d/2,\quad
s=h^0(X,H)=a/3+c/12.
\tag{1}
\]

Assume every fixed component has positive genus, so the [simultaneous quotient smoothing](general-low-genus-quotient-selection.md) applies. On the crepant resolution \(q:Z\to Y\), let \(E_i\) be the disjoint exceptional ruled surfaces and put

\[
L=q^*A_0,\qquad 2B\sim\sum_iE_i,\qquad N=2L-B,
\qquad H=f^*A_0.
\tag{2}
\]

The established [global Ulrich construction](general-quasietale-geometric-selection.md#setting) gives that \(N\) is globally generated and defines a birational morphism. This actual positivity of the double cover is the input used below.

Let \(M\) be a sufficiently general smooth endpoint, and let \(A\) be the extension of \(A_0\). Label the surviving elliptic classes \(D_1,\ldots,D_e\), and write \(\delta_i=HC_i\) for their positive integral degrees. Set \(T_{\mathrm{ell}}=\sum_{i=1}^e\delta_i\). Then

\[
A^3=a,\qquad c_2(M)A=c_A=2a+c,\qquad
T_{\mathrm{ell}}\le T:=\sum_{\mathrm{all}\ i}HC_i=4s.
\tag{3}
\]

The divisor lattice has integral \(x\)-coordinate in the rational basis \(A,D_i\), and

\[
F(x,y)=ax^3-6xQ(y),\qquad Q(y)=\sum_i\delta_i y_i^2,
\qquad c_2(M)(xA+y)=c_Ax.
\tag{4}
\]

The endpoint \(A\) remains ample, free, primitive, and its complete map is birational. Indeed, the central \(A_0\) gives the finite birational normalization map onto the complete-map image; generation and generic degree one persist in its polarized smoothing, as in the earlier [polarization-transfer argument](general-persistent-involution-selection.md#transfer-of-the-free-polarization). This argument does not use the absence of elliptic components.

## Free control polarization from the cover

**Theorem.** The smoothing endpoint can be chosen so that all \(2^e\) classes

\[
\boxed{P_\varepsilon=4A+\sum_{i=1}^e\varepsilon_iD_i,
\qquad \varepsilon_i\in\{-1,1\}}
\tag{5}
\]

are globally generated and define birational morphisms. In particular they are nef and big, and every effective curve \(C\subset M\) satisfies

\[
\boxed{\sum_i|D_i\cdot C|\le4A\cdot C.}
\tag{6}
\]

**Proof.** First take any subset \(J\) of the elliptic components on \(Z\), and define

\[
P_J=4L-\sum_{i\in J}E_i
=2N+F_J,\qquad F_J=\sum_{i\notin J}E_i,
\tag{7}
\]

where the final sum includes the higher-genus components. The disjointness of the exceptional surfaces gives an exact sequence

\[
0\longrightarrow\mathcal O_Z(2N)
\longrightarrow\mathcal O_Z(P_J)
\longrightarrow
\bigoplus_{i\notin J}\mathcal O_{E_i}(4L)
\longrightarrow0.
\tag{8}
\]

Since \(N\) is nef and big, \(H^1(Z,2N)=0\). Every bundle \(4L|_{E_i}\) is the pullback of a globally generated bundle on \(C_i\). Thus its sections lift through (8). These sections generate \(P_J\) along \(F_J\), while sections of \(2N\), multiplied by the defining section of \(F_J\), generate away from \(F_J\). Hence \(P_J\) itself is globally generated; no unknown multiple is needed.

The same subsystem retains the birational map of \(2N\) off \(F_J\), so \(P_J\) is big and birational. It also follows directly that \(P_J\) is nef: outside the exceptional surfaces use \(2N+F_J\); on \(E_i\notin J\) its restriction is \(4L|_{E_i}\); on \(E_i\in J\) it is \(2N|_{E_i}\).

Take \(J\) to be the full elliptic set. Each elliptic Wilson reflection changes the sign of the corresponding \(E_i\). Its geometric realization is through a total-space flop restricting to an isomorphism between very general smooth fibers. The marked action is the indicated reflection, and the common generic nef cone is preserved. These are [Lutz, *The Morrison cone conjecture under deformation*, Propositions 4.11–4.12 and Corollary 4.14](https://arxiv.org/html/2410.05949v3#S4.SS3). Because \(P_J\) is free with vanishing higher cohomology, it stays free on a neighborhood. Transport through the finitely many fiber isomorphisms puts all its sign transforms on one sufficiently general \(Z_t\), simultaneously free and birational.

Choose \(t\) also in the locus where the higher-genus exceptional surfaces leave the nodal curves used in the quotient smoothing. Every sign transform has degree zero on those curves. It descends Cartier through their small contraction. Rational singularities identify its cohomology with that on \(Z_t\); nef and big vanishing gives \(H^1=0\). Generation and birationality therefore persist across a common smoothing neighborhood. This produces (5) on one \(M\).

Apply nefness with \(\varepsilon_i\) opposite to the signs of \(D_iC\). This proves (6). \(\square\)

The numerical data of every control class are

\[
P_\varepsilon^3=64a-24T_{\mathrm{ell}},\qquad
AP_\varepsilon^2=16a-2T_{\mathrm{ell}},\qquad
c_2(M)P_\varepsilon=4c_A.
\tag{9}
\]

For the residual range \(c\le24\), the first expression is at least \(32a-8c>0\), since \(s\ge5\) gives \(a\ge9\). Its positivity also follows directly from the birational construction.

The convex hull of (5) shows that the nef slice \(x=1\) contains the coordinate box

\[
|y_i|\le\tfrac14.
\tag{10}
\]

This is a genuine global restriction on the endpoint. It excludes the arbitrarily shrinking formal nef cones from the preceding note.

## A detected contraction has controlled curve degree

**Proposition.** Suppose one control class \(P_\varepsilon\) is not ample. Its contraction contains an effective curve \(C\) with

\[
\boxed{A\cdot C\le16a-2T_{\mathrm{ell}}\le16a.}
\tag{11}
\]

The contraction is supported by an integral class with \(x=4\). For Picard rank at least three, any primitive birational facet containing this contraction is small.

**Proof.** The complete map of \(P_\varepsilon\) is birational. Its Stein factorization is a nontrivial birational contraction. The [intersection-rank restriction](general-intrinsic-quotient-endpoint.md#divisorial-contraction-restriction) excludes a divisor mapped to a point, so every fiber has dimension at most one.

Take two general hyperplanes through the image of a contracted curve. Their pullbacks intersect properly in an effective curve cycle containing that curve: a divisor mapped to a curve is not contained in a general such hyperplane, and there is no divisor mapped to the chosen point. Intersecting this cycle with the ample class \(A\) gives

\[
A\cdot C\le AP_\varepsilon^2,
\]

which is (11). The primitive-facet statement is the earlier exclusion of primitive divisorial contractions in rank at least three. \(\square\)

This gives an actual selected degree bound when a control polarization lies on the boundary. The missing alternative is that every \(P_\varepsilon\) is ample. The existence of an arbitrary small wall does not put one of these specified classes on it.

If all original fixed components are elliptic, the actual half-branch class also survives. In that case the same argument applies to \(2A-\frac12\sum D_i\) and its sign transforms, with \(x=2\) and the sharper degree bound \(A\cdot C\le4a-T_{\mathrm{ell}}/2\), whenever such a class is nonample.

## An explicit containing surface

The unknown containing-surface degree in the [previous wall inequality](general-integral-endpoint-selection.md#a-geometric-wall-degree-bound-from-a-containing-surface) can now be removed for every actual rational curve.

**Theorem.** Let \(C\simeq\mathbf P^1\subset M\) be a smooth curve, and put \(\alpha=A\cdot C\). There is a smooth irreducible surface

\[
\boxed{S\in|4\alpha A|,\qquad C\subset S.}
\tag{12}
\]

**Proof.** The ample, free complete map of \(A\) is birational. Its image cannot be a variety of minimal degree, since such a variety is rational, whereas \(M\) has Kodaira dimension zero. Therefore \(2A\) is very ample by [Gallego–Purnaprajna, *Very ampleness and higher syzygies for algebraic surfaces and Calabi–Yau threefolds*, Part 2, Theorem 1.7(1), p. 37](https://arxiv.org/pdf/alg-geom/9703036#page=37).

In the \(2A\)-embedding, \(C\) has degree \(D=2\alpha\ge2\), and its linear span has dimension at least two. In that span, the [Gruson–Lazarsfeld–Peskine regularity theorem, Theorem 1.1, journal p. 494](https://commack.math.stonybrook.edu/robert.lazarsfeld/Reprints/Gruson.Laz.Peskine.Castelnouvu.Bound.pdf#page=4) makes its ideal at most \(D\)-regular. Thus its degree-\(D\) ideal is globally generated. The same is true in the full ambient projective space: lift equations from the span and add its linear equations multiplied by degree-\((D-1)\) monomials.

Restriction gives global generation of \(\mathcal I_{C/M}(4\alpha A)\). Bertini gives smoothness of a general member away from \(C\). Along \(C\), its derivative is a section of the globally generated rank-two bundle

\[
(\mathcal I_C/\mathcal I_C^2)(4\alpha A).
\]

At a point of \(C\), vanishing imposes two independent linear conditions. An incidence argument over the one-dimensional curve shows that a general section vanishes nowhere there. The surface is consequently smooth along \(C\) as well. Ampleness and Kodaira vanishing give connectedness, so the smooth surface is irreducible. \(\square\)

For a \((-1,-1)\)-curve, set \(\beta_i=D_i\cdot C\). Substituting \(m=4\alpha\) in the established Hodge-index inequality gives

\[
\boxed{
\sum_i\frac{\beta_i^2}{\delta_i}
\le32\alpha^3+16\alpha+\frac{2\alpha^2}{a}.
}
\tag{13}
\]

Thus the required surface degree is now explicit and independent of the volume. The remaining unrestricted variable is the degree \(\alpha\) of the selected curve itself. In the detected branch (11), one may take \(m\le64a\).

## Prime divisors detecting a small curve

There is a second global constraint on a single \((-1,-1)\)-curve that uses the minimal positive integral \(x\)-coordinate.

For an elliptic subset \(J\), put \(\delta_J=\sum_{i\in J}\delta_i\). For any signs \(\varepsilon_i\), the central resolution satisfies

\[
H^2\!\left(Z,L+\sum_{i\in J}\varepsilon_iE_i\right)
=H^3\!\left(Z,L+\sum_{i\in J}\varepsilon_iE_i\right)=0.
\tag{14}
\]

For \(-E_i\), use the restriction sequence and \(H^1(C_i,A_0|_{C_i})=0\). For \(+E_i\), relative duality on the elliptic ruled surface gives

\[
R^1(p_i)_*\mathcal O_{E_i}(L+E_i)=A_0|_{C_i},
\]

whose first cohomology vanishes. Disjointness lets one apply these sequences successively. The vanishing survives the resolution deformation and nodal smoothing, because the classes descend across the higher-genus nodes. All finitely many choices can be imposed on the same endpoint.

Consequently the class

\[
G=A+\sum_{i\in J}\varepsilon_iD_i
\]

has

\[
h^0(M,G)\ge\chi(M,G)=s-\delta_J.
\tag{15}
\]

If \(\delta_J<s\), it is effective. Every prime effective divisor has positive integral \(x\)-coordinate, so an effective divisor with total \(x=1\) must be one reduced prime. If \(s-\delta_J\ge2\), its complete linear system has no fixed divisor.

**Proposition.** Let \(C\) be a \((-1,-1)\)-curve and let \(G\) be an effective class in (15). Put

\[
\alpha=A\cdot C,\qquad b=-G\cdot C>0.
\]

Then

\[
\boxed{\alpha\,b(b-1)\le2(a-\delta_J+1).}
\tag{16}
\]

**Proof.** Let \(u\) be the multiplicity of the prime divisor \(G\) along \(C\). Its first nonzero normal jet is a section of

\[
\operatorname{Sym}^uN_{C/M}^{\vee}\otimes\mathcal O_C(G)
\simeq\mathcal O_{\mathbf P^1}(u-b)^{\oplus(u+1)}.
\]

Thus \(u\ge b\). A general smooth member \(S\in|A|\) meets \(C\) in \(\alpha\) distinct points at which this multiplicity is \(u\). The curve \(\Gamma=G\cap S\) is integral by Bertini, and adjunction gives

\[
p_a(\Gamma)=1+\tfrac12(AG^2+A^2G)=a-\delta_J+1.
\]

At each of those \(\alpha\) points, its plane-curve delta invariant is at least \(u(u-1)/2\). The sum of delta invariants is at most its arithmetic genus. Therefore \(\alpha u(u-1)\le2(a-\delta_J+1)\), proving (16). \(\square\)

Taking signs opposite to the \(\beta_i\), this bounds a curve whenever a subset with \(\delta_J<s\) satisfies \(\sum_{i\in J}|\beta_i|>\alpha\). More quantitatively, if

\[
\sum_{i\in J}|\beta_i|\ge(1+\eta)\alpha,
\qquad\eta>0,
\]

then

\[
\alpha\le
\max\left\{\frac2\eta,
\left(\frac{4(a+1)}{\eta^2}\right)^{1/3}\right\}.
\tag{17}
\]

The uniform width (6) does not guarantee such a detecting subset. Large-degree elliptic components, or small individual \(|\beta_i|/\alpha\), can prevent this particular prime-divisor argument from applying.

## Nearest-wall transition preserves the intrinsic class

A separate mechanism avoids bounding denominators of supporting polarizations. It applies more generally to any smooth strict Calabi–Yau threefold with an intrinsic ample ray and cubic/Chern data (4).

Let

\[
K=\{y:A+y\text{ is nef}\}
\]

be the nef slice \(x=1\). It is a compact convex body containing \(0\) in its interior, and it lies in \(Q(y)\le a/6\).

**Theorem.** Suppose the nef boundary contains a big point. Choose a point of \(\partial K\) minimizing \(Q(y)\). It lies in the relative interior of a single rational big facet. Write its wall functional as

\[
\ell(xA+y)=\alpha x+\sum_i\beta_i y_i,\qquad\alpha>0,
\]

and set

\[
R=\sum_i\frac{\beta_i^2}{\delta_i}.
\]

The selected point spans the rational nef ray

\[
U=A-\frac{\alpha}{R}\sum_i\frac{\beta_i}{\delta_i}D_i,
\qquad
a_*:=a-\frac{6\alpha^2}{R}>0.
\tag{18}
\]

If this facet defines a primitive small contraction and its target has a projective smoothing, the smoothing endpoint again has the intrinsic Lorentz cubic form. Its intrinsic positive-cube ample ray is the extension of \(U\).

**Proof.** Every cubic-null point of \(\partial K\) has \(Q=a/6\). An existing big boundary point has smaller \(Q\), so the minimizing point is big. Local rational polyhedrality applies near it. The largest centered \(Q\)-ball contained in \(K\) has a unique tangent hyperplane at this contact point; every active facet would have to be that same tangent hyperplane. Thus the contact lies in the relative interior of one facet.

Minimizing \(Q(y)\) subject to \(\alpha+\sum\beta_i y_i=0\) gives (18). Its coefficients are rational, and its cube is \(a_*>0\). A sufficiently divisible multiple descends to an ample Cartier line bundle on the contraction target.

For a primitive small contraction with isolated Gorenstein terminal singularities, the exceptional curve classes span one rational line. A smoothing identifies its rational second cohomology with

\[
V=\ker\ell\subset H^2(M,\mathbb Q).
\tag{19}
\]

This follows from the contraction sequence and the vanishing of second cohomology of the three-dimensional hypersurface Milnor fibers. Rational singularities and flat Riemann–Roch preserve the cubic and Chern pairings for classes descending to the target. The descended multiple of \(U\) extends and stays ample.

Write a point of \(V\) as

\[
y=-\frac{\alpha x}{R}
\left(\frac{\beta_i}{\delta_i}\right)_i+z,
\qquad\sum_i\beta_i z_i=0.
\]

The two terms are \(Q\)-orthogonal. Restriction of (4) is therefore

\[
\boxed{
F|_V=x\left(a_*x^2-6Q(z)\right),\qquad
c_2|_V=c_Ax.
}
\tag{20}
\]

The restricted \(Q\) is positive definite. Equation (20) identifies \(U\) as the unique positive-cube ray whose square is proportional to \(c_2\), exactly as before. Its extension is ample, proving the assertion. \(\square\)

For rank at least three, the earlier intersection-rank theorem makes this selected facet small. Its target is smoothable unless it contracts just one \(\mathbf P^1\) to an ordinary double point, by [Gross, *Deforming Calabi–Yau threefolds*, corrected 2025 version, Theorem 5.1](https://arxiv.org/pdf/alg-geom/9506022v2#page=38). The existence of a big facet is already forced in rank at least five by the [isotropic small-contraction theorem](general-intrinsic-quotient-endpoint.md#forced-small-contraction).

No assertion of smoothability is added in the single-node case. The theorem uses a smooth transition, not an ordinary flop; the latter destroys the factored cubic in rank at least four.

## A denominator-free volume implication

For any endpoint with the intrinsic ray, define

\[
J(M)=\frac{P^3}{\bigl(c_2(M)P\bigr)^3},
\tag{21}
\]

where \(P\) is any positive representative of that ray. Scaling \(P\) cancels, so \(J\) is an invariant of the unpolarized deformation type.

The nearest-wall smooth transition satisfies

\[
\boxed{
J(M_{\mathrm{new}})
=\frac{a-6\alpha^2/R}{c_A^3}
<
\frac a{c_A^3}
=J(M).
}
\tag{22}
\]

This remains true even when the primitive integral generator of the new ray is a large multiple of \(U\). Thus no bound on that denominator is needed.

For the initial actual quotient endpoint, (10) implies the quantitative first-step bound

\[
Q(U-A)\ge\frac{\min_i\delta_i}{16},
\qquad
J(M)-J(M_{\mathrm{new}})
\ge\frac{3\min_i\delta_i}{8c_A^3}.
\tag{23}
\]

The lattice and control box need not survive later transitions; the strict decrease (22) does survive wherever the theorem can be applied again.

**Conditional volume consequence.** Suppose every source under consideration reaches, by such smooth transitions, an endpoint in a collection of finitely many unpolarized deformation types. Let \(\varepsilon>0\) be the minimum of their intrinsic \(J\)-values. Then the original free source satisfies

\[
\varepsilon\le J(M_{\mathrm{initial}})
=\frac a{(2a+c)^3}
\le\frac1{8a^2},
\]

and consequently

\[
\boxed{a\le(8\varepsilon)^{-1/2},
\qquad H^3=d\le(2\varepsilon)^{-1/2}.}
\tag{24}
\]

The hypotheses are substantive: the selected small contraction must be smoothable at each needed step, and the terminal collection must be finite. The result removes the integral supporting-volume obstacle without claiming either hypothesis.

## Remaining global selection

The global cover now gives free control polarizations of fixed \(x\)-height and the uniform curve inequality (6). If one is nonample, it selects curves of degree at most \(16a\). For arbitrary actual rational curves, the containing-surface degree is explicitly \(4A\cdot C\), and a detectable prime divisor improves the degree estimate to (17).

What remains is to select the right curve or transition: the control polarizations may all be ample; a forced small wall may fail the prime-divisor detection condition; and the nearest wall may be the single-node exception. The normalized invariant (22) shows that supporting-polarization denominators are no longer an independent obstruction along smooth transitions. Single-node geometry and the low-rank terminal case remain the central unresolved issues.
