# A single syzygy detects every retained-union obstruction

Date: 2026-10-14. Status: explicit functionals on the three previously computed union-obstruction characters, an exact higher-order source formula, and all-order preservation of the moving union in a specified six-generator sector. No unrestricted component-preservation claim is made.

## Functional

Retain the integrated ring \(R\), the ideal \(J=(B,C,E,z_0,\ldots,z_{18})\), and \(N=R/J\) from the [union calculation](flag-coupled-union-obstruction.md). Its complete projected quotient target is

\[
Q_0=Q_{w_A}\oplus Q_{w_B}\oplus Q_{w_C},
\qquad \dim Q_{w_\nu}=1,
\]

where the characters in the lattice \((u,E,z_0,z_{18},p)\) are

\[
w_A=(2,0,0,-1,-1),\quad
w_B=(0,0,0,-1,1),\quad
w_C=(1,0,0,-1,0).
\]

Write \(F_g=g-\text{tail}_g\) for a central quadratic generator. If \(\phi\) is a projected compatible correction in the indicated character, the following three scalars give coordinates on the corresponding one-dimensional quotient:

\[
\ell_A(\phi)=\frac12[u^2]\phi(F_{xz_{18}}),\qquad
\ell_B(\phi)=-[A^2]\phi(F_{xz_{18}}),\qquad
\ell_C(\phi)=\frac12[ua]\phi(F_{xz_{18}}).
\tag{1}
\]

Brackets mean coefficients in the retained standard-monomial basis. Each functional vanishes on every linear translation of the discarded coordinates. Thus no quotient reduction is needed to evaluate (1).

The [targeted certificate](flag-coupled-union-functional-calculation.py) gives representatives \(\eta_A,\eta_B,\eta_C\), normalized by \(\ell_\nu(\eta_\nu)=1\). Put \(z=z_{18}\); all values outside the five rows below are zero.

| Generator | \(\eta_A\) | \(\eta_B\) | \(\eta_C\) |
| --- | --- | --- | --- |
| \(F_{xz}\) | \(T^2+vb-v^2/2-2ub+2u^2\) | \(Ax-A^2-yA/2\) | \(2u(p+a)\) |
| \(F_{bz}\) | \(2cT\) | \(Av-yb/2+yv/2-pT/2\) | \((2b-v+2u)T\) |
| \(F_{vz}\) | \(2qT\) | \(A(v-d)-yd/2+aT\) | \(2(d+v)T\) |
| \(F_{pz}\) | \((2u+v-2b)T\) | \(0\) | \(2(p+a)T\) |
| \(F_{Tz}\) | \((2u+v)q-2cv\) | \(0\) | \((2u+v)d-2vb+2v^2\) |

For example, the first entry of \(\eta_A\) equals \(T^2+2ac\) in the core ring, using its equation for \(ac\). The older projected value \(F_{bz_{18}}\mapsto2cT\) is part of this same class, but the \(u^2\) coefficient in \(F_{xz_{18}}\) is a simpler detecting coordinate.

## Missing global relation

Both central equations \(F_{xz_1}\) and \(F_{xz_{18}}\) have zero tail. Their exact syzygy is simply

\[
z_{18}F_{xz_1}-z_1F_{xz_{18}}=0.
\tag{2}
\]

The full linear compatibility system retains (2). In the three characters above, the coefficient rows for its standard cubic outputs \(u^2z_1,A^2z_1,uaz_1\), respectively, are

\[
-[u^2]\phi(F_{xz_{18}})=0,\qquad
-[A^2]\phi(F_{xz_{18}})=0,\qquad
-[ua]\phi(F_{xz_{18}})=0.
\tag{3}
\]

Each row has exactly one unknown. The certificate constructs these rows directly and verifies them; no global kernel calculation is needed. Projection modulo \(J\) deletes their cubic outputs because each contains \(z_1\). This explains exactly why the three classes survive in the projected system but fail in the full first-order system.

Only the fixed pair \((xz_1,xz_{18})\) is used. The analogous row near the far endpoint can have additional unknowns; there is no assertion that every interior index gives a singleton row.

## Higher-order source

Use the tail convention

\[
F_{xz_i}=xz_i-f_i,\qquad f_i\bmod\mathfrak m=0.
\]

