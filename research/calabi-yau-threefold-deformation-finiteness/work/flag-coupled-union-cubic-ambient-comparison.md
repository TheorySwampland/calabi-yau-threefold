# The ambient cubic witness and fourth detecting coefficient

Date: 2026-10-16. Status: exact quadratic vanishing for the ambient witness, exact fourth-output source calculation, and a scoped comparison on five tangent directions. Two additional coefficient features remain deliberately unresolved globally. The separate [third-order departure certificate](flag-coupled-union-cubic-departure.md) establishes the actual compatible Artin deformation.

## Result

Use the convention of the [unrestricted cubic source](flag-coupled-union-cubic-direct.md). Put

\[
D=[(xz_1,xz_{18});yAz_1],\qquad P_B=-[(xz_1,xz_{18});A^2z_1].
\]

The ambient left-kernel witness extracted from the initial three-direction candidate is

\[
\mu=-4[(Ap,z_{18}p);y^2p]-4[(vx,xz_{18});y^2v]+2D+P_B.
\tag{1}
\]

The new finite calculation proves

\[
\mu B(a,a)=0
\tag{2}
\]

on the complete accepted normalized tangent section. Thus the witness has no quadratic leading term. This does not imply that its cubic relation equals the union source \(U_B\).

On the span of the four actual representatives \(\kappa_y,\kappa_A,\zeta_y,\zeta_A\), together with \(\eta\), the fourth intrinsic source is

\[
H_3(D)=-\eta(k_y\zeta_A+k_A\zeta_y).
\tag{3}
\]

Here \(\kappa_y:xz_1\mapsto yz_0\), while \(\kappa_A\) and \(\eta\) are the representatives fixed in the unrestricted-source note. The two long-scroll representatives are

\[
\zeta_L:z_i z_{18}\longmapsto Lz_{i+1}\quad(1\le i\le16),\qquad L=y,A.
\]

The two extra rows of (1) have S-polynomials in \(J\) and outputs outside \(J\). All central and preserving-tail reduction steps preserve \(J\), so those scalar remainders vanish to every order for \(J\)-preserving cochains. Hence on this specified span the cubic ambient relation is

\[
H_3(\mu)=U_B+2H_3(D)
=\eta\bigl(k_A\zeta_A-2k_y\zeta_A-2k_A\zeta_y\bigr).
\tag{4}
\]

The choice \(k_y=0\), \(\zeta_y=\zeta_A/2\) cancels (4) while retaining \(U_B=k_A\eta\zeta_A\). Cancellation of this one relation alone is not a full compatibility proof. The linked departure certificate supplies all quadratic companions, the cubic ambient correction, and the complete truncated critical-pair check for precisely this choice.

## Quadratic witness and direct fourth source

The quadratic remainder of an ambient row is computed as \(\mathcal N_2(a,a)S_0+\mathcal N_1(a)S_1(a)\), using both the central reduction instructions and the direct first-order S-polynomial instructions. The first two rows of (1) contribute zero already on arbitrary preserving cochains. The remaining rows give 105 raw coefficient monomials. Substitution of the seven detecting-head representatives and the complete negative-character quotient basis leaves nine terms. Applying the accepted full quotient representatives in 113 zero-head characters cancels all nine. No partial feature cache is needed for (2).

For the fourth direct term \(Q_D=\sum_jt_jD\mathcal N_2(a,a)G(h_j)\), there are only three terminal multiplication channels:

\[
(y,Az_1),\qquad(A,yz_1),\qquad(z_1,yA).
\]

The seven raw seed maps have respectively \(36,36,36,0,0,173,287\) coefficient monomials, totaling 568. The established normalization gives term counts

\[
568\longrightarrow454\longrightarrow250\longrightarrow0.
\tag{5}
\]

The last step uses only accepted zero-dimensional tangent characters and the known zero-head quotient at the \(\kappa\) character. Thus \(Q_D=0\) on the full normalized section, again without using the partial 48-character feature export.

## Companion dependence

The fourth zero-head companion map has 66 scalar functionals in 32 characters, obtained from the 424 possible preserving detecting-head slots. All 32 characters belong to the accepted 113-character full quotient cache. Evaluation on the fixed quotient representatives gives zero throughout. No new gauge is chosen.

Only the two detecting seeds \(\kappa_y,\kappa_A\) have nonzero companion functionals. Write \([g\mapsto m]b\) for the corresponding coefficient of a companion cochain. Both functionals have companion character \((-17,0,16,0,1)\):

\[
\begin{aligned}
D_{\kappa_y}(b)&=\tfrac12[vz_{17}\mapsto Az_1]b-[bz_{17}\mapsto Az_1]b-[z_0z_{18}\mapsto Az_1]b,\\
D_{\kappa_A}(b)&=\tfrac12[vz_{17}\mapsto yz_1]b-\tfrac12[bz_{17}\mapsto yz_1]b-[z_0z_{18}\mapsto yz_1]b.
\end{aligned}
\tag{6}
\]

Each has an exact adjoint using three singleton rows of the previously accepted 26-slot complementary system. For \(L=A\) in the first row of (6), and \(L=y\) in the second, those rows are

\[
[(vz_0,vz_{17});Lz_0z_1],\quad
[(vx,vz_{17});ALz_1],\quad
[(z_0z_2,z_0z_{18});Lz_1z_2].
\]

Their coefficients are \((1/2,-1,-1)\) and \((1/2,-1/2,-1)\), respectively. These identities are verified directly from the six scalar derivatives; no global linear system is solved.

The adjoint subtraction is essential. Normalizing \(\lambda_DB\) gives term counts \(653\to364\to102\to4\), with the last step using only exact feature identifiers in the existing partial export. Its remaining polynomial is

\[
\lambda_DB=\eta(k_y\zeta_A+k_A\zeta_y)+k_Af_1\zeta_y+k_Af_4\zeta_A,
\tag{7}
\]

where the two previously unprojected zero-head coefficients are

\[
f_1=[uy\mapsto yz_1]a_0,\qquad f_4=[uA\mapsto yz_1]a_0,
\]

both of character \((-18,0,17,1,0)\), with full-slot indices 1 and 4. These are not among the old seventy exported features. Their values were not inferred from another feature of the same character, and no new quotient or gauge projection was performed. Therefore (7), rather than an unsupported global simplification, is the retained unrestricted result.

Both coefficients vanish on the specified actual representatives. Since \(Q_D=0\), equation (7) restricts to (3) with the required minus sign. The partial global normalization does not limit the concrete departure result, which uses only these fixed representatives and has its own complete compatibility certificate.

## Certificate

The [comparison driver](flag-coupled-union-cubic-ambient-comparison-calculation.py) has stages \(\texttt{mu}\), \(\texttt{direct}\), \(\texttt{dependence}\), \(\texttt{adjoint}\), and \(\texttt{correction}\). It reads the accepted central ring, source traces, full quotient caches, and exact partial feature substitutions. It performs no Hom scan and no old family certification.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-ambient-comparison-calculation.py --stage all
~~~

Every new numerical stage was executed in its constituent calculation. The five corresponding records are retained as \(\texttt{coupled-union-cubic-ambient-muB.json}\) and \(\texttt{coupled-union-cubic-fourth-}\{\texttt{direct,dependence,adjoint,correction}\}\texttt{.json}\) under \(\texttt{temp/section-ring/}\). The promoted combined driver received a syntax check; the numerical stages were not repeated merely for promotion.
