# A finite adjoint formula for the cubic union source

Date: 2026-10-16. Status: exact companion-independence lemma, bounded central reduction of the seven detecting representatives, and five explicit adjoint identities. These results do not by themselves prove unrestricted cubic or all-order preservation.

## Convention

Retain \(R,J,N,Q_0\) and the three characters \(w_A,w_B,w_C\) from the [single-syzygy calculation](flag-coupled-union-functional.md). Work with perturbations of quadratic tails, so \(F_g=g-\mathrm{tail}_g\). Let \(U_J\) be the finite-dimensional space of homogeneous tail corrections whose marked tails remain in \(J\). Core generators may receive arbitrary standard quadratic tails.

Let \(\mathcal F:U_J\to\mathcal E\) be the formal vector of reduced critical-pair remainders. The residual space \(\mathcal E\) is finite-dimensional: each coordinate is a pair together with a standard cubic monomial. Reduction is performed parameter-adically with the fixed central rewrite rules. Write

\[
\mathcal F(v)=dv+B(v,v)+C(v,v,v)+O(v^4),
\tag{1}
\]

where \(B,C\) are symmetric multilinear maps with the displayed Taylor normalization. Thus \(d\) is the derivative of the remainder, the negative of the Hom-syzygy matrix used by the earlier linear certificates.

Let \(P:\mathcal E\to Q_0\) extract the three coefficients of the fixed pair \((xz_1,xz_{18})\), normalized by

\[
P_A=\tfrac12[u^2z_1],\qquad
P_B=-[A^2z_1],\qquad
P_C=\tfrac12[uaz_1].
\tag{2}
\]

The singleton rows give \(Pd|_{U_J}=0\). If \(r\) is the forced remainder before adding a new correction, the resulting departure coordinates are \(-P(r)\). We call \(P(r)\) the normalized source; its sign is opposite to the departure.

## Companion independence

Put \(Z_J=\ker(d|_{U_J})\). The accepted [unrestricted quadratic persistence result](flag-coupled-quadratic-union-persistence.md), including its compatible normalization, gives

\[
PB(a,\theta)=0\qquad(a,\theta\in Z_J).
\tag{3}
\]

There is a gauge point in (3). The character argument first proves it for selected quotient-tangent representatives. If one factor is a \(J\)-preserving ambient derivation, apply that first-order coordinate change to the other first-order deformation. This constructs an actual mixed deformation preserving \(J\); its companion lies in \(U_J\), and \(Pd|_{U_J}=0\) forces the mixed quadratic source to vanish. The same argument covers two ambient factors. Thus (3) holds on the full kernel \(Z_J\).

For \(a\in Z_J\), define \(D_a(b)=2PB(a,b)\). Equation (3) says that \(D_a\) kills \(\ker d\), so it factors uniquely through \(\operatorname{im}d\). Choose a linear extension to \(\mathcal E\), denoted \(\lambda_a\), with

\[
D_a=\lambda_a d.
\tag{4}
\]

A fixed splitting over \(\operatorname{im}d\) makes \(\lambda_a\) linear in \(a\). The extension is not unique.

Suppose \(b\in U_J\) is a quadratic companion, so \(db=-B(a,a)\). The cubic normalized source is

\[
\boxed{
U_3(a)=P\bigl(2B(a,b)+C(a,a,a)\bigr)
=PC(a,a,a)-\lambda_a B(a,a).
}
\tag{5}
\]

If \(b\) is replaced by another companion, their difference belongs to \(Z_J\), and (3) makes (5) unchanged. Thus one convenient particular quadratic companion suffices; homogeneous tangent ambiguity cannot cancel a nonzero cubic source. The identity holds coefficientwise for multivariable homogeneous expansions.

For a fixed tangent character \(\alpha\) and target \(w\), the adjoint equation uses only

\[
d:U_{J,w-\alpha}\longrightarrow\mathcal E_{w-\alpha}.
\tag{6}
\]

This is a bounded linear problem in one complementary character. It can be solved by row combinations without computing a new kernel or enumerating tangent support.

## Cubic class on the quadratic base

Choose an ambient-normalized quotient tangent space \(T\) with representatives in \(Z_J\). Let \(I_2\subset\operatorname{Sym}^2(T^\vee)\) be the quadratic base-obstruction space. Initially one may define it for the pair \((R,J)\) by projecting \(B(a,a)\) to \(\operatorname{coker}d\). The accepted existence and uniqueness of union lifts over every base with \(\mathfrak m^3=0\) identify this quadratic pair ideal with the global quadratic base ideal.