Suppose a formal homogeneous flat family has been determined through parameter order \(n-1\), and its moving union has been straightened through that order. Let \(\rho_n\) be the order-\(n\) coefficient of the reduced S-pair

\[
\operatorname{NF}_{<n}\bigl(z_1f_{18}^{<n}-z_{18}f_1^{<n}\bigr),
\tag{4}
\]

formed from the known lower-order tails, with the usual parameter-adic truncation. Write \(\rho_{A,n},\rho_{B,n},\rho_{C,n}\) for the coefficients of \(u^2z_1,A^2z_1,uaz_1\) in their respective characters. If \(h_n\) is an order-\(n\) correction of the tails, its union-obstruction coordinates are forced to be

\[
\ell_A(h_n)=-\frac12\rho_{A,n},\qquad
\ell_B(h_n)=\rho_{B,n},\qquad
\ell_C(h_n)=-\frac12\rho_{C,n}.
\tag{5}
\]

The sign follows because the linearized S-pair remainder is the negative of the Hom-syzygy matrix: the row in (3) is \(-h_M\), while adding the new tail changes the remainder by \(+h_M\). Thus flatness requires \(h_M=-\rho_{M,n}\).

Formula (5) is a sharp inhomogeneous source formula, rather than a new tangent-vanishing statement. Its coefficient is a unit, but that unit solves the correction in terms of the earlier remainder. It does not force the correction to vanish unless the corresponding source vanishes. In particular, if both \(f_1^{<n}\) and \(f_{18}^{<n}\) are zero, the source is identically zero regardless of all other deformed equations. This observation is sufficient for the order-two application below.

## Simultaneous normalization

The detecting-head image may be computed modulo all ambient derivations while the union is separately straightened. These two operations are compatible here. Let \(V=\operatorname{Hom}_S(I,R)_0\), and let

\[
h:V\longrightarrow R_2\oplus R_2,\qquad
h(\phi)=\bigl(\phi(F_{xz_1}),\phi(F_{xz_{18}})\bigr).
\]

The central standard monomials give a direct sum \(R_2=N_2\oplus J_2\), identifying \(N_2\) with the pure-core subspace. Split the ambient linear derivations as \(D=D_{\mathrm{pres}}\oplus D_{\mathrm{out}}\): the first summand preserves the linear ideal \(J\), while the second sends discarded coordinates to core coordinates and fixes core coordinates. Since the two detecting equations are the monomials \(xz_1,xz_{18}\),

\[
h(D_{\mathrm{pres}})\subset J_2\oplus J_2,\qquad
h(D_{\mathrm{out}})\subset N_2\oplus N_2.
\tag{7}
\]

Indeed an outgoing translation gives \(\delta(xz_i)=x\,\delta z_i\), and central reduction of a pure-core polynomial remains pure core.

The established first-order union vanishing allows every global tangent to be straightened into a representative \(\phi_J\) preserving \(J\), so \(h(\phi_J)\in J_2^2\). Suppose its image modulo all ambient derivations is represented by another vector \(w\in J_2^2\), and write \(h(\phi_J)-w=h(d_{\mathrm{pres}})+h(d_{\mathrm{out}})\). The direct sum and (7) force \(h(d_{\mathrm{out}})=0\). Therefore subtracting only \(d_{\mathrm{pres}}\) realizes the same detecting-head normalization while preserving \(J\). In particular a tangent with zero detecting-head class can be represented with both detecting heads exactly zero and still preserve \(J\).

Choosing homogeneous representatives makes this argument compatible with the residual torus. The linear ambient changes extend to formal invertible coordinate changes, so the argument applies to the first-order part of an actual higher-order family, not just to an abstract quotient vector space.

The [global quadratic persistence calculation](flag-coupled-quadratic-union-persistence.md) supplies seven detecting-head image representatives, all preserving \(J\), and proves that no character supporting one of them has a nonzero global quotient-tangent character complementary to any \(w_A,w_B,w_C\). With the simultaneous normalization above, every quadratic source in (4) must contain a parameter whose first-order detecting-head value is nonzero; if both first-order detecting-head values vanish, the raw S-pair is zero. A source in a target character would therefore require one of the excluded complementary characters. All global quadratic union sources consequently vanish, and the moving union lifts through order two along every homogeneous global deformation in this embedded problem.

This consequence does not assert preservation at order three or above. Later detecting-head tails can be forced inhomogeneously, and their characters need not belong to the first-order detecting-head image support.

