# A finite path constraint at the actual chi fiber

Date: 2026-10-16. Status: one exact global tangent constraint over the whole accepted five-parameter family, with every quadratic companion allowed. It blocks a specific rank-one endpoint source. It does not compute the complete local deformation image or prove nonsmoothability of this stratum.

## The global constraint

Use the actual family over \(\mathbf Q[r,s,t,\rho,\chi]\) from [the chi-family certificate](flag-coupled-union-chi-family.md). Set

\[
L=A-x+y/2,\qquad \ell=b-v,\qquad z=z_{18}.
\]

The following quadrics belong to its ideal:

\[
\begin{aligned}
H&=yB-\rho Lz_0,&Y&=yC,&J&=yE,\\
F&=LC-\ell B,&G&=LE-\ell C,&Q&=BE-C^2,\\
K&=bz_0,&K_v&=vz_0.
\end{aligned}
\tag{1}
\]

Here \(F\) and \(G\) are the retained short-path equations after adding \(yC/2\) and \(yE/2\), respectively. All their noncentral terms are already included in (1).

For every homogeneous degree-zero tangent \(\phi:I\to R\), write its quadratic values in the accepted standard-monomial basis. Then

\[
\boxed{\ [\phi(H)]_{z_{18}^2}=0.\ }
\tag{2}
\]

The assertion holds over the rational generic field and after every parameter specialization of the accepted free family. No first-order companion is fixed to zero.

The proof uses the single exact polynomial syzygy

\[
yQ-EH+CY-\rho z_0G-\rho C(K-K_v)=0.
\tag{3}
\]

Let \(\lambda\) extract the coefficient of the standard cubic \(Ez_{18}^2\). Exact normal-form reduction in the actual family gives

\[
\lambda(yR_2)=\lambda(CR_2)=\lambda(z_0R_2)=0,
\qquad
\lambda(Eh)=[h]_{z_{18}^2}\quad(h\in R_2).
\tag{4}
\]

Applying \(\phi\) to (3), followed by \(\lambda\), proves (2). In particular, the possible values of \(\phi(Q),\phi(Y),\phi(G),\phi(K),\phi(K_v)\) cannot cancel this coefficient.

The [targeted calculation](flag-coupled-union-chi-b-path-calculation.py) checks the eight retained quadratic equations against the actual family, checks (3) as a polynomial identity, and proves (4) over the unspecialized parameter ring. It reduces only the indicated coefficient of the four products with each of the 266 standard quadratics; the resulting recursion visits 2056 monomials. Its only nonzero coefficient row is

\[
E\cdot z_{18}^2\longmapsto Ez_{18}^2
\]