Two extensions of \(\lambda_a\) differ by a map vanishing on \(\operatorname{im}d\). Their values on \(B(a,a)\) therefore differ by linear multiples of the quadratic base equations. The intrinsic cubic object is

\[
[U_3]\in Q_0\otimes
\frac{\operatorname{Sym}^3(T^\vee)}
     {T^\vee I_2}.
\tag{7}
\]

The universal companion is required only modulo \(I_2\). There need not be a companion over the polynomial ring before imposing quadratic compatibility.

Vanishing of (7) eliminates cubic union departure on every quadratic-compatible base. A nonzero class is a candidate new relative cubic condition. An actual escaping family still requires a compatible ambient cubic extension; genuine global cubic equations may kill that candidate. Neither companion independence nor (4) asserts that (7) vanishes.

## Companion support

Let \(h_1(v),h_{18}(v)\) be the two detecting tails, put \(G(v)=z_1h_{18}(v)-z_{18}h_1(v)\), and write the normal-form operator as \(\mathcal N_v=\mathcal N_0+\mathcal N_1(v)+\mathcal N_2(v,v)+\cdots\). The detecting remainder is exactly \(\mathcal N_vG(v)\). Hence

\[
\begin{aligned}
D_a(b)&=P\bigl(\mathcal N_1(a)G(b)+\mathcal N_1(b)G(a)\bigr),\\
PC(a,a,a)&=P\mathcal N_2(a,a)G(a).
\end{aligned}
\tag{8}
\]

If both detecting heads of \(a\) vanish, then \(G(a)=0\). In that case \(D_a(b)\) depends only on the two detecting-head values of \(b\), and the pure cubic term in (8) vanishes. Mixed cubic terms involving other first-order directions remain possible.

If \(G(a)\ne0\), the second term in (8) can involve non-head companion coefficients. They are confined to generators occurring in the central reduction of \(G(a)\). An adjoint supported solely on detecting heads is therefore not automatic.

For \(\chi_L\), \(L=B,C,E\), one has \(G=-Lz_0z_{18}\). The signed generator multiples in its deterministic central reduction are

\[
-LF_{z_0z_{18}}-z_{17}F_{uL}
+\tfrac12LF_{vz_{17}}-LF_{bz_{17}}.
\tag{9}
\]

The two coupled representatives have \(G=z_1L(v-b)\), \(L=B,C\), with trace \(LF_{vz_1}-LF_{bz_1}\). The remaining traces are

\[
\begin{aligned}
G(\kappa_y):\quad&
-yF_{z_0z_{18}}-z_{17}F_{uy}
+\tfrac12yF_{vz_{17}}-aF_{Tz_{17}}
-yF_{bz_{17}}-TF_{pz_{17}},\\
G(\kappa_A):\quad&
-AF_{z_0z_{18}}-z_{17}F_{uA}
+\tfrac12AF_{vz_{17}}-uF_{xz_{17}}
-\tfrac12AF_{bz_{17}}+\tfrac12aF_{Tz_{17}}\\
&+\tfrac12xF_{bz_{17}}+\tfrac14TF_{pz_{17}}.
\end{aligned}
\tag{10}
\]

All seven central remainders are zero. The [certificate](flag-coupled-union-cubic-source-calculation.py) differentiates these reductions and extracts the target coefficients.

For all five \(E\)-degree-one representatives, \(D_a(b)=0\) for every arbitrary \(J\)-preserving companion in the corresponding target-complement character. The term \(P\mathcal N_1(a)G(b)\) also vanishes for each of the seven selected representatives. The nonzero functionals are below, where \([g\mapsto m]b\) means the coefficient of \(m\) in \(b_g\).