## Six-generator sector

Consider the three positive-\(E\) tangent directions

\[
\beta_L:\quad F_{z_i z_{18}}\longmapsto Lz_{i+1}
\quad(1\le i\le16),\qquad L=B,C,E,
\]

with characters

\[
\beta_B=(-1,1,-1,-1,2),\quad
\beta_C=(0,1,-1,-1,1),\quad
\beta_E=(1,1,-1,-1,0).
\]

Take also the three negative-\(E\) endpoint representatives \(r_0,s_0,t_0\), whose characters are

\[
\gamma+\delta,\quad\gamma,\quad\gamma,
\qquad
\gamma=(1,-1,1,0,-1),\quad
\delta=(1,0,0,0,-1).
\]

The only representative properties needed here are that their marked tails remain in \(J\), and that each of the six directions leaves \(F_{xz_1}\) and \(F_{xz_{18}}\) unchanged. An [exact six-parameter family](flag-coupled-beta-endpoint-family.md) realizes these directions simultaneously, so this sector is nonempty.

Let \(D\) be a complete noetherian local \(\mathbf Q\)-algebra with continuous residual-torus action, topologically generated by six homogeneous parameters with the negatives of these tangent characters. Allow arbitrary homogeneous relations among the parameters. Suppose a flat homogeneous formal deformation in the standard embedded problem is first-order ambient-normalized to the six specified representatives. Then \(J\) lifts to a moving linear ideal defining a flat quotient with the Hilbert function of \(N\).

To prove this, suppose the linear ideal has been straightened through order \(n-1\). Every lower-order forced projected mixed remainder vanishes, so the first possible correction outside the ideal gives a class in

\[
Q_0\otimes\mathfrak m_D^n/\mathfrak m_D^{n+1}
\]

of total character zero. A parameter monomial using \(N_\beta\) positive directions and \(N_-\) negative directions has correction-character coordinates

\[
(w_E,w_{z_{18}})=(N_\beta-N_-,-N_\beta).
\]

Every target character has these two coordinates \((0,-1)\). Therefore a matching monomial must satisfy

\[
N_\beta=N_-=1,\qquad n=2.
\tag{6}
\]

At order two, the first-order tails of both equations in (2) vanish, so (4) is exactly zero. Equations (1) and (5) kill all three possible quotient classes. At every later order, (6) excludes a matching character. At each step, the remaining projected correction is a linear translation and can be removed by a homogeneous ambient coordinate change. The changes converge in the parameter-adic topology. The retained standard monomials give a flat quotient with the same Hilbert function as \(N\).

This argument does not require the six parameters to be freely compatible: every homogeneous obstruction quotient is covered. It does require that these parameters topologically generate the whole base. Additional cotangent generators, including zero-character directions, are outside this theorem; an arbitrary family whose first derivative lies in this sector is also outside it.

Since the projective scheme defined by the quotient has dimension three and degree 23, while the entire fiber has degree 198, an algebraizable one-parameter branch in this sector cannot have an integral projective generic fiber. The result concerns the moving union; it does not assert that the local analytic germ is constant.

## Canonical interpretation and limit

Once this flat quotient exists, relative Cohen–Macaulay duality identifies its canonical module with its annihilator inside the relative Gorenstein ring. Its four central generators are the already established

\[
p,\ T,\ by,\ vy.
\]

They can consequently be lifted as canonical annihilator generators along the preserved union. Before a quotient is known to exist, abstract deformation of the core canonical module does not supply such an embedding into the deformed ambient ring. That embedding is the missing condition in an attempted unrestricted duality proof. Formula (5) makes the missing compatibility visible as an actual S-pair source.

The source formula and the three explicit functionals are unrestricted statements about a first possible departure in the marked homogeneous problem. The all-order vanishing conclusion is confined to the six-generator sector above.

## Reproduction

Run the following from the repository root:

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-functional-calculation.py
~~~

The successful run examines only the three known projected target characters, constructs their explicit representatives and translation-invariant functionals, and verifies one singleton global row per character. It writes the result to the research unit's temporary file, <code>temp/section-ring/coupled-union-functional.json</code>.

The 300-character projected scan and the complete global tangent support were not repeated. No higher-order mixed pair was solved for the proof above: its order-two source vanishes before reduction because the two relevant first-order tails are zero.