with coefficient one. The accepted family and its monic normal form are inputs. No critical-pair verification, character tangent system, or earlier sparse tangent calculation is repeated.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-chi-b-path-calculation.py
```

## The endpoint source that this blocks

Put \(\delta=rst\ne0\), \(\eta=st\chi\), and define homogeneous linear sections

\[
\bar z=z-\eta E,\qquad h_0=\bar z/\delta,\qquad q_0=\ell-d.
\]

The actual \(bz_{18}\) and \(vz_{18}\) equations, together with the unchanged core equations, give

\[
b\bar z=\delta\ell L,\qquad v\bar z=\delta dL,
\qquad \boxed{\ell h_0=Lq_0.}
\tag{5}
\]

For the first equality, the tail of \(bz_{18}\) equals \(\delta\ell L+\eta bE\) modulo \((v-b)x-pT/2+bA\). For the second, its tail equals \(\delta dL+\eta vE\) modulo \(xd-aT-Av\). Thus (5) is a relation in the full global ring, not just on the endpoint surface below.

The symmetric square of the column \((h_0,q_0)^{\mathsf T}\) supplies the natural proposed source

\[
\phi(H)=h_0^2,\qquad
\phi(Y)=h_0q_0,\qquad
\phi(J)=q_0^2.
\tag{6}
\]

It satisfies the two path compatibility equations

\[
\ell\phi(H)-L\phi(Y)=0,\qquad
\ell\phi(Y)-L\phi(J)=0.
\]

There is an actual flat deformation of the corresponding isolated nodal block: over a coefficient ring where \(\ell q_0\) is invertible, impose

\[
C=(h_0/q_0)E,\qquad B=(h_0/q_0)^2E,
\qquad yE=\epsilon q_0^2.
\tag{7}
\]

Then \(yC=\epsilon h_0q_0\) and \(yB=\epsilon h_0^2\). This only explains the finite-block source; it is not an asserted deformation of the full projective scheme or of every equation of its b-chart.

Equation (2) excludes every full global tangent having the prescribed \(H\)-value in (6), regardless of companions on the other equations, because

\[
[h_0^2]_{z_{18}^2}=\delta^{-2}\ne0.
\]

Thus satisfying both path equations is insufficient. The additional relation with \(BE-C^2\) in (3) detects the failure. This exclusion concerns the specified source, not every possible global realization of the same local \(yE\)-class after changing its other values.

## Why the old endpoint divisibility argument cannot be inherited

The earlier [endpoint argument](flag-coupled-endpoint-divisibility.md) assumes a different projective test configuration. For the present family the corrected path syzygy is

\[
b\ell^2H-bL^2J+by\ell F+byLG+\rho\ell^2LK=0.
\tag{8}
\]

Consequently on any test surface with \(y=z_0=B=C=E=0\),

\[
\ell^2\bigl(b\phi(H)+\rho L\phi(K)\bigr)
=bL^2\phi(J).
\tag{9}
\]

The companion \(\phi(bz_0)\) cannot be dropped. On \(b\ne0\), the actual correction to the eliminated equation \(yB=0\) is \(\phi(H)+\rho L\phi(K)/b\).

For \(\delta\ne0\), the natural current test surface is the hyperplane \(y=0\) in the retained quartic scroll component. Kill \(U,a,c,p,q,T,B,C,E,z_0,\ldots,z_{17}\), where \(U=u-b+v/2\), and use the [full component quotient](flag-coupled-union-departure-geometry.md). A parametrization is

\[
\begin{aligned}
b&=\alpha^2 Q_0,&v&=\alpha(\alpha-\beta)Q_0,
&d&=\beta(\alpha-\beta)Q_0,\\
x&=\alpha^2 T_0,&A&=\alpha\beta T_0,
&z&=\delta\beta(\beta-\alpha)T_0.
\end{aligned}
\tag{10}
\]

The six coordinates span all sections of \(\mathcal O_{\mathbf P^1\times\mathbf P^1}(2,1)\); therefore this is the smooth quartic scroll \(S(2,2)\). On it

\[
\ell=\alpha\beta Q_0,\qquad
L=\alpha(\beta-\alpha)T_0.
\]

They share the entire divisor \(\alpha=0\), which lies in \(b=0\). The coprimality step in the old divisibility proof therefore fails. Its cotangent-space step also cannot be transferred to the integrated b-germ: there \(p=\zeta vX^2/(1+\zeta^2vX^2)\in\mathfrak m^4\), so the linear classes of \(p\) and \(y\) are not independent.

The limitation of (9) is visible without a tangent computation. With \(\phi(K)=0\), it admits each of the three quadratic-section pairs

\[
(\phi(H),\phi(J))=
(L^2,\ell^2),\quad
(Lz/\delta,\ell(\ell-d)),\quad
(z^2/\delta^2,(\ell-d)^2).
\tag{11}
\]

All three \(\phi(J)\) values equal one at the retained point \(b=1,u=1\) with every other original coordinate zero. The difference of the first two pairs has \(\phi(J)=\ell d=(1-v)^2v\) on this surface's b-chart, allowing a nonzero linear term as well. These are compatible section pairs for (9), not complete global tangents. The third pair is precisely the restriction of the blocked source (6).

Even after (2), the selected surface constraints still admit a different companion pattern when \(\rho\ne0\): take \(\phi(H)=0\), \(\phi(Y)=h_0q_0\), \(\phi(J)=q_0^2\), \(\phi(K)=\ell h_0/\rho\), and \(\phi(K_v)=dh_0/\rho\). The first path relation and \(b\phi(K_v)-v\phi(K)=0\) hold on the surface by (5) and \(bd=v\ell\). This is another restricted section pattern, not a full tangent, and makes explicit why (2) does not imply \(\phi(J)(P_b)=0\).

## Exact interface with the retained local module

The conormal identities (12)–(13) in [the central local-image calculation](flag-coupled-local-deformation.md) use only core equations unchanged by this family. Hence its formula (15), involving the four values at \(cA,cy,vx,yE\), remains valid at the actual chi fiber.

The homogeneous-coordinate action must nevertheless be updated. Write \(\mathfrak a,\mathfrak b\) for the two generators of the local \(T^1\) module, so they are not confused with the homogeneous coordinates \(a,b\). The chart graph is

\[
z_{18}=\delta(1-v)L+\eta E.
\]

Since \(L\mathfrak a=0\) and \(L\mathfrak b=-vX\mathfrak b\), the two new actions are

\[
z_{18}\mathfrak a=\eta E\mathfrak a,
\qquad
z_{18}\mathfrak b=
\bigl(-\delta(1-v)vX+\eta E\bigr)\mathfrak b.
\tag{12}
\]

The coordinates \(z_0,\ldots,z_{17}\) still act by zero. Thus the prior central coordinate table and its character-wise zero-image result cannot simply be reused, even though the local germ and the four-head conormal formula persist. The new result here is the single unrestricted compatibility constraint (2).

## Thirty-sixth-batch continuation

The partial cochain in this note is not a global Hom class. The [new four-syzygy identity](flag-coupled-union-ab-obstruction36.md) includes the missing endpoint relation and forces its AB source coefficient to vanish over the unspecialized parameter ring. Its proposed nonzero endpoint companion fails that relation. This closes this particular candidate while preserving the earlier identities as a record of why a partial compatibility check was insufficient; it does not prove that every local smoothing direction is globally obstructed.