| Representative | Target | Companion character | \(D_a(b)\) |
| --- | --- | --- | --- |
| \(\kappa_y\) | \(A\) | \((-15,0,16,0,-1)\) | \(-\tfrac12[Tz_{17}\mapsto cz_1]b\) |
| \(\kappa_y\) | \(C\) | \((-16,0,16,0,0)\) | \(-\tfrac12[Tz_{17}\mapsto uz_1]b\) |
| \(\kappa_A\) | \(A\) | \((-15,0,16,0,-1)\) | \(-\tfrac12[xz_{17}\mapsto uz_1]b+\tfrac14[Tz_{17}\mapsto cz_1]b\) |
| \(\kappa_A\) | \(B\) | \((-17,0,16,0,1)\) | \([z_0z_{18}\mapsto Az_1]b-\tfrac12[vz_{17}\mapsto Az_1]b+\tfrac12[bz_{17}\mapsto Az_1]b\) |
| \(\kappa_A\) | \(C\) | \((-16,0,16,0,0)\) | \(-\tfrac12[xz_{17}\mapsto az_1]b+\tfrac14[Tz_{17}\mapsto uz_1]b\) |

The omitted \(\kappa_y,B\) entry is zero. These are seven distinct non-head slots with nine nonzero occurrences. For a general tangent they account for the non-head part associated with its seven-dimensional detecting image. Its zero-head part can still act on the companion's two detecting-head corrections through the first term of (8).

## Explicit adjoint

Let \(r_{(f,g);m}\) denote the coefficient of \(m\) in the raw remainder for the ordered pair \((f,g)\), with the certificate's orientation. The five extensions in (4) can be chosen as follows.

| Representative and target | \(\lambda_a(r)\) |
| --- | --- |
| \(\kappa_y,A\) | \(\tfrac12r_{(Aq,qz_{17});ucz_1}\) |
| \(\kappa_y,C\) | \(\tfrac12r_{(Aq,qz_{17});u^2z_1}\) |
| \(\kappa_A,A\) | \(-\tfrac12r_{(xz_1,xz_{17});uz_1^2}-\tfrac14r_{(Aq,qz_{17});ucz_1}\) |
| \(\kappa_A,B\) | \(-\tfrac12r_{(vz_0,vz_{17});Az_0z_1}+\tfrac12r_{(vx,vz_{17});A^2z_1}+r_{(z_0z_2,z_0z_{18});Az_1z_2}\) |
| \(\kappa_A,C\) | \(-\tfrac12r_{(xz_1,xz_{17});az_1^2}-\tfrac14r_{(Aq,qz_{17});u^2z_1}\) |

Each row in these combinations is itself a singleton row of \(d\) in the appropriate complementary character. The coefficient counts are the previously accepted 14, 26, and 106; no new kernel calculation is needed. The certificate directly verifies that each row combination equals the corresponding companion functional.

These are extensions on the residual space, not merely values on one quadratic source. Substitution of the actual quadratic remainder gives the term \(-\lambda_a B(a,a)\) in (5). The direct cubic term must still be included.

## Limit of the structural argument

Even differential graded Lie identities do not force cubic vanishing. Take degree-one vectors \(a,b,c\), central degree-two vectors \(x,y\), and operations

\[
da=0,\quad db=x,\quad dc=y,\qquad
[a,a]=2x,\quad[a,b]=[b,a]=y,
\]

with all other brackets zero. Let the preserving subproblem omit \(c\). Its tangent agrees with the ambient tangent, and \(P(x)=0,P(y)=1\) satisfies \(Pd=0\) on the preserving subcomplex and (3). Nevertheless the ambient Maurer–Cartan equations for \(ta+ub+vc\) are

\[
u+t^2=0,\qquad v+tu=0.
\]

The ambient base is smooth, with \(u=-t^2,v=t^3\), while the preserving locus \(v=0\) is defined by \(t^3=0\). The quadratic companion is \(-b\), and its cubic source is nonzero although the ambient quadratic obstruction ideal is zero. A ring-specific identity or actual cubic calculation is therefore essential.

## Reproduction and scope

The bounded trace runs with

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-source-calculation.py
~~~

It writes <code>temp/section-ring/coupled-union-cubic-source.json</code>. The five adjoints reuse that trace:

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-source-calculation.py --adjoint-only
~~~

They are written to <code>temp/section-ring/coupled-union-cubic-adjoint.json</code>. Both stages ran successfully. The second mode did not rerun the trace, and neither stage solved tangent kernels, repeated a support scan, or tested the full S-pair family.

The [targeted kappa cubic calculation](flag-coupled-kappa-cubic.md) uses companion independence in a concrete sector. This note establishes the general finite formula and the listed row identities; unrestricted cubic vanishing and unrestricted all-order union preservation remain open.
